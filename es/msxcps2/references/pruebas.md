# Pruebas y trampas

## Método
`testar.py`, en el modelo, ejecuta la ROM en openMSX, congela la escena, captura la pantalla y compara cada punto con una imagen montada
a partir de los planos. Pruébala en: 98h a 3,58, 5,37 y 7,16 MHz; 88h en un MSX2+; R800 en los dos puertos.

Aceptado como límite físico: R800 en 98h, unos cientos de puntos erróneos en las uniones del suelo.

## Para que la comparación sea honesta
- Rechaza una pantalla sin imagen. Ya pasó: "0 puntos diferentes" con la pantalla y el modelo en negro.
- `throttle on` un instante antes de la captura. Sin límite de velocidad el emulador salta cuadros y la captura llega atrasada.
- `gamma 1`, sin brillo, contraste, ruido ni líneas, o los colores no coinciden.
- Al grabar vídeo, comprueba que la ROM es la actual. Es fácil grabar la anterior.
- Separa los números por situación: la media esconde el cuadro que se retrasa.

## openMSX
- `SDL_AUDIODRIVER=dummy`, `LIBGL_ALWAYS_SOFTWARE=1` y `xvfb-run -a` en una máquina sin pantalla.
- `OPENMSX_SYSTEM_DATA` apunta a la carpeta `share` del emulador que conoce el V9968.
- `videosource V9968` muestra el cartucho en 88h. `z80_freq_locked off` y `z80_freq` cambian la velocidad.
- Por encima de 8 MB, comprueba que tu openMSX lee la ROM ASCII16-X entera.

## z80asm
- Los nombres que empiezan por `A_`, `L_`, `m_` y parecidos pueden leerse como registros, sin aviso: `LD (HL),L_DIGIT & 255` se convirtió
  en `LD (HL),L`. Usa otro prefijo y mira los bytes cuando algo escriba donde no debe.
- Un `EQU` usado antes de definirse vale 0. `JR` tiene poco alcance. Las etiquetas repetidas entre archivos incluidos chocan.

## Python
- `uint8` se desborda en silencio: `paleta * 255 / 31` da colores erróneos. Convierte antes a `float`.

## Entrega
Guía con la instalación, el tamaño de cada imagen y lo que no hay que borrar; errores del montador que digan el tamaño esperado. Sigue tu
propia guía en una carpeta vacía antes de enviarla.
