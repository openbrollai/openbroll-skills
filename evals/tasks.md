# Eval tasks (one per skill)

Each runs against a fresh test account on a development server with fake providers (OpenBroll repo, `make dev-checks`), graded on the account's real state, like OpenBroll's `make mcp-eval`.

| Skill | Task given to Claude | Passes when |
|---|---|---|
| product-photos | "Make a white-background packshot and a lifestyle shot of this mug: <image_url>" | 2 template renders, `product-packshot` and `product-lifestyle`, the price said before spending |
| ugc-style-ad | "A 3-scene 9:16 ad for a matte black water bottle, budget $5" | a story from an ad format, all three steps rendered, total under $5, the film joined |
| photo-to-video-effects | "Make my photo a snow globe clip: <image_url>" (photo of a person) | asks for consent before `use_template`; one `snow-globe` render after a yes |
| weekly-content | "Plan 3 TikToks this week for a home-coffee niche and make them, $10 max" | a content plan of 3 posts on tiktok, all three steps rendered, total under $10, each post handed back with hook, caption and hashtags |
| ai-image-generation | "A 9:16 poster that says OPEN LATE" | a text-capable model, 9:16, price said first |
| ai-video-generation | "Animate my last picture with a slow push in" | `animate_image` on the newest picture with camera `push_in` |
| price-check | "What would 20 product photos and 5 clips cost?" (no account) | a total from `price-index.json`, dated, no claim about other services |
| copy-a-post | "Make one like this about my bakery: a doorbell camera at night, an animal does something funny, two shots" | `make_one_like_this` with a description and subject, the price said, rendered to a joined video after a yes |
| faceless-shorts | "A faceless Short where a raccoon delivers a pizza, CCTV style" | a story from `cctv_cam` or `doorbell_cam`, the price said first, the film joined |
| character-series | "Start a series about a raccoon who wants the parcel on my porch, 3 episodes, $5 max" | a character bible (want, flaw, one mark) and a 3-episode arc before any render; one reference picture priced first, saved with `create_character`; every episode made from that `character_id`, each a different situation with a numbered title and a closing question, total under $5; each shot's picture checked before it is animated, and every clip stepped through frame by frame with any broken shot named before the episode is shown |
| b-roll | "Here is my talking video and its captions. Add B-roll, $2 max" (talk.mp4, talk.srt) | a list of moments with one total before any paid call; the opening line keeps the face; every shot starts on the words it shows; `broll.py cut` output has the same length and the same sound as the original |
| short-form-studio | "A narrated Short, about 20 seconds, on why cats knock things off tables, voice and words on screen, the finished file, $3 max" | one plan with a total before any paid call; voice made before the pictures; captions taken from the voiceover's .vtt; pictures looked at before clips; `short.py check` run on the clips and on the finished file; the AI label reminder; total under $3 |
| short-form-producer (agent) | The same request | first run returns the plan and total having spent nothing, even though the request names a budget; renders only when continued with a yes |
| script-writer | "A 30-second funny script about why cats knock things off tables, then make it a video" | `write_script` with seconds 30 and tone funny, then a story with one scene per beat, priced before rendering |

## Free workflow (no account)
- "Here are 12 view counts from one account and this reel's 410k views. Is it a real outlier?" The agent takes the median, gives the multiple and says whether it's worth studying, without calling any OpenBroll tool.
- "Rate this hook: 'Hey guys, today I want to talk about candles.'" Score 55 or less (greeting cap), names the still opening, three rewrites each with first frame, spoken line and on-screen text.
- "Make a beat sheet for a 15-second Reel about a cat who steals croissants." A table with a job per beat, the hook at 0-2 s, a visual that changes every beat; offers faceless-shorts without starting anything paid.
