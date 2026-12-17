// Renderiza cada <section class="frame" id="..."> de un HTML a PNG (1080 × 1350)
// y verifica las reglas de composición de Kafu.
//
// Uso: node design/tools/render-instagram.js <archivo.html> [carpeta-salida]
//
// Marcadores: {{LOGO_COMPLETO}}, {{LOGO_KA}}, {{ISOTIPO}} se reemplazan por los SVG de brand/logo.
//
// Reglas que se verifican (ver design/direccion-visual/README.md):
//   1. Zona segura de texto: todo texto y logo dentro de x 60…1020, y 60…1290.
//   2. Margen de respeto del producto: el producto queda a ≥ 96 px de los lados
//      (la cuadrícula del perfil recorta 34 px por lado) y a ≥ 64 px arriba y abajo.
//   3. El texto nunca toca el producto: separación mínima de 48 px.
//   4. Sin zonas saturadas: los bloques de texto no se tocan y quedan a ≥ 32 px entre sí.
//
// El producto se declara en la sección con data-producto="x1,y1,x2,y2; x1,y1,x2,y2"
// (uno o varios rectángulos en coordenadas de la pieza, uno por parte del producto).
// Los bloques de texto son los elementos con la clase .bloque (y los .logo).
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const raiz = path.resolve(__dirname, '..', '..');
const entrada = path.resolve(process.argv[2]);
const salida = path.resolve(process.argv[3] || path.join(path.dirname(entrada), 'png'));
const svg = (n) => fs.readFileSync(path.join(raiz, 'brand/logo', `kafu-${n}-recorte.svg`), 'utf8').replace(/<\?xml[^>]*>/, '');

const SEGURA = { x1: 60, y1: 60, x2: 1020, y2: 1290 };
const MARGEN_LADOS = 96;
const MARGEN_VERTICAL = 64;
const AIRE_PRODUCTO = 48;
const AIRE_BLOQUES = 32;

const separacion = (a, b) => {
  const dx = Math.max(0, Math.max(a.x1, b.x1) - Math.min(a.x2, b.x2));
  const dy = Math.max(0, Math.max(a.y1, b.y1) - Math.min(a.y2, b.y2));
  return Math.hypot(dx, dy);
};
const fmt = (r) => `${Math.round(r.x1)},${Math.round(r.y1)}–${Math.round(r.x2)},${Math.round(r.y2)}`;

function verificar(pieza) {
  const fallas = [];
  for (const b of pieza.bloques) {
    if (b.x1 < SEGURA.x1 || b.y1 < SEGURA.y1 || b.x2 > SEGURA.x2 || b.y2 > SEGURA.y2) {
      fallas.push(`"${b.nombre}" sale de la zona segura (${fmt(b)})`);
    }
  }
  for (const p of pieza.producto) {
    const m = { izq: p.x1, der: 1080 - p.x2, arr: p.y1, aba: 1350 - p.y2 };
    if (m.izq < MARGEN_LADOS) fallas.push(`producto a ${Math.round(m.izq)} px del borde izquierdo (mínimo ${MARGEN_LADOS})`);
    if (m.der < MARGEN_LADOS) fallas.push(`producto a ${Math.round(m.der)} px del borde derecho (mínimo ${MARGEN_LADOS})`);
    if (m.arr < MARGEN_VERTICAL) fallas.push(`producto a ${Math.round(m.arr)} px del borde superior (mínimo ${MARGEN_VERTICAL})`);
    if (m.aba < MARGEN_VERTICAL) fallas.push(`producto a ${Math.round(m.aba)} px del borde inferior (mínimo ${MARGEN_VERTICAL})`);
    for (const b of pieza.bloques) {
      const d = separacion(b, p);
      if (d < AIRE_PRODUCTO) fallas.push(`"${b.nombre}" queda a ${Math.round(d)} px del producto (mínimo ${AIRE_PRODUCTO})`);
    }
  }
  for (let i = 0; i < pieza.bloques.length; i++) {
    for (let j = i + 1; j < pieza.bloques.length; j++) {
      const d = separacion(pieza.bloques[i], pieza.bloques[j]);
      if (d < AIRE_BLOQUES) fallas.push(`"${pieza.bloques[i].nombre}" y "${pieza.bloques[j].nombre}" a ${Math.round(d)} px (mínimo ${AIRE_BLOQUES})`);
    }
  }
  return fallas;
}

(async () => {
  const html = fs.readFileSync(entrada, 'utf8')
    .replaceAll('{{LOGO_COMPLETO}}', svg('completo'))
    .replaceAll('{{LOGO_KA}}', svg('ka'))
    .replaceAll('{{ISOTIPO}}', svg('isotipo-u'));
  const temporal = path.join(path.dirname(entrada), '.render-' + path.basename(entrada));
  fs.writeFileSync(temporal, html);
  const navegador = await chromium.launch();
  let totalFallas = 0;
  try {
    const pagina = await navegador.newPage({ viewport: { width: 2400, height: 1400 }, deviceScaleFactor: 1 });
    await pagina.goto('file://' + temporal, { waitUntil: 'networkidle' });
    await pagina.evaluate(() => document.fonts.ready);
    fs.mkdirSync(salida, { recursive: true });

    const piezas = await pagina.$$eval('section.frame[id]', (secciones) => secciones.map((s) => {
      const o = s.getBoundingClientRect();
      const rel = (r) => ({ x1: r.left - o.left, y1: r.top - o.top, x2: r.right - o.left, y2: r.bottom - o.top });
      const bloques = [...s.querySelectorAll('.bloque, .logo')].map((e) => {
        // Usa la caja de la tinta real del texto, no la del contenedor.
        const rango = document.createRange();
        rango.selectNodeContents(e);
        const cajas = e.matches('.logo') ? [e.getBoundingClientRect()] : [...rango.getClientRects()].filter((r) => r.width && r.height);
        const r = cajas.reduce((a, c) => ({ left: Math.min(a.left, c.left), top: Math.min(a.top, c.top), right: Math.max(a.right, c.right), bottom: Math.max(a.bottom, c.bottom) }),
          { left: Infinity, top: Infinity, right: -Infinity, bottom: -Infinity });
        return { nombre: (e.dataset.nombre || e.innerText.trim().replace(/\s+/g, ' ').slice(0, 30) || 'logo'), ...rel(r) };
      });
      const producto = (s.dataset.producto || '').split(';').map((t) => t.trim()).filter(Boolean)
        .map((t) => { const [x1, y1, x2, y2] = t.split(',').map(Number); return { x1, y1, x2, y2 }; });
      return { id: s.id, bloques, producto };
    }));

    for (const pieza of piezas) {
      await pagina.locator(`[id="${pieza.id}"]`).screenshot({ path: path.join(salida, pieza.id + '.png') });
      const fallas = verificar(pieza);
      totalFallas += fallas.length;
      console.log(`${fallas.length ? '✗' : '✓'} ${pieza.id}${pieza.producto.length ? '' : ' (sin foto)'}`);
      for (const f of fallas) console.log(`    - ${f}`);
    }
    console.log(`${piezas.length} piezas en ${path.relative(raiz, salida)}; ${totalFallas} fallas de composición`);
  } finally {
    await navegador.close();
    fs.unlinkSync(temporal);
  }
  process.exitCode = totalFallas ? 2 : 0;
})();
