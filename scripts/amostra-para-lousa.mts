// Copia uma amostra em papel APROVADA (docs/nivel-acima/amostra-*.html) para as telas da lousa do site:
// desenha o HTML no navegador com a letra do site e mede cada texto e traço. O texto não muda.
// A 1ª tela (a questão) fica de fora: quem grava monta o "papel" com o enunciado do banco.
// Uso: npx tsx scripts/amostra-para-lousa.mts <amostra.html> <saida.json>
import { readFileSync, writeFileSync } from 'fs';
import { resolve } from 'path';
import { chromium } from 'playwright';

const arquivo = process.argv[2];
const saida = process.argv[3];
if (!arquivo || !saida) throw new Error('faltou <amostra.html> <saida.json>');

// Roda dentro da página (string: o tsx injeta ajudantes que o navegador não tem).
const MEDIR = readFileSync(new URL('./amostra-medir.js', import.meta.url), 'utf8');

const navegador = await chromium.launch();
const pagina = await navegador.newPage({ viewport: { width: 1100, height: 900 }, reducedMotion: 'reduce' });

// Trava (08/12/2026): negrito no meio da frase tem de sair num texto só, senão as palavras grudam no site.
await pagina.setContent('<section></section><section><h2>t</h2><div>o <b>volume</b> aumenta</div></section><script>const B=[["x",2]]</script>');
const prova = (await pagina.evaluate(MEDIR)) as { desenho: { s?: string }[] }[];
if (!prova[0].desenho.some((d) => d.s === 'o volume aumenta')) throw new Error('conversor voltou a separar o negrito');
await pagina.goto('file://' + resolve(arquivo));
await pagina.addStyleTag({ url: 'https://fonts.googleapis.com/css2?family=Caveat:wght@700&display=swap' });
await pagina.addStyleTag({ content: "*{font-family:'Caveat'!important;font-weight:700!important}" });
await pagina.evaluate('document.fonts.load("700 22px Caveat").then(() => document.fonts.ready)');
const cenas = await pagina.evaluate(MEDIR);
await navegador.close();
writeFileSync(saida, JSON.stringify({ cenas }, null, 1));
console.log(`${arquivo}: ${(cenas as unknown[]).length} telas`);
