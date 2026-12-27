# MSXCPS2

**English** · [Português](README.pt.md) · [Español](README.es.md)

A skill for AI coding agents: a method for building games with a 90s arcade look on the MSX with the V9968. Multi-plane parallax,
perspective floors, large fighters, per-stage loading, OPL4 music and tests that compare the screen dot by dot. The target is 60 frames
per second on a 3.58 MHz Z80.

## Install

Pick a language folder (`en`, `pt` or `es`) and copy its `msxcps2` folder. Install only one: they are the same skill.

| Tool | For you, in every project | In one project |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| OpenAI Codex | `~/.agents/skills/` | `.agents/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |

    git clone https://github.com/alexmoncks/msxcps2-skill
    mkdir -p ~/.claude/skills && cp -r msxcps2-skill/en/msxcps2 ~/.claude/skills/

Other agents that follow the [Agent Skills](https://agentskills.io) standard work the same way; check where each one looks for skills.
With a chat model that has no skills, attach `SKILL.md` and the reference you need. It can advise you, but it cannot build or test the ROM
unless it can run commands.

Then just ask, for example: "I want a night market stage on the V9968".

## What is inside

| Folder | Contents |
|---|---|
| `SKILL.md` | the way of working and the rules that save the most time |
| `references/` | hardware, performance, fighting engine, sound, testing and what is pending |
| `scripts/` | a packer for 16 KB pages |
| `assets/modelo-parallax/` | a project that builds: a railway yard with two trains, with original art made by code |

To build the template:

    sudo apt install z80asm python3-numpy python3-pil python3-scipy
    cd en/msxcps2/assets/modelo-parallax && python3 montar.py

## Status

The figures were measured in openMSX. Nothing has run on a real V9968 yet; reports from people who have the hardware are welcome. The
method was written and used with Claude; it has not been tested with other models.

## Contributing

`pt/` is the source of the shared code and art. After changing them there, run `python3 tools/sync.py`. Texts are translated by hand.

## Licence

MIT, including the template's art. An independent project, not connected with Capcom, HRA! or the MSX Licensing Corporation. "CPS2" only names
the visual level aimed at: there is no code, art or sound from anybody else's games here. Use your own art, or art under a free licence.
