---
name: Kafu Coffee Gear
description: Sistema visual de Instagram de Kafu — foto real directa y lámina de diseño tipo hoja de barista.
colors:
  carbon-kafu: "#2C303A"
  blanco: "#FFFFFF"
  azul-tinta: "#2142C4"
  gris-apoyo: "#6B6F78"
  azul-claro: "#9DB0FF"
  gris-claro: "#B4B8C0"
typography:
  display:
    fontFamily: "Poppins, sans-serif"
    fontSize: "112px"
    fontWeight: 600
    lineHeight: 0.98
    letterSpacing: "-0.04em"
  photo-title:
    fontFamily: "Poppins, sans-serif"
    fontSize: "104px"
    fontWeight: 600
    lineHeight: 1.02
    letterSpacing: "-0.03em"
  body:
    fontFamily: "Poppins, sans-serif"
    fontSize: "32px"
    fontWeight: 400
    lineHeight: 1.4
  label:
    fontFamily: "Poppins, sans-serif"
    fontSize: "26px"
    fontWeight: 500
    lineHeight: 1.35
  data:
    fontFamily: "Geist Mono, monospace"
    fontSize: "96px"
    fontWeight: 500
    lineHeight: 1
    letterSpacing: "-0.04em"
  data-row:
    fontFamily: "Geist Mono, monospace"
    fontSize: "30px"
    fontWeight: 400
    lineHeight: 1
  note:
    fontFamily: "Geist Mono, monospace"
    fontSize: "20px"
    fontWeight: 500
    lineHeight: 1
    letterSpacing: "0.06em"
spacing:
  margen-texto: "108px"
  margen-producto-lados: "96px"
  margen-producto-vertical: "64px"
  aire-producto: "48px"
  aire-bloques: "32px"
  zona-segura: "60px"
components:
  lamina-diseno:
    backgroundColor: "{colors.blanco}"
    textColor: "{colors.carbon-kafu}"
    size: "1080x1350"
  historia:
    backgroundColor: "{colors.blanco}"
    textColor: "{colors.carbon-kafu}"
    size: "1080x1920"
  lamina-diseno-oscura:
    backgroundColor: "{colors.carbon-kafu}"
    textColor: "{colors.blanco}"
    size: "1080x1350"
  ficha-fila:
    textColor: "{colors.carbon-kafu}"
    typography: "{typography.data-row}"
    padding: "26px 0"
  accion-whatsapp:
    textColor: "{colors.carbon-kafu}"
    typography: "{typography.label}"
  titulo-foto:
    textColor: "{colors.carbon-kafu}"
    typography: "{typography.photo-title}"
---

# Design System: Kafu Coffee Gear

Fuente de verdad construida: `design/direccion-visual/sistema.html` (renders en
`sistema-png/`, verificador en `design/tools/render-instagram.js`). Detalle de fotos y
mediciones: `design/direccion-visual/README.md`. Contexto de producto: `PRODUCT.md`.

## Overview
**Creative North Star: "La hoja del barista"**

Kafu se ve como el equipo que vende: negro mate, madera cálida y datos exactos. Cada
publicación usa solo dos materiales: la **foto real** del producto a pantalla completa, sin
nada encima salvo texto directo sobre una zona lisa de la propia foto, y la **lámina de
diseño**, una hoja blanca con nombre grande, ficha en tabla y cifras en azul tinta, como
la libreta de recetas de un barista.

El aire es parte del producto: pocas piezas de información por lámina, el producto
respirando hacia los bordes y el texto lejos de él. Rechazado de forma explícita: imágenes
generadas con IA, degradados, texto dentro de recuadros sobre la foto, fotos dentro de
marcos, vocabulario de "barato" y descripciones exageradas.

**Key Characteristics:**
- Formato 4:5 (1080 × 1350) para publicaciones y 9:16 (1080 × 1920) para historias. Dos tipos
  de lámina y nada más.
- Foto real a sangre; texto directo sobre zona lisa y de alto contraste.
- Lámina de diseño blanca, sin cuadrícula ni decoración.
- Poppins para palabras, Geist Mono solo para datos medidos.
- Un solo acento (azul tinta) para cifras y acciones.

