#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["pillow>=10.1"]
# ///
"""Finish and check vertical short videos on this computer. Needs ffmpeg; sends nothing anywhere.

  uv run short.py check  clip.mp4 [more.mp4 ...] [--out sheets]   measure, and draw frame sheets to look at
  uv run short.py finish plan.json out.mp4                        join clips, voice and captions into one file

(or `python3 short.py ...` when Pillow is installed)

plan.json, all paths relative to it:
{
  "clips":    [{"file": "1.mp4", "start": 0, "end": 4.5}, {"file": "2.mp4"}],
  "voice":    "voice.mp3",                          optional
  "music":    "music.mp3",                          optional, only music the person may use
  "hook":     {"text": "He does it on purpose", "until": 2.5},                 optional, upper third
  "vtt":      "voice.vtt",                          optional: captions timed from the voice itself (best)
  "script":   "The exact words of the voiceover.",  optional: used when there is no vtt, timing estimated
  "captions": [{"start": 0, "end": 1.8, "text": "..."}],                       optional: exact times, used instead
  "clip_volume": 0.25                               optional: the clips' own sound under a voice (default 0.25)
}
"""
import argparse, json, math, os, re, subprocess, sys, tempfile

W, H, FPS = 1080, 1920, 30
# Clear of the buttons and captions TikTok, Reels and Shorts draw over a video.
SAFE_TOP, SAFE_BOTTOM, SAFE_SIDE = 220, 480, 160
FONTS = [
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
]


def stop(message):
    sys.exit(f"short.py: {message}")


def run(args):
    r = subprocess.run(args, capture_output=True, text=True, errors="replace")
    if r.returncode:
        stop(f"{args[0]} failed: {r.stderr.strip()[-600:]}")
    return r


def probe(path):
    if not os.path.isfile(path):
        stop(f"no such file: {path}")
    d = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path]).stdout)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
    return {"seconds": float(d["format"].get("duration") or 0), "video": v, "audio": a}


