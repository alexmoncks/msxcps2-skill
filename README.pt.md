# MSXCPS2

[English](README.md) · **Português** · [Español](README.es.md)

Uma skill para agentes de IA: o método para fazer jogos com cara de fliperama dos anos 90 no MSX com V9968. Parallax em vários planos,
chão em perspectiva, lutadores grandes, carga por fases, música no OPL4 e testes que comparam a tela ponto a ponto. O alvo é 60 quadros
por segundo num Z80 de 3,58 MHz.

## Instalar

Escolha a pasta de um idioma (`pt`, `en` ou `es`) e copie a pasta `msxcps2` que está nela. Instale só uma: são a mesma skill.

| Ferramenta | Para você, em todos os projetos | Em um projeto |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| OpenAI Codex | `~/.agents/skills/` | `.agents/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |

    git clone https://github.com/alexmoncks/msxcps2-skill
    mkdir -p ~/.claude/skills && cp -r msxcps2-skill/pt/msxcps2 ~/.claude/skills/

Outros agentes que seguem o padrão [Agent Skills](https://agentskills.io) funcionam do mesmo jeito; veja em que pasta cada um procura.
Num modelo de conversa sem skills, anexe o `SKILL.md` e a referência do assunto. Ele consegue orientar, mas não compila nem testa a ROM
se não puder executar comandos.

Depois é só pedir, por exemplo: "quero um cenário de feira noturna no V9968".

## O que tem

| Pasta | Conteúdo |
|---|---|
| `SKILL.md` | o caminho de trabalho e as regras que mais economizam tempo |
| `references/` | hardware, desempenho, motor de luta, som, testes e pendências |
| `scripts/` | compactador de páginas de 16 KB |
| `assets/modelo-parallax/` | um projeto que compila: pátio ferroviário com dois trens, com arte original feita por código |

Para compilar o modelo:

    sudo apt install z80asm python3-numpy python3-pil python3-scipy
    cd pt/msxcps2/assets/modelo-parallax && python3 montar.py

## Estado

Os números foram medidos no openMSX. Nada rodou ainda num V9968 real; relatos de quem tem o hardware são bem-vindos. O método foi escrito e
usado com o Claude; não foi testado com outros modelos.

## Contribuir

`pt/` é a origem do código e da arte comuns. Depois de mudar algo lá, rode `python3 tools/sync.py`. Os textos são traduzidos à mão.

## Licença

MIT, incluindo a arte do modelo. Projeto independente, sem ligação com a Capcom, a HRA! ou a MSX Licensing Corporation. "CPS2" só indica o
nível visual que se busca: não há aqui código, arte ou som de jogos de terceiros. Use arte sua ou com licença livre.
