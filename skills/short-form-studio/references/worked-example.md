# A worked example: one 18-second episode

A wordless doorbell-camera story about a raccoon and a box, start to finish: the prompts used, what went wrong, and what to copy. Prices are OpenBroll's on the day it was made (December 2026); get today's from `list_models`.

## What was made and what it cost
| Step | Made | Kept | Credits |
|---|---|---|---|
| Character pictures (Nano Banana 2) | 3, then 2 with a new prompt | 2 (whole body, close-up) | 55 |
| Shot pictures (Nano Banana 2) | 4, plus 1 redo | 4 | 55 |
| Clips, 8 seconds with sound (Veo 3.1 Lite) | 4 | parts of 3 | 128 |
| Edit | on the computer | 17.9 of 32 seconds | 0 |

238 credits, $2.38. **Expect to throw away close to half the footage.** Plan shots so that losing one still leaves a story.

## 1. The character
First prompt, which gave a wildlife photo nobody would follow:
> ...a small, slightly round young raccoon with a torn notch in his left ear, a ringed tail with a pale tip and bright curious eyes... realistic, natural fur detail

Second prompt, which gave a character:
> ...an **adorable** small, **chubby** young raccoon with a **soft fluffy round face, big round shiny dark eyes, a tiny pink-tipped nose**, small rounded ears with a little notch in his left ear, a fluffy ringed tail with a pale tip, and a **gentle, hopeful, curious expression, head slightly tilted**. Full body, sitting on a weathered wooden porch step at night, warm porch light from above, softly lit face, three-quarter view, photoreal with warm, endearing charm, no text.

**The mark did not survive.** Both reference pictures had the notch and a pale tail tip. In the finished clips the notch was gone and the tail tip was dark in all but the first shot, and nobody compared them before posting. The fix: the look people saw became the official one, saved as a new character from a clean frame. Compare each shot picture with the reference before animating it.

Describe the face and the feeling, not only the species. Make 2-3, and change the wording if none appeals; more takes of the same prompt give more of the same.

## 2. The shot pictures
One action per picture, then the same closing sentence on every shot, word for word:
> Biscuit the raccoon pushes the big plain cardboard box with both front paws and his whole body, back legs straining, cheeks puffed. The box has not moved at all. **Seen from a doorbell camera mounted by the front door at night: slight fisheye, high angle, warm porch light, wooden porch boards, a plant pot, a plain doormat with no writing. Vertical frame, photoreal, no text, letters or writing anywhere.**

"A doormat" drew writing on the mat; "a plain doormat with no writing" did not.

**The prop did not stay the same size.** The box was twice the raccoon's height in two shots and half of it in a third. Writing "the same tall box as before" in the redo did not help: each picture is made alone and cannot see the others. The saved character held; the box was only words. That shot was cut.
- Line up all the shot pictures side by side before animating, and compare every prop against the character.
- Not tried yet: make the later shots with `edit_image` from a picture that already holds the prop, so the prop is in the input.

## 3. The clips
Two or three small actions in order, then the sounds, then the camera:
> The raccoon pushes the box with all his strength, paws slipping, then flops back on his bottom and stares at it, puzzled. Sounds: paws scrabbling on cardboard and wood, a small huff, crickets. Doorbell camera, static.

| Clip | Result | Cause | Next time |
|---|---|---|---|
| Peeks, blinks, tilts his head | Clean, but slow | Small actions over 8 seconds | Use 4 seconds of it |
| Pushes, flops back, sulks | The best one | An effort, a failure, a feeling | Give every shot a turn like this |
| Wriggles, looks up at the lens | Grew bigger than the box, then shrank | Moved towards a fisheye lens | Still or sideways; "his size stays the same" |
| Asleep at dawn | White text-like noise near the start | Probably the camera's display, drawn from "doorbell camera" | "A clean picture, no on-screen display or timestamp" |

Both faults lasted about a second. One still per second missed them; 8 a second showed them.

## 4. The edit
The first cut joined almost everything: 25 seconds, no words until the end, -28.6 LUFS (far too quiet for a phone). The second cut:
- words on the first frame, saying what is going on ("Night 1: someone left a box");
- each shot leaves once its action lands: 4.4, 7.4 and 6.1 seconds;
- the shot with the wrong box is gone, and straight from sulking to asleep on top is a better joke;
- the question ("What's in it?") held for the last 3 seconds;
- sound at about -15 LUFS, with short fades so cuts do not click.

```json
{
  "clips": [
    {"file": "clip1.mp4", "start": 0, "end": 4.4},
    {"file": "clip2.mp4", "start": 0, "end": 7.4},
    {"file": "clip4.mp4", "start": 1.9, "end": 8}
  ],
  "hook": {"text": "Night 1: someone left a box", "until": 3},
  "captions": [{"start": 14.6, "end": 17.85, "text": "What's in it?"}]
}
```

## Experimenting without wasting money
1. **Change one thing at a time,** and write down what it was. Two changes at once teach nothing.
2. **Test at the cheapest step that can show the answer:** words free, then a picture, then a clip. A look, a face or a prop is settled in pictures.
3. **Edit before you render again.** Trimming fixed every fault here for free.
4. **Between posts, vary the opening first,** keeping the character, length and posting time. Compare with the account's own usual result.
5. **Keep a line per render:** prompt, model, kept or not, why. The reasons are what make the next episode cheaper.
