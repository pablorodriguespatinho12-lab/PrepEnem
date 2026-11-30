'use client';
import { useState } from 'react';
import { useLeitura } from '@/hooks/use-leitura';
import { AdicionarLivro, LivrosDaLeitura } from '@/components/livros-da-leitura';
import { DiaFechado, FecharLeitura } from '@/components/inicio/fechar-leitura';
import { HistoricoLeitura } from '@/components/inicio/historico-leitura';

/* Bloco Leitura: a meta de páginas em número grande; fechar o dia e os livros abrem nos botões. */
export function BlocoLeitura() {
  const leitura = useLeitura();
  const [aberto, setAberto] = useState<'fechar' | 'pagina' | 'historico' | null>(null);
  const alternar = (qual: 'fechar' | 'pagina' | 'historico') => setAberto((v) => (v === qual ? null : qual));
  const dia = leitura.dia;
  return (
    <section aria-labelledby="leitura" className="m-cartao m-col4">
      <h2 id="leitura">Leitura</h2>
      <div className="m-numero px" data-numeric>{dia?.meta ?? '–'}</div>
      <p className="m-mut">páginas para hoje</p>
      {dia?.fechadoHoje && <DiaFechado proxima={dia.proxima} />}
      <div className="flex flex-wrap gap-2">
        {dia && !dia.fechadoHoje && (
          <button type="button" className="m-sec" aria-expanded={aberto === 'fechar'} onClick={() => alternar('fechar')}>
            Fechar o dia
          </button>
        )}
        <button type="button" className="m-sec" aria-expanded={aberto === 'pagina'} onClick={() => alternar('pagina')}>
          Marcar página
        </button>
        <button type="button" className="m-sec" aria-expanded={aberto === 'historico'} onClick={() => alternar('historico')}>
          Histórico
        </button>
      </div>
      {aberto === 'fechar' && dia && !dia.fechadoHoje && (
        <div className="mt-4">
          <FecharLeitura livros={leitura.livros} paginas={leitura.paginas} historico={dia.historico} meta={dia.meta} fechar={leitura.fecharDia} />
        </div>
      )}
      {aberto === 'historico' && dia && (
        <div className="mt-4">
          <HistoricoLeitura registros={dia.historico} />
        </div>
      )}
      {aberto === 'pagina' && (
        <div className="mt-4">
          <LivrosDaLeitura livros={leitura.livros} paginas={leitura.paginas} mudarPagina={leitura.mudarPagina} tirarLivro={leitura.tirarLivro} />
          <AdicionarLivro adicionar={leitura.adicionarLivro} />
          {dia && !dia.fechadoHoje && (
            <button type="button" onClick={() => setAberto('fechar')}
              className="mt-4 h-11 w-full rounded-full bg-primary px-4 font-semibold text-primary-foreground active:scale-95">
              Confirmar páginas
            </button>
          )}
        </div>
      )}
    </section>
  );
}
