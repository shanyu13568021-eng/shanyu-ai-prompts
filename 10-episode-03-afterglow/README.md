# Episode 03 · Afterglow Workshop

[**Download all six exercises** · ZIP · 15.2 MB](https://raw.githubusercontent.com/shanyu13568021-eng/shanyu-ai-prompts/main/10-episode-03-afterglow/Afterglow-Workshop.zip)

Extract the whole ZIP and open **START_HERE.html** at the top level. The interactive pages run locally in your browser. To follow the first Blender step in the video, choose **Open the bottle guide** and open [01-bottle/FIRST_SHOT.py](01-bottle/FIRST_SHOT.py) in Blender 5.1.

The [original starter link](https://raw.githubusercontent.com/shanyu13568021-eng/shanyu-ai-prompts/main/10-episode-03-afterglow/Afterglow-Starter.zip) delivers this same complete workshop. Already have the small bottle-only ZIP? Download again for the other five exercises.

| Copper · frame 1 | Silver · frame 1 |
|:---:|:---:|
| ![Copper cap on the amber bottle](views/copper.jpg) | ![The same bottle with a silver cap](views/silver.jpg) |

## Follow the episode

| Time | Exercise | What to try |
| --- | --- | --- |
| 01:16 | [Bottle](01-bottle/) | Render a frame, then change only the cap material at 25:24. |
| 06:15 | [Ball contact](02-contact/) | Turn off the string movement and inspect frame 48. |
| 08:49 | [Piano](03-piano/) | Change the hammer strike, then build the spiral at 14:04. |
| 11:53 | [Sound](04-sound/) | Drive particles with a recording. At 20:35, compare the same impact at frames 48 and 60. |
| 17:04 | [Lighting](05-light/) | Remove a reflection from the label. At 23:16, estimate the render time. |
| 23:16 | [Editing](06-edit/) | Line up two 96-frame takes and drag the wipe across the bottle. |

These are teaching scenes for an independent concept ad. The production project and channel voice are excluded. See the [repository license](../LICENSE).

**ZIP integrity** · 227 files · SHA-256 `2f4395cd70ae3218eb78e8f831192d9318270da839f879a6d9b7836ad4cb672c`

## What you need

- **Blender 5.1** on a computer for the Python scripts. The scenes use built-in geometry, materials and CPU Cycles. Each script creates a new scene. You decide when to render or save.
- **A desktop browser with JavaScript enabled** for the local HTML pages. The sound exercise includes its own audio. Start at a low volume.
- **An editor that imports image sequences** if you want to cut your own finished renders.

The included exercises work offline. No account, API key, paid service, additional Blender add-on or dedicated graphics card is required. The [assistant guide](SKILL.md) and the [three example prompts](01-bottle/MASTER_PROMPT.md) are optional reading. You can complete the workshop without installing a skill or using an assistant.

## Your first comparison

1. Open a fresh General file in Blender. Choose **Scripting**. In the large Text Editor use **Text → Open** to select [01-bottle/FIRST_SHOT.py](01-bottle/FIRST_SHOT.py) from your extracted files. Read it before you run it.
2. In Object Mode, click **Run Script** or press **Alt P** with the pointer over the Text Editor. Check that **Afterglow / Copper** is active. Press **F12** to render frame 1. In the render window use **Image → Save As** and choose a new name.
3. Return to the editor. Change only `FINISH = 'COPPER'` to `FINISH = 'SILVER'` on line 5. Run again and render frame 1 in the Silver scene. Save it under a different name.
4. Compare the ridges on the cap and the gold ring below it. The ring stays gold. The bottle outline and camera position should match. Check frames **48** and **96** before committing to either sequence.

To keep the project, choose **File → Save As** in Blender. To keep a separate copy of edited code, choose **Text → Save As** in the Text Editor. Each scene remembers its own frame. Set the same frame in both scenes before you compare.

## Choose a study

| Folder | Open | Check |
| --- | --- | --- |
| 01 • Bottle | [Illustrated guide](01-bottle/START_HERE.html) · [Product brief](01-bottle/PRODUCT_BRIEF.md) | Keep the camera move and lighting fixed while changing the metal. |
| 02 • Ball contact | [CONTACT.py](02-contact/CONTACT.py) · [Instructions](02-contact/README.md) | Scrub 32–64. Inspect the deepest bend at 48. Freeze the strings with `LINK_CONTACT = False` and find the overlap. |
| 03 • Piano | [ACTION.py](03-piano/ACTION.py) · [SPIRAL.py](03-piano/SPIRAL.py) · [Instructions](03-piano/README.md) | Compare the hammer at 32 and 44. Build the spiral and count the turns at 32, 64 and 96. Both Blender scenes are silent. |
| 04 • Sound | [Sound studies](04-sound/index.html) · [Instructions](04-sound/README.md) | Replay Amplitude with Drive off and on. In Impact, compare In sync and 12 frames late. |
| 05 • Lighting | [LIGHTING.py](05-light/LIGHTING.py) · [Render calculator](05-light/calculator.html) · [Instructions](05-light/README.md) | Compare `TEST_LIGHT = True` and `False` at frame 1. Check the label and left edge. For a render estimate, time three frames and measure a saved image. |
| 06 • Edit | [Edit exercise](06-edit/index.html) | Align both takes at 24 fps. Watch the outline of the glass as the wipe travels across it. |

**Plan the sound.** [Listening to a cut](SOUND_DESIGN.md) covers room tone, close detail, voice and music. It includes two sample prompts and a listening checklist. The practice sounds in the browser are already included. No sound generator is needed.

**Two clocks matter here.** The Blender studies span frames 1–96. In the Blender contact study, touch begins at 32 and the deepest bend is at 48. The independent browser sound exercise counts from 0 to 95. There the first contact is at frame 48, exactly two seconds in. The late sound starts at 60. Both exercises play at 24 fps.

## Keep your versions separate

Choose a new output directory for every animation. For the bottle, use a fresh folder for Copper and another for Silver. In **Output Properties**, verify the folder and the `frame_` prefix before choosing **Render → Render Animation**. An old folder can leave previous frames in a new take. Check that each sequence contains `frame_0001.png` through `frame_0096.png`. Import each folder as one image sequence at 24 fps.

If a page opens without its pictures, extract the entire workshop again and preserve the folder names. If clicking a Python link opens a text preview or prompts for a download, use the file already in the extracted folder from Blender's Text Editor. If Blender still shows a cube, check the scene selector. A gray Solid viewport is normal. Render one frame with **F12** to see the lighting. See the [bottle troubleshooting notes](01-bottle/TROUBLESHOOTING.md) for more checks.
