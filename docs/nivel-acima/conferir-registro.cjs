// Confere sozinho se as correções do Pablo foram registradas do jeito certo (pedido dele, 08/12/2026:
// "não quero ter que ficar falando para você resolver suas falhas"). Roda junto do conferir-amostra.cjs e do vitest.
const fs = require('fs');
const path = require('path');

const RAIZ = path.resolve(__dirname, '..', '..');
const PADRAO = path.join(RAIZ, 'docs/nivel-acima/padrao-aprovado.md');
const ALUNO = path.join(RAIZ, '.claude/agents/aluno-do-zero.md');
// Regras a partir desta têm que estar espelhadas no perfil, marcadas com "(regra N)".
const PRIMEIRA_REGRA_ESPELHADA = 53;

function conferirRegistro(padrao = fs.readFileSync(PADRAO, 'utf8'), aluno = fs.readFileSync(ALUNO, 'utf8')) {
  const achados = [];
  if (padrao.includes('\\n')) achados.push('padrao-aprovado.md tem "\\n" escrito no texto');
  if (aluno.includes('\\n')) achados.push('aluno-do-zero.md tem "\\n" escrito no texto');

  const perfil = (aluno.split('## Perfil do Pablo')[1] || '').split('\n## ')[0];
  // os dois jeitos de escrever: "61. **" e "**Regra 61" (este passava batido até 10/12/2026)
  const regras = [...padrao.matchAll(/^(?:(\d+)\. \*\*|\*\*Regra (\d+))/gm)].map((m) => Number(m[1] || m[2]));
  for (const n of regras.filter((r) => r >= PRIMEIRA_REGRA_ESPELHADA)) {
    if (!new RegExp(`regra ${n}\\b`).test(perfil)) achados.push(`regra ${n} não está no Perfil do Pablo (aluno-do-zero.md)`);
  }

  const fim = aluno.split('## O que você nunca faz')[1] || '';
  if (/^- (Tipo \d+|Perfil|Não é tropeço)/m.test(fim)) achados.push('correção solta no fim do aluno-do-zero.md, fora da seção dela');
  return achados;
}

module.exports = { conferirRegistro };

if (require.main === module) {
  const achados = conferirRegistro();
  console.log(`registro das correções: ${achados.length} achado(s)`);
  achados.forEach((a) => console.log(` - ${a}`));
  process.exit(achados.length ? 1 : 0);
}
