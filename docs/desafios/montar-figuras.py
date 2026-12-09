"""Gera docs/desafios/geometria-plana.html: os 5 enunciados de geometria-plana.md, cada um com a sua figura (papel).

A figura mostra SÓ o que o enunciado diz (nada da solução). Figura que revelaria a resposta se medida sai fora de escala e avisa.

REGRA DO PABLO (09/12/2026): nenhum número, letra ou nome pode tocar ou atravessar uma linha, um círculo ou outro
texto. Aqui isso é garantido por programa: cada rótulo é testado contra todo traço e só entra em posição livre;
se não achar, o script PARA com erro. Nunca posicionar rótulo "no olho" com deslocamento fixo.
Uso: python3 docs/desafios/montar-figuras.py
"""
import html
import json
import math
import re
from pathlib import Path

AQUI = Path(__file__).parent
W, H = 420, 300
TINTA, GRAFITE, AMARELO, VERMELHO = '#2b2b2b', '#999', '#ffe14a', '#c0392b'
MARGEM = 3  # folga (px) entre texto e qualquer traço


class Fig:
    """Folha de desenho: coordenadas de matemática (y para cima) ajustadas para caber em W x H."""

    def __init__(self, xmin, xmax, ymin, ymax, pad=34):
        self.s = min((W - 2 * pad) / (xmax - xmin), (H - 2 * pad) / (ymax - ymin))
        self.ox = (W - self.s * (xmax - xmin)) / 2 - self.s * xmin
        self.oy = H - (H - self.s * (ymax - ymin)) / 2 + self.s * ymin
        self.itens = []
        self.tracos = []   # pontos amostrados de tudo que é traço (obstáculos para o texto)
        self.pedidos = []  # rótulos a posicionar depois que o desenho está completo

    def p(self, x, y):
        return self.ox + self.s * x, self.oy - self.s * y

    # ---------- traços ----------
    def _amostra_reta(self, x1, y1, x2, y2):
        n = max(2, int(math.hypot(x2 - x1, y2 - y1) / 2))
        self.tracos += [(x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n) for i in range(n + 1)]

    def linha(self, a, b, tracejada=False, grossa=False):
        (x1, y1), (x2, y2) = self.p(*a), self.p(*b)
        tr = ' stroke-dasharray="7 6"' if tracejada else ''
        cor = GRAFITE if tracejada else TINTA
        self.itens.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{cor}" stroke-width="{3 if grossa else 2.4}"{tr}/>')
        self._amostra_reta(x1, y1, x2, y2)

    def poligono(self, pts, preenche=None):
        sp = [self.p(*q) for q in pts]
        d = ' '.join(f'{x:.1f},{y:.1f}' for x, y in sp)
        fill = f'{preenche}" fill-opacity=".55' if preenche else 'none'
        self.itens.append(f'<polygon points="{d}" fill="{fill}" stroke="{TINTA}" stroke-width="2.6" stroke-linejoin="round"/>')
        for i in range(len(sp)):
            self._amostra_reta(*sp[i], *sp[(i + 1) % len(sp)])

    def circulo(self, c, r):
        x, y = self.p(*c)
        rp = r * self.s
        self.itens.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rp:.1f}" fill="none" stroke="{TINTA}" stroke-width="2.4"/>')
        n = max(12, int(2 * math.pi * rp / 3))
        self.tracos += [(x + rp * math.cos(2 * math.pi * i / n), y + rp * math.sin(2 * math.pi * i / n)) for i in range(n)]

    def arco_angulo(self, v, d1, d2, raio_px):
        """Arco vermelho no vértice v entre as direções d1 e d2 (vetores em matemática)."""
        vx, vy = self.p(*v)
        a1 = math.atan2(-d1[1], d1[0])
        a2 = math.atan2(-d2[1], d2[0])
        delta = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
        x1, y1 = vx + raio_px * math.cos(a1), vy + raio_px * math.sin(a1)
        x2, y2 = vx + raio_px * math.cos(a1 + delta), vy + raio_px * math.sin(a1 + delta)
        self.itens.append(f'<path d="M{x1:.1f} {y1:.1f} A{raio_px} {raio_px} 0 0 {1 if delta > 0 else 0} {x2:.1f} {y2:.1f}" fill="none" stroke="{VERMELHO}" stroke-width="2.4"/>')
        self.tracos += [(vx + raio_px * math.cos(a1 + delta * i / 20), vy + raio_px * math.sin(a1 + delta * i / 20)) for i in range(21)]

    def quadradinho_reto(self, v, d1, d2, lado_px=12):
        vx, vy = self.p(*v)
        u1 = (d1[0] / math.hypot(*d1), -d1[1] / math.hypot(*d1))
        u2 = (d2[0] / math.hypot(*d2), -d2[1] / math.hypot(*d2))
        a = (vx + lado_px * u1[0], vy + lado_px * u1[1])
        b = (a[0] + lado_px * u2[0], a[1] + lado_px * u2[1])
        c = (vx + lado_px * u2[0], vy + lado_px * u2[1])
        self.itens.append(f'<path d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f} L{c[0]:.1f} {c[1]:.1f}" fill="none" stroke="{VERMELHO}" stroke-width="2.2"/>')
        self._amostra_reta(*a, *b)
        self._amostra_reta(*b, *c)

    def ponto(self, q, nome='', preferido=90, tam=19, distancias=(15, 19, 24, 30)):
        x, y = self.p(*q)
        self.itens.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{TINTA}"/>')
        self.tracos += [(x + 3.4 * math.cos(i * math.pi / 4), y + 3.4 * math.sin(i * math.pi / 4)) for i in range(8)]
        if nome:
            self.pedidos.append(('ponto', (x, y), nome, preferido, tam, TINTA, distancias))

    # ---------- rótulos (posicionados por programa) ----------
    def rotulo_perto(self, q, texto, preferido=90, tam=16, cor=TINTA, distancias=(15, 19, 24, 30)):
        self.pedidos.append(('ponto', self.p(*q), texto, preferido, tam, cor, distancias))

    def rotulo_no_lado(self, a, b, texto, lado=1, t=0.5, tam=16, cor=TINTA):
        self.pedidos.append(('lado', (self.p(*a), self.p(*b)), texto, lado, tam, cor, t))

    def _caixa(self, cx, cy, texto, tam):
        w = 0.52 * tam * len(texto) + 2 * MARGEM
        h = tam * 0.95 + 2 * MARGEM
        return cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2

    def _livre(self, caixa, ocupadas):
        x0, y0, x1, y1 = caixa
        if x0 < 3 or y0 < 3 or x1 > W - 3 or y1 > H - 3:
            return False
        if any(x0 <= x <= x1 and y0 <= y <= y1 for x, y in self.tracos):
            return False
        return not any(x0 < o[2] and x1 > o[0] and y0 < o[3] and y1 > o[1] for o in ocupadas)

    def _candidatos(self, pedido):
        tipo, ref, _texto, pref, _tam, _cor, extra = pedido
        if tipo == 'ponto':
            angs = sorted(range(0, 360, 15), key=lambda a: min(abs(a - pref) % 360, 360 - abs(a - pref) % 360))
            for d in extra:
                for a in angs:
                    yield ref[0] + d * math.cos(math.radians(a)), ref[1] - d * math.sin(math.radians(a))
        else:
            (x1, y1), (x2, y2) = ref
            comp = math.hypot(x2 - x1, y2 - y1)
            nx, ny = -(y2 - y1) / comp, (x2 - x1) / comp
            for d in (12, 16, 20, 26, 34, 42, 52, 62, 72):
                for dt in (0, 0.08, -0.08, 0.16, -0.16, 0.24, -0.24):
                    for lado in (pref, -pref):
                        t = extra + dt
                        yield x1 + (x2 - x1) * t + lado * d * nx, y1 + (y2 - y1) * t + lado * d * ny

    def svg(self):
        ocupadas = []
        for pedido in self.pedidos:
            texto, tam, cor = pedido[2], pedido[4], pedido[5]
            for cx, cy in self._candidatos(pedido):
                caixa = self._caixa(cx, cy, texto, tam)
                if self._livre(caixa, ocupadas):
                    ocupadas.append(caixa)
                    self.itens.append(f'<text x="{cx:.1f}" y="{cy + tam * 0.33:.1f}" font-size="{tam}" fill="{cor}">{html.escape(texto)}</text>')
                    break
            else:
                raise SystemExit(f'sem lugar livre para o rótulo "{texto}": mude o desenho')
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
    f.linha(B, (2 * B[0] - A[0], 2 * B[1] - A[1]), tracejada=True)
    f.linha(C, (A[0] + 1.25 * (C[0] - A[0]), A[1] + 1.25 * (C[1] - A[1])), tracejada=True)
    f.circulo(I, r)
    f.circulo(J, ra)
    f.ponto(A, 'A', 90)
    f.ponto(B, 'B', 160)
    f.ponto(C, 'C', 20)
    f.ponto(I, 'I', 300, 15, (11, 13, 15, 18))
    f.ponto(J, 'J', 300)
    f.rotulo_no_lado(A, B, '5', lado=1)
    f.rotulo_no_lado(A, C, '8', lado=-1)
    f.rotulo_no_lado(B, C, '7', lado=-1, t=0.15)
    return f.svg(), 'Figura aproximada: não vale medir com régua.'


