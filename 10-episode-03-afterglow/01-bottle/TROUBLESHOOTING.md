# Find the first thing that changed

| What you see | What to check | Try this |
|---|---|---|
| A cube after pressing F12 | Active scene and editor | Open FIRST_SHOT.py in Blender's Text Editor, run it and select Afterglow / Copper from the scene menu. |
| A gray model | Viewport display mode | F12 shows the lit Cycles result. The solid viewport is only for inspecting geometry. |
| A missing bpy module | Where you ran the script | Open the file in Blender's Scripting workspace. Blender supplies bpy. |
| A Python error | First failing line, Blender version, assignment on line 5 | Reopen the original exercise. Use Blender 5.1 and straight single quotes around COPPER or SILVER. |
| The cap did not change | Active scene and current render | Run the edited script again, verify the new scene name, then press F12. The old render remains visible until the new one starts. |
| The amber bottle looks gray or washed out | Display and materials | Compare a saved PNG with the kit example. Keep AgX and the original lights for the first comparison. |
| A bright stripe hides the name | Reflection and light position | In your own design, move one rear light sideways or make it narrower. Compare frame 1 at the same exposure. In this exercise an amber shader gradient warms the base while leaving the name clear. |
| Rendering takes too long | Preview scale and samples | Try PERCENT = 25 and SAMPLES = 8. Run again and test one frame. Raise samples after you choose the lighting. |
| Old images appear in a new render | Output path | Pick a fresh folder. The exercise leaves Overwrite off, so earlier frames in the same folder can survive. |
| The image sequence stops early | Frame number and free disk space | Check for the first missing frame. Resume the same unchanged scene from there into a clean folder. Verify all 96 names before encoding. |
| F12 did nothing | Keyboard function keys | Use Render → Render Image from Blender's top menu. |
| FFmpeg cannot find frame_0001.png | Terminal location and filename | Open the terminal in the actual image folder. If you chose another prefix, adjust the command in README.md. |

## Return to a known state

Switch back to the previous scene or open the untouched script in a clean project. Save revisions with fresh names. If you ask for help, include the Blender version, the first failing line, the relevant error text and a cropped comparison of the same frame.
