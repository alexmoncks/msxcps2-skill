# Hardware

## Puertos y detección
- V9968 en lugar del VDP: 98h a 9Ch. En cartucho: 88h a 8Ch. Genera dos ROMs, con `PORT_BASE`.
- S#1, bits 1 a 5, da la versión: 2 o más es V9968. Escribe 0 en el puerto base+4 para liberar R#20 y R#21.
- R#20 = 1Fh activa EPAL, SP3, ILNS, SVNS y HS. R#22 y R#24 no existen.
- En 88h, apaga la interrupción del VDP de la máquina (R#1 por el puerto 99h), o interrumpirá también.
- Deja R#15 = 2 fuera de la interrupción: el bit CE queda a un IN de distancia. Cada par de OUT al control necesita DI.

## Memoria
- 4 MB de VRAM: 16 bancos de 256 KB, cada uno con 1024 líneas de 256 puntos en SCREEN 8.
- R#28 y R#14 eligen banco y página para la CPU; R#29, el banco mostrado y el de los sprites; R#30, los bancos de origen y destino de
  los comandos.
- SCREEN 8 con EPAL: 256 colores de 15 bits. El color 0 es el transparente. Para enviar la paleta: R#16 = primer color, y R, G, B (0 a
  31) por el puerto base+2.

## Comandos del VDP
Quince bytes desde R#32, por el puerto indirecto (R#17 = 32): SX, SY, DX, DY, NX, NY (2 bytes cada uno), color, argumento, comando.

| Comando | Byte | Uso |
|---|---|---|
| HMMM | D0h | copia rápida, sin transparencia |
| LMMM con TIMP | 98h | el color 0 no dibuja |
| HMMV | C0h | rellena |
| LRMM | | escala, gira y espeja (con DIX); LMMM no espeja, porque invierte también el origen |

## Scroll
- R#25 = 3 da dos páginas de ancho (512 puntos) y oculta los 8 puntos de la izquierda.
- Para el desplazamiento `o`: R#26 = (o + 7) / 8 y R#27 = -o & 7.
- Interrupción de línea: pide la línea `inicio - 2`; el cambio cae al final de la línea siguiente. Las escrituras en R#26 y R#27 deben ir
  pegadas, y el camino hasta ellas se cuenta en ciclos.
- En un Z80 acelerado, la interrupción espera un poco antes del cambio, según lo medido al encender.

## Sprites del modo 3
- 64 planos, 16 por línea, 15 colores cada uno. Si pasan de 16, un trozo desaparece: planifica las pantallas por línea, no solo por el
  total.
- En el openMSX con V9968 usado aquí, escribe R#6 otra vez después de activar SP3, o la base de los dibujos no cambia.

## ROM
- ASCII16: páginas de 16 KB, hasta 256 bancos (4 MB). ASCII16-X: 12 bits de banco, hasta 64 MB. **El límite adoptado es 8 MB**, lo que
  usa la comunidad.
- Firma en 4010h: `ROM_AS16` o `ASCII16X`.

## Turbo R
El S1990 impone unos 8 µs entre dos accesos a los puertos 98h a 9Bh. Velocidades medidas de escritura en VRAM: 110 KB/s en 98h contra
302 KB/s en 88h con el R800; Z80 a 3,58 MHz, 188; a 7,16 MHz, 378.
