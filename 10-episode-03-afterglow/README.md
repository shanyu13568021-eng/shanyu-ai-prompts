# Episode 03 · Afterglow

[**Download Afterglow-Starter.zip** · 6.5 MB](https://raw.githubusercontent.com/shanyu13568021-eng/shanyu-ai-prompts/main/10-episode-03-afterglow/Afterglow-Starter.zip)

Extract all ten files together, then open `START_HERE.html` in your browser. Use Blender 5.1 for the render.

| Copper · frame 1 | Silver · frame 1 |
|:---:|:---:|
| ![Copper cap on the amber bottle](examples/copper.png) | ![Silver cap with the same framing](examples/silver.png) |

Build a perfume shot and change its copper lid to silver without moving the camera. This is a new teaching scene for the third Shanyu episode. The original tennis film uses different assets. No account, API key, paid model, texture download or GPU is needed for this exercise.

Prefer to inspect the code first? Read [FIRST_SHOT.py](FIRST_SHOT.py) and follow the steps below.

## See the first frame

1. Open Blender 5.1 in a fresh General file. Save any previous work first. Choose the **Scripting** workspace along the top. Scroll across the workspace tabs if it is offscreen.
2. In the large **Text Editor**, click **Open**, choose [FIRST_SHOT.py](FIRST_SHOT.py) and read it. This script builds a new scene in memory. It leaves existing objects alone and makes no network requests. Keep Blender's global auto-run setting unchanged.
3. Leave line 5 as `FINISH = 'COPPER'`. Click the triangular **Run Script** button in the editor header, or hover over the text and press **Alt + P** with Blender's default keymap.
4. Check the top-right scene selector for **Afterglow / Copper**. Choose **Render → Render Image** or press **F12**. Wait for denoising to finish. You should see a ribbed copper lid above the word AFTERGLOW. A gray viewport is fine.
5. In the render window, use **Image → Save As** and choose a new file such as `copper-preview.png`. Close the render window with **F11**. Use **File → Save As** in Blender to keep the project in a new folder.

## Make your first revision

Change just the assignment on line 5 to `FINISH = 'SILVER'`. Keep the quotes and capitals. Leave the material table below it alone. Run Script again and press F12. The new **Afterglow / Silver** scene has its own camera and its own materials. The small brass neck ring stays gold.

Compare the original [copper frame](examples/copper.png) with the [silver frame](examples/silver.png). Both reference images came from frame 1 on Blender 5.1.2 with the defaults below. Glass, lighting and text settings stay fixed. A changed metal can also change nearby reflections. Match composition and finish rather than expecting identical pixels on different machines.

Each run adds a scene. Use the scene selector to revisit an earlier version. Run Script reads the text currently open in the editor. Changes made through the editor require **Text → Save As** to make a separate reusable script.

## Render four seconds

- Leave `PERCENT = 50` for 1280 × 720. Try `PERCENT = 25` for a 640 × 360 test. `PERCENT = 100` gives 2560 × 1440. Rerun after changing those values. The preview uses 16 Cycles samples and CPU rendering. Increase to 64 for cleaner glass if your render budget permits.
- Switch to **Layout** and confirm the intended scene is active. In the timeline, enter frames **1**, **48** and **96** in turn. Render each with F12. On all three, check the entire cap, the name and the edge of the base. The camera moves through a 23-degree arc.
- Save the Blender file inside a new folder. Open **Output Properties → Output**. Check the path. The default copper prefix is `//afterglow_copper/frame_`. The double slash means relative to the saved Blender file. Each run needs a fresh folder. Existing frames are skipped because Overwrite is off. A reused folder can mix two revisions.
- Keep **PNG**, **RGB**, **16-bit** for this exercise. Choose **Render → Render Animation** or press **Ctrl + F12**. Expect 96 image files from `frame_0001.png` through `frame_0096.png`. At 24 fps they play for four seconds. This shot is silent.

## Make an MP4 if you need one

An editor can import the PNG files as one image sequence at 24 fps. If FFmpeg is installed, open a terminal **inside the folder containing those 96 PNGs**. This command leaves the originals in place and stops if `afterglow.mp4` already exists.

```text
ffmpeg -n -framerate 24 -start_number 1 -i frame_%04d.png -frames:v 96 -an -vf "scale=iw:ih:out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 16 -movflags +faststart afterglow.mp4
```

## Your own product

Start with [the brief](PRODUCT_BRIEF.md). Use [the prompts](MASTER_PROMPT.md) if you want a coding assistant. [SKILL.md](SKILL.md) is a compact set of assistant instructions. You can read it directly. It needs no installation to run the perfume exercise. Keep [the checks](QUALITY_CHECKLIST.md) and [troubleshooting notes](TROUBLESHOOTING.md) nearby.
