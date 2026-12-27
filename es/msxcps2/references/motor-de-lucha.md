# Motor de lucha

Sirve para cualquier elenco original. Son técnicas que funcionaron en un motor de lucha en este hardware; su código no acompaña a esta
skill.

## Dibujo
- Luchadores, proyectiles, chispas, sombras y barras son sprites del modo 3. La pose solo se copia a la hoja de sprites cuando cambia.
- Pose de hasta 112 x 128 puntos y 15 colores; hasta 24 páginas de 16 KB por luchador. Si se pasa, quita cuadros intermedios, no golpes.
- El arte hecho para 384 x 224 se reduce a 256 x 212 con factores 0,667 y 0,946.
- Paleta: de 0 a 95 en seis juegos de 16 (marcador, efectos, luchador 1, proyectil, luchador 2, blancos); de 96 a 255 para el escenario.
- Compara la escala de las hojas entre sí: un luchador fuera de proporción se nota enseguida. Compara con un retrato de tamaño correcto.

## Reglas de juego ya resueltas
Golpes flojos y fuertes, proyectil, antiaéreo, giratorio, Súper con tres niveles, comandos de dirección, defensa de pie y agachado, daño
al defender, combos con contador, reloj de 99, al mejor de tres, rival controlado por la máquina, dos jugadores, joystick.

## Pantallas
- Selección, mapa con el próximo rival, "VS", ganador con frase, escalera de ocho combates, diez segundos para continuar.
- Cuenta los sprites por línea y en total (64) antes de dibujar una pantalla: la del ganador perdió la frase por pasarse del límite.

## Carga por fases
- Divide la VRAM en partes y carga trozos mientras esperas el retrazo. Fijos: marcador y efectos comunes. El resto, solo mientras sirve.
- Carga solo los dos luchadores del combate y un escenario. Empieza el siguiente en la pantalla del ganador.
- Animación del escenario por trozos: busca las cajas que cambian y copia solo esas en la imagen oculta.

## Compresión
- LZ por bytes en bloques de 4 KB, abierto en partes de 128 bytes para caber al final de un cuadro (`scripts/lz.py`).
- Comprime 3648 KB en 1282 KB, pero abrir una página tarda unas tres veces lo que copiarla. Deja sin comprimir lo que debe llegar a
  tiempo.
- Comprimir no acorta la carga: cambia espacio por espera. En un Z80 más rápido, la espera baja.

## Código
- El banco 0 es fijo y está casi lleno: pon las pantallas en un banco propio, con puertas de llamada en los dos sentidos.
- Tablas de animación en bancos aparte, leídas de 8 en 8 bytes con copia guardada.
