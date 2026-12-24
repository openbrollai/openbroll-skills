# Workflows: the OpenBroll tools, in order

Free steps are marked (free). Every paid step comes after the one yes in step 2 of the skill. Call `list_models` for today's prices and lengths; never quote one from memory.

**In all of them:** `get_balance` and the free planning calls first; `get_generation` with `wait_seconds` to follow a render (its argument is `id`); start independent renders together and wait once. A clip much shorter than the model's length, or not vertical when you asked for it, is a fault: do not post it or build on it, say so, and redo it from the money kept back. If several fail alike, stop and tell the person instead of paying again.

A clip made from a picture keeps that picture's shape, so make the picture 9:16.

## A. Product ad: buyers
1. The product photo: `list_saved` (kind `renders`), or `create_upload_link` for a photo on their computer. Is it the real product, label included? If it is an AI picture, ask before selling with it.
2. Agree up to 3 hooks that each say something different and true: the problem, the detail, the occasion. Three wordings of one idea is one test, not three.
3. `make_ad_scene` with a format and place. Look at it: label word by word, size, shadow where it stands. Redo now if wrong, because every clip copies it.
4. `make_ad_clips` with the hooks. Same scene, different first line, so the numbers show which line works.
5. Put each hook on screen with `short.py`; most people meet it with the sound off. Say what it is and how to buy in the last two seconds, with a caption at exact times: `"captions": [{"start": 6, "end": 8, "text": "Lavender soy candle. Link in bio"}]`. Only true words.
- A person holding it: `generate_image` of a made-up person from text, then `make_ad_scene` with format `creator`. Never present them as a customer.
- Only stills needed: `list_templates` (packshot, lifestyle, nine angles), then `use_template`.

## B. Series: followers
1. The character on paper (free): a want, a flaw, one small mark, one place, a face people like. Then 4-8 episodes, each a different situation, and the season's question. For the plan's total, add up `list_models` prices: the reference pictures, then one picture and one clip per shot.
2. `generate_image` for the character: full body, plain background. Make 2-3 and let the person choose. This picture is in every episode.
3. `create_character` from the chosen one (free). If it is refused, use `edit_image` from the chosen picture for every shot instead (same picture model, same price), then `animate_image` on each.
4. `create_story` with `character_id` and one paragraph per shot (free, gives the price), then `render_story` `pictures`. Compare each with the chosen picture: mark, colours, size against something fixed.
5. `render_story` `clips`, check, then finish.
6. The episode has its own small ending **and** closes on a question for the comments. Number the title. Hand over the next three episode ideas.
- One bad shot: `render_scene` or `animate_image` on that shot alone, then join with `short.py`. Never redo the whole story.

## C. Narrated Short: explain or tell
1. Script (free): your own, or `write_script`. About 2.5 spoken words a second, so 20 seconds is about 50 words. Open on the surprising fact, not the question about it. Check the facts, and rewrite a draft that only repeats the idea.
2. `make_voiceover`, whole script in one call. `get_generation` returns **two files: the MP3 and a .vtt with captions timed from the voice.** Download both, and check that the captions say what the script says. If the voice runs more than a few seconds off the plan, change the number of shots within the agreed total, or ask.
   **Their own recording instead** (a voice memo, a podcast cut)? Skip the script and `make_voiceover`: it goes in as `voice`, any format ffmpeg reads. Use its .srt or .vtt as `vtt`; with none, the free local transcriber in the `b-roll` skill makes one. Never change or re-voice their words without being asked.
3. Read the .vtt times. Give each sentence its own shot, as long as that sentence. A sentence longer than the clip model's length gets two shots.
4. The same person, animal or object in several shots? Make it once and save it, as in B steps 2-3, and put that picture in the plan's price. Then `create_story` with one paragraph per shot (free), then `pictures`, look, `clips`, check.
5. `short.py finish` with `voice`, `vtt`, a `hook`, and each clip's `end` set to its sentence's length. No tool of OpenBroll's joins a voice to clips: this step does it.

## D. Found footage and tiny stories: reach
1. `list_formats` (free). Doorbell, CCTV, dashcam and trail cam want one place, one animal or made-up person, one surprise.
2. `create_story` with `format_id` and `subject` (free), then pictures, look, clips, check, `film`.
3. For one single shot, `generate_video` alone is cheaper. Make two and keep the better when the budget allows.
4. Ask for "a clean picture with no on-screen display or timestamp"; otherwise the model draws noise where the readout would be.

## E. Their version of a post
`make_one_like_this` with how the post is made (or a screenshot `upload_id`, or a `trend_id` from `list_formats`) and their `subject` (free, returns a story). Then as D. Structure and style only, never the original's words, faces or footage.

## F. Shorts from a long video
1. They upload it at openbroll.com/clips (a file they own, kept 7 days).
2. `list_clip_sources` (free) for its length and price, then `clip_video`, then `get_clips`. These come back vertical, captioned and with a hook line, so no finishing is needed.
3. Watch each: does it make sense to someone who never saw the rest? Drop the ones that don't, even if paid for.

## G. A week
`get_post_stats`, `list_formats` (and again with `results: true`), `create_content_plan` (all free); one yes for the week; `render_content_plan` `pictures`, look at all of them, `clips`, `video`. Keep about one post in four for something new. Every post is a different situation, never one template with a word changed.

## H. Talking and dubbing
- **Presenter:** `generate_image` of a made-up person from text (face to camera, head and shoulders, plain light), `make_voiceover`, then `make_talking_video`. Priced per second of voice, so cut words first.
- **Another language:** translate the script to about the same length, `make_voiceover`, then `edit_clip` with `action: dub`.

## Small fixes
| Problem | Tool |
|---|---|
| Silent clip of things (rain, traffic, a door) | `edit_clip` `add_sound`. Not when a mouth is visible: it guesses a voice |
| Clip ends too soon | `edit_clip` `extend` (clips made on Grok Imagine or Veo 3.1 Lite) |
| Right motion, wrong look | `edit_clip` `restyle` (the result has no sound) |
| Soft picture on a big screen | `edit_clip` `sharpen`, last, on the keeper only |
| Wrong shape | `edit_image` with an expand preset, before animating |
| Template result not right | `redo_template` (once, free) |
