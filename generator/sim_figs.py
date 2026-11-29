#!/usr/bin/env python3
"""Чертежи для конспекта и ДЗ «Подобие» (SVG). Базовые классы — в par_figs.py."""
import math
from par_figs import Fig, ang, pol, FILL, MUT, GRAY, RED, cube_P
from konspekt_lib import INK, ORANGE, BLUE, GREEN, PURPLE


def _tri_angles(f, P, r, cols):
    """дуги углов треугольника P=[A,B,C] цветами cols"""
    for i, col in enumerate(cols):
        if not col:
            continue
        v, p, q = P[i], P[(i + 1) % 3], P[(i + 2) % 3]
        t1, t2 = ang(v, p), ang(v, q)
        if (t2 - t1) % 360 > 180:
            t1, t2 = t2, t1
        f.sector(v, t1, t2, r, col)


def fig_sim(s1=('6', '8', '10'), s2=('9', '12', '15'), w=250, h=118):
    f = Fig(w, h)
    base = [(0, 0), (1.6, 2.4), (4.4, 0)]
    def place(k, ox, oy):
        return [(ox + x * k, oy - y * k) for x, y in base]
    T1 = place(17, 10, 104); T2 = place(25.5, 112, 104)
    for T, names, sides in ((T1, ('A', 'B', 'C'), s1), (T2, ('A_1', 'B_1', 'C_1'), s2)):
        f.poly(T, '#f6f5f0', 'none')
        _tri_angles(f, T, 12 if T is T1 else 15, (ORANGE, BLUE, GREEN))
        f.poly(T, 'none', INK, 1.5)
        for p, n, (dx, dy) in zip(T, names, ((-7, 9), (0, -6), (7, 9))):
            f.dot(p, INK, 1.8); f.lab(p, n, dx, dy, 11)
        A, B, C = T
        mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        for (p, q), s, (dx, dy) in (((A, B), sides[0], (-9, 0)), ((B, C), sides[1], (9, -1)), ((A, C), sides[2], (0, 12))):
            m = mid(p, q); f.text(m[0] + dx, m[1] + dy, s, INK, 10, it=False, weight=600)
    return f.svg()


def fig_cut(t=0.4, w=210, h=118, labels=None):
    """треугольник ABC, MN ∥ AC; t = BM/BA"""
    f = Fig(w, h)
    A, B, C = (14, 104), (82, 14), (196, 104)
    M = (B[0] + (A[0] - B[0]) * t, B[1] + (A[1] - B[1]) * t)
    N = (B[0] + (C[0] - B[0]) * t, B[1] + (C[1] - B[1]) * t)
    f.poly([M, B, N], FILL[BLUE], 'none', op=.85)
    f.poly([A, M, N, C], '#f6f5f0', 'none')
    f.sector(A, 0, ang(A, B), 14, ORANGE); f.sector(M, 0, ang(M, B), 12, ORANGE)
    f.poly([A, B, C], 'none', INK, 1.5)
    f.seg(M, N, BLUE, 2.1)
    f.chevron(M, N, 0.55, col=BLUE); f.chevron(A, C, 0.55)
    for p, s, dx, dy in ((A, 'A', -7, 8), (B, 'B', 0, -5), (C, 'C', 7, 8), (M, 'M', -10, 2), (N, 'N', 10, 2)):
        f.dot(p, INK, 2); f.lab(p, s, dx, dy, 11)
    if labels:
        for (x, y, s) in labels:
            f.text(x, y, s, INK, 10, it=False, weight=600)
    return f.svg()


def fig_height():
    f = Fig(210, 118)
    A, B = (12, 100), (198, 100)
    ah = (B[0] - A[0]) * 4 / 13
    H = (A[0] + ah, 100)
    ch = math.sqrt(ah * (B[0] - A[0] - ah))
    C = (H[0], 100 - ch)
    f.poly([A, H, C], FILL[ORANGE], 'none', op=.8)
    f.poly([H, B, C], FILL[BLUE], 'none', op=.8)
    f.poly([A, B, C], 'none', INK, 1.5)
    f.seg(C, H, INK, 1.4, True)
    for v, p, q in ((C, A, B), (H, B, C)):
        u1 = ((p[0] - v[0]) / math.dist(v, p), (p[1] - v[1]) / math.dist(v, p))
        u2 = ((q[0] - v[0]) / math.dist(v, q), (q[1] - v[1]) / math.dist(v, q))
        s = 8
        pts = [(v[0] + u1[0] * s, v[1] + u1[1] * s), (v[0] + (u1[0] + u2[0]) * s, v[1] + (u1[1] + u2[1]) * s), (v[0] + u2[0] * s, v[1] + u2[1] * s)]
        f.raw('<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{INK}" stroke-width="1"/>')
    for p, s, dx, dy in ((A, 'A', -6, 10), (B, 'B', 6, 10), (C, 'C', 0, -6), (H, 'H', 0, 13)):
        f.dot(p, INK, 2); f.lab(p, s, dx, dy, 11)
    return f.svg()


