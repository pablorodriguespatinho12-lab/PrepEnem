// Tira o texto de uma amostra em blocos (HTML) para o aluno-do-zero (Haiku) ler, sem enxergar o desenho.
// Fração vira "fração em pé [a sobre b]", expoente vira "[expoente n]", raiz vira "raiz(...)", corte vira "[riscado]".
// Uso: node docs/nivel-acima/texto-amostra.cjs <amostra.html> <saida.md>
const path = require('path');
const fs = require('fs');
const { chromium } = require(path.join(__dirname, '../../node_modules/playwright'));

(async () => {
  const [arquivo, saida] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1100, height: 650 }, reducedMotion: 'reduce' });
  await p.goto('file://' + path.resolve(arquivo));
  await p.waitForTimeout(1200);
  const texto = await p.evaluate(() => {
    // Move os filhos (não o textContent): fração riscada virava "73" em vez de 7/3 (08/12/2026).
    document.querySelectorAll('span.corta:not(.rz):not(.fr)').forEach((e) => e.replaceWith(...e.childNodes, ' [riscado]'));
    // De dentro para fora: fração dentro de fração virava "12" e o aluno acusava bug (08/12/2026).
    [...document.querySelectorAll('.fr')].reverse().forEach((e) => {
      const [a, c] = e.querySelectorAll('i');
      e.replaceWith(`fração em pé [${a.textContent} sobre ${c.textContent}]`);
    });
    [...document.querySelectorAll('.rz')].reverse().forEach((e) => {
      e.replaceWith(`raiz(${e.textContent})` + (e.classList.contains('corta') ? ' [raiz e expoente riscados]' : ''));
    });
    document.querySelectorAll('sup').forEach((e) => e.replaceWith(` [expoente ${e.textContent}]`));
    document.querySelectorAll('sub').forEach((e) => e.replaceWith(` [subíndice ${e.textContent}]`));
    document.querySelectorAll('.t').forEach((e) => {
      e.replaceWith(` ${e.querySelector('b').textContent} {legenda: ${e.querySelector('small').textContent}} `);
    });
    document.querySelectorAll('section').forEach((s) => s.classList.add('on'));
    return [...document.querySelectorAll('section')].map((s, i) => `## quadro ${i + 1}${typeof q === 'object' && q[i] ? ` (bloco ${q[i].b + 1}: ${q[i].nome})` : ''}\n${s.innerText}`).join('\n\n');
  });
  fs.writeFileSync(saida, texto);
  await b.close();
  console.log('quadros', (texto.match(/## quadro/g) || []).length);
})();
