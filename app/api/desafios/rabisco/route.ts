export const dynamic = 'force-dynamic';
import { NextResponse } from 'next/server';
import { getServerSession } from 'next-auth';
import { authOptions } from '@/lib/auth';
import { prisma } from '@/lib/db';
import { validarRabisco } from '@/lib/desafio-rabisco';

/* Guarda o rabisco do Pablo quando ele clica em Limpar (09/12/2026), para analisar o raciocínio depois. */
export async function POST(request: Request) {
  try {
    const session = await getServerSession(authOptions);
    const userId = (session?.user as { id?: string } | undefined)?.id;
    if (!userId) return NextResponse.json({ error: 'Não autenticado' }, { status: 401 });

    const rabisco = validarRabisco(await request.json().catch(() => null));
    if (!rabisco) return NextResponse.json({ error: 'Rabisco inválido' }, { status: 400 });

    const salvo = await prisma.rabiscoDesafio.create({
      data: { userId, desafio: rabisco.desafio, tracos: rabisco.tracos, anotacao: rabisco.anotacao },
      select: { id: true },
    });
    return NextResponse.json({ ok: true, id: salvo.id });
  } catch (error) {
    console.error('Erro ao guardar o rabisco:', error);
    return NextResponse.json({ error: 'Erro ao guardar o rabisco' }, { status: 500 });
  }
}
