# 03 • One key, then a spiral

Start with **ACTION.py** to follow a single keystroke. Run **SPIRAL.py** to turn a row of keys into a rising coil. Each file stands alone and uses only Blender's built-in tools. Both scenes are silent and run for four seconds at 24 fps.

## Run either file

1. Start Blender 5.1 in **Object Mode**. A new General file works well. If you already have a project open, each run adds a scene to that project and switches to it. The original scene stays in the scene selector at the top right.
2. Open the **Scripting** workspace. In the Text Editor, choose **Text → Open**, select one of the two Python files, read it and click **Run Script**. You can also press **Alt + P** with the pointer in that editor.
3. Return to **Layout**. With the pointer in the 3D Viewport, choose **View → Cameras → Active Camera** or press **Numpad 0**. If you already see a camera border, keep that view.
4. In the Timeline, jump to frame **1** and press **Spacebar** to play. Stop playback and type a frame number into the current-frame field for the checks below.
5. To inspect the lighting, press **F12** on a chosen frame. The scripts set up Cycles on the CPU. They leave rendering and saving to you. Use **File → Save As** with a new name if you want to keep the scenes.

For each comparison, change **one line** near the top of the file in Blender's Text Editor, then run it again. You can leave the edit unsaved. Pick the A or B scene in the scene selector and set **the same frame in both scenes**. Each scene remembers its own playhead. Camera motion and lighting match at equal frame numbers.

## ACTION.py • Find the instant of contact

| Default frame | What to look for |
| --- | --- |
| 1 | The white key sits level with its neighbors. The hammer rests below the string. |
| 32 | The front of the key drops on the left. The post rises on the right. The top of the orange felt reaches the silver wire. A small gap opens below the black roller. |
| 44 | The felt has fallen away from the wire. The roller is back on the shoe and the front of the key is still down. |
| 96 | The key and the hammer return to their starting poses. |

**Try a later strike.** Change `STRIKE_FRAME = 32` to `STRIKE_FRAME = 48` and run again. At frame 32 the new hammer still has room to travel. Jump to frame 48 to see contact, then frame 60 for the rebound. The two scenes are named **Action - strike at 32** and **Action - strike at 48**.

**How the parts stay together.** In the loop beginning with `for frame in range(1, 97)`, the key turns around the balance pin. The post follows a point on the opposite end. The roller sits on the post until the hammer swings free. That short extra rotation lets the hammer touch the wire and fall back while the player still holds the key. The script computes these poses and inserts keyframes for both hinges and the post. The simplified model leaves out the escapement, repetition mechanism, dampers, string vibration and sound.

## SPIRAL.py • Change the distance between turns

| Frame | Finished white keys | What to look for |
| --- | ---: | --- |
| 1 | 1 | Start with a single tapered key and its inner rail. |
| 32 | 24 | One turn is complete. Its two ends sit at different heights. |
| 64 | 48 | A second turn sits above the first. |
| 96 | 72 | Three turns are visible. Check the gap between adjacent turns. |

**Try a tighter spiral.** Change `RISE_PER_TURN = 1.35` to `RISE_PER_TURN = 0.85`, keep `KEYS_PER_TURN = 24`, then run again. Compare **Spiral - rise 1.35** and **Spiral - rise 0.85** at frame 96. The lower setting brings the turns closer together. The same 72 white keys and 51 raised black keys surround the same central axis.

**How one index makes a helix.** Search for `turns = i / KEYS_PER_TURN`. The index starts at zero. Each white key advances by 1/24 of a revolution, or 15 degrees.

```python
turns = i / KEYS_PER_TURN
angle = tau * turns
z = RISE_PER_TURN * turns
x = inner_radius * cos(angle)
y = inner_radius * sin(angle)
```

Compare **Socket 01** with **Socket 25** in the Outliner. They have the same X and Y coordinates. The second socket sits exactly one rise higher on Z. Each socket carries a white key and its trim. The black keys follow a repeating pattern of two and three. The animation scales the sockets into view from the inside edge. This is a sculptural study of placement, with no playable mechanism.

## If something looks wrong

- **The cube is still visible.** Check for an **Action** or **Spiral** scene at the top right. If there is none, return to the Text Editor, check that the full file is open and run it in Object Mode.
- **There are lines and crosses over the model.** Turn off **Show Overlays** in the 3D Viewport. In Solid shading, choose **Color → Material** from the shading popover, or use F12 to see the final materials.
- **The spiral looks empty.** It begins with just one key. Jump to frame 96 and check the active camera.
- **The edited value has no effect.** Run the script again after the edit. Check the scene name and the playhead. Re-running the same value adds a numerical suffix to the scene name.
- **Playback skips the strike.** Pause and step through frames 31, 32 and 33 with the arrow keys. The felt reaches the wire for one frame. Use 47, 48 and 49 for the delayed strike.
- **Rendering takes too long.** In Output Properties, reduce the resolution percentage to 50% for a test. Playback in Solid shading needs no render.
- **A value raises an error.** Use an integer from 16 to 60 for the strike frame. Keep the rise between 0.8 and 1.4 so the study fits its camera. A decimal point is required for values such as 0.85.
