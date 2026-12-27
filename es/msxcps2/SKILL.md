---
name: msxcps2
description: Método para hacer juegos con aspecto de recreativa de los 90 (nivel CPS2) en el MSX con V9968, Z80 y OPL4 — parallax en varios planos, suelo en perspectiva, luchadores grandes en Sprite Mode 3, carga por fases, compresión, MegaROM ASCII16-X, música secuenciada y pruebas en openMSX que comparan la pantalla punto por punto. Úsala siempre que el usuario mencione MSX, V9968, V9958, VDP, Z80, turbo R, R800, OPL4, MoonSound, openMSX, MegaROM, mapper, parallax, sprites, VRAM, SCREEN 8 o un motor de lucha en este hardware, y cuando pida un escenario, animación, ROM, rendimiento o cuadros por segundo en él, aunque no nombre la skill. Incluye un proyecto modelo que compila.
---

# MSXCPS2

Cómo llevar la sensación de una recreativa CPS2 a un MSX con V9968: 60 cuadros por segundo en un Z80 de 3,58 MHz. Lo que hay aquí se
midió en un proyecto real, casi todo en openMSX. **Nada ha funcionado todavía en un V9968 real**; dilo al presentar resultados.

## Antes de empezar

- **Arte original.** Personajes, escenarios, voces y música deben ser del autor del juego, hechos para el proyecto o con licencia
  libre. La ROM lleva las imágenes dentro, así que el arte ajeno viaja con el juego. Usa los clásicos como vara de medir la calidad
  (volumen, luz, peso de la animación), no como fuente de arte.
- **Honestidad.** Da números medidos, en qué máquina, y lo que falta por probar.

## Forma de trabajo

1. **Decide qué cambia en cada cuadro.** Es la pregunta que define el rendimiento. Separa: imagen fija con scroll por línea (gratis),
   planos que se redibujan (VDP), objetos calculados al momento (Z80), cambios de paleta (casi gratis).
2. **Copia `assets/modelo-parallax/`** a una carpeta nueva y ejecuta `python3 montar.py`. Ya trae planos, suelo, trenes, cámara,
   medidor y prueba. Su `LEEME.md` explica cada archivo. Los nombres de archivos y ajustes están en portugués; la guía trae un
   glosario.
3. **Enseña el arte antes que el código.** Haz una vista previa y deja que el usuario la juzgue: rehacer un dibujo es barato, rehacer
   un motor no.
4. **Mide antes de optimizar.** Ejecuta con los comandos del VDP instantáneos (`set cmdtiming broken` en openMSX): si el tiempo casi no
   baja, el cuello de botella es el Z80. Mira `references/rendimiento.md`.
5. **Prueba contra un modelo**, punto por punto, en los dos puertos y a varias velocidades. Mira `references/pruebas.md`.
6. **Entrega** ROMs de 98h y 88h, vídeo, fuente y guía. Compila desde el paquete en una carpeta vacía y compara las ROMs.

## Qué referencia leer

| Tema | Archivo |
|---|---|
| Puertos, VRAM, registros, comandos, sprites, mapper, límites | `references/hardware.md` |
| Cuadros por segundo, cuellos de botella, recetas de optimización | `references/rendimiento.md` |
| Luchadores, golpes, pantallas, carga por fases, compresión | `references/motor-de-lucha.md` |
| OPL4, PSG, VGM, voces, memoria de muestras | `references/sonido.md` |
| openMSX, pruebas, trampas del ensamblador y de Python | `references/pruebas.md` |
| Lo que falta por validar | `references/pendientes.md` |

`scripts/lz.py` y `scripts/lzpack.c` comprimen páginas de 16 KB en un formato que el Z80 abre por partes: copia los tres archivos de
`scripts/` al proyecto y usa `lz.pack(lista_de_paginas)`. Necesita un compilador de C. `unpack`, en `lz.py`, muestra el formato, para
escribir la rutina en Z80.

## Reglas que más tiempo ahorran

- **Quítale el cálculo al Z80.** Si algo depende solo de la posición de la cámara, graba en la ROM la lista de comandos ya hecha. En el
  modelo, junto con el recorte en rectángulos, esto bajó el cuadro con el tren de 17,6 a 11,9 ms de media (peor caso: de 22 a 13,7).
- **Copia solo lo que tiene dibujo.** Divide cada plano en rectángulos: sin huecos va por HMMM, con huecos por LMMM, vacío no va.
- **Alterna lo que es caro.** Dos objetos grandes que nunca aparecen juntos cuestan como uno.
- **Una franja de suelo es una interrupción.** 2 líneas es lo más suave; en 88h, donde el bus pesa más, usa de 4 a 6; en un turbo R con
  el VDP en 98h, 8.
- **El suelo empieza a la velocidad de lo que está encima**, y la perspectiva dibujada usa la misma cuenta. Si no, todo resbala.
- **La cámara acelera y frena.** Una velocidad constante con un giro brusco hace que un buen parallax parezca malo.

## Arte que no parezca infantil

El primer tren del modelo parecía una hoja de papel; lo que lo arregló fue partir de cómo es el objeto real.

- Da volumen: techo visible, lateral más oscuro, luz de un solo lado, sombra debajo.
- Quita saturación y pon uso: óxido que chorrea, polvo que sube desde abajo, pintura gastada.
- Detalle fino en vez de contorno grueso: rejillas, paneles, remaches, barandillas. Un contorno negro en todo parece un dibujo animado.
- Dibuja a 4x y reduce por media. Compruébalo en la proporción de la pantalla: el punto del MSX es más ancho que alto.
- Un personaje de palitos estropea una buena escena. Si no hay tiempo para uno detallado, deja la escena sin él.
