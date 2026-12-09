# Leva 14 de aulas em blocos: parcelas da máquina de lavar, painel de lâmpadas, exames da clínica,
# empates do campeonato e torra do café. Receita: docs/nivel-acima/padrao-aprovado.md.
# Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-14.py
import json
import math
import re
from pathlib import Path

# funções de desenho e de conta da leva 2, sem regravar as aulas dela
_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])

_eq = eq


def eq(*pecas):
    # sem o span, o valor com subíndice vira pedaços soltos dentro da caixa flexível
    return _eq(*[p if isinstance(p, str) else (f'<span>{p[0]}</span>', p[1]) for p in pecas])


AZUL = '#bcd9f5'
VERDE = '#bfe3b4'
CINZA = '#999999'
VERMELHO = '#c0392b'

QUESTOES = {q['nome']: q for q in json.loads((AQUI / 'lotes' / 'lote-14.json').read_text())}


def celulas(linhas, em_pe):
    """Tabela do enunciado; em_pe=False deita a tabela (colunas viram linhas) para caber na tela."""
    dados = [[c.strip() for c in linha.split('|')] for linha in linhas]
    if not em_pe:
        dados = [list(c) for c in zip(*dados)]
    estilo = 'border:1.5px solid #333;padding:1px 9px'
    corpo = ''.join('<tr>' + ''.join(f'<td style="{estilo}">{c}</td>' for c in linha) + '</tr>' for linha in dados)
    return f'<table style="border-collapse:collapse;margin:6px auto">{corpo}</table>'


def abre(nome, tam=21, em_pe=True, alternativas=None):
    """1º quadro: o enunciado do JSON, palavra por palavra, e as 5 alternativas."""
    q = QUESTOES[nome]
    partes = []
    for bloco in q['enunciado'].split('\n\n'):
        if ' | ' in bloco:
            partes.append(celulas(bloco.split('\n'), em_pe))
        else:
            partes.append(f'<div style="margin-top:6px">{bloco}</div>')
    opcoes = alternativas or [q[letra] for letra in 'ABCDE']
    letras = ' &nbsp; '.join(f'{l}) {v}' for l, v in zip('ABCDE', opcoes))
    return ('a questão', f'<div style="font-size:{tam}px;line-height:1.35">{"".join(partes)}</div>'
                         f'<div style="font-size:{tam + 1}px;margin-top:12px;line-height:1.5">{letras}</div>')


# ================ 1. máquina de lavar ================
def meses(valores, pintado=()):
    partes = [traco(55, 24, 335, 24)]
    for i, (quando, paga) in enumerate(zip(['hoje', '30 dias', '60 dias'], valores)):
        x = 65 + 130 * i
        partes.append(f'<circle cx="{x}" cy="24" r="6" style="fill:#333"/>')
        partes.append(rotulo(x, 13, quando))
        partes.append(quadro(x - 50, 40, 100, 32, cor=AMARELO if i in pintado else None))
        partes.append(rotulo(x, 62, paga))
    return desenho(78, *partes)


