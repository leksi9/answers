#!/usr/bin/env python3
"""ОГЭ №22: данные всех задач и точный решатель.

Функция задаётся исходной формулой (кусками). Решатель раскрывает модули на промежутках,
точно (sympy) считает общие точки с y=m или y=kx при всех критических значениях параметра и между ними
и сам выводит множество ответов. Ниже оно сверяется с ответами, найденными вручную.
make_oge_22.py берёт отсюда и графики, и ответы.
"""
from functools import lru_cache
from sympy import symbols, Abs, Rational as R, Poly, together, fraction, cancel, diff, limit, oo, real_roots, nan, zoo, S

x = symbols('x', real=True)
INF = 10**6


class Fn:
    def __init__(self, pieces, kind='m', n=2, xr=(-5, 5), yr=(-5, 5), want=None):
        """pieces: формула или [(формула, a, a входит, b, b входит)]"""
        self.p = pieces if isinstance(pieces, list) else [(pieces, -oo, False, oo, False)]
        self.kind, self.n, self.xr, self.yr, self.want = kind, n, xr, yr, want
        self._split()

    @staticmethod
    def zeros(e):
        nu, de = fraction(together(e))
        out = set()
        for q in (nu, de):
            if q.has(x):
                out |= set(real_roots(Poly(q, x)))
        return out

    def _split(self):
        """self.iv: [(a, b, упрощённая формула)]; self.br: точки разбиения"""
        self.iv, self.br = [], set()
        for e, a, _, b, _ in self.p:
            cuts = set()
            for ab in e.atoms(Abs):
                cuts |= self.zeros(ab.args[0])
            free = e.replace(Abs, lambda t: symbols('t') * 0 + t)
            for sub in [fraction(q)[1] for q in free.as_ordered_terms()] + [fraction(together(free))[1]]:
                if sub.has(x):
                    cuts |= self.zeros(sub)
            # знаменатели с модулем: нули ищем при обоих знаках
            for q in e.as_ordered_terms():
                d = fraction(q)[1]
                if d.has(Abs):
                    for sg in (1, -1):
                        cuts |= self.zeros(d.replace(Abs, lambda t: sg * t))
            cs = sorted([c for c in cuts if a < c < b], key=float)
            ends = [a] + cs + [b]
            self.br |= set(cs) | {q for q in (a, b) if q not in (oo, -oo)}
            for l, r in zip(ends, ends[1:]):
                s = (l + r) / 2 if l != -oo and r != oo else (r - 1 if l == -oo and r != oo else (l + 1 if r == oo and l != -oo else S(1)))
                red = cancel(together(e.replace(Abs, lambda t: t if t.subs(x, s) > 0 else -t)))
                self.iv.append((l, r, red))
        self.iv.sort(key=lambda q: -1e9 if q[0] == -oo else float(q[0]))
        self.br = sorted(self.br, key=float)

    def at(self, c):
        """значение по исходной формуле или None"""
        for e, a, ca, b, cb in self.p:
            if (a < c or (a == c and ca)) and (c < b or (c == b and cb)):
                v = e.subs(x, c)
                return None if v in (nan, zoo) or v.has(nan, zoo) else v
        return None

    def sides(self, c):
        return [limit(r, x, c, '-') for l, h, r in self.iv if h == c] + [limit(r, x, c, '+') for l, h, r in self.iv if l == c]

    # --- счёт общих точек
    def _g(self, r):
        return cancel(r / x) if self.kind == 'k' else r

    def count(self, m):
        n = 0
        for l, h, r in self.iv:
            zero_in = self.kind == 'k' and l < 0 < h
            nu, _ = fraction(together(self._g(r) - m))
            nu = nu.expand()
            if nu == 0:
                return INF
            if nu.has(x):
                n += sum(1 for t in set(real_roots(Poly(nu, x))) if l < t < h and not (zero_in and t == 0))
            if zero_in and r.subs(x, 0) == 0:
                n += 1
        for c in self.br:
            v = self.at(c)
            if v is not None and v == (m * c if self.kind == 'k' else m):
                n += 1
        return n

    def crit(self):
        cr = set()
        for l, h, r in self.iv:
            g = self._g(r)
            for e, d in ((l, '+'), (h, '-')):
                cr.add(limit(g, x, e, d) if e not in (oo, -oo) else limit(g, x, e))
            if self.kind == 'k' and l < 0 < h:
                cr |= {limit(g, x, 0, '+'), limit(g, x, 0, '-')}
            dn = fraction(together(diff(g, x)))[0]
            if dn.has(x):
                cr |= {g.subs(x, t) for t in real_roots(Poly(dn, x)) if l < t < h and not (self.kind == 'k' and t == 0)}
        for c in self.br:
            v = self.at(c)
            if v is not None and not (self.kind == 'k' and c == 0):
                cr.add(v / c if self.kind == 'k' else v)
        return sorted([c for c in cr if c not in (oo, -oo)], key=float)

    @lru_cache(None)
    def solve(self):
        """[(a, a входит, b, b входит)], точка — a == b"""
        cr = self.crit()
        seq = [('i', -oo, cr[0])]
        for i, c in enumerate(cr):
            seq += [('p', c, c), ('i', c, cr[i + 1] if i + 1 < len(cr) else oo)]
        mid = lambda a, b: b - 1 if a == -oo else (a + 1 if b == oo else (a + b) / 2)
        cnt = [self.count(a if k == 'p' else mid(a, b)) for k, a, b in seq]
        self.table = list(zip(seq, cnt))
        if self.n == 'max':
            return max(cnt)
        out = []
        for (k, a, b), c in self.table:
            if c != self.n:
                continue
            if out and out[-1][2] == a and (k == 'p' or out[-1][3]):
                out[-1] = (out[-1][0], out[-1][1], b, k == 'p')
            else:
                out.append((a, k == 'p', b, k == 'p'))
        return out

    def answer(self):
        s = self.solve()
        if self.n == 'max':
            return str(s)
        o = []
        for a, ca, b, cb in s:
            if a == b:
                o.append(f'{self.kind}={num(a)}')
            elif a == -oo:
                o.append(f'{self.kind}{"≤" if cb else "<"}{num(b)}')
            elif b == oo:
                o.append(f'{self.kind}{"≥" if ca else ">"}{num(a)}')
            else:
                o.append(f'{num(a)}{"≤" if ca else "<"}{self.kind}{"≤" if cb else "<"}{num(b)}')
        return '; '.join(o)


