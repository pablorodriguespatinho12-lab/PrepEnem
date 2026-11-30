/* IA desligada no estudo (29/11/2026): logado, as rotas de IA devolvem 404 sem chamar o modelo. */
import { describe, expect, it, vi } from 'vitest';
import { entrarComo, pedido, zerar } from '../apoio/banco-falso';
import { POST as conversa } from '@/app/api/tutor/conversa/route';
import { POST as seuErro } from '@/app/api/tutor/seu-erro/route';
import { POST as explicacao } from '@/app/api/tutor/explicacao/route';
import { POST as resumo } from '@/app/api/treino/resumo/route';
import { POST as duvida } from '@/app/api/calculo/duvida/route';
import { POST as gerar } from '@/app/api/flashcards/gerar/route';
import { POST as questoes } from '@/app/api/questions/ai-generate/route';

const { pedirJson } = vi.hoisted(() => ({ pedirJson: vi.fn() }));
vi.mock('@/lib/db', async () => ({ prisma: (await import('../apoio/banco-falso')).bancoFalso }));
vi.mock('next-auth', async () => (await import('../apoio/banco-falso')).nextAuthFalso);
vi.mock('@/lib/pedir-json', () => ({ pedirJson }));

const QUESTAO = { enunciado: 'Quanto é 2+2?', alternativas: { A: '3', B: '4' }, respostaCorreta: 'B', materia: 'Matemática', subtema: 'Soma' };

describe('IA desligada no estudo', () => {
  it.each([['conversa', conversa], ['seu-erro', seuErro], ['explicacao', explicacao], ['resumo', resumo], ['duvida', duvida], ['gerar', gerar], ['ai-generate', questoes]])(
    '%s devolve 404 e não chama a IA',
    async (_nome, rota) => {
      zerar();
      entrarComo({ id: 'u1' });
      expect((await rota(pedido('/t', QUESTAO))).status).toBe(404);
      expect(pedirJson).not.toHaveBeenCalled();
    },
  );
});
