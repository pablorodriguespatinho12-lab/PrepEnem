export const DEFAULT_THEME_COLOR = 'jardim';

type ThemeModeTokens = {
  primary: string;
  /** Tinta de texto: o mesmo matiz do primary, escurecido até passar em AA
   *  sobre as tintas primary/10-15. O primary continua sendo o preenchimento. */
  primaryText: string;
  primaryForeground: string;
  ring: string;
  accent: string;
  chart1: string;
  background: string;
  card: string;
  foreground: string;
  muted: string;
  mutedForeground: string;
  border: string;
};

type ThemeColorSet = {
  label: string;
  swatch: string;
  light: ThemeModeTokens;
  dark: ThemeModeTokens;
};

// Todos os valores em "H S% L%" (mesma convenção do globals.css, prontos pra hsl(var(--token))).
// primaryForeground é escolhido por par de contraste (branco quando passa 4.5:1 contra o primary daquele
// modo, senão um "ink" escuro no matiz do próprio tema) — ver contrast-check em Frente 2 antes de editar.
export const themeColors: Record<string, ThemeColorSet> = {
  /* 4 visuais (voto do Pablo, 30/11/2026). Todos usam a mesma divisão de tela
     (app/jardim.css); os 3 novos trocam cor, letra e fundo em app/visuais.css. */
  jardim: {
    label: 'Jardim (padrão)',
    swatch: '#a9dc9b',
    light: {
      primary: '140 42% 27%',
      primaryText: '140 46% 23%',
      primaryForeground: '0 0% 100%',
      ring: '140 42% 27%',
      accent: '105 35% 89%',
      chart1: '140 42% 27%',
      background: '90 36% 95%',
      card: '80 40% 99%',
      foreground: '140 22% 12%',
      muted: '105 28% 90%',
      mutedForeground: '130 10% 36%',
      border: '100 22% 85%',
    },
    dark: {
      primary: '108 50% 73%',
      primaryText: '108 50% 73%',
      primaryForeground: '140 35% 10%',
      ring: '108 50% 73%',
      accent: '135 16% 19%',
      chart1: '108 50% 73%',
      background: '140 18% 8%',
      card: '138 16% 11%',
      foreground: '90 25% 94%',
      muted: '135 14% 19%',
      mutedForeground: '100 10% 68%',
      border: '135 14% 21%',
    },
  },
  limpo: {
    label: 'Jardim limpo',
    swatch: '#1F4D2E',
    light: {
      primary: '140 43% 21%',
      primaryText: '140 43% 21%',
      primaryForeground: '0 0% 100%',
      ring: '140 43% 21%',
      accent: '96 38% 92%',
      chart1: '140 43% 21%',
      background: '87 39% 95%',
      card: '0 0% 100%',
      foreground: '128 22% 14%',
      muted: '96 38% 92%',
      mutedForeground: '130 13% 34%',
      border: '98 29% 87%',
    },
    dark: {
      primary: '107 48% 74%',
      primaryText: '107 48% 74%',
      primaryForeground: '117 38% 9%',
      ring: '107 48% 74%',
      accent: '124 18% 17%',
      chart1: '107 48% 74%',
      background: '120 18% 8%',
      card: '133 16% 11%',
      foreground: '95 38% 94%',
      muted: '124 18% 17%',
      mutedForeground: '120 12% 70%',
      border: '128 15% 21%',
    },
  },
  revista: {
    label: 'Revista creme',
    swatch: '#9A3B26',
    light: {
      primary: '11 60% 38%',
      primaryText: '10 61% 34%',
      primaryForeground: '0 0% 100%',
      ring: '11 60% 38%',
      accent: '41 42% 90%',
      chart1: '11 60% 38%',
      background: '42 50% 96%',
      card: '43 100% 99%',
      foreground: '40 14% 8%',
      muted: '41 42% 90%',
      mutedForeground: '39 13% 34%',
      border: '40 24% 83%',
    },
    dark: {
      primary: '13 67% 73%',
      primaryText: '13 67% 73%',
      primaryForeground: '14 58% 10%',
      ring: '13 67% 73%',
      accent: '39 18% 15%',
      chart1: '13 67% 73%',
      background: '43 19% 7%',
      card: '40 17% 10%',
      foreground: '42 44% 92%',
      muted: '39 18% 15%',
      mutedForeground: '41 16% 65%',
      border: '39 17% 19%',
    },
  },
  paisagem: {
    label: 'Paisagem escura',
    swatch: '#191512',
    light: {
      primary: '41 82% 68%',
      primaryText: '41 82% 68%',
      primaryForeground: '26 16% 8%',
      ring: '41 82% 68%',
      accent: '28 16% 15%',
      chart1: '41 82% 68%',
      background: '26 16% 8%',
      card: '30 16% 12%',
      foreground: '38 53% 90%',
      muted: '28 16% 15%',
      mutedForeground: '37 23% 66%',
      border: '30 16% 20%',
    },
    dark: {
      primary: '41 82% 68%',
      primaryText: '41 82% 68%',
      primaryForeground: '26 16% 8%',
      ring: '41 82% 68%',
      accent: '28 16% 15%',
      chart1: '41 82% 68%',
      background: '26 16% 8%',
      card: '30 16% 12%',
      foreground: '38 53% 90%',
      muted: '28 16% 15%',
      mutedForeground: '37 23% 66%',
      border: '30 16% 20%',
    },
  },
  vidro: {
    label: 'Vidro',
    swatch: '#8fd0b4',
    light: {
      primary: '150 56% 25%',
      primaryText: '150 56% 25%',
      primaryForeground: '0 0% 100%',
      ring: '150 56% 25%',
      accent: '150 40% 88%',
      chart1: '150 56% 25%',
      background: '152 42% 88%',
      card: '0 0% 100%',
      foreground: '152 45% 10%',
      muted: '152 32% 86%',
      mutedForeground: '152 22% 27%',
      border: '152 30% 78%',
    },
    dark: {
      primary: '152 56% 72%',
      primaryText: '152 56% 72%',
      primaryForeground: '170 40% 8%',
      ring: '152 56% 72%',
      accent: '170 24% 16%',
      chart1: '152 56% 72%',
      background: '172 38% 7%',
      card: '172 30% 11%',
      foreground: '152 30% 94%',
      muted: '172 24% 15%',
      mutedForeground: '160 14% 68%',
      border: '172 22% 20%',
    },
  },
  editorial: {
    label: 'Editorial',
    swatch: '#1b1b17',
    light: {
      primary: '60 6% 10%',
      primaryText: '60 6% 10%',
      primaryForeground: '48 40% 96%',
      ring: '60 6% 10%',
      accent: '48 28% 91%',
      chart1: '150 50% 30%',
      background: '48 40% 96%',
      card: '48 44% 98%',
      foreground: '60 6% 10%',
      muted: '48 26% 91%',
      mutedForeground: '50 8% 36%',
      border: '48 20% 84%',
    },
    dark: {
      primary: '48 40% 94%',
      primaryText: '48 40% 94%',
      primaryForeground: '60 8% 8%',
      ring: '48 40% 94%',
      accent: '60 7% 16%',
      chart1: '150 45% 66%',
      background: '60 8% 8%',
      card: '60 7% 11%',
      foreground: '48 30% 94%',
      muted: '60 7% 15%',
      mutedForeground: '48 10% 66%',
      border: '60 7% 20%',
    },
  },
};

