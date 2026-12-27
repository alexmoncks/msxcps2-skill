# Railway yard

A parallax demo for the V9968: sky, hills, town, yard, tracks and platform, each at its own speed, with a train that goes by on the
tracks now and then and another one far away. 60 frames per second on a 3.58 MHz Z80. The art is original and made by code
(`arte.py`). It needs a V9968; the ROM is a 1 MB ASCII16.

Keys: left and right move the camera, space gives it back to the automatic ride, ESC freezes the scene.

## Build

Once (Linux, or WSL on Windows):

    sudo apt install z80asm python3-numpy python3-pil python3-scipy

Then, after each change:

    python3 montar.py

This makes `out/PATIO_98.ROM` (V9968 in place of the machine's VDP) and `out/PATIO_88.ROM` (V9968 in a cartridge, at port 88h).

## Change the art

Each plane is a PNG in `camadas/`. Edit it, or name another one in `patio.cfg`, and run `montar.py`. Transparent areas show the plane
behind. The builder reduces everything together to 254 colours and tells you when a size is wrong.

| File | Size | What it is |
|---|---|---|
| `ceu.png` | 512 x 76 | the upper sky, with the clouds |
| `serra.png` | 512 x 64 | the hills, with the sky near the horizon |
| `cidade.png` | 512 x 46 | houses, church and trees |
| `patio.png` | 512 x 140 | what stands behind the tracks |
| `trilhos.png` | 512 x 24 | ballast, sleepers and rails |
| `chao.png` | 512 x 48 | the platform, as it looks with the camera in the middle |
| `trem1_...` to `trem4_...` | up to 256 x 128 | the locomotive and the wagons |
| `trem_longe.png` | up to 256 x 100 | the distant train |
| `painel.png`, `algarismos.png` | 256 x 12, 80 x 12 | the meter and its digits |

- In `[planos]`, each line is `name = file, first line on the screen, speed`, from the farthest to the nearest. Up to 6 fit.
- Together the planes must cover every line above the floor: where nobody draws, the previous frame stays.
- The floor's height can change (20 to 100); the planes take the rest of the 212 lines.
- Areas with no hole copy faster, and empty ones are not copied. The builder finds the rectangles by itself.
- `arte.py` **makes all the PNGs again** and wipes your edits. Run it only to change the art by code.

Use your own art, or art whose licence allows it: the ROM holds the pictures.

## Speeds, trains and floor

They are in `patio.cfg`, each with a comment.

- Speed 1 is that of the feet's line; the lower, the farther it looks.
- `composicao` is the order of the wagons from the locomotive on, and `distancia`, how many dots there are from one to the next.
- `comeca` is the speed of the floor's first line. If you change it, change the drawn perspective too: in `arte.py` it is the constant
  `C` (`comeca` = C / (C + 36)).
- `faixa`: how many floor lines move together. Fewer is smoother and takes more Z80 and bus, because each strip is an interrupt.

If the meter leaves 60, remove wagons with much transparency, join planes or raise `faixa`.

## Glossary

| In the files | English | In the files | English |
|---|---|---|---|
| planos | planes | arquivo | file |
| ceu, serra, cidade | sky, hills, town | velocidade | speed |
| patio, trilhos, chao | yard, tracks, floor | depois_de | drawn after |
| trem, trem_longe | train, distant train | pausa | pause |
| comeca | starts at | pontos_por_quadro | dots per frame |
| linha_dos_pes | feet's line | montar.py | build |
| faixa, faixa_larga | strip, wide strip | testar.py | test |

## How it works

1. The pictures are in banks 0 and 2 of the VRAM. The screen has two places of 256 x 164 in bank 1: one shows, the other is redrawn.
2. For each place of the camera, the builder writes to the ROM the VDP commands that draw the planes, cut to the screen. The Z80 only
   sends them. Only the trains are worked out on the fly.
3. Rectangles with no hole go by HMMM and the others by LMMM, where colour 0 does not draw.
4. The floor is a still picture of 512 dots. One interrupt per strip changes R#26 and R#27.
5. The camera speeds up and slows down: the automatic ride is a sine, and the keys change the speed little by little.

`z80asm` reads names that start with `A_` or `L_` as registers in `LD (HL),name & 255`, with no warning. The part of the interrupt that
changes R#26 and R#27 is counted in cycles: after touching it, run the test.

## Test

    OPENMSX=/path/to/openmsx python3 testar.py 98 C-BIOS_V9968_JP 8
    OPENMSX=/path/to/openmsx EXT=HRA_V9968 python3 testar.py 88 C-BIOS_MSX2+ 8

It needs an openMSX with the V9968 and a machine that has it. `MHZ=7159090` changes the Z80's speed. Measured in the emulator; no
version has run on a real V9968 yet:

| Machine | Frames per second | Screens |
|---|---|---|
| Z80 at 3.58 / 5.37 / 7.16 MHz, port 98h | 60 | equal to the model |
| Z80 at 3.58 MHz, port 88h | 60 | equal |
| R800, port 88h | 60 | equal |
| R800, port 98h | 60 | about 250 wrong dots where floor strips meet |
