# Video tetera a Chemex, versión 2 (desde cero)

53,9 s, 1080 × 1920, 23,976 fps, 20 tramos (el 03, cerrar la tapa, quedó fuera). Todo a velocidad normal; solo el drenado (C0304, 11,6 a 26,6 s) va a 5x.

1. `color.py`: lleva madera y pared de cada clip a los mismos valores (parte de `luts9/`, ver `../igualar.py`).
2. `a_onnx.py`: convierte los pesos RIFE 4.6 de nihui/rife-ncnn-vulkan (MIT) a ONNX.
3. `montaje.py`: C0284 a C0299 traen 12 imágenes reales por segundo; quita las copias y crea la intermedia
   con `rife.py`. Lista de cortes en `E`.
4. Unión con la skill `ffmpeg-skill edit`. Orden: 00 01 02 04+05 06 07 09 08 10 … 15 16+17 18 19+20
   (`+` = disolvencia de 0,25 s), `--fade-out 0.4 --crf 17`.
5. `audio.py` nivela los tramos y `ffmpeg-skill edit --audio a.wav --lufs -15` cierra.

Los scripts llaman a los de la carpeta superior con sus nombres de trabajo: `grade_all` = `color.py`,
`final9` = `fluidez.py`, `build6` = `montaje.py`. Los videos no están en el repositorio por su peso.
