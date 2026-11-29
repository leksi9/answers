#!/usr/bin/env python3
"""Численная проверка ответов про углы в кубе и пирамиде (конспект и ДЗ «Параллельность прямых»)."""
import math
V = {'A': (0,0,0), 'B': (1,0,0), 'C': (1,1,0), 'D': (0,1,0),
     'A1': (0,0,1), 'B1': (1,0,1), 'C1': (1,1,1), 'D1': (0,1,1)}
h = 1 / math.sqrt(2)
V.update({'S': (.5, .5, h)})  # правильная пирамида SABCD с рёбрами 1

def vec(p, q): return tuple(V[q][i] - V[p][i] for i in range(3))
def angle(l1, l2):
    u, v = vec(*l1), vec(*l2)
    c = abs(sum(a*b for a, b in zip(u, v))) / math.dist((0,0,0), u) / math.dist((0,0,0), v)
    return round(math.degrees(math.acos(min(1, c))), 6)

checks = [  # (прямая 1, прямая 2, ответ)
    (('A','B1'), ('B','C1'), 60), (('A1','B'), ('C','D'), 45),           # примеры конспекта
    (('A','A1'), ('B','C'), 90), (('A','C'), ('B1','D1'), 90),           # задачи 17–20
    (('A1','C1'), ('B1','C'), 60), (('A','D1'), ('B','C'), 45),
    (('S','A'), ('B','C'), 60),                                           # задача 24
    (('B','B1'), ('A','D'), 90), (('A','D1'), ('B','C'), 45),            # ДЗ 11–13
    (('A1','B'), ('B1','D1'), 60), (('A','B'), ('S','C'), 60),           # ДЗ 15 (KL ∥ AB)
]
for l1, l2, ans in checks:
    got = angle(l1, l2)
    assert abs(got - ans) < 1e-6, (l1, l2, got, ans)
print('all', len(checks), 'ok')
