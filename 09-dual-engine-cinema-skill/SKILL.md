---
name: dual-engine-cinema-starter
description: >
  Open-source MIT starter skill for coding deterministic luxury product 3D shots with Claude Code or Antigravity:
  Headless Blender 5.1+ Cycles OptiX (32-bit Studio Softbox World + GPU Fog Glow + Light Linking + 16-bit PNG)
  paired with C-infinity kinetic WebGL2 optics (zero linear AI-slop easing, zero cloud video credits).
license: MIT
---

# Dual-Engine Cinema Starter Skill (`@OPCshanyu` · MIT License)

Use this starter skill when you want an AI coding agent (Claude Code, Antigravity, Cursor, Codex) to produce **repeatable, multi-shot, typography-accurate 3D product commercials and technical explainers locally** instead of rolling dice with cloud text-to-video credits.

## Core Architecture (Why Two Engines Beat One)

1. **Engine 1 — Headless Blender 5.1+ Cycles OptiX (Physical Truth)**:
   - Always separate camera backdrop from reflection environment using `ShaderNodeLightPath` (`Is Camera Ray`): keeps the studio obsidian (`#080A0E`) while feeding crisp 32-bit softbox highlights onto brushed metal and coated glass.
   - Enable real GPU Compositor `Fog Glow` (`scene.render.compositor_device = 'GPU'`) for natural optical halation.
   - Use Blender 5.1 **Object-Selective Light Linking** so hero rim lights sculpt metal without washing out the studio floor.
   - Output **16-bit PNG** (`color_depth = '16'`) under `AgX - Punchy` to eliminate 8-bit shadow banding in dark scenes.
   - Parameterize every physical hero state as a top-level constant (`APERTURE_F = 1.2`, `CAMERA_MODE = "hero"`) so client revisions take 1 line of code and `$0.00` cloud credits.
2. **Engine 2 — Kinetic Typography & Physical Optics (`C∞` Physics, Zero AI Slop)**:
   - Never use linear CSS/JS easing (`t`), rounded SaaS glass cards, or default system fonts (`Arial`/`Inter` default weights).
   - Drive camera sweeps, wipes, and before/after Lab Sliders with a $C^\infty$-smooth velocity curve (`speedRamp`) that starts moving immediately (no dead frame-0 pause) and settles gently without mechanical snaps.
   - Always render an exact camera-locked `--mode clay` pass alongside `--mode hero` so viewers can see 3-layer code → clay → optical proof.

## Quick 3-Command Local Verification

```bash
# 1. Render 1 test frame at f/1.2 wide open (~4s on RTX 3090)
blender --background --factory-startup --python optik01_lens_standalone.py -- --out ./out --mode hero --aperture 1.2 --test-only

# 2. Change ONE parameter (f/1.2 -> f/5.6) — exact same lens, 9 iris blades close down!
blender --background --factory-startup --python optik01_lens_standalone.py -- --out ./out --mode hero --aperture 5.6 --test-only

# 3. Render camera-locked Pass 1 clay pass for before/after Lab Slider comparison
blender --background --factory-startup --python optik01_lens_standalone.py -- --out ./out --mode clay --aperture 1.2 --test-only
```

Then open `kinetic_optics_starter.html` in Chrome and load `test_clay` vs `test_hero_f5.6` to scrub the `28°` optical wipe and Lab Slider interactively.
