# Video: de la tetera a la Chemex

Montaje vertical 1080 × 1920, 23,976 fps, unos 60 s, con sonido ambiente. Los videos crudos
(C0284 a C0307) y los finales no están en el repositorio por su peso.

- `color.py`: crea un LUT por clip (`luts/`). Iguala exposición y blancos usando la pared o la
  madera como referencia y aplica a todos el mismo acabado: altas luces suaves, contraste leve
  y saturación contenida en rojos y naranjas.
- `montaje.py`: lista de cortes (clip, inicio, fin, velocidad, inicio del audio) y render por tramo.
- `fluidez.py`: C0284 a C0298 se grabaron con cada cuadro repetido (12 imágenes reales por
  segundo; causa probable, obturación más lenta que 1/24). Quita las copias, crea el cuadro
  intermedio con flujo óptico y deja los tramos en `seg_f/`. Va después de `montaje.py`.
- `cuadros-de-referencia.txt`: clip y segundo del cuadro usado para calibrar el color.

Para repetirlo, en una carpeta de trabajo con los crudos en `raw/`: extraer los cuadros de
referencia a `k/<clip>_<segundo>.png` (540 × 960), crear `luts/`, `g/` y `seg/`, correr
`color.py` y `montaje.py`, luego `fluidez.py`, y unir con ffmpeg (`-f concat`)
`seg_f/00` a `12` y `seg/13` a `22`.