def font(size):
    from PIL import ImageFont
    for f in FONTS:
        if os.path.isfile(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default(size)


# ---------- check ----------

def check(path, out):
    from PIL import Image, ImageDraw
    p = probe(path)
    if not p["video"]:
        stop(f"{path} has no picture")
    w, h, secs = p["video"]["width"], p["video"]["height"], p["seconds"]
    problems = []
    if w * 16 != h * 9:
        problems.append(f"shape is {w}x{h}, not 9:16")
    vf = "blackdetect=d=0.2:pix_th=0.08,freezedetect=n=0.001:d=1"
    args = ["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vf", vf]
    if p["audio"]:
        args += ["-af", "silencedetect=n=-50dB:d=1,loudnorm=I=-14:TP=-1.5:print_format=json"]
    log = run(args + ["-f", "null", "-"]).stderr
    for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", log):
        problems.append(f"black from {float(a):.1f}s to {float(b):.1f}s")
    for a in re.findall(r"freeze_start: ([\d.]+)", log):
        problems.append(f"nothing moves from {float(a):.1f}s for a second or more")
    loud = None
    if p["audio"]:
        starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
        ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
        for i, a in enumerate(starts):
            b = ends[i] if i < len(ends) else secs
            problems.append(f"silent from {max(a, 0):.1f}s to {b:.1f}s")
        m = re.search(r'"input_i" : "(-?[\d.]+|-inf)"', log)
        loud = m.group(1) if m else None
        if loud and loud != "-inf" and float(loud) < -20:
            problems.append(f"quiet ({loud} LUFS; phones expect about -14): `finish` evens it out")
    else:
        problems.append("no sound at all")

    # Frame sheets: 8 frames a second, because a fault that lasts half a second hides between slower samples.
    os.makedirs(out, exist_ok=True)
    name = os.path.splitext(os.path.basename(path))[0]
    sheets = []
    with tempfile.TemporaryDirectory() as t:
        run(["ffmpeg", "-v", "error", "-i", path, "-vf", "fps=8,scale=180:-2", os.path.join(t, "%05d.png")])
        frames = sorted(os.listdir(t))
        for s in range(0, len(frames), 32):
            tiles = [Image.open(os.path.join(t, f)).convert("RGB") for f in frames[s:s + 32]]
            tw, th = tiles[0].size
            sheet = Image.new("RGB", (8 * (tw + 4), math.ceil(len(tiles) / 8) * (th + 26)), "white")
            d = ImageDraw.Draw(sheet)
            for i, tile in enumerate(tiles):
                x, y = (i % 8) * (tw + 4), (i // 8) * (th + 26)
                sheet.paste(tile, (x, y + 22))
                d.text((x + 4, y + 3), f"{(s + i) / 8:.2f}s", fill="black", font=font(15))
            f = os.path.join(out, f"{name}-{s // 32 + 1}.png")
            sheet.save(f)
            sheets.append(f)
    print(f"{path}: {w}x{h}, {secs:.1f}s, " + (f"loudness {loud} LUFS" if loud else "no sound"))
    for x in problems:
        print(f"  LOOK: {x}")
    if not problems:
        print("  measurements fine")
    for f in sheets:
        print(f"  open and look at: {f}")


# ---------- finish ----------

def chunks(script):
    """Caption lines of up to 5 words, never running across the end of a sentence."""
    out = []
    for sentence in re.split(r"(?<=[.!?…])\s+", " ".join(script.split())):
        words = sentence.split()
        n = max(1, math.ceil(len(words) / 5))
        size, extra = divmod(len(words), n)
        i = 0
        for k in range(n):
            j = i + size + (1 if k < extra else 0)
            if j > i:
                out.append(" ".join(words[i:j]))
            i = j
    return out


def spread(script, start, end):
    lines = chunks(script)
    if not lines:
        return []
    weight = [len(x) + (6 if x[-1] in ".!?…" else 3 if x[-1] in ",;:" else 0) for x in lines]
    caps, t = [], start
    for line, w in zip(lines, weight):
        d = (end - start) * w / sum(weight)
        caps.append({"start": t, "end": t + d, "text": line})
        t += d
    return caps


def from_vtt(path):
    """Cues of a WebVTT file, long ones split into short caption lines."""
    def secs(x):
        n = [float(v) for v in x.replace(",", ".").split(":")]
        return sum(v * 60 ** i for i, v in enumerate(reversed(n)))
    caps = []
    for block in re.split(r"\n\s*\n", open(path, encoding="utf-8").read().replace("\r", "")):
        m = re.search(r"([\d:.,]+) --> ([\d:.,]+)[^\n]*\n(.+)", block, re.S)
        if m:
            caps += spread(re.sub(r"<[^>]+>", "", m.group(3)), secs(m.group(1)), secs(m.group(2)))
    # Whisper often gives one cue per word: gather those into lines of up to 5 words.
    lines = []
    for c in caps:
        last = lines[-1] if lines else None
        if last and len((last["text"] + " " + c["text"]).split()) <= 5 and last["text"][-1] not in ".!?…" and c["start"] - last["end"] < 0.4:
            last.update(end=c["end"], text=last["text"] + " " + c["text"])
        else:
            lines.append(c)
    return lines


def spoken(path, seconds):
    """Where the voice starts and stops, leaving out silence at both ends."""
    log = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "silencedetect=n=-45dB:d=0.15", "-f", "null", "-"]).stderr
    a = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    b = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    start = b[0] if a and b and a[0] <= 0.05 else 0.0
    end = a[-1] if a and (len(b) < len(a) or b[-1] >= seconds - 0.05) and a[-1] > start else seconds
    return start, end


