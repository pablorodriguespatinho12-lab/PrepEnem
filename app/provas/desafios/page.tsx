import Link from 'next/link';
import { ChevronLeft } from 'lucide-react';
import geometria from '@/data/desafios/geometria-plana.json';

// Desafios da semana (Pablo, 09/12/2026): questões de pensar, sem alternativas e sem gabarito aqui.
// Ele leva a semana, depois mostra o raciocínio ao Claude. As figuras vêm de docs/desafios/montar-figuras.py
// (SVG nosso, não texto de usuário). A figura fica num papel claro fixo: o traço é escuro e some no modo escuro.
export default function DesafiosPage() {
  return (
    <div className="min-h-screen p-6 md:p-10 max-w-3xl mx-auto">
      <Link href="/provas" className="inline-flex items-center gap-1 type-meta text-muted-foreground hover:text-foreground mb-4">
        <ChevronLeft className="w-4 h-4" /> Estudar
      </Link>
      <h1 className="font-display type-display font-semibold text-foreground">Desafios da semana</h1>
      <p className="text-muted-foreground mt-2 type-lead">
        {geometria.tema}: 5 questões de pensar. Resposta exata, sem calculadora. Leve a semana toda e depois mostre o seu raciocínio.
      </p>
      <div className="mt-6 space-y-6">
        {geometria.desafios.map((d) => (
          <article key={d.titulo} className="surface-1 rounded-[var(--radius-surface)] p-5 space-y-3">
            <h2 className="font-display type-title font-semibold">{d.titulo}</h2>
            {d.paragrafos.map((p) => (
              <p key={p} className="type-body">{p}</p>
            ))}
            <div
              className="rounded-xl p-2"
              style={{ background: '#fffdf6' }}
              role="img"
              aria-label={`Figura do ${d.titulo}`}
              dangerouslySetInnerHTML={{ __html: d.svg }}
            />
            <p className="type-caption text-muted-foreground text-center">{d.aviso}</p>
          </article>
        ))}
      </div>
    </div>
  );
}
