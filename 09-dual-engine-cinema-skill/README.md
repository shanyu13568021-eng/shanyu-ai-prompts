# Dual-Engine Cinema Starter (`@OPCshanyu` Episode 2 · MIT License)

Companion open-source starter kit for the YouTube benchmark:
**`Claude + Blender vs Cloud Video AI (Same Ad, Free Skill)`**

No email wall, no paid course, no private wrappers. Everything here runs standalone on a local machine with Blender 5.1+ and a modern browser.

## Files Included

1. **`SKILL.md`** — Drop directly into your Claude Code / Antigravity skills folder so your agent enforces 32-bit softbox worlds, Light Linking, 16-bit PNGs, and $C^\infty$ motion curves instead of generic AI slop.
2. **`optik01_lens_standalone.py`** — Zero-dependency Blender 5.1+ Cycles Python script that procedurally builds the `OPTIK-01 50mm 1:1.2 ASPH` cinema lens (knurled anodized barrel, 3D engraved markings, dual multi-coated optical glass, and 9-blade iris driven by `--aperture 1.2` / `5.6`).
3. **`kinetic_optics_starter.html`** — Zero-dependency interactive browser demo comparing naive linear easing vs $C^\infty$ `speedRamp`, `28°` optical glass wipe, and an interactive before/after Lab Slider.

## Real Measured Receipt (RTX 3090 24GB · Dec 11, 2026)

| Round | Stack | Output | Cloud Credits | Measured Speed | Continuity Across 2 Cuts |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Round 1** | Cloud Video AI (`Omni 1.2 Flash`) | `720p` | `48` (`24`/shot) | `90s` + `91s` | Failed (scrambled barrel scale on Shot 1; morphed into telescope + glued ruler + `OPTIK-01` & `OPTIK-02` on same lens in Shot 2) |
| **Round 2** | Pure WebGL2 Code (No Blender) | `1080p` | `0` | `16 ms/frame` | 100% locked — flat single-bounce glass ceiling |
| **Round 3** | Headless Blender 5.1 Cycles + WebGL2 | `1080p/1440p` 16-bit | `0` | `3.91 s/frame` | **100% locked** across hero, close-up, clay, wide & `f/1.2 -> f/5.6` 1-line edit |

## Quick Start

```bash
blender --background --factory-startup --python optik01_lens_standalone.py -- --out ./renders --mode hero --aperture 1.2 --test-only
blender --background --factory-startup --python optik01_lens_standalone.py -- --out ./renders --mode hero --aperture 5.6 --test-only
blender --background --factory-startup --python optik01_lens_standalone.py -- --out ./renders --mode clay --aperture 1.2 --test-only
```
