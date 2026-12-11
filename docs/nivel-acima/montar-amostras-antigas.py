import re
# Refaz em arquivo as aulas do álcool e do lago, aprovadas em 04/12/2026 só como artefato
# (9sjAmt9U8tM8zqb4cFreSw e XXoeR65FHK4oB9b5rbuRS4). Texto igual ao aprovado, sem a última tela
# de alternativas (não batiam com as do banco); a tela da resposta diz a letra.
# Uso: python3 docs/nivel-acima/montar-amostras-antigas.py
from pathlib import Path

AQUI = Path(__file__).parent
CABECA = (AQUI / 'amostra-roldana.html').read_text().split('<body>')[0]


def fr(a, b):
    return f'<span class="fr"><i>{a}</i><i>{b}</i></span>'


def eq(*pecas):
    """Peça (valor, legenda) ou operador (texto)."""
    corpo = ''.join(
        f'<span class="op">{p}</span>' if isinstance(p, str)
        else f'<span class="t"><b>{p[0]}</b><small>{p[1]}</small></span>'
        for p in pecas)
    return f'<div class="eq">{corpo}</div>'


def risca(x):
    return f'<span class="corta">{x}</span>'


def quadro(x, y, w, h=None, cor=None, tracejado=False):
    estilo = f' style="fill:{cor}"' if cor else ''
    classe = ' class="s"' if tracejado else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h or w}"{estilo}{classe}/>'


def txt(x, y, s):
    return f'<text x="{x}" y="{y}">{s}</text>'


def svg(caixa, *partes, estilo=''):
    atributo = f' style="{estilo}"' if estilo else ''
    return f'<svg viewBox="{caixa}"{atributo}>{"".join(partes)}</svg>'


# Regra 62 (Pablo, 11/12/2026): no máximo 4 linhas de conta por quadro; mais que isso divide em dois, repetindo a
# última linha do quadro anterior no começo do seguinte. Mesmas peças que o conferir-amostra.cjs conta (.eq e linhas de tabela .ct).
MAX_LINHAS = 4
_PECA = re.compile(r'<div class="eq">.*?</div>|<table class="ct">.*?</table>', re.S)


def _pecas(conteudo):
    """Lista de ('t', html) texto solto e ('u', html, peso) linha(s) de conta; tabela .ct vira uma peça por <tbody>."""
    saida, pos = [], 0
    for m in _PECA.finditer(conteudo):
        if m.start() > pos:
            saida.append(('t', conteudo[pos:m.start()]))
        h = m.group(0)
        if h.startswith('<table'):
            for g in re.findall(r'<tbody>.*?</tbody>', h, re.S):
                saida.append(('u', f'<table class="ct">{g}</table>', g.count('<tr>')))
        else:
            saida.append(('u', h, 1))
        pos = m.end()
    if pos < len(conteudo):
        saida.append(('t', conteudo[pos:]))
    return saida


def dividir_quadro(titulo, conteudo):
    pecas = _pecas(conteudo)
    if sum(p[2] for p in pecas if p[0] == 'u') <= MAX_LINHAS:
        return [(titulo, conteudo)]
    quadros, atual, peso, texto, ultima = [], [], 0, '', None
    for p in pecas:
        if p[0] == 't':
            texto += p[1]
            continue
        _, html, w = p
        if atual and peso + w > MAX_LINHAS:
            quadros.append(''.join(atual))
            atual, peso = [], 0
            if ultima and ultima[2] + w <= MAX_LINHAS:
                atual, peso = [ultima[1]], ultima[2]
        atual.append(texto + html)
        peso, texto, ultima = peso + w, '', p
    atual.append(texto)
    quadros.append(''.join(atual))
    return [(titulo if i == 0 else f'{titulo} (continua)', q) for i, q in enumerate(quadros)]