def figura_2():
    """Ω (centro O), ω por O, corda PQ cortada em P, M, N, Q. Fora de escala: raios do desenho não são 23 e 11."""
    R, r = 100, 40
    k = math.sqrt((R * R - 4 * r * r) / 5)
    h = math.sqrt(R * R - 9 * k * k)
    O = (3 * k, h)
    c = (2 * k, h / 2)
    fim_R = (O[0] + R * math.cos(math.radians(35)), O[1] + R * math.sin(math.radians(35)))
    fim_r = (c[0] + r * math.cos(math.radians(145)), c[1] + r * math.sin(math.radians(145)))
    f = Fig(O[0] - R, O[0] + R, h - R - 6, h + R, pad=22)
    f.circulo(O, R)
    f.circulo(c, r)
    f.linha((0, 0), (6 * k, 0), grossa=True)
    f.linha(O, fim_R)
    f.linha(c, fim_r)
    f.ponto(O, 'O', 60)
    f.ponto(c)
    for nome, x in (('P', 0), ('M', k), ('N', 3 * k), ('Q', 6 * k)):
        f.ponto((x, 0), nome, 270)
    f.rotulo_no_lado((0, 0), (k, 0), '1', lado=1)
    f.rotulo_no_lado((k, 0), (3 * k, 0), '2', lado=1)
    f.rotulo_no_lado((3 * k, 0), (6 * k, 0), '3', lado=1)
    f.rotulo_no_lado(O, fim_R, '23', lado=1)
    f.rotulo_no_lado(c, fim_r, '11', lado=-1)
    f.rotulo_perto((O[0] - R * 0.7, O[1] + R * 0.7), 'Ω', 135, 22)
    f.rotulo_perto((c[0] - r * 0.7, c[1] + r * 0.7), 'ω', 110, 20)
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
    f.arco_angulo(P, (B[0] - P[0], B[1] - P[1]), (D[0] - P[0], D[1] - P[1]), 12)
    f.arco_angulo(Q, (B[0] - Q[0], B[1] - Q[1]), (D[0] - Q[0], D[1] - Q[1]), 12)
    f.ponto(A, 'A', 225)
    f.ponto(B, 'B', 315)
    f.ponto(C, 'C', 45)
    f.ponto(D, 'D', 135)
    f.ponto(M, 'M', 0)
    f.ponto(P, 'P', 270)
    f.ponto(Q, 'Q', 120)
    f.rotulo_perto(P, '135°', 150, 14, VERMELHO, (30, 36, 42))
    f.rotulo_perto(Q, '135°', 200, 14, VERMELHO, (30, 36, 42))
    return f.svg(), 'O triângulo BPQ está pintado. Figura aproximada.'


