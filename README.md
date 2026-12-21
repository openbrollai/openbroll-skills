<h1 align="center">OpenBroll skills</h1>

<p align="center"><b>Say what your channel is about. Get a week of TikToks, Reels and Shorts.</b><br>
Agent skills that plan, script and make short vertical videos, for Claude, Claude Code, ChatGPT, Codex and any agent that speaks MCP.</p>

<p align="center">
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

## Quick start

**Claude Code**

```bash
/plugin marketplace add openbrollai/openbroll-skills
/plugin install openbroll@openbroll
```

Then run `/mcp` and sign in. No API key to copy.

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
| [`weekly-content`](skills/weekly-content/SKILL.md) | A week of posts planned around your niche: hooks, captions, hashtags and the videos themselves. Next week learns from your views. |
| [`copy-a-post`](skills/copy-a-post/SKILL.md) | Your own version of a post you like: the same kind of shot, pace and style, about your subject. Never their footage, words or faces. |
| [`faceless-shorts`](skills/faceless-shorts/SKILL.md) | Formats that work with nobody on camera: doorbell and CCTV clips, tiny stories, countdowns, explainers, quotes. |
| [`script-writer`](skills/script-writer/SKILL.md) | A 15, 30 or 60-second script with a hook for the first two seconds, then a voiceover or a video from it. |
| [`ugc-style-ad`](skills/ugc-style-ad/SKILL.md) | A vertical ad in a few scenes, joined into one video. |
| [`photo-to-video-effects`](skills/photo-to-video-effects/SKILL.md) | One photo into a snow globe, a happy dance, an action figure, an anime portrait, a royal pet and more. |
| [`product-photos`](skills/product-photos/SKILL.md) | A clean packshot, a lifestyle scene, nine angles or golden-hour light from one phone photo. |
| [`ai-video-generation`](skills/ai-video-generation/SKILL.md) | One clip from a sentence or a picture, on Veo, Kling, Seedance, Grok Imagine and more. |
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
  A[You: one sentence] --> B[Your agent + these skills]
  B -->|hooks, scenes, captions| C[OpenBroll over MCP]
  C --> D[Video and picture models]
  D --> E[Vertical MP4s with sound, ready to post]
```

The skills are plain Markdown. They teach your agent a good workflow: ask, plan, say the price, make, hand back. The rendering runs on [OpenBroll](https://openbroll.com), a hosted service with many video and picture models behind one balance, reached over MCP.

## What it costs

- **Free to start.** A new account gets free credits, enough for a first clip, and the first Kling Flash clip is free.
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

Video: Veo 3.1, Kling 3.0, Seedance 2.0, Grok Imagine, MiniMax, Wan, Muse Video 2. Pictures: Nano Banana Pro, GPT Image 2, Seedream 5.5, Ideogram V3, Qwen-Image, FLUX.2. The skills pick the cheapest one that fits unless you name another.
</details>

<details><summary><b>What happens to my data?</b></summary>

These skills send no data of their own. What you make is yours to download, keep or delete. See [openbroll.com/privacy](https://openbroll.com/privacy) and the [acceptable use policy](https://openbroll.com/acceptable-use).
</details>

## Contributing

New skills, better prompts and fixes are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Each skill has a test task in [`evals/tasks.md`](evals/tasks.md).

## License

[Apache-2.0](LICENSE). The skills are free to use, copy and change. Renders run on OpenBroll and are paid per use after the free start.
