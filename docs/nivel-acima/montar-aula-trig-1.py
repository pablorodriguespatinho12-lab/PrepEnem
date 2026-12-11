# Aula-modelo de Trigonometria 1: Arcos e Ângulos (medida de ângulo, grau e radiano).
# Jeito do cartão docs/universo-narrado/guia-visual/BVS0Rs2nCiY/tri-01-arcos-e-angulos.md, com unidade e números próprios.
# Situação de exemplo inventada (não é prova real). Papel parado, sem animação.
# Uso: python3 docs/nivel-acima/montar-aula-trig-1.py
import math
import re
from pathlib import Path

# funções de desenho e de conta da leva 2, sem regravar as aulas dela
_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])

ROXO = '#c9b3ec'      # a unidade (palmo, raio quando é a unidade)
VERDE = '#bfe3bf'     # o arco medido
VERM = '#c0392b'      # a fórmula
LILAS = '#6a3fa8'
MATO = '#2e7d32'


def ponto(cx, cy, r, g):
    a = math.radians(g)
    return round(cx + r * math.cos(a), 1), round(cy - r * math.sin(a), 1)


def circulo(cx, cy, r):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#333" stroke-width="2.5"/>'


def setor(cx, cy, r, a0, a1, cor):
    (x0, y0), (x1, y1) = ponto(cx, cy, r, a0), ponto(cx, cy, r, a1)
    grande = 1 if a1 - a0 > 180 else 0
    return (f'<path d="M{cx} {cy} L{x0} {y0} A{r} {r} 0 {grande} 0 {x1} {y1} Z" '
            f'fill="{cor}" fill-opacity="0.75" stroke="none"/>')


def arco(cx, cy, r, a0, a1, cor, w=6):
    (x0, y0), (x1, y1) = ponto(cx, cy, r, a0), ponto(cx, cy, r, a1)
    return f'<path d="M{x0} {y0} A{r} {r} 0 0 0 {x1} {y1}" fill="none" stroke="{cor}" stroke-width="{w}"/>'


def raio_(cx, cy, r, g, cor='#333', w=2.5):
    x, y = ponto(cx, cy, r, g)
    return traco(cx, cy, x, y, cor, w)


def rot_polar(cx, cy, r, g, s, tam=17):
    x, y = ponto(cx, cy, r, g)
    return rotulo(x, round(y + tam * 0.3, 1), s, tam)


def grande(t):
    return f'<div style="font-size:28px;margin:12px 0">{t}</div>'


def pequeno(t):
    return f'<div style="font-size:19px;color:#666;margin-top:8px">{t}</div>'


def caixa(t, amarela=False):
    fundo = '#fbe9a0' if amarela else '#fffdf6'
    borda = '#333' if amarela else VERM
    return (f'<div style="display:inline-block;font-size:30px;padding:8px 22px;margin:12px 0;'
            f'border:3px solid {borda};background:{fundo};border-radius:10px 6px 11px 7px">{t}</div>')


def pal(t):
    return f'<b style="color:{LILAS}">{t}</b>'


def arc(t):
    return f'<b style="color:{MATO}">{t}</b>'


def duas_colunas(cab, linhas):
    """Regra de três em duas colunas: cabeçalho e linhas (esq, dir)."""
    corpo = ''.join(f'<tr><td style="padding:0 26px;text-align:right">{a}</td>'
                    f'<td style="padding:0 26px;text-align:left">{b}</td></tr>' for a, b in linhas)
    return (f'<table class="dc" style="margin:8px auto;border-collapse:collapse;font-size:27px"><tr>'
            f'<th style="font-weight:400;font-size:19px;color:#666;padding:2px 26px;border-bottom:2px solid #333">{cab[0]}</th>'
            f'<th style="font-weight:400;font-size:19px;color:#666;padding:2px 26px;border-bottom:2px solid #333">{cab[1]}</th></tr>'
            f'{corpo}</table>')


# ---------- desenhos ----------
RODA = desenho(
    200, circulo(160, 100, 78), setor(160, 100, 78, 0, 60, VERDE),
    raio_(160, 100, 78, 0), raio_(160, 100, 78, 60), arco(160, 100, 78, 0, 60, '#2e7d32', 7),
    rot_polar(160, 100, 40, 30, 'θ ?', 19), rotulo(185, 126, 'RAIO 15 m', 16),
    rotulo(304, 44, 'ARCO 5π m', 17), rotulo(160, 192, 'centro da roda', 15), largura=400)