def draw(texts, path):
    """One transparent frame. texts: (words, size, 'hook' or 'caption')."""
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for text, size, where in texts:
        while True:
            f, lines = font(size), [""]
            for word in text.split():
                t = (lines[-1] + " " + word).strip()
                if d.textlength(t, font=f) <= W - 2 * SAFE_SIDE:
                    lines[-1] = t
                else:
                    lines.append(word)
            lines = [x for x in lines if x]
            if (len(lines) <= (3 if where == "hook" else 2) and max(d.textlength(x, font=f) for x in lines) <= W - 2 * SAFE_SIDE) or size <= 40:
                break
            size -= 4
        lh = int(size * 1.2)
        y = SAFE_TOP + 40 if where == "hook" else H - SAFE_BOTTOM - 40 - lh * len(lines)
        for x in lines:
            d.text((W / 2, y), x, font=f, anchor="ma", fill="white", stroke_width=max(4, size // 10), stroke_fill="black")
            y += lh
    im.save(path)


def finish(plan_path, out):
    plan = json.load(open(plan_path, encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(plan_path))
    at = lambda f: os.path.join(base, f)
    clips = plan.get("clips") or stop("plan.json needs clips")
    if os.path.abspath(out) in [os.path.abspath(at(c["file"])) for c in clips]:
        stop("the output would overwrite one of the clips")
    parts = []
    for c in clips:
        p = probe(at(c["file"]))
        a, b = float(c.get("start", 0)), float(c.get("end", p["seconds"]))
        if not p["video"] or not 0 <= a < b or b > p["seconds"] + 0.1:
            stop(f"{c['file']} is {p['seconds']:.1f}s long; {a}-{b} does not fit")
        if p["video"]["width"] > p["video"]["height"]:
            print(f"LOOK: {c['file']} is wide; its sides are cut off to fill a vertical screen")
        parts.append((at(c["file"]), a, min(b, p["seconds"]), bool(p["audio"])))
    total = sum(b - a for _, a, b, _ in parts)

    voice = at(plan["voice"]) if plan.get("voice") else None
    caps = plan.get("captions") or []
    if voice:
        vs = probe(voice)["seconds"]
        level = re.search(r"max_volume: (-?[\d.]+|-inf) dB", run(["ffmpeg", "-hide_banner", "-nostats", "-i", voice, "-af", "volumedetect", "-f", "null", "-"]).stderr)
        if not level or level.group(1) == "-inf" or float(level.group(1)) < -50:
            stop("the voice file is silent: make the voiceover again before finishing")
        if vs > total + 0.3:
            stop(f"the voice is {vs:.1f}s and the clips {total:.1f}s: add a shot or shorten the script")
        if not caps and plan.get("vtt"):
            caps = from_vtt(at(plan["vtt"]))
            if not caps:
                print("no captions found in the vtt" + (", timing them from the script instead" if plan.get("script") else ""))
        if not caps and plan.get("script"):
            caps = spread(plan["script"], *spoken(voice, vs))
    elif plan.get("script") and not caps:
        caps = spread(plan["script"], 0, total)
    hook = plan.get("hook")

    with tempfile.TemporaryDirectory() as t:
        args, graph = ["ffmpeg", "-y", "-v", "error"], []
        for f, a, b, _ in parts:
            args += ["-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", f]
        n = len(parts)
        for i, (_, a, b, sound) in enumerate(parts):
            graph.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1,format=yuv420p[v{i}]")
            src = f"[{i}:a]" if sound else f"anullsrc=r=48000:cl=stereo,atrim=0:{b - a:.3f},"
            graph.append(f"{src}aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{b - a:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.1,afade=t=out:st={max(0, b - a - 0.1):.3f}:d=0.1[a{i}]")
        graph.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][bed]")

        # Words are drawn as pictures: many ffmpeg builds come without the caption filters.
        picture = "[v]"
        if caps or hook:
            cuts = {0.0, total}
            for c in caps:
                cuts |= {max(0.0, float(c["start"])), min(total, float(c["end"]))}
            if hook:
                cuts.add(min(total, float(hook.get("until", 2.5))))
            cuts = sorted(x for x in cuts if 0 <= x <= total)
            listing = []
            for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
                if b - a < 0.01:
                    continue
                mid, texts = (a + b) / 2, []
                if hook and mid < float(hook.get("until", 2.5)):
                    texts.append((hook["text"], 84, "hook"))
                texts += [(c["text"], 72, "caption") for c in caps if float(c["start"]) <= mid < float(c["end"])][:1]
                draw(texts, os.path.join(t, f"{i:04}.png"))
                listing.append(f"file '{i:04}.png'\nduration {b - a:.3f}")
            listing.append(listing[-1].split("\n")[0])
            open(os.path.join(t, "words.txt"), "w").write("\n".join(listing))
            args += ["-f", "concat", "-safe", "0", "-i", os.path.join(t, "words.txt")]
            graph.append(f"[{n}:v]fps={FPS},format=rgba[words];[v][words]overlay=0:0:eof_action=repeat,format=yuv420p[pic]")
            picture = "[pic]"
            n += 1

        tracks = ["[bed]"]
        if voice:
            graph.append(f"[bed]volume={float(plan.get('clip_volume', 0.25))}[bedq]")
            args += ["-i", voice]
            graph.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo[voice]")
            tracks = ["[bedq]", "[voice]"]
            n += 1
        if plan.get("music"):
            args += ["-stream_loop", "-1", "-i", at(plan["music"])]
            graph.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume={0.12 if voice else 0.35}[music]")
            tracks.append("[music]")
        graph.append("".join(tracks) + f"amix=inputs={len(tracks)}:normalize=0:duration=longest,atrim=0:{total:.3f},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[sound]")
        run(args + ["-filter_complex", ";".join(graph), "-map", picture, "-map", "[sound]", "-t", f"{total:.3f}",
                    "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k",
                    "-metadata", "comment=Made with AI", "-movflags", "+faststart", out])
    print(f"{out}: {total:.1f}s, {W}x{H}, {len(caps)} captions")
    print("Now run `check` on it and look at the sheets. This new file no longer carries the AI label inside the clips: tick the network's AI label when posting.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    c = s.add_parser("check")
    c.add_argument("files", nargs="+")
    c.add_argument("--out", default="sheets")
    f = s.add_parser("finish")
    f.add_argument("plan")
    f.add_argument("out")
    a = p.parse_args()
    if a.cmd == "check":
        for x in a.files:
            check(x, a.out)
    else:
        finish(a.plan, a.out)


if __name__ == "__main__":
    main()
