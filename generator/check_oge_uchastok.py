#!/usr/bin/env python3
"""Проверка всех ответов в разборе «ОГЭ №1–5. Участок» (make_oge_uchastok.py).

План — в клетках (сторона клетки 2 м), начало координат в левом нижнем углу участка.
Описание плана общее с генератором: PLAN ниже импортируется оттуда.
"""
import math
from itertools import product

C = 2  # метров в клетке
W, H = 16, 12  # участок в клетках

# прямоугольники (x0, y0, x1, y1) в клетках; дом — прямоугольник с вырезом
GARAGE = (0, 0, 3, 3)
SHED = (10, 0, 13, 2)
PAD = (3, 0, 10, 2)          # площадка между гаражом и сараем (у ворот)
HOUSE = (6, 7, 12, 11)
HOUSE_CUT = (10, 7, 12, 8)   # вырез в правом нижнем углу дома
GARDEN = (13, 5, 16, 12)     # огород
GREEN = (14, 8, 16, 11)      # теплица внутри огорода
BATH = (0, 10, 2, 12)
PATHS = [(8, 2, 8.5, 7), (8.5, 5, 13, 5.5), (2, 10.5, 6, 11)]
GATE = (7, 9)
DIGITS = {'баня': 1, 'дом': 2, 'теплица': 3, 'гараж': 4, 'сарай': 5, 'огород': 6}

area = lambda r: (r[2] - r[0]) * (r[3] - r[1]) * C * C
house_area = area(HOUSE) - area(HOUSE_CUT)
plot = W * H * C * C
paths_m2 = sum(area(p) for p in PATHS)
pad_m2 = area(PAD)


def overlap(a, b):
    return min(a[2], b[2]) > max(a[0], b[0]) and min(a[3], b[3]) > max(a[1], b[1])


def pts(r, step=0.25):
    """Точки на границе прямоугольника."""
    x0, y0, x1, y1 = r
    out = []
    n = int(round((x1 - x0) / step)); m = int(round((y1 - y0) / step))
    for i in range(n + 1):
        out += [(x0 + i * step, y0), (x0 + i * step, y1)]
    for j in range(m + 1):
        out += [(x0, y0 + j * step), (x1, y0 + j * step)]
    return out


def house_pts(step=0.25):
    """Граница дома с вырезом."""
    poly = [(6, 7), (10, 7), (10, 8), (12, 8), (12, 11), (6, 11), (6, 7)]
    out = []
    for (ax, ay), (bx, by) in zip(poly, poly[1:]):
        n = int(round(max(abs(bx - ax), abs(by - ay)) / step))
        out += [(ax + (bx - ax) * k / n, ay + (by - ay) * k / n) for k in range(n + 1)]
    return out


def dist(A, B):
    return min(math.hypot(a[0] - b[0], a[1] - b[1]) for a, b in product(A, B)) * C


# --- корректность плана: ничего не пересекается, всё внутри участка
objs = {'гараж': GARAGE, 'сарай': SHED, 'площадка': PAD, 'дом': HOUSE, 'огород': GARDEN, 'баня': BATH}
names = list(objs)
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        assert not overlap(objs[names[i]], objs[names[j]]), (names[i], names[j])
for p in PATHS:
    for n, r in objs.items():
        assert not overlap(p, r), (p, n)
assert GREEN[0] >= GARDEN[0] and GREEN[2] <= GARDEN[2] and GREEN[1] >= GARDEN[1] and GREEN[3] <= GARDEN[3]
assert PAD[0] <= GATE[0] and GATE[1] <= PAD[2]
for r in objs.values():
    assert 0 <= r[0] and r[2] <= W and 0 <= r[1] and r[3] <= H

errors = 0


def ok(name, got, want):
    global errors
    good = (got == want) if isinstance(want, str) else abs(got - want) < 1e-6
    errors += not good
    print(f"{'OK ' if good else 'ERR'} {name}: {got} (в файле {want})")


