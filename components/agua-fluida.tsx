'use client';
import { useEffect } from 'react';
import { useAppTheme } from '@/components/app-theme-provider';
import { useMundoAnimado } from '@/hooks/use-mundo-animado';

/* Liga o movimento de água (app/agua.css) nos visuais Vidro e Editorial.
   Gate: visual certo + "Animações" ligado em Perfil. Também põe a onda no ponto
   do toque e para o fundo quando a aba fica escondida. Não desenha nada na tela. */
const VISUAIS_DE_AGUA = new Set(['vidro', 'editorial']);
const ESPACO_ENTRE_ONDAS_MS = 180;

export function AguaFluida() {
  const { color } = useAppTheme();
  const { animado } = useMundoAnimado();
  const ligado = animado && VISUAIS_DE_AGUA.has(color);

  useEffect(() => {
    const raiz = document.documentElement;
    if (!ligado) {
      raiz.removeAttribute('data-agua');
      return;
    }
    raiz.setAttribute('data-agua', 'sim');
    let ultimaOnda = 0;

    const aoTocar = (e: PointerEvent) => {
      const agora = performance.now();
      if (agora - ultimaOnda < ESPACO_ENTRE_ONDAS_MS) return;
      ultimaOnda = agora;
      const onda = document.createElement('span');
      onda.className = 'agua-onda';
      onda.style.left = `${e.clientX}px`;
      onda.style.top = `${e.clientY}px`;
      onda.addEventListener('animationend', () => onda.remove(), { once: true });
      document.body.appendChild(onda);
    };
    const aoMudarVisibilidade = () => {
      if (document.hidden) raiz.setAttribute('data-agua-pausa', 'sim');
      else raiz.removeAttribute('data-agua-pausa');
    };

    document.addEventListener('pointerdown', aoTocar, { passive: true });
    document.addEventListener('visibilitychange', aoMudarVisibilidade);
    return () => {
      document.removeEventListener('pointerdown', aoTocar);
      document.removeEventListener('visibilitychange', aoMudarVisibilidade);
      raiz.removeAttribute('data-agua');
      raiz.removeAttribute('data-agua-pausa');
    };
  }, [ligado]);

  return null;
}
