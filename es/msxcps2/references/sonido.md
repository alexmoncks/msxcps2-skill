# Sonido

## OPL4 (MoonSound)
- Música en notas: hasta 16 canales en las voces 8 a 23, con un depósito de muestras en la ROM común a todas las canciones. Las voces 0 a
  7 quedan para efectos, voces y narrador.
- Cinco canciones costaron 432 KB de instrumentos y 224 KB de notas; una sola grabada ocupó 1,3 MB.
- Con 512 KB de RAM en la tarjeta caben el tema del combate, la música del "VS", voces a 11 kHz y efectos. Con menos, toca una grabada.
- Carga por fase: el tema llega durante el "VS", en unos 4 s a 3,58 MHz.
- Partitura: comandos por retrazo (nota, volumen, altura, silencio, espera). En un cuadro lleno, lo que puede esperar pasa al siguiente.
- Las muestras con pocos agudos pueden ir a una frecuencia menor.
- El timer 2 cuenta bloques. Deja que interrumpa solo lejos de las franjas del suelo, o el cambio de scroll se retrasa.

## Sin OPL4
- Efectos sintetizados en el PSG. Voz en 4 bits a 7800 Hz, con el juego parado mientras suena.

## Origen del material
Compón, encarga o usa música con licencia libre. Los registros VGM sirven para convertir música propia hecha en un tracker.

## Comprobar
Compara toda la memoria del OPL4 con lo que se puso en la ROM y, en el audio, timbre, notas y ritmo con lo previsto.
