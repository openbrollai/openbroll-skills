<h1 align="center">OpenBroll skills</h1>

<p align="center"><b>A short-video workflow for your agent: find what works, write the hook, plan the beats, make the clips, post the week.</b><br>
Skills for TikTok, Reels and Shorts, for Claude, Claude Code, ChatGPT, Codex and any agent that reads skills.</p>

<p align="center">
<a href="#the-workflow">The workflow</a> ·
<a href="#quick-start">Quick start</a> ·
<a href="#try-saying">Try saying</a> ·
<a href="#skills">Skills</a> ·
<a href="#how-it-works">How it works</a> ·
<a href="#faq">FAQ</a>
</p>

<p align="center"><img src="assets/preview.gif" width="744" alt="Three vertical clips playing: a speaker revealed under a silk cloth, a baby otter holding a pebble, and a cat stealing a croissant on a bakery's security camera"></p>

<details>
<summary>The prompts behind these three clips (one sentence each, about $0.29, 6 seconds with sound)</summary>

| Clip | Prompt |
|---|---|
| The reveal | *Vertical video ad opening: a hand pulls a silk cloth off a sleek black wireless speaker on a pedestal, blue light pulses from it, dramatic reveal* |
| Otter story | *A baby sea otter floats on its back in calm water holding a tiny pebble, it slips from its paws and the otter looks surprised, nature documentary footage, soft light* |
| Croissant thief | *Shop CCTV camera footage at night, high angle, grainy: a cat sneaks onto the counter of a closed bakery and carefully steals one croissant* |

</details>

## The workflow

| Step | Skill | Needs |
|---|---|---|
| 1. Find what's really working in your niche, and why | [`study-a-reel`](skills/study-a-reel/SKILL.md) | Nothing. Free |
| 2. Score your opening and get three stronger ones | [`hook-check`](skills/hook-check/SKILL.md) | Nothing. Free |
| 3. Lay it out beat by beat: job, line, on-screen text, visual, seconds | [`beat-sheet`](skills/beat-sheet/SKILL.md) | Nothing. Free |
| 4. Nothing to film? Make the visuals | [`faceless-shorts`](skills/faceless-shorts/SKILL.md), [`copy-a-post`](skills/copy-a-post/SKILL.md) | The OpenBroll connector |
| 4a. Already film yourself? Put B-roll over it | [`b-roll`](skills/b-roll/SKILL.md) | The OpenBroll connector for new shots |
| 4b. Run a series with the same character every episode, the kind people follow | [`character-series`](skills/character-series/SKILL.md) | The OpenBroll connector |
| 5. Plan and make a whole week, learning from last week's views | [`weekly-content`](skills/weekly-content/SKILL.md) | The OpenBroll connector |

**Not sure which one?** Say what you want the video to do. [`short-form-studio`](skills/short-form-studio/SKILL.md) picks the workflow, sends you the plan and price, makes it, checks it frame by frame and adds voice and captions. In Claude Code, the `short-form-producer` agent does the same in the background while you carry on.

Steps 1-3 work on their own, with anything you film yourself. Step 4 onwards makes the clips for you.

## Quick start

**Claude Code**

```bash
/plugin marketplace add openbrollai/openbroll-skills
/plugin install openbroll@openbroll
```

The planning skills work straight away. For the video-making ones, run `/mcp` and sign in: no API key to copy.

