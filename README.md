# MSXCPS2

Uma skill para o Claude com o método para fazer jogos com cara de fliperama dos anos 90 no MSX com V9968: parallax em vários planos,
chão em perspectiva, lutadores grandes, carga por fases, música no OPL4 e testes que comparam a tela ponto a ponto. O alvo é 60
quadros por segundo num Z80 de 3,58 MHz.

*A Claude skill for building 90s-arcade-style games on the MSX with the V9968 video chip. Documentation is in Portuguese.*

## Instalar

- **Claude Code:** `git clone https://github.com/alexmoncks/msxcps2-skill` e copie a pasta `msxcps2` para `~/.claude/skills/`.
- **Aplicativo do Claude:** compacte a pasta `msxcps2` em ZIP e envie na tela de skills.

Depois é só pedir, por exemplo: "quero um cenário de feira noturna no V9968".

## O que tem

| Pasta | Conteúdo |
|---|---|
| `msxcps2/SKILL.md` | o caminho de trabalho e as regras que mais economizam tempo |
| `msxcps2/references/` | hardware, desempenho, motor de luta, som, testes e pendências |
| `msxcps2/scripts/` | compactador de páginas de 16 KB |
| `msxcps2/assets/modelo-parallax/` | um projeto que compila: pátio ferroviário com dois trens, com arte original feita por código |

Para compilar o modelo:

    sudo apt install z80asm python3-numpy python3-pil python3-scipy
    cd msxcps2/assets/modelo-parallax && python3 montar.py

## Estado

Os números foram medidos no openMSX. Nada rodou ainda num V9968 real; relatos de quem tem o hardware são bem-vindos.

## Licença

MIT, incluindo a arte do modelo. Projeto independente, sem ligação com a Capcom, a HRA! ou a MSX Licensing. "CPS2" só indica o nível
visual que se busca: não há aqui código, arte ou som de jogos de terceiros. Use arte sua ou com licença livre.
