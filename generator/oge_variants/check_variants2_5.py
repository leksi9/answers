"""Проверка ответов вариантов 2–5 (вариант 1 — verify.py)."""
import math
import sympy as sp
from fractions import Fraction as F

x, y, v, m, t = sp.symbols('x y v m t', real=True)
ans = {}


def count_roots(f_left, f_right, mval, split=0):
    """Число решений f(x)=m для кусочной функции: f_left при x<split, f_right при x>=split."""
    n = 0
    for r in sp.solve(sp.Eq(f_left, mval), x):
        if r.is_real and r < split:
            n += 1
    for r in sp.solve(sp.Eq(f_right, mval), x):
        if r.is_real and r >= split:
            n += 1
    return n


# ================= ВАРИАНТ 2 (участок) =================
V = {}
# план 30×20, клетка 1 м; объекты (x0,y0,x1,y1)
house = (11, 11, 20, 19); bath = (20, 1, 26, 5); garage = (2, 1, 8, 6)
green = (23, 12, 29, 16); garden = (1, 10, 8, 18)
area = lambda r: (r[2] - r[0]) * (r[3] - r[1])
paths = [(15, 0, 16, 11), (4, 8, 26, 9), (25, 9, 26, 12), (4, 9, 5, 10), (16, 3, 20, 4), (8, 3, 15, 4)]
cells = set()
for (a, b, c, d) in paths:
    for i in range(a, c):
        for j in range(b, d):
            cells.add((i, j))
# пересечения дорожек с объектами недопустимы
for r in [house, bath, garage, green, garden]:
    for (i, j) in cells:
        assert not (r[0] <= i < r[2] and r[1] <= j < r[3]), (r, i, j)
V[2] = area(house)
tiles = len(cells) * 4
V[3] = math.ceil(tiles / 10)
V[4] = (area(house) - area(bath)) / area(bath) * 100
V[5] = sp.solve(sp.Eq(28000 + 1.2 * 6 * t, 15000 + 5.6 * 5 * t), t)
V['paths_m2'] = len(cells)
V[6] = 0.7 * (-10) ** 3 + 4 * (-10) ** 2 - 63
V[7] = [F(k, 3) for k in (11, 13, 16, 17) if 4 <= F(k, 3) <= 5]
V[8] = math.sqrt(5 * 18) * math.sqrt(10)
V[9] = min(sp.solve(x**2 + 4*x - 21, x))
V[10] = 12 / 40
V[12] = (-4 - 32) / 1.8
V[13] = sp.solve_univariate_inequality(sp.And(x + 2 > 0, 6 - 2*x >= 0), x) if False else \
    sp.Intersection(sp.solveset(x + 2 > 0, x, sp.S.Reals), sp.solveset(6 - 2*x >= 0, x, sp.S.Reals))
V[14] = 22 + 13 * 3
V[15] = 180 - (180 - 52) / 2
V[16] = 180 - 2 * 38
V[17] = 2 * 96 / (17 + 7)
V[18] = 6 / 3
V[20] = sp.solve([3*x**2 + 2*y**2 - 50, 12*x**2 + 8*y**2 - 50*x], [x, y])
V[21] = [r for r in sp.solve(sp.Eq(1/t + 1/(t + 10), sp.Rational(1, 12)), t) if r > 0]
# 22: y = |x|(x+2) - 3x
fl, fr = -x*(x + 2) - 3*x, x*(x + 2) - 3*x
crit = [sp.Rational(-1, 4), 0, sp.Rational(25, 4)]
V[22] = {str(c): count_roots(fl, fr, c) for c in crit + [-1, sp.Rational(-1, 8), 1, 7]}
V[23] = 15 * 20 / 25
# 25: окружности r=25, R=100, внешнее касание; AC, BD — общие внешние касательные
r1, r2 = 25, 100
O1, O2 = sp.Point(0, 0), sp.Point(r1 + r2, 0)
# угол наклона касательной: sin(phi) = (R-r)/(R+r)
phi = sp.asin(sp.Rational(r2 - r1, r2 + r1))
# точки касания: нормаль под углом (90°+phi) от оси
ang = sp.pi / 2 + phi
A = O1 + sp.Point(r1 * sp.cos(ang), r1 * sp.sin(ang))
C = O2 + sp.Point(r2 * sp.cos(ang), r2 * sp.sin(ang))
# AC касается обеих: проверка
assert sp.simplify((C - A).dot(A - O1)) == 0 and sp.simplify((C - A).dot(C - O2)) == 0
V[25] = sp.nsimplify(sp.simplify((C.x - A.x)))  # AB и CD вертикальны (симметрия), расстояние = разность абсцисс
V['25_AC'] = sp.simplify(A.distance(C))
ans[2] = V

