# Video: de la tetera a la Chemex

Montaje vertical 1080 × 1920, 23,976 fps, unos 70 s, con sonido ambiente. Los videos crudos
(C0284 a C0307) y los finales no están en el repositorio por su peso.

- `color.py`: crea un LUT por clip (`luts/`). Iguala exposición y blancos usando la pared o la
  madera como referencia y aplica a todos el mismo acabado: altas luces suaves, contraste leve
  y saturación contenida en rojos y naranjas.
- `montaje.py`: lista de cortes (clip, inicio, fin, velocidad, inicio del audio) y render por tramo.
- `fluidez.py`: C0284 a C0298 se grabaron con cada cuadro repetido (12 imágenes reales por
  segundo; causa probable, obturación más lenta que 1/24). Quita las copias, crea el cuadro
  intermedio con flujo óptico, aplica el color y la nitidez, y deja los 20 tramos definitivos en
  `final/`. Va después de `montaje.py`, del que toma el audio y la duración.
- `igualar.py` (con `med.py`): segunda pasada de color. Toma un cuadro de cada tramo (`u/00.png` a
  `19.png`, 540 × 960, con el color de `color.py`), iguala las tomas de la tetera cerrada a C0293
  y lleva la madera de las demás al mismo tono. Escribe `luts9/`, que usa `fluidez.py`.
- `nitidez.py`: enfoque en dos radios con protección de grano y límite de halos.
- `cuadros-de-referencia.txt`: clip y segundo del cuadro usado para calibrar el color.

Para repetirlo, en una carpeta de trabajo con los crudos en `raw/`: extraer los cuadros de
referencia a `k/<clip>_<segundo>.png` (540 × 960), crear `luts/`, `g/` y `seg/`, correr
`color.py` y `montaje.py`, luego `fluidez.py` (crear antes `final/`), y unir con ffmpeg (`-f concat`) `final/00` a `19`.

Velocidad: todos los tramos van a velocidad normal (1x), salvo el drenado visto desde arriba
(C0304, 11,6 a 26,6 s), que va a 5x. Es preferencia del cliente; no acelerar los demás.
