---
name: product-photos
description: "Make e-commerce product photos from one product photo with OpenBroll: a clean white packshot, a lifestyle scene, nine angles in a grid, and golden-hour relighting, each priced before it runs. Use when someone wants product shots, packshots, listing photos, Amazon or Shopify images, or ad pictures of a product they sell."
---
# Product photos from one photo

Turns one photo of a product into the shots a store or ad needs.

1. Ask for the product photo as a **public https link** (`image_url`), or use a finished picture from their OpenBroll library (`generation_id`, see `list_saved`, kind `renders`). If the photo is a file on their computer, call `create_upload_link`, send the file with an HTTP PUT (for example `curl -T photo.jpg "<link>"`, if you can run commands; otherwise ask them to run it), and use the returned `upload_id`.
2. Call `list_templates` and pick the product family: `product-packshot` (white background), `product-lifestyle` (in use, in a real setting), `product-angles` (nine angles in one grid), `product-golden-hour` (warm relight), and `product-reveal` (a short clip).
3. Show the person the shots you suggest with each one's price and the total. A typical set is packshot + lifestyle + angles.
4. After a yes, call `use_template` for each one with the same image. A product photo needs no consent unless a person is in it.
5. Collect the results with `get_generation` and hand back each link with what it is for (listing, ad, social).

Tips: a clear, well-lit photo of the product alone gives the best results. The templates keep the product's shape, colours and text, and add no text or logo of their own.

## Rules for every render
- **Connect first.** These skills use the OpenBroll MCP server at `https://openbroll.com/mcp/skills`. In Claude Code the plugin adds it: run `/mcp` and sign in. In other clients, add a connector with that URL. A new account starts with free credits; no API key is needed.
- **Price before spending.** Before anything renders, say what it costs in dollars (the tool's own quote, `estimate_cost` or `list_models`) and what the balance covers (`get_balance`). Start only after a yes, and pass the quoted credits as `confirm_credits` when a tool asks for it.
- **Stay inside the budget** the person gave you. If the plan costs more, say so and offer a smaller version (fewer posts, fewer scenes, or pictures only).
- **Running short?** If a tool says there are not enough credits, tell the person the balance, the shortfall and the link it gives to add credits. Nothing was spent.
- **People in photos:** use a photo of a person only after they confirm it is of them or of people who agreed (`consent: true`). Never a celebrity, a real creator or anyone who has not agreed. Made-up people are fine.
- **Results:** follow progress with `get_generation` (or `get_story`, `get_content_plan`); it says how long the model usually takes, so tell the person instead of guessing. Output links last 7 days: remind them to download what they keep. If a render fails, it costs nothing; say why in plain words and offer to try again.
