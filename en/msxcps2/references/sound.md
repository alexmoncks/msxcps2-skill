# Sound

## OPL4 (MoonSound)
- Music as notes: up to 16 channels on voices 8 to 23, with one pool of samples in the ROM for all the songs. Voices 0 to 7 are left
  for effects, speech and the announcer.
- Five songs cost 432 KB of instruments and 224 KB of notes; a single recorded one took 1.3 MB.
- With 512 KB of RAM on the card there is room for the fight's theme, the "VS" music, voices at 11 kHz and effects. With less, play a
  recorded song.
- Load by stage: the theme arrives during the "VS" screen, in about 4 s at 3.58 MHz.
- Score: commands per blank (note, volume, pitch, silence, wait). In a full frame, what can wait goes to the next.
- Samples with little treble can use a lower rate.
- Timer 2 counts blocks. Let it interrupt only far from the floor strips, or the scroll change comes late.

## Without OPL4
- Effects synthesised on the PSG. Speech in 4 bits at 7800 Hz, with the game stopped while it plays.

## Where the material comes from
Compose it, commission it or use music under a free licence. VGM logs are a way to convert your own music made in a tracker.

## Checking
Compare the whole memory of the OPL4 with what was put in the ROM and, for the audio, timbre, notes and rhythm with the forecast.
