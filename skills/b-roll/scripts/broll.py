#!/usr/bin/env python3
"""Put B-roll over a video someone already has. Needs ffmpeg; sends nothing anywhere.

  python3 broll.py check plan.json             does the plan fit? changes nothing
  python3 broll.py cut   plan.json out.mp4     one finished file: the shots go over the picture, the sound is not touched
  python3 broll.py parts plan.json folder      the shots alone, trimmed and sized, named by the time they go in,
                                               for CapCut, Premiere, Resolve, Final Cut or any other editor

cut also draws out-shots.jpg, five frames for each shot, to look at.

plan.json, paths relative to it, times in seconds of the talking video:
{
  "video": "talk.mp4",
  "shots": [
    {"file": "beans.mp4", "at": 4.2, "for": 2.4, "from": 1.0},     from: where to start inside the clip (default 0)
    {"file": "shop.jpg",  "at": 11.0, "for": 2.0, "ai": false}     a picture gets a slow push in;
                                                                   "ai": false on footage they shot themselves
  ]
}
"""
import json, os, re, subprocess, sys

PICTURES = (".jpg", ".jpeg", ".png", ".webp")


def stop(message):
    sys.exit(f"broll.py: {message}")


def run(args):
    r = subprocess.run(args, capture_output=True, text=True, errors="replace")
    if r.returncode:
        stop(f"{args[0]} failed: {r.stderr.strip()[-600:]}")
    return r.stdout


def probe(path):
    if not os.path.isfile(path):
        stop(f"no such file: {path}")
    d = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path]))
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None) or stop(f"{path} has no picture")
    a = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
    w, h = v["width"], v["height"]
    # Phones store upright video on its side with a note to turn it.
    turn = next((abs(int(float(x["rotation"]))) for x in v.get("side_data_list", []) if "rotation" in x), 0)
    if turn % 180 == 90:
        w, h = h, w
    n, m = (int(x) for x in v.get("avg_frame_rate", "30/1").split("/"))
    return {"w": w, "h": h, "fps": n / m if n and m else 30.0, "video": v, "audio": a,
            "seconds": float(v.get("duration") or d["format"].get("duration") or 0)}


def clock(s):
    return f"{int(s // 60):02}m{s % 60:04.1f}s"


def load(path):
    if not os.path.isfile(path):
        stop(f"no such file: {path}")
    try:
        plan = json.load(open(path, encoding="utf-8"))
    except ValueError as e:
        stop(f"{path} is not valid JSON: {e}")
    base = os.path.dirname(os.path.abspath(path))
    video = os.path.join(base, plan.get("video") or stop("the plan needs a video"))
    main = probe(video)
    if main["video"].get("color_transfer") in ("arib-std-b67", "smpte2084"):
        stop("the video is HDR, and ordinary clips look grey beside it. Export it as SDR first (iPhone: Settings, Camera, Record Video, HDR off, or export from an editor)")
    # Every shot starts and ends on a whole frame, so where two meet the face never shows for one frame between them.
    fps = float(f"{min(main['fps'], 60):.3f}")
    grid = lambda t: round(t * fps) / fps
    shots, end = [], 0.0
    for i, s in enumerate(sorted(plan.get("shots") or stop("the plan needs shots"), key=lambda s: float(s.get("at", 0))), 1):
        f = os.path.join(base, s.get("file") or stop(f"shot {i} needs a file"))
        still = f.lower().endswith(PICTURES)
        p = probe(f)
        at, start = grid(float(s.get("at", 0))), float(s.get("from", 0))
        length = grid(float(s.get("at", 0)) + float(s.get("for", 0))) - at
        if length < 0.5:
            stop(f"{s['file']}: \"for\" is {s.get('for', 0)}s; half a second is the least anyone can see")
        if at < end - 0.001:
            stop(f"{s['file']} starts at {at:.1f}s, before the shot in front of it ends ({end:.1f}s)")
        if at < 0 or at + length > main["seconds"] + 0.05:
            stop(f"{s['file']} ends at {at + length:.1f}s; the video is {main['seconds']:.1f}s")
        if not still and (start < 0 or start + length > p["seconds"] + 0.05):
            stop(f"{s['file']} is {p['seconds']:.1f}s long; {length:.1f}s from {start}s does not fit")
        if (p["w"] > p["h"]) != (main["w"] > main["h"]) and p["w"] != p["h"]:
            print(f"LOOK: {s['file']} is {p['w']}x{p['h']} over a {main['w']}x{main['h']} video; its {'sides are' if p['w'] > p['h'] else 'top and bottom are'} cut off")
        shots.append({"file": f, "at": at, "for": length, "from": start, "still": still, "ai": s.get("ai", True) is not False})
        end = at + length
    covered = sum(s["for"] for s in shots)
    if shots[0]["at"] < 1:
        print("LOOK: the first shot covers the opening second; people decide there whether to trust the face")
    for s in shots:
        if s["for"] > 5:
            print(f"LOOK: {os.path.basename(s['file'])} stays {s['for']:.1f}s; two shots hold attention better than one long one")
    if covered > main["seconds"] * 0.5:
        print(f"LOOK: shots cover {100 * covered / main['seconds']:.0f}% of the video; the person speaking is why people stay")
    print(f"{len(shots)} shots, {covered:.1f}s of {main['seconds']:.1f}s, {main['w']}x{main['h']}")
    return video, main, shots