def dividir_carregados(quadros, blocos):
    novos, novos_blocos, i = [], [], 0
    for nome, n in blocos:
        parte = [d for h, c in quadros[i:i + n] for d in dividir_quadro(h, c)]
        i += n
        for k in range(0, len(parte), 3):
            novos_blocos.append((nome if k == 0 else f'{nome} · continua', min(3, len(parte) - k)))
        novos += parte
    return novos, novos_blocos


def pagina(titulo, quadros, blocos):
    assert sum(n for _, n in blocos) == len(quadros), titulo
    quadros, blocos = dividir_carregados(quadros, blocos)
    secoes = '\n'.join(f'<section><h2>{h}</h2><div class="q">{c}</div></section>' for h, c in quadros)
    nomes = ','.join(f'["{nome}",{n}]' for nome, n in blocos)
    roteiro = f'''<script>
const s=[...document.querySelectorAll('section')];
const B=[{nomes}];
const q=[];B.forEach(([nome,t],b)=>{{for(let k=0;k<t;k++)q.push({{b,k,t,nome}})}});
let i=0;
B.forEach((x,b)=>{{const e=document.createElement('button');e.textContent=b+1;e.title=x[0];e.onclick=()=>{{i=q.findIndex(y=>y.b===b);m()}};blocos.append(e)}});
function m(){{const c=q[i];s.forEach((e,k)=>e.classList.toggle('on',k===i));
titulo.textContent='Bloco '+(c.b+1)+' de '+B.length+' · '+c.nome;
[...blocos.children].forEach((e,b)=>e.classList.toggle('aqui',b===c.b));
n.textContent='quadro '+(c.k+1)+' de '+c.t;a.disabled=!i;z.disabled=i===s.length-1}}
a.onclick=()=>{{i--;m()}};z.onclick=()=>{{i++;m()}};m()
</script>'''
    cabeca = CABECA.replace('Amostra no papel: blocos na roldana', titulo)
    return (f'{cabeca}<body>\n<div id="blocos"></div><div id="titulo"></div>\n{secoes}\n'
            f'<nav><button id="a">Voltar</button><span id="n"></span><button id="z">Próximo</button></nav>\n{roteiro}</body></html>\n')


# ---------------- álcool ----------------
AL, AG, TQ = ('AL', 'álcool'), ('AG', 'água'), ('TQ', 'tanque')
SAI = ('SAI', 'álcool que sai')
FICA = ('FICA', 'álcool que fica')
TINHA = ('AL', 'álcool que tinha')
SAIU = ('SAI', 'álcool que saiu')
POT = f'({fr(3, 4)})<sup>N</sup>'
LIM = ('4', 'FIM, ou menos')

