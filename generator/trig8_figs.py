#!/usr/bin/env python3
"""Чертежи для конспекта «Тригонометрия в прямоугольном треугольнике» (8 класс). Базовые классы — в par_figs.py."""
import math
from par_figs import Fig, ang, pol, FILL, MUT, GRAY, RED
from konspekt_lib import INK, ORANGE, BLUE, GREEN, PURPLE


def _mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def _angle(f, v, p, q, r, col, fill=True):
    t1, t2 = ang(v, p), ang(v, q)
    if (t2 - t1) % 360 > 180:
        t1, t2 = t2, t1
    f.sector(v, t1, t2, r, col, fill=fill)


def _right(f, v, p, q, s=9, col=INK):
    """значок прямого угла при вершине v (стороны к p и q)"""
    def u(a, b):
        d = math.dist(a, b); return ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
    a, b = u(v, p), u(v, q)
    p1 = (v[0] + a[0] * s, v[1] + a[1] * s); p2 = (v[0] + b[0] * s, v[1] + b[1] * s)
    c = (v[0] + (a[0] + b[0]) * s, v[1] + (a[1] + b[1]) * s)
    f.raw(f'<polyline points="{p1[0]:.1f},{p1[1]:.1f} {c[0]:.1f},{c[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="none" stroke="{col}" stroke-width="1.2"/>')


def fig_names(w=262, h=140):
    """прямоугольный треугольник: противолежащий, прилежащий, гипотенуза"""
    f = Fig(w, h)
    A, C, B = (16, 112), (190, 112), (190, 22)
    f.poly([A, C, B], fill='#f8f7f2')
    _angle(f, A, C, B, 26, ORANGE)
    _right(f, C, A, B)
    f.seg(A, C, BLUE, 2.6); f.seg(C, B, GREEN, 2.6); f.seg(A, B, PURPLE, 2.6)
    f.text(A[0] + 36, A[1] - 6, 'α', ORANGE, 13)
    f.text(96, 128, 'прилежащий катет b', BLUE, 9.5, it=False, weight=600)
    f.text(196, 64, 'противо-', GREEN, 9.5, it=False, anchor='start', weight=600)
    f.text(196, 76, 'лежащий', GREEN, 9.5, it=False, anchor='start', weight=600)
    f.text(196, 88, 'катет a', GREEN, 9.5, it=False, anchor='start', weight=600)
    f.text(88, 54, 'гипотенуза c', PURPLE, 9.5, it=False, weight=600, anchor='middle')
    for p, s, dx, dy in ((A, 'A', -8, 6), (C, 'C', 8, 8), (B, 'B', 0, -6)):
        f.dot(p, INK, 2.2); f.lab(p, s, dx, dy, 12)
    return f.svg()


def fig_similar(w=210, h=128):
    """два прямоугольных треугольника с общим углом α подобны"""
    f = Fig(w, h)
    A = (14, 112); C2, B2 = (196, 112), (196, 14); C1, B1 = (112, 112), (112, 112 - 98 * 98 / 182)
    f.poly([A, C2, B2], fill='#eef3fd'); f.poly([A, C1, B1], fill='#fbe7d8')
    _angle(f, A, C2, B2, 22, ORANGE)
    _right(f, C2, A, B2); _right(f, C1, A, B1)
    f.seg(A, C2, INK, 1.8); f.seg(C2, B2, BLUE, 2.2); f.seg(A, B2, INK, 1.8); f.seg(C1, B1, ORANGE, 2.2)
    f.text(A[0] + 31, A[1] - 5, 'α', ORANGE, 12)
    f.text(C1[0] - 7, (C1[1] + B1[1]) / 2 + 4, 'a₁', ORANGE, 12, anchor='end')
    f.text(C2[0] - 7, (C2[1] + B2[1]) / 2 + 4, 'a₂', BLUE, 12, anchor='end')
    f.text(144, 30, 'c₂', BLUE, 13); f.text(56, 78, 'c₁', ORANGE, 13)
    return f.svg()


def fig_45(w=128, h=118):
    f = Fig(w, h)
    A, C, B = (14, 98), (104, 98), (104, 8)
    f.poly([A, C, B], fill='#f8f7f2')
    _angle(f, A, C, B, 20, ORANGE); _angle(f, B, A, C, 20, ORANGE)
    _right(f, C, A, B)
    f.seg(A, C, BLUE, 2.2); f.seg(C, B, GREEN, 2.2); f.seg(A, B, PURPLE, 2.2)
    f.tick(A, C); f.tick(C, B)
    f.text(42, 92, '45°', ORANGE, 9, it=False, weight=600); f.text(98, 36, '45°', ORANGE, 9, it=False, weight=600, anchor='end')
    f.text(59, 113, '1', BLUE, 12); f.text(113, 58, '1', GREEN, 12); f.text(48, 46, '√2', PURPLE, 12, it=False, weight=600)
    return f.svg()


