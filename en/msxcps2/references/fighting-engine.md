# Fighting engine

Good for any original cast. These techniques worked in a fighting engine on this hardware; its code does not come with this skill.

## Drawing
- Fighters, projectiles, sparks, shadows and bars are mode 3 sprites. A pose is copied to the sprite sheet only when it changes.
- Poses of up to 112 x 128 dots and 15 colours; up to 24 pages of 16 KB per fighter. Beyond that, cut in-between frames, not moves.
- Art made for 384 x 224 shrinks to 256 x 212 with factors 0.667 and 0.946.
- Palette: 0 to 95 in six sets of 16 (score, effects, fighter 1, projectile, fighter 2, whites); 96 to 255 for the stage.
- Check the sheets' scale against each other: a fighter out of proportion shows at once. Compare with a portrait of the right size.

## Game rules already solved
Light and heavy blows, projectile, anti-air, spinning move, Super with three levels, direction commands, standing and crouching guard,
chip damage, combos with a counter, a 99 clock, best of three, computer player, two players, joystick.

## Screens
- Selection, map with the next opponent, "VS", winner with a phrase, ladder of eight fights, ten seconds to continue.
- Count sprites per line and in all (64) before drawing a screen: the winner's lost its phrase by going over.

## Per-stage loading
- Split the VRAM into parts and load pieces while waiting for the blank. Fixed: score and common effects. The rest only while useful.
- Load only the two fighters of the fight and one arena. Start on the next fight during the winner's screen.
- Arena animation by pieces: find the boxes that change and copy only those to the hidden picture.

## Compression
- A byte LZ in 4 KB blocks, opened in 128-byte slices to fit at the end of a frame (`scripts/lz.py`).
- It packs 3648 KB into 1282 KB, but opening a page takes some three times as long as copying it. Leave unpacked what must arrive on
  time.
- Compression does not shorten loading: it trades space for waiting. On a faster Z80 the wait shrinks.

## Code
- Bank 0 is fixed and nearly full: put the screens in a bank of their own, with call gates both ways.
- Animation tables in separate banks, read 8 bytes at a time with a saved copy.
