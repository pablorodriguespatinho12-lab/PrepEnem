/* Logo (02/12/2026, opção A do Pablo): livro aberto com um broto de 3 folhas, em verde.
   O mesmo desenho está em public/favicon.svg. Cores fixas: é a marca, não muda com o tema. */
export function Logo({ tamanho = 46 }: { tamanho?: number }) {
  return (
    <svg viewBox="0 0 64 64" width={tamanho} height={tamanho} aria-hidden="true">
      <defs>
        <linearGradient id="logo-fundo" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#c6ecb8" />
          <stop offset="1" stopColor="#9fd48e" />
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="19" fill="url(#logo-fundo)" />
      <path d="M9 40c8-3 16-3 23 1v14c-7-4-15-4-23-1z" fill="#fffdf4" stroke="#11251a" strokeWidth="2.4" strokeLinejoin="round" />
      <path d="M55 40c-8-3-16-3-23 1v14c7-4 15-4 23-1z" fill="#fffdf4" stroke="#11251a" strokeWidth="2.4" strokeLinejoin="round" />
      <path d="M14 45c5-1.5 10-1.2 14 .8M50 45c-5-1.5-10-1.2-14 .8" stroke="#b9c9a8" strokeWidth="1.8" fill="none" strokeLinecap="round" />
      <path d="M32 42V26" stroke="#1f6b3a" strokeWidth="3.2" strokeLinecap="round" />
      <path d="M32 33C22 34 16 29 16 20c10 0 16 4 16 13z" fill="#2e8b4e" />
      <path d="M32 27c0-10 6-15 16-14 0 9-6 15-16 14z" fill="#49a85f" />
      <path d="M32 21c-4-4-4-10 0-14 4 4 4 10 0 14z" fill="#8bdc7e" />
    </svg>
  );
}