def figura_4():
    """Triângulo retângulo em A; D (altura), E (bissetriz), F (mediana) na hipotenusa. Fora de escala."""
    B, C = (0, 0), (10, 0)
    A = (2.5, math.sqrt(18.75))
    D = (2.5, 0)
    BE = 10 * math.hypot(*A) / (math.hypot(*A) + math.hypot(A[0] - 10, A[1]))
    E = (BE, 0)
    F = (5, 0)
    f = Fig(-0.8, 10.8, -2.6, A[1] + 0.8, pad=24)
    f.poligono([A, B, C])
    for X in (D, E, F):
        f.linha(A, X, tracejada=True)
    f.quadradinho_reto(A, (B[0] - A[0], B[1] - A[1]), (C[0] - A[0], C[1] - A[1]))
    f.ponto(A, 'A', 90)
    f.ponto(B, 'B', 180)
    f.ponto(C, 'C', 0)
    f.ponto(D, 'D', 270)
    f.ponto(E, 'E', 270)
    f.ponto(F, 'F', 270)
    f.rotulo_no_lado(D, E, 'DE = 5', lado=-1, tam=15)
    f.rotulo_no_lado(E, F, 'EF = 13', lado=-1, tam=15)
    return f.svg(), 'Fora de escala: os pontos D, E, F estão na ordem certa, mas não nas distâncias certas.'


