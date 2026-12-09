export const dynamic = 'force-dynamic';
import { NextResponse } from 'next/server';
import { getServerSession } from 'next-auth';
import { authOptions } from '@/lib/auth';
import { prisma } from '@/lib/db';
import { validarAnotacao } from '@/lib/desafio-rabisco';

/* Anotação digitada ao lado da figura do desafio (09/12/2026). Uma por desafio; PUT atualiza. */
async function idDaSessao() {
  const session = await getServerSession(authOptions);
  return (session?.user as { id?: string } | undefined)?.id ?? null;
}

export async function GET(request: Request) {
  try {
    const userId = await idDaSessao();
    if (!userId) return NextResponse.json({ error: 'Não autenticado' }, { status: 401 });
    const desafio = new URL(request.url).searchParams.get('desafio');
    if (!desafio || desafio.length > 80) return NextResponse.json({ error: 'Desafio inválido' }, { status: 400 });
    const achado = await prisma.anotacaoDesafio.findUnique({
      where: { userId_desafio: { userId, desafio } },
      select: { texto: true },
    });
    return NextResponse.json({ texto: achado?.texto ?? '' });
  } catch (error) {
    console.error('Erro ao ler a anotação:', error);
    return NextResponse.json({ error: 'Erro ao ler a anotação' }, { status: 500 });
  }
}

export async function PUT(request: Request) {
  try {
    const userId = await idDaSessao();
    if (!userId) return NextResponse.json({ error: 'Não autenticado' }, { status: 401 });
    const anotacao = validarAnotacao(await request.json().catch(() => null));
    if (!anotacao) return NextResponse.json({ error: 'Anotação inválida' }, { status: 400 });
    await prisma.anotacaoDesafio.upsert({
      where: { userId_desafio: { userId, desafio: anotacao.desafio } },
      create: { userId, desafio: anotacao.desafio, texto: anotacao.texto },
      update: { texto: anotacao.texto },
    });
    return NextResponse.json({ ok: true });
  } catch (error) {
    console.error('Erro ao guardar a anotação:', error);
    return NextResponse.json({ error: 'Erro ao guardar a anotação' }, { status: 500 });
  }
}
