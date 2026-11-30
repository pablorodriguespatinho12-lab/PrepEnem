/* Probabilidade (piloto da aba Aula, 30/11/2026). Ordem do canal Universo Narrado,
   vídeo ZhinYiA6TEw [25:00 a 25:33]: quero ÷ todos, moeda e dado, eventos seguidos
   multiplicam, árvore. "O que falta para 100%" e "sem devolver" não saíram do canal.
   Os números não repetem os da prova de treino. Fecha com o ENEM 2021, Q177. */
import type { Aula } from '@/lib/descobrir/tipos';
import { Caixa, Definicao, Eq, Fr, Linha, Lj } from '@/components/descobrir/pecas';
import { Arvore, Bolinhas } from '@/components/descobrir/desenhos-contagem';

const dado = ['1', '2', '3', '4', '5', '6'];
const moedas = <Arvore primeiro={['cara', 'coroa']} segundo={['cara', 'coroa']} rotulo="Duas moedas: 4 caminhos" />;
const meio = <Fr cima="1" baixo="2" />;

export const probabilidade: Aula = {
  id: 'probabilidade',
  titulo: 'Probabilidade',
  video: 'ZhinYiA6TEw',
  treino: ['Matemática 8 · Análise Combinatória e Probabilidade'],
  passos: [
    { nome: 'Para que serve', frase: 'Mede a chance de algo acontecer. A conta vale quando todo caso tem a mesma chance.', noVideo: 90181,
      esquerda: <Eq><Linha op="a conta"><Fr cima="casos que eu quero" baixo="todos os casos" /></Linha></Eq>,
      direita: <Definicao linhas={[['num dado', '6 casos'], ['quero o 3', '1 caso']]} /> },
    { nome: 'Um dado', frase: 'Quero o 3. Ele é 1 face entre 6.', noVideo: 90301,
      esquerda: <Eq><Linha op="1 que quero, 6 ao todo"><Caixa><Fr cima="1" baixo="6" /></Caixa></Linha></Eq>,
      direita: <Bolinhas itens={dado} queridos={[2]} rotulo="6 faces, só o 3 marcado" /> },
    { nome: 'Mais de um serve', frase: 'Quero um número par: servem o 2, o 4 e o 6.', noVideo: 90421,
      esquerda: <Eq>
        <Linha op="3 que quero, 6 ao todo"><Fr cima="3" baixo="6" /></Linha>
        <Linha op="3 ÷ 3 = 1 e 6 ÷ 3 = 2: a chance não muda" atraso={0.7}><Caixa>{meio}</Caixa></Linha>
      </Eq>,
      direita: <Bolinhas itens={dado} queridos={[1, 3, 5]} rotulo="6 faces, com 2, 4 e 6 marcados" /> },
    { nome: 'De 0 até 100%', frase: 'Nunca acontece é 0. Sempre acontece é 1. O sinal % quer dizer “em cada 100”: 1 é 100%.',
      esquerda: <Eq>
        <Linha op="1 ÷ 2 = 0,5, que é 50 em cada 100">{meio} = 0,5 = 50%</Linha>
        <Linha op="se chover é 80%, não chover é o resto" atraso={0.7}><Caixa>100% − 80% = 20%</Caixa></Linha>
      </Eq> },
    { nome: 'Duas moedas', frase: 'Quero cara nas duas. Desenhe todos os caminhos.', noVideo: 90901,
      esquerda: <Eq><Linha op="1 caminho que quero, 4 ao todo" atraso={1}><Caixa><Fr cima="1" baixo="4" /></Caixa></Linha></Eq>,
      direita: moedas },
    { nome: 'Uma E depois a outra', frase: 'Metade das vezes dá cara na 1ª. Metade dessa metade dá cara na 2ª.', noVideo: 90540,
      esquerda: <Eq>
        <Linha op="1ª moeda E 2ª moeda">{meio} · {meio}</Linha>
        <Linha op="E multiplica: em cima 1 · 1 = 1, embaixo 2 · 2 = 4" atraso={0.7}><Caixa><Fr cima="1" baixo="4" /></Caixa></Linha>
      </Eq>,
      direita: moedas },
    { nome: 'Sem devolver: a 1ª', frase: '4 bolas verdes e 2 brancas. Tiro 2, sem devolver a 1ª. Quero as duas verdes.',
      esquerda: <Eq><Linha op="1ª bola: 4 verdes em 6"><Caixa><Fr cima="4" baixo="6" /></Caixa></Linha></Eq>,
      direita: <Bolinhas itens={['V', 'V', 'V', 'V', 'B', 'B']} queridos={[0, 1, 2, 3]} rotulo="4 bolas verdes entre 6" /> },
    { nome: 'Sem devolver: a 2ª', frase: 'Uma verde saiu e não voltou. Mudou o que sobrou.',
      esquerda: <Eq>
        <Linha op="verdes 4 − 1 = 3, bolas 6 − 1 = 5"><Fr cima="3" baixo="5" /></Linha>
        <Linha op="1ª E 2ª" atraso={0.7}><Fr cima="4" baixo="6" /> · <Fr cima="3" baixo="5" /> = <Fr cima="12" baixo="30" /></Linha>
        <Linha op="12 ÷ 6 = 2 e 30 ÷ 6 = 5: a chance não muda" atraso={1.4}><Caixa><Fr cima="2" baixo="5" /></Caixa></Linha>
      </Eq>,
      direita: <Bolinhas itens={['V', 'V', 'V', 'B', 'B']} queridos={[0, 1, 2]} rotulo="3 bolas verdes entre 5" /> },
    { nome: 'Questão do ENEM 2021', frase: 'Cada dardo acerta com chance de 1 em 2. Basta 1 acerto para pontuar.',
      esquerda: <Definicao linhas={[['quero pontuar com', '0,9 (90%) ou mais'], ['o contrário de pontuar', 'errar todos'], ['a pergunta', 'quantos dardos, no mínimo?']]} /> },
    { nome: 'Com 3 dardos', frase: 'Errar todos é errar o 1º E o 2º E o 3º.',
      esquerda: <Eq>
        <Linha op="errar os três: embaixo 2 · 2 · 2 = 8">{meio} · {meio} · {meio} = <Fr cima="1" baixo="8" /></Linha>
        <Linha op="pontuar é o resto: o 1 inteiro é 8 de 8" atraso={0.8}>1 − <Fr cima="1" baixo="8" /> = <Fr cima="7" baixo="8" /></Linha>
        <Linha op="7 ÷ 8 = 0,875: menos que 0,9" atraso={1.6}><Lj>0,875</Lj></Linha>
      </Eq> },
    { nome: 'Com 4 dardos', frase: 'Um dardo a mais passa de 0,9.',
      esquerda: <Eq>
        <Linha op="errar os quatro: embaixo 8 · 2 = 16"><Fr cima="1" baixo="8" /> · {meio} = <Fr cima="1" baixo="16" /></Linha>
        <Linha op="pontuar é o resto: o 1 inteiro é 16 de 16" atraso={0.8}>1 − <Fr cima="1" baixo="16" /> = <Fr cima="15" baixo="16" /></Linha>
        <Linha op="15 ÷ 16 = 0,9375: passou de 0,9" atraso={1.6}>0,9375</Linha>
        <Linha op="mínimo de dardos" atraso={2.2}><Caixa>4</Caixa></Linha>
      </Eq> },
  ],
  prova: {
    inicio: <Linha op="uma moeda e um dado">cara E o número 6</Linha>,
    etapas: [
      { pede: 'Qual é a chance de cada um?', certa: 0,
        opcoes: ['1 em 2 e 1 em 6', '1 em 2 e 6 em 6', '2 em 2 e 1 em 6'],
        erros: ['', 'No dado, só 1 face mostra o 6: é 1 em 6, não 6 em 6.', 'Na moeda, quero só 1 lado: a cara.'],
        linha: <Linha op="uma de cada vez">{meio} e <Fr cima="1" baixo="6" /></Linha> },
      { pede: 'Quero os dois juntos. O que faço?', certa: 0,
        opcoes: ['Multiplico', 'Somo', 'Fico com o maior'],
        erros: ['', 'Somando, pedir mais coisas daria mais chance.', 'Pedir as duas coisas é mais difícil que pedir uma.'],
        linha: <Linha op="cara E 6">{meio} · <Fr cima="1" baixo="6" /> = <Caixa><Fr cima="1" baixo="12" /></Caixa></Linha> },
    ],
    provado: 'Provado: 1 chance em 12. Com E, multiplique.',
  },
};