alcool = [
    ('a questão', ''),
    ('o que o enunciado dá', 'tanque: <b>40 L</b><br>álcool no começo: <b>80%</b> do tanque<br>o resto é água<br>cada operação: sai <b>10 L</b> da mistura, entra <b>10 L</b> de água<br>parar: álcool com <b>10% ou menos</b><br>quer: <b>quantas operações?</b>'),
    ('a equação do tanque', eq(AL, '+', AG, '=', TQ)),
    ('quanto é AL?', '80% = 80 de cada 100' + eq(AL, '=', (fr(80, 100), '80%'), '×', ('40', 'TQ')) + eq(AL, '=', (fr(3200, 100), '80 × 40')) + eq(AL, '=', ('32 L', 'litros'))),
    ('quanto é AG?', eq(AL, '+', AG, '=', TQ) + eq(('32', 'AL'), '+', AG, '=', ('40', 'TQ')) + eq(AG, '=', ('40', 'TQ'), '−', ('32', 'AL'), '=', ('8 L', 'litros'))),
    ('quanto do tanque sai?', 'saem 10 L dos 40 L' + eq((fr(10, 40), 'sai ÷ tanque'), '=', (fr('10 ÷ 10', '40 ÷ 10'), 'os dois ÷ 10'), '=', (fr(1, 4), '1 de 4 partes')) + 'bem mexido: sai 1 de 4 partes do álcool também'),
    ('álcool que sai (SAI)', eq(SAI, '=', (fr('AL', 4), '1 de 4 partes')) + eq(SAI, '=', (fr(32, 4), 'AL ÷ 4'), '=', ('8 L', 'litros'))),
    ('o álcool que fica', eq(FICA, '=', TINHA, '−', SAIU)),
    ('com os números', eq(FICA, '=', TINHA, '−', SAIU) + eq(FICA, '=', ('32', 'AL'), '−', ('8', 'SAI')) + eq(FICA, '=', ('24 L', 'litros'))),
    ('entram 10 L de água: o tanque enche', eq(('FICA', 'álcool'), '+', AG, '=', TQ) + eq(('24', 'FICA'), '+', AG, '=', ('40', 'TQ')) + eq(AG, '=', ('40', 'TQ'), '−', ('24', 'FICA'), '=', ('16 L', 'litros'))),
    ('de onde vem o 3 sobre 4', svg('0 0 390 90', quadro(10, 10, 72, 70), txt(46, 50, 'fica'), quadro(105, 10, 72, 70), txt(141, 50, 'fica'), quadro(200, 10, 72, 70), txt(236, 50, 'fica'), quadro(295, 10, 72, 70, tracejado=True), txt(331, 50, 'SAI')) + 'no bloco 3: sai 1 de 4 partes' + eq((fr(4, 4), 'tanque todo'), '−', (fr(1, 4), 'o que sai'), '=', (fr(3, 4), 'o que fica'))),
    ('o mesmo, com o álcool', eq((fr(32, 4), '1 parte'), '=', ('8 L', 'de álcool')) + eq(('8', '1 parte'), '×', ('3', 'partes que ficam'), '=', ('24 L', 'o mesmo do bloco 4'))),
    ('juntando numa conta', eq(FICA, '=', TINHA, '×', (fr(3, 4), 'divide em 4, pega 3')) + eq(('24', 'FICA'), '=', ('32', 'AL'), '×', (fr(3, 4), '3 de 4'))),
    ('várias operações numa conta só', eq(('FIM', 'álcool no fim'), '=', ('AL', 'álcool no começo'), '×', (POT, 'N = nº de operações')) + f'o N pequeno em cima conta <b>quantas vezes</b> multiplica<br>2 operações: ({fr(3, 4)})<sup>2</sup> = {fr(3, 4)} × {fr(3, 4)}<br>lê-se "três quartos elevado a 2"'),
    ('onde quero chegar', eq(('FIM', 'álcool no fim'), '=', ('10%', 'o limite'), '×', ('40', 'TQ')) + eq(('FIM', 'álcool no fim'), '=', ('4 L', 'ou menos')) + eq(('32', 'AL'), '×', (POT, 'PARTE'), '≤', LIM)),
    ('a equação do bloco 6, na ordem', eq(('AL', 'álcool no começo'), '×', ('PARTE', 'pedaço que sobra'), '≤', ('FIM', 'álcool no fim')) + eq(('32', 'AL'), '×', (POT, 'PARTE'), '≤', LIM) + '≤ é "menor ou igual"'),
    ('quero o N: o 32 está sobrando', eq(('32', 'AL'), '×', (POT, 'PARTE'), '≤', LIM) + eq((fr(f'{risca(32)} × {POT}', risca(32)), 'divido por 32'), '≤', (fr(4, 32), 'divido por 32')) + f'{risca(32)} dividido por {risca(32)} dá 1: some'),
    ('o que sobrou', eq((fr(4, 32), 'o de antes'), '=', (fr('4 ÷ 4', '32 ÷ 4'), 'os dois ÷ 4'), '=', (fr(1, 8), 'simplificado')) + eq((POT, 'PARTE'), '≤', (fr(1, 8), 'o mesmo que 4 sobre 32'))),
    ('a conta montada: é a resposta', eq((POT, 'ficam 3 de 4, N vezes'), '≤', (fr(1, 8), '4 L dos 32 L')) + 'N = número de operações<br>achar o número é trabalho de calculadora: dá <b>N = 8</b> (alternativa E)'),
]
BLOCOS_ALCOOL = [('O que a questão dá', 3), ('Álcool e água no começo', 2), ('O que sai', 2), ('O que fica', 3),
                 ('De onde vem o 3 sobre 4', 3), ('A conta direta', 2), ('Deixar o 3 sobre 4 sozinho', 3), ('A resposta', 1)]