def num(v):
    v = R(v)
    if v.q == 1:
        return str(v)
    q = v.q
    while q % 2 == 0:
        q //= 2
    while q % 5 == 0:
        q //= 5
    if q == 1:
        return f'{float(v):g}'.replace('.', '{,}')
    return ('-' if v < 0 else '') + f'\\frac{{{abs(v.p)}}}{{{v.q}}}'


X = Abs(x)
h = R(1, 2)
# (тип, 0) — пример; (тип, 1), (тип, 2) — «Проверь себя»; ('s', i) — тренировочный набор
D = {
    (1, 0): Fn([(x + 1, -oo, 0, 1, 0), (x**2 - 6*x + 9, 1, 1, oo, 0)], 'm', 2, (-3, 7), (-2, 7), 'm=0; 2≤m≤4'),
    (1, 1): Fn([(-x - 2, -oo, 0, 1, 0), (-x**2 + 4*x - 4, 1, 1, oo, 0)], 'm', 2, (-5, 6), (-5, 3), '-3<m<-1; m=0'),
    (1, 2): Fn([(x**2 + 2*x + 1, -oo, 0, 0, 1), (3 - x, 0, 0, oo, 0)], 'm', 2, (-4, 6), (-3, 5), 'm=0; 1<m<3'),
    (2, 0): Fn([(x + 4, -oo, 0, -1, 1), (2 - x, -1, 0, 2, 0), (x - 2, 2, 1, oo, 0)], 'm', 2, (-6, 7), (-2, 6), 'm=0; m=3'),
    (2, 1): Fn([(-x - 3, -oo, 0, -1, 1), (2*x, -1, 0, 1, 1), (3 - x, 1, 0, oo, 0)], 'm', 2, (-6, 6), (-4, 4), 'm=-2; m=2'),
    (2, 2): Fn([(x + 2, -oo, 0, 0, 1), (4 - x, 0, 0, 3, 0), (x - 3, 3, 1, oo, 0)], 'm', 2, (-4, 8), (-2, 6), '0≤m≤1; 2<m<4'),
    (3, 0): Fn([(3 - X, -oo, 0, 2, 1), (x**2 - 8*x + 14, 2, 0, oo, 0)], 'm', 3, (-6, 7), (-4, 5), '-2<m<1; 2≤m<3'),
    (3, 1): Fn([(X - 2, -oo, 0, 3, 0), (-x**2 + 10*x - 22, 3, 1, oo, 0)], 'm', 3, (-5, 8), (-4, 4), '-2<m<-1; 1≤m<3'),
    (3, 2): Fn([(X - 1, -oo, 0, 2, 1), (x**2 - 8*x + 15, 2, 0, oo, 0)], 'm', 3, (-5, 7), (-2, 5), '1<m<3'),
    (4, 0): Fn(2 + (x - 4)/(x**2 - 4*x), 'm', 0, (-5, 6), (-3, 6), 'm=2; m=2{,}25'),
    (4, 1): Fn(1 - (x + 2)/(x**2 + 2*x), 'm', 0, (-5, 5), (-3, 5), 'm=1; m=1{,}5'),
    (4, 2): Fn(-2 + (x + 5)/(x**2 + 5*x), 'm', 0, (-7, 5), (-6, 2), 'm=-2{,}2; m=-2'),
    (5, 0): Fn((x + 1)*(x**2 - 5*x + 6)/(x - 2), 'm', 1, (-4, 6), (-5, 5), 'm=-4; m=-3'),
    (5, 1): Fn((x - 4)*(x**2 + 3*x + 2)/(x + 1), 'm', 1, (-5, 7), (-10, 2), 'm=-9; m=-5'),
    (5, 2): Fn((x**2 - 3*x + 2)*(x**2 + 6*x + 8)/(x**2 + x - 2), 'm', 1, (-7, 5), (-10, 2), 'm=-9; m=-8; m=-5'),
    (6, 0): Fn((x**2 + 4)*(x - 1)/(1 - x), 'k', 1, (-5, 5), (-11, 1), 'k=-5; k=-4; k=4'),
    (6, 1): Fn((x**2 + 1)*(x + 3)/(-3 - x), 'k', 1, (-5, 5), (-11, 1), 'k=-2; k=2; k=\\frac{10}{3}'),
    (6, 2): Fn((x**2 + R(9, 4))*(x - 1)/(1 - x), 'k', 1, (-5, 5), (-9, 1), 'k=-3{,}25; k=-3; k=3'),
    (7, 0): Fn((x - 1)*(x**2 - 9)/(x**2 - 4*x + 3), 'k', 0, (-5, 5), (-2, 8), 'k=1; k=2; k=4'),
    (7, 1): Fn((x + 2)*(x**2 - 1)/(x**2 + x - 2), 'k', 0, (-5, 5), (-4, 5), 'k=0{,}5; k=1; k=2'),
    (7, 2): Fn((x - 2)*(x**2 - 16)/(x**2 - 6*x + 8), 'k', 0, (-5, 6), (-1, 10), 'k=1; k=2; k=3'),
    (8, 0): Fn((2*X - 1)/(X - 2*x**2), 'k', 0, (-5, 5), (-6, 2), 'k=-4; k=0; k=4'),
    (8, 1): Fn((h*X - 1)/(X - h*x**2), 'k', 0, (-5, 5), (-5, 2), 'k=-0{,}25; k=0; k=0{,}25'),
    (8, 2): Fn((R(5, 2)*X - 1)/(R(5, 2)*x**2 - X), 'k', 0, (-5, 5), (-2, 5), 'k=-6{,}25; k=0; k=6{,}25'),
    (9, 0): Fn((h*x**2 + x)*X/(x + 2), 'm', 0, (-5, 5), (-6, 6), 'm=-2'),
    (9, 1): Fn((x**2 - 3*x)*X/(x - 3), 'm', 0, (-5, 5), (-4, 10), 'm=9'),
    (9, 2): Fn((x**2/4 - x/2)*X/(x - 2), 'm', 0, (-5, 5), (-4, 4), 'm=1'),
    (10, 0): Fn(X*(x + 1) - 3*x, 'm', 2, (-6, 5), (-3, 6), 'm=-1; m=4'),
    (10, 1): Fn(X*(x - 1) - 3*x, 'm', 2, (-5, 6), (-5, 3), 'm=-4; m=1'),
    (10, 2): Fn(X*(x + 1) - 5*x, 'm', 2, (-8, 6), (-5, 10), 'm=-4; m=9'),
    (11, 0): Fn(x**2 - x - 3*Abs(x - 1), 'm', 3, (-5, 6), (-5, 5), 'm=-1; m=0'),
    (11, 1): Fn(x**2 + x - 3*Abs(x + 1) + 2, 'm', 3, (-6, 5), (-3, 6), 'm=1; m=2'),
    (11, 2): Fn(Abs(4*x + 4) - x**2, 'm', 3, (-5, 6), (-4, 9), 'm=-1; m=0'),
    (12, 0): Fn(x**2 - 4*X + 1, 'm', 'max', (-6, 6), (-4, 5), '4'),
    (12, 1): Fn(x**2 + 2*X - 3, 'm', 'max', (-5, 5), (-4, 5), '2'),
    (12, 2): Fn(x**2 - 2*X - 3, 'm', 'max', (-5, 5), (-5, 4), '4'),
    (13, 0): Fn(x**2 - 4*x - Abs(x**2 - 4), 'm', 2, (-4, 6), (-9, 3), 'm=-6; m=-4'),
    (13, 1): Fn(x**2 + 4*x - Abs(x**2 - 4) + 3, 'm', 2, (-6, 4), (-6, 5), 'm=-3; m=-1'),
    (13, 2): Fn(x**2 - 2*x - Abs(x**2 - 1), 'm', 2, (-4, 5), (-4, 5), 'm=-1{,}5; m=-1'),
    (14, 0): Fn(x**2 + 1/x - Abs(x**2 - 1/x) + 1, 'm', 2, (-6, 6), (-4, 5), '1<m<3'),
    (14, 1): Fn(x**2 - 8/x - Abs(x**2 + 8/x), 'm', 2, (-9, 6), (-5, 9), '0<m<8'),
    (14, 2): Fn(x**2 + 1/x + Abs(x**2 - 1/x), 'm', 2, (-5, 5), (-1, 7), 'm=2'),
    (15, 0): Fn([(-4/x, -oo, 0, -2, 0), (-2*x - 2, -2, 1, 1, 1), (-4/x, 1, 0, oo, 0)], 'k', 3, (-6, 6), (-5, 5), '-1<k<0'),
    (15, 1): Fn([(2/x, -oo, 0, -1, 1), (x - 1, -1, 0, 2, 0), (2/x, 2, 1, oo, 0)], 'k', 1, (-6, 6), (-4, 4), 'k≤0; k>0{,}5'),
    (15, 2): Fn([(6/x, -oo, 0, -2, 1), (x - 1, -2, 0, 3, 0), (6/x, 3, 1, oo, 0)], 'k', 3, (-7, 8), (-4, 4), '0<k<\\frac{2}{3}'),
    ('s', 1): Fn((x + 3)*(x**2 - 3*x + 2)/(x - 2), 'm', 1, (-6, 4), (-5, 6), 'm=-4; m=5'),
    ('s', 2): Fn([(x + 2, -oo, 0, 1, 0), (x**2 - 4*x + 4, 1, 1, oo, 0)], 'm', 2, (-5, 6), (-3, 5), 'm=0; 1<m<3'),
    ('s', 3): Fn(X*(x - 1) - 5*x, 'm', 2, (-6, 8), (-10, 5), 'm=-9; m=4'),
    ('s', 4): Fn((x + 1)*(x**2 - 9)/(x**2 - 2*x - 3), 'k', 0, (-5, 5), (-2, 8), 'k=-2; k=1; k=2'),
    ('s', 5): Fn(x**2 - 2*x - 4*Abs(x - 1), 'm', 3, (-5, 7), (-6, 4), 'm=-1'),
    ('s', 6): Fn(1 + (x - 2)/(x**2 - 2*x), 'm', 0, (-5, 5), (-3, 5), 'm=1; m=1{,}5'),
}

if __name__ == '__main__':
    bad = 0
    for k, fn in D.items():
        a = fn.answer()
        ok = a == fn.want
        bad += not ok
        print(('OK  ' if ok else 'ERR ') + f'{k}: {a}' + ('' if ok else f'   вручную: {fn.want}'))
    print('ошибок:', bad, 'из', len(D))
