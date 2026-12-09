"""Gera docs/desafios/geometria-plana.html: os 5 enunciados de geometria-plana.md, cada um com a sua figura (papel).

A figura mostra SÓ o que o enunciado diz (nada da solução: sem bissetriz traçada, sem ponto de apoio).
Figura que revelaria a resposta se medida com régua sai fora de escala e avisa.
Uso: python3 docs/desafios/montar-figuras.py
"""
import html
import math
import re
from pathlib import Path

AQUI = Path(__file__).parent
W, H = 420, 300
TINTA, GRAFITE, AMARELO = '#2b2b2b', '#999', '#ffe14a'


class Fig:
    """Folha de desenho: coordenadas de matemática (y para cima) ajustadas para caber em W x H."""

    def __init__(self, xmin, xmax, ymin, ymax, pad=34):
        self.s = min((W - 2 * pad) / (xmax - xmin), (H - 2 * pad) / (ymax - ymin))
        self.ox = (W - self.s * (xmax - xmin)) / 2 - self.s * xmin
        self.oy = H - (H - self.s * (ymax - ymin)) / 2 + self.s * ymin
        self.itens = []

    def p(self, x, y):
        return self.ox + self.s * x, self.oy - self.s * y

    def linha(self, a, b, tracejada=False, grossa=False):
        (x1, y1), (x2, y2) = self.p(*a), self.p(*b)
        tr = ' stroke-dasharray="7 6"' if tracejada else ''
        cor = GRAFITE if tracejada else TINTA
        self.itens.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{cor}" stroke-width="{3 if grossa else 2.4}"{tr}/>')

    def poligono(self, pts, preenche=None):
        d = ' '.join(f'{x:.1f},{y:.1f}' for x, y in (self.p(*q) for q in pts))
        fill = f'{preenche}" fill-opacity=".55' if preenche else 'none'
        self.itens.append(f'<polygon points="{d}" fill="{fill}" stroke="{TINTA}" stroke-width="2.6" stroke-linejoin="round"/>')

    def circulo(self, c, r, tracejado=False):
        x, y = self.p(*c)
        tr = ' stroke-dasharray="7 6"' if tracejado else ''
        self.itens.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * self.s:.1f}" fill="none" stroke="{TINTA}" stroke-width="2.4"{tr}/>')

    def ponto(self, q, nome, dx=0, dy=0, tam=19):
        x, y = self.p(*q)
        self.itens.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{TINTA}"/>')
        self.texto(x + dx, y + dy, nome, tam)

    def texto(self, x, y, s, tam=17, cor=TINTA):
        self.itens.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{tam}" fill="{cor}">{html.escape(s)}</text>')

    def rotulo(self, q, s, dx=0, dy=0, tam=16):
        x, y = self.p(*q)
        self.texto(x + dx, y + dy, s, tam)

    def arco_angulo(self, v, d1, d2, raio_px, nome, rot_dx=0, rot_dy=0):
        """Arco no vértice v entre as direções d1 e d2 (vetores em matemática)."""
        vx, vy = self.p(*v)
        a1 = math.atan2(-d1[1], d1[0])
        a2 = math.atan2(-d2[1], d2[0])
        delta = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
        x1, y1 = vx + raio_px * math.cos(a1), vy + raio_px * math.sin(a1)
        x2, y2 = vx + raio_px * math.cos(a1 + delta), vy + raio_px * math.sin(a1 + delta)
        self.itens.append(f'<path d="M{x1:.1f} {y1:.1f} A{raio_px} {raio_px} 0 0 {1 if delta > 0 else 0} {x2:.1f} {y2:.1f}" fill="none" stroke="#c0392b" stroke-width="2.4"/>')
        am = a1 + delta / 2
        self.texto(vx + (raio_px + 20) * math.cos(am) + rot_dx, vy + (raio_px + 20) * math.sin(am) + rot_dy + 5, nome, 15, '#c0392b')

    def quadradinho_reto(self, v, d1, d2, lado_px=12):
        vx, vy = self.p(*v)
        n1 = math.hypot(*d1)
        n2 = math.hypot(*d2)
        u1 = (d1[0] / n1, -d1[1] / n1)
        u2 = (d2[0] / n2, -d2[1] / n2)
        a = (vx + lado_px * u1[0], vy + lado_px * u1[1])
        b = (a[0] + lado_px * u2[0], a[1] + lado_px * u2[1])
        c = (vx + lado_px * u2[0], vy + lado_px * u2[1])
        self.itens.append(f'<path d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f} L{c[0]:.1f} {c[1]:.1f}" fill="none" stroke="#c0392b" stroke-width="2.2"/>')

    def svg(self):
        return f'<svg viewBox="0 0 {W} {H}">' + ''.join(self.itens) + '</svg>'