maquina_aula = [
    abre('mat-ita-ari-00c', 19),
    ('o desenho', meses(['paga P', 'paga P', 'paga P'], pintado=(0, 1, 2))
     + 'preço à vista: <b>R$ 3 310</b><br>3 pagamentos <b>iguais</b>; chame cada um de <b>P</b><br>'
       'o de hoje é a entrada: sai do preço <b>sem juros</b><br>depois do 3º, a dívida é <b>zero</b><br><br>quer: o valor de <b>P</b>'),
    ('o que são os juros', '<b>10% ao mês</b>: a cada mês, para cada 100 que você deve,<br>passa a dever mais 10'
     + contas(('10%', [('10%', f'{fr(10, 100)} = {fr("10 ÷ 10", "100 ÷ 10")} = {fr(1, 10)}')]))
     + 'então os juros são o que você deve, dividido por 10'
     + contas(('devendo 100', [('juros', f'{fr(100, 10)} = 10 (porque 10 × 10 = 100)'), ('dívida', '100 + 10 = 110')]))),
    ('um exemplo: hoje', 'só para ver o caminho, <b>suponha</b> parcela de <b>1 000</b>'
     + meses(['paga 1 000', '', ''], pintado=(0,))
     + contas(('hoje', [('dívida', '3 310 − 1 000'), ('dívida', '<b>2 310</b>')]))),
    ('o exemplo: 30 dias', 'primeiro entram os juros, depois você paga'
     + contas(('juros', [('juros', f'{fr("2 310", 10)} = 231 (porque 231 × 10 = 2 310)')]),
              ('dívida', [('com juros', '2 310 + 231 = 2 541'), ('depois de pagar', '2 541 − 1 000 = <b>1 541</b>')]))),
    ('o exemplo: 60 dias', 'dividir por 10 faz a vírgula andar 1 casa'
     + contas(('juros', [('juros', f'{fr("1 541", 10)} = 154,1')]),
              ('dívida', [('com juros', '1 541 + 154,1 = 1 695,1'), ('depois de pagar', '1 695,1 − 1 000 = <b>695,1</b>')]))
     + 'sobrou dívida: 1 000 é <b>pouco</b><br>a parcela certa deixa <b>0</b>: faça o mesmo caminho com P'),
    ('os juros numa conta só', 'dívida com juros = a dívida mais 1 décimo dela'
     + contas(('1 décimo', [('1 décimo', f'{fr(1, 10)} = 0,1 (a vírgula anda 1 casa)')]),
              ('para a dívida D', [('com juros', '1 × D + 0,1 × D'), ('com juros', '<b>1,1 × D</b>')]),
              ('teste', [('com D = 100', '100 + 10 = 110 ✓')]))
     + '<b>1,1P</b> quer dizer 1,1 × P'),
    ('com P: até 30 dias', 'a dívida começa no preço, <b>3 310</b><br>no exemplo: 3 310 − 1 000; agora <b>P</b> no lugar do 1 000'
     + contas(('hoje', [('dívida', '3 310 − P')]),
                                  ('30 dias', [('depois de pagar', '1,1 × (3 310 − P) − P')]),
                                  ('1,1 vezes cada um', [('décimo de 3 310', f'{fr("3 310", 10)} = 331'),
                                                         ('1,1 × 3 310', '3 310 + 331 = 3 641'),
                                                         ('depois de pagar', '3 641 − 1,1P − P')]),
                                  ('junta os P', [('1,1P + 1P', '2,1P'), ('depois de pagar', '<b>3 641 − 2,1P</b>')]))),
    ('com P: até 60 dias', contas(('60 dias', [('depois de pagar', '1,1 × (3 641 − 2,1P) − P')]),
                                  ('1,1 vezes cada um', [('décimo de 3 641', f'{fr("3 641", 10)} = 364,1'),
                                                         ('1,1 × 3 641', '3 641 + 364,1 = 4 005,1'),
                                                         ('décimo de 2,1P', f'{fr("2,1P", 10)} = 0,21P'),
                                                         ('1,1 × 2,1P', '2,1P + 0,21P = 2,31P'),
                                                         ('depois de pagar', '4 005,1 − 2,31P − P')]),
                                  ('junta os P', [('2,31P + 1P', '3,31P'), ('depois de pagar', '<b>4 005,1 − 3,31P</b>')]))),
    ('a dívida zera', 'depois do 3º pagamento não se deve nada<br>'
                      'some <b>3,31P</b> nos dois lados, para tirar o menos'
     + contas(('zerar', [('4 005,1 − 3,31P', '0')]),
              ('+ 3,31P', [(f'4 005,1 {risca("− 3,31P")} {risca("+ 3,31P")}', '0 + 3,31P'),
                           ('4 005,1', '<b>3,31P</b>')]))),
    ('o P sozinho', 'divida <b>os dois lados</b> por 3,31'
     + eq((fr('4 005,1', '3,31'), 'lado de cá'), '=', (fr(f'{risca("3,31")} × P', risca('3,31')), 'lado de lá'))
     + 'para sumir a vírgula, × 100 em cima e embaixo'
     + eq(('P', 'a parcela'), '=', (fr('4 005,1 × 100', '3,31 × 100'), 'vírgula anda 2 casas'), '=', (fr('400 510', '331'), 'sem vírgula'))),
    ('a divisão em pedaços', 'quantos 331 cabem em 400 510? tire por partes'
     + contas(('mil vezes', [('331 × 1 000', '331 000'), ('sobra', '400 510 − 331 000 = 69 510')]),
              ('200 vezes', [('331 × 200', '66 200'), ('sobra', '69 510 − 66 200 = 3 310')]),
              ('10 vezes', [('331 × 10', '3 310'), ('sobra', '3 310 − 3 310 = 0')]),
              ('somando', [('P', '1 000 + 200 + 10 = <b>1 210</b>')]))),
    ('a resposta', 'conferindo com parcela de <b>1 210</b>'
     + '<br>juros de cada mês: o décimo da dívida'
     + contas(('hoje', [('dívida', '3 310 − 1 210 = 2 100')]),
              ('30 dias', [('com juros', '2 100 + 210 = 2 310'), ('depois de pagar', '2 310 − 1 210 = 1 100')]),
              ('60 dias', [('com juros', '1 100 + 110 = 1 210'), ('depois de pagar', '1 210 − 1 210 = 0 ✓')]))
     + eq(('P', 'cada parcela'), '=', ('R$ 1 210', 'alternativa A'))),
]
BLOCOS_MAQUINA = [('O que a questão dá', 3), ('Um exemplo', 3), ('A mesma conta com P', 3), ('Zerar a dívida', 3),
                  ('A resposta', 1)]


