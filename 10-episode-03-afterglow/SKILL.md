---
name: shanyu-shot-workshop
description: Help someone run or adapt the six offline Shanyu Workshop 03 exercises in Blender 5.1 and a local browser. Use for one-change comparisons, frame checks, sound timing, lighting and the final wipe.
---

# Shanyu Workshop 03

Read [README.md](README.md). For a first visit, open the [illustrated bottle guide](01-bottle/START_HERE.html). Use [START_HERE.html](START_HERE.html) to choose another exercise. This compact assistant guide covers the public teaching scenes. The original film used separate production scenes.

## Work one change at a time

1. Identify the detail the viewer should notice, the frame where it matters and the one control to vary. If the user already named the exercise, go directly to it.
2. Keep the source files and earlier results intact. Read the selected script first. Use a new Blender scene, CPU Cycles and fresh output paths. Keep browser exercises local. No network access, account or paid service is needed.
3. Compare the same frame in both versions. Keep the camera, lighting and playback rate fixed unless one of them is the chosen variable. Render only the scope requested. Reopen saved results with the intended tool.
4. Report the changed control, where to look, what you observed and what remains unverified. Distinguish authored motion from measured physics. If you cannot run Blender or inspect a rendered image, state that limit.

## Pick a test

- **Bottle** — Read [the first-shot instructions](01-bottle/README.md). Compare copper and silver at 1, 48 and 96. Keep the neck ring gold. For a different product, use [the brief](01-bottle/PRODUCT_BRIEF.md) and [three prompts](01-bottle/MASTER_PROMPT.md) to choose a camera move before building new geometry.
- **Contact** — Follow [the contact study](02-contact/README.md). Compare `LINK_CONTACT` on and off at 48. Restore the link before changing `SQUASH`. Check the approach and release too.
- **Piano** — Follow [the piano study](03-piano/README.md). Compare the strike at 32 with the rebound at 44. In the separate spiral, vary `RISE_PER_TURN` and compare frame 96.
- **Sound** — Open [sound studies](04-sound/index.html). Compare Drive off and on, then compare hit onsets at browser frames 48 and 60. This independent player starts at zero. See [the audio notes](04-sound/README.md) for the calculation and [Listening to a cut](SOUND_DESIGN.md) for optional prompts and mix checks.
- **Light** — In [LIGHTING.py](05-light/LIGHTING.py), switch `TEST_LIGHT` off. Check the label at the same exposure. Use [the calculator](05-light/calculator.html) with actual timing and file sizes when available. Label estimates clearly.
- **Edit** — Open [the edit exercise](06-edit/index.html). Align first frames, match both rates to 24 fps and inspect the glass outline throughout the wipe. For an exported movie, reopen it and check the first, middle and final frames.
