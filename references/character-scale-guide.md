# Character and Environment Scale Guide

Use this guide as the visual continuity reference for every story. These are stylized 2D cartoon world units, not photographic measurements.

## Fixed world ruler

| Subject | Canonical height | Relative to adult |
|---|---:|---:|
| Adult human | 500 | 1.00 |
| Older child | 330–380 | 0.66–0.76 |
| Fox (standing) | 250–280 | 0.50–0.56 |
| Rabbit (standing, ears included) | 165–190 | 0.33–0.38 |
| Small grass clump | 45–80 | 0.09–0.16 |
| Tall grass (only when story requires it) | 90–125 | 0.18–0.25 |
| Bush | 180–280 | 0.36–0.56 |
| Small tree | 750–950 | 1.50–1.90 |
| Mature tree | 1,000–1,350 | 2.00–2.70 |

For a fox-and-rabbit story, keep the fox/rabbit height ratio around 1.4–1.6:1. Normal grass must remain visibly shorter than the rabbit. Tall grass must be a deliberate story and storyboard choice, not an accidental asset-size change.

## Per-story asset sheet

Before drawing or rendering, record one exact canonical value for each recurring asset:
- rabbit: total height including ears, body height, head width, ear length, tail size, baseline and colours;
- fox: total height, body/head ratio, muzzle length, tail size, baseline and markings;
- grass: blade height, clump width, blade count, palette and ground anchor;
- each tree, bush, den, house and recurring prop: bounding box, baseline, colour and silhouette.

Ranges above are selection guidance only. Choose one exact value per story and reuse it. Never randomly choose a new value for each scene.

## Drawing and animation rules

- Draw each recurring character once as a reusable asset/function and reuse it in every scene.
- Define a stable local origin, bounding box and ground baseline. Keep paws/feet on that baseline.
- Apply one uniform scale multiplier only. Do not resize the drawing and also scale the scene object.
- Poses may bend or rotate limbs, ears or tails naturally; do not stretch the whole body to fake motion.
- Anchor grass to the ground. Vary its position and density, not its canonical blade height.
- Foreground grass may appear larger only when camera perspective clearly explains it; it must not hide faces or the action.
- Background objects may be smaller only when their depth position explains the perspective. Restore canonical scale when they return to the foreground.

## Camera and staging

- Open with a wide shot that shows the main characters and nearby environment together, establishing scale.
- Camera zoom must affect the composition uniformly. Never enlarge one character to fill the frame.
- Use medium and close shots by cropping/moving the camera, not by changing character asset scale.
- On return to a wide shot, restore the same scale relationship and ground plane.
- Keep character silhouettes separated and readable. Avoid accidental overlap and hidden faces/paws.
- Keep foreground, middle-ground and background layers consistent.

## Mandatory storyboard pass/fail checklist

Reject and revise the storyboard if any answer is no:
1. Is the fox consistently about 1.4–1.6 times the rabbit's height?
2. Is ordinary grass clearly shorter than the rabbit?
3. Are rabbit ears, head/body ratio, paws and tail consistent between scenes?
4. Are fox muzzle, body, legs, tail and markings consistent?
5. Are recurring trees, bushes, props and grass clumps the same canonical size?
6. Are paws grounded on a consistent baseline?
7. Does camera zoom affect all visible objects uniformly?
8. Can the viewer understand the action without grass or props hiding it?
9. Do opening, middle, ending and transition frames preserve the same visual identity?

If any check fails, fix story.js/extra.js and regenerate the affected storyboard. Do not render until it passes.
