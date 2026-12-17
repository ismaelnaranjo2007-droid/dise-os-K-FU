# Guía para elegir (o tomar) la foto principal de un post

Sirve para la lámina 1 de cada carrusel de producto: foto a pantalla completa con el nombre
del producto escrito directamente sobre ella.

## Lo que la foto necesita

1. **Archivo original**, no captura de Instagram: idealmente 1080 px de ancho o más, en
   vertical (4:5) o con espacio para recortarla a 4:5.
2. **Producto completo con aire**: el producto y su base (báscula, mesa) no tocan ningún
   borde. Como guía, el producto ocupa como máximo dos tercios del alto de la foto.
3. **Una zona lisa para el texto**, de al menos un tercio de la foto, arriba o abajo del
   producto: pared, mesa, pasto parejo o cielo. Sin hojas, flores ni objetos detrás.
4. **Esa zona es claramente oscura o claramente clara**, nunca gris medio:
   - Pared o fondo **oscuro** → texto blanco.
   - Mesa o pared **clara** (blanco, beige claro, madera muy clara) → texto carbón.

## Ejemplos del feed actual

| Foto | ¿Sirve? | Por qué |
|---|---|---|
| Vaso con sorbete (pared gris) | No | Pared gris medio: ningún color de texto supera ~4.7:1; la báscula toca el borde inferior |
| Tetera para estufa (mesa clara) | Casi | La mesa clara da 8.5:1 con texto carbón, pero el pico y el asa tocan los bordes |
| Chemex sobre báscula (pasto) | No | El pasto tiene manchas claras y oscuras; la báscula toca los bordes |

Lo más cercano a lo ideal es la **tetera sobre la mesa clara**: si existe una toma un poco
más abierta, con el pico y el asa completos, sirve tal cual.

## Cómo enviarla
Sube la foto aquí en la conversación (o a `brand/fotos/`). Al renderizar, el script
`design/tools/render-instagram.js` verifica el margen del producto y la distancia del texto.