seq = lambda *o: ''.join(str(DIGITS[x]) for x in o)
pct = lambda a, b: (a - b) / b * 100

print('площади:', {k: area(v) for k, v in objs.items()}, 'дом', house_area, 'теплица', area(GREEN),
      'участок', plot, 'дорожки', paths_m2)
# тип 1
ok('1 пример', seq('дом', 'баня', 'сарай', 'теплица'), '2153')
ok('1 а', seq('гараж', 'огород', 'теплица', 'баня'), '4631')
ok('1 б', seq('сарай', 'гараж', 'дом', 'огород'), '5426')
# тип 2 площадь
ok('2 пример дом', house_area, 88)
ok('2 а гараж', area(GARAGE), 36)
ok('2 б открытый грунт', area(GARDEN) - area(GREEN), 60)
# тип 3 периметр
ok('3 пример фундамент дома', 2 * ((HOUSE[2] - HOUSE[0]) + (HOUSE[3] - HOUSE[1])) * C, 40)
ok('3 а участок', 2 * (W + H) * C, 112)
ok('3 б забор без ворот', 2 * (W + H) * C - (GATE[1] - GATE[0]) * C, 108)
# тип 4 расстояния
ok('4 пример гараж–дом', dist(pts(GARAGE), house_pts()), 10)
ok('4 а баня–дом', dist(pts(BATH), house_pts()), 8)
ok('4 б сарай–дом', dist(pts(SHED), house_pts()), 10)
ok('4 в теплица–дом', dist(pts(GREEN), house_pts()), 4)
# тип 5 плитка 1×1 м: 1 плитка на 1 м²
ok('5 пример дорожки, по 4 шт.', math.ceil(paths_m2 / 4), 7)
ok('5 а площадка, по 6 шт.', math.ceil(pad_m2 / 6), 10)
ok('5 б всё, упаковка на 3,5 м²', math.ceil((paths_m2 + pad_m2) / 3.5), 24)
# тип 6 проценты
ok('6 пример дом от участка, до целого', round(house_area / plot * 100), 11)
ok('6 а гараж больше сарая', pct(area(GARAGE), area(SHED)), 50)
ok('6 б теплица от огорода, до целого', round(area(GREEN) / area(GARDEN) * 100), 29)
# тип 7 отопление
heat = lambda g, e: (g[0] + g[1] - e[0] - e[1]) / (e[2] * e[3] - g[2] * g[3])
ok('7 пример', heat((24000, 15000, 1.2, 5), (18000, 12000, 5, 4.8)), 500)
ok('7 а', heat((21000, 12670, 1.5, 4.8), (17000, 11000, 4.5, 4.4)), 450)
ok('7 б', heat((18000, 16296, 1.2, 5.2), (15000, 9000, 5.2, 4.5)), 600)
# тип 8 краска


def paint(S, shops):
    return min(math.ceil(round(S * r / m, 9)) * p + d for r, m, p, d in shops)


ok('8 пример', paint(180, [(0.5, 4, 1600, 500), (0.3, 3, 1900, 800)]), 35000)
ok('8 а', paint(210, [(0.4, 5, 2100, 300), (0.5, 6, 2300, 700)]), 36000)
ok('8 б', paint(150, [(0.6, 4, 1500, 400), (0.45, 5, 2000, 600)]), 28600)
# полный набор
ok('Итог 1', seq('баня', 'огород', 'гараж', 'дом'), '1642')
ok('Итог 2 теплица–дом', dist(pts(GREEN), house_pts()), 4)
ok('Итог 3 площадка от участка, до целого', round(pad_m2 / plot * 100), 7)
ok('Итог 4 дорожки и площадка, по 5 шт.', math.ceil((paths_m2 + pad_m2) / 5), 17)
ok('Итог 5 краска', paint(224, [(0.4, 5, 2400, 600), (0.3, 4, 2100, 900)]), 36600)
print('ошибок:', errors)
