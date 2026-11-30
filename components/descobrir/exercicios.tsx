'use client';
/* Aba Exercícios de uma aula: abre direto a prova da escada que treina o conteúdo. */
import { useEffect, useState } from 'react';
import Link from 'next/link';

type Prova = { id: string; nome: string };

export function ExerciciosDaAula({ nomes }: { nomes: string[] }) {
  const [provas, setProvas] = useState<Prova[] | null>(null);

  useEffect(() => {
    fetch('/api/provas/listar')
      .then((r) => (r.ok ? r.json() : { exams: [] }))
      .then((d: { exams?: Prova[] }) => setProvas(d.exams ?? []))
      .catch(() => setProvas([]));
  }, []);

  return (
    <section className="px-cartao m-1 flex flex-1 flex-col items-center justify-center gap-4 p-5">
      <p className="text-lg font-bold">Agora é você.</p>
      {provas === null ? <p className="text-muted-foreground">Carregando…</p> : nomes.map((nome) => {
        const prova = provas.find((p) => p.nome === nome);
        return (
          <Link key={nome} href={prova ? `/provas/${prova.id}` : '/provas'} className="px-chip" aria-pressed="true">
            {prova ? `Abrir: ${nome}` : `Procurar em Estudar: ${nome}`}
          </Link>
        );
      })}
    </section>
  );
}
