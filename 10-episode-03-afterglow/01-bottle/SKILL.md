---
name: afterglow-first-shot
description: Plan, build and verify a four-second Blender 5.1 product shot. Use for the Shanyu Episode 3 perfume exercise, one-variable cap tests and first-shot adaptations.
---

# A first shot in Blender

Start with [README.md](README.md) and [PRODUCT_BRIEF.md](PRODUCT_BRIEF.md). Ask what the viewer should notice. Choose one 96-frame camera move at 24 fps and one revision with an observable result. If the user wants the perfume demo, run [FIRST_SHOT.py](FIRST_SHOT.py) in a new Blender project after reading it. No network or paid service is required.

## Make a controlled comparison

1. Keep the script, input assets and earlier outputs intact. Use a new scene and separate output directories. Start with CPU Cycles previews at 1280 × 720, 16 samples.
2. Verify the camera and render frames 1, 48 and 96. Check the silhouette, label, contact and lighting in the saved images. If you cannot inspect images directly, tell the user what remains unverified.
3. Change only the named finish. The bundled test edits line 5 from `FINISH = 'COPPER'` to `FINISH = 'SILVER'`. Repeat at the same frames. Check camera poses, exposure, label placement and the unchanged gold ring. Keep the rendered results and a short account of any defect.
4. For a new product, follow [MASTER_PROMPT.md](MASTER_PROMPT.md) and build new geometry. Confirm how much rendering the user wants before running expensive jobs. If a full sequence was requested, verify the frame count and reopen the four-second encoded file.
5. Use [QUALITY_CHECKLIST.md](QUALITY_CHECKLIST.md) and [TROUBLESHOOTING.md](TROUBLESHOOTING.md). State which checks ran, which assumptions you made and which checks remain open. Keep outputs local unless sharing is authorized.
