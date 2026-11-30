import { describe, expect, it } from 'vitest';
import { dividirEnunciado } from './do-robo';
import { comEnunciadoAtual } from './quadro-da-questao';
import type { AulaLousa, Cena } from './tipos';

const semEspaco = (s: string) => s.replace(/\s+/g, '');

describe('o quadro mostra o enunciado inteiro', () => {
  it('não perde texto em endereço de site, número com ponto nem aspas depois de exclamação', () => {
    const frase = 'Disponível em: https://exemplo.org.br/a.b. Acesso em: 2 jun. 2019. "Pronto! Tá provado!". São 1.200 casos?';
    const longo = Array.from({ length: 8 }, () => frase).join(' ');
    expect(semEspaco(dividirEnunciado(longo).join(' '))).toBe(semEspaco(longo));
  });
});

describe('comEnunciadoAtual', () => {
  const abertura: Cena = { tipo: 'lousa', fala: [[0.3, 'Oi.']], desenho: [] };
  const velha = (texto: string, alternativas: string[] = []): Cena => ({
    tipo: 'papel', fala: [[0.3, 'Esta é a questão.']], rotulo: 'A questão', texto, alternativas,
  });
  const fim: Cena = { tipo: 'lousa', fala: [[0.3, 'Fim.']], desenho: [] };

  it('troca o texto velho pelo de hoje, sem mexer nas outras telas nem na aula original', () => {
    const aula: AulaLousa = { cenas: [abertura, velha('Quanto é 2 + 2?'), velha('Dados: resumo antigo.', ['3', '4']), fim] };
    const nova = comEnunciadoAtual(aula, 'Quanto é 2 + 2?', ['3', '4']);
    expect(nova.cenas).toHaveLength(3);
    expect(nova.cenas[0]).toBe(abertura);
    expect(nova.cenas[1]).toMatchObject({ tipo: 'papel', rotulo: 'A questão', texto: 'Quanto é 2 + 2?', alternativas: ['3', '4'] });
    expect(nova.cenas[2]).toBe(fim);
    expect(aula.cenas).toHaveLength(4);
  });

  it('aula sem tela da questão fica como está', () => {
    const aula: AulaLousa = { cenas: [abertura, fim] };
    expect(comEnunciadoAtual(aula, 'Qualquer.', ['1'])).toBe(aula);
  });
});
