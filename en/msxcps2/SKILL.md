---
name: msxcps2
description: Method for building games with a 90s arcade look (CPS2 level) on the MSX with the V9968, Z80 and OPL4 — multi-plane parallax, perspective floors, large fighters in Sprite Mode 3, per-stage loading, compression, ASCII16-X MegaROMs, sequenced music, and openMSX tests that compare the screen dot by dot. Use whenever the user mentions MSX, V9968, V9958, VDP, Z80, turbo R, R800, OPL4, MoonSound, openMSX, MegaROM, mapper, parallax, sprites, VRAM, SCREEN 8 or a fighting engine on this hardware, and when they ask for a stage, animation, ROM, performance or frame rate on it, even without naming the skill. Ships with a template project that builds.
---

# MSXCPS2

How to bring the feel of a CPS2 arcade board to an MSX with a V9968: 60 frames per second on a 3.58 MHz Z80. Everything here was
measured in a real project, almost all of it in openMSX. **Nothing has run on a real V9968 yet**; say so when you report results.

## Before you start

- **Original art.** Characters, stages, voices and music must belong to the game's author, be made for the project or carry a free
  licence. The ROM holds the images, so third-party art travels with the game. Use the classics as a yardstick for quality (volume,
  light, weight of the animation), not as a source of art.
- **Honesty.** Report measured numbers, on which machine, and what is still untested.

## The way of working

1. **Decide what changes each frame.** This question sets the performance. Separate: a still picture with per-line scroll (free),
   planes that are redrawn (VDP), objects worked out on the fly (Z80), palette changes (almost free).
2. **Copy `assets/modelo-parallax/`** to a new folder and run `python3 montar.py`. It has planes, floor, trains, camera, meter and
   test. Its `README.md` explains each file. File names and settings are in Portuguese; the guide has a glossary.
3. **Show the art before the code.** Make a preview and let the user judge it: redrawing is cheap, redoing an engine is not.
4. **Measure before you optimise.** Run with instant VDP commands (`set cmdtiming broken` in openMSX): if the time hardly drops, the
   Z80 is the bottleneck. See `references/performance.md`.
5. **Test against a model**, dot by dot, at both ports and several speeds. See `references/testing.md`.
6. **Deliver** ROMs for 98h and 88h, a video, the source and a guide. Build from the package in an empty folder and compare the ROMs.

## Which reference to read

| Subject | File |
|---|---|
| Ports, VRAM, registers, commands, sprites, mapper, limits | `references/hardware.md` |
| Frame rate, bottlenecks, optimisation recipes | `references/performance.md` |
| Fighters, moves, screens, per-stage loading, compression | `references/fighting-engine.md` |
| OPL4, PSG, VGM, voices, sample memory | `references/sound.md` |
| openMSX, tests, assembler and Python traps | `references/testing.md` |
| What still needs validation | `references/pending.md` |

`scripts/lz.py` and `scripts/lzpack.c` pack 16 KB pages in a format the Z80 opens in slices: copy the three files of `scripts/` to
the project and call `lz.pack(list_of_pages)`. It needs a C compiler. `unpack` in `lz.py` shows the format, for writing the Z80
routine.

## Rules that save the most time

- **Take the arithmetic away from the Z80.** If something depends only on the camera's place, store the finished command list in the
  ROM. In the template, together with the cut into rectangles, this took the frame with the train from 17.6 to 11.9 ms on average
  (worst case: from 22 to 13.7).
- **Copy only what is drawn.** Split each plane into rectangles: without holes use HMMM, with holes LMMM, empty ones are skipped.
- **Alternate what is expensive.** Two big objects that never show together cost as much as one.
- **A floor strip is an interrupt.** 2 lines is the smoothest; at 88h, where the bus weighs more, use 4 to 6; on a turbo R with the
  VDP at 98h, 8.
- **The floor starts at the speed of what stands on it**, and the drawn perspective uses the same formula. Otherwise things slide.
- **The camera speeds up and slows down.** Constant speed with a sudden turn makes good parallax look bad.

## Art that does not look childish

The template's first train looked like a flat sheet of paper; what fixed it was starting from how the real thing is built.

- Give volume: a visible roof, a darker side, light from one side only, shadow underneath.
- Take saturation away and add wear: rust that runs down, dust that rises from below, faded paint.
- Fine detail instead of thick outlines: grilles, panels, rivets, handrails. A black outline on everything looks like a cartoon.
- Draw at 4x and reduce by averaging. Check it at the screen's proportion: an MSX dot is wider than tall.
- A stick-figure character ruins a good scene. With no time for a detailed one, leave the scene without it.
