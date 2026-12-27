# Rendimiento

El cuadro tiene 16,7 ms, unos 59.700 ciclos a 3,58 MHz. Deja margen: 14 ms en el peor caso es cómodo, 16,8 ya pierde cuadros.

## Encontrar el cuello de botella
1. Mide desde el inicio del cuadro hasta "listo", con media **y peor caso**, por situación (con y sin el objeto grande).
2. Repite con `set cmdtiming broken`. Baja mucho: es el VDP. Casi igual: es el Z80.
3. Compara 98h con 88h. En el emulador, con la misma escena, las copias en 88h tardaron más (el fondo, 5,6 ms contra 1,7). No se encontró
   la causa, y solo el hardware real dirá cuál vale; diseña para el caso lento.

## Recetas, de la que más rindió a la que menos
| Receta | Efecto en el modelo |
|---|---|
| comandos listos en la ROM por posición de cámara (512 bytes cada una) | sin tren, de 12,8 a 10,3 ms en 98h |
| rectángulos óptimos, HMMM donde no hay huecos | con tren, de unos 14,5 a 12,2 ms en 98h |
| unir el cielo del horizonte a la sierra | una capa transparente menos, sin perder profundidad |
| parte baja de la ciudad sin huecos | pasa a ser copia rápida |
| tren lejano y tren cercano alternados | nunca los dos costes a la vez |
| franjas de suelo más anchas en 88h | menos interrupciones, cada una con unos 11 accesos al VDP |

Resultado: 13,7 ms en el peor caso en 98h y 16,8 en 88h, ya en el límite. Para poner luchadores en 88h, aligera una capa.

## Presupuesto aproximado
- Calcular un comando al momento: de 1.300 a 1.700 ciclos. Enviar uno ya hecho desde la ROM: unos 500.
- Interrupción de una franja: unos 400 ciclos.
- Copia en el emulador, por punto: HMMM 0,05 µs en 98h y 0,15 en 88h; LMMM cerca de 0,2.

## Hábitos
- El VDP dibuja mientras el Z80 piensa: envía primero una copia larga y calcula los objetos durante ella.
- El movimiento cuenta cuadros; si la escena puede retrasarse, cuenta retrazos, o todo irá a cámara lenta.
- La paleta anima casi gratis: luces, agua, fuego, el fondo de un golpe especial (bastaron 12 colores en 28 pasos).
- Datos en otro banco: guarda los últimos leídos. Cambiar de banco en cada consulta costó cuadros.
