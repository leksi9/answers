#!/usr/bin/env python3
"""Чертежи для конспекта и ДЗ «Теоремы синусов и косинусов» (SVG). Базовые классы — в par_figs.py."""
import math
from par_figs import Fig, ang, pol, FILL, MUT, GRAY, RED, cube_P, CUBE_V, CUBE_LAB, CUBE_E, _split
from konspekt_lib import INK, ORANGE, BLUE, GREEN, PURPLE


def _mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def _angle_at(f, v, p, q, r, col):
    t1, t2 = ang(v, p), ang(v, q)
    if (t2 - t1) % 360 > 180:
        t1, t2 = t2, t1
    f.sector(v, t1, t2, r, col)


def fig_unit(alpha=40, w=230, h=142):
    """единичная полуокружность: углы α и 180° − α"""
    f = Fig(w, h)
    O = (115, 112); R = 88
    f.seg((10, O[1]), (w - 8, O[1]), GRAY, 1.1); f.seg((O[0], O[1] + 10), (O[0], 10), GRAY, 1.1)
    f.raw(f'<path d="M{O[0] - R} {O[1]} A{R} {R} 0 0 1 {O[0] + R} {O[1]}" fill="none" stroke="{INK}" stroke-width="1.3"/>')
    P1 = pol(*O, R, alpha); P2 = pol(*O, R, 180 - alpha)
    f.sector(O, 0, alpha, 18, BLUE)
    f.sector(O, 0, 180 - alpha, 26, ORANGE, fill=False, sw=1.2)
    f.seg(O, P1, BLUE, 1.8); f.seg(O, P2, ORANGE, 1.8)
    f.seg(P1, (P1[0], O[1]), BLUE, 1.2, True); f.seg(P2, (P2[0], O[1]), ORANGE, 1.2, True)
    f.seg(P2, P1, GREEN, 1, True)
    f.seg((O[0], O[1]), (P1[0], O[1]), BLUE, 3); f.seg((O[0], O[1]), (P2[0], O[1]), ORANGE, 3)
    f.dot(P1, BLUE, 2.4); f.dot(P2, ORANGE, 2.4)
    f.text(P1[0] + 8, P1[1] - 4, 'α', BLUE, 12, anchor='start')
    f.text(P2[0] - 6, P2[1] - 6, '180° − α', ORANGE, 10.5, anchor='end')
    f.text((O[0] + P1[0]) / 2, O[1] + 14, 'cos α', BLUE, 10)
    f.text((O[0] + P2[0]) / 2, O[1] + 14, '−cos α', ORANGE, 10)
    f.text(O[0], h - 1, 'sin α = sin(180° − α)', GREEN, 9.5, it=False)
    f.text(O[0] + R + 2, O[1] + 12, '1', MUT, 10, it=False)
    f.text(O[0] - R - 2, O[1] + 12, '−1', MUT, 10, it=False)
    return f.svg()


def fig_sine(w=200, h=176):
    f = Fig(w, h)
    O = (100, 90); R = 72
    A, B, C = pol(*O, R, 205), pol(*O, R, 105), pol(*O, R, 335)
    f.raw(f'<circle cx="{O[0]}" cy="{O[1]}" r="{R}" fill="#f8f7f2" stroke="{GRAY}" stroke-width="1.2"/>')
    f.seg(O, pol(*O, R, 60), PURPLE, 1.4, True)
    f.text(pol(*O, R * .3, 60)[0] - 9, pol(*O, R * .3, 60)[1] - 2, 'R', PURPLE, 12)
    for v, p, q, col in ((A, B, C, ORANGE), (B, C, A, BLUE), (C, A, B, GREEN)):
        _angle_at(f, v, p, q, 14, col)
    f.seg(B, C, ORANGE, 2.2); f.seg(A, C, BLUE, 2.2); f.seg(A, B, GREEN, 2.2)
    for (p, q), s, col, (dx, dy) in (((B, C), 'a', ORANGE, (12, 12)), ((A, C), 'b', BLUE, (0, 14)), ((A, B), 'c', GREEN, (-10, -2))):
        m = _mid(p, q); f.text(m[0] + dx, m[1] + dy, s, col, 13)
    for p, s, dx, dy in ((A, 'A', -9, 6), (B, 'B', 0, -7), (C, 'C', 9, 7)):
        f.dot(p, INK, 2.2); f.lab(p, s, dx, dy, 12)
    f.dot(O, PURPLE, 2); f.lab(O, 'O', -8, 4, 11, PURPLE)
    return f.svg()


