#!/usr/bin/env python3
"""Проверка всех ответов в разборе «ОГЭ №1–5. Печь для бани» (make_oge_pech.py).

Данные сюжета берутся отсюда и в генератор.
"""
import math

# ---------------------------------------------------------------- основной сюжет
ROOM = (3.4, 2.5, 2.0)          # длина, ширина, высота, м
DOOR = (70, 1.8)                # ширина, см; высота, м
STOVES = {                      # номер: (тип, (мин, макс) объём, масса, цена)
    1: ('дровяная', (8, 14), 42, 18500),
    2: ('дровяная', (12, 18), 55, 23000),
    3: ('электрическая', (9, 17.5), 18, 17600),
}
CABLE = 5900

# ---------------------------------------------------------------- полный набор
ROOM_F = (3.5, 2.4, 2.0)
DOOR_F = (60, 1.8)
STOVES_F = {
    1: ('дровяная', (8, 15), 45, 19000),
    2: ('дровяная', (10, 17.5), 52, 24000),
    3: ('электрическая', (9, 18), 20, 18400),
}
CABLE_F = 6000

r2 = lambda x: round(x + 1e-9, 2)


def vol(room):
    a, b, c = room
    return r2(a * b * c)


def walls(room, door):
    a, b, c = room
    return r2(2 * (a + b) * c - door[0] / 100 * door[1])


def fits(stoves, v, kind=None):
    return [n for n, (t, (lo, hi), m, p) in stoves.items() if lo <= v <= hi and (kind is None or t == kind)]


def match(stoves, key, values):
    """key: 'mass' | 'price' | 'max' | 'min' — последовательность номеров печей."""
    f = {'mass': lambda s: s[2], 'price': lambda s: s[3], 'max': lambda s: s[1][1], 'min': lambda s: s[1][0]}[key]
    return ''.join(str(next(n for n, s in stoves.items() if f(s) == v)) for v in values)


def wood_fit(stoves, room):
    w = fits(stoves, vol(room), 'дровяная')
    assert len(w) == 1, w
    return w[0]


def money(x):
    assert abs(x - round(x)) < 1e-6, x
    return round(x)


def arch(h, w):                 # центр в середине нижней стороны
    return math.hypot(h, w / 2)


def segment(w, side, top):      # хорда w, стрелка top - side
    s = top - side
    return (w / 2) ** 2 / (2 * s) + s / 2


ERR = []


def eq(name, got, want):
    ok = (abs(got - want) < 1e-6) if isinstance(want, (int, float)) and not isinstance(want, bool) else got == want
    print(('OK  ' if ok else 'ERR ') + f'{name}: {got} (ожидалось {want})')
    if not ok:
        ERR.append(name)


S = STOVES
V = vol(ROOM)
W2 = wood_fit(S, ROOM)
E3 = 3
eq('объём основной парной', V, 17)
eq('подходит дровяная №', W2, 2)
eq('электрическая подходит по объёму', E3 in fits(S, V), True)

# тип 1
eq('т1 пример массы 55 18 42', match(S, 'mass', [55, 18, 42]), '231')
eq('т1.1 цены 17600 18500 23000', match(S, 'price', [17600, 18500, 23000]), '312')
eq('т1.2 массы 42 55 18', match(S, 'mass', [42, 55, 18]), '123')
# тип 2
eq('т2 пример наиб. 17,5 14 18', match(S, 'max', [17.5, 14, 18]), '312')
eq('т2.1 наим. 12 9 8', match(S, 'min', [12, 9, 8]), '231')
eq('т2.2 наиб. 14 18 17,5', match(S, 'max', [14, 18, 17.5]), '123')
# тип 3
eq('т3 пример объём', V, 17)
eq('т3.1 площадь пола', r2(ROOM[0] * ROOM[1]), 8.5)
eq('т3.2 объём 3,2×2,5×2,1', vol((3.2, 2.5, 2.1)), 16.8)
eq('т3.3 потолок 3,6×2', r2(3.6 * 2), 7.2)
# тип 4
eq('т4 пример стены', walls(ROOM, DOOR), 22.34)
eq('т4.1 стены 3,2×2,5×2,1, дверь 60×1,8', walls((3.2, 2.5, 2.1), (60, 1.8)), 22.86)
eq('т4.2 стены 3×2,4×2,2, дверь 64×2', walls((3.0, 2.4, 2.2), (64, 2.0)), 22.48)
# тип 5
wood = S[W2][3]
el = S[E3][3]
eq('т5 пример дешевле с установкой', money(el + CABLE - wood), 500)
eq('т5.1 дороже без установки', money(wood - el), 5400)
# тип 6
eq('т6 пример дровяная + доставка 1300', wood + 1300, 24300)
eq('т6.1 дровяная + доставка 1500', wood + 1500, 24500)
eq('т6.2 электрическая + установка + доставка 900', el + CABLE + 900, 24400)
# тип 7
eq('т7 пример 42 кг −15%', money(S[1][3] * 0.85), 15725)
eq('т7.1 электрическая −10%', money(el * 0.9), 15840)
eq('т7.2 55 кг −12%', money(S[2][3] * 0.88), 20240)
# тип 8
eq('т8 пример №3, скидка 20%', money(el / 0.8), 22000)
eq('т8.1 №1, скидка 26%', money(S[1][3] / 0.74), 25000)
eq('т8.2 №2, скидка 20%', money(S[2][3] / 0.8), 28750)


def deliv(price, d, limit, pt, pd):
    return money(price * (1 - pt) + d * (1 - pd)) if price > limit else price + d


eq('т9 пример №2', deliv(S[2][3], 1200, 20000, .10, .25), 21600)
eq('т9.1 №1 (скидки нет)', deliv(S[1][3], 1200, 20000, .10, .25), 19700)
eq('т9.2 №3, порог 17000, 5% и 30%, доставка 1000', deliv(S[3][3], 1000, 17000, .05, .30), 17420)
# тип 10
eq('т10 пример 48, 40', arch(48, 40), 52)
eq('т10.1 45, 56', arch(45, 56), 53)
eq('т10.2 40, 60', arch(40, 60), 50)
# тип 11
eq('т11 пример 48/40/48', segment(48, 40, 48), 40)
eq('т11.1 40/45/50', segment(40, 45, 50), 42.5)
eq('т11.2 60/40/50', segment(60, 40, 50), 50)

# полный набор
F = STOVES_F
VF = vol(ROOM_F)
WF = wood_fit(F, ROOM_F)
eq('набор: объём', VF, 16.8)
eq('набор: подходит дровяная №', WF, 2)
eq('набор 1: массы 20 52 45', match(F, 'mass', [20, 52, 45]), '321')
eq('набор 2: стены', walls(ROOM_F, DOOR_F), 22.52)
eq('набор 3: дешевле с установкой', money(F[3][3] + CABLE_F - F[WF][3]), 400)
eq('набор 4: №1 в прошлом году, скидка 24%', money(F[1][3] / 0.76), 25000)
eq('набор 5: арка 36, 30', arch(36, 30), 39)

print('\nошибок:', len(ERR))
