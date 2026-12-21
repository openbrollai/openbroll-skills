---
name: ai-video-generation
description: Generate short AI videos through OpenBroll: Grok Imagine, Veo 3.1, Kling 3.0, Seedance 2.0, MiniMax and more from one balance, text-to-video or a picture brought to life, vertical for TikTok, Reels and Shorts by default, with the dollar price shown before every clip. Use when someone asks for an AI video, a clip, a b-roll shot, image-to-video or animating a picture.
---
# AI video generation

1. Call `list_models` for the video models and their prices. The summary says the length and whether the clip has sound; quote both.
2. From text: `generate_video` with a prompt describing the subject, the motion and the setting. Use `aspect_ratio: "9:16"` for TikTok, Reels and Shorts unless they ask otherwise. Unless they name a model, start with the cheapest one with sound (Grok Imagine, about $0.29 for 6 seconds). Add a `camera` move if they want one (no price change).
3. From a picture: make or pick a finished picture first (`generate_image` or `list_library`), then `animate_image` with the motion to add. The clip keeps the picture's shape and lighting.
4. Always quote the price and get a yes before starting; pass `confirm_credits`.
5. Clips take one to three minutes: use `get_generation` (it waits up to 20 seconds per call) and tell the person it is still working.

For a video of several scenes joined into one, use the `faceless-shorts` or `ugc-style-ad` skill instead; for a week of posts, `weekly-content`.

## Rules for every render
- **Connect first.** These skills use the OpenBroll MCP server at `https://openbroll.com/mcp/skills`. In Claude Code the plugin adds it: run `/mcp` and sign in. In other clients, add a connector with that URL. A new account starts with free credits; no API key is needed.
- **Price before spending.** Before anything renders, say what it costs in dollars (the tool's own quote, `estimate_cost` or `list_models`) and what the balance covers (`get_balance`). Start only after a yes, and pass the quoted credits as `confirm_credits` when a tool asks for it.
- **Stay inside the budget** the person gave you. If the plan costs more, say so and offer a smaller version (fewer posts, fewer scenes, or pictures only).
- **Running short?** If a tool says there are not enough credits, tell the person the balance, the shortfall and the link it gives to add credits. Nothing was spent.
- **People in photos:** use a photo of a person only after they confirm it is of them or of people who agreed (`consent: true`). Never a celebrity, a real creator or anyone who has not agreed. Made-up people are fine.
- **Results:** follow progress with `get_generation` (or `get_story`, `get_content_plan`); it says how long the model usually takes, so tell the person instead of guessing. Output links last 7 days: remind them to download what they keep. If a render fails, it costs nothing; say why in plain words and offer to try again.
