/* Contagem (piloto da aba Aula, 30/11/2026). Ordem do canal Universo Narrado, vídeo
   ZhinYiA6TEw [21:34 a 24:10]: árvore, "e multiplica, ou soma", casas, fatorial,
   ordem importa ou não, dividir pelas repetições. Os números daqui não repetem os
   das questões da prova de treino. Fecha com o ENEM 2021, Q139. */
import type { Aula } from '@/lib/descobrir/tipos';
import { Caixa, Definicao, Eq, Fr, Linha, Lj, Novo } from '@/components/descobrir/pecas';
import { Arvore, Casas, Grupos } from '@/components/descobrir/desenhos-contagem';

const arvore = <Arvore primeiro={['camisa 1', 'camisa 2', 'camisa 3']} segundo={['calça', 'short']} rotulo="3 camisas, cada uma com calça ou short: 6 roupas" />;
const duplas = <Grupos linhas={[['AB', 'BA'], ['AC', 'CA'], ['AD', 'DA'], ['BC', 'CB'], ['BD', 'DB'], ['CD', 'DC']]} />;

export const contagem: Aula = {
  id: 'contagem',
  titulo: 'Contagem',
  video: 'ZhinYiA6TEw',
  treino: ['Matemática 8 · Análise Combinatória e Probabilidade'],
  passos: [
    { nome: 'Para que serve', frase: 'Descobrir quantos jeitos existem sem escrever um por um.', noVideo: 77671,
      esquerda: <Definicao linhas={[['a pergunta', 'quantas roupas diferentes?'], ['tenho', '3 camisas'], ['e também', 'calça ou short']]} /> },
    { nome: 'Desenhe os caminhos', frase: 'Cada camisa abre 2 caminhos.', noVideo: 78060,
      esquerda: <Eq>
        <Linha op="camisa 1">2 roupas</Linha>
        <Linha op="camisa 2" atraso={0.5}>2 roupas</Linha>
        <Linha op="camisa 3" atraso={1}>2 roupas</Linha>
        <Linha op="ao todo" atraso={1.5}><Caixa>2 + 2 + 2 = 6</Caixa></Linha>
      </Eq>,
      direita: arvore },
    { nome: 'Por isso multiplica', frase: 'São 3 camisas com 2 opções cada: três vezes o 2 se escreve 3 · 2.', noVideo: 78151,
      esquerda: <Eq>
        <Linha op="três vezes o 2">2 + 2 + 2 = <Novo>3</Novo> · 2</Linha>
        <Linha op="camisas vezes partes de baixo" atraso={0.6}><Caixa>3 · 2 = 6</Caixa></Linha>
      </Eq>,
      direita: arvore },
    { nome: 'E multiplica, ou soma', frase: 'Quando é um OU o outro, os caminhos se juntam.', noVideo: 78360,
      esquerda: <Eq>
        <Linha op="3 camisas E 2 partes de baixo">3 · 2 = 6</Linha>
        <Linha op="2 sapatos OU 3 chinelos: só um" atraso={0.6}><Caixa>2 + 3 = 5</Caixa></Linha>
      </Eq> },
    { nome: 'Uma casa por escolha', frase: 'Pódio com 7 atletas: quem chega em 1º não pode chegar em 2º.', noVideo: 81002,
      esquerda: <Casas casas={[{ nome: '1º lugar', opcoes: 7 }, { nome: '2º lugar', opcoes: 6 }, { nome: '3º lugar', opcoes: 5 }]} />,
      direita: <Eq><Linha op="1º E 2º E 3º" atraso={1.8}><Caixa>7 · 6 · 5 = 210</Caixa></Linha></Eq> },
    { nome: 'Todos em fila', frase: '4 pessoas em fila: a cada lugar ocupado sobra 1 a menos, até sobrar só 1.', noVideo: 79711,
      esquerda: <Casas casas={[{ nome: '1º', opcoes: 4 }, { nome: '2º', opcoes: 3 }, { nome: '3º', opcoes: 2 }, { nome: '4º', opcoes: 1 }]} />,
      direita: <Eq>
        <Linha atraso={2}>4 · 3 · 2 · 1 = 24</Linha>
        <Linha op="o ! desce até 1: fatorial" atraso={2.5}><Caixa>4! = 24</Caixa></Linha>
      </Eq> },
    { nome: 'A ordem importa?', frase: 'No pódio, trocar muda o resultado. Numa dupla, não muda.', noVideo: 86281,
      esquerda: <Definicao linhas={[['pódio: Ana 1ª, Bia 2ª', 'outro se trocar'], ['dupla: Ana e Bia', 'a mesma se trocar']]} /> },
    { nome: 'A dupla veio em dobro', frase: 'Duplas entre A, B, C e D: a conta das casas conta AB e BA.', noVideo: 86551,
      esquerda: <Eq>
        <Linha op="com ordem">4 · 3 = 12</Linha>
        <Linha op="12 ÷ 2: cada dupla veio 2 vezes" atraso={0.8}><Fr cima="12" baixo={<Lj>2</Lj>} /> = <Caixa>6</Caixa></Linha>
      </Eq>,
      direita: duplas },
    { nome: 'O trio veio 6 vezes', frase: 'Trios entre 6 pessoas: o mesmo trio cabe em 6 ordens, então foi contado 6 vezes.', noVideo: 86850,
      esquerda: <Eq>
        <Linha op="com ordem">6 · 5 · 4 = 120</Linha>
        <Linha op="ordens de 3 pessoas" atraso={0.8}>3 · 2 · 1 = <Lj>6</Lj></Linha>
        <Linha op="tira as repetições" atraso={1.6}><Fr cima="120" baixo={<Lj>6</Lj>} /> = <Caixa>20</Caixa></Linha>
      </Eq>,
      direita: <Grupos linhas={[['ABC', 'ACB', 'BAC', 'BCA', 'CAB', 'CBA']]} /> },
    { nome: 'Como a prova escreve', frase: 'Dupla entre 6 é 6 · 5 dividido por 2. A prova escreve a mesma conta usando o ! (fatorial).', noVideo: 85830,
      esquerda: <Eq>
        <Linha op="embaixo: 4! de quem ficou de fora, 2! do grupo"><Fr cima="6!" baixo="4! · 2!" /></Linha>
        <Linha op="6! é 6 · 5 e depois 4 · 3 · 2 · 1, que é 4!" atraso={0.7}><Fr cima={<span>6 · 5 · <Lj>4!</Lj></span>} baixo={<span><Lj>4!</Lj> · 2!</span>} /></Linha>
        <Linha op="24 ÷ 24 = 1: o 4! some de cima e de baixo" atraso={1.4}><Fr cima="6 · 5" baixo="2 · 1" /> = <Caixa>15</Caixa></Linha>
      </Eq> },
    { nome: 'Questão do ENEM 2021', frase: 'Uma fantasia leva 2 tecidos (há 6) e 5 pedras (há 15).',
      esquerda: <Definicao linhas={[['a ordem importa?', 'não: é grupo'], ['grupo de tecidos', '2 entre 6'], ['grupo de pedras', '5 entre 15']]} />,
      direita: <Eq>
        <Linha op="tecidos: 6 − 2 = 4 de fora"><Fr cima="6!" baixo="4! · 2!" /></Linha>
        <Linha op="pedras: 15 − 5 = 10 de fora" atraso={0.8}><Fr cima="15!" baixo="10! · 5!" /></Linha>
      </Eq> },
    { nome: 'Junta com E', frase: 'A fantasia precisa dos tecidos E das pedras: multiplica.',
      esquerda: <Eq>
        <Linha op="alternativa A"><Caixa><Fr cima="6!" baixo="4! · 2!" /> · <Fr cima="15!" baixo="10! · 5!" /></Caixa></Linha>
      </Eq> },
  ],
  prova: {
    inicio: <Linha op="2 pessoas, sem cargo">dupla entre 5</Linha>,
    etapas: [
      { pede: 'Primeiro com ordem: quanto dá?', certa: 0,
        opcoes: ['5 · 4', '5 + 4', '5 · 5'],
        erros: ['', 'É a 1ª pessoa E a 2ª: com E, multiplica.', 'Quem já foi escolhido não volta: sobram 4.'],
        linha: <Linha op="com ordem">5 · 4 = 20</Linha> },
      { pede: 'Ana com Bia é a mesma dupla que Bia com Ana. O que faço com o 20?', certa: 0,
        opcoes: ['Divido por 2', 'Multiplico por 2', 'Deixo como está'],
        erros: ['', 'Aí cada dupla contaria 4 vezes.', 'Assim cada dupla fica contada 2 vezes.'],
        linha: <Linha op="cada dupla veio 2 vezes"><Fr cima="20" baixo="2" /> = <Caixa>10</Caixa></Linha> },
    ],
    provado: 'Provado: são 10 duplas. Se a ordem não importa, divida pelas repetições.',
  },
};