def source(s, main, fps):
    """ffmpeg's input for one shot, and the filter that fits it to the talking video."""
    w, h = main["w"] // 2 * 2, main["h"] // 2 * 2
    fill = f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h}"
    if s["still"]:
        n = max(1, round(s["for"] * fps))
        # Drawn large first: the push in is then smooth, not in steps of whole pixels.
        big = f"scale={w * 3}:{h * 3}:force_original_aspect_ratio=increase,crop={w * 3}:{h * 3}"
        return ["-i", s["file"]], f"{big},zoompan=z='1+0.07*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={n}:s={w}x{h}:fps={fps},scale=out_range=tv,setsar=1,format=yuv420p"
    return ["-ss", f"{s['from']:.3f}", "-t", f"{s['for']:.3f}", "-i", s["file"]], f"{fill},scale=out_range=tv,fps={fps},setsar=1,format=yuv420p"


CODE = ["-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-color_range", "tv", "-movflags", "+faststart"]


def cut(video, main, shots, out):
    if os.path.abspath(out) in [os.path.abspath(video)] + [os.path.abspath(s["file"]) for s in shots]:
        stop("the output would overwrite one of your files")
    fps = f"{min(main['fps'], 60):.3f}"
    half = 0.5 / float(fps)
    args, graph = ["ffmpeg", "-y", "-v", "error", "-i", video], [f"[0:v]fps={fps},scale={main['w'] // 2 * 2}:{main['h'] // 2 * 2},setsar=1,format=yuv420p[p0]"]
    for i, s in enumerate(shots, 1):
        inp, fit = source(s, main, float(fps))
        args += inp
        graph.append(f"[{i}:v]{fit},tpad=stop_mode=clone:stop=3,setpts=PTS-STARTPTS+{s['at']:.6f}/TB[s{i}]")
        graph.append(f"[p{i - 1}][s{i}]overlay=0:0:eof_action=pass:enable='gte(t,{s['at'] - half:.6f})*lt(t,{s['at'] + s['for'] - half:.6f})'[p{i}]")
    # The person's own sound goes through as it is, so the lips stay in step before and after every shot.
    fits = main["audio"] and main["audio"]["codec_name"] in ("aac", "mp3", "ac3", "eac3", "alac")
    sound = ["-map", "0:a:0"] + (["-c:a", "copy"] if fits else ["-c:a", "aac", "-b:a", "256k"]) if main["audio"] else []
    made = any(s["ai"] for s in shots)
    run(args + ["-filter_complex", ";".join(graph), "-map", f"[p{len(shots)}]"] + sound + CODE + (["-metadata", "comment=Contains AI-made B-roll"] if made else []) + [out])
    # Five frames a shot: just before, first, middle, last, just after.
    sheet = os.path.splitext(out)[0] + "-shots.jpg"
    times = [t for s in shots for t in (s["at"] - 0.1, s["at"] + 0.06, s["at"] + s["for"] / 2, s["at"] + s["for"] - 0.1, s["at"] + s["for"] + 0.1)]
    args, last = ["ffmpeg", "-y", "-v", "error"], main["seconds"] - 0.1
    for t in times:
        args += ["-ss", f"{min(max(t, 0), last):.3f}", "-i", out]
    n = len(times)
    graph = "".join(f"[{i}:v]trim=end_frame=1,scale=240:-2,setpts=PTS-STARTPTS[f{i}];" for i in range(n))
    run(args + ["-filter_complex", graph + "".join(f"[f{i}]" for i in range(n)) + f"concat=n={n},tile=5x{len(shots)}:padding=4", "-frames:v", "1", "-update", "1", sheet])
    print(f"{out}: {probe(out)['seconds']:.1f}s, sound {'untouched' if fits else 'kept, saved as AAC' if main['audio'] else 'none in the original'}")
    print(f"  open and look at: {sheet} (one row a shot: before, first, middle, last, after)")
    if made:
        print("  When posting, turn on the network's AI label.")


def parts(main, shots, folder):
    os.makedirs(folder, exist_ok=True)
    fps = f"{min(main['fps'], 60):.3f}"
    for i, s in enumerate(shots, 1):
        inp, fit = source(s, main, float(fps))
        name = re.sub(r"[^A-Za-z0-9-]+", "-", os.path.splitext(os.path.basename(s["file"]))[0]).strip("-")
        f = os.path.join(folder, f"{i:02}_at-{clock(s['at'])}_{name}.mp4")
        run(["ffmpeg", "-y", "-v", "error"] + inp + ["-vf", fit, "-an"] + CODE + [f])
        print(f"  {f}")
    print("Put each one on the track above the video at the time in its name. They carry no sound.")


def main():
    a = sys.argv[1:]
    if len(a) not in (2, 3) or a[0] not in ("check", "cut", "parts") or (len(a) == 2) != (a[0] == "check"):
        sys.exit(__doc__)
    video, info, shots = load(a[1])
    if a[0] == "cut":
        cut(video, info, shots, a[2])
    elif a[0] == "parts":
        parts(info, shots, a[2])


if __name__ == "__main__":
    main()