# ================= ВАРИАНТ 3 (электроэнергия) =================
V = {}
D = [130, 120, 115, 105, 100, 90, 85, 95, 100, 110, 120, 135]
N = [60, 65, 60, 55, 50, 55, 60, 60, 55, 50, 55, 65]


def char(i):  # переход из месяца i в i+1 (1-based)
    dd, dn = D[i] - D[i - 1], N[i] - N[i - 1]
    if dd < 0 and dn > 0: return 1
    if dd > 0 and dn > 0: return 2
    if dd < 0 and dn < 0: return 3
    if dd > 0 and dn == 0: return 4
    return None


V[1] = ''.join(str(char(i)) for i in (4, 11, 1, 7))  # апр–май, ноя–дек, янв–фев, июл–авг
day, night, one = 7.00, 3.50, 6.20
V[2] = D[4] * day + N[4] * night
V[3] = (D[4] + N[4]) * one
V[4] = (day - night) / day * 100
V[5] = 2200 / (V[3] - V[2])
V[6] = (2.5 - 4.3) * 1.5
a = -2.4
V[7] = [i + 1 for i, ok in enumerate([a + 3 < 0, a * a > 4, 2 - a < 0, a + 2 > 0]) if ok]
V[8] = 3 ** (-12 + 14)
V[9] = sp.solve(sp.Eq((x - 7) / 5, x / 3), x)
V[10] = 2 / 4
V[12] = 64 / 4 ** 2
V[13] = sp.solveset(x**2 - 9 < 0, x, sp.S.Reals)
V[14] = 50 * 2 ** 6
# 15: биссектриса AL, ∠ALC=112, ∠B=106
A_half = 112 - 106
V[15] = 180 - 2 * A_half - 106
V[16] = (180 - (180 - 72)) / 2
V[17] = 180 - 2 * 51
V[18] = 8 * 4 / 2
V[20] = sp.solveset((x - 3)**2 < sp.sqrt(5) * (x - 3), x, sp.S.Reals)
p, q = sp.symbols('p q')
V[21] = sp.solve([0.3*p + 0.6*q - 0.36*(p + q + 10), 0.3*p + 0.6*q + 5 - 0.41*(p + q + 10)], [p, q])
fl, fr = x**2 + 2*x, x**2 - 4*x
V[22] = {str(c): count_roots(fl, fr, c) for c in [-5, -4, -2, -1, sp.Rational(-1, 2), 0, 1]}
V[23] = sp.nsimplify(29 * sp.sin(sp.pi / 4) / sp.sin(sp.pi / 6))
# 25: AB=40, AC=64, BD ⟂ AO, найти CD — численно для произвольного треугольника
for angA in (40, 70, 100):
    Ap = sp.Point(0, 0); Bp = sp.Point(40 * sp.cos(sp.rad(angA)), 40 * sp.sin(sp.rad(angA))); Cp = sp.Point(64, 0)
    O = sp.Triangle(Ap, Bp, Cp).circumcenter
    lineBD = sp.Line(Bp, Bp + sp.Point(-(O - Ap).y, (O - Ap).x))
    Dp = lineBD.intersection(sp.Line(Ap, Cp))[0]
    V.setdefault(25, set()).add(round(float(Cp.distance(Dp)), 9))
ans[3] = V

