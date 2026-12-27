# Tests and traps

## Method
`testar.py`, in the template, runs the ROM in openMSX, freezes the scene, captures the screen and compares each dot with a picture
made from the planes. Run it at: 98h at 3.58, 5.37 and 7.16 MHz; 88h on an MSX2+; an R800 at both ports.

Accepted as a physical limit: an R800 at 98h, a few hundred wrong dots where floor strips meet.

## To keep the comparison honest
- Refuse a screen with no picture. "0 dots differ" has happened with both the screen and the model black.
- `throttle on` a moment before the capture. With no speed limit the emulator skips frames and the capture is stale.
- `gamma 1`, with no brightness, contrast, noise or scanlines, or the colours do not match.
- When you record a video, check that the ROM is the current one. It is easy to film the previous one.
- Split the figures by situation: an average hides the frame that is late.

## openMSX
- `SDL_AUDIODRIVER=dummy`, `LIBGL_ALWAYS_SOFTWARE=1` and `xvfb-run -a` on a machine with no display.
- `OPENMSX_SYSTEM_DATA` points to the `share` folder of the emulator that knows the V9968.
- `videosource V9968` shows the cartridge at 88h. `z80_freq_locked off` and `z80_freq` change the speed.
- Above 8 MB, check that your openMSX reads the whole ASCII16-X ROM.

## z80asm
- Names that start with `A_`, `L_`, `m_` and the like may be read as registers, with no warning: `LD (HL),L_DIGIT & 255` became
  `LD (HL),L`. Use another prefix, and check the bytes when something writes to the wrong place.
- An `EQU` used before it is defined is 0. `JR` has a short range. Labels repeated across included files collide.

## Python
- `uint8` overflows in silence: `palette * 255 / 31` gives wrong colours. Convert to `float` first.

## Delivery
A guide with installation, the size of each picture and what not to delete; build errors that state the expected size. Follow your own
guide in an empty folder before you send it.
