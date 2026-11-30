#!/usr/bin/env python3
"""Численная проверка ответов конспекта и ДЗ «Теоремы синусов и косинусов»."""
from math import sqrt, sin, cos, radians as r, degrees, acos, isclose, dist
ok = lambda a, b: isclose(a, b, abs_tol=1e-9)
def side(a, b, C): return sqrt(a*a + b*b - 2*a*b*cos(r(C)))
def angle(a, b, c): return degrees(acos((a*a + b*b - c*c) / (2*a*b)))  # угол против c
def med(a, b, c): return sqrt(2*a*a + 2*b*b - c*c) / 2
def lines_cos(p, q, u, v):
    d1 = [q[i]-p[i] for i in range(3)]; d2 = [v[i]-u[i] for i in range(3)]
    return abs(sum(x*y for x, y in zip(d1, d2))) / sqrt(sum(x*x for x in d1)) / sqrt(sum(x*x for x in d2))
def tri_cos(p, q, s):  # косинус угла при вершине p
    a, b, c = dist(p, q), dist(p, s), dist(q, s); return (a*a + b*b - c*c) / (2*a*b)
h3 = sqrt(3)/2
K = {
 1: (2*sin(r(150)) + 4*cos(r(120)), -1), 2: (0.5*10*12*sin(r(150)), 30), 4: (10/(2*sin(r(30))), 10),
 5: (6*sqrt(3)*sin(r(45))/sin(r(60)), 6*sqrt(2)), 6: (side(3, 5, 120), 7), 7: (angle(5, 8, 7), 60),
 9: (side(8, 3, 60), 7), 10: (angle(7, 8, 13), 120), 11: ((side(4, 6, 60), side(4, 6, 120)), (2*sqrt(7), 2*sqrt(19))),
 12: (med(4, 6, 8), sqrt(10)), 13: (13*14*15/(4*84), 65/8), 14: (6*sin(r(45))/sin(r(30)), 6*sqrt(2)),
 15: (sqrt(2*(25+49) - 36), 4*sqrt(7)),  17: (angle(1, 1, sqrt(2)), 90), 18: ((25+25-36)/50, 7/25),
 19: (lines_cos((0,0,0), (.5,0,1), (1,0,0), (1,1,1)), sqrt(10)/5),
 20: (lines_cos((0,0,0), (3,4,12), (0,0,12), (3,4,0)), 119/169),
 22: ((36+16-36)/48, 1/3),
 23: (lines_cos((0,0,0), (2,0,2), (2,0,0), (1,2*h3,2)), 1/4),
 24: (3*sqrt(2)/(2*sin(r(60))), sqrt(6)),
}
# 21: правильный тетраэдр с ребром 1, M — середина BC
A, B, C = (0,0,0), (1,0,0), (.5,h3,0); D = (.5, h3/3, sqrt(2/3)); M = (.75, h3/2, 0)
K[21] = (tri_cos(M, A, D), 1/3)
# 16: площадь
cB = (16+36-64)/48; K[16] = ((cB, 0.5*4*6*sqrt(1-cB*cB)), (-0.25, 3*sqrt(15)))
# пример конспекта: куб, M — середина DD1, AM и BC1
K['ex8'] = (lines_cos((0,0,0), (0,1,.5), (1,0,0), (1,1,1)), 3*sqrt(10)/10)
D_ = {
 1: (2*cos(r(120)) + sqrt(2)*sin(r(135)), 0), 2: (0.5*8*9*sin(r(30)), 18), 3: (12/(2*sin(r(30))), 12),
 4: (4*sqrt(2)*sin(r(60))/sin(r(45)), 4*sqrt(3)), 5: (side(5, 3, 120), 7), 6: (angle(7, 15, 13), 60),
 8: ((side(3, 5, 120), side(3, 5, 60)), (7, sqrt(19))), 9: (med(5, 7, 6), 2*sqrt(7)),
 10: ((angle(5, 6, 7), 0.5*5*6*sin(r(angle(5, 6, 7)))), (degrees(acos(0.2)), 6*sqrt(6))),
 11: ((25+25-64)/50, -7/25), 12: ((9+16-9)/24, 2/3),
 13: (lines_cos((0,0,0), (1,0,.5), (0,1,1), (1,1,0)), sqrt(10)/10),
 14: (lines_cos((2,0,0), (0,2,1), (2,0,1), (0,2,0)), 7/9),
 15: (degrees(acos(lines_cos((0,0,0), (1,0,sqrt(2)), (1,0,0), (.5,h3,sqrt(2))))), 60),
}
assert 81 > 25 + 49 and 121 > 36 + 64  # вид треугольников
for name, tab in (('конспект', K), ('ДЗ', D_)):
    for n, (got, ans) in tab.items():
        g = got if isinstance(got, (tuple, list)) else [got]
        e = ans if isinstance(ans, (tuple, list)) else [ans]
        assert all(ok(x, y) for x, y in zip(g, e)), (name, n, got, ans)
print('all ok:', len(K), '+', len(D_))