def fig_bis():
    f = Fig(200, 115)
    A, B, C = (12, 100), (70, 14), (190, 100)
    ab, bc = math.dist(A, B), math.dist(B, C)
    t = ab / (ab + bc)
    L = (A[0] + (C[0] - A[0]) * t, 100)
    tb1, tb2, tl = ang(B, A), ang(B, C), ang(B, L)
    f.sector(B, tb1, tl, 18, ORANGE); f.sector(B, tl, tb2, 14, ORANGE)
    f.poly([A, B, C], 'none', INK, 1.5)
    f.seg(B, L, ORANGE, 1.9)
    f.seg((A[0], 108), (L[0], 108), BLUE, 2.4); f.seg((L[0], 108), (C[0], 108), GREEN, 2.4)
    f.seg(A, B, BLUE, 2.4); f.seg(B, C, GREEN, 2.4)
    for p, s, dx, dy in ((A, 'A', -7, 4), (B, 'B', 0, -5), (C, 'C', 7, 4), (L, 'L', 0, -5)):
        f.dot(p, INK, 2); f.lab(p, s, dx, dy, 11)
    return f.svg()


def fig_trap(bc=0.4, w=210, h=110, labels=None):
    f = Fig(w, h)
    A, D = (12, 96), (198, 96)
    top = (D[0] - A[0]) * bc
    B = (62, 22); C = (62 + top, 22)
    t = 1 / (1 + bc)  # AO / AC
    O = (A[0] + (C[0] - A[0]) * t, A[1] + (C[1] - A[1]) * t)
    f.poly([B, O, C], FILL[BLUE], 'none', op=.9)
    f.poly([A, O, D], FILL[ORANGE], 'none', op=.9)
    f.poly([A, B, C, D], 'none', INK, 1.5)
    f.seg(A, C, INK, 1.3); f.seg(B, D, INK, 1.3)
    f.chevron(B, C, 0.6); f.chevron(A, D, 0.6)
    for p, s, dx, dy in ((A, 'A', -6, 10), (B, 'B', -6, -5), (C, 'C', 6, -5), (D, 'D', 6, 10), (O, 'O', 0, -7)):
        f.dot(p, INK, 2); f.lab(p, s, dx, dy, 11)
    if labels:
        for (x, y, s) in labels:
            f.text(x, y, s, INK, 10, it=False, weight=600)
    return f.svg()


def fig_pyr_sec(k=2 / 3, w=200, h=168, labels=True):
    """правильная четырёхугольная пирамида и сечение, параллельное основанию (k = SK/SA)"""
    f = Fig(w, h)
    A, B, C, D = (22, 146), (124, 146), (178, 110), (76, 110)
    O = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
    S = (O[0], 12)
    P = lambda q: (S[0] + (q[0] - S[0]) * k, S[1] + (q[1] - S[1]) * k)
    A2, B2, C2, D2 = P(A), P(B), P(C), P(D)
    O2 = P(O)
    f.poly([A, B, C, D], FILL[ORANGE], 'none', op=.55)
    f.poly([A2, B2, C2, D2], FILL[BLUE], 'none', op=.9)
    for p, q in ((A, D), (D, C), (S, D), (A2, D2), (D2, C2)):
        f.seg(p, q, GRAY, 1.1, True)
    f.seg(S, O, PURPLE, 1.3, True)
    for p, q in ((A, B), (B, C), (S, A), (S, B), (S, C)):
        f.seg(p, q, INK, 1.4)
    f.seg(A2, B2, BLUE, 1.8); f.seg(B2, C2, BLUE, 1.8)
    f.dot(O, PURPLE, 1.8); f.dot(O2, PURPLE, 1.8)
    if labels:
        for p, s, dx, dy in ((A, 'A', -8, 8), (B, 'B', 4, 13), (C, 'C', 9, 4), (D, 'D', 7, -5), (S, 'S', 0, -5),
                             (A2, 'A_1', -12, 2), (B2, 'B_1', 12, 8), (O, 'O', 4, 12), (O2, 'O_1', 13, 4)):
            f.dot(p, INK, 1.8); f.lab(p, s, dx, dy, 11)
    return f.svg()