def fig_cos(w=210, h=120, labs=('a', 'b', 'c'), ang_lab='C'):
    f = Fig(w, h)
    C, A, B = (20, 100), (190, 100), (80, 18)
    _angle_at(f, C, A, B, 20, PURPLE)
    f.seg(C, B, ORANGE, 2.2); f.seg(C, A, BLUE, 2.2); f.seg(A, B, GREEN, 2.4)
    for (p, q), s, col, (dx, dy) in (((C, B), labs[0], ORANGE, (-10, 0)), ((C, A), labs[1], BLUE, (0, 15)), ((A, B), labs[2], GREEN, (9, -4))):
        m = _mid(p, q); f.text(m[0] + dx, m[1] + dy, s, col, 13)
    f.text(C[0] + 30, C[1] - 6, ang_lab, PURPLE, 12)
    for p, s, dx, dy in ((C, 'C', -8, 6), (A, 'A', 8, 6), (B, 'B', 0, -6)):
        f.dot(p, INK, 2.2); f.lab(p, s, dx, dy, 12)
    return f.svg()


def fig_pgram_diag(w=210, h=112):
    f = Fig(w, h)
    A, B, C, D = (14, 96), (64, 18), (196, 18), (146, 96)
    f.poly([A, B, C, D], '#f6f5f0', 'none')
    _angle_at(f, A, D, B, 16, PURPLE); _angle_at(f, B, A, C, 14, ORANGE)
    f.seg(A, C, GREEN, 1.8); f.seg(B, D, BLUE, 1.8)
    f.poly([A, B, C, D], 'none', INK, 1.6)
    f.text(30, 50, 'a', INK, 13); f.text(80, 110, 'b', INK, 13)
    f.text(150, 42, 'd₁', GREEN, 12); f.text(70, 50, 'd₂', BLUE, 12)
    f.text(42, 90, 'α', PURPLE, 11)
    for p, s, dx, dy in ((A, 'A', -7, 8), (B, 'B', -6, -5), (C, 'C', 6, -5), (D, 'D', 6, 9)):
        f.dot(p, INK, 2); f.lab(p, s, dx, dy, 11)
    return f.svg()


def fig_median(w=200, h=112):
    f = Fig(w, h)
    A, B, C = (14, 98), (186, 98), (70, 14)
    M = _mid(A, B)
    f.poly([A, B, C], '#f6f5f0', INK, 1.5)
    f.seg(C, M, ORANGE, 2.1)
    f.tick(A, M, 1); f.tick(M, B, 1)
    f.text(32, 52, 'b', INK, 13); f.text(136, 52, 'a', INK, 13); f.text(56, 111, 'c', INK, 13)
    f.text(92, 62, 'm', ORANGE, 13)
    for p, s, dx, dy in ((A, 'A', -7, 6), (B, 'B', 7, 6), (C, 'C', 0, -6), (M, 'M', 0, 13)):
        f.dot(p, INK, 2); f.lab(p, s, dx, dy, 11)
    return f.svg()


def fig_cube_m(w=180, h=150):
    """куб, M — середина DD₁, треугольник AMD₁, BC₁ ∥ AD₁"""
    P = cube_P()
    V = {k: P(*v) for k, v in CUBE_V.items()}
    M = P(0, 1, 0.5)
    f = Fig(w, h)
    f.poly([V['A'], M, V['D_1']], FILL[ORANGE], 'none', op=.85)
    for e in CUBE_E:
        a, b = _split(e)
        f.seg(V[a], V[b], GRAY, 1.1, 'D' in (a, b))
    f.seg(V['B'], V['C_1'], BLUE, 2.1)
    f.seg(V['A'], V['D_1'], BLUE, 1.8, True)
    f.seg(V['A'], M, ORANGE, 2.1, True); f.seg(M, V['D_1'], ORANGE, 1.6, True)
    for v, (dx, dy) in CUBE_LAB.items():
        f.dot(V[v], INK, 1.9); f.lab(V[v], v, dx, dy, 11)
    f.dot(M, ORANGE, 2.2); f.lab(M, 'M', 10, 4, 11, ORANGE)
    return f.svg()


def fig_pyr4(w=190, h=150, tri=('S', 'A', 'B')):
    f = Fig(w, h)
    V = {'A': (22, 128), 'B': (118, 128), 'C': (170, 94), 'D': (74, 94), 'S': (96, 12)}
    f.poly([V[x] for x in tri], FILL[ORANGE], 'none', op=.85)
    for p, q in (('A', 'D'), ('D', 'C'), ('S', 'D')):
        f.seg(V[p], V[q], GRAY, 1.1, True)
    for p, q in (('A', 'B'), ('B', 'C'), ('S', 'A'), ('S', 'B'), ('S', 'C')):
        f.seg(V[p], V[q], INK, 1.4)
    for p, (dx, dy) in (('A', (-8, 8)), ('B', (4, 13)), ('C', (9, 4)), ('D', (-6, -5)), ('S', (0, -5))):
        f.dot(V[p], INK, 2); f.lab(V[p], p, dx, dy, 11)
    return f.svg()