## Colors
Paleta casi monocroma tomada del logo, con un único acento frío.

### Primary
- **Carbón Kafu** (#2C303A): logo, títulos, texto sobre zonas claras de la foto (madera,
  pared blanca), líneas de la ficha.

### Secondary
- **Azul tinta** (#2142C4): tiempos de la guía, cifras clave y la palabra
  "WhatsApp" del llamado. Nunca fondos ni superficies grandes.

### Neutral
- **Blanco** (#FFFFFF): fondo de la lámina de diseño; texto sobre zonas claramente oscuras
  de una foto.
- **Gris de apoyo** (#6B6F78): línea de uso, etiquetas de la ficha, notas.

### Sobre fondo carbón (lámina oscura)
- **Azul claro** (#9DB0FF, 6,3:1 sobre carbón): reemplaza al azul tinta, que sobre carbón
  baja a 1,7:1.
- **Gris claro** (#B4B8C0, 6,6:1 sobre carbón): reemplaza al gris de apoyo (2,6:1).

### Named Rules
**The Sin Degradados Rule.** Todo color es plano. Ningún degradado, ni en fondos, ni en
texto, ni para "rescatar" el contraste sobre una foto.

**The Un Acento Rule.** El azul tinta marca solo cifras y acciones; si algo más pide color,
va en carbón.

## Typography
**Display / Body Font:** Poppins (sans-serif), la geométrica que acompaña al descriptor
"COFFEE GEAR" del logo. **Data Font:** Geist Mono (monospace), para que las cifras se lean
como medidas.

### Hierarchy
- **Display** (600, 112px, 0.98, -0.04em): nombre del producto o título de la guía en la
  lámina de diseño. Puede crecer para una sola palabra ("Llegó", 220px).
- **Photo title** (600, 104px, 1.02, -0.03em): nombre del producto sobre la foto.
- **Data** (Geist Mono 500, 96px, -0.04em): cifras de receta (g, °C, proporción); la unidad
  va en Poppins 500 40px.
- **Data row** (Geist Mono 400, 30px): filas de la ficha.
- **Body** (400, 32px, 1.4, máx. 720px, gris de apoyo): línea de uso o de apoyo.
- **Label** (500, 26px): "Desliza →", llamado a WhatsApp.
- **Note** (Geist Mono 500, 20px, 0.06em, mayúsculas, gris de apoyo): notas como "Por
  confirmar".

### Named Rules
**The Mono Mide Rule.** Geist Mono solo para valores medidos (gramos, temperatura, tiempos,
fichas). Nunca para títulos ni frases.

## Layout
Pieza de 1080 × 1350. Margen de texto de 108px a la izquierda y derecha en la lámina de
diseño; logo abajo a la izquierda (150px de ancho, a 96px del borde inferior) y llamado
abajo a la derecha. El texto vive dentro de x 60…1020, y 60…1290: la cuadrícula del
perfil recorta el 4:5 a 3:4 (unos 34px por lado).

### Named Rules
**The Margen de Respeto Rule.** El producto (con su base) queda a ≥ 96px de los lados y
≥ 64px arriba y abajo. Lo verifica `render-instagram.js`.

**The El Texto No Toca Rule.** Entre cualquier texto y el producto hay ≥ 48px; entre
bloques de texto, ≥ 32px. Si no cabe, se quita información.

**The Zona Lisa Rule.** El texto sobre foto va en una zona lisa (pared, mesa) que sea
claramente clara u oscura, con ≥ 3:1 en texto grande y ≥ 4.5:1 en texto menor, medido.
Si la foto no tiene esa zona, la lámina de foto va sin texto y el texto pasa a una lámina
de diseño.

**The Eje Rule.** En la foto de producto, el producto va centrado en horizontal y el grupo
producto + texto se centra en vertical; el texto va debajo del producto, alineado a la
izquierda en el margen de 108px.

## Elevation & Depth
Plano. Sin sombras, sin capas ni tarjetas: la única profundidad es la de la foto real.

## Shapes
Sin esquinas redondeadas ni marcos. Las únicas formas son las líneas de 2px en carbón que
separan las filas de la ficha, el eje de 3px de la línea de tiempo y sus puntos circulares
de 25px en azul tinta.

## Components
### Lámina de foto
Foto real del producto a sangre (recortada desde los originales de `brand/fotos/`), con
título en carbón o blanco según la zona y "Desliza →". Sin logo. También puede ir sin
texto cuando el producto llena la foto.

### Lámina de diseño
Fondo blanco, título display arriba a la izquierda (top 132px), contenido, logo completo
abajo a la izquierda y llamado abajo a la derecha.

**Variante oscura** (aprobada en la llegada de la tetera): la misma lámina con fondo
carbón, texto, logo y líneas de la ficha en blanco, azul claro en lugar del azul tinta y
gris claro en lugar del gris de apoyo. Dentro de una misma publicación, todas las láminas
de diseño usan la misma variante.

### Ficha de producto
Tabla de hasta 4 filas: etiqueta en gris de apoyo a la izquierda, valor en carbón a la
derecha, líneas de 2px arriba y abajo, 26px de relleno vertical. Debajo, una línea en carbón que remite al
catálogo ("Precio y disponibilidad en nuestro catálogo."). Nunca un precio.

### Datos de receta
Rejilla de 2 × 2: cifra en Geist Mono 96px con unidad en Poppins, descripción en 26px gris.

### Línea de tiempo
Eje horizontal de 3px con puntos de 25px en azul tinta; tiempos en Geist Mono 48px azul y
cantidad debajo, alternando arriba y abajo del eje.

### Pasos
Lista numerada para guías: número en Geist Mono 44px azul tinta, verbo en Poppins 600
40px y una línea de 26px en gris de apoyo; filas separadas por líneas de 2px en carbón,
30px de relleno vertical. Hasta 4 pasos por lámina.

### Líneas guía
Para señalar piezas de una foto sin poner texto sobre ella: líneas de 3px en carbón con un
punto de 7px de radio en la pieza, trazadas sobre la madera sin cruzar ningún producto.
Salen por el borde derecho y la lámina de diseño siguiente las recibe a la misma altura,
de modo que al deslizar se ven continuas; ahí terminan en otro punto con el nombre
(Poppins 600 34px) y una descripción corta (24px, gris de apoyo). Solo tramos horizontales
y verticales.

### Historia (9:16)
Aprobada el 2026-12-18 (historias de Navidad, `design/publicaciones/historia-regalo.html`).
Las mismas dos láminas a 1080 × 1920, con las mismas reglas de producto y texto. Zona segura
de texto: x 60…1020, y 250…1580 (arriba va el perfil y abajo la barra de respuesta). Título
display arriba (top 300px), logo de 170px a la izquierda en y 1440 y llamado a la derecha a
la misma altura. Los stickers (encuesta, enlace) se ponen en la app, en un espacio libre
reservado en la lámina; en la vista de trabajo se marca con una línea punteada que no se
exporta. Se verifica con `node design/tools/render-historia.js <archivo.html> <carpeta>`.

### Llamado a WhatsApp
"Pídelo por **WhatsApp**" o "Escríbenos por **WhatsApp**", label 26px; solo "WhatsApp" en
azul tinta 600.

## Do's and Don'ts
### Do:
- **Do** usar fotos reales originales (`brand/fotos/`), nunca capturas del feed.
- **Do** escribir sobre zonas lisas medidas: carbón sobre la madera (≈5,5:1) o sobre pared
  blanca.
- **Do** renderizar con `node design/tools/render-instagram.js <archivo.html> <carpeta>`
  (historias: `render-historia.js`) y
  publicar solo piezas con 0 fallas.
- **Do** mantener una idea por lámina y como máximo 4 datos en la ficha.
- **Do** marcar como "Por confirmar" lo que no esté confirmado.

### Don't:
- **Don't** poner precios en las publicaciones: van solo en el catálogo.
- **Don't** poner texto dentro de recuadros sobre la foto ni fotos dentro de marcos.
- **Don't** usar imágenes generadas con IA ni degradados.
- **Don't** poner texto sobre hojas, flores, objetos o el producto.
- **Don't** poner el logo sobre la foto; va en la lámina de diseño.
- **Don't** usar "barato", "ganga", "remate" ni exagerar características.
- **Don't** deformar, rotar, sombrear ni recolorear el logo fuera de carbón o blanco.
