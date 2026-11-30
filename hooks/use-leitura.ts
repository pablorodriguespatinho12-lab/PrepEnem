'use client';
import { useEffect, useState } from 'react';
import { LEITURAS, type Leitura } from '@/data/leituras';
import type { MetaDeLeitura } from '@/lib/meta-leitura';
import type { EntradaDeLeitura } from '@/lib/leitura-cartoes';

const CHAVE_PAGINAS = 'prepenem-leitura-paginas';
/* Livros que ele adiciona e os que tira da lista (Pablo, 18/11/2026: "um maisinho no
   Início para adicionar um livro e ele aparecer ali"). Ficam no navegador, como as páginas. */
const CHAVE_EXTRAS = 'prepenem-leitura-livros';
const CHAVE_TIRADOS = 'prepenem-leitura-tirados';

type Paginas = Record<string, number>;

export type Registro = { livro: string; dia: string; paginaInicio: number; paginaFim: number };
type Dia = MetaDeLeitura & { historico: Registro[] };

function ler<T>(chave: string, vazio: T): T {
  try {
    const salvo = JSON.parse(localStorage.getItem(chave) ?? 'null');
    return salvo !== null && typeof salvo === typeof vazio ? (salvo as T) : vazio;
  } catch {
    return vazio;
  }
}

function gravar(chave: string, valor: unknown) {
  try {
    localStorage.setItem(chave, JSON.stringify(valor));
  } catch {
    // sem localStorage: vale só até recarregar
  }
}

const idDoTitulo = (titulo: string) =>
  `${titulo.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')}-${Date.now().toString(36)}`;

/* Os livros, a página onde o Pablo parou em cada um e a meta do dia (livros e página marcada no navegador; meta e histórico na conta).
   Usado pelo cartão flutuante e pela seção Leitura do Início. */
export function useLeitura() {
  const [paginas, setPaginas] = useState<Paginas>({});
  const [extras, setExtras] = useState<Leitura[]>([]);
  const [tirados, setTirados] = useState<string[]>([]);
  const [dia, setDia] = useState<Dia | null>(null);

  useEffect(() => {
    setPaginas(ler<Paginas>(CHAVE_PAGINAS, {}));
    setExtras(ler<Leitura[]>(CHAVE_EXTRAS, []).filter((l) => l && typeof l.titulo === 'string'));
    setTirados(ler<string[]>(CHAVE_TIRADOS, []));
    fetch('/api/leitura')
      .then((r) => (r.ok ? r.json() : Promise.reject(new Error(String(r.status)))))
      .then((d) => { if (typeof d?.meta === 'number') setDia(d); })
      .catch((e) => console.error('Leitura não abriu:', e));
  }, []);

  const livros = [...LEITURAS, ...extras].filter((l) => !tirados.includes(l.id));

  function mudarPagina(id: string, atual: number, passo: number) {
    const novas = { ...paginas, [id]: Math.max(1, atual + passo) };
    setPaginas(novas);
    gravar(CHAVE_PAGINAS, novas);
  }

  function adicionarLivro(titulo: string, pagina: number) {
    const limpo = titulo.trim();
    if (!limpo) return;
    const novos = [...extras, { id: idDoTitulo(limpo), titulo: limpo, pagina: Math.max(1, Math.floor(pagina) || 1) }];
    setExtras(novos);
    gravar(CHAVE_EXTRAS, novos);
  }

  function tirarLivro(id: string) {
    const novos = [...tirados, id];
    setTirados(novos);
    gravar(CHAVE_TIRADOS, novos);
  }

  /* Devolve a frase do erro, ou null quando fechou. */
  async function fecharDia(entradas: EntradaDeLeitura[]): Promise<string | null> {
    try {
      const r = await fetch('/api/leitura', {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ entradas }),
      });
      const d = await r.json();
      if (!r.ok) return d.error ?? 'Não salvou. Aperte de novo.';
      setDia(d);
      // A página marcada acompanha o que foi confirmado.
      const novas = { ...paginas };
      for (const livro of [...LEITURAS, ...extras]) {
        const entrada = entradas.find((e) => e.livro === livro.titulo);
        if (entrada) novas[livro.id] = entrada.ate;
      }
      setPaginas(novas);
      gravar(CHAVE_PAGINAS, novas);
      return null;
    } catch (e) {
      console.error('Leitura não salvou:', e);
      return 'Não salvou. Confira a internet e aperte de novo.';
    }
  }

  return { livros, paginas, dia, meta: dia?.meta ?? null, mudarPagina, adicionarLivro, tirarLivro, fecharDia };
}
