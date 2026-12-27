#!/usr/bin/env python3
"""Проверка всех ответов в разборе «ОГЭ №21» (make_oge_21.py): уравнения решает sympy, отбор — по условию."""
from sympy import symbols, Eq, solve, Rational as R, nsimplify

x = symbols('x', real=True)
ERR = []


def root(eq, cond=lambda v: v > 0):
    rs = [r for r in solve(eq, x) if r.is_real and cond(r)]
    assert len(rs) == 1, (eq, rs)
    return rs[0]


def ok(name, got, want):
    good = abs(float(got) - float(want)) < 1e-9
    print(('OK  ' if good else 'ERR ') + f'{name}: {got} (ожидалось {want})')
    if not good:
        ERR.append(name)


def avg(parts):                      # [(s, v)]
    return sum(s for s, v in parts) / sum(R(s) / v for s, v in parts)


# 1 средняя скорость
ok('1 пример', avg([(100, 50), (240, 80), (110, 110)]), 75)
ok('1.1 половины 88 и 72', avg([(1, 88), (1, 72)]), R(396, 5))
ok('1.2 трети 60, 120, 110', avg([(1, 60), (1, 120), (1, 110)]), 88)
# 2 два автомобиля
car = lambda S, d, t: root(Eq(S / (x - d) - S / x, t), lambda v: v > d)
ok('2 пример 560, +10, 1 ч', car(560, 10, 1), 80)
ok('2.1 600, +20, 1 ч', car(600, 20, 1), 120)
ok('2.2 360, +30, 2 ч', car(360, 30, 2), 90)
# 3 обратный путь
back = lambda S, d, t: root(Eq(S / x - S / (x + d), t))
ok('3 пример 240, +20, 1 ч', back(240, 20, 1), 60)
ok('3.1 180, +15, 36 мин', back(180, 15, R(3, 5)), 60)
ok('3.2 150, +10, 30 мин', back(150, 10, R(1, 2)), 50)


# 4 половины пути
def halves(a, b, more):
    rs = [r for r in solve(Eq(2 / x, 1 / (x - a) + R(1, b)), x) if r > a]
    assert len(rs) == 2, rs                      # без условия корней два
    return root(Eq(2 / x, 1 / (x - a) + R(1, b)), lambda v: v > more)


ok('4 пример a=3, 18 км/ч, >10', halves(3, 18, 10), 12)
ok('4.1 a=4, 24 км/ч, >14', halves(4, 24, 14), 16)
ok('4.2 a=5, 30 км/ч, >16', halves(5, 30, 16), 20)
# 5 теплоход со стоянкой
cur = lambda S, u, stop, tot: root(Eq(S / (u + x) + S / (u - x), tot - stop), lambda v: 0 < v < u)
own = lambda S, v, stop, tot: root(Eq(S / (x + v) + S / (x - v), tot - stop), lambda r: r > v)
ok('5 пример течение', cur(192, 20, 6, 26), 4)
ok('5.1 собственная', own(210, 4, 2, 30), 16)
ok('5.2 течение', cur(144, 15, 3, 23), 3)
# 6 плот и лодка
raft = lambda S, v, raft_km, delay: root(Eq(S / (x + v) + S / (x - v), R(raft_km, v) - delay), lambda r: r > v)
ok('6 пример', raft(80, 2, 20, 1), 18)
ok('6.1', raft(105, 3, 39, 1), 18)
ok('6.2', raft(96, 4, 44, 1), 20)


# 7 круговая трасса: за T ч первому осталось d км; второй прошёл круг t ч назад; второй быстрее на a
def ring(T, d, t, a):
    return root(Eq(T * x + d, (T - t) * (x + a)))


