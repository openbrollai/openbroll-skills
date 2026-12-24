---
name: ai-image-generation
description: "Generate images with AI through OpenBroll: Seedream 5.5, GPT Image 2, Ideogram V3 and Qwen-Image (words spelled right), Nano Banana Pro and FLUX.2 from one balance, the dollar price shown before every image. Use when someone asks Claude to generate, create or draw an image, picture, poster, thumbnail or illustration."
---
# AI image generation

1. Call `list_models` and pick by job: a quick draft (FLUX.2, the cheapest), words inside the picture (Ideogram V3, Qwen-Image or GPT Image 2), photoreal (Seedream 5.5), or the sharpest final and edits (Nano Banana Pro). Say which model and its price in dollars; the reply to `generate_image` says if a render was free.
2. Pick the shape from what the model offers (`aspect_ratio`: 9:16 for Reels, Stories, TikTok and Shorts covers; 4:5 feed; 1:1 square; 16:9 for YouTube thumbnails).
3. For more than one image, use `estimate_cost` for the total first.
4. After a yes, call `generate_image` with `confirm_credits` set to the quoted price, then `get_generation`.
5. To change a finished picture, use `edit_image` (by its generation id); for a sharper copy or a cut-out, `edit_image` with `action: upscale` or `remove_background`; to make it move, `animate_image`.

Write prompts as plain descriptions: subject, setting, light, style, shape. Never ask for a real person's likeness or another artist's protected characters.

## Rules for every render
- **Connect first.** These skills use the OpenBroll MCP server at `https://openbroll.com/mcp/skills`. In Claude Code the plugin adds it: run `/mcp` and sign in. In other clients, add a connector with that URL. A new account starts with free credits; no API key is needed.
- **Price before spending.** Before anything renders, say what it costs in dollars (the tool's own quote, `estimate_cost` or `list_models`) and what the balance covers (`get_balance`). Start only after a yes, and pass the quoted credits as `confirm_credits` when a tool asks for it.
- **Stay inside the budget** the person gave you. If the plan costs more, say so and offer a smaller version (fewer posts, fewer scenes, or pictures only).
- **Running short?** If a tool says there are not enough credits, tell the person the balance, the shortfall and the link it gives to add credits. Nothing was spent.
- **People in photos:** use a photo of a person only after they confirm it is of them or of people who agreed (`consent: true`). Never a celebrity, a real creator or anyone who has not agreed. Made-up people are fine.
- **Results:** follow progress with `get_generation` (or `get_story`, `get_content_plan`); it says how long the model usually takes, so tell the person instead of guessing. Output links last 7 days: remind them to download what they keep. If a render fails, it costs nothing; say why in plain words and offer to try again.
