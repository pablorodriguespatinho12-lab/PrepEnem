import { DEFAULT_THEME_COLOR } from './theme-colors';

/* Logo (02/12/2026, opção A do Pablo): livro aberto com um broto de 3 folhas.
   A cor acompanha o visual escolhido (03/12/2026). Desenho único: serve à tela e ao ícone da aba.
   public/favicon.svg é a versão Jardim, usada antes de a página carregar. */
type CoresDaLogo = { fundoAlto: string; fundoBaixo: string; haste: string; folha1: string; folha2: string; folha3: string };

const JARDIM: CoresDaLogo = { fundoAlto: '#c6ecb8', fundoBaixo: '#9fd48e', haste: '#1f6b3a', folha1: '#2e8b4e', folha2: '#49a85f', folha3: '#8bdc7e' };

export const CORES_DA_LOGO: Record<string, CoresDaLogo> = {
  jardim: JARDIM,
  limpo: { fundoAlto: '#2c6a41', fundoBaixo: '#1f4d2e', haste: '#d3f2c6', folha1: '#7fce8c', folha2: '#a9dc9b', folha3: '#d3f2c6' },
  revista: { fundoAlto: '#b5513a', fundoBaixo: '#9a3b26', haste: '#fbeeda', folha1: '#e9b98a', folha2: '#f3d3a8', folha3: '#fbeeda' },
  paisagem: { fundoAlto: '#332b23', fundoBaixo: '#191512', haste: '#efc66a', folha1: '#d9a845', folha2: '#efc66a', folha3: '#fbe9bd' },
  vidro: { fundoAlto: '#bfe8d6', fundoBaixo: '#8fd0b4', haste: '#14603f', folha1: '#1f7a52', folha2: '#2f9a6c', folha3: '#e4fff2' },
  editorial: { fundoAlto: '#33332d', fundoBaixo: '#1b1b17', haste: '#f6f3e8', folha1: '#bdb9aa', folha2: '#dcd8c9', folha3: '#f6f3e8' },
};

export function svgDaLogo(visual: string = DEFAULT_THEME_COLOR): string {
  const c = CORES_DA_LOGO[visual] ?? JARDIM;
  const pagina = 'fill="#fffdf4" stroke="#11251a" stroke-width="2.4" stroke-linejoin="round"';
  return [
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">',
    `<defs><linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c.fundoAlto}"/><stop offset="1" stop-color="${c.fundoBaixo}"/></linearGradient></defs>`,
    '<rect width="64" height="64" rx="19" fill="url(#f)"/>',
    `<path d="M9 40c8-3 16-3 23 1v14c-7-4-15-4-23-1z" ${pagina}/>`,
    `<path d="M55 40c-8-3-16-3-23 1v14c7-4 15-4 23-1z" ${pagina}/>`,
    '<path d="M14 45c5-1.5 10-1.2 14 .8M50 45c-5-1.5-10-1.2-14 .8" stroke="#b9c9a8" stroke-width="1.8" fill="none" stroke-linecap="round"/>',
    `<path d="M32 42V26" stroke="${c.haste}" stroke-width="3.2" stroke-linecap="round"/>`,
    `<path d="M32 33C22 34 16 29 16 20c10 0 16 4 16 13z" fill="${c.folha1}"/>`,
    `<path d="M32 27c0-10 6-15 16-14 0 9-6 15-16 14z" fill="${c.folha2}"/>`,
    `<path d="M32 21c-4-4-4-10 0-14 4 4 4 10 0 14z" fill="${c.folha3}"/>`,
    '</svg>',
  ].join('');
}

export function enderecoDaLogo(visual?: string): string {
  return `data:image/svg+xml,${encodeURIComponent(svgDaLogo(visual))}`;
}
