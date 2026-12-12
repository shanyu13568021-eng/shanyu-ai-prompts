# 02 • A ball and a string bed

**What to watch**  At frame 48, do the strings bend away from the ball, or disappear into it? Follow the white seam as the ball comes in and leaves.

## First run

1. Use Blender 5.1. This exercise was built with Blender 5.1.2, Cycles and the CPU. It needs only [CONTACT.py](CONTACT.py). No add-ons, network connection or external assets are required.
2. In Object Mode, open the **Scripting** workspace. In its Text Editor choose **Text → Open**, select the local copy of **CONTACT.py** and click **Run Script**. The shortcut is **Alt P** with the pointer over the editor.
3. Switch to **Layout**. In the scene selector look for **Contact / Linked**. Each run adds a scene and leaves earlier scenes in the same Blender file. The script opens on frame 48. It never saves the project or starts a render.
4. In the 3D Viewport, press **Numpad 0** or choose **View → Cameras → Active Camera**. Drag the timeline or enter a frame number. The animation spans frames 1–96 at 24 fps, four seconds in total.
5. Use **F12** or **Render → Render Image** to check the finished lighting. Press **F11** to return from the render window. If you want to keep the image, choose **Image → Save As** in the render window. Use **File → Save As** in Blender to keep the scenes in a new project file.

## Read the motion

| Frame | Look for |
| --- | --- |
| 12 | A round ball on the right. There is a gap between the ball and the racket. |
| 32 | The ball first reaches the center string. |
| 48 | The ball is narrowest along X. The middle of the string bed bows to the left. The ends stay on the hoop. |
| 64 | The pocket is gone. The ball has regained its width. |
| 84 | A visible gap has opened again. The white seam has turned. |

## Break one thing, then fix it

1. In the Text Editor, change only **LINK_CONTACT = True** to **LINK_CONTACT = False**. Run again. The new scene is **Contact / Frozen strings**.
2. Render frame 48. Follow the pale horizontal string at the left edge of the ball. It cuts into the ball because the string bed stays flat while the ball follows the same path.
3. Change **LINK_CONTACT** back to **True** and run again. Compare the two scenes at frame 48 using the scene selector. Blender may append a number to a repeated name. Check frames 12 and 84 too. Those two views should match across both versions.

## Adjust one control at a time

| Control | Starting value | Experiment |
| --- | --- | --- |
| SQUASH | 0.28 | Try 0.14. At frame 48 the radius along X will be 0.86 instead of 0.72. The center moves with it, so the ball still meets the same string. Range 0–0.35. |
| BED_DEPTH | 0.42 | Try 0.20. The pocket is shallower. Measure depth in units of one resting ball radius. Range 0–0.45. |
| FIBERS | False | Set to True and rerun for small tapered strips of geometry on the felt. Inspect the silhouette at full resolution. They cost extra memory and render time. |
| PERCENT | 50 | The default still is 1280 × 720. Use 100 for 2560 × 1440. Set 25 for a quick 640 × 360 check. |
| SAMPLES | 16 | Try 4 for a draft or 32 for a closer look. Use whole numbers for both quality settings. |

Each change takes effect when you run the script again. To make an animation, first choose an empty output folder under **Output Properties**, then use **Render → Render Animation**. The scenes use a PNG sequence with overwrite disabled. Choose a new folder for each pass.

## How the contact works

Find the function **pose(frame)** near the top of the script. A single **pulse** rises from zero at frame 32 to one at 48 and falls to zero at 64. The ball shrinks along X and expands a little along Y and Z. The **Pocket** shape key moves the center of the strings back along X. Its influence falls to zero at the hoop.

At the peak, the ball has a horizontal radius of 0.72. The central string's outer face starts at X = 0.038 and moves back by 0.42, reaching X = −0.382. The ball center is at X = 0.338, so the left edge of its ideal envelope also reaches X = −0.382. Freezing the strings leaves a 0.42 overlap. In a camera view, perspective and the hoop can obscure this measurement. For a direct check, select the **Impact / X axis** parent and inspect **Item → Transform** at frame 48.

This is an authored slow-motion teaching model. Its timing, deformation and spin are artistic choices. It demonstrates alignment at the center using an idealized ball envelope. It does not calculate impact force, real contact duration, air pressure, local felt compression or string tension. The recessed seam and optional fibers sit slightly inside or outside that envelope.

## If something looks wrong

- **Still seeing the default cube?** Check the scene selector for the newest Contact scene. If it is absent, return to Object Mode, confirm the Text Editor shows CONTACT.py, and read the first error reported by Blender.
- **The viewport is gray?** Solid shading is useful for timing. Use F12 for the lime felt, ivory seam and cool strings.
- **Both versions look the same?** Compare frame 48 in two different scenes. The changes are confined to frames 33–63. Use the capitalized Python values True and False, without quotes.
- **The strings seem to cross the ball in a side view?** Return to the active camera, check LINK_CONTACT, then rerun. In a free view the near hoop can hide the contact point.
- **Playback or rendering is slow?** Start with FIBERS = False. Use solid shading while scrubbing. Reduce PERCENT and SAMPLES for previews. Repeated runs retain all previous scenes and consume memory.
