'use client';

import { useState } from 'react';

type Estado = 'parado' | 'enviando' | 'anotado' | 'falhou';

const ROTULO: Record<Estado, string> = { parado: 'Não entendi', enviando: 'Anotando…', anotado: 'Anotado', falhou: 'Falhou, tocar de novo' };

/** Botão pequeno no alto da aula: anota a tela em que o aluno travou. */
export function NaoEntendi({ questionId, tela, fala }: { questionId: string; tela: number; fala: string }) {
  const [estado, setEstado] = useState<Estado>('parado');

  const anotar = async () => {
    setEstado('enviando');
    try {
      const res = await fetch('/api/aula/nao-entendi', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ questionId, tela, fala }),
      });
      setEstado(res.ok ? 'anotado' : 'falhou');
    } catch {
      setEstado('falhou');
    }
  };

  return (
    <button type="button" className="lousa-travei" onClick={anotar} disabled={estado === 'enviando' || estado === 'anotado'} aria-live="polite">
      {ROTULO[estado]}
    </button>
  );
}
