'use client';
import { useState } from 'react';
import Link from 'next/link';
import type { Leitura } from '@/data/leituras';

type Props = {
  livros: readonly Leitura[];
  fechar: (entradas: { livro: string; texto: string }[]) => Promise<string | null>;
};

/* Fechar o dia: uma caixa por livro, para escrever o que entendeu. */
export function FecharLeitura({ livros, fechar }: Props) {
  const [textos, setTextos] = useState<Record<string, string>>({});
  const [salvando, setSalvando] = useState(false);
  const [erro, setErro] = useState<string | null>(null);
  const entradas = livros.map((l) => ({ livro: l.titulo, texto: (textos[l.id] ?? '').trim() })).filter((e) => e.texto);

  async function salvar() {
    setSalvando(true);
    setErro(null);
    setErro(await fechar(entradas));
    setSalvando(false);
  }

  if (livros.length === 0) {
    return <p className="type-meta text-muted-foreground">Adicione um livro em “Marcar página”.</p>;
  }
  return (
    <form className="grid gap-3" onSubmit={(e) => { e.preventDefault(); salvar(); }}>
      {livros.map((livro) => (
        <label key={livro.id} className="grid gap-1 text-left type-meta text-muted-foreground">
          {livro.titulo}: o que você entendeu?
          <textarea rows={3} maxLength={2000} value={textos[livro.id] ?? ''}
            onChange={(e) => setTextos({ ...textos, [livro.id]: e.target.value })}
            className="rounded-[var(--radius-control)] border border-border bg-background px-3 py-2 text-base text-foreground outline-none focus-visible:border-primary" />
        </label>
      ))}
      {erro && <p role="alert" className="type-meta text-destructive">{erro}</p>}
      <button type="submit" disabled={salvando || entradas.length === 0}
        className="h-11 rounded-full bg-primary px-4 font-semibold text-primary-foreground active:scale-95 disabled:opacity-40">
        {salvando ? 'Salvando…' : 'Criar cartões e fechar'}
      </button>
    </form>
  );
}

export function DiaFechado({ proxima }: { proxima: number }) {
  return (
    <p role="status" className="type-meta">
      Dia fechado ✓ Próximo dia: <strong data-numeric>{proxima}</strong> páginas.{' '}
      <Link href="/flashcards" className="underline">Ver cartões</Link>
    </p>
  );
}
