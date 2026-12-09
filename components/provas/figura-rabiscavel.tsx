'use client';
// Figura do desafio com camada de rabisco por cima (Pablo, 09/12/2026: "tipo um modo edit", a questão não muda).
// A figura (SVG nosso) fica intacta; os traços vivem numa camada à parte, no mesmo viewBox, e ficam salvos
// só neste navegador (localStorage) para ele continuar a semana toda.
import { useEffect, useRef, useState } from 'react';
import { toast } from 'sonner';
import { PenLine, Undo2, Trash2, Check, Ruler } from 'lucide-react';

type Ponto = [number, number];
type Traco = { cor: string; pontos: Ponto[] };

const LARGURA = 420;
const ALTURA = 300;
const CORES = [
  { nome: 'Vermelho', valor: '#c0392b' },
  { nome: 'Azul', valor: '#1f5fbf' },
  { nome: 'Verde', valor: '#1e8449' },
] as const;

// Reta automática (Pablo, 09/12/2026: "auto corrigir para ficar reto a linha"): traço comprido cujo desvio
// máximo da corda é pequeno vira reta; reta quase horizontal ou vertical (até 5°) é alinhada ao eixo.
const COMPRIMENTO_MINIMO = 24; // abaixo disso é letra ou número, não linha
const DESVIO_MAXIMO = 0.07; // fração do comprimento
const ANGULO_EIXO = (5 * Math.PI) / 180;

export function endireitar(pontos: Ponto[]): Ponto[] {
  if (pontos.length < 3) return pontos;
  const [x0, y0] = pontos[0];
  const [x1, y1] = pontos[pontos.length - 1];
  const dx = x1 - x0;
  const dy = y1 - y0;
  const comp = Math.hypot(dx, dy);
  if (comp < COMPRIMENTO_MINIMO) return pontos;
  const desvio = Math.max(...pontos.map(([x, y]) => Math.abs(dx * (y0 - y) - (x0 - x) * dy) / comp));
  if (desvio > DESVIO_MAXIMO * comp) return pontos;
  const ang = Math.atan2(dy, dx);
  const perto = (alvo: number) => Math.abs(Math.atan2(Math.sin(ang - alvo), Math.cos(ang - alvo))) < ANGULO_EIXO;
  if (perto(0) || perto(Math.PI)) return [[x0, y0], [x1, y0]];
  if (perto(Math.PI / 2) || perto(-Math.PI / 2)) return [[x0, y0], [x0, y1]];
  return [[x0, y0], [x1, y1]];
}

const chave = (id: string) => `rabisco-desafio:${id}`;
const caminho = (pontos: Ponto[]) => pontos.map(([x, y], i) => `${i === 0 ? 'M' : 'L'}${x.toFixed(1)} ${y.toFixed(1)}`).join(' ');

