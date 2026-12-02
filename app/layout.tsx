import { DM_Sans, Fraunces, Source_Serif_4, JetBrains_Mono, Caveat, Sora, Instrument_Serif, Inter, Newsreader, Figtree } from 'next/font/google';
import { headers } from 'next/headers';
import './globals.css';
import './moderno.css';
import './jardim.css';
import './jardim-cena.css';
import './visuais.css';
import './agua.css';
import { Providers } from '@/components/providers';
import { FocoTeclado } from '@/components/foco-teclado';
import { AppLayout } from '@/components/app-layout';
import { ChunkLoadErrorHandler } from '@/components/chunk-load-error-handler';

/* Três famílias, três papéis — pareamento editorial.
   Fraunces (display): serifa variável de alto contraste, com personalidade.
     Só em título. É a voz da marca.
   Source Serif 4 (leitura): desenhada para leitura em tela, altura-x grande,
     itálico de verdade — importante porque enunciado de ENEM traz trecho
     literário citado. É onde o olho passa as horas.
   DM Sans (chrome): rótulo, botão, metadado. Serifa em 13px de interface
     lê datado; o sans separa "interface" de "conteúdo" sem precisar de caixa.
   JetBrains Mono permanece para código e dado tabular. */
const dmSans = DM_Sans({ subsets: ['latin'], variable: '--font-sans', display: 'swap' });
const fraunces = Fraunces({ subsets: ['latin'], variable: '--font-display', display: 'swap' });
const sourceSerif = Source_Serif_4({ subsets: ['latin'], variable: '--font-reading', display: 'swap' });
const jetbrainsMono = JetBrains_Mono({ subsets: ['latin'], variable: '--font-mono', display: 'swap' });
/* Sora: menu, Início e Estudar (desenho aprovado em 26/11/2026, app/moderno.css). */
const sora = Sora({ subsets: ['latin'], weight: ['400', '600', '700', '800'], variable: '--font-sora', display: 'swap' });
/* Letra de mão da lousa (components/aula-lousa), a mesma da amostra que o Pablo aprovou. */
const caveat = Caveat({ subsets: ['latin'], weight: ['600', '700'], variable: '--font-mao', display: 'swap' });
/* Letras dos visuais "Revista creme" e "Paisagem escura" (app/visuais.css).
   preload: false = o navegador só baixa quando o visual está ligado. */
const instrumento = Instrument_Serif({ subsets: ['latin'], weight: '400', variable: '--font-instrumento', display: 'swap', preload: false });
const inter = Inter({ subsets: ['latin'], variable: '--font-inter', display: 'swap', preload: false });
const newsreader = Newsreader({ subsets: ['latin'], variable: '--font-newsreader', display: 'swap', preload: false, adjustFontFallback: false });
const figtree = Figtree({ subsets: ['latin'], variable: '--font-figtree', display: 'swap', preload: false });

export const dynamic = 'force-dynamic';

export async function generateMetadata() {
  const baseUrl = process.env.NEXTAUTH_URL || 'http://localhost:3000';
  return {
    metadataBase: new URL(baseUrl),
    title: 'PrepEnem \u2014 Plataforma de Estudos para o ENEM',
    description: 'Estude para o ENEM com revis\u00e3o espa\u00e7ada, treino di\u00e1rio e acompanhamento inteligente do seu progresso.',
    icons: {
      icon: '/favicon.svg',
      shortcut: '/favicon.svg',
    },
    openGraph: {
      title: 'PrepEnem \u2014 Plataforma de Estudos para o ENEM',
      description: 'Estude para o ENEM com revis\u00e3o espa\u00e7ada, treino di\u00e1rio e acompanhamento inteligente do seu progresso.',
      images: ['/og-image.png'],
    },
  };
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="pt-BR" suppressHydrationWarning data-jardim="" data-visual="jardim">
      <body className={`${dmSans.variable} ${fraunces.variable} ${sourceSerif.variable} ${jetbrainsMono.variable} ${caveat.variable} ${sora.variable} ${instrumento.variable} ${inter.variable} ${newsreader.variable} ${figtree.variable} font-sans`}>
        <Providers nonce={headers().get('x-nonce') ?? undefined}>
          <AppLayout>
            {children}
          </AppLayout>
          <ChunkLoadErrorHandler />
          <FocoTeclado />
        </Providers>
      </body>
    </html>
  );
}
