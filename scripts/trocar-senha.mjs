// Troca a senha de um usuário do site. A senha é digitada escondida e não fica em arquivo nem no histórico.
// Uso, numa janela de terminal comum: node scripts/trocar-senha.mjs <usuario>
import { createRequire } from 'node:module';
import readline from 'node:readline';

const MINIMO = 12;
const req = createRequire(import.meta.url);
const usuario = process.argv[2];

if (!usuario) {
  console.error('Diga o usuário: node scripts/trocar-senha.mjs SEU_USUARIO');
  process.exit(1);
}

if (!process.stdin.isTTY) {
  console.error('Abra uma janela de terminal comum e rode lá: aqui não dá para digitar a senha escondida.');
  process.exit(1);
}

function perguntar(texto) {
  const rl = readline.createInterface({ input: process.stdin, output: process.stdout, terminal: true });
  return new Promise((resolver) => {
    rl.question(texto, (resposta) => {
      rl.close();
      process.stdout.write('\n');
      resolver(resposta);
    });
    rl._writeToOutput = () => {}; // não mostra o que é digitado
  });
}

req('@next/env').loadEnvConfig(process.cwd());
const { PrismaClient } = req('@prisma/client');
const bcrypt = req('bcryptjs');
const prisma = new PrismaClient();

try {
  const existe = await prisma.user.findUnique({ where: { username: usuario }, select: { id: true } });
  if (!existe) throw new Error(`Não existe usuário "${usuario}". Nada mudou.`);
  const nova = await perguntar(`Nova senha de "${usuario}" (${MINIMO} letras ou mais, não aparece na tela): `);
  if (nova.length < MINIMO) throw new Error(`Curta demais: use ${MINIMO} ou mais. Nada mudou.`);
  if ((await perguntar('Digite de novo: ')) !== nova) throw new Error('As duas não batem. Nada mudou.');
  await prisma.user.update({ where: { id: existe.id }, data: { password: await bcrypt.hash(nova, 10) } });
  console.log(`Senha de "${usuario}" trocada.`);
} catch (erro) {
  console.error(erro.message);
  process.exitCode = 1;
} finally {
  await prisma.$disconnect();
}
