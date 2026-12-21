---
name: ugc-style-ad
description: Make a short UGC-style or product video ad (9:16, a few scenes) with OpenBroll from a product description, priced for the whole ad before anything renders. Use when someone wants a TikTok or Reels ad, a product reveal video, a creator-style ad, a 15-second promo or B-roll for a product.
---
# UGC-style ad in a few scenes

Builds a short vertical ad as a storyboard, renders pictures then clips, and joins them into one MP4.

1. Ask what the product is (one line, e.g. "a matte black water bottle"), who it is for, and the platform. Default shape is 9:16.
2. Call `list_formats` and pick an ad format (for example the product reveal, problem to solution, or a UGC-style ad with a **fictional** person). Never imitate a real creator or celebrity.
3. Call `create_story` with `format_id` and `subject` (and a `look` if they have a brand style). Creating the story is free.
4. Call `get_story`: it says what each step costs. Tell the person the total for pictures plus clips before anything starts.
5. After a yes, call `render_story` step `pictures`, then when those finish step `clips`, then step `film` to join them (joining is free). Use `get_story` between steps.
6. Hand back the joined video link and suggest a caption and first-line hook.

Clips on the cheaper video model have no sound; most creators add a trending sound in TikTok or Reels. If they need sound in the clip itself, pick a model whose `list_models` summary says "with sound" and show the higher price.

## Rules for every render
- **Connect first.** These skills use the OpenBroll MCP server at `https://openbroll.com/mcp/skills`. In Claude Code the plugin adds it: run `/mcp` and sign in. In other clients, add a connector with that URL. A new account starts with free credits; no API key is needed.
- **Price before spending.** Before anything renders, say what it costs in dollars (the tool's own quote, `estimate_cost` or `list_models`) and what the balance covers (`get_balance`). Start only after a yes, and pass the quoted credits as `confirm_credits` when a tool asks for it.
- **Stay inside the budget** the person gave you. If the plan costs more, say so and offer a smaller version (fewer posts, fewer scenes, or pictures only).
- **Running short?** If a tool says there are not enough credits, tell the person the balance, the shortfall and the link it gives to add credits. Nothing was spent.
- **People in photos:** use a photo of a person only after they confirm it is of them or of people who agreed (`consent: true`). Never a celebrity, a real creator or anyone who has not agreed. Made-up people are fine.
- **Results:** follow progress with `get_generation` (or `get_story`, `get_content_plan`); it says how long the model usually takes, so tell the person instead of guessing. Output links last 7 days: remind them to download what they keep. If a render fails, it costs nothing; say why in plain words and offer to try again.