# ================ 2. painel de lâmpadas ================
def painel(y, acesas, n=12, x0=27, passo=28, r=11):
    return ''.join(
        f'<circle cx="{x0 + passo * i + passo / 2}" cy="{y}" r="{r}" style="fill:{AMARELO if i in acesas else "none"}" '
        'stroke="#333" stroke-width="2.5"/>' for i in range(n))


def vaos(cheios=()):
    """7 apagadas e os 8 vãos (traços) onde uma acesa pode entrar."""
    partes = []
    for v in range(8):
        x = 20 + 49 * v
        if v in cheios:
            partes.append(f'<circle cx="{x}" cy="24" r="10" style="fill:{AMARELO}" stroke="#333" stroke-width="2.5"/>')
        else:
            partes.append(traco(x - 8, 34, x + 8, 34, VERMELHO))
        if v < 7:
            partes.append(f'<circle cx="{x + 24.5}" cy="24" r="10" style="fill:none" stroke="#333" stroke-width="2.5"/>')
    return ''.join(partes)


Q2 = QUESTOES['mat-ita-com-00b']
PAINEL_ALT = [fr(*Q2[letra].split('/')) for letra in 'ABCDE']

painel_aula = [
    abre('mat-ita-com-00b', 21, alternativas=PAINEL_ALT),
    ('o desenho', desenho(110, painel(18, {0, 2, 5, 9, 11}), rotulo(195, 46, 'aprovado: nenhuma acesa encostada em outra'),
                          painel(76, {3, 4, 8}), rotulo(195, 106, 'reprovado: a 4ª e a 5ª estão juntas'))
     + '12 lâmpadas em fila; amarela = acesa<br>acesa ou apagada com a mesma chance (<b>1/2</b>):<br>'
       'nenhum desenho de painel sai mais que outro,<br>então basta <b>contar</b> painéis<br><br>'
       'quer: entre os aprovados, a chance de ter <b>5 acesas</b>'),
    ('a conta que se quer', 'só os <b>aprovados</b> entram na conta'
     + eq(('P', 'a chance pedida'), '=', (fr('N', 'T'), 'os que eu quero, sobre todos os aprovados'))
     + '<b>N</b>: painéis aprovados com 5 acesas<br><b>T</b>: todos os painéis aprovados'),
    ('painéis pequenos', 'escreva <b>1</b> para acesa e <b>0</b> para apagada<br>'
                         '<b>A1</b>, <b>A2</b>: quantos aprovados há com 1 lâmpada, com 2'
     + contas(('1 lâmpada', [('lista', '0, 1'), ('A1', '<b>2</b>')]),
              ('2 lâmpadas', [('lista', f'00, 01, 10, {risca("11")}'), ('A2', '<b>3</b>')]))
     + 'o 11 sai: são 2 acesas juntas'),
    ('olhe a última lâmpada', 'com 3 lâmpadas:'
     + contas(('termina em 0', [('lista', '00<b>0</b>, 01<b>0</b>, 10<b>0</b>')]),
              ('termina em 1', [('lista', '0<b>01</b>, 1<b>01</b>')]))
     + 'termina em 0: antes vem qualquer aprovado de <b>2</b><br>'
       'termina em 1: a vizinha tem que ser 0,<br>e antes dela vem qualquer aprovado de <b>1</b>'
     + contas(('somando', [('A3', 'A2 + A1'), ('A3', '3 + 2 = <b>5</b>')]))),
    ('até 12 lâmpadas', 'vale para qualquer tamanho: some os <b>dois anteriores</b>'
     + contas(('', [('A4', 'A3 + A2 = 5 + 3 = 8'), ('A5', 'A4 + A3 = 8 + 5 = 13'), ('A6', 'A5 + A4 = 13 + 8 = 21'), ('A7', 'A6 + A5 = 21 + 13 = 34'), ('A8', 'A7 + A6 = 34 + 21 = 55'), ('A9', 'A8 + A7 = 55 + 34 = 89'), ('A10', 'A9 + A8 = 89 + 55 = 144'), ('A11', 'A10 + A9 = 144 + 89 = 233'), ('A12', 'A11 + A10 = 233 + 144 = 377'),
                    ('T', '<b>377</b>')]))),
    ('agora o N: 5 acesas', contas(('apagadas', [('apagadas', '12 − 5'), ('apagadas', '<b>7</b>')]))
     + desenho(48, vaos())
     + 'ponha as 7 apagadas em fila<br><b>vão</b> (traço vermelho): lugar onde cabe uma acesa<br>'
       'um antes de cada apagada e um depois da última'
     + contas(('', [('vãos', '7 + 1 = <b>8</b>')]))),
    ('uma acesa por vão', desenho(48, vaos(cheios=(0, 2, 3, 5, 7)))
     + 'em vãos diferentes, sempre há uma apagada<br>entre duas acesas: o painel é aprovado<br><br>'
       'quem escolhe os <b>3 vazios</b> já decidiu os <b>5 cheios</b><br>(são os que sobram: 8 − 3 = 5)<br>'
       'então N = quantos jeitos de escolher 3 entre 8'),
    ('escolher 3 entre 8', 'escolhendo um de cada vez: 8 opções, depois 7, depois 6'
     + contas(('em ordem', [('escolhas', '8 × 7 × 6'), ('escolhas', '56 × 6 = 336 (8 × 7 = 56)')]))
     + 'mas os vãos <b>a, b, c</b> saem em várias ordens:<br>abc, acb, bac, bca, cab, cba'
     + contas(('o mesmo trio', [('ordens', '3 × 2 × 1 = 6')]),
              ('sem repetir', [('N', f'{fr(336, 6)} = <b>56</b>')]),
              ('porque', [('6 × 56', '300 + 36 = 336')]))),
    ('a resposta', eq(('P', 'a chance'), '=', (fr('N', 'T'), 'quero sobre aprovados'))
     + contas(('do bloco 3', [('N', '56')]), ('do bloco 2', [('T', '377')]))
     + eq(('P', 'a chance'), '=', (fr(56, 377), 'alternativa C'))),
]
BLOCOS_PAINEL = [('O que a questão dá', 3), ('Todos os aprovados', 3), ('Com 5 acesas', 3), ('A resposta', 1)]