# ---------------- lago ----------------
AREA = ('ÁREA', 'área de verdade')
LAGO = ('ÁREA', 'o lago inteiro')
MAPA = ('MAPA', 'quadradinhos no mapa')
LADO_KM = fr('50 000', '100 000')
CORTE = fr('50 000 ÷ 50 000', '100 000 ÷ 50 000')
AO2 = f'({LADO_KM})<sup>2</sup>'
FORMA = [(1, 0), (2, 0), (3, 0), (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (1, 2), (2, 2), (3, 2), (4, 2)]


def lago_em(x0, y0, pintado=None):
    return ''.join(quadro(x0 + 30 * c, y0 + 30 * l, 30, cor='#f2d675' if (c, l) == pintado else None) for c, l in FORMA)


lago = [
    ('a questão', ''),
    ('o enunciado', 'mapa com escala <b>1 : 50 000</b><br>no mapa, o lago tem <b>12 cm²</b><br>quer: a <b>área de verdade</b> do lago, em <b>km²</b>'),
    ('o que é 1 cm²', svg('0 0 300 150', quadro(95, 8, 110), txt(150, 68, '1 cm²'), txt(150, 138, '1 cm'), txt(55, 68, '1 cm'), estilo='max-width:300px') + '1 cm² é um quadradinho com <b>1 cm de cada lado</b><br>o lago ocupa 12 deles no mapa'),
    ('o lago no mapa', svg('0 0 390 110', lago_em(120, 8), estilo='max-width:390px') + 'o lago <b>não é um quadrado</b><br>são <b>12 quadradinhos</b> de 1 cm²<br>descubro quanto vale <b>1</b> no chão e junto os 12'),
    ('cada quadradinho vale um pedaço do chão', eq(AREA, '=', MAPA, '×', ('QUA', '1 quadradinho no chão'))),
    ('com o número do enunciado', eq(AREA, '=', MAPA, '×', ('QUA', '1 quadradinho no chão')) + eq(('ÁREA', 'quero'), '=', ('12', 'MAPA'), '×', ('QUA', 'falta achar'))),
    ('para achar QUA, preciso do lado dele', eq(AREA, '=', ('12', 'MAPA'), '×', ('QUA', 'falta achar')) + svg('0 0 390 140', quadro(30, 45, 40), txt(50, 105, '1 cm'), txt(50, 125, 'no mapa'), txt(120, 70, 'vira'), quadro(170, 5, 100), txt(220, 125, '50 000 cm no chão')) + 'a escala <b>1 : 50 000</b> diz isso'),
    ('o lado vem da escala', eq(('LADO do quadradinho', 'no chão'), '=', ('50 000 cm', 'a escala dá')) + 'não preciso calcular: o enunciado já diz<br>cada <b>1 cm</b> do mapa é <b>50 000 cm</b> no chão<br>a área pedida é em <b>km²</b>: o lado tem que ir para <b>km</b>'),
    ('de cm para km', '1 m = 100 cm<br>1 km = 1 000 m' + eq(('1 km', 'no chão'), '=', ('1 000 × 100', '1 000 metros de 100 cm'), '=', ('100 000 cm', 'centímetros'))),
    ('1 km cortado em dois', svg('0 0 390 125', quadro(20, 8, 350, 32), txt(195, 30, '1 km = 100 000 cm'), quadro(20, 58, 175, 32), txt(107, 80, '50 000 cm'), quadro(195, 58, 175, 32, tracejado=True), txt(282, 80, '50 000 cm'), txt(107, 115, 'este é o LADO'), txt(282, 115, 'a outra metade')) + eq(('50 000', 'um pedaço'), '+', ('50 000', 'outro'), '=', ('100 000', '1 km inteiro')) + 'a escala deu só 50 000: <b>1 de 2 pedaços</b> do km'),
    ('o lado, em km', eq(('LADO do quadradinho', 'em km'), '=', (LADO_KM, 'o lado ÷ 1 km')) + eq((LADO_KM, 'LADO, em km'), '=', (CORTE, 'os dois ÷ 50 000'), '=', (fr(1, 2), 'meio km')) + '50 000 cabe <b>1 vez</b> em cima e <b>2 vezes</b> embaixo: meio km'),
    ('quem é quadrado aqui', svg('0 0 390 150', lago_em(20, 20, pintado=(4, 1)), txt(97, 135, 'o lago: 12 pedaços'), '<line x1="175" y1="65" x2="250" y2="65" stroke="#333" stroke-width="2"/>', quadro(255, 20, 95, cor='#f2d675'), txt(302, 72, 'QUA'), txt(302, 135, 'só 1 pedaço')) + 'o lago <b>não</b> é quadrado: <b>cada pedaço</b> é quadrado<br>então "lado vezes lado" vale <b>só para 1 pedaço</b>'),
    ('a equação do quadradinho', eq(('QUA', 'área no chão'), '=', ('LADO', 'do quadradinho'), '×', ('LADO', 'do quadradinho')) + eq(('QUA', 'área no chão'), '=', (LADO_KM, 'LADO'), '×', (LADO_KM, 'LADO'))),
    ('o jeito curto de escrever', eq(('QUA', 'área no chão'), '=', (LADO_KM, 'LADO'), '×', (LADO_KM, 'LADO')) + eq(('QUA', 'área no chão'), '=', (AO2, 'lê-se "ao quadrado"')) + 'o 2 pequeno: aquele número <b>vezes ele mesmo</b>'),
    ('juntando', eq(LAGO, '=', ('12', 'quantos pedaços'), '×', ('QUA', '1 pedaço')) + eq(LAGO, '=', ('12', 'quantos pedaços'), '×', (AO2, '1 pedaço (QUA)')) + 'o "ao quadrado" é só do pedaço; o 12 junta o lago'),
    ('simplificando o lado', eq((LADO_KM, 'lado em km'), '=', (CORTE, 'os dois ÷ 50 000'), '=', (fr(1, 2), 'meio km')) + eq(LAGO, '=', ('12', 'pedaços'), '×', (f'({fr(1, 2)})<sup>2</sup>', 'meio km, do bloco 4'))),
    ('meio ao quadrado', svg('0 0 390 125', quadro(140, 8, 55, cor='#f2d675'), quadro(195, 8, 55), quadro(140, 63, 55), quadro(195, 63, 55), txt(95, 40, 'meio km'), txt(320, 70, '1 km² cortado em 4')) + eq((f'({fr(1, 2)})<sup>2</sup>', 'o pedaço amarelo'), '=', (f'{fr(1, 2)} × {fr(1, 2)}', 'meio vezes meio'), '=', (fr(1, 4), '1 de 4'))),
    ('a conta até o fim', eq(LAGO, '=', ('12', 'pedaços'), '×', (fr(1, 4), '1 pedaço')) + eq(LAGO, '=', (fr(12, 4), '12 vezes 1 sobre 4'), '=', ('3 km²', 'alternativa B'))),
]
BLOCOS_LAGO = [('O que a questão dá', 3), ('A equação', 3), ('O lado vem da escala', 2), ('O lado em km', 3),
               ('O quadradinho no chão', 3), ('Juntar e simplificar', 2), ('A conta', 2)]

(AQUI / 'amostra-alcool.html').write_text(pagina('Amostra no papel: a aula do álcool', alcool, BLOCOS_ALCOOL))
(AQUI / 'amostra-lago.html').write_text(pagina('Amostra no papel: o lago no mapa', lago, BLOCOS_LAGO))
print(len(alcool), len(lago))
