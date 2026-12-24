---
name: copy-a-post
description: "Make your own version of a TikTok, Reel or Short you like with OpenBroll: from a link, a screenshot or a description, it matches the kind of shot, pace and style and makes a new video about your subject, priced before anything renders. Use when someone says \"make one like this\", shares a viral post they want to copy, or asks for a video in the style of a trend."
---
# Make one like this

Copies the structure and style of a post, never the post itself.

1. Ask for the post: a TikTok or YouTube link, a screenshot, or a sentence on how it is filmed (camera, subject, pace, style). Ask what their version is about ("my corner bakery").
2. For a screenshot from their computer, call `create_upload_link`, give them the link, and use the returned `upload_id`.
3. Call `make_one_like_this` with `link`, `upload_id` or `description`, plus `subject`. It is free: it picks the closest format and look and returns a hook, the scenes, the price and a story id. If a link gives too little, it says so: ask for a screenshot or a description.
4. Show the hook and scenes in two or three lines, and the price. Offer `week: true` if they want five posts in this style instead of one.
5. After a yes, `render_story` with step `pictures`, then `clips`, then `film` (free), checking `get_story` between steps. For a week, use `render_content_plan` instead.
6. Hand back the video link with a caption and hook they can post.

Never ask for or recreate the original's footage, voice, words, faces, logos or characters. If they ask for that, explain you make their own version in the same style.

Tools: `make_one_like_this`, `create_upload_link`, `render_story`, `get_story`, `render_content_plan`, `get_content_plan`.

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