ok('7 пример 20 мин, 500 м, 2 мин, +3', ring(R(1, 3), R(1, 2), R(1, 30), 3), 12)
ok('7.1 30 мин, 400 м, 3 мин, +2', ring(R(1, 2), R(2, 5), R(1, 20), 2), 10)
ok('7.2 20 мин, 100 м, 1 мин, +1', ring(R(1, 3), R(1, 10), R(1, 60), 1), 13)
# 8 производительность
det = lambda N, d, t: root(Eq(N / (x - d) - N / x, t), lambda v: v > d)
ok('8 пример 150 дет., +5, 1 ч', det(150, 5, 1), 30)
ok('8.1 96, +4, 2 ч', det(96, 4, 2), 16)
ok('8.2 180, +3, 3 ч', det(180, 3, 3), 15)
# 9 совместная работа
joint = lambda d, tog: root(Eq(1 / x + 1 / (x + d), R(1, tog)))
ok('9 пример +6, вместе 4', joint(6, 4), 6)
ok('9.1 +10, вместе 12', joint(10, 12), 20)
ok('9.2 +5, вместе 6', joint(5, 6), 10)
# 10 сушка: сухое вещество сохраняется
ok('10 пример 80% → 25%, 60 кг', 60 * R(75, 100) / R(20, 100), 225)
ok('10.1 90% → 12%, из 22 кг', 22 * R(10, 100) / R(88, 100), R(5, 2))
ok('10.2 75% → 10%, 45 кг', 45 * R(90, 100) / R(25, 100), 162)
# 11 смешивание
mix = lambda parts: sum(m * p for m, p in parts) / sum(m for m, p in parts)
ok('11 пример 4 л 15% + 6 л 40%', mix([(4, 15), (6, 40)]), 30)
ok('11.1 3 кг 20% + 7 кг 50%', mix([(3, 20), (7, 50)]), 41)
ok('11.2 8 л 25% + 2 л воды', mix([(8, 25), (2, 0)]), 20)


# 12 два сосуда: m1, m2, вместе p, равные массы q → (a, b) доли
def vessels(m1, m2, p, q):
    a, b = symbols('a b')
    s = solve([Eq(m1 * a + m2 * b, (m1 + m2) * R(p, 100)), Eq(a + b, 2 * R(q, 100))], [a, b])
    return s[a], s[b]


a, b = vessels(30, 20, 68, 70)
ok('12 пример: кислоты в первом, кг', 30 * a, 18)
a, b = vessels(12, 8, 65, 60)
ok('12.1 кислоты в первом, кг', 12 * a, R(51, 5))
a, b = vessels(4, 16, 57, 60)
ok('12.2 процент в первом', 100 * a, 65)

# тренировочный набор
ok('набор 1', avg([(1, 60), (1, 90)]), 72)
ok('набор 2', back(200, 10, 1), 40)
ok('набор 3 лодка против течения', root(Eq(77 / (x - 4) - 77 / (x + 4), 2), lambda v: v > 4), 18)
ok('набор 4', 34 * R(15, 100) / R(85, 100), 6)
ok('набор 5', det(60, 2, 1), 12)

# добавлено 27.12
ret = lambda S, d, h: root(Eq(S / (x - d), S / x + h), lambda v: v > d)          # скорость обратно
ok('остановка', ret(90, 3, 1), 18)
ok('остановка .1 (туда)', ret(120, 4, 1) - 4, 20)
ok('остановка .2', ret(70, 4, 2), 14)
meet = lambda S, a, b, h: b * root(Eq(a * (x - h) + b * x, S))
ok('навстречу', meet(140, 15, 25, R(48, 60)), 95)
ok('навстречу .1', meet(99, 12, 18, R(1, 2)), 63)
ok('навстречу .2', meet(182, 20, 30, R(24, 60)), 114)
tr = lambda a, b, l, t: R((a + b) * 1000, 3600) * t - l
ok('поезда', tr(80, 64, 350, 15), 250)
ok('поезда .1', tr(70, 38, 450, 28), 390)
ok('поезда .2', tr(110, 70, 320, 12), 280)
boat = lambda S, v, t: root(Eq(S / (x - v) - S / (x + v), t), lambda r: r > v)
ok('лодка', boat(72, 3, 2), 15)
ok('лодка .1', boat(96, 4, 2), 20)
ok('баржа .2', root(Eq(27 / (x - 3) + 45 / (x + 3), 6), lambda r: r > 3), 12)
ok('трубы л/мин', root(Eq(240 / (x - 4) - 240 / x, 2), lambda r: r > 4), 24)
ok('трубы л/мин .1', root(Eq(270 / x - 270 / (x + 3), 3)), 15)
ok('трубы л/мин .2', root(Eq(120 / (x - 2) - 120 / x, 2), lambda r: r > 2), 12)
def fen(p, q, r):
    s = (R(1, p) + R(1, q) + R(1, r)) / 2
    assert all(s - R(1, k) > 0 for k in (p, q, r))        # у каждого положительная производительность
    return 60 / s
ok('забор', fen(10, 12, 15), 480)
ok('забор .1', fen(12, 15, 20), 600)
ok('забор .2', fen(20, 24, 30), 960)

print('\nошибок:', len(ERR))