def figura_1():
    """Triângulo 5, 8, 7 em escala; incírculo (centro I) e círculo externo (centro J)."""
    B, C = (0, 0), (7, 0)
    A = (5 / 7, 20 * math.sqrt(3) / 7)
    r = math.sqrt(3)
    I = (2, r)
    ra = 10 * math.sqrt(3) / 3
    J = (5, -ra)
    f = Fig(-1.3, 11.4, -ra * 2 - 0.4, A[1] + 0.9, pad=26)
    f.poligono([A, B, C])
    # prolongamentos de AB e AC até onde o círculo externo toca (a 10 de A)
    bx = (2 * B[0] - A[0], 2 * B[1] - A[1])
    cx = (A[0] + 1.25 * (C[0] - A[0]), A[1] + 1.25 * (C[1] - A[1]))
    f.linha(B, bx, tracejada=True)
    f.linha(C, cx, tracejada=True)
    f.circulo(I, r)
    f.circulo(J, ra)
    f.ponto(A, 'A', -6, -10)
    f.ponto(B, 'B', -22, -2)
    f.ponto(C, 'C', 8, -4)
    f.ponto(I, 'I', 8, -6)
    f.ponto(J, 'J', 8, -6)
    f.rotulo(((A[0] + B[0]) / 2, (A[1] + B[1]) / 2), '5', -22, 4)
    f.rotulo(((A[0] + C[0]) / 2, (A[1] + C[1]) / 2), '8', 8, -2)
    f.rotulo((3.5, 0), '7', 0, 20)
    return f.svg(), 'Figura aproximada: não vale medir com régua.'


def figura_2():
    """Ω (centro O), ω por O, corda PQ cortada em P, M, N, Q. Fora de escala: raios do desenho não são 23 e 11."""
    R, r = 100, 40
    k = math.sqrt((R * R - 4 * r * r) / 5)
    h = math.sqrt(R * R - 9 * k * k)
    O = (3 * k, h)
    f = Fig(O[0] - R, O[0] + R, h - R - 6, h + R, pad=22)
    f.circulo(O, R)
    f.circulo((2 * k, h / 2), r)
    f.linha((0, 0), (6 * k, 0), grossa=True)
    f.ponto(O, 'O', 8, -8)
    for nome, x, dx in (('P', 0, -22), ('M', k, -6), ('N', 3 * k, -4), ('Q', 6 * k, 10)):
        f.ponto((x, 0), nome, dx, 24)
    f.rotulo((0.5 * k, 0), '1', 0, -8)
    f.rotulo((2 * k, 0), '2', 0, -8)
    f.rotulo((4.5 * k, 0), '3', 0, -8)
    # raio de cada círculo, com o valor do enunciado (o desenho não está em escala)
    ang = math.radians(35)
    f.linha(O, (O[0] + R * math.cos(ang), O[1] + R * math.sin(ang)))
    f.rotulo((O[0] + R * 0.5 * math.cos(ang), O[1] + R * 0.5 * math.sin(ang)), '23', 4, -12)
    c = (2 * k, h / 2)
    ang2 = math.radians(145)
    f.ponto(c, '', 0, 0)
    f.linha(c, (c[0] + r * math.cos(ang2), c[1] + r * math.sin(ang2)))
    f.rotulo((c[0] + r * 0.5 * math.cos(ang2), c[1] + r * 0.5 * math.sin(ang2)), '11', -24, -4)
    f.rotulo((O[0] - R * 0.78, h + R * 0.72), 'Ω', 0, 0, 22)
    f.rotulo((2 * k - r * 0.95, h / 2 + r * 0.8), 'ω', 0, 0, 20)
    return f.svg(), 'Fora de escala: os raios desenhados não medem 23 e 11 de verdade. Os números 1, 2, 3 são as partes PM, MN, NQ.'


