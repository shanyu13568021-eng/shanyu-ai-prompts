# Light the glass, then estimate the render

Open **LIGHTING.py** in Blender 5.1 to follow the lighting exercise. Open **calculator.html** in a browser to estimate the time and disk space for a four-second shot. The calculator works offline. You can try both timing examples before rendering anything.

## Move one reflection

1. Start a new Blender project and save the .blend file in a fresh folder. In the **Scripting** workspace, use the Text Editor's **Open** command to load **LIGHTING.py**. Choose **Run Script**. Each run creates a new scene, switches to it and returns to frame 1.
2. Leave `TEST_LIGHT = True` for the first pass. Press **F12** and look at the middle of **AFTERGLOW**. Use **Image → Save As** in the render window to keep a still named `glare.png`.
3. Set `TEST_LIGHT = False` near the top of the script. Run it again, render frame 1 and save `clear.png`. Compare the lettering at the same exposure. Look for a thin reflection down the left edge.
4. Keep the test light off. Find **Tall key** in the Outliner. Change `KEY_WIDTH` in the script from `0.94` to `0.47`. Run it and save another still as `narrow.png`. Compare the brightness and width of the stripe. Check frame 48 too. The camera moves around the glass.
5. Choose the width you prefer. Keep that width and the same exposure for both cap finishes.

The script builds the scene each time. Rendering and saving are separate actions. The default uses Cycles on the CPU with 16 samples at 50% resolution, or 1280 × 720. For a full-size test, set `PERCENT = 100` for 2560 × 1440. You can also try `SAMPLES = 64`. Change one setting at a time and run the script again after each edit.

## Estimate both finishes

Render a still near the start, middle and end using your chosen final settings. The Blender scene runs from frame 1 through 96 at 24 fps. Read the elapsed seconds for frames **1**, **48** and **96**. Save a test PNG with the same bit depth and resolution as the planned sequence. Enter the three times and the file size in **calculator.html**.

| Example | Seconds at 1, 48, 96 | Mean per frame | One finish | Both finishes |
| --- | --- | --- | --- | --- |
| 1 | 4, 6, 8 | 6 s | 9m 36s | 19m 12s |
| 2 | 4, 6, 20 | 10 s | 16m 00s | 32m 00s |

These are practice values. A slow last frame adds **6 minutes 24 seconds** to the single-finish estimate. Time a few nearby frames to see whether that slowdown lasts.

- Time for one finish equals the mean of the three samples multiplied by 96. The calculator adds both times for a serial render.
- At the example size of 5 MB per PNG, one sequence takes 480 MB and both take 960 MB. Disk estimates use decimal units. Set aside additional space for the project file, previews and temporary data.
- Turn off **Include the silver finish** for one column. To enter separate measurements, include silver and turn off **Use the copper measurements for silver** under **Per finish**.
- At 50% resolution each side has half as many pixels. The full image has one quarter of the pixels. Setup time and scene complexity still affect the render, so time the preview separately.

## Render the sequences

With `TEST_LIGHT = False`, choose `FINISH = 'COPPER'`, run the script and confirm the correct scene is active. Save the project. Choose **Render → Render Animation** when ready. Repeat with `FINISH = 'SILVER'`. The cap material changes while the camera path stays fixed.

The output paths are relative to the saved .blend file. Each folder should have **96 consecutive 16-bit RGB PNGs**.

```text
afterglow_copper/frame_0001.png … frame_0096.png
afterglow_silver/frame_0001.png … frame_0096.png
```

The script turns file overwrite off. Existing frames can be skipped. Use a new project folder for a new render pass so old and new images stay separate. Check the first, middle and last frames before committing to both sequences.

## Compare the edges in motion

Import each folder as one **image sequence** in your editor. Set both clips and the timeline to **24 fps**. Put copper below silver, align the first frames and add a wipe to the upper track. Follow the bottle edges as the boundary moves. A jump can reveal a timing or camera mismatch.

For a quick alternative, expand **Make a preview with FFmpeg** in the calculator. With FFmpeg and its libx264 encoder available, open a terminal in the saved project's folder. Copy a command and run it there. The copper and silver commands produce separate silent MP4s. The aligned wipe command reads both PNG folders and writes a third preview. It keeps matching frame numbers together for the full four seconds. The commands use `-n` to protect existing files. Pick a new output filename if you repeat a test.

Keep the PNGs for further grading. The MP4 previews use 8-bit H.264 and BT.709 tags.
