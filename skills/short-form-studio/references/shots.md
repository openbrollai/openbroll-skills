# Shots that hold up

Learned from clips that looked fine at a glance and failed when stepped through.

## The recipe
Write each shot in this order, 60-120 words. A `create_story` paragraph holds **500 characters** at most: put the kind of recording and the light in `look`, the character in `character_id`, and keep place, starting state, movement and camera in the paragraph.

1. **What kind of recording it is,** with its flaws: "vertical phone video, natural shake", "studio product film", "stop-motion felt animation".
2. **The place, laid out once:** what is left, right, behind. Name the real habitat or room.
3. **The starting state:** "the lantern is dark". Otherwise the model draws the end first.
4. **One subject, one large movement, one direction,** at a distance, finished before the edge of the frame.
5. **How it touches the world:** paws on wet wood, a shadow under it, the light on its side.
6. **The camera:** fixed, or following from one side. Say what it never does.
7. **The light,** from one source.
8. **The sounds,** for a model with sound: footsteps, a latch, rain.
9. **The close:** "no text, no signs, no logo, no on-screen display". Leave this out only when the picture is meant to carry words.

Example:
> Vertical home-security style video, high fixed corner view, soft grey night picture. A small closed bakery: counter on the left, glass door at the back, wire shelf on the right. One croissant sits on a plate on the counter; the counter is otherwise empty. A ginger cat steps up from a stool on the left, walks along the counter to the plate, takes the croissant in its mouth and stops. Paws press on the wood, a faint shadow under it, light only from the street through the door. The camera never moves. Sounds: a fridge hum, soft paw steps, a plate scraping. A clean picture, no timestamp, no text, no logo.

## What breaks, and the wording that avoids it
| Seen in clips | Why | Write instead |
|---|---|---|
| Body flips or limbs appear in a turn | Subject passes close while the camera moves | At a distance, one direction, fixed camera |
| Extra or merged hands | Fine hand work | No hands, or one hand and one big move. Never caps, droppers, lighters, pouring, typing |
| Two animals become four | A group, partly hidden | Two at most, never behind each other |
| Face melts | Face fills the frame and moves | Face at half the frame or less |
| Character grows, then shrinks | Moves towards a wide lens | Still or sideways; "its size stays the same" |
| A prop changes size between shots | Each picture is made alone; "the same box as before" means nothing to it | Compare the pictures side by side; make later shots from a picture that holds the prop (`edit_image`), or cut the shot |
| Orange halo round hair | "Golden hour" on people | Soft daylight from one window, no backlight |
| Looks pasted in | No contact | Say contact, shadow, reflection |
| Burst of tiny white text | Asked for a camera, got its display | "No on-screen display or timestamp" |
| Mess turns into tidy by melting | A change of state in one shot | Two shots and a cut |
| Scribbled label | "Minimal label", small print | Two or three large made-up words, spelled out |
| Famous logo appears | The object has a famous look | Describe it plainly, "unbranded" |

## Look at each picture before animating
- Would someone stop on this with the sound off?
- Does it match the script: size, place, time of day, starting state?
- Every word readable and right, or no words at all?
- Same character as the chosen picture: mark, colours, proportions?
- All shots side by side: is every prop the same size against the character?
- Light from one side on face, hair and background alike?
- Room for words: top 11%, bottom 25% and the right 15% are covered by the app's buttons.

## Look at each clip
Open the sheets from `short.py check`. Compare the first, middle and last frames, then go along the rest.
- Is it vertical and as long as it should be?
- Count animals, people, hands and legs in each.
- Watch the last second and the edges.
- Compare the subject's size with something fixed.
- Play it with sound: nothing silent that should be heard, no voice from a closed mouth.

Fault at an end and enough left: trim with `start`/`end` in the plan. Fault in the middle: redo once with the wording above, from the money kept back. If the second try fails too, change the idea; do not pay for a third.