# ================ 3. clínica ================
def caixinha(x, y, w, texto, cor=None):
    return quadro(x - w / 2, y, w, 28, cor=cor) + rotulo(x, y + 19, texto, 15)


def arvore(raiz, um, dois=None):
    """um = (positivos, negativos) do 1º exame; dois = as 4 pontas do 2º exame."""
    partes = [caixinha(195, 4, 150, raiz), seta(195, 32, 100, 60), seta(195, 32, 290, 60),
              caixinha(100, 62, 110, f'+ {um[0]}'), caixinha(290, 62, 110, f'− {um[1]}'),
              rotulo(25, 52, '1º exame', 14)]
    if dois:
        for x, pai, nome, i in zip([48, 146, 244, 342], [100, 100, 290, 290], ['+ +', '+ −', '− +', '− −'], range(4)):
            partes.append(seta(pai, 90, x, 120))
            partes.append(caixinha(x, 122, 90, f'{nome}: {dois[i]}', AMARELO if i == 0 else None))
        partes.append(rotulo(25, 112, '2º', 14))
    return desenho(156 if dois else 96, *partes)


Q3 = abre('mat-ita-com-00c', 17)

clinica_aula = [
    Q3,
    ('o que o enunciado dá', '<b>10 000</b> pessoas<br>menos de 40: <b>5 000</b>, com <b>5%</b> doentes<br>'
                             '40 ou mais: <b>5 000</b>, com <b>10%</b> doentes<br><br>'
                             'exame em doente: <b>90%</b> dá positivo<br>exame em sadia: <b>10%</b> dá positivo (engano)<br>'
                             '<b>5%</b> quer dizer 5 de cada 100<br>o preço do exame não entra<br><br>'
                             'quer: dos que a regra chama de doentes,<br>quantos de cada 100 são doentes mesmo'),
    ('a regra da clínica', desenho(170, caixinha(195, 4, 160, '1º e 2º exames'), seta(195, 32, 95, 62), seta(195, 32, 295, 62),
                                   caixinha(95, 64, 150, 'iguais'), caixinha(295, 64, 150, 'diferentes'),
                                   seta(95, 92, 95, 122), seta(295, 92, 295, 122),
                                   caixinha(95, 124, 150, 'vale esse', AMARELO), caixinha(295, 124, 150, '3º decide', AMARELO))
     + '<b>acusar</b>: a regra classificar como doente<br>acusa quem tem <b>+ +</b>,<br>'
       'ou resultados diferentes e o <b>3º +</b><br>(<b>+</b> positivo, <b>−</b> negativo)'),
    ('quantos doentes e sadias', contas(
        ('menos de 40', [('doentes', f'{fr("5 × 5 000", 100)} = {fr("25 000", 100)} = 250')]),
        ('40 ou mais', [('doentes', f'{fr("10 × 5 000", 100)} = {fr("50 000", 100)} = 500')]),
        ('ao todo', [('doentes', '250 + 500 = <b>750</b>'), ('sadias', '10 000 − 750 = <b>9 250</b>')]))
     + 'dividir por 100 tira 2 zeros'),
    ('a conta que se quer', eq(('Pq', 'parte que é doente'), '=', (fr('Dc', 'Dc + Sc'), 'doentes acusados sobre todos os acusados'))
     + '<b>Dc</b>: doentes que a regra acusa<br><b>Sc</b>: sadias que a regra acusa (por engano)<br><br>'
       'nem todo doente é acusado:<br>falta ver o que a regra faz com cada um'),
    ('doentes: 1º exame', 'imagine um grupo de <b>1 000 doentes</b><br>(número escolhido para contar sem vírgula)'
     + arvore('1 000 doentes', ('900', '100'))
     + contas(('90% dão +', [('+', f'{fr("90 × 1 000", 100)} = {fr("90 000", 100)} = 900')]),
              ('o resto dá −', [('−', '1 000 − 900 = 100')]))),
    ('doentes: 2º exame', arvore('1 000 doentes', ('900', '100'), ['810', '90', '90', '10'])
     + contas(('dos 900', [('+ +', f'{fr("90 × 900", 100)} = {fr("81 000", 100)} = 810'), ('+ −', '900 − 810 = 90')]),
              ('dos 100', [('− +', f'{fr("90 × 100", 100)} = {fr("9 000", 100)} = 90'), ('− −', '100 − 90 = 10')]))),
    ('doentes: o desempate', contas(
        ('diferentes', [('vão ao 3º', '90 + 90 = 180')]),
        ('3º dá + em 90%', [('3º +', f'{fr("90 × 180", 100)} = {fr("16 200", 100)} = 162')]),
        ('acusados', [('+ + mais 3º +', '810 + 162'), ('acusados', '<b>972</b>')]))
     + 'de cada <b>1 000</b> doentes, a regra acusa <b>972</b>'),
    ('sadias: 1º exame', 'agora <b>1 000 sadias</b>: só <b>10%</b> dão +'
     + arvore('1 000 sadias', ('100', '900'))
     + contas(('10% dão +', [('+', f'{fr("10 × 1 000", 100)} = {fr("10 000", 100)} = 100')]),
              ('o resto dá −', [('−', '1 000 − 100 = 900')]))),
    ('sadias: 2º exame', arvore('1 000 sadias', ('100', '900'), ['10', '90', '90', '810'])
     + contas(('dos 100', [('+ +', f'{fr("10 × 100", 100)} = {fr("1 000", 100)} = 10'), ('+ −', '100 − 10 = 90')]),
              ('dos 900', [('− +', f'{fr("10 × 900", 100)} = {fr("9 000", 100)} = 90'), ('− −', '900 − 90 = 810')]))),
    ('sadias: o desempate', contas(
        ('diferentes', [('vão ao 3º', '90 + 90 = 180')]),
        ('3º dá + em 10%', [('3º +', f'{fr("10 × 180", 100)} = {fr("1 800", 100)} = 18')]),
        ('acusadas', [('+ + mais 3º +', '10 + 18'), ('acusadas', '<b>28</b>')]))
     + 'de cada <b>1 000</b> sadias, a regra acusa <b>28</b>'),
    ('os doentes da clínica', 'de cada 1 000 doentes, 972 acusados (bloco 3)<br>a clínica tem <b>750</b> doentes'
     + contas(('', [('Dc', fr('750 × 972', '1 000')), ('Dc', fr('729 000', '1 000')), ('Dc', '<b>729</b>')]))
     + 'porque 700 × 972 = 680 400 e 50 × 972 = 48 600,<br>que somam 729 000<br>dividir por 1 000 tira 3 zeros'),
    ('as sadias da clínica', 'de cada 1 000 sadias, 28 acusadas (bloco 4)<br>a clínica tem <b>9 250</b> sadias'
     + contas(('', [('Sc', fr('9 250 × 28', '1 000')), ('Sc', fr('259 000', '1 000')), ('Sc', '<b>259</b>')]))
     + 'porque 9 000 × 28 = 252 000 e 250 × 28 = 7 000,<br>que somam 259 000'),
    ('a conta montada', eq(('Pq', 'parte que é doente'), '=', (fr('Dc', 'Dc + Sc'), 'doentes sobre acusados'))
     + eq(('Pq', 'parte que é doente'), '=', (fr('729', '729 + 259'), 'os valores do bloco 5'))
     + eq(('Pq', 'parte que é doente'), '=', (fr(729, 988), '729 + 259 = 988'))),
    ('a resposta', 'quantos de cada <b>100</b>? quantos 988 cabem em 729 × 100 = 72 900<br>'
                   '988 é quase 1 000, e 729 de 1 000 são 72,9 de 100;<br>dividindo por menos dá mais: teste <b>73</b> e <b>74</b>'
     + contas(('', [('988 × 73', '69 160 + 2 964 = 72 124'), ('988 × 74', '72 124 + 988 = 73 112')]))
     + '72 900 fica entre os dois, mais perto do de <b>74</b>; <b>≈</b> quer dizer "mais ou menos"'
     + eq(('Pq', 'parte que é doente'), '≈', ('74%', 'alternativa D'))),
]
BLOCOS_CLINICA = [('O que a questão dá', 3), ('Quem é quem', 2), ('A regra no doente', 3), ('A regra na sadia', 3),
                  ('Os acusados', 2), ('A resposta', 2)]


