/* Desenhos das aulas de contagem e probabilidade: árvore de caminhos, casas,
   grupos repetidos e bolinhas (as que eu quero ficam cheias). */
import { tempo } from './pecas';

const TINTA = 'var(--dsc-tinta)';

/** Árvore de 2 níveis: cada opção do 1º nível se abre em todas as do 2º. */
export function Arvore({ primeiro, segundo, rotulo }: { primeiro: string[]; segundo: string[]; rotulo: string }) {
  const folhas = primeiro.length * segundo.length;
  const passo = 260 / folhas;
  const yFolha = (i: number) => 10 + passo * (i + 0.5);
  const yGalho = (i: number) => yFolha(i * segundo.length + (segundo.length - 1) / 2);
  return (
    <svg className="dsc-graf" viewBox="0 0 320 280" role="img" aria-label={rotulo}>
      {primeiro.map((nome, i) => (
        <g key={`${nome}-${i}`} className="dsc-a dsc-entra" style={tempo(0.5, i * 0.5)}>
          <line x1={14} y1={140} x2={86} y2={yGalho(i)} stroke={TINTA} strokeWidth={2} />
          <text x={112} y={yGalho(i) + 5} textAnchor="middle" fontSize={14} fontWeight={800} fill="var(--dsc-az)">{nome}</text>
          {segundo.map((folha, j) => {
            const y = yFolha(i * segundo.length + j);
            return (
              <g key={`${folha}-${j}`}>
                <line x1={142} y1={yGalho(i)} x2={228} y2={y} stroke={TINTA} strokeWidth={2} />
                <text x={236} y={y + 5} fontSize={14} fontWeight={800} fill="var(--dsc-lj)">{folha}</text>
              </g>
            );
          })}
        </g>
      ))}
      <circle cx={14} cy={140} r={6} fill={TINTA} />
    </svg>
  );
}

/** Uma casa por escolha, com quantas opções sobraram em cada uma. */
export function Casas({ casas }: { casas: { nome: string; opcoes: number }[] }) {
  return (
    <div className="flex items-end justify-center gap-3">
      {casas.map((c, i) => (
        <div key={c.nome} className="dsc-a dsc-entra flex flex-col items-center gap-2" style={tempo(0.5, i * 0.6)}>
          <span className="dsc-caixa text-3xl font-bold tabular-nums">{c.opcoes}</span>
          <span className="type-meta font-semibold text-muted-foreground">{c.nome}</span>
        </div>
      ))}
    </div>
  );
}

/** Cada linha junta as ordens que formam o mesmo grupo. */
export function Grupos({ linhas }: { linhas: string[][] }) {
  return (
    <div className="flex flex-col gap-2 text-lg font-bold">
      {linhas.map((ordens, i) => (
        <div key={ordens[0]} className="dsc-a dsc-entra flex items-center gap-2" style={tempo(0.4, i * 0.3)}>
          <span className="dsc-az">{ordens[0]}</span>
          {ordens.slice(1).map((o) => <span key={o} className="dsc-corta">{o}</span>)}
        </div>
      ))}
    </div>
  );
}

/** Todos os casos como bolinhas; os que eu quero ficam cheios. */
export function Bolinhas({ itens, queridos, rotulo }: { itens: string[]; queridos: number[]; rotulo: string }) {
  return (
    <div className="flex max-w-xs flex-wrap justify-center gap-3" role="img" aria-label={rotulo}>
      {itens.map((item, i) => {
        const quero = queridos.includes(i);
        return (
          <span key={i} className="dsc-a dsc-entra flex h-14 w-14 items-center justify-center rounded-full text-xl font-bold"
            style={{ ...tempo(0.4, i * 0.15), border: '3px solid var(--dsc-teal)', background: quero ? 'var(--dsc-teal)' : 'transparent', color: quero ? 'hsl(var(--primary-foreground))' : undefined }}>
            {item}
          </span>
        );
      })}
    </div>
  );
}
