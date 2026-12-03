export const dynamic = 'force-dynamic';
import { NextResponse } from 'next/server';
import { getServerSession } from 'next-auth';
import { authOptions } from '@/lib/auth';
import { prisma } from '@/lib/db';
import { relatoValido } from '@/lib/aula-lousa/relato';

/* O aluno tocou "Não entendi" numa tela da aula (03/12/2026). Um registro por tela:
   tocar de novo só reabre o mesmo. */
export async function POST(request: Request) {
  try {
    const session = await getServerSession(authOptions);
    const userId = (session?.user as { id?: string } | undefined)?.id;
    if (!userId) return NextResponse.json({ error: 'Não autenticado' }, { status: 401 });

    const relato = relatoValido(await request.json().catch(() => null));
    if (!relato) return NextResponse.json({ error: 'Pedido inválido' }, { status: 400 });

    const questao = await prisma.question.findUnique({ where: { id: relato.questionId }, select: { id: true } });
    if (!questao) return NextResponse.json({ error: 'Questão não encontrada' }, { status: 404 });

    const { questionId, tela, fala } = relato;
    await prisma.relatoAula.upsert({
      where: { userId_questionId_tela: { userId, questionId, tela } },
      create: { userId, questionId, tela, fala },
      update: { fala, resolvido: false },
    });
    return NextResponse.json({ ok: true });
  } catch (error) {
    console.error('Erro ao anotar o não entendi:', error);
    return NextResponse.json({ error: 'Não consegui anotar' }, { status: 500 });
  }
}
