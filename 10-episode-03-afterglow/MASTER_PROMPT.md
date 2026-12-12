# Three prompts for your first shot

These prompts were written for the exercise. They are fresh examples you can adapt. You can complete the perfume shot without an AI service. If you choose one, check its terms and cost first and share only material you have permission to send.

## 1 · Design the shot

Paste this into your coding assistant with a completed [brief](PRODUCT_BRIEF.md).

> Help me plan a four-second, silent product shot in Blender 5.1. The viewer should notice one feature as the light moves across it. Use my product brief below. Start with a short shot description. Explain what happens at frames 1, 48 and 96 at 24 fps. Give me two ways to show the feature. Tell me which one you prefer and how I could check that choice with two stills. List the assumptions you made. Stop before writing code.

For Afterglow, try a ribbed copper cap, translucent amber body, a short name set in pale ink and a slate pedestal. A thin rim light should slide along the cap. Hold the lettering clear of the reflection.

## 2 · Build a version you can revise

Choose one proposal. A coding assistant can write Blender Python in chat. You can review the response and paste the code into a **new** Blender Text Editor document. Direct access to your computer is optional.

> Write one offline Blender 5.1 Python script for the chosen shot, using bpy, math and mathutils only. Use a new scene and switch the active window to it. Preserve existing objects and files. Build the subject from editable geometry. Use Blender's built-in font. Name the hero material and expose its finish near the top of the script. Give the camera a smooth arc, keep the contact point still and let one narrow light describe the material. Use CPU Cycles, 16 samples, denoising, 1280 × 720, 24 fps and frames 1 to 96. Start at frame 1. Leave rendering and saving to me. No external files, network access, package installation, handlers or deletion. Return the code, describe each setting I might want to change and tell me what to check after F12.

Read the result before running it. If anything is unfamiliar, ask what the line does. Use a fresh project and verify the first still before committing to a sequence.

## 3 · Change one thing

> Starting from my working script below, create a revision that changes only the cap metal from copper to silver. Return the smallest text change. Preserve the camera path, light sizes, exposure, label, geometry, glass, seed and output dimensions. Explain how to compare frame 1 in both versions and how to switch back.

For [FIRST_SHOT.py](FIRST_SHOT.py), you can already make that edit yourself on line 5.

## When a revision goes wrong

> Here is the complete error message, the Blender version and the relevant part of my script. Explain one likely cause, ask for any missing evidence and give me one minimal edit. Tell me how to test it on the same frame. Do not rewrite the rest of the scene.

Remove private paths, IDs and secrets before sharing an error. Keep the last working copy so you can compare changes.
