---
name: character-series
description: Create and run a series of short videos with the same made-up character every episode, the kind people follow and come back for - a character bible, a season arc, numbered episodes that each stand alone, cliffhangers and comment votes, with the same face, fur or look in every clip. For TikTok, Instagram Reels and YouTube Shorts. Use when someone wants a recurring character, an AI series or soap, a mascot channel, "episodes", a cult following, or asks why their AI clips don't build followers.
---
# Character series

One-off clips get views; a character people care about gets followers. Treat this as craft: the character, the story and the look are decided before anything renders.

## 1. The character bible (free, before any render)
Ask what the channel is about and who it's for, then write the bible with them:
- **Name and one-line want.** Something they chase every episode ("Biscuit the raccoon wants the parcel on the porch").
- **One flaw** that makes them fail in a funny or touching way, and one thing they'd never do.
- **A look you'd know in one frame:** one unmistakable mark (a torn ear, a red scarf, one blue paw), a fixed palette, and a silhouette that reads at phone size.
- **The world and its cast:** one setting that returns (a porch, a corner shop), and one or two side characters - a rival, a friend.
- **The frame:** a format people already know, with a twist (doorbell camera, nature documentary, cooking show, dating show, workplace drama). Borrowed formats are understood in a second.
Made-up characters only: no real people, celebrities, other creators' characters, brands or shows.

## 2. The season (free)
Plan 8-14 episodes as one arc: setup (1-3), a new character or problem (4-6), a midpoint twist, escalation, the payoff, a reveal. Then for every episode:
- **It must stand alone.** Most viewers land mid-series from their feed: open with a one-line "previously" in on-screen text and give each episode its own small payoff.
- **Different every time.** A new situation, place or problem each episode, never the same template with a word swapped. Platforms cut reach and earnings for mass-produced, look-alike videos (YouTube's inauthentic-content rule, Instagram's originality rules).
- **A numbered title:** "Night 6", "Ep 6", "Day 6 of ...". Same pattern every time.
- **End on a question.** A cliffhanger, or ask the comments to choose what happens next - then use the winning comment and say so in the next episode. Viewers who steer the story come back.
- **Worth sending:** say who someone would send this episode to, and why. Sends to friends are the main way a Reel reaches strangers.
Write each episode with the `beat-sheet` skill and score its opening with `hook-check`.

## 3. Make the character once
1. Make a clear reference picture of the character with `generate_image` (full body, plain background, the mark visible), shown before it renders with its price. Make two or three and let the person pick.
2. Save it with `create_character` (name, a one-line description with the mark and palette, the picked picture). Free.
3. Every scene starts from that character: `render_scene` with `character_id` for each shot's picture, then `animate_image` (or `create_story` with `character_id`) for the clip. Never re-describe the character from scratch in a new prompt; that is how looks drift.
Check every episode before it goes out: same mark, same colours, same size against the world. If it drifted, redo that shot, don't post it.

## 4. Make each episode
- 3-5 shots joined into one video (`create_story` with `character_id` and one paragraph per shot, then `render_story`): pictures, clips, film. Say the whole episode's price first and stay inside the person's budget.
- Use a clip model with sound and describe the sounds (footsteps on wet steps, a door creak). Silence where sound is expected loses people.
- Describe how the character touches the world (paws on the step, a shadow under the porch light) so they don't look pasted in.
- Make two takes of the key shot when the budget allows, and keep the one worth sending to a friend.

## 5. Post and learn
- Post 3-5 episodes a week on the same days. Steady beats bursts.
- Caption: the numbered title, the question, 3-5 hashtags. Tick the network's AI label (realistic AI content without it loses reach on Instagram) and say it's made with AI in one line.
- Group episodes in the platform's series or playlist feature where it has one.
- After a week, save each episode's views with `record_post_results` (or read `get_post_stats`) and lean the next episodes into what was shared most.

Tools: `generate_image`, `create_character`, `list_characters`, `render_scene`, `animate_image`, `create_story`, `render_story`, `get_story`, `record_post_results`, `get_post_stats`, `get_balance`.

## Rules for every render
- **Connect first.** These skills use the OpenBroll MCP server at `https://openbroll.com/mcp/skills`. In Claude Code the plugin adds it: run `/mcp` and sign in. In other clients, add a connector with that URL. A new account starts with free credits; no API key is needed.
- **Price before spending.** Before anything renders, say what it costs in dollars (the tool's own quote, `estimate_cost` or `list_models`) and what the balance covers (`get_balance`). Start only after a yes, and pass the quoted credits as `confirm_credits` when a tool asks for it.
- **Stay inside the budget** the person gave you. If the plan costs more, say so and offer a smaller version (fewer posts, fewer scenes, or pictures only).
- **Running short?** If a tool says there are not enough credits, tell the person the balance, the shortfall and the link it gives to add credits. Nothing was spent.
- **People in photos:** use a photo of a person only after they confirm it is of them or of people who agreed (`consent: true`). Never a celebrity, a real creator or anyone who has not agreed. Made-up people are fine.
- **Results:** follow progress with `get_generation` (or `get_story`, `get_content_plan`); it says how long the model usually takes, so tell the person instead of guessing. Output links last 7 days: remind them to download what they keep. If a render fails, it costs nothing; say why in plain words and offer to try again.
