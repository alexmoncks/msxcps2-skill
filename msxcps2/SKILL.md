---
name: msxcps2
description: Método para fazer jogos com cara de fliperama dos anos 90 (nível CPS2) no MSX com V9968, Z80 e OPL4 — parallax em vários planos, chão em perspectiva, lutadores grandes em Sprite Mode 3, carga por fases, compactação, MegaROM ASCII16-X, música sequenciada e testes no openMSX comparando a tela ponto a ponto. Use sempre que o usuário falar em MSX, V9968, V9958, VDP, Z80, turbo R, R800, OPL4, MoonSound, openMSX, MegaROM, mapper, parallax, sprites, VRAM, SCREEN 8, ou motor de luta nesse hardware, e quando pedir cenário, animação, ROM, desempenho ou quadros por segundo nesse hardware, mesmo sem citar o nome da skill. Traz um projeto-modelo que compila.
---

# MSXCPS2

Como levar a sensação de um fliperama CPS2 a um MSX com V9968: 60 quadros por segundo num Z80 de 3,58 MHz. O que está aqui foi
medido em projeto, quase tudo no openMSX. **Nada rodou ainda num V9968 real**; diga isso ao relatar resultados.

## Antes de começar

- **Arte original.** Personagens, cenários, vozes e música precisam ser do autor do jogo, feitos para o projeto ou com licença livre. A ROM
  carrega as imagens dentro dela, então arte de terceiros vai junto quando o jogo circula. Use os clássicos como régua de qualidade
  (volume, luz, peso da animação), não como fonte de arte.
- **Honestidade.** Relate números medidos, em que máquina, e o que falta testar.

## Caminho de trabalho

1. **Decida o que muda por quadro.** É a pergunta que define o desempenho. Separe: imagem parada com rolagem por linha (de graça),
   planos redesenhados (VDP), objetos calculados na hora (Z80), troca de paleta (quase de graça).
2. **Copie `assets/modelo-parallax/`** para uma pasta nova e rode `python3 montar.py`. Ele já traz planos, chão, trens, câmera,
   medidor e teste. O `LEIA-ME.md` de lá explica cada arquivo.
3. **Mostre a arte antes do código.** Gere uma prévia e deixe o usuário avaliar; refazer desenho é barato, refazer motor não.
4. **Meça antes de otimizar.** Rode com os comandos do VDP instantâneos (`set cmdtiming broken` no openMSX): se o tempo quase não cai,
   o gargalo é o Z80. Veja `references/desempenho.md`.
5. **Teste contra um modelo**, ponto a ponto, nas duas portas e em várias velocidades. Veja `references/testes.md`.
6. **Entregue** ROMs de 98h e 88h, vídeo, fonte e guia. Compile a partir do pacote numa pasta vazia e compare as ROMs.

## Qual referência ler

| Assunto | Arquivo |
|---|---|
| Portas, VRAM, registradores, comandos, sprites, mapper, limites | `references/hardware.md` |
| Quadros por segundo, gargalos, receitas de otimização | `references/desempenho.md` |
| Lutadores, golpes, telas, carga por fases, compactação | `references/motor-de-luta.md` |
| OPL4, PSG, VGM, vozes, memória de amostras | `references/som.md` |
| openMSX, testes, armadilhas do montador e do Python | `references/testes.md` |
| O que falta validar | `references/pendencias.md` |

`scripts/lz.py` e `scripts/lzpack.c` compactam páginas de 16 KB num formato que o Z80 abre em fatias: copie os três arquivos de
`scripts/` para o projeto e use `lz.pack(lista_de_paginas)`. Precisa de um compilador C. A função `unpack`
de `lz.py` mostra o formato, para escrever a rotina em Z80.

## Regras que mais economizam tempo

- **Tire o cálculo do Z80.** Se algo depende só da posição da câmera, grave na ROM a lista de comandos pronta. No pátio, junto com o
  recorte em retângulos, isso baixou o quadro com o trem de 17,6 para 11,9 ms em média (pior caso: de 22 para 13,7).
- **Copie só o que tem desenho.** Divida cada plano em retângulos: sem furo vai por HMMM, com furo por LMMM, vazio não vai.
- **Alterne o que é caro.** Dois objetos grandes que nunca aparecem juntos custam como um.
- **Faixa de chão é interrupção.** 2 linhas é o mais liso; em 88h, onde o barramento pesa mais, use 4 a 6; num turbo R com o VDP em
  98h, 8.
- **O chão começa na velocidade do que está sobre ele**, e a perspectiva desenhada usa a mesma conta. Sem isso, tudo escorrega.
- **Câmera acelera e freia.** Velocidade constante com virada brusca faz um bom parallax parecer ruim.

## Arte que não parece infantil

Lição do pátio: o primeiro trem ficou "folha reta" e "infantil"; o que resolveu foi partir de como o objeto real é.

- Dê volume: teto visível, lateral mais escura, luz de um lado só, sombra embaixo.
- Tire saturação e ponha uso: ferrugem que escorre, poeira de baixo para cima, tinta gasta.
- Detalhe fino em vez de contorno grosso: grades, painéis, rebites, corrimão. Contorno preto em tudo deixa com cara de desenho.
- Desenhe em 4x e reduza por média. Confira na proporção da tela: o ponto do MSX é mais largo que alto.
- Personagem com traço de palito estraga uma cena boa. Se não houver tempo para um personagem detalhado, deixe a cena sem ele.
