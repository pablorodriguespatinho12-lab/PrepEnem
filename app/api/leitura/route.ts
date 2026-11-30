export const dynamic = 'force-dynamic';
import { NextResponse } from 'next/server';
import { getServerSession } from 'next-auth';
import { authOptions } from '@/lib/auth';
import { prisma } from '@/lib/db';
import { diaNoBrasil } from '@/lib/dia-brasil';
import { metaDeLeitura } from '@/lib/meta-leitura';
import { cartaoDoDia, entradasValidas, MARCA_DO_DIA } from '@/lib/leitura-cartoes';

/* Leitura do dia (30/11/2026). Fechar o dia cria um cartão no baralho de cada
   livro; o dia fechado é lido da marca no cartão, sem tabela nova. */
async function usuarioDaSessao() {
  const session = await getServerSession(authOptions);
  const id = (session?.user as { id?: string } | undefined)?.id;
  return id ? prisma.user.findUnique({ where: { id }, select: { id: true } }) : null;
}

async function diasFechados(userId: string): Promise<string[]> {
  const cartoes = await prisma.flashcard.findMany({
    where: { deck: { userId }, dica: { startsWith: MARCA_DO_DIA } },
    select: { dica: true },
  });
  return cartoes.map((c) => c.dica!.slice(MARCA_DO_DIA.length));
}

export async function GET() {
  try {
    const user = await usuarioDaSessao();
    if (!user) return NextResponse.json({ error: 'Não autenticado' }, { status: 401 });
    return NextResponse.json(metaDeLeitura(await diasFechados(user.id), diaNoBrasil(new Date())));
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
      return NextResponse.json({ error: 'Escreva o que entendeu de pelo menos um livro' }, { status: 400 });
    }
    const hoje = diaNoBrasil(new Date());
    const antes = await diasFechados(user.id);
    if (antes.includes(hoje)) return NextResponse.json({ error: 'O dia de hoje já está fechado' }, { status: 409 });

    await prisma.$transaction(async (tx) => {
      for (const entrada of entradas) {
        const dono = { userId: user.id, materia: 'Livros', nome: entrada.livro };
        const deck = (await tx.flashcardDeck.findFirst({ where: dono })) ?? (await tx.flashcardDeck.create({ data: dono }));
        const ordem = await tx.flashcard.count({ where: { deckId: deck.id } });
        await tx.flashcard.create({ data: { ...cartaoDoDia(entrada, hoje), deckId: deck.id, ordem } });
      }
    });
    return NextResponse.json(metaDeLeitura([...antes, hoje], hoje));
  } catch (error) {
    console.error('Erro ao fechar o dia de leitura:', error);
    return NextResponse.json({ error: 'Erro ao fechar o dia' }, { status: 500 });
  }
}
