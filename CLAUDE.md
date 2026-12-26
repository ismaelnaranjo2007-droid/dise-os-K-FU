# Kafu Coffee Gear — Diseño gráfico, redes sociales y web

Repositorio de trabajo de diseño para **Kafu** (kāfu · COFFEE GEAR), tienda ecuatoriana de
equipos y accesorios para preparar café de especialidad, enfocada en productos de gama
económica y media. Instagram: https://www.instagram.com/kafucoffeegear/

## Idioma
Todo el contenido de cara al cliente va en **español de Ecuador** (tuteo cercano, sin
modismos de España). Precios en USD, **solo en el catálogo**: las publicaciones no
llevan precios.

## Identidad de marca (lo que está definido)
- **Logo oficial**: `brand/logo/` (PDF original + SVG/PNG exportados).
  - `kafu-completo` — logotipo "kāfu" + descriptor "COFFEE GEAR".
  - `kafu-ka` — monograma "kā".
  - `kafu-isotipo-u` — la "u" con forma de dripper/filtro (isotipo).
- **Color principal**: Carbón Kafu `#2C303A` (único color del logo).
- **Fondo base**: blanco `#FFFFFF`.
- **Tipografía del descriptor**: geométrica sans de tracking amplio (similar a Poppins).
- **Estética**: minimalista pero abierta. El sistema visual de Instagram está **aprobado**
  y fijado en `DESIGN.md` ("La hoja del barista": foto real directa + lámina de diseño).
  Cambios al sistema: proponer variantes y actualizar `DESIGN.md` solo tras aprobación.

## Reglas de uso del logo
- No deformar, rotar ni cambiar proporciones; no aplicar sombras ni degradados.
- Sobre fondos oscuros usar versión en blanco; sobre claros, en `#2C303A`.
- Dejar como zona de respeto al menos la altura de la "k" alrededor del logotipo.

## Skills instaladas
Ver `.claude/skills/README.md` (origen, licencia y para qué se usa cada una).
El contexto de marketing que leen las skills de marketing está en
`.agents/product-marketing.md`.

## Impeccable
`PRODUCT.md` es el contexto de producto de la skill `impeccable` (`/impeccable ...`).
`DESIGN.md` es el sistema visual aprobado (tokens en el frontmatter, reglas en el cuerpo;
extensión en `.impeccable/design.json`). Toda pieza nueva se renderiza con
`node design/tools/render-instagram.js <archivo.html> <carpeta>` y se publica solo con 0 fallas.

## Entrega de publicaciones
Cada vez que una publicación queda lista (o cambia), enviar al chat **todas sus imágenes
finales** (`*-listo/1.png`, `2.png`…) y `descripcion.txt` como archivos para descargar,
en el orden en que se publican. La persona descarga desde el chat; no remitirla a GitHub.