/**
 * Desloca só o L de uma string "H S% L%", mantendo matiz e saturação.
 * Usado para derivar os níveis de elevação a partir da superfície do card,
 * em vez de manter 24 valores escritos à mão que saem de sincronia.
 */
function shiftLightness(hsl: string, delta: number): string {
  const parts = hsl.trim().split(/\s+/);
  if (parts.length !== 3) return hsl;
  const l = Number.parseFloat(parts[2]);
  if (Number.isNaN(l)) return hsl;
  const next = Math.min(100, Math.max(0, l + delta));
  return `${parts[0]} ${parts[1]} ${Math.round(next * 10) / 10}%`;
}

/**
 * Estados interativos do primary.
 *
 * Antes o hover e o ativo eram `bg-primary/90` e `bg-primary/80`, ou seja,
 * transparência. Isso desbota o botão contra a página em vez de escurecê-lo:
 * branco sobre primary/80 media 3.76:1, reprovado em AA, e nenhuma
 * luminosidade de primary resolve enquanto o estado for transparência.
 *
 * Agora os dois estados são cores sólidas, e a direção sai do próprio par de
 * contraste em vez de ser fixa: o estado se afasta da cor do texto. Onde o
 * primaryForeground é branco o preenchimento escurece; onde é a tinta escura
 * do tema (verde e laranja no modo claro, que são vivos demais para texto
 * branco) ele clareia. Escurecer nesses dois derrubava o contraste do rótulo
 * para 3.2:1 justamente no estado pressionado.
 */
export function primaryStates(mode: ThemeModeTokens) {
  const fgL = Number.parseFloat(mode.primaryForeground.trim().split(/\s+/)[2]);
  const textoClaro = Number.isNaN(fgL) ? true : fgL > 50;
  const dir = textoClaro ? -1 : 1;
  return {
    hover: shiftLightness(mode.primary, dir * 4),
    active: shiftLightness(mode.primary, dir * 8),
  };
}

export type SurfaceScale = {
  surface0: string;
  surface1: string;
  surface2: string;
  surface3: string;
};

/**
 * Escala de elevação por superfície.
 *
 * No claro, a elevação vem sobretudo da sombra — as superfícies já estão perto
 * do branco e não há para onde clarear. No escuro é o inverso: sombra sobre
 * fundo escuro quase não aparece, então cada nível precisa ficar visivelmente
 * mais claro que o anterior. Daí os deltas assimétricos.
 */
export function surfaceScale(mode: ThemeModeTokens, isDark: boolean): SurfaceScale {
  const steps = isDark ? [3.5, 7] : [0.6, 1];
  return {
    surface0: mode.background,
    surface1: mode.card,
    surface2: shiftLightness(mode.card, steps[0]),
    surface3: shiftLightness(mode.card, steps[1]),
  };
}

/* Saturadas em 21/10/2026 (Pablo: "cores mais saturadas"); as pastéis
   sumiam no ícone sobre fundo claro. */
export const materiaColors: Record<string, string> = {
  'Matemática': '#2B8CFF',
  'Português': '#FF7A1F',
  'Biologia': '#10B48A',
  'Química': '#7B61FF',
  'Física': '#F2394B',
  'História': '#E8457A',
  'Geografia': '#3FAE4A',
  'Filosofia': '#D946C8',
  'Sociologia': '#C99400',
  'Literatura': '#D2691E',
  'Livros': '#0F8A7E',
  /* Ciano escuro: longe do teal dos Livros e do azul da Matemática; branco passa no AA. */
  'Redação': '#0E7490',
};
/* Baralho padrão gravou no banco a cor da matéria do dia do seed (a pastel):
   ele segue a cor atual da matéria. Baralho do aluno mantém a cor que ele escolheu. */
export function corDoBaralho(deck: { cor?: string | null; materia: string; isDefault?: boolean }): string {
  const daMateria = materiaColors[deck.materia];
  if (deck.isDefault && daMateria) return daMateria;
  return deck.cor || daMateria || '#06b6d4';
}
