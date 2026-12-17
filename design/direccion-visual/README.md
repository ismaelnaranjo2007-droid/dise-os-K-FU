# Dirección visual de Instagram — Kafu

Estado: **aprobado**. El sistema está fijado en `DESIGN.md` (raíz); este README guarda el
detalle de fotos, mediciones e historial.

## Sistema: foto directa + lámina de diseño
Cada publicación se arma con dos tipos de lámina y nada más:

1. **Lámina de foto**: foto real a pantalla completa. El texto va directo sobre una zona
   de alto contraste de la propia foto (pasto oscuro → texto blanco; mesa clara → texto
   carbón). Nunca texto dentro de recuadros sobre la foto, nunca foto dentro de un marco.
2. **Lámina de diseño**: sin foto. Fondo blanco liso, como la hoja técnica de un barista:
   nombre grande, ficha con datos en tabla, cifras y tiempos en azul tinta.

| Pieza | Lámina 1 | Lámina 2+ |
|---|---|---|
| Producto | Foto del producto con su nombre | Ficha: uso, datos, "precio en el catálogo", WhatsApp |
| Guía de preparación | Lámina de diseño con la receta | Tiempos, pasos (diseño) y fotos del proceso |
| Llegadas y stock | "Llegó" en lámina de diseño, o en foto si tiene zona limpia | Ficha del producto |

Maquetas: `sistema.html` → `sistema-png/` (render con
`node design/tools/render-instagram.js design/direccion-visual/sistema.html design/direccion-visual/sistema-png`).

## Reglas de composición (verificadas automáticamente)
`design/tools/render-instagram.js` revisa cada pieza al renderizarla y marca con ✗ lo
que no cumpla:

| Regla | Medida en una pieza de 1080 × 1350 |
|---|---|
| Margen de respeto del producto (con su base) | ≥ 96 px a los lados (la cuadrícula del perfil recorta 34 px por lado), ≥ 64 px arriba y abajo |
| El texto nunca toca el producto | ≥ 48 px de aire entre cualquier texto y el producto |
| Sin zonas saturadas | ≥ 32 px entre bloques de texto |
| Zona segura del texto | x 60…1020, y 60…1290 |

En las láminas de foto, el producto se declara en la sección con
`data-producto="x1,y1,x2,y2; …"`: un rectángulo por cada parte del producto (cuerpo, base,
perillas…), medido en la pieza ya recortada.
Los bloques de texto llevan la clase `bloque`.

Además, de forma manual: el texto se apoya en una zona lisa (pared, pasto, mesa), sin hojas
ni objetos detrás, con contraste de al menos 3:1 en texto grande (≥ 24 px) y 4.5:1 en texto
menor.

### Densidad por lámina
- Lámina de foto: nombre del producto y una indicación corta. El logo va en las láminas de
  diseño, no sobre la foto.
- Ficha de producto: nombre, una línea de uso, hasta 4 datos, remisión al catálogo y llamado a WhatsApp.
- Guía: una idea por lámina (la portada lleva receta; los tiempos van en la siguiente).
- Llegada: "Llegó", el nombre del producto y el llamado a WhatsApp.

## Paleta
| Rol | Color |
|---|---|
| Carbón Kafu (texto, logo) | `#2C303A` |
| Blanco (fondo de láminas de diseño, texto sobre fotos oscuras) | `#FFFFFF` |
| Azul tinta (tiempos, datos clave, "WhatsApp") | `#2142C4` |
| Gris de apoyo (textos secundarios) | `#6B6F78` |

Sin degradados. El azul tinta solo marca cifras y acciones; nunca fondos.

## Tipografía
- **Poppins** 600 para títulos; 400–500 para textos. Es la familia que acompaña al
  descriptor "COFFEE GEAR" del logo.
- **Geist Mono** solo para datos medidos: gramos, temperatura, tiempos y fichas técnicas.

## Reglas de foto (para las próximas sesiones)
- Encuadrar **más abierto**: el producto completo, con su báscula o base, ocupando como
  máximo unos dos tercios del alto, con aire en los cuatro lados.
- Dejar **una zona lisa** (pared, pasto, mesa) de al menos un tercio de la foto para el
  texto, sin hojas ni objetos.
- Esa zona debe ser **claramente oscura o claramente clara**, nunca gris medio: una pared
  oscura o sombra profunda para texto blanco, o una mesa o pared clara para texto carbón.
  En la foto del vaso la pared es gris medio y ninguna posición ni color supera ~4.7:1 de
  contraste mediano; una pared clara con texto carbón llega a ~8.5:1 (medido en la foto de
  la tetera).
- Las capturas del feed actual no sirven para publicar: están recortadas al ras. Usar los
  originales de `brand/fotos/` (1333×2000, 2:3; el recorte 4:5 deja 334 px de juego vertical).
- Qué sale de las fotos originales (medido):
  - **knockbox-2…6**: producto en la mitad superior y madera limpia debajo. Texto carbón
    sobre la madera: mediana 5,5:1 y 4,3:1 en la veta más oscura (`knockbox-5`, pieza 1).
    Producto centrado; texto alineado a la izquierda debajo; el grupo, centrado en vertical.
  - **kit-espresso-piezas**: madera más clara (~7:1), pero las piezas están repartidas;
    el texto tiene que ir en el tercio inferior, por encima del borde oscuro de la mesa.
  - **estacion-espresso-1/2**: buena madera al centro (~6,8:1); la franja inferior es el
    canto oscuro de la mesa (no va texto ahí).
  - **tetera-electrica-1…4** y **moka-1…3**: el producto llena la foto. Van **sin texto**,
    como segunda lámina (en la llegada: `tetera-electrica-4`, pico hacia la derecha), y el texto en la lámina de diseño.
  - **portafiltro-1** (mango cortado por el borde) y **portafiltro-3** (con mano): no sirven
    como foto principal con texto.
- Mantener el estilo que ya funciona: equipo negro sobre madera cálida o al aire libre.
- Texto dentro de x = 60…1020 px: la cuadrícula del perfil recorta el post 4:5 a 3:4.
- Nunca imágenes generadas con IA.

## Textos
- Sin palabras de "barato" (barato, ganga, remate). Hablar de valor y accesibilidad.
- Sin exagerar características: datos reales y concretos.
- **Las publicaciones no llevan precios**: los precios van solo en el catálogo. Las
  publicaciones remiten al catálogo y a WhatsApp.
- Datos de las maquetas marcados "Por confirmar" hasta tener la ficha real del producto.

## Historial
- `direcciones.html` / `tablero-comparativo.png`: primera ronda (Hoja de receta, Foto +
  etiqueta, Lo habitual). Descartada en parte por la regla de no poner texto en recuadros
  sobre la foto ni fotos en marcos; de ella quedan la lámina de diseño de Hoja de receta y
  la foto a pantalla completa.
