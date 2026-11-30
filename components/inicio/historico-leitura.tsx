import type { Registro } from '@/hooks/use-leitura';

const dataCurta = (dia: string) => `${dia.slice(8, 10)}/${dia.slice(5, 7)}`;

/* Histórico: o dia, o livro, de onde até onde e quantas páginas. */
export function HistoricoLeitura({ registros }: { registros: readonly Registro[] }) {
  if (registros.length === 0) return <p className="type-meta text-muted-foreground">Nenhum dia confirmado ainda.</p>;
  const dias = [...new Set(registros.map((r) => r.dia))];
  return (
    <ol className="grid gap-4 text-left">
      {dias.map((dia) => {
        const doDia = registros.filter((r) => r.dia === dia);
        const total = doDia.reduce((soma, r) => soma + r.paginaFim - r.paginaInicio, 0);
        return (
          <li key={dia} className="grid gap-1">
            <p className="font-medium" data-numeric>{dataCurta(dia)} · {total} páginas</p>
            {doDia.map((r) => (
              <p key={r.livro} className="type-meta text-muted-foreground" data-numeric>
                {r.livro}: página {r.paginaInicio} até {r.paginaFim} ({r.paginaFim - r.paginaInicio})
              </p>
            ))}
          </li>
        );
      })}
    </ol>
  );
}