def fig_30(w=150, h=128):
    """половина равностороннего треугольника со стороной 2"""
    f = Fig(w, h)
    s = 100; hgt = s * math.sqrt(3) / 2
    L, R, T_ = (14, 108), (14 + s, 108), (14 + s / 2, 108 - hgt)
    H = (14 + s / 2, 108)
    f.poly([L, R, T_], fill='#f3f1ea', stroke=GRAY, sw=1)
    f.poly([L, H, T_], fill='#eef3fd')
    _angle(f, L, H, T_, 20, ORANGE); _angle(f, T_, L, H, 22, GREEN)
    _right(f, H, L, T_)
    f.seg(L, H, BLUE, 2.2); f.seg(H, T_, INK, 2.2, ); f.seg(L, T_, PURPLE, 2.2)
    f.seg(H, R, GRAY, 1.2, True); f.seg(T_, R, GRAY, 1.2, True)
    f.text(L[0] + 26, L[1] - 5, '60°', ORANGE, 9, it=False, weight=600)
    f.text(57, T_[1] + 46, '30°', GREEN, 8.5, it=False, weight=600)
    f.text(39, 122, '1', BLUE, 12); f.text(H[0] + 5, 76, '√3', INK, 11.5, it=False, weight=600, anchor='start')
    f.text(24, 58, '2', PURPLE, 12)
    return f.svg()


def fig_height(w=220, h=128):
    """высота из прямого угла: ∠ACH = ∠B, ∠BCH = ∠A"""
    f = Fig(w, h)
    A, B = (12, 108), (208, 108)
    # C на окружности с диаметром AB: угол A = 33°
    al = math.radians(33)
    AC = (B[0] - A[0]) * math.cos(al)
    C = (A[0] + AC * math.cos(al), A[1] - AC * math.sin(al))
    H = (C[0], A[1])
    f.poly([A, B, C], fill='#f8f7f2')
    _angle(f, A, B, C, 22, ORANGE); _angle(f, C, H, B, 22, ORANGE)
    _angle(f, B, A, C, 18, BLUE); _angle(f, C, A, H, 16, BLUE)
    _right(f, C, A, B, 8); _right(f, H, B, C, 7)
    f.seg(A, B, INK, 1.8); f.seg(A, C, INK, 1.8); f.seg(B, C, INK, 1.8); f.seg(C, H, PURPLE, 1.8, True)
    f.text(A[0] + 30, A[1] - 5, 'α', ORANGE, 12); f.text(C[0] + 9, C[1] + 31, 'α', ORANGE, 12)
    f.text(B[0] - 26, B[1] - 4, 'β', BLUE, 12); f.text(C[0] - 9, C[1] + 29, 'β', BLUE, 12)
    for p, s, dx, dy in ((A, 'A', -7, 7), (B, 'B', 7, 7), (C, 'C', 0, -7), (H, 'H', 0, 15)):
        f.dot(p, INK, 2.1); f.lab(p, s, dx, dy, 12)
    return f.svg()


def fig_trap(w=200, h=104):
    """высота и проекция боковой стороны трапеции"""
    f = Fig(w, h)
    A, D, B, Cc = (14, 88), (186, 88), (64, 22), (136, 22)
    H = (B[0], A[1])
    f.poly([A, D, Cc, B], fill='#f8f7f2')
    _angle(f, A, D, B, 20, ORANGE)
    _right(f, H, D, B, 7)
    f.seg(A, D, INK, 1.8); f.seg(B, Cc, INK, 1.8); f.seg(Cc, D, INK, 1.8)
    f.seg(A, B, PURPLE, 2.4); f.seg(B, H, GREEN, 2, True); f.seg(A, H, BLUE, 3)
    f.text(A[0] + 27, A[1] - 4, 'α', ORANGE, 12)
    f.text(26, 50, 'l', PURPLE, 13); f.text(B[0] + 4, 60, 'h = l·sin α', GREEN, 9.5, it=False, anchor='start', weight=600)
    f.text((A[0] + H[0]) / 2, 101, 'l·cos α', BLUE, 9.5, it=False, weight=600)
    return f.svg()


def fig_grid(dx=4, dy=3, nx=7, ny=5, w=None, cell=20, tri=True):
    """ОГЭ №18: угол на клетчатой бумаге; второй луч идёт на dx вправо, dy вверх"""
    W = nx * cell + 2; Hh = ny * cell + 2
    f = Fig(W, Hh)
    for i in range(nx + 1):
        f.seg((1 + i * cell, 1), (1 + i * cell, Hh - 1), '#d9dce6', .8)
    for j in range(ny + 1):
        f.seg((1, 1 + j * cell), (W - 1, 1 + j * cell), '#d9dce6', .8)
    O = (1 + cell, 1 + (ny - 1) * cell)
    P = (O[0] + dx * cell, O[1] - dy * cell)
    Q = (1 + (nx - .3) * cell, O[1])
    K = (P[0], O[1])
    if tri:
        f.poly([O, K, P], fill=FILL[BLUE], op=.55)
        f.seg(K, P, GREEN, 2, True)
        _right(f, K, O, P, 7)
        f.text(P[0] + 6, (P[1] + K[1]) / 2 + 4, str(dy), GREEN, 11, it=False, anchor='start', weight=700)
        f.text((O[0] + K[0]) / 2, O[1] + 14, str(dx), BLUE, 11, it=False, weight=700)
    _angle(f, O, Q, P, 14, ORANGE)
    f.seg(O, Q, INK, 2); f.seg(O, (O[0] + dx * cell * 1.15, O[1] - dy * cell * 1.15), INK, 2)
    f.dot(O, INK, 2.6); f.lab(O, 'O', -8, 4, 12)
    return f.svg()
