---
name: faceless-shorts
description: "Make faceless YouTube Shorts, TikToks and Reels with OpenBroll from ready formats that need nobody on camera: doorbell and CCTV clips, dashcam and trail-cam moments, tiny five-scene stories, countdowns, myth vs fact, explainers, quotes and satisfying loops. Use when someone wants a faceless channel, viral-style clips without showing their face, or a quick format to fill a posting schedule."
---
# Faceless Shorts

1. Ask what the channel is about and pick a format with them. Call `list_formats` (family `viral`) and offer three that fit, for example:
   - **Found footage:** `doorbell_cam`, `cctv_cam`, `dashcam`, `trail_cam`, `bodycam`. Funny or sweet moments with animals or made-up people.
   - **Tiny stories:** `story_5`, `mini_trailer`, `nursery_rhyme`.
   - **Lists and facts:** `countdown`, `three_things`, `myth_fact`, `explainer_3d`, `quote_video`.
   - **Calm loops:** `satisfying_loop`, `asmr_macro`, `time_lapse`, `nature_clip`.
2. Call `create_story` with `format_id` and a one-line `subject` ("a raccoon delivers a pizza"). Add a `look` from `list_formats` if they want a style. It is free and returns the scenes and the price.
3. Say the price. After a yes, `render_story` step `pictures`, then `clips`, then `film` (free). Check `get_story` between steps.
   - After `pictures`, look at every picture before paying for clips: sizes that match the story, no writing or logos that crept in. Redo a picture rather than a clip.
   - After `clips`, step through each clip at 8 frames a second or more before `film`. Found-footage formats sometimes get a burst of noise or text over the picture, and characters can grow or shrink for a second. Redo that clip (price first) or trim the broken seconds in an editor; a trimmed file needs the network's own AI label ticked when posting.
4. Hand back the video link with a hook and caption. Offer to turn it into a week with the `weekly-content` skill.

People in these formats are always made up. No real people, brands or shows.

Tools: `list_formats`, `create_story`, `render_story`, `get_story`.

## Already have a script, beat table or teardown?

Many people plan reels with other skills (a reel analyzer, a hook writer, a reel builder) that end in a table like `| # | spoken line | on-screen text | visual | secs |` and the words "film this". Nothing needs filming here:

1. Take only the **visual** column. Write each row as one plain scene sentence: what is in frame, what moves, the light. Drop real people, brands and logos; say "unbranded".
2. Call `create_story` with `script` set to those sentences, one paragraph per row (up to 12), and `title`. Say the price.
3. After a yes, render as above. The spoken lines and on-screen text stay with the person: they go on top in their editor (Edits, CapCut), with captions and music.

If they bring someone else's reel, copy its structure, never its words, people or footage.

## What makes people stop and share
- **Open on the surprise.** The first frame is the most surprising moment, not the setup. Something changes in the first second.
- **Three openers:** a first frame that works on mute, a first spoken line, and on-screen text that adds to it.
- **Every beat has a job:** hook, setup, turn, payoff. Cut any beat without one.
- **Worth sending:** ask who someone would send this to, and why. Make that obvious.
- **Series beat one-offs:** a recurring character or format with a numbered title gives people a reason to follow. For a character people come back for, use the `character-series` skill.
- **Different every post:** a new situation each time, never one template with a word swapped; networks cut reach and earnings for look-alike, mass-produced videos.
- **Steady, not bursts:** 3-5 posts a week on the same days.
- **Honest:** say it is made with AI in one line and tick the network's AI label (realistic AI videos without it lose reach on Instagram); never fake reviews, results or "real footage".

## Rules for every render
- **Connect first.** These skills use the OpenBroll MCP server at `https://openbroll.com/mcp/skills`. In Claude Code the plugin adds it: run `/mcp` and sign in. In other clients, add a connector with that URL. A new account starts with free credits; no API key is needed.
- **Price before spending.** Before anything renders, say what it costs in dollars (the tool's own quote, `estimate_cost` or `list_models`) and what the balance covers (`get_balance`). Start only after a yes, and pass the quoted credits as `confirm_credits` when a tool asks for it.
- **Stay inside the budget** the person gave you. If the plan costs more, say so and offer a smaller version (fewer posts, fewer scenes, or pictures only).
- **Running short?** If a tool says there are not enough credits, tell the person the balance, the shortfall and the link it gives to add credits. Nothing was spent.
- **People in photos:** use a photo of a person only after they confirm it is of them or of people who agreed (`consent: true`). Never a celebrity, a real creator or anyone who has not agreed. Made-up people are fine.
- **Results:** follow progress with `get_generation` (or `get_story`, `get_content_plan`); it says how long the model usually takes, so tell the person instead of guessing. Output links last 7 days: remind them to download what they keep. If a render fails, it costs nothing; say why in plain words and offer to try again.
