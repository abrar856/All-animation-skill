---
name: video-production-suite
description: Unified master video, 2D/3D animation, AMV editing, shader, and Colab GPU rendering skill suite combining all 34 custom skills and production rules.
---

# Video Production Suite (34-Skill Master Hub)

This single skill consolidates all 34 custom video, animation, AMV, 3D, shader, and rendering workflows into one router.

## Mandatory Pre-Generation Intake (7 Items)
Before generating any new video, always ask for:
1. **Topic**
2. **Orientation**: Vertical (`9:16`) or Horizontal (`16:9`)
3. **Length** (default `30s`)
4. **Style** (always include visual preview thumbnails)
5. **Source file(s)**, if needed
6. **Reference video**, if needed
7. **Script**, if any

## Core Locked Rules
- **Pure animated videos ONLY** — never deliver still-image Ken Burns slideshows pretending to be animation.
- **MP4 vs. GPU ZIP delivery:**
  - Deliver a finished **MP4** directly when feasible natively (2D vector/cartoon, bean-head stickman, software 3D low-poly, AMVs/FFmpeg).
  - Deliver a ready-to-run **Colab GPU `.zip`** (with `render_gpu.py` + `index.html` + mastered audio) whenever true WebGL/Three.js GPU quality is required.
- **AMV overlays:** Use uploaded overlays **only when and where necessary**, placed **strictly behind characters** (foreground cutout/mask).
- **Audio mastering:** Narration-led target `~ -14.1 to -14.6 LUFS`, true peak `<= -1.0 dBTP`.

## Verified Google Colab Tesla T4 EGL Fix
On Colab Ubuntu 24.04 containers, `/usr/share/glvnd/egl_vendor.d/` ships only `50_mesa.json`, causing headless Chromium to fall back to CPU SwiftShader. Every Colab GPU script in this suite must:
1. Write `{"file_format_version":"1.0.0","ICD":{"library_path":"/usr/lib64-nvidia/libEGL_nvidia.so.0"}}` to `/usr/share/glvnd/egl_vendor.d/10_nvidia.json` if missing.
2. Set `LD_LIBRARY_PATH=/usr/lib64-nvidia:$LD_LIBRARY_PATH` and `__EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/10_nvidia.json` before launching Chromium with `--use-gl=angle --use-angle=gl-egl`.
3. Silence harmless `ConnectionResetError` / `BrokenPipeError` in the local HTTP server.

## Unified 34-Skill Router

### 2D & Storytelling (7)
- **`cartoon-audio-short`** *(Native 2D MP4 or Colab 3D cards)*: Make a vertical animated cartoon short with flat 2D bean-head stickman characters, plum-ink outlines, and synthesized music/SFX at half the voice level.
- **`cartoon-history-2d`** *(Native 2D / Chromium)*: 60-75s vertical 2D cartoon history Short in a polished vector look (white round heads, shiny eyes, patterned costumes, word-pop captions).
- **`dan-koe`** *(Native 2D / WebGL)*: Minimal black-and-white line art reel: one white dot grows into a hairline tree splitting at every step with calm lowercase lines.
- **`graph`** *(Native 2D / HTML)*: Minimal line-graph reel animation: smooth line draws itself while a big stat counter climbs to the final value.
- **`kurzgesagt`** *(Native 2D / HTML)*: Kurzgesagt-style flat-vector space explainer shot with deep navy-purple space, glowing planets, rounded tags, and clean captions.
- **`minimalistic-graphics`** *(Native 2D / HTML)*: Minimal black-and-white line art reel: thin outlined steps rise one by one while a white dot hops up into an orbit.
- **`vox`** *(Native 2D / HTML)*: Vox-style paper-collage explainer shot: folded paper map, halftone cut-outs, red yarn, bold label strips, and highlighter swipe.

