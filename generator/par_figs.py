#!/usr/bin/env python3
"""Чертежи для конспекта и ДЗ «Параллельность прямых» (SVG)."""
import math, itertools
from konspekt_lib import INK, ORANGE, BLUE, GREEN, PURPLE

RED = '#d1453b'
MUT = '#6b7390'
GRAY = '#9aa0b8'
FILL = {ORANGE: '#f8d9c2', BLUE: '#cfdcf8', GREEN: '#c6eadb', PURPLE: '#e2d3f6', RED: '#f5cfcc'}
_ids = itertools.count()


def pol(cx, cy, r, t):
    """точка на окружности; t — градусы, против часовой (ось y вверх)"""
    return cx + r * math.cos(math.radians(t)), cy - r * math.sin(math.radians(t))


def ang(p, q):
    """направление луча p→q в градусах (ось y вверх), 0..360"""
    return math.degrees(math.atan2(-(q[1] - p[1]), q[0] - p[0])) % 360


class Fig:
    def __init__(self, w, h):
        self.w, self.h, self.o = w, h, []

    def raw(self, s):
        self.o.append(s)

    def seg(self, p, q, col=INK, sw=1.6, dash=False):
        d = ' stroke-dasharray="4 3"' if dash else ''
        self.o.append(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"{d}/>')

    def poly(self, pts, fill='none', stroke='none', sw=1.2, op=1):
        s = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        self.o.append(f'<polygon points="{s}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" fill-opacity="{op}"/>')

    def dot(self, p, col=INK, r=2.4):
        self.o.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{col}"/>')

    def text(self, x, y, s, col=INK, size=12, it=True, anchor='middle', weight=None):
        st = 'font-style:italic;font-family:Latin Modern Roman,serif' if it else 'font-family:Inter'
        w = f' font-weight="{weight}"' if weight else ''
        self.o.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{col}" font-size="{size}" text-anchor="{anchor}"{w} style="{st}">{s}</text>')

    def lab(self, p, s, dx, dy, size=11.5, col=INK):
        """подпись точки; индекс через _: A_1"""
        if '_' in s:
            a, b = s.split('_')
            s = f'{a}<tspan font-size="{size*0.68:.1f}" dy="3">{b}</tspan>'
        self.text(p[0] + dx, p[1] + dy, s, col, size)

    def sector(self, v, t1, t2, r, col, fill=True, sw=1.3):
        """угол при вершине v от направления t1 до t2 (против часовой)"""
        while t2 < t1:
            t2 += 360
        p1, p2 = pol(*v, r, t1), pol(*v, r, t2)
        large = 1 if t2 - t1 > 180 else 0
        arc = f'A{r} {r} 0 {large} 0 {p2[0]:.1f} {p2[1]:.1f}'
        if fill:
            self.o.append(f'<path d="M{v[0]:.1f} {v[1]:.1f} L{p1[0]:.1f} {p1[1]:.1f} {arc} Z" fill="{FILL.get(col, col)}" stroke="none"/>')
        self.o.append(f'<path d="M{p1[0]:.1f} {p1[1]:.1f} {arc}" fill="none" stroke="{col}" stroke-width="{sw}"/>')

    def ang_text(self, v, t1, t2, r, s, col=INK, size=9.5, it=False):
        while t2 < t1:
            t2 += 360
        x, y = pol(*v, r, (t1 + t2) / 2)
        self.text(x, y + size * 0.36, s, col, size, it=it, weight=600 if not it else None)

    def chevron(self, p, q, k=0.5, n=1, col=INK):
        """значок параллельности (стрелка) на отрезке p-q в доле k"""
        t = math.atan2(q[1] - p[1], q[0] - p[0])
        for i in range(n):
            x = p[0] + (q[0] - p[0]) * k + math.cos(t) * 4.5 * i
            y = p[1] + (q[1] - p[1]) * k + math.sin(t) * 4.5 * i
            a1 = (x - 5 * math.cos(t - 0.55), y - 5 * math.sin(t - 0.55))
            a2 = (x - 5 * math.cos(t + 0.55), y - 5 * math.sin(t + 0.55))
            self.o.append(f'<polyline points="{a1[0]:.1f},{a1[1]:.1f} {x:.1f},{y:.1f} {a2[0]:.1f},{a2[1]:.1f}" fill="none" stroke="{col}" stroke-width="1.3"/>')

    def tick(self, p, q, n=1, col=INK):
        t = math.atan2(q[1] - p[1], q[0] - p[0])
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        for i in range(n):
            off = (i - (n - 1) / 2) * 3.5
            cx, cy = mx + math.cos(t) * off, my + math.sin(t) * off
            nx, ny = -math.sin(t) * 4, math.cos(t) * 4
            self.seg((cx - nx, cy - ny), (cx + nx, cy + ny), col, 1.2)

    def svg(self, cls=''):
        c = f' class="{cls}"' if cls else ''
        return (f'<svg{c} viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" xmlns="http://www.w3.org/2000/svg">'
                + ''.join(self.o) + '</svg>')


# ---------------------------------------------------------------- две прямые и секущая
def cross(w=230, h=150, ya=40, yb=110, xa=110, theta=115, nums=True, fills=None, names=True,
          r=13, scale=1.0, chev=True, cap=None):
    """a: y=ya, b: y=yb, секущая через (xa, ya) с направлением theta (вверх).
    Углы: при A — 1 (лев.-верх), 2 (прав.-верх), 3 (прав.-низ), 4 (лев.-низ); при B — 5..8 так же.
    fills: {номер: цвет}."""
    f = Fig(w, h)
    A = (xa, ya)
    dn = (math.cos(math.radians(theta + 180)), -math.sin(math.radians(theta + 180)))
    t = (yb - ya) / dn[1]
    B = (xa + dn[0] * t, yb)
    ext = (ya - 8) / dn[1]
    top = (A[0] - dn[0] * ext, A[1] - dn[1] * ext)
    bot_t = (h - 8 - yb) / dn[1]
    bot = (B[0] + dn[0] * bot_t, B[1] + dn[1] * bot_t)
    fills = fills or {}
    secs = {1: (theta, 180), 2: (0, theta), 3: (theta + 180, 360), 4: (180, theta + 180)}
    for k, col in fills.items():
        v = A if k <= 4 else B
        t1, t2 = secs[(k - 1) % 4 + 1]
        f.sector(v, t1, t2, r * 1.25, col)
    f.seg((8, ya), (w - 8, ya), INK, 1.7)
    f.seg((8, yb), (w - 8, yb), INK, 1.7)
    f.seg(top, bot, INK, 1.4)
    if chev:
        f.chevron((8, ya), (w - 8, ya), 0.86)
        f.chevron((8, yb), (w - 8, yb), 0.86)
    if names:
        f.text(w - 10, ya - 6, 'a', size=13, anchor='end')
        f.text(w - 10, yb - 6, 'b', size=13, anchor='end')
        f.text(bot[0] + 9, bot[1] - 2, 'c', size=13)
    if nums:
        for k in range(1, 9):
            v = A if k <= 4 else B
            t1, t2 = secs[(k - 1) % 4 + 1]
            col = fills.get(k, INK)
            rr = r + 6 if (t2 - t1) % 360 > 80 else r + 10
            f.ang_text(v, t1, t2, rr, str(k), col if k in fills else INK, 9.5)
    f.dot(A, INK, 2); f.dot(B, INK, 2)
    if cap:
        f.text(w / 2, h - 2, cap, MUT, 9, it=False)
    return f.svg()


def fig_pairs():
    out = []
    for title, sub, fl in (('накрест лежащие', '3 и 5, 4 и 6', {3: ORANGE, 5: ORANGE}),
                           ('соответственные', '1 и 5, 2 и 6, 3 и 7, 4 и 8', {2: BLUE, 6: BLUE}),
                           ('односторонние', '3 и 6, 4 и 5', {3: GREEN, 6: GREEN})):
        col = list(fl.values())[0]
        svg = cross(150, 104, 26, 76, 72, 115, nums=False, fills=fl, names=False, r=12, chev=False)
        out.append(f'<div class="pc2"><div class="pt2" style="color:{col}">{title}</div>{svg}<div class="ps2">{sub}</div></div>')
    return '<div class="pairs">' + ''.join(out) + '</div>'


def fig_axiom():
    f = Fig(190, 100)
    f.seg((10, 78), (180, 78), INK, 1.7); f.text(176, 94, 'a', size=13)
    M = (95, 30)
    f.seg((10, 30), (180, 30), BLUE, 1.9); f.text(176, 24, 'b', BLUE, size=13)
    f.seg((25, 52), (165, 8), GRAY, 1.1, True)
    f.seg((35, 8), (155, 52), GRAY, 1.1, True)
    f.dot(M); f.lab(M, 'M', 0, -8)
    f.chevron((10, 78), (180, 78), 0.3); f.chevron((10, 30), (180, 30), 0.3, col=BLUE)
    f.text(95, 97, 'через M проходит только одна b ∥ a', MUT, 8.5, it=False)
    return f.svg()


def fig_zigzag(al='35°', be='48°', x='?', w=200, h=160, d=70):
    ta, tb = math.tan(math.radians(35)), math.tan(math.radians(48))
    ya = 22
    A = (30, ya); C = (30 + d, ya + ta * d); B = (30, C[1] + tb * d)
    f = Fig(w, h)
    f.sector(A, 360 - 35, 360, 22, ORANGE)
    f.sector(B, 0, 48, 22, BLUE)
    f.sector(C, 145, 180, 20, ORANGE)
    f.sector(C, 180, 228, 16, BLUE)
    f.seg((8, ya), (w - 8, ya), INK, 1.7); f.seg((8, B[1]), (w - 8, B[1]), INK, 1.7)
    f.chevron((8, ya), (w - 8, ya), 0.85); f.chevron((8, B[1]), (w - 8, B[1]), 0.85)
    f.seg((8, C[1]), (w - 8, C[1]), GRAY, 1.1, True)
    f.seg(A, C, INK, 1.6); f.seg(C, B, INK, 1.6)
    f.ang_text(A, 325, 360, 34, al, ORANGE)
    f.ang_text(B, 0, 48, 34, be, BLUE)
    f.ang_text(C, 145, 228, 34, x, PURPLE, 11)
    for p, s, dx, dy in ((A, 'A', -2, -7), (B, 'B', -2, -6), (C, 'C', 10, -3)):
        f.dot(p); f.lab(p, s, dx, dy)
    f.text(w - 10, ya - 6, 'a', size=13, anchor='end'); f.text(w - 10, B[1] - 6, 'b', size=13, anchor='end')
    return f.svg()


def fig_triangle():
    f = Fig(200, 110)
    A, B, C = (15, 98), (72, 22), (180, 98)
    tA, tC = ang(A, B), ang(C, B)
    f.poly([A, B, C], '#f6f5f0', GRAY)
    f.sector(A, 0, tA, 18, ORANGE)
    f.sector(C, tC, 180, 18, BLUE)
    f.sector(B, 180, ang(B, A), 15, ORANGE)
    f.sector(B, ang(B, C), 360, 15, BLUE)
    f.sector(B, ang(B, A), ang(B, C), 11, GREEN)
    f.seg((6, 22), (194, 22), PURPLE, 1.6)
    f.seg(A, B); f.seg(B, C); f.seg(A, C)
    f.chevron((6, 22), (194, 22), 0.9, col=PURPLE); f.chevron(A, C, 0.75)
    for p, s, dx, dy in ((A, 'A', -4, 12), (B, 'B', 0, -7), (C, 'C', 5, 12)):
        f.dot(p); f.lab(p, s, dx, dy)
    return f.svg()


def fig_pgram(bk='5', kc='3', hint=True):
    f = Fig(210, 112)
    A, B, C, D = (15, 92), (50, 27), (195, 27), (160, 92)
    ab = math.dist(A, B)
    K = (B[0] + ab, 27)
    f.poly([A, B, C, D], '#f6f5f0', INK, 1.5)
    if hint:
        f.poly([A, B, K], FILL[GREEN], 'none', op=.7)
    f.sector(A, 0, ang(A, K), 22, ORANGE)
    f.sector(A, ang(A, K), ang(A, B), 18, ORANGE)
    if hint:
        f.sector(K, 180, ang(K, A), 20, ORANGE)
    f.seg(A, K, GREEN, 1.8)
    f.poly([A, B, C, D], 'none', INK, 1.5)
    if hint:
        f.tick(A, B, 2); f.tick(B, K, 2)
    f.text((B[0] + K[0]) / 2, 17, bk, INK, 10.5, it=False, weight=600)
    f.text((K[0] + C[0]) / 2, 17, kc, INK, 10.5, it=False, weight=600)
    for p, s, dx, dy in ((A, 'A', -6, 10), (B, 'B', -6, -5), (C, 'C', 6, -5), (D, 'D', 6, 10), (K, 'K', 0, -7)):
        f.dot(p); f.lab(p, s, dx, dy)
    return f.svg()


def fig_two_lines(kind):
    """для таблицы «взаимное расположение»: пересекаются / параллельны / скрещиваются"""
    f = Fig(118, 76)
    if kind == 'x':
        f.poly([(8, 66), (88, 66), (110, 30), (30, 30)], '#f3f1ea', GRAY, 1)
        f.seg((25, 60), (95, 36), BLUE, 1.8); f.seg((40, 36), (84, 62), ORANGE, 1.8)
        f.dot((64.5, 46.5), INK, 2.2)
    elif kind == 'p':
        f.poly([(8, 66), (88, 66), (110, 30), (30, 30)], '#f3f1ea', GRAY, 1)
        f.seg((22, 58), (90, 58), BLUE, 1.8); f.seg((36, 40), (100, 40), ORANGE, 1.8)
    else:
        f.poly([(8, 66), (88, 66), (110, 30), (30, 30)], '#f3f1ea', GRAY, 1)
        f.seg((22, 56), (98, 40), BLUE, 1.8)
        M = (62, 52)
        f.seg((50, 4), (M[0] - 0.5, M[1] - 3), ORANGE, 1.8)
        f.seg(M, (64.6, 66), ORANGE, 1.4, True)
        f.seg((64.6, 66), (66, 74), ORANGE, 1.8)
        f.dot(M, ORANGE, 2)
    return f.svg()


# ---------------------------------------------------------------- стереометрия
def cube_P(o=(28, 128), s=78, dx=36, dy=-26):
    return lambda x, y, z: (o[0] + x * s + y * dx, o[1] - z * s + y * dy)


CUBE_V = {'A': (0, 0, 0), 'B': (1, 0, 0), 'C': (1, 1, 0), 'D': (0, 1, 0),
          'A_1': (0, 0, 1), 'B_1': (1, 0, 1), 'C_1': (1, 1, 1), 'D_1': (0, 1, 1)}
CUBE_LAB = {'A': (-8, 8), 'B': (5, 12), 'C': (9, 4), 'D': (-11, 2),
            'A_1': (-10, -2), 'B_1': (2, 14), 'C_1': (9, -3), 'D_1': (-6, -6)}
CUBE_E = ['AB', 'BC', 'CD', 'DA', 'A_1B_1', 'B_1C_1', 'C_1D_1', 'D_1A_1', 'AA_1', 'BB_1', 'CC_1', 'DD_1']


def _split(e):
    # 'AB', 'A_1B_1', 'AA_1' -> пара имён
    names, i = [], 0
    while i < len(e):
        if i + 2 < len(e) + 1 and e[i + 1:i + 3] == '_1':
            names.append(e[i:i + 3]); i += 3
        else:
            names.append(e[i]); i += 1
    return names


def fig_cube(lines=(), w=180, h=150, dots=(), fills=(), note=None):
    """lines: [(edge_or_diag, color, dashed)], fills: [(список вершин, цвет)]"""
    P = cube_P()
    f = Fig(w, h)
    for vs, col in fills:
        f.poly([P(*CUBE_V[v]) for v in vs], FILL[col], 'none', op=.75)
    for e in CUBE_E:
        a, b = _split(e)
        hidden = 'D' in (a, b)
        f.seg(P(*CUBE_V[a]), P(*CUBE_V[b]), GRAY, 1.1, hidden)
    for e, col, dash in lines:
        a, b = _split(e)
        f.seg(P(*CUBE_V[a]), P(*CUBE_V[b]), col, 2.2, dash)
    for v, (dx, dy) in CUBE_LAB.items():
        p = P(*CUBE_V[v]); f.dot(p, INK, 1.9); f.lab(p, v, dx, dy, 11)
    if note:
        f.text(w / 2, h - 3, note, MUT, 8.5, it=False)
    return f.svg()


def fig_skew():
    f = Fig(200, 132)
    pl = [(12, 100), (148, 100), (190, 58), (54, 58)]
    f.poly(pl, '#f3f1ea', GRAY, 1)
    f.text(30, 94, 'α', MUT, 13)
    a1, a2 = (40, 90), (176, 64)
    f.seg(a1, a2, BLUE, 2); f.text(178, 78, 'a', BLUE, 13)
    M = (100, 74)
    top = (88, 6)
    k = (100 - 88) / (74 - 6)
    f.seg(top, M, ORANGE, 2)
    f.seg(M, (88 + k * (100 - 6), 100), ORANGE, 1.5, True)
    f.seg((88 + k * (100 - 6), 100), (88 + k * (126 - 6), 126), ORANGE, 2)
    f.text(80, 14, 'b', ORANGE, 13)
    f.dot(M, INK, 2.4); f.lab(M, 'M', 11, 2)
    return f.svg()


def fig_tetra(lab_ac=None, lab_bd=None):
    f = Fig(200, 162)
    A, B, C, D = (18, 118), (104, 142), (186, 104), (92, 14)
    mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    M, N, K, L = mid(A, B), mid(B, C), mid(C, D), mid(D, A)
    f.poly([M, N, K, L], FILL[PURPLE], 'none', op=.8)
    f.seg(A, C, GRAY, 1.2, True)
    for p, q in ((A, B), (B, C), (A, D), (B, D), (C, D)):
        f.seg(p, q, INK, 1.4)
    f.seg(M, N, PURPLE, 2); f.seg(L, K, PURPLE, 2)
    f.seg(M, L, GREEN, 2); f.seg(N, K, GREEN, 2)
    f.chevron(M, N, 0.55, col=PURPLE); f.chevron(L, K, 0.55, col=PURPLE)
    f.chevron(M, L, 0.5, 2, col=GREEN); f.chevron(N, K, 0.5, 2, col=GREEN)
    for p, s, dx, dy in ((A, 'A', -8, 6), (B, 'B', 0, 14), (C, 'C', 9, 4), (D, 'D', 0, -6),
                         (M, 'M', -4, 14), (N, 'N', 8, 12), (K, 'K', 10, -2), (L, 'L', -10, -2)):
        f.dot(p, INK, 2); f.lab(p, s, dx, dy, 11)
    return f.svg()


def fig_pyramid():
    f = Fig(190, 150)
    A, B, C, D = (22, 128), (118, 128), (170, 94), (74, 94)
    S = (96, 12)
    K = ((S[0] + A[0]) / 2, (S[1] + A[1]) / 2); L = ((S[0] + B[0]) / 2, (S[1] + B[1]) / 2)
    for p, q in ((A, D), (D, C), (S, D)):
        f.seg(p, q, GRAY, 1.1, True)
    for p, q in ((A, B), (B, C), (S, A), (S, B), (S, C)):
        f.seg(p, q, INK, 1.4)
    f.seg(K, L, BLUE, 2)
    for p, s, dx, dy in ((A, 'A', -8, 8), (B, 'B', 4, 13), (C, 'C', 9, 4), (D, 'D', -6, -5), (S, 'S', 0, -5),
                         (K, 'K', -9, 0), (L, 'L', 9, 0)):
        f.dot(p, INK, 2); f.lab(p, s, dx, dy, 11)
    return f.svg()