# ================ 4. campeonato ================
def jogos(textos, cores):
    partes = []
    for i, (t, c) in enumerate(zip(textos, cores)):
        x = 75 + 85 * i
        partes.append(quadro(x, 6, 70, 36, cor=c))
        partes.append(rotulo(x + 35, 30, t, 15))
    return desenho(48, *partes)


Q4 = QUESTOES['mat-ita-com-00d']
CAMPEONATO_ALT = [fr(*Q4[letra].split('/')) for letra in 'ABCDE']

campeonato_aula = [
    abre('mat-ita-com-00d', 17, em_pe=False, alternativas=CAMPEONATO_ALT),
    ('o que o enunciado dá', '<b>8</b> times, cada par joga <b>1 vez</b><br>vitória: <b>3</b> pontos para quem vence<br>'
                             'empate: <b>1</b> ponto para cada um<br><br>sorteiam-se <b>3 jogos</b> diferentes'
     + jogos(['jogo ?', 'jogo ?', 'jogo ?'], [None] * 3)
     + 'já se sabe: <b>pelo menos um</b> é empate<br>quer: a chance de ser <b>exatamente um</b>'),
    ('"sabendo que" corta casos', jogos(['venceu', 'venceu', 'venceu'], [None] * 3)
     + 'sorteio sem empate nenhum: <b>está fora</b>, não conta'
     + jogos(['empate', 'venceu', 'venceu'], [AMARELO, None, None])
     + 'o que se quer: <b>1</b> empate'
     + eq(('P', 'a chance'), '=', (fr('U', 'M'), 'com 1 empate, sobre com pelo menos 1'))
     + '<b>U</b>: sorteios com exatamente um empate<br><b>M</b>: sorteios com pelo menos um empate'),
    ('quantos jogos houve', 'com 3 times (a, b, c): ab, ac, bc = <b>3</b> jogos<br>'
                            'cada time joga 2: 3 × 2 = 6, mas cada jogo<br>foi contado 2 vezes (pelos dois times)'
     + contas(('com 8 times', [('contagem', '8 × 7 = 56'),
                               ('J', f'{fr(56, 2)} = <b>28 jogos</b> (porque 2 × 28 = 56)')]))
     + 'cada um dos 8 times joga contra os outros 7'),
    ('o que o empate tira', contas(('jogo com vencedor', [('pontos', '3 + 0 = 3')]),
                                   ('jogo empatado', [('pontos', '1 + 1 = 2')]))
     + 'cada empate dá <b>1 ponto a menos</b>'
     + contas(('se não houvesse empate', [('total', '28 × 3'), ('total', '60 + 24 = <b>84</b>')]))),
    ('quantos empates', 'some a tabela'
     + contas(('', [('soma', '17 + 15 + 13 + 11 = 56'), ('soma', '56 + 9 + 6 + 4 + 3 = <b>78</b>')]),
              ('faltam', [('E (empates)', '84 − 78 = <b>6</b>')]),
              ('com vencedor', [('V', '28 − 6 = <b>22</b>')]))),
    ('escolher sem ordem', 'um sorteio é um grupo de jogos: a ordem não conta<br><br>'
                           'tirando <b>2</b> jogos um a um, o par a, b sai de 2 jeitos:<br>ab, ba<br>'
     + 'então: conte em ordem e <b>divida por 2</b><br><br>'
     + 'tirando <b>3</b>, o trio a, b, c sai de 3 × 2 × 1 = 6 jeitos:<br>abc, acb, bac, bca, cab, cba<br>'
     + 'então: conte em ordem e <b>divida por 6</b>'),
    ('o U: um empate', jogos(['empate', 'venceu', 'venceu'], [AMARELO, None, None])
     + 'o empate sai dos <b>6</b>: 6 jeitos<br>os outros 2 saem dos <b>22</b> com vencedor'
     + contas(('os 2', [('pares', f'{fr("22 × 21", 2)} = {fr(462, 2)} = 231 (2 × 231 = 462)')]))
     + 'cada um dos 6 empates combina com os 231 pares'
     + contas(('', [('U', '6 × 231'), ('U', '<b>1 386</b>')]))),
    ('T: todos os sorteios', '<b>T</b>: todos os sorteios de 3 entre os 28 jogos'
     + contas(('em ordem', [('28 × 27', '560 + 196 = 756'), ('756 × 26', '15 120 + 4 536 = 19 656')]),
              ('sem ordem', [('T', f'{fr("19 656", 6)} = <b>3 276</b>')]),
              ('porque', [('6 × 3 276', '18 000 + 1 656 = 19 656 ✓')]))),
    ('Z: nenhum empate', '<b>Z</b>: os sorteios com zero empate<br>os 3 jogos saem dos <b>22</b> com vencedor'
     + contas(('em ordem', [('22 × 21', '462'), ('462 × 20', '9 240')]),
              ('sem ordem', [('Z', f'{fr("9 240", 6)} = <b>1 540</b>')]),
              ('porque', [('6 × 1 540', '9 000 + 240 = 9 240 ✓')]))),
    ('o M: pelo menos um', 'pelo menos um = todos, tirando os de nenhum'
     + eq(('M', 'pelo menos 1'), '=', ('T', 'todos'), '−', ('Z', 'nenhum'))
     + eq(('M', 'pelo menos 1'), '=', ('3 276', 'todos'), '−', ('1 540', 'nenhum'))
     + eq(('M', 'pelo menos 1'), '=', ('1 736', 'sorteios'))),
    ('a conta montada', eq(('P', 'a chance'), '=', (fr('U', 'M'), 'um sobre pelo menos um'))
     + eq(('P', 'a chance'), '=', (fr('1 386', '1 736'), 'dos blocos 4 e 5'))
     + 'os dois são pares: dá para dividir por 2'
     + eq(('P', 'a chance'), '=', (fr('1 386 ÷ 2', '1 736 ÷ 2'), 'os dois ÷ 2'), '=', (fr(693, 868), '2 × 693 = 1 386; 2 × 868 = 1 736'))),
    ('a resposta', 'teste outro divisor: 2 não (693 é ímpar)<br>3 não (3 × 289 = 867, sobra 1 do 868)<br>'
                   '5 não (não terminam em 0 ou 5); <b>7 serve</b>'
     + eq(('P', 'a chance'), '=', (fr('693 ÷ 7', '868 ÷ 7'), 'os dois ÷ 7'), '=', (fr(99, 124), 'simplificado'))
     + contas(('porque', [('7 × 99', '693'), ('7 × 124', '868')]))
     + '<b>alternativa E</b>'),
]
BLOCOS_CAMPEONATO = [('O que a questão dá', 3), ('Jogos e empates', 3), ('Como contar', 1),
                     ('Contar os sorteios', 3), ('O M', 1), ('A resposta', 2)]


