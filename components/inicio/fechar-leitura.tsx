'use client';
import { useState } from 'react';
import Link from 'next/link';
import { Minus, Plus } from 'lucide-react';
import type { Leitura } from '@/data/leituras';
import type { Registro } from '@/hooks/use-leitura';
import type { EntradaDeLeitura } from '@/lib/leitura-cartoes';

type Props = {
  livros: readonly Leitura[];
  paginas: Record<string, number>;
  historico: readonly Registro[];
  meta: number;
  fechar: (entradas: EntradaDeLeitura[]) => Promise<string | null>;
};

type Rascunho = { de?: string; ate?: string; texto?: string };

const CAMPO = 'rounded-[var(--radius-control)] border border-border bg-background px-3 text-base text-foreground outline-none focus-visible:border-primary';
const BOTAO = 'h-11 w-11 shrink-0 grid place-items-center rounded-full bg-primary/10 text-primary-text active:scale-95';

function Pagina({ rotulo, valor, mudar }: { rotulo: string; valor: string; mudar: (v: string) => void }) {
  const passo = (n: number) => mudar(String(Math.max(1, (Number(valor) || 0) + n)));
  return (
    <div className="flex items-center gap-2">
      <span className="w-24 type-meta text-muted-foreground">{rotulo}</span>
      <button type="button" className={BOTAO} aria-label={`${rotulo}: menos uma`} onClick={() => passo(-1)}><Minus className="h-4 w-4" /></button>
      <input inputMode="numeric" aria-label={rotulo} value={valor}
        onChange={(e) => mudar(e.target.value.replace(/\D/g, '').slice(0, 5))}
        className={`${CAMPO} h-11 w-20 text-center tabular-nums`} />
      <button type="button" className={BOTAO} aria-label={`${rotulo}: mais uma`} onClick={() => passo(1)}><Plus className="h-4 w-4" /></button>
    </div>
  );
}

/* Fechar o dia: por livro, de que página até qual e o que entendeu; depois Confirmar. */
export function FecharLeitura({ livros, paginas, historico, meta, fechar }: Props) {
  const [rascunhos, setRascunhos] = useState<Record<string, Rascunho>>({});
  const [salvando, setSalvando] = useState(false);
  const [erro, setErro] = useState<string | null>(null);

  const linhas = livros.map((livro) => {
    const r = rascunhos[livro.id] ?? {};
    const marcada = paginas[livro.id] ?? livro.pagina;
    // Começa onde o último dia confirmado parou (o histórico vem do mais novo);
    // sem histórico, na página em que o livro entrou, para valer o que já foi marcado.
    const de = r.de ?? String(historico.find((h) => h.livro === livro.titulo)?.paginaFim ?? Math.min(livro.pagina, marcada));
    const ate = r.ate ?? String(Math.max(Number(de) || 1, marcada));
    return { livro, de, ate, texto: r.texto ?? '', lidas: Number(ate) - Number(de) };
  });
  const mudar = (id: string, parte: Rascunho) => setRascunhos((v) => ({ ...v, [id]: { ...v[id], ...parte } }));
  const total = linhas.reduce((soma, l) => soma + Math.max(0, l.lidas), 0);
  const paraTras = linhas.some((l) => l.lidas < 0);
  const temAlgo = linhas.some((l) => l.lidas > 0 || l.texto.trim());

  async function confirmar() {
    setSalvando(true);
    setErro(null);
    setErro(await fechar(linhas.map((l) => ({ livro: l.livro.titulo, de: Number(l.de), ate: Number(l.ate), texto: l.texto.trim() }))));
    setSalvando(false);
  }

  if (livros.length === 0) {
    return <p className="type-meta text-muted-foreground">Adicione um livro em “Marcar página”.</p>;
  }
  return (
    <form className="grid gap-5 text-left" onSubmit={(e) => { e.preventDefault(); confirmar(); }}>
      {linhas.map((l) => (
        <fieldset key={l.livro.id} className="grid gap-2">
          <legend className="mb-1 font-medium leading-snug">{l.livro.titulo}</legend>
          <Pagina rotulo="Da página" valor={l.de} mudar={(de) => mudar(l.livro.id, { de })} />
          <Pagina rotulo="Até a página" valor={l.ate} mudar={(ate) => mudar(l.livro.id, { ate })} />
          <p className="type-meta text-muted-foreground" data-numeric>
            {l.lidas < 0 ? 'A página final está antes da inicial.' : `${l.lidas} páginas`}
          </p>
          <textarea rows={3} maxLength={2000} value={l.texto} aria-label={`O que você entendeu de ${l.livro.titulo}`}
            placeholder="O que você entendeu? (vira cartão)"
            onChange={(e) => mudar(l.livro.id, { texto: e.target.value })} className={`${CAMPO} py-2`} />
        </fieldset>
      ))}
      {erro && <p role="alert" className="type-meta text-destructive">{erro}</p>}
      <p className="font-medium" data-numeric>Hoje: {total} de {meta} páginas</p>
      <button type="submit" disabled={salvando || paraTras || !temAlgo}
        className="h-11 rounded-full bg-primary px-4 font-semibold text-primary-foreground active:scale-95 disabled:opacity-40">
        {salvando ? 'Salvando…' : 'Confirmar'}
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