def figura_3():
    """Quadrado ABCD, M no meio de BC, P e Q em AM com os ângulos de 135° (em escala)."""
    s = 2.0
    A, B, C, D = (0, 0), (s, 0), (s, s), (0, s)
    M = (s, s / 2)
    P = (0.8, 0.4)
    q = 2 / math.sqrt(5)
    Q = (2 * q, q)
    f = Fig(-0.4, 2.5, -0.3, 2.3, pad=30)
    f.poligono([B, P, Q], preenche=AMARELO)
    f.poligono([A, B, C, D])
    f.linha(A, M)
    for X in (P, Q):
        f.linha(B, X, tracejada=True)
        f.linha(D, X, tracejada=True)
    f.ponto(A, 'A', -20, 6)
    f.ponto(B, 'B', 8, 16)
    f.ponto(C, 'C', 8, -2)
    f.ponto(D, 'D', -22, -2)
    f.ponto(M, 'M', 8, 6)
    f.ponto(P, 'P', -4, 22)
    f.ponto(Q, 'Q', -24, -8)
    f.arco_angulo(P, (B[0] - P[0], B[1] - P[1]), (D[0] - P[0], D[1] - P[1]), 14, '135°', -6, 6)
    f.arco_angulo(Q, (B[0] - Q[0], B[1] - Q[1]), (D[0] - Q[0], D[1] - Q[1]), 14, '135°', 8, 4)
    return f.svg(), 'O triângulo BPQ está pintado. Figura aproximada.'


def figura_4():
    """Triângulo retângulo em A; D (altura), E (bissetriz), F (mediana) na hipotenusa. Fora de escala."""
    B, C = (0, 0), (10, 0)
    A = (2.5, math.sqrt(18.75))
    D = (2.5, 0)
    BE = 10 * math.hypot(*A) / (math.hypot(*A) + math.hypot(A[0] - 10, A[1]))
    E = (BE, 0)
    F = (5, 0)
    f = Fig(-0.8, 10.8, -1.4, A[1] + 0.8, pad=30)
    f.poligono([A, B, C])
    for X in (D, E, F):
        f.linha(A, X, tracejada=True)
    f.quadradinho_reto(A, (B[0] - A[0], B[1] - A[1]), (C[0] - A[0], C[1] - A[1]))
    f.ponto(A, 'A', -6, -12)
    f.ponto(B, 'B', -22, 4)
    f.ponto(C, 'C', 8, 4)
    f.ponto(D, 'D', -8, 22)
    f.ponto(E, 'E', -4, 22)
    f.ponto(F, 'F', 2, 22)
    f.rotulo(((D[0] + E[0]) / 2, 0), 'DE = 5', -22, 44, 15)
    f.rotulo(((E[0] + F[0]) / 2, 0), 'EF = 13', -4, 44, 15)
    return f.svg(), 'Fora de escala: os pontos D, E, F estão na ordem certa, mas não nas distâncias certas.'