### 3D & Game-Era (12)
- **`breakdown`** *(Colab GPU / Three.js)*: 3D exploded-view animation: device comes apart layer by layer with thin leader lines and labels.
- **`exploded-view`** *(Colab GPU / Three.js)*: Interactive 3D explainer in three.js with staged exploded slider, x-ray shells, section cuts, and pinned leader labels.
- **`low-poly`** *(Colab GPU / Native SW 3D)*: PS1/N64-era low-poly 3D animation with chunky pixels, wobbly vertices, dithering, warm lighting, and yellow outlined captions.
- **`map-route`** *(Colab GPU / Three.js)*: 3D map route reel: clean white city, coloured route draws itself while camera follows, bouncing pin, and ETA card.
- **`minecraft`** *(Colab GPU / Three.js)*: Minecraft-style blocky voxel animation: builds block-by-block with bounce, procedural 16x16 textures, smoke, and pixel text.
- **`ps2`** *(Colab GPU / Three.js)*: PS2-era (2001-2005) game scene reel: soft low-res 3D, wet neon streets, fog, interlace lines, and radar/wanted HUD.
- **`render-reel`** *(Colab GPU / Three.js)*: Short 3D motion-in-process product reel cutting through studio looks, finish swaps, scan lines, and wireframe reveals.
- **`short-2d-in-3d`** *(Colab GPU / Three.js)*: 30-45s vertical '2D in 3D' true-story Short: flat 2D puppet characters acting inside real 3D sets.
- **`sims`** *(Colab GPU / Three.js)*: 2004 life-sim style cutaway house reel with floating crystal, glossy need bars, and pop-up game message.
- **`threejs-scene`** *(Colab GPU / Three.js)*: Real-time 3D websites/scenes in three.js from code alone with procedural geometry, sky/sun, soft shadows, and bloom.
- **`zach-3d-films`** *(Colab GPU / Three.js)*: 9:16 3D cartoon 'what if' explainer short (procedural characters, slow-mo impacts, red force ripple, 1-3 word captions).
- **`zach-d-films`** *(Colab GPU / Three.js)*: Alias for zach-3d-films: 9:16 3D cartoon 'what if' explainer short in code with three.js.

### AMV, VFX & Shaders (3)
- **`anime-edit`** *(Native MP4 (FFmpeg/CV))*: Pro anime fight edits & AMVs: beat/accent sync, kinetic captions, text behind characters, cutouts, flashes, and RIFE slow-mo.
- **`roblox-vfx`** *(Roblox Studio / Ref)*: Roblox VFX and combat effects: wind, slash, pillar, impact, aura, crater, hit-stop, and camera shake.
- **`shader-art-coding`** *(Colab GPU / WebGL2)*: Procedural GLSL fragment shaders (Shadertoy & WebGL2): SDF raymarching, terrain, water, clouds, and multipass feedback.

### Motion, Web & Pipeline (10)
- **`aftereffects-py-aep`** *(Local / AE)*: Edit, inspect, create, and validate After Effects .aep projects offline with py-aep.
- **`alpha-cutout`** *(Local / FFmpeg)*: Chroma-plate keying to deliver stacked-alpha MP4, VP9 alpha WebM, or keyed WebP sequences.
- **`anthropic`** *(Colab GPU / WebGL)*: Quiet film-like 'locked horizon' match-cut reel using procedural shaders across changing worlds.
- **`cursor-rig`** *(Web / Canvas)*: Illustrated character head-turn pose grid that follows the cursor smoothly with spring physics and blinking.
- **`ffmpeg-skill`** *(Native MP4 (FFmpeg))*: One-command video/audio edit with self-check: cut, join, crossfade, 9:16 crop, captions, loudness, and compression.
- **`frame-capture`** *(Colab GPU / Chromium)*: Virtual-clock 60fps MP4 recorder for WebGL/Three.js/Canvas/CSS pages plus side-by-side comparisons.
- **`hyperframes`** *(Chromium / MP4)*: HTML-to-video render contract and workflow for launch films, explainers, charts, captions, and overlays.
- **`motion-assets`** *(Asset planning)*: Plan and generate cohesive AI hero images, start/end frames, and loops with prompt/cost logging.
- **`scroll-film`** *(Web / Scroll)*: Scroll-scrubbed pinned video sections with seamless clip chaining, phone budgets, and reduced motion.
- **`site-check`** *(Local / Chromium)*: Headless browser QA across desktop/tablet/phone in Chromium & WebKit with frame-time and WebGL checks.

### Compute & Transcription (2)
- **`google-colab`** *(Colab CLI / GPU)*: Provision, sync, run, and cleanly tear down Colab cloud GPUs (T4/L4/A100) with zero-idle-burn accounting.
- **`openai-whisper`** *(Local CPU/GPU)*: Local speech-to-text transcription and timestamps with Whisper CLI (no API key).
