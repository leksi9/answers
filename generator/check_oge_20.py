#!/usr/bin/env python3
"""Проверка всех ответов в разборе «ОГЭ №20» (make_oge_20.py) через sympy."""
from sympy import symbols, Eq, solveset, S, Interval, Union, sqrt, Rational, solve, oo, simplify, FiniteSet
from sympy import reduce_inequalities

x, y = symbols('x y', real=True)
ERR = []


def ok(name, got, want):
    good = simplify(got.symmetric_difference(want)) == S.EmptySet if hasattr(got, 'symmetric_difference') else got == want
    print(('OK  ' if good else 'ERR ') + f'{name}: {got}  (ожидалось {want})')
    if not good:
        ERR.append(name)


def eqn(lhs, rhs=0):
    return solveset(Eq(lhs, rhs), x, S.Reals)


def ineq(expr):
    return reduce_inequalities(expr, x).as_set()


def system(e1, e2):
    return set(tuple(s) for s in solve([e1, e2], [x, y], dict=False))


F = FiniteSet
# 1 группировка
ok('1 пример', eqn(x**3 + 3*x**2, 4*x + 12), F(-3, -2, 2))
ok('1.1', eqn(x**3 + 5*x**2 - 9*x - 45), F(-5, -3, 3))
ok('1.2', eqn(x**3 - 2*x**2 - x + 2), F(-1, 1, 2))
# 2 замена
ok('2 пример', eqn((x - 2)**4 - (x - 2)**2 - 12), F(0, 4))
ok('2.1', eqn((x + 3)**4 - 3*(x + 3)**2 - 4), F(-5, -1))
ok('2.2', eqn((x - 1)**4 - 8*(x - 1)**2 - 9), F(-2, 4))
# 3 сумма квадратов
ok('3 пример', eqn((x**2 - 9)**2 + (x**2 + x - 6)**2), F(-3))
ok('3.1', eqn((x**2 - 25)**2 + (x**2 + 2*x - 15)**2), F(-5))
ok('3.2', eqn((x**2 - 4)**2 + (x**2 - 5*x + 6)**2), F(2))
# 4 степени
ok('4 пример', eqn(x**6, (5*x - 6)**3), F(2, 3))
ok('4.1', eqn(x**6, -(6*x + 8)**3), F(-4, -2))
ok('4.2', eqn(x**4, (3*x - 2)**2), F(1, 2, (-3 - sqrt(17))/2, (-3 + sqrt(17))/2))
# 5 одинаковые слагаемые (ОДЗ)
ok('5 пример', F(*[r for r in eqn(x**2 - 2*x - 8) if r <= 3]), F(-2))
ok('5.1', F(*[r for r in eqn(2*x**2 + x - 6) if r <= 1]), F(-2))
ok('5.2', F(*[r for r in eqn(x**2 - x - 6) if r != 3]), F(-2))
# 6 рациональные неравенства
ok('6 пример', ineq(x**2/(x - 9) <= x), Interval.Ropen(0, 9))
ok('6.1', ineq(x**2/(x + 6) >= x), Interval.Lopen(-6, 0))
ok('6.2', ineq(x**2/(x - 4) >= x), Union(Interval(-oo, 0), Interval.open(4, oo)))
# 7 постоянный числитель
ok('7 пример', ineq(-12/(x**2 + x - 12) >= 0), Interval.open(-4, 3))
ok('7.1', ineq(-15/((x + 1)**2 - 7) >= 0), Interval.open(-1 - sqrt(7), -1 + sqrt(7)))
ok('7.2', ineq(-20/(x**2 - 2*x - 15) <= 0), Union(Interval.open(-oo, -3), Interval.open(5, oo)))
# 8 квадраты
ok('8 пример', ineq((4*x - 3)**2 >= (3*x - 4)**2), Union(Interval(-oo, -1), Interval(1, oo)))
ok('8.1', ineq((6*x - 5)**2 <= (5*x - 6)**2), Interval(-1, 1))
ok('8.2', ineq((2*x - 7)**2 < (7*x - 2)**2), Union(Interval.open(-oo, -1), Interval.open(1, oo)))
# 9 симметричные системы
ok('9 пример', system(Eq(x**2 + y**2, 25), Eq(x*y, 12)), {(3, 4), (4, 3), (-3, -4), (-4, -3)})
ok('9.1', system(Eq(x**2 + y**2, 20), Eq(x*y, -8)), {(4, -2), (-2, 4), (2, -4), (-4, 2)})
ok('9.2', system(Eq(x**2 + y**2, 29), Eq(x*y, 10)), {(2, 5), (5, 2), (-2, -5), (-5, -2)})