def figura_5():
    """Ângulo de 120° em A, ℓ perpendicular à bissetriz, X e Y pés das perpendiculares de B e C. Fora de escala."""
    a = math.radians(210)
    b = math.radians(-30)
    AB, AC = 1.0, 1.75
    A = (0, 0)
    B = (AB * math.cos(a), AB * math.sin(a))
    C = (AC * math.cos(b), AC * math.sin(b))
    t = 0.4
    P = (t * math.cos(a), t * math.sin(a))
    Q = (t * math.cos(b), t * math.sin(b))
    y = P[1]
    X, Y = (B[0], y), (C[0], y)
    f = Fig(B[0] - 0.4, C[0] + 0.5, C[1] - 0.3, 0.35, pad=24)
    f.poligono([A, B, C])
    f.linha((X[0] - 0.15, y), (Y[0] + 0.15, y), grossa=True)
    f.linha(B, X, tracejada=True)
    f.linha(C, Y, tracejada=True)
    f.arco_angulo(A, (B[0], B[1]), (C[0], C[1]), 12, '', 0, 0)
    ax, ay = f.p(*A)
    f.texto(ax + 24, ay - 8, '120°', 15, '#c0392b')
    f.ponto(A, 'A', -6, -12)
    f.ponto(B, 'B', -22, 18)
    f.ponto(C, 'C', 8, 18)
    f.ponto(P, 'P', -16, 24)
    f.ponto(Q, 'Q', 6, 24)
    f.ponto(X, 'X', -22, -6)
    f.ponto(Y, 'Y', 8, -6)
    f.rotulo((0.68 * B[0], 0.68 * B[1]), '12', -26, -2)
    f.rotulo((0.7 * C[0], 0.7 * C[1]), '30', 8, 22)
    f.rotulo((Y[0] + 0.15, y), 'ℓ', 8, -8, 22)
    return f.svg(), 'Fora de escala: AB e AC estão desenhados mais parecidos do que 12 e 30. A reta ℓ é a reta grossa.'


FIGURAS = [figura_1, figura_2, figura_3, figura_4, figura_5]


def enunciados():
    t = (AQUI / 'geometria-plana.md').read_text()
    blocos = re.split(r'^## Desafio \d+\s*$', t, flags=re.M)[1:]
    return [[p.strip() for p in b.strip().split('\n\n') if p.strip()] for b in blocos]


def pagina():
    cards = []
    for i, (paragrafos, fig) in enumerate(zip(enunciados(), FIGURAS), start=1):
        svg, aviso = fig()
        texto = ''.join(f'<p>{html.escape(p)}</p>' for p in paragrafos)
        cards.append(f'<section><h2>Desafio {i}</h2>{texto}<div class="fig">{svg}</div><p class="aviso">{html.escape(aviso)}</p></section>')
    return f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Desafios de Geometria Plana</title>
<link href="https://fonts.googleapis.com/css2?family=Patrick+Hand&display=swap" rel="stylesheet">
<style>
body{{margin:0;padding:24px 12px 60px;background:#f6f1e4;color:#2b2b2b;font:21px/1.5 'Patrick Hand',cursive}}
h1{{text-align:center;font-weight:400;font-size:30px;margin:0 0 4px}}.sub{{text-align:center;margin:0 0 26px;font-size:18px;color:#555}}
section{{width:min(720px,94vw);box-sizing:border-box;margin:0 auto 30px;padding:18px 26px 14px;border:2.5px solid #333;border-radius:14px 9px 16px 8px;box-shadow:4px 5px 0 #0002;background:#fffdf6}}
h2{{margin:0 0 8px;font-weight:400;font-size:26px}}p{{margin:8px 0}}.aviso{{font-size:16px;color:#777;text-align:center}}
.fig svg{{width:100%;max-width:460px;display:block;margin:6px auto 0;font-family:'Patrick Hand',cursive}}text{{text-anchor:start}}
</style></head><body>
<h1>Desafios de Geometria Plana</h1><p class="sub">Resposta exata, sem calculadora. Leve a semana toda: o que vale é a ideia.</p>
{''.join(cards)}
</body></html>
'''


if __name__ == '__main__':
    (AQUI / 'geometria-plana.html').write_text(pagina())
    print('ok')
