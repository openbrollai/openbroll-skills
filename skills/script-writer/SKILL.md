---
name: script-writer
description: "Write a script for a short vertical video (15, 30 or 60 seconds) with OpenBroll: a hook for the first two seconds, a few beats and the words read aloud, then turn it into a voiceover or a video. Use when someone wants a TikTok, Reel or Shorts script, a hook, a voiceover script, or help turning an idea into a short video."
---
# Script writer

1. Ask for the idea in one line, the length (15, 30 or 60 seconds) and a tone (friendly, funny, excited, calm, serious).
2. Call `write_script` with `idea`, `seconds` and `tone`. It is free and returns a hook, 2 to 6 beats (what the viewer sees) and the words read aloud.
3. Show the script. Offer to tighten the hook: the first two seconds decide whether people keep watching.
4. Then offer what comes next:
   - **A video:** `create_story` with one paragraph per beat as `script`, then `render_story` (pictures, clips, film), price first.
   - **A voiceover:** `make_voiceover` with the spoken words (priced first).
   - **A presenter reading it:** `make_talking_video` with a made-up person's picture and the voiceover (priced per second, said first).

Tools: `write_script`, `create_story`, `render_story`, `get_story`, `make_voiceover`, `make_talking_video`.

## What makes people stop and share
- **Open on the surprise.** The first frame is the most surprising moment, not the setup. Something changes in the first second.
- **Three openers:** a first frame that works on mute, a first spoken line, and on-screen text that adds to it.
- **Every beat has a job:** hook, setup, turn, payoff. Cut any beat without one.
- **Worth sending:** ask who someone would send this to, and why. Make that obvious.
- **Series beat one-offs:** a recurring character or format with a numbered title gives people a reason to follow.
- **Honest:** say it is made with AI in one line, tick the network's AI label, never fake reviews, results or "real footage".

## Rules for every render
- **Connect first.** These skills use the OpenBroll MCP server at `https://openbroll.com/mcp/skills`. In Claude Code the plugin adds it: run `/mcp` and sign in. In other clients, add a connector with that URL. A new account starts with free credits; no API key is needed.
- **Price before spending.** Before anything renders, say what it costs in dollars (the tool's own quote, `estimate_cost` or `list_models`) and what the balance covers (`get_balance`). Start only after a yes, and pass the quoted credits as `confirm_credits` when a tool asks for it.
- **Stay inside the budget** the person gave you. If the plan costs more, say so and offer a smaller version (fewer posts, fewer scenes, or pictures only).
- **Running short?** If a tool says there are not enough credits, tell the person the balance, the shortfall and the link it gives to add credits. Nothing was spent.
- **People in photos:** use a photo of a person only after they confirm it is of them or of people who agreed (`consent: true`). Never a celebrity, a real creator or anyone who has not agreed. Made-up people are fine.
- **Results:** follow progress with `get_generation` (or `get_story`, `get_content_plan`); it says how long the model usually takes, so tell the person instead of guessing. Output links last 7 days: remind them to download what they keep. If a render fails, it costs nothing; say why in plain words and offer to try again.
