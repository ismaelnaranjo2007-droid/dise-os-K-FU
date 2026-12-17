// Renderiza cada <section class="frame" id="..."> de un HTML a PNG (1080 px de ancho).
// Uso: node design/tools/render-instagram.js <archivo.html> [carpeta-salida]
// Marcadores: {{LOGO_COMPLETO}}, {{LOGO_KA}}, {{ISOTIPO}} se reemplazan por los SVG de brand/logo.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const raiz = path.resolve(__dirname, '..', '..');
const entrada = path.resolve(process.argv[2]);
const salida = path.resolve(process.argv[3] || path.join(path.dirname(entrada), 'png'));
const svg = (n) => fs.readFileSync(path.join(raiz, 'brand/logo', `kafu-${n}-recorte.svg`), 'utf8').replace(/<\?xml[^>]*>/, '');

(async () => {
  const html = fs.readFileSync(entrada, 'utf8')
    .replaceAll('{{LOGO_COMPLETO}}', svg('completo'))
    .replaceAll('{{LOGO_KA}}', svg('ka'))
    .replaceAll('{{ISOTIPO}}', svg('isotipo-u'));
  const temporal = path.join(path.dirname(entrada), '.render-' + path.basename(entrada));
  fs.writeFileSync(temporal, html);
  const navegador = await chromium.launch();
  try {
    const pagina = await navegador.newPage({ viewport: { width: 2400, height: 1400 }, deviceScaleFactor: 1 });
    await pagina.goto('file://' + temporal, { waitUntil: 'networkidle' });
    await pagina.evaluate(() => document.fonts.ready);
    fs.mkdirSync(salida, { recursive: true });
    const ids = await pagina.$$eval('section.frame[id]', (s) => s.map((e) => e.id));
    for (const id of ids) {
      await pagina.locator(`[id="${id}"]`).screenshot({ path: path.join(salida, id + '.png') });
    }
    console.log(`${ids.length} piezas en ${path.relative(raiz, salida)}`);
  } finally {
    await navegador.close();
    fs.unlinkSync(temporal);
  }
})();
