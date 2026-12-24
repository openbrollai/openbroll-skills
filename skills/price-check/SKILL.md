---
name: price-check
description: "Check what an AI image or video would cost on OpenBroll before signing up: the dollar price per render for every model, at list price and on each plan. Works without an account. Use when someone asks how much an AI image or video costs, which model is cheapest on OpenBroll, or to compare plans."
---
# Price check (no account needed)

1. Fetch `https://openbroll.com/price-index.json`. Each row has the model, what one render is (`unit`), `usd_list`, `usd_by_payment` (per plan and for packs) and `usd_lowest`; video rows also have `usd_per_second_lowest`. `updated` says when prices last changed.
2. Answer with the models that fit the job, cheapest first, in dollars, and say these are OpenBroll's own prices on the date in `updated`.
3. For a whole project (for example 20 product photos and 5 clips), multiply and add it up, and say which plan or pack covers it.
4. If they want to go ahead, point them to the other OpenBroll skills (weekly-content, copy-a-post, faceless-shorts, ugc-style-ad, product-photos, photo-to-video-effects) or `https://openbroll.com/signin?src=skill-price-check`.

Do not claim OpenBroll is cheaper than another service unless you have checked that service's current price page.

## Rules for every render
- **Connect first.** These skills use the OpenBroll MCP server at `https://openbroll.com/mcp/skills`. In Claude Code the plugin adds it: run `/mcp` and sign in. In other clients, add a connector with that URL. A new account starts with free credits; no API key is needed.
- **Price before spending.** Before anything renders, say what it costs in dollars (the tool's own quote, `estimate_cost` or `list_models`) and what the balance covers (`get_balance`). Start only after a yes, and pass the quoted credits as `confirm_credits` when a tool asks for it.
- **Stay inside the budget** the person gave you. If the plan costs more, say so and offer a smaller version (fewer posts, fewer scenes, or pictures only).
- **Running short?** If a tool says there are not enough credits, tell the person the balance, the shortfall and the link it gives to add credits. Nothing was spent.
- **People in photos:** use a photo of a person only after they confirm it is of them or of people who agreed (`consent: true`). Never a celebrity, a real creator or anyone who has not agreed. Made-up people are fine.
- **Results:** follow progress with `get_generation` (or `get_story`, `get_content_plan`); it says how long the model usually takes, so tell the person instead of guessing. Output links last 7 days: remind them to download what they keep. If a render fails, it costs nothing; say why in plain words and offer to try again.
