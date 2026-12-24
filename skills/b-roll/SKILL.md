---
name: b-roll
description: Use when someone already has footage of a person talking (a talking head, podcast, vlog, course, interview, webinar or voice-over edit) and wants B-roll, cutaways or shots over it - "add B-roll to this", "make B-roll for my script", "my video is just my face", "cover this jump cut", "fill the gaps in my edit" - or wants it done the same way for every video they make.
---
# B-roll for a video they already have

Their video stays as it is: same words, same sound, same length. You choose the moments, make a shot for each, and put them over the picture. Hand back either one finished file or the separate shots for the editor they already use.

## 1. Get three things
1. **The video**, or only its script if it is not filmed yet.
2. **The words with times.** Use a caption file they have (.srt or .vtt from CapCut, Premiere, YouTube, Descript or Riverside). None? Offer free, local transcription and say that it downloads a speech model the first time: `uvx --from openai-whisper whisper talk.mp4 --model base --output_format srt`. With no shell, ask them to paste the transcript with times. Never guess a time. Captions time whole lines; for the word itself use word times (`--word_timestamps True` with Whisper), or work it out from its place in the line and check the frame.
3. **Where it goes next:** a finished file, shots for their editor, or both. If they edit in CapCut, Premiere, Resolve or Final Cut, give them the shots.

Ask for whatever is missing in one message. Only a voice recording, with no picture at all? That is `short-form-studio`, workflow C.

## 2. Pick the moments (free)
Read the whole transcript first. A line earns a shot when the viewer would want to **see** it:
- a thing, place or action they name ("we roast it in the back room");
- a comparison or a change ("it used to take a week");
- a jump cut that needs hiding.

Leave their face on screen for the opening line, for feelings and opinions, for jokes, and for the last line that asks for something.

- Each shot 1.5 to 3 seconds as a rule, starting on the word it shows, not before it.
- Two or three quick shots may run straight on when a line lists things. After that, their face for at least 3 seconds. Their face holds at least half the video.
- About one shot every 8 to 10 seconds in a Short, every 20 to 30 seconds in a long video.
- Show the thing itself, not a symbol for it. "We lost customers" is an empty shop at noon, not a falling arrow.

- Under 15 seconds: one or two moments, down to 0.8 seconds each if the line is quick. Keep the face for the first and last line.
- Nothing worth showing in a line? Leave it. Fewer shots that fit beat more that nearly fit, so say so.

**Their own first.** Ask what footage or photos they already have of the real thing, and look at every file they give you before you plan. Theirs beats ours for their product, their shop, their work and themselves.

## 3. Send the list and one price, then wait
If nothing new has to be made, there is no price: show the list and carry on. A budget is not a yes; a clear "go ahead, you pick" for free shots is.

```
| At | They say | Shot | From |
|---|---|---|---|
| 0:12.4 | "we roast it in the back room" | beans tumbling in a drum roaster, close, warm light | new clip |
| 0:31.0 | "that's our first shop" | their own photo, slow push in | theirs, free |

New clips: N x $x = $total. Balance covers it: yes/no
```
Ways to pay less, in this order: use their footage; use `list_saved` (kind `renders`) for something they already made; take two moments from one clip (a 6 or 8 second clip has two or three usable parts); make a picture instead of a clip where nothing needs to move, because the script gives pictures a slow push in.

## 4. Make the shots
- Take the shape from the video: `ratio` 9:16 for vertical, 16:9 for wide.
- One look for all of them. Look at a frame of their video and end every prompt with the same few words for its light and colour ("soft window light, natural colours, handheld").
- One subject, one movement, no words in the picture, nobody facing the camera. A second face speaking fights with theirs.
- Make the first one, show it, then start the rest together (`generate_image` or `generate_video`, `get_generation` with `wait_seconds`). Download each one: links last 7 days.

## 5. Put them in
Write `plan.json` (its format is at the top of the script), then run it from this skill's own folder. It needs ffmpeg and Python, and sends nothing anywhere.

```bash
python3 scripts/broll.py check plan.json
python3 scripts/broll.py cut plan.json finished.mp4     # one file, their sound untouched
python3 scripts/broll.py parts plan.json shots/         # or: trimmed shots named by the time they go in
```
A long video takes a while (20 minutes at 720p took about 3 on a laptop): run it in the background and say so, or hand over the parts. Open the sheet that `cut` draws. Every row must go face, shot, shot, shot, face (or straight into the next shot). Set `"ai": false` in the plan on footage they shot. Then look at each new shot closely: hands, faces, labels and anything that changes halfway.

No shell (Claude app, ChatGPT)? Give them the links and the table with the start time and length of each shot.

## 6. Hand over
The file or folder, what it cost, the table of what went where, and, if any shot is AI-made: "Turn on the AI label when you post." Name any shot you are unsure of.

**If they make videos regularly,** offer to save a `b-roll.md` beside their videos: shape, look words, how often, finished file or shots, budget for each video, and what they already have. Read it first next time, so that all they send is the video and a yes to the price.

## Never
- AI shots passed off as proof: their results, their customers, their real shop, news, an event, a before and after. Use real footage or leave the face on.
- A made-up picture of a real person, or of their product looking different from what a buyer gets.
- A change to their words, their sound or their pace without being asked.

## Rules for every render
- **Connect first** (not needed when every shot is their own). These skills use the OpenBroll MCP server at `https://openbroll.com/mcp/skills`. In Claude Code the plugin adds it: run `/mcp` and sign in. In other clients, add a connector with that URL. A new account starts with free credits; no API key is needed.
- **Price before spending.** Before anything renders, say what it costs in dollars (the tool's own quote, `estimate_cost` or `list_models`) and what the balance covers (`get_balance`). Start only after a yes, and pass the quoted credits as `confirm_credits` when a tool asks for it.
- **Stay inside the budget** the person gave you. If the plan costs more, say so and offer a smaller version (fewer posts, fewer scenes, or pictures only).
- **Running short?** If a tool says there are not enough credits, tell the person the balance, the shortfall and the link it gives to add credits. Nothing was spent.
- **People in photos:** use a photo of a person only after they confirm it is of them or of people who agreed (`consent: true`). Never a celebrity, a real creator or anyone who has not agreed. Made-up people are fine.
- **Results:** follow progress with `get_generation` (or `get_story`, `get_content_plan`); it says how long the model usually takes, so tell the person instead of guessing. Output links last 7 days: remind them to download what they keep. If a render fails, it costs nothing; say why in plain words and offer to try again.
