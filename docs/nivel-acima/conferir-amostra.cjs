// Confere uma amostra em blocos (HTML) antes de mandar ao Pablo:
// quadro que precisa rolar, partes coladas (menos de 14 px), fração simplificada sem o ÷ à vista
// e a questão inteira no 1º quadro.
// Uso: node docs/nivel-acima/conferir-amostra.cjs <amostra.html> [foto.png]
const path = require('path');
const { chromium } = require(path.join(__dirname, '../../node_modules/playwright'));
const FOLGA = 14;

(async () => {
  const [arquivo, foto] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1100, height: 650 }, reducedMotion: 'reduce' });
  const erros = [];
  p.on('pageerror', (e) => erros.push(e.message));
  await p.goto('file://' + path.resolve(arquivo));
  await p.waitForTimeout(1500);
  const total = await p.evaluate(() => document.querySelectorAll('section').length);
  const achados = [];
  const fotos = [];
  for (let i = 0; i < total; i++) {
    const r = await p.evaluate((folga) => {
      const s = document.querySelector('section.on');
      const out = [];
      if (s.scrollHeight > s.clientHeight + 1 || s.scrollWidth > s.clientWidth + 1) out.push('precisa rolar');
      const partes = [...s.querySelectorAll('.eq, svg, .al')].map((e) => e.getBoundingClientRect());
      for (let k = 1; k < partes.length; k++) {
        const vao = partes[k].top - partes[k - 1].bottom;
        const minimo = s.querySelector('.al') ? 6 : folga;
        if (vao < minimo) out.push(`coladas: ${Math.round(vao)} px`);
      }
      if ([...s.querySelectorAll('.ct tr')].some((t) => !t.cells[1].textContent.trim())) out.push('linha sem a variável antes do =');
      // Regra 62 (Pablo, 11/12/2026): no máximo 4 linhas de conta por quadro (tabela de 2 colunas conta 2; nota pequena não conta).
      const linhasDeConta = s.querySelectorAll('.eq, .ct tr, .ln, table.dc tr:has(td)').length;
      if (!s.querySelector('.al') && linhasDeConta > 4) out.push(`quadro carregado (regra 62): ${linhasDeConta} linhas de conta, máximo 4`);
      if (!s.querySelector('.al')) {
        const fracs = [...s.querySelectorAll('.fr')].map((e) => [...e.querySelectorAll('i')].map((i) => i.textContent.replace(/\s/g, '')));
        const nums = fracs.filter(([a, b]) => /^\d+$/.test(a) && /^\d+$/.test(b));
        const reduziu = nums.some(([a, b]) => nums.some(([c, d]) => a !== c && a * d === b * c));
        if (reduziu && !fracs.some(([a, b]) => a.includes('÷') && b.includes('÷'))) out.push('simplificou sem mostrar ÷ em cima e embaixo');
      }
      if (!s.querySelector('.al') && /raiz de \d|√\s?\d/.test(s.textContent) && !s.querySelector('.rz')) out.push('raiz escrita sem o desenho (.rz)');
      // Regra 59 (Pablo, 09/12/2026): papel parado, sem verbo de clicar nem palpite inventado do aluno.
      const proibida = s.textContent.match(/\b(aperte|clique|toque (aqui|no|na))\b|você pensou|você achou|seu jeito|veja o robô/i);
      if (proibida) out.push(`frase proibida (regra 59): "${proibida[0]}"`);
      // Regra 60 (Pablo, 10/12/2026): letra repetida se junta (t², 3t²), só a definição "t² é t × t" pode.
      const solta = s.textContent.replace(/[²2] é \p{L} × \p{L}/gu, '').match(/(?<!\p{L})(\p{L}) × (?:\d+ × )?\1(?!\p{L})/u);
      if (solta) out.push(`letra repetida solta (regra 60): "${solta[0]}", escreva com ²`);
      // 25/12/2026: frase nova sem <br> gruda na anterior ("paredesS:" na aula do robô).
      const grudada = s.innerHTML.match(/[\p{Ll}).:;,]<b>\p{L}{1,3}<\/b>:/u);
      if (grudada) out.push(`frases grudadas: "${grudada[0]}", falta <br>`);
      // Pablo 09/12: rótulo nunca toca traço nem outro texto (checagem criada em 10/12/2026).
      for (const svg of s.querySelectorAll('svg')) {
        const sb = svg.getBoundingClientRect();
        const textos = [...svg.querySelectorAll('text')].map((t) => [t.textContent, t.getBoundingClientRect()]);
        const pontos = [];
        for (const g of svg.querySelectorAll('path, line, rect, circle')) {
          const n = g.getTotalLength(); const m = g.getScreenCTM();
          for (let d = 0; d <= n; d += 1) {
            const q = g.getPointAtLength(d);
            pontos.push([q.x * m.a + q.y * m.c + m.e, q.x * m.b + q.y * m.d + m.f]);
          }
        }
        textos.forEach(([s, c], k) => {
          const y0 = c.top + c.height * 0.15, y1 = c.bottom - c.height * 0.1;
          if (pontos.some(([x, y]) => x > c.left - 3 && x < c.right + 3 && y > y0 - 2 && y < y1 + 2)) out.push(`"${s}" toca traço`);
          if (c.left < sb.left || c.right > sb.right || y0 < sb.top - 2 || y1 > sb.bottom + 2) out.push(`"${s}" cortado`);
          textos.slice(k + 1).forEach(([s2, d]) => {
            if (c.left < d.right + 3 && d.left < c.right + 3 && y0 < d.bottom - 3 && d.top + 3 < y1) out.push(`"${s}" sobre "${s2}"`);
          });
        });
      }
      return out;
    }, FOLGA);
    r.forEach((x) => achados.push(`quadro ${i + 1}: ${x}`));
    fotos.push((await p.screenshot()).toString('base64'));
    if (i < total - 1) await p.click('#z');
  }
  const primeiro = await p.evaluate(() => document.querySelector('section h2').textContent);
  if (!/quest/i.test(primeiro)) achados.push('o 1º quadro não é a questão inteira');
  const abre = await p.evaluate(() => document.querySelector('section').textContent);
  if (!['A)', 'B)', 'C)', 'D)', 'E)'].every((l) => abre.includes(l))) achados.push('o 1º quadro não mostra as 5 alternativas');
  const cheio = await p.evaluate(() => (typeof B === 'object' ? B : []).filter(([, n]) => n > 3).map(([nome, n]) => `bloco "${nome}" tem ${n} quadros (máximo 3)`));
  achados.push(...cheio);
  if (foto) {
    const g = await b.newPage({ viewport: { width: 1100, height: Math.ceil(total / 2) * 325 } });
    await g.setContent('<body style="margin:0;display:grid;grid-template-columns:550px 550px">'
      + fotos.map((x) => `<img width=550 src="data:image/png;base64,${x}">`).join(''));
    await g.screenshot({ path: foto });
  }
  await b.close();
  achados.push(...require('./conferir-registro.cjs').conferirRegistro());
  console.log(`${total} quadros; erros de tela: ${erros.length}; achados: ${achados.length}`);
  achados.forEach((a) => console.log(' - ' + a));
  process.exit(achados.length || erros.length ? 1 : 0);
})();
