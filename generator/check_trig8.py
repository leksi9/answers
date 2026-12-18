#!/usr/bin/env python3
"""Численная проверка ответов конспекта «Тригонометрия в прямоугольном треугольнике» (8 класс)."""
from math import sqrt, sin, cos, tan, radians as r, degrees, atan, isclose, hypot
ok = lambda a, b: isclose(a, b, abs_tol=1e-9)
K = {}
AB = hypot(12, 5); K[1] = ((5/AB, 12/AB, 5/12), (5/13, 12/13, 5/12))
K[2] = (15*.6, 9); K[3] = (40*.45, 18); K[4] = (8*1.5, 12); K[5] = (12/.4, 30); K[6] = (9/.75, 12); K[7] = (6/.75, 8)
K[8] = (24/hypot(7, 24), .96)
K[9] = ((sqrt(1-.64), .8/sqrt(1-.64)), (.6, 4/3))
s10 = sqrt(1-(7/25)**2); K[10] = ((s10, s10/(7/25)), (.96, 24/7))
K[11] = (1/sqrt(1+(8/15)**2), 15/17); K[12] = (sqrt(1-7/16), .75)
K[13] = (sin(r(30))*cos(r(60))+sin(r(45))**2, .75); K[14] = (tan(r(60))*tan(r(30))-cos(r(30))**2, .25)
K[15] = ((16*sin(r(30)), 16*cos(r(30))), (8, 8*sqrt(3))); K[16] = ((6/cos(r(60)), 6*tan(r(60))), (12, 6*sqrt(3)))
K[17] = (degrees(atan(3/(3*sqrt(3)))), 30); K[18] = (8*sqrt(2)*cos(r(45)), 8)
K[19] = (25*.6*.6, 9); K[20] = (20*.6, 12); K[21] = (15*.6, 9)
h = sqrt(400-256); K[22] = ((16/20, h/20, h/16), (.8, .6, .75)); K[23] = (12/.6, 20)
K[24] = ((3/cos(r(60)), 3*tan(r(60))), (6, 3*sqrt(3))); K[25] = (10*7*sin(r(30)), 35); K[26] = (12*sin(r(30)), 6)
K[27] = (2/5, .4); K[28] = (6*sin(r(60)), 3*sqrt(3))
ch = sqrt(9*16); K[29] = (ch/9, 4/3)
k = 36/(3+4+5); K[30] = (5*k, 15)
A = degrees(atan(4*sqrt(3)/4)); ab = hypot(4, 4*sqrt(3)); K[31] = ((A, ab/2), (60, 4))
# примеры конспекта
E = [(6/10, .6), (25*.8, 20), (sqrt(625-400), 15), (12*.75, 9), (7/.35, 20), (sqrt(1-21/25), .4), (1/sqrt(1+25/144), 12/13),
     (12*sin(r(30)), 6), (12*cos(r(30)), 6*sqrt(3)), (8*sin(r(60)), 4*sqrt(3)), (2*.5+sqrt(3)*tan(r(60))-cos(r(45))**2, 3.5),
     (degrees(atan(4/(4*sqrt(3)))), 30), (5/cos(r(60)), 10), (50*.8*.8, 32), (50*.8*.6, 24), (10*.8, 8),
     ((14/2)*3*tan(r(45)), 21), (10*.6*2, 12), (sqrt(100-36), 8), (6*sin(r(30))*8, 24), (6/tan(r(30)), 6*sqrt(3))]
bad = 0
for n, (x, y) in list(K.items()) + [(f'e{i}', v) for i, v in enumerate(E)]:
    xs, ys = (x if isinstance(x, tuple) else (x,)), (y if isinstance(y, tuple) else (y,))
    if not all(ok(u, v) for u, v in zip(xs, ys)): print('FAIL', n, x, y); bad += 1
print('all ok' if not bad else f'{bad} fail')