# ================ 5. café ================
def caminho():
    return desenho(118,
                   caixinha(62, 6, 110, 'tipo 1: x kg', VERDE), caixinha(62, 46, 110, 'tipo 2: resto', AZUL),
                   seta(120, 20, 160, 36), seta(120, 60, 160, 44),
                   caixinha(195, 26, 66, 'torra'), seta(230, 40, 265, 40), caixinha(325, 26, 116, 'pacotes 250 g', AMARELO),
                   seta(195, 56, 195, 82), rotulo(195, 100, 'sai água: o grão fica mais leve', 15))


def fatias():
    partes = [quadro(45 + 60 * i, 6, 60, 36, cor=AMARELO if i < 4 else VERDE) for i in range(5)]
    return desenho(66, *partes, rotulo(165, 60, 'paga os grãos: 80', 15), rotulo(315, 60, 'lucro: 20', 15))


cafe_aula = [
    abre('mat-ita-equ-00a', 16),
    ('o caminho do café', caminho()
     + 'lote: <b>100 kg</b> de grão cru<br>tipo 1: <b>R$ 36</b> o kg, perde <b>20%</b><br>'
       'tipo 2: <b>R$ 24</b> o kg, perde <b>25%</b><br>pacote: <b>R$ 12,50</b><br>'
       'lucro: <b>20% da venda</b>; o frete não entra<br><br>quer: os kg do tipo 1, <b>x</b>'),
    ('quanto vai de cada tipo', 'os dois juntos fecham 100 kg'
     + contas(('se o tipo 1 for 10', [('tipo 2', '100 − 10 = 90')]),
              ('se o tipo 1 for 20', [('tipo 2', '100 − 20 = 80')]),
              ('se o tipo 1 for x', [('tipo 2', '<b>100 − x</b>')]))),
    ('20% da venda', '<b>20%</b> quer dizer 20 de cada 100<br>de cada <b>R$ 100</b> que entram:' + fatias()
     + 'o único custo são os grãos: eles levam os outros <b>80</b>'
     + contas(('', [('80%', f'{fr(80, 100)} = {fr("80 ÷ 10", "100 ÷ 10")} = {fr(8, 10)}'),
                    ('80%', '0,8 (a vírgula anda 1 casa)')]))),
    ('a equação da questão', eq(('G', 'gasto com grãos'), '=', ('0,8', '80%'), '×', ('V', 'dinheiro da venda'))
     + '<b>G</b> e <b>V</b> mudam conforme o <b>x</b><br>agora é escrever cada um usando x'),
    ('o gasto: um caso', 'com <b>10 kg</b> do tipo 1 e <b>90 kg</b> do tipo 2 (exemplo)'
     + contas(('', [('tipo 1', '36 × 10 = 360'), ('tipo 2', '24 × 90 = 2 160'), ('G', '360 + 2 160 = <b>2 520</b>')]))),
    ('o gasto com x', 'a mesma conta: x no lugar do 10, 100 − x no lugar do 90'
     + contas(('', [('G', '36x + 24 × (100 − x)'), ('G', '36x + 2 400 − 24x'), ('G', '<b>2 400 + 12x</b>')]))
     + '<b>36x</b> é 36 × x<br>24 × 100 = 2 400 e 24 × x = 24x<br>36x − 24x = 12x'
     + contas(('teste, x = 10', [('G', '2 400 + 120 = 2 520 ✓')]))),
    ('o que sobra da torra', 'perde 20%: sobram 80 de cada 100, que é <b>0,8</b><br>'
                             'perde 25%: sobram 75 de cada 100, que é <b>0,75</b><br><b>1 centésimo</b>: 1 parte de 100 (0,75 são 75 centésimos)<br><b>K</b>: kg de café torrado'
     + contas(('', [('K', '0,8x + 0,75 × (100 − x)'), ('K', '0,8x + 75 − 0,75x'), ('K', '<b>75 + 0,05x</b>')]))
     + '0,75 × 100 = 75<br>0,8 − 0,75: 80 centésimos − 75 centésimos = 5 centésimos'),
    ('quantos pacotes', '1 kg = 1 000 g'
     + contas(('em 1 kg', [('pacotes', f'{fr("1 000", 250)} = 4 (porque 4 × 250 = 1 000)')]),
              ('no lote', [('P', '4 × K'), ('P', '4 × (75 + 0,05x)'), ('P', '<b>300 + 0,2x</b>')]))
     + '<b>P</b>: número de pacotes<br>4 × 75 = 300<br>4 × 5 centésimos = 20 centésimos = 0,2'),
    ('o dinheiro da venda', 'cada pacote rende R$ 12,50'
     + contas(('', [('V', '12,5 × P'), ('V', '12,5 × (300 + 0,2x)'), ('V', '<b>3 750 + 2,5x</b>')]),
              ('12,5 × 300', [('12 × 300', '3 600'), ('0,5 × 300', '150 (metade de 300)'), ('soma', '3 750')]),
              ('12,5 × 0,2', [('sem vírgula', '125 × 2 = 250'), ('casas', '1 + 1 = 2'), ('12,5 × 0,2', '2,50 = 2,5')]))),
    ('montar', eq(('G', 'gasto'), '=', ('0,8', '80%'), '×', ('V', 'venda'))
     + contas(('com x', [('2 400 + 12x', '0,8 × (3 750 + 2,5x)')]),
              ('0,8 × 3 750', [('8 × 3 750', '30 000; com 1 casa, 3 000')]),
              ('0,8 × 2,5', [('8 × 25', '200; com 2 casas, 2')]),
              ('fica', [('2 400 + 12x', '<b>3 000 + 2x</b>')]))),
    ('o x sozinho', contas(
        ('', [('2 400 + 12x', '3 000 + 2x')]),
        ('− 2x nos dois lados', [(f'2 400 + 12x − 2x', f'3 000 + {risca("2x")} − {risca("2x")}'), ('2 400 + 10x', '3 000')]),
        ('− 2 400 nos dois lados', [(f'{risca("2 400")} + 10x − {risca("2 400")}', '3 000 − 2 400'), ('10x', '600')]),
        ('÷ 10 nos dois lados', [(fr(f'{risca(10)}x', risca(10)), fr(600, 10)), ('x', '<b>60</b> (porque 10 × 60 = 600)')]))),
    ('conferindo', 'com <b>x = 60</b>, o tipo 2 é 100 − 60 = 40'
     + contas(('gasto', [('G', '2 400 + 12 × 60 = 2 400 + 720 = 3 120')]),
              ('torrado', [('K', '0,8 × 60 + 0,75 × 40'), ('K', '48 + 30 = 78 kg')]),
              ('pacotes', [('P', '4 × 78 = 312')]),
              ('venda', [('V', '12,5 × 312'), ('V', '3 744 + 156 = 3 900 (12 vezes, mais metade)')]))
     + '8 × 60 = 480, com 1 casa: 48 &nbsp; 75 × 40 = 3 000, com 2 casas: 30'),
    ('a resposta', 'o lucro dá mesmo 20% da venda?'
     + contas(('sobrou', [('lucro', '3 900 − 3 120 = 780')]),
              ('20% da venda', [('20% de V', f'{fr("20 × 3 900", 100)} = {fr("78 000", 100)} = 780 ✓')]))
     + eq(('x', 'kg do tipo 1'), '=', ('60 kg', 'alternativa D'))),
]
BLOCOS_CAFE = [('O que a questão dá', 3), ('Lucro sobre a venda', 2), ('O gasto', 2), ('A venda', 3),
               ('Achar o x', 2), ('A resposta', 2)]

AULAS = [
    ('mat-ita-ari-00c', 'Amostra no papel: as parcelas iguais', maquina_aula, BLOCOS_MAQUINA),
    ('mat-ita-com-00b', 'Amostra no papel: o painel de lâmpadas', painel_aula, BLOCOS_PAINEL),
    ('mat-ita-com-00c', 'Amostra no papel: os exames da clínica', clinica_aula, BLOCOS_CLINICA),
    ('mat-ita-com-00d', 'Amostra no papel: os empates do campeonato', campeonato_aula, BLOCOS_CAMPEONATO),
    ('mat-ita-equ-00a', 'Amostra no papel: a torra do café', cafe_aula, BLOCOS_CAFE),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