# 10 произведение = 0 и дробь
def frac_sys(a, b, num_c, den_c, k):
    sols = set()
    for s in solve([Eq((x - a)*(y - b), 0), Eq(y - num_c, k*(x + y - den_c))], [x, y], dict=True):
        if (s[x] + s[y] - den_c) != 0:
            sols.add((s[x], s[y]))
    return sols


ok('10 пример', frac_sys(6, 5, 2, 8, 4), {(Rational(15, 4), 5)})
ok('10.1', frac_sys(4, 6, 2, 8, 3), {(4, 5), (Rational(10, 3), 6)})
ok('10.2', frac_sys(7, 3, 1, 8, 2), {(6, 3)})
# 11 подстановка
ok('11 пример', system(Eq(3*x**2 - 7*x, y), Eq(3*x - 7, y)), {(1, -4), (Rational(7, 3), 0)})
ok('11.1', system(Eq(2*x**2 + 5*x, y), Eq(2*x + 5, y)), {(1, 7), (Rational(-5, 2), 0)})
ok('11.2', system(Eq(x**2 - 4*x, y), Eq(x - 4, y)), {(1, -3), (4, 0)})

# тренировочный набор
ok('набор 1', eqn(x**3 + 6*x**2, x + 6), F(-6, -1, 1))
ok('набор 2', eqn((x + 1)**4 + (x + 1)**2 - 6), F(-1 - sqrt(2), -1 + sqrt(2)))
ok('набор 3', ineq(-18/((x - 2)**2 - 3) >= 0), Interval.open(2 - sqrt(3), 2 + sqrt(3)))
ok('набор 4', ineq(x**2/(x - 7) <= x), Interval.Ropen(0, 7))
ok('набор 5', system(Eq(x**2 + y**2, 13), Eq(x*y, 6)), {(2, 3), (3, 2), (-2, -3), (-3, -2)})
ok('набор 6', eqn(x**6, (3*x - 2)**3), F(1, 2))

# добавлено 27.12
ok('общая скобка', eqn((x - 1)*(x**2 + 6*x + 9), 5*(x + 3)), F(-4, -3, 2))
ok('общая скобка .1', eqn((x - 3)*(x**2 + 4*x + 4), 6*(x + 2)), F(-3, -2, 4))
ok('общая скобка .2', eqn(x*(x**2 + 2*x + 1), 2*(x + 1)), F(-2, -1, 1))
ok('1/x', eqn(1/x**2 + 2/x - 8), F(Rational(-1, 4), Rational(1, 2)))
ok('1/x .1', eqn(1/x**2 - 1/x - 12), F(Rational(-1, 3), Rational(1, 4)))
ok('1/x .2', eqn(1/(x - 2)**2 + 4/(x - 2) - 5), F(Rational(9, 5), 3))
ok('нер. скобка', solveset((x - 3)**2 < sqrt(5)*(x - 3), x, S.Reals), Interval.open(3, 3 + sqrt(5)))
ok('нер. скобка .1', solveset((x - 1)**2 < sqrt(2)*(x - 1), x, S.Reals), Interval.open(1, 1 + sqrt(2)))
ok('нер. скобка .2', solveset(x**2 - 8*x + 16 > sqrt(6)*(x - 4), x, S.Reals), Union(Interval.open(-oo, 4), Interval.open(4 + sqrt(6), oo)))
ok('трёхчлены', ineq((x**2 - 4*x + 3)*(x**2 + x - 2) >= 0), Union(Interval(-oo, -2), F(1), Interval(3, oo)))
ok('трёхчлены .1', ineq((x**2 + x - 6)*(x**2 - 3*x + 2) <= 0), Union(Interval(-3, 1), F(2)))
ok('трёхчлены .2', ineq((x**2 + 6*x + 5)*(x**2 - 4*x - 5) < 0), Union(Interval.open(-5, -1), Interval.open(-1, 5)))
ok('вычитание', system(Eq(3*x**2 - 2*y**2, -6), Eq(9*x**2 - 6*y**2, 6*y)), {(2, -3), (-2, -3)})
ok('вычитание .1', system(Eq(5*x**2 - 3*y**2, 8), Eq(10*x**2 - 6*y**2, 8*y)), {(2, 2), (-2, 2)})
ok('вычитание .2', system(Eq(2*x**2 - 3*y**2, 15), Eq(6*x**2 - 9*y**2, -45*y)), {(3, -1), (-3, -1)})

print('\nошибок:', len(ERR))