PALMO = desenho(
    190, circulo(195, 100, 70), setor(195, 100, 70, 0, 30, ROXO),
    raio_(195, 100, 70, 0), raio_(195, 100, 70, 30), arco(195, 100, 70, 0, 30, LILAS, 7),
    rotulo(305, 38, '1 palmo', 17), largura=400)

TRES_PALMOS = desenho(
    200, circulo(160, 100, 70), setor(160, 100, 70, 0, 30, ROXO), setor(160, 100, 70, 30, 90, VERDE),
    *[raio_(160, 100, 70, g) for g in (0, 30, 60, 90)], arco(160, 100, 70, 0, 90, '#2e7d32', 7),
    rot_polar(160, 100, 91, 15, '1', 18), rot_polar(160, 100, 91, 45, '2', 18), rot_polar(160, 100, 91, 75, '3', 18),
    rotulo(300, 60, 'AB: 3 palmos', 17), largura=400)

CENTRO_IGUAL = desenho(
    180, circulo(130, 92, 38), circulo(130, 92, 84),
    setor(130, 92, 38, 0, 30, ROXO), setor(130, 92, 84, 0, 30, ROXO),
    setor(130, 92, 38, 30, 90, VERDE), setor(130, 92, 84, 30, 90, VERDE),
    *[raio_(130, 92, 84, g) for g in (0, 30, 90)],
    arco(130, 92, 38, 0, 90, '#2e7d32', 6), arco(130, 92, 84, 0, 90, '#2e7d32', 6),
    rotulo(290, 70, 'mesmo centro', 17), rotulo(290, 92, 'mesmo ângulo', 17), largura=400)

VOLTA = desenho(
    180, circulo(195, 90, 70),
    *[raio_(195, 90, 70, g) if False else traco(*ponto(195, 90, 62, g), *ponto(195, 90, 70, g), w=2) for g in range(0, 360, 15)],
    rotulo(195, 95, '1 volta', 20), largura=330)


def mini(g, cor):
    """Círculo pequeno com a fatia de g graus, desenhado em 100 x 100."""
    return (circulo(50, 50, 36) + setor(50, 50, 36, 0, g, cor) + raio_(50, 50, 36, 0) + raio_(50, 50, 36, g)
            + arco(50, 50, 36, 0, g, '#2e7d32', 5))


FATIAS = desenho(
    105, f'<g transform="translate(55 0)">{mini(90, VERDE)}</g>', f'<g transform="translate(235 0)">{mini(60, VERDE)}</g>',
    largura=400)

UM_RAD = desenho(
    190, circulo(150, 95, 66), setor(150, 95, 66, 0, 57.3, ROXO),
    raio_(150, 95, 66, 0, LILAS, 4), raio_(150, 95, 66, 57.3), arco(150, 95, 66, 0, 57.3, LILAS, 7),
    rotulo(172, 118, 'RAIO', 17), rotulo(300, 40, 'ARCO = RAIO', 17), rot_polar(150, 95, 32, 29, 'θ', 19),
    rotulo(150, 184, '1 radiano', 17), largura=400)

MEIA = desenho(
    118, '<path d="M125 85 A70 70 0 0 1 265 85" fill="none" stroke="#2e7d32" stroke-width="7"/>',
    traco(125, 85, 265, 85), rotulo(195, 108, 'meia volta', 16), largura=400)


def lin(*partes):
    return f'<div class="ln" style="font-size:25px;margin:4px 0">{" ".join(partes)}</div>'


ALT_FR = [fr('π', 6), fr(3, 'π'), fr('π', 3), '75π', '20π']

