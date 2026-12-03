'use client';
import { enderecoDaLogo } from '@/lib/logo';
import { useAppTheme } from './app-theme-provider';

export function Logo({ tamanho = 46 }: { tamanho?: number }) {
  const { color } = useAppTheme();
  return <img src={enderecoDaLogo(color)} width={tamanho} height={tamanho} alt="" />;
}
