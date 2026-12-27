# Hardware

## Portas e detecção
- V9968 no lugar do VDP: 98h a 9Ch. Em cartucho: 88h a 8Ch. Monte duas ROMs, com `PORT_BASE`.
- S#1, bits 1 a 5, dá a versão: 2 ou mais é V9968. Escreva 0 na porta base+4 para liberar R#20 e R#21.
- R#20 = 1Fh liga EPAL, SP3, ILNS, SVNS e HS. R#22 e R#24 não existem.
- Em 88h, desligue a interrupção do VDP da máquina (R#1 pela porta 99h), senão ele interrompe junto.
- Deixe R#15 = 2 fora da interrupção: o bit CE fica a um IN de distância. Cada par de OUT no controle precisa de DI.

## Memória
- 4 MB de VRAM: 16 bancos de 256 KB, cada um com 1024 linhas de 256 pontos em SCREEN 8.
- R#28 e R#14 escolhem o banco e a página para a CPU; R#29, o banco mostrado e o dos sprites; R#30, os bancos de origem e destino dos
  comandos.
- SCREEN 8 com EPAL: 256 cores de 15 bits. A cor 0 é a transparente. Para enviar a paleta: R#16 = primeira cor, e R, G, B (0 a 31)
  pela porta base+2.

## Comandos do VDP
Quinze bytes a partir de R#32, pela porta indireta (R#17 = 32): SX, SY, DX, DY, NX, NY (2 bytes cada), cor, argumento, comando.

| Comando | Byte | Uso |
|---|---|---|
| HMMM | D0h | cópia rápida, sem transparência |
| LMMM com TIMP | 98h | a cor 0 não desenha |
| HMMV | C0h | preenche |
| LRMM | | escala, gira e espelha (com DIX); o LMMM não espelha, porque inverte a origem junto |

## Rolagem
- R#25 = 3 dá duas páginas de largura (512 pontos) e esconde os 8 pontos da esquerda.
- Para o deslocamento `o`: R#26 = (o + 7) / 8 e R#27 = -o & 7.
- Interrupção de linha: peça a linha `inicio - 2`; a troca cai no fim da linha seguinte. As escritas em R#26 e R#27 têm de ficar
  coladas, e o caminho até elas é contado em ciclos.
- Num Z80 acelerado, a interrupção espera um pouco antes de trocar, medido ao ligar.

## Sprites do modo 3
- 64 planos, 16 por linha, 15 cores cada. Passou de 16, um pedaço some: planeje as telas por linha, não só pelo total.
- No openMSX com V9968 usado aqui, escreva R#6 de novo depois de ligar SP3, senão a base dos desenhos não muda.

## ROM
- ASCII16: páginas de 16 KB, até 256 bancos (4 MB). ASCII16-X: 12 bits de banco, até 64 MB. **O teto adotado é 8 MB**, o que a
  comunidade usa.
- Assinatura em 4010h: `ROM_AS16` ou `ASCII16X`.

## Turbo R
O S1990 impõe cerca de 8 µs entre dois acessos às portas 98h a 9Bh. Taxas medidas de escrita na VRAM: 110 KB/s em 98h contra 302 KB/s
em 88h no R800; Z80 a 3,58 MHz, 188; a 7,16 MHz, 378.
