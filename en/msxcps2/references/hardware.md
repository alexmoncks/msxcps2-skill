# Hardware

## Ports and detection
- V9968 in place of the VDP: 98h to 9Ch. As a cartridge: 88h to 8Ch. Build two ROMs, with `PORT_BASE`.
- S#1, bits 1 to 5, gives the version: 2 or more is a V9968. Write 0 to port base+4 to unlock R#20 and R#21.
- R#20 = 1Fh turns on EPAL, SP3, ILNS, SVNS and HS. R#22 and R#24 do not exist.
- At 88h, turn off the interrupt of the machine's own VDP (R#1 through port 99h), or it interrupts too.
- Keep R#15 = 2 outside the interrupt: the CE bit is one IN away. Each pair of OUTs to the control port needs DI.

## Memory
- 4 MB of VRAM: 16 banks of 256 KB, each with 1024 lines of 256 dots in SCREEN 8.
- R#28 and R#14 choose bank and page for the CPU; R#29, the bank on show and the sprites' bank; R#30, the source and destination
  banks of the commands.
- SCREEN 8 with EPAL: 256 colours of 15 bits. Colour 0 is transparent. To send the palette: R#16 = first colour, then R, G, B (0 to
  31) through port base+2.

## VDP commands
Fifteen bytes from R#32 on, through the indirect port (R#17 = 32): SX, SY, DX, DY, NX, NY (2 bytes each), colour, argument, command.

| Command | Byte | Use |
|---|---|---|
| HMMM | D0h | fast copy, no transparency |
| LMMM with TIMP | 98h | colour 0 does not draw |
| HMMV | C0h | fill |
| LRMM | | scales, rotates and mirrors (with DIX); LMMM does not mirror, because it reverses the source too |

## Scroll
- R#25 = 3 gives a width of two pages (512 dots) and hides the 8 dots on the left.
- For an offset `o`: R#26 = (o + 7) / 8 and R#27 = -o & 7.
- Line interrupt: ask for line `start - 2`; the change falls at the end of the next line. The writes to R#26 and R#27 must be next to
  each other, and the way to them is counted in cycles.
- On an accelerated Z80 the interrupt waits a little before the change, measured at power-on.

## Mode 3 sprites
- 64 planes, 16 on a line, 15 colours each. Beyond 16 a piece vanishes: plan screens line by line, not only by the total.
- In the openMSX with V9968 used here, write R#6 again after turning SP3 on, or the pattern base does not change.

## ROM
- ASCII16: 16 KB pages, up to 256 banks (4 MB). ASCII16-X: 12-bit banks, up to 64 MB. **The ceiling adopted is 8 MB**, which is what
  the community uses.
- Signature at 4010h: `ROM_AS16` or `ASCII16X`.

## Turbo R
The S1990 imposes about 8 µs between two accesses to ports 98h to 9Bh. Measured VRAM write rates: 110 KB/s at 98h against 302 KB/s at
88h on the R800; Z80 at 3.58 MHz, 188; at 7.16 MHz, 378.
