# Performance

A frame has 16.7 ms, or about 59,700 cycles at 3.58 MHz. Leave room: 14 ms in the worst case is comfortable, 16.8 already drops
frames.

## Finding the bottleneck
1. Measure from the start of the frame to "ready", average **and worst case**, for each situation (with and without the big object).
2. Repeat with `set cmdtiming broken`. A big drop: it is the VDP. Almost the same: it is the Z80.
3. Compare 98h with 88h. In the emulator, with the same scene, copies at 88h took longer (the background took 5.6 ms against 1.7). The
   cause was not found, and only real hardware will tell which one holds; design for the slow case.

## Recipes, from the most to the least useful
| Recipe | Effect on the template |
|---|---|
| commands ready in the ROM for each place of the camera (512 bytes each) | without the train, 12.8 to 10.3 ms at 98h |
| optimal rectangles, HMMM where there is no hole | with the train, about 14.5 to 12.2 ms at 98h |
| the sky near the horizon joined to the hills | one transparent layer less, with no loss of depth |
| the lower part of the town without holes | becomes a fast copy |
| distant train and near train take turns | never both costs together |
| wider floor strips at 88h | fewer interrupts, each with some 11 accesses to the VDP |

Result: 13.7 ms in the worst case at 98h and 16.8 at 88h, which is the limit. To add fighters at 88h, lighten a layer.

## Rough budget
- Working out a command on the fly: 1,300 to 1,700 cycles. Sending a finished one from the ROM: about 500.
- A strip's interrupt: some 400 cycles.
- Copying in the emulator, per dot: HMMM 0.05 µs at 98h and 0.15 at 88h; LMMM about 0.2.

## Habits
- The VDP draws while the Z80 thinks: send a long copy first and work out the objects during it.
- Movement counts frames; if the scene may fall behind, count blanks, or everything goes into slow motion.
- The palette animates almost for free: lights, water, fire, a special move's background (12 colours in 28 steps were enough).
- Data in another bank: keep the last items read. Switching banks at each lookup cost frames.
