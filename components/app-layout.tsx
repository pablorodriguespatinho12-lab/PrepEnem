'use client';
import React from 'react';
import { useSession } from 'next-auth/react';
import { useRouter, usePathname } from 'next/navigation';
import { SidebarNav } from './sidebar-nav';
import { AppThemeProvider } from './app-theme-provider';
import { AguaFluida } from '@/components/agua-fluida';
import { LembreteLeitura } from './lembrete-leitura';
import { EsqueletoApp } from './esqueletos';

export function AppLayout({ children }: { children: React.ReactNode }) {
  const { data: session, status } = useSession() || {};
  const router = useRouter();
  const pathname = usePathname();
  // Questão aberta: sem o menu de baixo no celular.
  const provaAberta = /^\/provas\/(?!criar)[^/]+/.test(pathname ?? '');

  // Início e Estudar têm fundo liso e a própria paisagem na capa (desenho A, 26/11/2026).
  const telaModerna = pathname === '/dashboard' || pathname === '/provas';

  const publicPaths = ['/login', '/signup'];
  const isPublic = publicPaths.includes(pathname ?? '');

  // Login e cadastro não dependem da sessão: aparecem na hora. Antes, a tela
  // inteira esperava /api/auth/session (que acorda o Neon quando ele dorme):
  // 6,7 s de círculo girando antes do formulário (medido em 06/10/2026).
  if (isPublic) {
    if (session) {
      if (typeof window !== 'undefined') router.replace('/dashboard');
      return null;
    }
    return <AppThemeProvider>{children}</AppThemeProvider>;
  }

  if (status === 'loading') return <EsqueletoApp />;

  if (!session && !isPublic) {
    if (typeof window !== 'undefined') {
      router.replace('/login');
    }
    return <EsqueletoApp />;
  }

  return (
    <AppThemeProvider>
      <div className={`min-h-screen relative ${telaModerna ? 'fundo-moderno' : ''} ${provaAberta ? 'sem-doca' : ''}`}>
        <SidebarNav />
        <main className="com-menu min-h-screen relative" style={{ zIndex: 1 }}>
          {children}
        </main>
        <LembreteLeitura />
        <AguaFluida />
      </div>
    </AppThemeProvider>
  );
}
