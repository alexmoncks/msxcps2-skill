# Patio ferroviario

Demo de parallax para el V9968: cielo, sierra, ciudad, patio, vías y andén, cada uno a su velocidad, con un tren que pasa por las vías de
vez en cuando y otro a lo lejos. Son 60 cuadros por segundo en un Z80 de 3,58 MHz. El arte es original y está hecho por código
(`arte.py`). Necesita un V9968; la ROM es ASCII16 de 1 MB.

Teclas: izquierda y derecha mueven la cámara, espacio devuelve el paseo automático, ESC congela la escena.

## Compilar

Una sola vez (Linux, o WSL en Windows):

    sudo apt install z80asm python3-numpy python3-pil python3-scipy

Después, con cada cambio:

    python3 montar.py

Salen `out/PATIO_98.ROM` (V9968 en lugar del VDP de la máquina) y `out/PATIO_88.ROM` (V9968 en cartucho, en el puerto 88h).

## Cambiar el arte

Cada plano es un PNG en `camadas/`. Edítalo, o indica otro en `patio.cfg`, y ejecuta `montar.py`. Lo transparente deja ver el plano de
atrás. El montador reduce todo junto a 254 colores y avisa si un tamaño está mal.

| Archivo | Tamaño | Qué es |
|---|---|---|
| `ceu.png` | 512 x 76 | el cielo alto, con las nubes |
| `serra.png` | 512 x 64 | los montes, con el cielo del horizonte |
| `cidade.png` | 512 x 46 | casas, iglesia y árboles |
| `patio.png` | 512 x 140 | lo que está de pie detrás de las vías |
| `trilhos.png` | 512 x 24 | balasto, traviesas y raíles |
| `chao.png` | 512 x 48 | el andén, como se ve con la cámara en el centro |
| `trem1_...` a `trem4_...` | hasta 256 x 128 | la locomotora y los vagones |
| `trem_longe.png` | hasta 256 x 100 | el tren lejano |
| `painel.png`, `algarismos.png` | 256 x 12, 80 x 12 | el medidor y sus cifras |

- En `[planos]`, cada línea es `nombre = archivo, primera línea en la pantalla, velocidad`, del más lejano al más cercano. Caben hasta 6.
- Juntos, los planos deben cubrir todas las líneas por encima del suelo: donde nadie dibuja, queda el cuadro anterior.
- La altura del suelo puede cambiar (de 20 a 100); los planos ocupan el resto de las 212 líneas.
- Las zonas sin huecos se copian más rápido, y las vacías no se copian. El montador encuentra los rectángulos solo.
- `arte.py` **rehace todos los PNG** y borra tus cambios. Ejecútalo solo para cambiar el arte por código.

Usa arte tuyo o con una licencia que lo permita: la ROM lleva las imágenes dentro.

## Velocidades, trenes y suelo

Están en `patio.cfg`, cada una con su comentario.

- La velocidad 1 es la de la línea de los pies; cuanto menor, más lejos parece.
- `composicao` es el orden de los vagones desde la locomotora, y `distancia`, cuántos puntos hay de uno a otro.
- `comeca` es la velocidad de la primera línea del suelo. Si la cambias, cambia también la perspectiva del dibujo: en `arte.py` es la
  constante `C` (`comeca` = C / (C + 36)).
- `faixa`: cuántas líneas del suelo se mueven juntas. Menos es más suave y gasta más Z80 y bus, porque cada franja es una interrupción.

Si el medidor baja de 60, quita vagones con mucha transparencia, une planos o aumenta `faixa`.

## Glosario

| En los archivos | Español | En los archivos | Español |
|---|---|---|---|
| ceu, serra, cidade | cielo, sierra, ciudad | arquivo | archivo |
| patio, trilhos, chao | patio, vías, suelo | depois_de | dibujado después de |
| trem, trem_longe | tren, tren lejano | pausa | pausa |
| comeca | empieza en | pontos_por_quadro | puntos por cuadro |
| linha_dos_pes | línea de los pies | montar.py | montar |
| faixa, faixa_larga | franja, franja ancha | testar.py | probar |

## Cómo funciona

1. Las imágenes están en los bancos 0 y 2 de la VRAM. La pantalla tiene dos lugares de 256 x 164 en el banco 1: uno se muestra y el otro se
   redibuja.
2. Para cada posición de la cámara, el montador graba en la ROM los comandos del VDP que dibujan los planos, ya recortados a la pantalla.
   El Z80 solo los envía. Solo los trenes se calculan al momento.
3. Los rectángulos sin huecos van por HMMM y los demás por LMMM, donde el color 0 no dibuja.
4. El suelo es una imagen fija de 512 puntos. Una interrupción por franja cambia R#26 y R#27.
5. La cámara acelera y frena: el paseo automático es un seno, y las teclas cambian la velocidad poco a poco.

`z80asm` lee los nombres que empiezan por `A_` o `L_` como registros en `LD (HL),nombre & 255`, sin avisar. La parte de la interrupción
que cambia R#26 y R#27 está contada en ciclos: después de tocarla, ejecuta la prueba.

## Probar

    OPENMSX=/ruta/a/openmsx python3 testar.py 98 C-BIOS_V9968_JP 8
    OPENMSX=/ruta/a/openmsx EXT=HRA_V9968 python3 testar.py 88 C-BIOS_MSX2+ 8

Necesita un openMSX con V9968 y una máquina que lo tenga. `MHZ=7159090` cambia la velocidad del Z80. Medido en el emulador; ninguna versión
ha funcionado todavía en un V9968 real:

| Máquina | Cuadros por segundo | Pantallas |
|---|---|---|
| Z80 a 3,58 / 5,37 / 7,16 MHz, puerto 98h | 60 | iguales al modelo |
| Z80 a 3,58 MHz, puerto 88h | 60 | iguales |
| R800, puerto 88h | 60 | iguales |
| R800, puerto 98h | 60 | unos 250 puntos erróneos en las uniones del suelo |
