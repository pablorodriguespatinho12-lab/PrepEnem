'use client';
// Figura do desafio com camada de rabisco por cima (Pablo, 09/12/2026: "tipo um modo edit", a questão não muda).
// A figura (SVG nosso) fica intacta; os traços vivem numa camada à parte, no mesmo viewBox, e ficam salvos
// só neste navegador (localStorage) para ele continuar a semana toda.
import { useEffect, useRef, useState } from 'react';
import { PenLine, Undo2, Trash2, Check } from 'lucide-react';

type Ponto = [number, number];
type Traco = { cor: string; pontos: Ponto[] };

const LARGURA = 420;
const ALTURA = 300;
const CORES = [
  { nome: 'Vermelho', valor: '#c0392b' },
  { nome: 'Azul', valor: '#1f5fbf' },
  { nome: 'Verde', valor: '#1e8449' },
] as const;

const chave = (id: string) => `rabisco-desafio:${id}`;
const caminho = (pontos: Ponto[]) => pontos.map(([x, y], i) => `${i === 0 ? 'M' : 'L'}${x.toFixed(1)} ${y.toFixed(1)}`).join(' ');

export function FiguraRabiscavel({ id, svg, rotulo }: { id: string; svg: string; rotulo: string }) {
  const [editando, setEditando] = useState(false);
  const [cor, setCor] = useState<string>(CORES[0].valor);
  const [tracos, setTracos] = useState<Traco[]>([]);
  const [atual, setAtual] = useState<Traco | null>(null);
  const [carregado, setCarregado] = useState(false);
  const camada = useRef<SVGSVGElement>(null);

  useEffect(() => {
    try {
      const salvo = localStorage.getItem(chave(id));
      if (salvo) setTracos(JSON.parse(salvo) as Traco[]);
    } catch {
      /* rabisco corrompido: começa limpo */
    }
    setCarregado(true);
  }, [id]);

  useEffect(() => {
    if (!carregado) return;
    try {
      localStorage.setItem(chave(id), JSON.stringify(tracos));
    } catch {
      /* armazenamento cheio ou bloqueado: o rabisco vale só nesta visita */
    }
  }, [tracos, carregado, id]);

  const ponto = (e: React.PointerEvent): Ponto => {
    const r = camada.current!.getBoundingClientRect();
    return [((e.clientX - r.left) / r.width) * LARGURA, ((e.clientY - r.top) / r.height) * ALTURA];
  };

  const comecar = (e: React.PointerEvent) => {
    if (!editando) return;
    camada.current!.setPointerCapture(e.pointerId);
    setAtual({ cor, pontos: [ponto(e)] });
  };
  const mover = (e: React.PointerEvent) => {
    if (!atual) return;
    setAtual({ ...atual, pontos: [...atual.pontos, ponto(e)] });
  };
  const soltar = () => {
    if (!atual) return;
    setTracos([...tracos, atual]);
    setAtual(null);
  };

  const botao = 'inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full type-meta font-medium t-colors outline-none focus-visible:ring-2 focus-visible:ring-primary';
  const todos = atual ? [...tracos, atual] : tracos;

  return (
    <div>
      <div className="relative rounded-xl p-2" style={{ background: '#fffdf6' }}>
        <div role="img" aria-label={rotulo} dangerouslySetInnerHTML={{ __html: svg }} />
        <svg
          ref={camada}
          viewBox={`0 0 ${LARGURA} ${ALTURA}`}
          className="absolute inset-2 w-[calc(100%-1rem)] h-[calc(100%-1rem)]"
          style={{ touchAction: editando ? 'none' : 'auto', pointerEvents: editando ? 'auto' : 'none', cursor: editando ? 'crosshair' : 'default' }}
          onPointerDown={comecar}
          onPointerMove={mover}
          onPointerUp={soltar}
          onPointerCancel={soltar}
          aria-hidden="true"
        >
          {todos.map((t, i) => (
            <path key={i} d={caminho(t.pontos)} fill="none" stroke={t.cor} strokeWidth={2.6} strokeLinecap="round" strokeLinejoin="round" />
          ))}
        </svg>
      </div>
      <div className="flex flex-wrap items-center justify-center gap-2 mt-3">
        <button
          type="button"
          aria-pressed={editando}
          onClick={() => setEditando((v) => !v)}
          className={`${botao} ${editando ? 'bg-primary text-primary-foreground' : 'bg-primary/10 text-primary-text hover:bg-primary/15'}`}
        >
          {editando ? <Check className="w-4 h-4" /> : <PenLine className="w-4 h-4" />}
          {editando ? 'Pronto' : 'Rabiscar'}
        </button>
        {editando && (
          <>
            {CORES.map((c) => (
              <button
                key={c.valor}
                type="button"
                aria-label={c.nome}
                aria-pressed={cor === c.valor}
                onClick={() => setCor(c.valor)}
                className="w-8 h-8 rounded-full outline-none focus-visible:ring-2 focus-visible:ring-primary"
                style={{ background: c.valor, boxShadow: cor === c.valor ? '0 0 0 3px var(--background), 0 0 0 5px ' + c.valor : 'none' }}
              />
            ))}
            <button type="button" disabled={tracos.length === 0} onClick={() => setTracos(tracos.slice(0, -1))} className={`${botao} bg-primary/10 text-primary-text hover:bg-primary/15 disabled:opacity-40`}>
              <Undo2 className="w-4 h-4" /> Desfazer
            </button>
            <button type="button" disabled={tracos.length === 0} onClick={() => setTracos([])} className={`${botao} bg-primary/10 text-primary-text hover:bg-primary/15 disabled:opacity-40`}>
              <Trash2 className="w-4 h-4" /> Limpar
            </button>
          </>
        )}
      </div>
    </div>
  );
}
