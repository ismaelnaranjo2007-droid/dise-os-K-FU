# Skills instaladas

Criterio: solo colecciones de código abierto muy usadas por la comunidad (miles de
estrellas en GitHub, listadas en skills.sh) o publicadas por Anthropic/Vercel. Se copiaron
solo las skills relevantes para Kafu; se quitaron carpetas de tests y evals.

## Diseño gráfico
| Skill | Origen | Uso |
|---|---|---|
| canvas-design | anthropics/skills | Piezas gráficas estáticas (posts, pósters) en PNG/PDF |
| theme-factory | anthropics/skills | Temas de color y tipografía aplicables a cualquier pieza |
| brand | nextlevelbuilder/ui-ux-pro-max-skill | Gestión de identidad, voz y consistencia de marca |
| banner-design | nextlevelbuilder/ui-ux-pro-max-skill | Banners para redes, anuncios y portadas |
| design-system | nextlevelbuilder/ui-ux-pro-max-skill | Tokens de diseño (color, tipo, espaciado) |

## Diseño web
| Skill | Origen | Uso |
|---|---|---|
| frontend-design | anthropics/skills | Interfaces web con criterio estético (evita "look de IA") |
| ui-ux-pro-max | nextlevelbuilder/ui-ux-pro-max-skill | Base de estilos, paletas, pares tipográficos y reglas UX |
| web-design-guidelines | vercel-labs/agent-skills | Revisión de UI contra buenas prácticas web |
| site-architecture | coreyhaines31/marketingskills | Estructura de páginas y navegación |
| cro | coreyhaines31/marketingskills | Optimización de conversión de páginas |
| seo-audit, ai-seo, schema | coreyhaines31/marketingskills | SEO clásico, SEO para buscadores IA y datos estructurados |

## Marketing y redes sociales
| Skill | Origen | Uso |
|---|---|---|
| social | coreyhaines31/marketingskills | Contenido y estrategia para redes |
| content-strategy | coreyhaines31/marketingskills | Pilares y calendario de contenido |
| copywriting, copy-editing | coreyhaines31/marketingskills | Redacción y corrección de textos |
| ad-creative | coreyhaines31/marketingskills | Creatividades para anuncios pagados |
| image | coreyhaines31/marketingskills | Dirección y prompts de imagen |
| product-marketing | coreyhaines31/marketingskills | Posicionamiento y mensajes (lee `.agents/product-marketing.md`) |
| marketing-psychology, marketing-ideas, offers, launch | coreyhaines31/marketingskills | Ideas, ofertas, lanzamientos |
| influencer-marketing, customer-research, competitors, emails | coreyhaines31/marketingskills | Colaboraciones, investigación, competencia, email |

## Licencias
Cada skill conserva su archivo LICENSE cuando el origen lo incluye. anthropics/skills
(Apache 2.0 en estas skills), coreyhaines31/marketingskills (MIT),
nextlevelbuilder/ui-ux-pro-max-skill (MIT). Las licencias MIT se copiaron como
`LICENSE-*-MIT.txt`. vercel-labs/agent-skills no declara licencia en el repositorio.

## Impeccable (añadida después)
| Skill | Origen | Uso |
|---|---|---|
| impeccable | pbakaus/impeccable (Apache 2.0) | Dirección de diseño, crítica, auditoría y pulido de interfaces; usa `PRODUCT.md` y `DESIGN.md` |

## Video
| Skill | Origen | Uso |
|---|---|---|
| ffmpeg-skill | kajisho5/ffmpeg-skill 5.13.0 (MIT) | Cortar, unir, 9:16, textos, subtítulos, música, limpieza y volumen de audio, y revisión del archivo para Reels |

Necesita su programa, que no está en el repositorio. En cada sesión nueva:
`npm install -g ffmpeg-skill@5.13.0` (y `ffmpeg` instalado).