**Any agent that reads skills (via [skills.sh](https://skills.sh))**

```bash
npx skills add openbrollai/openbroll-skills
```

**Claude app, ChatGPT or another MCP client**

Add a connector with this URL, then sign in:

```text
https://openbroll.com/mcp/skills
```

In the Claude app you can also upload any skill folder under Settings → Capabilities → Skills.

## Try saying

Copy one of these into your agent:

> Here are three Reels from my niche *(links or screenshots)*. Which one is really outperforming, and why?

> Rate this hook: "I tried every sourdough starter so you don't have to."

> Make me a narrated Short, about 20 seconds, on why cats knock things off tables. Voice and captions, ready to upload.

> Here's my talking video and its captions. Add B-roll where I mention something worth seeing, $2 max.

> Here's a voice memo of me telling the story. Make the video around it.

> Plan a week of TikToks for my corner bakery and make them.

> Here's a Reel I love: *(paste the link or a screenshot)*. Make one like it about my dog-walking business.

> Write a 30-second script about why sourdough needs a starter, then turn it into a video.

> Make a doorbell-camera style Short where a raccoon delivers a pizza.

> Turn this photo of my cat into a royal oil painting.

> How much would 7 Shorts a week cost me?

Your agent tells you what something costs **before** it makes anything, and waits for your yes.

> **Already plan reels with other skills?** Hand their beat table or teardown to `faceless-shorts`: the "visual" column becomes your clips, nothing to film.

## Skills

| Skill | What you get |
|---|---|
| [`short-form-studio`](skills/short-form-studio/SKILL.md) | From "I want more buyers" or "explain this" to one finished file: the right workflow, one price to agree to, every picture and clip checked, voice and captions put on with free tools on your computer. |
| [`study-a-reel`](skills/study-a-reel/SKILL.md) | Why a post works: the hook, beats, pacing and look, and whether it really beat that account's usual views. Free. |
| [`hook-check`](skills/hook-check/SKILL.md) | Your first 3 seconds scored out of 100, what loses viewers, and three honest rewrites. Free. |
| [`beat-sheet`](skills/beat-sheet/SKILL.md) | A timed plan for a 15, 30 or 60-second video: job, line, on-screen text, visual. Free. |
| [`weekly-content`](skills/weekly-content/SKILL.md) | A week of posts planned around your niche: hooks, captions, hashtags and the videos themselves. Next week learns from your views. |
| [`copy-a-post`](skills/copy-a-post/SKILL.md) | Your own version of a post you like: the same kind of shot, pace and style, about your subject. Never their footage, words or faces. |
| [`b-roll`](skills/b-roll/SKILL.md) | Shots over a video you already filmed, on the words they show. Your sound stays untouched. One finished file, or trimmed shots named by time for CapCut, Premiere or Resolve. |
| [`faceless-shorts`](skills/faceless-shorts/SKILL.md) | Formats that work with nobody on camera: doorbell and CCTV clips, tiny stories, countdowns, explainers, quotes. |
| [`character-series`](skills/character-series/SKILL.md) | A series people follow: one made-up character who looks the same every episode, a season arc, numbered episodes, cliffhangers and comment votes. |
| [`script-writer`](skills/script-writer/SKILL.md) | A 15, 30 or 60-second script with a hook for the first two seconds, then a voiceover or a video from it. |
| [`ugc-style-ad`](skills/ugc-style-ad/SKILL.md) | A vertical ad in a few scenes, joined into one video. |
| [`photo-to-video-effects`](skills/photo-to-video-effects/SKILL.md) | One photo into a snow globe, a happy dance, an action figure, an anime portrait, a royal pet and more. |
| [`product-photos`](skills/product-photos/SKILL.md) | A clean packshot, a lifestyle scene, nine angles or golden-hour light from one phone photo. |
| [`ai-video-generation`](skills/ai-video-generation/SKILL.md) | One clip from a sentence or a picture, on Veo, Kling, Grok Imagine, MiniMax and more. |
| [`ai-image-generation`](skills/ai-image-generation/SKILL.md) | Any picture, poster or thumbnail, including ones with words spelled right. |
| [`price-check`](skills/price-check/SKILL.md) | What any of the above costs, without an account. |

<p>
<img src="assets/snow-globe.jpg" width="150" alt="A snow globe made from a photo">
<img src="assets/action-figure.jpg" width="150" alt="A boxed action figure made from a portrait of a fictional man">
<img src="assets/royal-pet.jpg" width="150" alt="A cat as a royal oil painting">
<img src="assets/product-packshot.jpg" width="150" alt="A product packshot made from one phone photo">
</p>

## How it works

```mermaid
flowchart LR
  S[Study, hook, beats: free] --> B
  A[You: one sentence] --> B[Your agent + these skills]
  B -->|hooks, scenes, captions| C[OpenBroll over MCP]
  C --> D[Video and picture models]
  D --> E[Vertical MP4s with sound, ready to post]
```

The skills are plain Markdown. They teach your agent a good workflow: study, hook, plan, say the price, make, hand back. The first three steps run on your agent alone. The rendering runs on [OpenBroll](https://openbroll.com), a hosted service with many video and picture models behind one balance, reached over MCP.

## What it costs

- **Planning is free.** Studying reels, checking hooks and beat sheets cost nothing and need no account.
- **Free to start making.** A new account gets free credits, enough for a first clip, and the first Kling Flash clip is free.
- **Priced first.** Your agent says the price of every clip, picture or week before it starts, and waits for you.
- **Capped.** When you connect, you choose a monthly limit for that agent. Anything above a per-call limit needs your confirmation.

| Typical job | About |
|---|---|
| One 6-second clip with sound (Grok Imagine) | $0.29 |
| One picture | from $0.01 |
| A 3-scene video, pictures and clips | $0.90 |
| Five Shorts for the week | $5 to $10 |

Live prices for every model: [openbroll.com/price-index](https://openbroll.com/price-index) ([JSON](https://openbroll.com/price-index.json)).

## FAQ

<details><summary><b>Do I need an API key?</b></summary>

No. You sign in once when your agent first connects (OAuth). If you prefer keys, you can make one on openbroll.com.
</details>

<details><summary><b>What runs on my computer?</b></summary>

Two skills run something, one small Python file each. `b-roll` uses [ffmpeg](https://ffmpeg.org) to put shots over your video, and offers a free local transcriber if you have no captions. `short-form-studio` uses [ffmpeg](https://ffmpeg.org) and [Pillow](https://python-pillow.org) to join clips, add captions and draw frame sheets. The first run may download Pillow; your files never leave your computer. Without ffmpeg you still get the joined video, the voice and its caption file for your own editor.
</details>

<details><summary><b>Does it post for me?</b></summary>

No. Your agent hands you each video with its caption and hashtags, and you post it.
</details>

<details><summary><b>Can I use my own photos?</b></summary>

Yes, for effects, product photos and ads. Your agent gives you a private one-time upload link. Photos of people are used only after you confirm they are of you or of people who agreed. No celebrities.
</details>

<details><summary><b>Are the videos labelled as AI-made?</b></summary>

Yes. Every picture and video carries an AI-made label inside the file (IPTC, and C2PA content credentials).
</details>

<details><summary><b>Which models?</b></summary>

Video: Veo 3.1 Lite, Grok Imagine, Kling, MiniMax H3, Muse Video 2. Pictures: Nano Banana Pro, GPT Image 2, Seedream 5.5, Ideogram V3, Qwen-Image, FLUX.2. The skills pick the cheapest one that fits unless you name another.
</details>

<details><summary><b>What happens to my data?</b></summary>

These skills send no data of their own. What you make is yours to download, keep or delete. See [openbroll.com/privacy](https://openbroll.com/privacy) and the [acceptable use policy](https://openbroll.com/acceptable-use).
</details>

## Contributing

New skills, better prompts and fixes are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Each skill has a test task in [`evals/tasks.md`](evals/tasks.md).

## License

[Apache-2.0](LICENSE). The skills are free to use, copy and change. Renders run on OpenBroll and are paid per use after the free start.