def figura_5():
    """Ângulo de 120° em A, ℓ perpendicular à bissetriz, X e Y pés das perpendiculares de B e C. Fora de escala."""
    a, b = math.radians(210), math.radians(-30)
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
    f.arco_angulo(A, (B[0], B[1]), (C[0], C[1]), 12)
    f.ponto(A, 'A', 90)
    f.ponto(B, 'B', 225)
    f.ponto(C, 'C', 315)
    f.ponto(P, 'P', 270)
    f.ponto(Q, 'Q', 270)
    f.ponto(X, 'X', 135)
    f.ponto(Y, 'Y', 45)
    f.rotulo_perto(A, '120°', 0, 14, VERMELHO, (30, 36, 42))
    f.rotulo_no_lado(A, B, '12', lado=1, t=0.7)
    f.rotulo_no_lado(A, C, '30', lado=-1, t=0.7)
    f.rotulo_perto((Y[0] + 0.15, y), 'ℓ', 0, 22)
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
.fig svg{{width:100%;max-width:460px;display:block;margin:6px auto 0;font-family:'Patrick Hand',cursive}}text{{text-anchor:middle}}
</style></head><body>
<h1>Desafios de Geometria Plana</h1><p class="sub">Resposta exata, sem calculadora. Leve a semana toda: o que vale é a ideia.</p>
{''.join(cards)}
</body></html>
'''


def dados():
    """Os mesmos 5 desafios em JSON para a aba Provas do site (data/desafios/geometria-plana.json). Sem gabarito."""
    saida = []
    for i, (paragrafos, fig) in enumerate(zip(enunciados(), FIGURAS), start=1):
        svg, aviso = fig()
        saida.append({'titulo': f'Desafio {i}', 'paragrafos': paragrafos, 'svg': svg, 'aviso': aviso})
    return saida


if __name__ == '__main__':
    alvo = AQUI.parent.parent / 'data' / 'desafios'
    alvo.mkdir(parents=True, exist_ok=True)
    (alvo / 'geometria-plana.json').write_text(json.dumps({'tema': 'Geometria Plana', 'desafios': dados()}, ensure_ascii=False, indent=1))
    (AQUI / 'geometria-plana.html').write_text(pagina())
    print('ok: nenhum rótulo toca traço nem outro texto')
