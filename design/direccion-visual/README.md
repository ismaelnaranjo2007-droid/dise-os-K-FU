# Dirección visual de Instagram — Kafu

Estado: **propuesta en revisión** (aún no es el `DESIGN.md` definitivo).

## Sistema: foto directa + lámina de diseño
Cada publicación se arma con dos tipos de lámina y nada más:

1. **Lámina de foto**: foto real a pantalla completa. El texto va directo sobre una zona
   de alto contraste de la propia foto (pasto oscuro → texto blanco; mesa clara → texto
   carbón). Nunca texto dentro de recuadros sobre la foto, nunca foto dentro de un marco.
2. **Lámina de diseño**: sin foto. Fondo blanco con cuadrícula fina, como la hoja técnica
   de un barista: nombre grande, ficha con datos en tabla, precio y tiempos en azul tinta.

| Pieza | Lámina 1 | Lámina 2+ |
|---|---|---|
| Producto + precio | Foto del producto con su nombre | Ficha: uso, datos, precio, WhatsApp |
| Guía de preparación | Lámina de diseño con receta y línea de tiempo | Pasos (diseño) y fotos del proceso |
| Llegadas y stock | Foto con "Llegó" sobre zona clara u oscura | Ficha del producto |

Maquetas: `sistema.html` → `sistema-png/` (render con
`node design/tools/render-instagram.js design/direccion-visual/sistema.html design/direccion-visual/sistema-png`).

## Paleta
| Rol | Color |
|---|---|
| Carbón Kafu (texto, logo) | `#2C303A` |
| Blanco (fondo de láminas de diseño, texto sobre fotos oscuras) | `#FFFFFF` |
| Azul tinta (precio, tiempos, datos clave) | `#2142C4` |
| Línea de cuadrícula | `#E4E6EC` |

Sin degradados. El azul tinta solo marca cifras y acciones; nunca fondos.

## Tipografía
- **Poppins** 600 para títulos y precio; 400–500 para textos. Es la familia que acompaña al
  descriptor "COFFEE GEAR" del logo.
- **Geist Mono** solo para datos medidos: gramos, temperatura, tiempos y fichas técnicas.

## Reglas de foto (para las próximas sesiones)
- Dejar **una zona limpia** (pasto, pared, mesa) de al menos un tercio de la foto para el
  texto. Los recortes actuales del feed tienen poco aire; por eso el texto de la maqueta
  de la Chemex es más chico.
- Mantener el estilo que ya funciona: equipo negro sobre madera cálida o al aire libre.
- Texto dentro de x = 60…1020 px: la cuadrícula del perfil recorta el post 4:5 a 3:4.
- Nunca imágenes generadas con IA.

## Textos
- Sin palabras de "barato" (barato, ganga, remate). Hablar de valor y accesibilidad.
- Sin exagerar características: datos reales y concretos.
- Precios y datos de las maquetas son **de ejemplo** hasta tener la lista de precios.

## Historial
- `direcciones.html` / `tablero-comparativo.png`: primera ronda (Hoja de receta, Foto +
  etiqueta, Lo habitual). Descartada en parte por la regla de no poner texto en recuadros
  sobre la foto ni fotos en marcos; de ella quedan la lámina de diseño de Hoja de receta y
  la foto a pantalla completa.