aula = [
    questao('<span style="font-size:15px;color:#666">situação de exemplo, não é prova real</span><br>'
            'Uma roda-gigante tem raio de 15 m. Uma cabine anda pela borda e percorre um arco de 5π m. '
            'Quanto mede, em radianos, o ângulo que esse arco abre no centro da roda?', ALT_FR),
    ('o desenho', RODA + 'ARCO: o pedaço da borda que a cabine andou<br>RAIO: do centro até a borda'
     + pequeno('π é o número 3,14...; 5π quer dizer 5 vezes π<br>θ (teta) é a letra do ângulo: o θ ? do desenho é o que a questão quer')),
    ('uma medida inventada', PALMO + 'medir ângulo é contar quantas vezes uma abertura de referência cabe<br>'
     'vou inventar uma: o ' + pal('palmo da roda') + ', a abertura roxa<br>nesta roda, ela corta um arco de 9 cm'),
    ('contar os palmos', TRES_PALMOS + 'quantos ' + pal('palmos') + ' cabem na abertura ' + arc('AB') + '?<br>1, 2, 3: <b>3 palmos</b>'),
    ('contar vira conta', 'a fita mede o arco ' + arc('AB') + ': 27 cm; nesta roda o palmo corta 9 cm<br>'
     'a barra da fração é a divisão: 27 sobre 9 é 27 ÷ 9'
     + lin('θ', '=', fr('ARCO AB', 'PALMO'), '=', fr('27 cm', '9 cm'), '=', '<b>3</b> palmos')
     + 'em 27 sobre 9: 9 vezes quanto dá 27? 9 × 3 = 27: <b>3</b>'),
    ('o círculo muda, o ângulo não', CENTRO_IGUAL
     + 'o palmo é a mesma abertura: corta 2 cm no círculo de dentro e 4 cm no de fora'
     + lin('dentro:', fr('6 cm', '2 cm'), '= 3', '&nbsp;&nbsp; fora:', fr('12 cm', '4 cm'), '= 3')
     + 'arcos de 6 e 12 cm mudam; os <b>3 palmos</b> não'),
    ('1 grau é uma fatia', VOLTA + 'corte a volta em <b>360</b> fatias iguais (o desenho mostra só 24 risquinhos)<br>'
     + '1 fatia é <b>1 grau</b>, escrito 1°'
     + lin('1°', '=', fr(1, 360), 'da volta')),
    ('grau vira fração da volta', FATIAS
     + lin('90° =', fr(90, 360), '=', fr('90 ÷ 90', '360 ÷ 90'), '=', fr(1, 4))
     + lin('60° =', fr(60, 360), '=', fr('60 ÷ 60', '360 ÷ 60'), '=', fr(1, 6))
     + pequeno('90 é o maior número que cabe em 90 e em 360; 60 é o maior que cabe em 60 e em 360')),
    ('a unidade é o raio', UM_RAD + 'e se o palmo for o próprio ' + pal('RAIO') + '?<br>'
     'um arco do tamanho do raio mede <b>1 radiano</b> (1 rad)'),
    ('a regra do radiano', 'sem inventar palmo: o arco medido em RAIOS<br>'
     + caixa('θ = ' + fr('ARCO', 'RAIO'), amarela=True)
     + '<br>exemplo: raio 6 m, arco 9 m'
     + lin('θ', '=', fr('9 m', '6 m'), '=', fr('9 ÷ 3', '6 ÷ 3'), '=', fr(3, 2), 'rad')
     + pequeno('o 3 vem de 9 = 3 × 3 e 6 = 3 × 2; nos livros, ARCO aparece como S e RAIO como R')),
    ('o raio corta', 'o mesmo ângulo num círculo de raio <b>12 m</b> (o dobro de 6)<br>o arco também dobra: 2 × 9 = <b>18 m</b>'
     + lin('θ', '=', fr('18 m', '12 m'), '=', fr(f'{risca(2)} × 9', f'{risca(2)} × 6'), '=', fr('9 m', '6 m'), '=', fr(3, 2), 'rad')
     + 'o 2 de cima e o 2 de baixo se cortam<br>mesmo ângulo, mesma resposta'),
    ('a meia volta', MEIA + 'π é a volta ÷ o diâmetro, e o diâmetro é 2 × RAIO: a volta é π × 2 × RAIO'
     + lin('meia volta', '=', fr(f'π × {risca(2)} × RAIO', risca(2)), '=', 'π × RAIO')
     + lin('θ', '=', fr('π × RAIO', 'RAIO'), '=', 'π', 'rad') + 'meia volta: <b>π rad = 180°</b>'),
    ('de grau para radiano: 45°', 'o canto de uma folha dobrada na diagonal: 45°<br>duas colunas que andam juntas: <b>regra de três</b>'
     + duas_colunas(('radianos', 'graus'), [('π', '180°'), ('x', '45°')])
     + lin('x × 180', '=', 'π × 45', '<span style="font-size:18px">(multiplicar em cruz)</span>')
     + lin('x', '=', fr('π × 45', '180'), '<span style="font-size:18px">(÷ 180 nos dois lados)</span>')),
    ('45°: simplificar', 'o 45 e o 180 se dividem por 45 (45 é o maior número que cabe nos dois)'
     + lin('x', '=', fr('π × 45', '180'))
     + lin('x', '=', 'π ×', fr('45 ÷ 45', '180 ÷ 45'), '=', 'π ×', fr(1, 4), '=', '<b>' + fr('π', 4) + ' rad</b>')),
    ('de grau para radiano: 30°', 'pizza em 12 fatias iguais: cada uma abre 360 sobre 12'
     + lin(fr(360, 12), '= 30', '<span style="font-size:19px">(12 × 30 = 360)</span>')
     + duas_colunas(('radianos', 'graus'), [('π', '180°'), ('x', '30°')])
     + lin('x × 180', '=', 'π × 30', '<span style="font-size:18px">(multiplicar em cruz)</span>')),
    ('30°: simplificar', 'o 30 e o 180 se dividem por 30 (30 é o maior número que cabe nos dois)'
     + lin('x', '=', fr('π × 30', '180'), '<span style="font-size:18px">(÷ 180 nos dois lados)</span>')
     + lin('x', '=', 'π ×', fr('30 ÷ 30', '180 ÷ 30'), '=', 'π ×', fr(1, 6), '=', '<b>' + fr('π', 6) + ' rad</b>')),
    ('agora o seu', 'outra roda-gigante: <b>raio 9 m</b>, a cabine anda um <b>arco de 6π m</b><br><br>'
     '<b>1.</b> escreva θ = ARCO ÷ RAIO com os números<br><br><b>2.</b> simplifique, mostrando o ÷<br><br>'
     '<b>3.</b> passe de radiano para grau, multiplicando em cruz<br><br>faça no papel'),
    ('só depois de tentar: θ', 'ARCO 6π m, RAIO 9 m (o 3 divide 6π e 9: 6π ÷ 3 = 2π, 9 ÷ 3 = 3)'
     + lin('θ', '=', fr('ARCO', 'RAIO'), '=', fr('6π m', '9 m'))
     + lin('θ', '=', fr('6π ÷ 3', '9 ÷ 3'), '=', fr('2π', 3), 'rad')),
    ('só depois de tentar: graus', 'agora o θ = ' + fr('2π', 3) + ' rad em graus'
     + duas_colunas(('radianos', 'graus'), [('π', '180°'), (fr('2π', 3), 'x')])
     + lin('π × x', '=', '180 ×', fr('2π', 3))
     + lin('x', '=', '180 ×', fr('2π', '3 × π'), '=', '180 ×', fr(2, 3), '=', fr(360, 3), '= <b>120°</b>')
     + pequeno('÷ π nos dois lados: o π corta; em 360 sobre 3: 3 vezes quanto dá 360? 3 × 120 = 360')),
    ('conferir: a roda-gigante', 'raio <b>15 m</b>, arco <b>5π m</b> (o enunciado)'
     + lin('θ', '=', fr('ARCO', 'RAIO'), '=', fr('5π m', '15 m'))
     + lin('θ', '=', fr('5π ÷ 5', '15 ÷ 5'), '=', fr('π', 3), 'rad')
     + 'o 5 divide 5π (5π ÷ 5 = π) e divide 15 (15 ÷ 5 = 3)<br><b>alternativa C</b>'),
    ('conferir em graus', fr('π', 3) + ' rad vale quantos graus?'
     + duas_colunas(('radianos', 'graus'), [('π', '180°'), (fr('π', 3), 'x')])
     + lin('π × x', '=', '180 ×', fr('π', 3))
     + lin('x', '=', '180 ×', fr('π', '3 × π'), '=', fr(180, 3), '= <b>60°</b>')
     + 'em 180 sobre 3: 3 vezes quanto dá 180? 3 × 60 = 180'),
]
BLOCOS = [('A situação', 2), ('Contar com um palmo', 3), ('Círculos de mesmo centro', 1), ('Grau', 2),
          ('Radiano', 3), ('Meia volta', 1), ('Grau para radiano: 45°', 2), ('Grau para radiano: 30°', 2),
          ('Sua vez', 3), ('Conferir', 2)]

html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina('Arcos e ângulos: grau e radiano, no papel', aula, BLOCOS))
(AQUI / 'amostra-trig-arcos.html').write_text(html)
print('trig-arcos', len(aula))