# ================= ВАРИАНТ 4 (печь для бани) =================
V = {}
vol = 3.2 * 2.5 * 2.1
stoves = {1: ('д', 10, 18, 21400), 2: ('д', 18, 26, 24800), 3: ('э', 12, 18, 17900)}
price_to_n = {s[3]: n for n, s in stoves.items()}
V[1] = ''.join(str(price_to_n[c]) for c in (24800, 17900, 21400))
V[2] = 3.2 * 2.5
fit_wood = [n for n, s in stoves.items() if s[0] == 'д' and s[1] <= vol <= s[2]]
V['vol'] = vol; V['fit_wood'] = fit_wood
V[3] = (stoves[3][3] + 6300) - stoves[fit_wood[0]][3]
V[4] = 24800 / 0.8
V[5] = math.hypot(30, 40)
V[6] = (3e-2) ** 2 * 5e3
V[7] = [k for k in (37, 44, 46, 55) if 5 <= k / 9 <= 6]
V[8] = (sp.sqrt(13) - sp.sqrt(7)) * (sp.sqrt(13) + sp.sqrt(7))
V[8] = sp.expand(V[8])
V[9] = min(sp.solve((x - 2) * (-x - 1), x))
V[10] = 1 - 0.13
V[12] = (50500 - 6500) / 4000
V[13] = sp.solveset(x**2 - 4*x <= 0, x, sp.S.Reals)
V[14] = sp.solve(8 + 2*(t - 1) - 40, t)
V[15] = F(1, 2) * 14 * 18 * F(5, 7)
V[16] = sp.nsimplify(12 * sp.sqrt(3) / sp.sqrt(3))
V[17] = 84 - 84 / 4
V[18] = (7 + 3) / 2
V[20] = [r for r in sp.solve(x**2 - 25, x) if sp.simplify(r**2 + 3*r - 10) == 0]
V[21] = (63 - 3) * 1000 / 3600 * 57
# 22: y = (4|x|-1)/(|x|-4x^2) ; y = kx — нет общих точек
f = lambda xx: (4 * abs(xx) - 1) / (abs(xx) - 4 * xx * xx)
assert abs(f(2.0) - (-1 / 2)) < 1e-12 and abs(f(-3.0) - (-1 / 3)) < 1e-12
holes = [(sp.Rational(1, 4), -4), (sp.Rational(-1, 4), -4)]
V[22] = sorted({sp.Rational(h[1]) / h[0] for h in holes} | {0})
V[23] = 2 * 8 * math.sin(math.radians(180 - 71 - 79))
# 25: углы 54° и 36°, отрезки между серединами 10 и 4
a_, b_ = sp.symbols('a b', positive=True)
V[25] = sp.solve([(a_ + b_) / 2 - 10, (b_ - a_) / 2 - 4], [a_, b_])
# численная проверка: трапеция с углами 54/36 при основании b, основание a сверху
bb, aa = V[25][b_], V[25][a_]
h = sp.symbols('h', positive=True)
xl = h / sp.tan(sp.rad(54)); xr = h / sp.tan(sp.rad(36))
hs = sp.nsolve(xl + xr - (bb - aa), h, 3)
Pa = sp.Matrix([0, 0]); Pd = sp.Matrix([bb, 0]); Pb = sp.Matrix([xl.subs(h, hs), hs]); Pc = Pb + sp.Matrix([aa, 0])
M1 = (Pb + Pc) / 2; M2 = (Pa + Pd) / 2
V['25_check_MN'] = float((M1 - M2).norm())
ans[4] = V

# ================= ВАРИАНТ 5 (теплица) =================
V = {}
V[1] = math.ceil(800 / 90) + 1
V[2] = 2 * 6.28 / 3.14
area_paths = 2 * 8 * 0.5
V[3] = math.ceil(area_paths / 0.25 / 6)
V[4] = 2 * (400 - 2 * 50) / 4
V[5] = math.sqrt(2 ** 2 - (2 - 0.8) ** 2)
V[6] = (F(3, 4) - F(5, 8)) * F(-64, 10)
V[8] = 4 ** (21 - 19)
V[9] = sp.solve(x/4 - x/6 - 3, x)
V[10] = 20 / 50
V[12] = sp.solve(sp.Eq((5 + x) * 8 / 2, 60), x)
V[13] = sp.solveset((x + 1)*(x - 5) <= 0, x, sp.S.Reals)
V[14] = sp.solve(15 + 10*(t - 1) - 105, t)
V[15] = 2 * 13 * sp.sqrt(3) / sp.sqrt(3)
V[16] = math.sqrt(17 ** 2 - 8 ** 2)
V[17] = (7 + 13) / 2 * math.sqrt(5 ** 2 - 3 ** 2)
V[18] = 6 * 4
V[20] = sp.solve(x*(x**2 + 4*x + 4) - 3*(x + 2), x)
V[21] = [r for r in sp.solve(sp.Eq(99/(v + 2) + 99/(v - 2), 10), v) if r > 2]
V['21_check'] = 22 / 2
fl, fr = -16 / x, x**2 + 4*x + 4
V[22] = {str(c): count_roots(fl, fr, c, split=-4) for c in [-1, 0, 1, 2, 4, 5]}
R = math.sqrt(15 ** 2 + 20 ** 2)
V[23] = 2 * math.sqrt(R ** 2 - 7 ** 2)
# 25: A(0,0) B(0,20) C(5,20) D(20,0)
Ap, Bp, Cp, Dp = map(sp.Matrix, ([0, 0], [0, 20], [5, 20], [20, 0]))
Mp = (Ap + Bp) / 2
u1 = (Ap - Dp) / (Ap - Dp).norm(); u2 = (Cp - Dp) / (Cp - Dp).norm(); bis = u1 + u2
cross = bis[0] * (Mp - Dp)[1] - bis[1] * (Mp - Dp)[0]
V['25_CD'] = (Cp - Dp).norm(); V['25_bis_through_M'] = sp.simplify(cross)
V[25] = (5 + 20) / 2 * 20
ans[5] = V

for k, VV in ans.items():
    print(f'===== Вариант {k}')
    for kk, vv in VV.items():
        print(f'  {kk}: {vv}')
