export const dynamic = 'force-dynamic';
import { NextResponse } from 'next/server';
import { getServerSession } from 'next-auth';
import { authOptions } from '@/lib/auth';
import { prisma } from '@/lib/db';
import { diaNoBrasil } from '@/lib/dia-brasil';
import { metaDeLeitura } from '@/lib/meta-leitura';
import { cartaoDoDia, entradasValidas } from '@/lib/leitura-cartoes';

/* Leitura do dia (30/11/2026). Fechar o dia grava as páginas de cada livro no
   histórico e cria um cartão para o que foi escrito. */
const MAX_HISTORICO = 90;

async function usuarioDaSessao() {
  const session = await getServerSession(authOptions);
  const id = (session?.user as { id?: string } | undefined)?.id;
  return id ? prisma.user.findUnique({ where: { id }, select: { id: true } }) : null;
}

async function resumo(userId: string) {
  const [dias, historico] = await Promise.all([
    prisma.registroLeitura.findMany({ where: { userId }, distinct: ['dia'], select: { dia: true } }),
    prisma.registroLeitura.findMany({
      where: { userId },
      orderBy: [{ dia: 'desc' }, { livro: 'asc' }],
      take: MAX_HISTORICO,
      select: { livro: true, dia: true, paginaInicio: true, paginaFim: true },
    }),
  ]);
  return { ...metaDeLeitura(dias.map((d) => d.dia), diaNoBrasil(new Date())), historico };
}

export async function GET() {
  try {
    const user = await usuarioDaSessao();
    if (!user) return NextResponse.json({ error: 'Não autenticado' }, { status: 401 });
    return NextResponse.json(await resumo(user.id));
  } catch (error) {
    console.error('Erro ao ler a leitura:', error);
    return NextResponse.json({ error: 'Erro ao abrir a leitura' }, { status: 500 });
  }
}

export async function POST(request: Request) {
  try {
    const user = await usuarioDaSessao();
    if (!user) return NextResponse.json({ error: 'Não autenticado' }, { status: 401 });

    const entradas = entradasValidas(await request.json().catch(() => null));
    if (entradas.length === 0) {
      return NextResponse.json({ error: 'Marque até que página você leu em pelo menos um livro' }, { status: 400 });
    }
    const hoje = diaNoBrasil(new Date());
    if (await prisma.registroLeitura.findFirst({ where: { userId: user.id, dia: hoje }, select: { id: true } })) {
      return NextResponse.json({ error: 'O dia de hoje já está fechado' }, { status: 409 });
    }

    await prisma.$transaction(async (tx) => {
      for (const entrada of entradas) {
        await tx.registroLeitura.create({
          data: { userId: user.id, livro: entrada.livro, dia: hoje, paginaInicio: entrada.de, paginaFim: entrada.ate },
        });
        if (!entrada.texto) continue;
        const dono = { userId: user.id, materia: 'Livros', nome: entrada.livro };
        const deck = (await tx.flashcardDeck.findFirst({ where: dono })) ?? (await tx.flashcardDeck.create({ data: dono }));
        const ordem = await tx.flashcard.count({ where: { deckId: deck.id } });
        await tx.flashcard.create({ data: { ...cartaoDoDia(entrada, hoje), deckId: deck.id, ordem } });
      }
    });
    return NextResponse.json(await resumo(user.id));
  } catch (error) {
    console.error('Erro ao fechar o dia de leitura:', error);
    return NextResponse.json({ error: 'Erro ao fechar o dia' }, { status: 500 });
  }
}
