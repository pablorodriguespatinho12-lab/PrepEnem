import { MAX_ALTERNATIVA, dividirEnunciado, limpa } from './do-robo';
import type { AulaLousa, Cena } from './tipos';

type Papel = Extract<Cena, { tipo: 'papel' }>;

const ehQuestao = (c: Cena): c is Papel => c.tipo === 'papel' && c.rotulo.startsWith('A questão');

/**
 * A aula gravada guarda uma cópia do enunciado, que envelhece quando o texto da questão muda
 * (Pablo, 30/11/2026: o quadro mostrava um resumo que a questão já não tinha).
 * Na entrega, as telas da questão são remontadas com o enunciado e as alternativas de hoje.
 */
export function comEnunciadoAtual(aula: AulaLousa, enunciado: string, alternativas: string[]): AulaLousa {
  const velhas = aula.cenas.filter(ehQuestao);
  if (velhas.length === 0 || !enunciado.trim()) return aula;

  const alts = alternativas.map(limpa).filter(Boolean);
  const cabem = alts.every((a) => a.length <= MAX_ALTERNATIVA);
  const novas = dividirEnunciado(enunciado).map((texto, k, partes): Papel => ({
    tipo: 'papel',
    bloco: velhas[0].bloco,
    fala: k === 0 ? velhas[0].fala : [[0.3, 'Continua a questão.']],
    rotulo: partes.length > 1 ? `A questão (${k + 1} de ${partes.length})` : 'A questão',
    texto,
    alternativas: k === partes.length - 1 && cabem ? alts : [],
  }));

  const inicio = aula.cenas.findIndex(ehQuestao);
  const resto = aula.cenas.filter((c) => !ehQuestao(c));
  return { ...aula, cenas: [...resto.slice(0, inicio), ...novas, ...resto.slice(inicio)] };
}
