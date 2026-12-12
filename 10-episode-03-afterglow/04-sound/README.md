# Sound studies

Unzip the whole folder and open **index.html** in a current desktop browser. Keep the three JavaScript files beside it. The experiments run locally. You can disconnect from the internet.

Each pass lasts four seconds at 24 frames per second. The first frame is **00** and the last is **95**. Press **Play** to start or pause, **Replay** to start again. Drag the strip or tap the left and right arrow keys to examine single frames. A replay starts the sound from the beginning.

## 1. Can a note pull the strands together?

1. Choose **Amplitude**, select **Drive off** and press **Replay**. Listen for four plucks. The strands still drift as the camera moves.
2. Select **Drive on** and press **Replay**. Watch a pluck push the blue strands into a larger curve. The particles tighten into copper wires, then spread apart as the note fades.
3. Drag to **frame 68**. Switch between the two settings without pressing Play. **Envelope** stays at **1.00**. **Drive** changes from **0.00** to **1.00**. The camera, particle positions at rest and sound all have the same starting conditions.
4. Try **Load WAV** with a short tap, a sustained note or your voice. Start with a moderate listening volume. Choose **Reset** to restore the original four plucks.

### Try a different release time

Open **lab.js** in a plain text editor. Save a backup copy before making changes. Find `RELEASE = 0.80`. Try **0.50**, save the file and reload the page. The envelope can now fall more quickly. Try **0.95** to keep the copper visible longer. Restore **0.80** to reproduce the original example.

The strip in Amplitude shows the smoothed envelope. One bar covers one frame. Here is the calculation in `analyze()`.

- One second has 48,000 audio samples. At 24 fps, each frame covers **2,000 samples**.
- Square those samples, average the squares and take the square root. This gives the root-mean-square amplitude, or RMS, for that frame.
- Divide by the highest RMS in the four-second clip. Silence stays at zero.
- Keep the larger of the current normalized RMS and 80% of the previous envelope value. A new peak can rise immediately. The release keeps a short note visible as it fades.

```js
envelope = Math.max(normalizedRMS, 0.80 * previousEnvelope);
drive = enabled ? envelope : 0;
```

This is a relative measure of signal amplitude. A single sustained note can reach 1.00 even in a quiet recording. Changing the speaker volume leaves the numbers unchanged.

In **scene.js**, `strings()` places each strand at a different depth and projects it onto the canvas. A sideways camera move shifts nearby points more than distant ones. The drive value increases the wave height, tightens particle spread and warms the material toward copper. A fixed random seed keeps the starting points repeatable.

## 2. How much does half a second change the hit?

1. Choose **Impact**, then **12 frames late** and **Replay**. The ball has started moving away by the time the hit sounds.
2. Choose **In sync** and **Replay**. The same sound now starts when the ball touches the strings. Watch the small amber highlight on the contact point.
3. Click **Go to contact**. Step back to 47 to see a gap. Step forward once to 48 to see first contact. **Go to sound** jumps to 60 in the late version or 48 in the synchronized one.
4. Press **Save WAV** in each setting to compare the files in an audio editor. The sound starts at the first nonzero sample. Its loudest point can come later.

| Setting | Contact | Sound starts | Time | First sample index |
| --- | --- | --- | --- | --- |
| 12 frames late | 48 | 60 | 2.500 s | 120,000 |
| In sync | 48 | 48 | 2.000 s | 96,000 |

Each sample index starts at zero. The difference is 12 frames, or **24,000 samples**. The app moves the entire hit earlier without changing its pitch, length or gain. Both settings draw the same frame of a stylized string-bed cutaway. The animation slows and exaggerates the bend so you can inspect the contact. The thin white line on the strip marks contact. Amber bars show the hit's relative RMS before smoothing.

## Files and playback

- **clips.js** contains two original synthesized sounds. The four-note phrase uses vibrating string harmonics, a short pick transient and a simulated resonant body. The impact combines filtered noise, a low thump and a brief string ring. Neither uses third-party recordings.
- **Save WAV** exports the current four-second audio track as 48 kHz mono PCM16. Both drive settings export identical audio. Your own file affects Amplitude only.
- Use a standard RIFF WAV under 24 MB. The browser converts other supported sample rates to 48 kHz and averages channels into mono. Extra time is trimmed and short clips get silence at the end. Opposite-polarity channels can cancel when averaged. Reloading discards the imported sound.
- Playback follows the browser's audio clock. The live preview uses a smaller canvas to reduce CPU load. A busy browser can skip a displayed frame and wireless listening devices can add delay. Pause or step through the full-resolution image to verify frame positions. The sample indices in the saved WAV stay fixed.
