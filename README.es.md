# MSXCPS2

[English](README.md) · [Português](README.pt.md) · **Español**

Una skill para agentes de IA: el método para hacer juegos con aspecto de recreativa de los 90 en el MSX con V9968. Parallax en varios planos,
suelo en perspectiva, luchadores grandes, carga por fases, música en el OPL4 y pruebas que comparan la pantalla punto por punto. El objetivo
es 60 cuadros por segundo en un Z80 de 3,58 MHz.

## Instalar

Elige la carpeta de un idioma (`es`, `en` o `pt`) y copia la carpeta `msxcps2` que contiene. Instala solo una: son la misma skill.

| Herramienta | Para ti, en todos los proyectos | En un proyecto |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| OpenAI Codex | `~/.agents/skills/` | `.agents/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |

    git clone https://github.com/alexmoncks/msxcps2-skill
    mkdir -p ~/.claude/skills && cp -r msxcps2-skill/es/msxcps2 ~/.claude/skills/

Otros agentes que siguen el estándar [Agent Skills](https://agentskills.io) funcionan igual; mira en qué carpeta busca cada uno.
En un modelo de chat sin skills, adjunta `SKILL.md` y la referencia del tema. Puede orientarte, pero no compila ni prueba la ROM si no puede
ejecutar comandos.

Después solo tienes que pedir, por ejemplo: "quiero un escenario de feria nocturna en el V9968".

## Qué contiene

| Carpeta | Contenido |
|---|---|
| `SKILL.md` | la forma de trabajo y las reglas que más tiempo ahorran |
| `references/` | hardware, rendimiento, motor de lucha, sonido, pruebas y pendientes |
| `scripts/` | compresor de páginas de 16 KB |
| `assets/modelo-parallax/` | un proyecto que compila: un patio ferroviario con dos trenes, con arte original hecho por código |

Para compilar el modelo:

    sudo apt install z80asm python3-numpy python3-pil python3-scipy
    cd es/msxcps2/assets/modelo-parallax && python3 montar.py

## Estado

Los números se midieron en openMSX. Nada ha funcionado todavía en un V9968 real; los informes de quien tenga el hardware son bienvenidos. El
método se escribió y se usó con Claude; no se ha probado con otros modelos.

## Contribuir

`pt/` es el origen del código y del arte comunes. Después de cambiar algo ahí, ejecuta `python3 tools/sync.py`. Los textos se traducen a mano.

## Licencia

MIT, incluido el arte del modelo. Proyecto independiente, sin relación con Capcom, HRA! o MSX Licensing Corporation. "CPS2" solo indica el nivel
visual que se busca: aquí no hay código, arte ni sonido de juegos ajenos. Usa arte tuyo o con licencia libre.
