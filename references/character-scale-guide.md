# Character and Environment Scale Guide

This file is the fixed visual scale reference for every Story Video Maker project. Use it with `SKILL.md`, `scene-guide.md`, and `visual-rules.md`.

## 1. World ruler

The scene guide defines an adult human as **500 world units tall**. Keep that ruler for every scene and every render segment. These are stylized 2D cartoon target heights, not photographic measurements.

| Subject | Target height | Relative to adult |
|---|---:|---:|
| Adult human | 500 | 1.00 |
| Older child | 330–380 | 0.66–0.76 |
| Fox (standing) | 250–280 | 0.50–0.56 |
| Rabbit (standing, ears included) | 165–190 | 0.33–0.38 |
| Small grass clump | 45–80 | 0.09–0.16 |
| Tall grass in a deliberate meadow shot | 90–125 | 0.18–0.25 |
| Bush | 180–280 | 0.36–0.56 |
| Small tree | 750–950 | 1.50–1.90 |
| Mature tree | 1,000–1,350 | 2.00–2.70 |

For a fox-and-rabbit story, target a fox/rabbit height ratio of **about 1.4–1.6:1**. Keep it stable. Grass should remain visibly shorter than the rabbit in ordinary meadow shots. A deliberate tall-grass scene must be identified in the storyboard and must not silently change the canonical grass asset.

## 2. Asset scale sheet

Before drawing, create a table in project notes or `story.js` comments:

| Asset | Canonical height | Width / silhouette | Colour / markings | Baseline |
|---|---:|---|---|---|
| Rabbit | chosen value in range | head/body/ear ratio | fixed | ground line |
| Fox | chosen value in range | muzzle/body/tail ratio | fixed | ground line |
| Grass clump | chosen value in range | blade count and spread | fixed palette | ground line |
| Recurring tree/bush | chosen value in range | canopy/trunk ratio | fixed | ground line |

Choose one exact value per asset for the story. The ranges above are selection guidance; do not vary an asset within a story.

## 3. Drawing rules

- Draw each recurring character once as a reusable custom asset/function in `extra.js` (or the supported character system). Reuse it; do not copy-paste a fresh drawing with slightly different dimensions for every row.
- Define the asset's local origin and bounding box. Keep the feet/paws baseline consistent.
- Use a single uniform scale multiplier. Do not resize the drawing and also apply another scale multiplier at the scene level.
- Keep ear, tail, head, torso and limb proportions fixed. Different poses may bend or rotate parts, but must not stretch the character.
- Keep grass anchored to the ground. Vary placement and density, not canonical blade height. Foreground grass may be larger only when camera perspective clearly explains it.
- Background trees and bushes may be smaller because of depth, but keep the same perspective rule throughout the location.
- Do not let environment assets compete with the main action. Faces, paws and the object being handled must remain visible.

## 4. Camera and staging

- First wide shot: show rabbit, fox and grass together so their scale relationship is immediately understandable.
- Medium shot: use a uniform camera zoom for the whole scene.
- Close-up: crop with the camera; do not enlarge the character asset itself.
- Return to wide shot: the original size relationship must return unchanged.
- Keep the rabbit and fox separated enough to read their silhouettes. Do not put both on the same exact x coordinate unless the story requires overlap.
- Keep paws on the same ground plane unless a jump, fall or climb is happening.
- Use foreground/middle/background layers consistently. Grass in front must not cover the face or key action.

## 5. Storyboard QA checklist

Reject and fix the board if any answer is "no":

1. Is the fox visibly and consistently about 1.4–1.6 times the rabbit's height?
2. Is grass clearly shorter than the rabbit in normal meadow shots?
3. Do the same characters keep the same body, head, ear, muzzle and tail proportions?
4. Are feet/paws grounded on the same baseline?
5. Do recurring trees, bushes and props keep their dimensions?
6. Does camera zoom affect the whole composition uniformly?
7. Can the viewer read the action without grass or props hiding it?
8. Do the opening and return wide shots show the same scale relationship?

If any check fails, edit `story.js` / `extra.js`, regenerate the storyboard, and inspect again. Do not proceed to final rendering until it passes.
