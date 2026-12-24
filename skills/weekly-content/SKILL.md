---
name: weekly-content
description: "Plan and make a week of short vertical videos for TikTok, Instagram Reels and YouTube Shorts from one sentence about a niche or business: hooks, captions, hashtags and the rendered MP4s, priced for the whole week first, with next week learning from views. Use when someone wants a content calendar, daily or weekly posts, a faceless channel, \"what should I post\", or a steady stream of Shorts for a brand."
---
# A week of posts

You do the thinking (niche, hooks, captions, days); OpenBroll makes the videos and keeps them.

If your client shows MCP prompts, the server's **content_system** prompt walks the same steps.

1. Ask three things only: what the channel or business is about, which platforms (TikTok, Reels, Shorts), and how many posts this week (3 to 7; 5 is a good start). Ask for a budget if they did not give one.
2. Call `list_formats` with `results: true` (what got views, theirs first, then everyone's) and `list_formats` alone (ready formats such as product reveal, POV, before/after, doorbell cam, tiny story, countdown).
3. Write the week. For each post: a day, a platform, a format, the subject, a hook for the first two seconds, a caption and 3 to 5 hashtags. Mix formats; lead with the ones that got views. Call `create_content_plan` (free).
4. Call `get_content_plan`: it prices the next step for the whole week. Tell the person the total and what their balance covers.
5. After a yes, run `render_content_plan` step by step: `pictures`, then `clips` once the pictures finish, then `video` (joining is free). Check `get_content_plan` between steps.
6. Hand back each post as: day, platform, video link, hook, caption, hashtags. Suggest they download the videos now.
7. Next week, ask how the posts did and save it with `record_post_results` (or read `get_post_stats` if they connected an account). The next plan leans on what worked.

Tools: `list_formats`, `create_content_plan`, `get_content_plan`, `render_content_plan`, `record_post_results`, `get_post_stats`, `get_balance`.

## What makes people stop and share
- **Open on the surprise.** The first frame is the most surprising moment, not the setup. Something changes in the first second.
- **Three openers:** a first frame that works on mute, a first spoken line, and on-screen text that adds to it.
- **Every beat has a job:** hook, setup, turn, payoff. Cut any beat without one.
- **Worth sending:** ask who someone would send this to, and why. Make that obvious.
- **Series beat one-offs:** a recurring character or format with a numbered title gives people a reason to follow. For a character people come back for, use the `character-series` skill.
- **Different every post:** a new situation each time, never one template with a word swapped; networks cut reach and earnings for look-alike, mass-produced videos.
- **Steady, not bursts:** 3-5 posts a week on the same days.
- **Show the work, earn the trust:** for each post, give the caption a line with the sentence that made it and its real price, and offer the full prompt for a pinned comment. People trust what they can remake.
- **Honest:** say it is made with AI in one line and tick the network's AI label (realistic AI videos without it lose reach on Instagram); never fake reviews, results or "real footage".

## Rules for every render
- **Connect first.** These skills use the OpenBroll MCP server at `https://openbroll.com/mcp/skills`. In Claude Code the plugin adds it: run `/mcp` and sign in. In other clients, add a connector with that URL. A new account starts with free credits; no API key is needed.
- **Price before spending.** Before anything renders, say what it costs in dollars (the tool's own quote, `estimate_cost` or `list_models`) and what the balance covers (`get_balance`). Start only after a yes, and pass the quoted credits as `confirm_credits` when a tool asks for it.
- **Stay inside the budget** the person gave you. If the plan costs more, say so and offer a smaller version (fewer posts, fewer scenes, or pictures only).
- **Running short?** If a tool says there are not enough credits, tell the person the balance, the shortfall and the link it gives to add credits. Nothing was spent.
- **People in photos:** use a photo of a person only after they confirm it is of them or of people who agreed (`consent: true`). Never a celebrity, a real creator or anyone who has not agreed. Made-up people are fine.
- **Results:** follow progress with `get_generation` (or `get_story`, `get_content_plan`); it says how long the model usually takes, so tell the person instead of guessing. Output links last 7 days: remind them to download what they keep. If a render fails, it costs nothing; say why in plain words and offer to try again.
