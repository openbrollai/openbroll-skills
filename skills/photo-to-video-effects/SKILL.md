---
name: photo-to-video-effects
description: "Turn one photo into a trending short clip or picture with OpenBroll templates: snow globe, happy dance, zoom out to space, confetti, holiday card, action figure, anime portrait, pro headshot, royal pet portrait. Use when someone wants an AI effect, a viral photo trend, a photo-to-video effect or a fun edit of their own photo or pet."
---
# Photo to video effects and templates

One photo in, a finished picture or short clip out, with the price on every choice.

1. Call `list_templates` (optionally a family: trending, holiday, portrait, pets, product). In-season templates come first. Show a short menu with each template's price.
2. Get the photo: a public https link (`image_url`), a finished picture from their library (`generation_id`), or a file sent with an upload link (`upload_id`). For a file on their computer, call `create_upload_link`, PUT the file to it (`curl -T photo.jpg "<link>"`) and pass the returned `upload_id`.
3. If the photo shows a person, ask them to confirm it is them or that everyone in it agreed. Only then pass `consent: true`. Never a celebrity, a public figure, or a child without a parent's agreement.
4. After a yes to the price, call `use_template`, then `get_generation` for the result.
5. Offer the next step: animate a picture result (`animate_image`) or try another template on the same photo.

## Rules for every render
- **Connect first.** These skills use the OpenBroll MCP server at `https://openbroll.com/mcp/skills`. In Claude Code the plugin adds it: run `/mcp` and sign in. In other clients, add a connector with that URL. A new account starts with free credits; no API key is needed.
- **Price before spending.** Before anything renders, say what it costs in dollars (the tool's own quote, `estimate_cost` or `list_models`) and what the balance covers (`get_balance`). Start only after a yes, and pass the quoted credits as `confirm_credits` when a tool asks for it.
- **Stay inside the budget** the person gave you. If the plan costs more, say so and offer a smaller version (fewer posts, fewer scenes, or pictures only).
- **Running short?** If a tool says there are not enough credits, tell the person the balance, the shortfall and the link it gives to add credits. Nothing was spent.
- **People in photos:** use a photo of a person only after they confirm it is of them or of people who agreed (`consent: true`). Never a celebrity, a real creator or anyone who has not agreed. Made-up people are fine.
- **Results:** follow progress with `get_generation` (or `get_story`, `get_content_plan`); it says how long the model usually takes, so tell the person instead of guessing. Output links last 7 days: remind them to download what they keep. If a render fails, it costs nothing; say why in plain words and offer to try again.