export function FiguraRabiscavel({ id, svg, rotulo }: { id: string; svg: string; rotulo: string }) {
  const [editando, setEditando] = useState(false);
  const [cor, setCor] = useState<string>(CORES[0].valor);
  const [tracos, setTracos] = useState<Traco[]>([]);
  const [atual, setAtual] = useState<Traco | null>(null);
  const [carregado, setCarregado] = useState(false);
  const [reta, setReta] = useState(true);
  const [texto, setTexto] = useState('');
  const [estado, setEstado] = useState<'' | 'guardando' | 'guardado' | 'erro'>('');
  const [limpando, setLimpando] = useState(false);
  const camada = useRef<SVGSVGElement>(null);
  const textoCarregado = useRef(false);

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

  // Anotação digitada ao lado (Pablo, 09/12/2026: "posso digitar msm tipo anotação ao lado"). Abre com o que está
  // no servidor (vale em outro computador); guarda sozinha 1,2 s depois de parar de digitar.
  useEffect(() => {
    let vivo = true;
    fetch(`/api/desafios/anotacao?desafio=${encodeURIComponent(id)}`)
      .then((r) => (r.ok ? r.json() : null))
      .then((d: { texto?: string } | null) => {
        if (vivo && d?.texto) setTexto(d.texto);
      })
      .catch(() => undefined)
      .finally(() => {
        textoCarregado.current = true;
      });
    return () => {
      vivo = false;
    };
  }, [id]);

  const mudouTexto = (novo: string) => {
    setTexto(novo);
    setEstado('guardando');
  };

  useEffect(() => {
    if (estado !== 'guardando' || !textoCarregado.current) return;
    const espera = setTimeout(() => {
      fetch('/api/desafios/anotacao', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ desafio: id, texto }),
      })
        .then((r) => setEstado(r.ok ? 'guardado' : 'erro'))
        .catch(() => setEstado('erro'));
    }, 1200);
    return () => clearTimeout(espera);
  }, [texto, estado, id]);

  // Enquanto o modo editar está ligado, a página inteira não seleciona texto (arrastar para fora da figura
  // também seleciona o enunciado). Desliga ao sair do modo ou da página.
  useEffect(() => {
    if (!editando) return;
    const antes = document.body.style.userSelect;
    document.body.style.userSelect = 'none';
    return () => {
      document.body.style.userSelect = antes;
    };
  }, [editando]);

  // Limpar guarda antes de apagar (Pablo, 09/12/2026: "toda vez que eu limpar... vc guarda aquilo que eu tinha
  // feito para analisar o progresso do meu pensamento"). Se não conseguir guardar, NÃO apaga.
  const limpar = async () => {
    if (tracos.length === 0 || limpando) return;
    setLimpando(true);
    try {
      const r = await fetch('/api/desafios/rabisco', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ desafio: id, tracos, anotacao: texto }),
      });
      if (!r.ok) throw new Error(String(r.status));
      setTracos([]);
      toast.success('Guardei o que você tinha feito');
    } catch {
      toast.error('Não consegui guardar o rabisco, então não apaguei');
    } finally {
      setLimpando(false);
    }
  };

  const ponto = (e: React.PointerEvent): Ponto => {
    const r = camada.current!.getBoundingClientRect();
    return [((e.clientX - r.left) / r.width) * LARGURA, ((e.clientY - r.top) / r.height) * ALTURA];
  };

  const comecar = (e: React.PointerEvent) => {
    if (!editando) return;
    e.preventDefault(); // sem isto o navegador começa a selecionar/arrastar texto ao segurar o botão
    window.getSelection()?.removeAllRanges();
    camada.current!.setPointerCapture(e.pointerId);
    setAtual({ cor, pontos: [ponto(e)] });
  };
  const mover = (e: React.PointerEvent) => {
    if (!atual) return;
    setAtual({ ...atual, pontos: [...atual.pontos, ponto(e)] });
  };
  const soltar = () => {
    if (!atual) return;
    setTracos([...tracos, reta ? { ...atual, pontos: endireitar(atual.pontos) } : atual]);
    setAtual(null);
  };

  const botao = 'inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full type-meta font-medium t-colors outline-none focus-visible:ring-2 focus-visible:ring-primary';
  const todos = atual ? [...tracos, atual] : tracos;

  return (
    <div className="grid gap-4 md:grid-cols-[3fr_2fr]">
    <div className={editando ? 'select-none' : undefined} onDragStart={(e) => editando && e.preventDefault()}>
      <div className="relative rounded-xl p-2" style={{ background: '#fffdf6' }}>
        <div role="img" aria-label={rotulo} dangerouslySetInnerHTML={{ __html: svg }} />
        <svg
          ref={camada}
          viewBox={`0 0 ${LARGURA} ${ALTURA}`}
          className="absolute inset-2 w-[calc(100%-1rem)] h-[calc(100%-1rem)]"
          style={{ touchAction: editando ? 'none' : 'auto', pointerEvents: editando ? 'auto' : 'none', cursor: editando ? 'crosshair' : 'default', userSelect: 'none', WebkitUserSelect: 'none' }}
          onDragStart={(e) => e.preventDefault()}
          onMouseDown={(e) => e.preventDefault()}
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
            <button
              type="button"
              aria-pressed={reta}
              onClick={() => setReta((v) => !v)}
              className={`${botao} ${reta ? 'bg-primary text-primary-foreground' : 'bg-primary/10 text-primary-text hover:bg-primary/15'}`}
            >
              <Ruler className="w-4 h-4" /> Reta {reta ? 'ligada' : 'desligada'}
            </button>
            <button type="button" disabled={tracos.length === 0} onClick={() => setTracos(tracos.slice(0, -1))} className={`${botao} bg-primary/10 text-primary-text hover:bg-primary/15 disabled:opacity-40`}>
              <Undo2 className="w-4 h-4" /> Desfazer
            </button>
            <button type="button" disabled={tracos.length === 0 || limpando} onClick={limpar} className={`${botao} bg-primary/10 text-primary-text hover:bg-primary/15 disabled:opacity-40`}>
              <Trash2 className="w-4 h-4" /> Limpar
            </button>
          </>
        )}
      </div>
    </div>
    <div className="flex flex-col gap-1.5">
      <label htmlFor={`anotacao-${id}`} className="type-meta font-medium text-muted-foreground">
        Minhas anotações
      </label>
      <textarea
        id={`anotacao-${id}`}
        value={texto}
        onChange={(e) => mudouTexto(e.target.value)}
        maxLength={5000}
        placeholder="Escreva aqui o que você descobriu, as contas, as dúvidas..."
        className="min-h-48 md:min-h-72 w-full resize-y rounded-xl border border-border bg-background p-3 type-body outline-none focus:ring-1 focus:ring-primary/40"
      />
      <p className="type-caption text-muted-foreground" aria-live="polite">
        {estado === 'guardando' && 'Guardando...'}
        {estado === 'guardado' && 'Guardado'}
        {estado === 'erro' && 'Não consegui guardar. Tente de novo.'}
      </p>
    </div>
    </div>
  );
}
