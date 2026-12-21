// Renderiza cada <section class="frame" id="..."> de un HTML a PNG y verifica la composición.
// Uso: node clientes/salamandras-hosteria/tools/render.js <archivo.html> [carpeta-salida]
//
// Formatos (atributo data-formato de la sección):
//   post   1080 × 1350 — zona segura de texto x 60…1020, y 60…1290
//   story  1080 × 1920 — zona segura de texto x 60…1020, y 250…1670 (Instagram tapa arriba y abajo)
// Reglas:
//   1. Todo .bloque queda dentro de la zona segura.
//   2. Los bloques no se tocan: ≥ 32 px entre sí.
//   3. Texto legible: ningún texto por debajo de 22 px.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const entrada = path.resolve(process.argv[2]);
const salida = path.resolve(process.argv[3] || path.join(path.dirname(entrada), 'png', path.basename(entrada, '.html')));
const ZONAS = { post: { x1: 60, y1: 60, x2: 1020, y2: 1290 }, story: { x1: 60, y1: 250, x2: 1020, y2: 1670 } };
const AIRE = 32;
const MIN_TXT = 22;
const sep = (a, b) => Math.hypot(Math.max(0, Math.max(a.x1, b.x1) - Math.min(a.x2, b.x2)), Math.max(0, Math.max(a.y1, b.y1) - Math.min(a.y2, b.y2)));

(async () => {
  const nav = await chromium.launch();
  let total = 0;
  try {
    const p = await nav.newPage({ viewport: { width: 1400, height: 2200 }, deviceScaleFactor: 1 });
    await p.goto('file://' + entrada, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    fs.mkdirSync(salida, { recursive: true });
    const piezas = await p.$$eval('section.frame[id]', (ss) => ss.map((s) => {
      const o = s.getBoundingClientRect();
      const bloques = [...s.querySelectorAll('.bloque')].map((e) => {
        if (e.tagName === 'IMG') { // logos e imágenes: su caja real
          const r = e.getBoundingClientRect();
          return { nombre: e.dataset.nombre || 'imagen', x1: r.left - o.left, y1: r.top - o.top, x2: r.right - o.left, y2: r.bottom - o.top, tam: Infinity };
        }
        // Mide la tinta del texto (nodos de texto), no las cajas de los contenedores.
        const textos = []; const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
        while (w.nextNode()) if (w.currentNode.textContent.trim()) textos.push(w.currentNode);
        const cs = textos.flatMap((t) => { const r = document.createRange(); r.selectNodeContents(t); return [...r.getClientRects()]; }).filter((c) => c.width && c.height);
        const b = cs.reduce((a, c) => ({ l: Math.min(a.l, c.left), t: Math.min(a.t, c.top), r: Math.max(a.r, c.right), b: Math.max(a.b, c.bottom) }), { l: 1e9, t: 1e9, r: -1e9, b: -1e9 });
        const tam = Math.min(...textos.map((t) => parseFloat(getComputedStyle(t.parentElement).fontSize)));
        return { nombre: e.dataset.nombre || e.innerText.trim().replace(/\s+/g, ' ').slice(0, 30), x1: b.l - o.left, y1: b.t - o.top, x2: b.r - o.left, y2: b.b - o.top, tam };
      });
      return { id: s.id, formato: s.dataset.formato || 'post', ancho: o.width, alto: o.height, bloques };
    }));
    for (const pz of piezas) {
      await p.locator(`[id="${pz.id}"]`).screenshot({ path: path.join(salida, pz.id + '.png') });
      const z = ZONAS[pz.formato]; const f = [];
      const esperado = pz.formato === 'story' ? [1080, 1920] : [1080, 1350];
      if (Math.round(pz.ancho) !== esperado[0] || Math.round(pz.alto) !== esperado[1]) f.push(`mide ${pz.ancho}×${pz.alto}, se esperaba ${esperado.join('×')}`);
      for (const b of pz.bloques) {
        if (b.x1 < z.x1 || b.y1 < z.y1 || b.x2 > z.x2 || b.y2 > z.y2) f.push(`"${b.nombre}" sale de la zona segura (${[b.x1, b.y1, b.x2, b.y2].map(Math.round)})`);
        if (b.tam < MIN_TXT) f.push(`"${b.nombre}" usa texto de ${b.tam}px (mínimo ${MIN_TXT})`);
      }
      for (let i = 0; i < pz.bloques.length; i++) for (let j = i + 1; j < pz.bloques.length; j++) {
        const d = sep(pz.bloques[i], pz.bloques[j]);
        if (d < AIRE) f.push(`"${pz.bloques[i].nombre}" y "${pz.bloques[j].nombre}" a ${Math.round(d)} px (mínimo ${AIRE})`);
      }
      total += f.length;
      console.log(`${f.length ? '✗' : '✓'} ${pz.id} (${pz.formato})`);
      f.forEach((x) => console.log('    - ' + x));
    }
    console.log(`${piezas.length} piezas en ${path.relative(process.cwd(), salida)}; ${total} fallas`);
  } finally { await nav.close(); }
  process.exitCode = total ? 2 : 0;
})();
