---
name: short-form-studio
description: Use when someone wants a finished short vertical video or a plan for them and has not named one exact tool - "make me a TikTok", "I need Reels for my shop", "grow my page", "narrated Short with captions", "turn this long video into Shorts", "which OpenBroll tool should I use" - or when a clip came out looking fake, glitchy, silent or without captions. TikTok, Instagram Reels, YouTube Shorts.
---
# Short-form studio

Work back from what the video must do for the person, pick one workflow, check cheap things before paying for dear ones, and hand over a file they can post.

## 1. Name the outcome
Say it back in one line: who watches, what they should do after, by when, and the budget. Ask only for what is missing, in one message. For something being sold, also ask what is true (price, material, offer, how to buy), because nothing else may be claimed.

| They want | Workflow in [references/workflows.md](references/workflows.md) | Or the skill |
|---|---|---|
| Buyers for a product or shop | A. Product ad | `ugc-style-ad`, `product-photos` |
| Followers who come back | B. Series with a character | `character-series` |
| To explain or tell something, with a voice (made, or their own recording) | C. Narrated Short | `script-writer` |
| Reach from a quick funny or odd clip | D. Found footage or tiny story | `faceless-shorts` |
| "One like this" (a post, a trend) | E. Their version of a post | `copy-a-post` |
| Shots over a video they filmed of someone talking | | `b-roll` |
| Shorts out of a podcast, talk or stream | F. Cut a long video | |
| A steady week | G. Week plan | `weekly-content` |
| A presenter on camera, or another language | H. Talking and dubbing | |

One idea first, then the week. Finish and watch one video (or one ad scene with its two or three openings) before making seven.

## 2. Send the plan and wait for the yes
Before the first paid call, send one message in this shape. Planning tools (`list_*`, `get_*`, `estimate_cost`, `create_story`, `create_content_plan`, `write_script`) are free, so use them to fill it in.

```
Goal: <who, and what they do next>
The video: <one sentence a friend would repeat>, <seconds>, <platform>
Opens on: <first frame, already moving> | says: <first line, or none> | on screen: <words>
Beats: <3-6 short lines, each with its job: hook, setup, turn, payoff>
Send-worthy because: <who sends it to whom>
Cost: pictures $x + clips $x + voice $x = $total; $x kept back for one redo. Balance covers it: yes/no
```

A budget in the request ("$5, you decide") sets the ceiling. It is not the yes to this plan: send the plan, then wait. One yes covers that whole total, so do not ask again at each step, except where a workflow has them choose a picture (show it; if they said "you pick", pick and say why). Anything above it needs a new yes.

If the yes comes back without the facts you asked for, use only what the picture or their own words show, leave the rest out, and list each gap in the hand-over. Never fill one in.

## 3. Make it in this order
Each step is cheaper than the next, so faults are caught where they cost least.

1. **Words.** Script, hook, on-screen lines. Check facts someone could look up. Free.
2. **Voice**, if there is one. Its real length and its caption file set the length of every shot. Never render clips first and squeeze a voice in after.
3. **Pictures**, one per shot, written by the shot recipe in [references/shots.md](references/shots.md). For a full run with its real prompts, faults and cost, read [references/worked-example.md](references/worked-example.md).
4. **Look at every picture** at full size, against the list in shots.md, then all of them side by side. Redo a picture here, not the clip.
5. **Clips** from the pictures that passed. Use a model with sound unless a voice covers it all. Give each clip an effort and a turn, not a pose.
6. **Check every clip**: `uv run scripts/short.py check clip1.mp4 clip2.mp4`, then open the frame sheets it draws and look. It samples 8 frames a second because most faults last under half a second.
7. **Finish.** `render_story` step `film` joins clips for free and keeps the AI label inside the file: use it when nothing goes on top. For a voice, captions or a hook on screen, use `uv run scripts/short.py finish plan.json out.mp4`. The plan format is at the top of the script.
8. **Check the finished file** the same way, once as a stranger with the sound off. Words or a surprise in the first frame; every shot gone once its action lands. Cutting is free, so cut before paying for a redo.

`scripts/` is inside this skill's own folder; run it by its full path. It needs ffmpeg and runs only on this computer. Without a shell (Claude app, ChatGPT), hand over the joined film, the voice file, its .vtt captions and the on-screen lines with times, for an editor such as Edits or CapCut.

If you cannot see pictures or hear sound yourself, say which checks the person must do. Never report a check you did not do.

## 4. Hand over
Give these, in this order:
1. The file (or link), its length, and what it cost.
2. **Post it with:** a caption whose first line is the hook, 3-5 plain hashtags, a cover frame time, and "Turn on the AI label". A file finished with `short.py` lost the label inside it, so the network's switch is the only one left.
3. **You should check:** faults you saw and left, claims you could not verify, anything not listened to.
4. **Next:** the one thing to compare next time (usually the opening), and when to bring the numbers back.

Output links last 7 days, so save the files.

## 5. Learn from the numbers
Read `get_post_stats` if an account is connected; otherwise ask, and save them with `record_post_results` for posts in a content plan. Judge against that account's own usual views, not a viral post.

| What the numbers say | Change next time |
|---|---|
| People leave in the first 3 seconds | The first frame and line; keep the rest |
| They stay, then drop in the middle | Cut the beat where they leave |
| Watched to the end, few sends | The idea: who would send it, and why? |
| Many views, few follows | Make it a series with a next episode |
| Views and follows, no sales | Say what it is and how to buy, on screen |

Fewer than about five posts is a hint, not a result. Say so.

## Never
- Fake reviews, results, customers, urgency, or "real footage". A doorbell clip is a style, and the caption says it is made with AI.
- Real people without their agreement; celebrities, brands, shows, songs or another creator's words.
- A promise of views, followers or income.
- Posting for them. They press post.

## Rules for every render
- **Connect first.** These skills use the OpenBroll MCP server at `https://openbroll.com/mcp/skills`. In Claude Code the plugin adds it: run `/mcp` and sign in. In other clients, add a connector with that URL. A new account starts with free credits; no API key is needed.
- **Price before spending.** Before anything renders, say what it costs in dollars (the tool's own quote, `estimate_cost` or `list_models`) and what the balance covers (`get_balance`). Start only after a yes, and pass the quoted credits as `confirm_credits` when a tool asks for it.
- **Stay inside the budget** the person gave you. If the plan costs more, say so and offer a smaller version (fewer posts, fewer scenes, or pictures only).
- **Running short?** If a tool says there are not enough credits, tell the person the balance, the shortfall and the link it gives to add credits. Nothing was spent.
- **People in photos:** use a photo of a person only after they confirm it is of them or of people who agreed (`consent: true`). Never a celebrity, a real creator or anyone who has not agreed. Made-up people are fine.
- **Results:** follow progress with `get_generation` (or `get_story`, `get_content_plan`); it says how long the model usually takes, so tell the person instead of guessing. Output links last 7 days: remind them to download what they keep. If a render fails, it costs nothing; say why in plain words and offer to try again.
