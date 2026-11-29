'use client';

import { useState } from 'react';
import { Sigma } from 'lucide-react';
import { Dialog, DialogContent, DialogDescription, DialogTitle } from '@/components/ui/dialog';
import { AulaLousa } from '@/components/aula-lousa/aula-lousa';
import { aulaDeSistema } from '@/lib/aula-lousa/sistema';

/** Botão extra das questões de duas letras: a aula "como achar x e y". Nas outras, não aparece. */
export function BotaoAulaSistema({ questionId, className }: { questionId: string | undefined; className?: string }) {
  const [aberta, setAberta] = useState(false);
  const aula = aulaDeSistema(questionId);
  if (!aula) return null;
  return (
    <>
      <button
        type="button"
        onClick={() => setAberta(true)}
        className={`mr-2 inline-flex items-center gap-2 px-3.5 py-2 rounded-full bg-primary/10 text-primary-text type-meta font-medium t-colors hover:bg-primary/15 ${className ?? ''}`}
      >
        <Sigma className="w-4 h-4" aria-hidden />
        Antes: como achar x e y
      </button>
      <Dialog open={aberta} onOpenChange={setAberta}>
        <DialogContent
          onOpenAutoFocus={(e) => e.preventDefault()}
          className="max-w-3xl p-3 sm:p-5 overflow-hidden rounded-[var(--radius-surface)] [&>*]:min-w-0"
        >
          <DialogTitle className="sr-only">Como achar x e y</DialogTitle>
          <DialogDescription className="sr-only">Aula de sistema de duas equações: o professor desenha na lousa, um passo por tela.</DialogDescription>
          <AulaLousa aula={aula} onFechar={() => setAberta(false)} />
        </DialogContent>
      </Dialog>
    </>
  );
}