def _ell(f, cx, cy, rx, ry, col=INK, sw=1.4, dash_back=True, fill='none'):
    if fill != 'none':
        f.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="none"/>')
    d = ' stroke-dasharray="4 3"' if dash_back else ''
    f.raw(f'<path d="M{cx - rx} {cy} A{rx} {ry} 0 0 1 {cx + rx} {cy}" fill="none" stroke="{col}" stroke-width="{sw * .8}"{d}/>')
    f.raw(f'<path d="M{cx - rx} {cy} A{rx} {ry} 0 0 0 {cx + rx} {cy}" fill="none" stroke="{col}" stroke-width="{sw}"/>')


def fig_cone(k=0.5, w=190, h=160, lab_h=True):
    """сосуд-конус вершиной вниз, жидкость до доли k высоты"""
    f = Fig(w, h)
    V = (85, 146); R, top = 66, 22
    H = V[1] - top
    yl = V[1] - H * k; rl = R * k
    f.poly([(V[0] - rl, yl), V, (V[0] + rl, yl)], FILL[BLUE], 'none', op=1)
    f.raw(f'<ellipse cx="{V[0]}" cy="{yl}" rx="{rl}" ry="{rl * .22:.1f}" fill="{FILL[BLUE]}" stroke="{BLUE}" stroke-width="1.3"/>')
    f.raw(f'<ellipse cx="{V[0]}" cy="{top}" rx="{R}" ry="{R * .22:.1f}" fill="none" stroke="{INK}" stroke-width="1.4"/>')
    f.seg((V[0] - R, top), V, INK, 1.5); f.seg((V[0] + R, top), V, INK, 1.5)
    f.seg((V[0], top), V, GRAY, 1, True)
    if lab_h:
        x = V[0] + R + 8
        f.seg((x, top), (x, V[1]), MUT, 1); f.seg((x - 3, top), (x + 3, top), MUT, 1); f.seg((x - 3, V[1]), (x + 3, V[1]), MUT, 1)
        f.text(x + 5, (top + V[1]) / 2, 'H', MUT, 12, anchor='start')
        x2 = V[0] + rl + 8
        f.seg((x2, yl), (x2, V[1]), BLUE, 1); f.seg((x2 - 3, yl), (x2 + 3, yl), BLUE, 1)
        f.text(x2 + 4, (yl + V[1]) / 2 + 4, 'h', BLUE, 12, anchor='start')
    return f.svg()


def fig_cubes():
    f = Fig(220, 120)
    for s, o, lab, col in ((34, (14, 104), 'a', BLUE), (68, (96, 104), '2a', ORANGE)):
        P = cube_P(o, s, s * .45, -s * .32)
        V = {k: P(*v) for k, v in {'A': (0, 0, 0), 'B': (1, 0, 0), 'C': (1, 1, 0), 'D': (0, 1, 0),
                                    'E': (0, 0, 1), 'F': (1, 0, 1), 'G': (1, 1, 1), 'H': (0, 1, 1)}.items()}
        f.poly([V['A'], V['B'], V['F'], V['E']], FILL[col], 'none', op=.8)
        f.poly([V['E'], V['F'], V['G'], V['H']], FILL[col], 'none', op=.5)
        f.poly([V['B'], V['C'], V['G'], V['F']], FILL[col], 'none', op=.65)
        for p, q in (('A', 'B'), ('B', 'C'), ('E', 'F'), ('F', 'G'), ('G', 'H'), ('H', 'E'), ('A', 'E'), ('B', 'F'), ('C', 'G')):
            f.seg(V[p], V[q], INK, 1.2)
        for p, q in (('A', 'D'), ('D', 'C'), ('D', 'H')):
            f.seg(V[p], V[q], GRAY, 1, True)
        f.text((V['A'][0] + V['B'][0]) / 2, V['A'][1] + 13, lab, col, 12)
    return f.svg()
