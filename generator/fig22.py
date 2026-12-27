"""Графики к ОГЭ №22: клетчатая плоскость (клетка = 1), точки/выколотые точки и прямые y=m, y=kx строятся из check_oge_22.D."""
import itertools
import math
from sympy import lambdify, oo, S
from konspekt_lib import ORANGE, BLUE, GREEN, INK
import check_oge_22 as C

_n = itertools.count()
GRID = '#dfe3ec'


def lab(v):
    return C.num(v).replace('{,}', ',').replace('-', '−')


def frac_plain(v):
    t = lab(v)
    if 'frac' in t:
        import re
        a, b = re.findall(r'\{(\d+)\}', t)
        t = ('−' if t.startswith('−') else '') + f'{a}/{b}'
    return t


def _spread(ys, gap):
    """раздвинуть подписи, чтобы не слипались"""
    idx = sorted(range(len(ys)), key=lambda i: ys[i])
    out = list(ys)
    for _ in range(40):
        for a, b in zip(idx, idx[1:]):
            if out[b] - out[a] < gap:
                d = gap - (out[b] - out[a])
                out[a] -= d / 2
                out[b] += d / 2
    return out


def draw(fn, maxw=310, maxh=290, answers=True, small=False, extra=()):
    (x0, x1), (y0, y1) = fn.xr, fn.yr
    ml, mr, mt, mb = (14, 44, 18, 18) if not small else (12, 40, 15, 15)
    c = min((maxw - ml - mr) / (x1 - x0), (maxh - mt - mb) / (y1 - y0), 26)
    W, H = ml + mr + c * (x1 - x0), mt + mb + c * (y1 - y0)
    X = lambda v: ml + (float(v) - x0) * c
    Y = lambda v: mt + (y1 - float(v)) * c
    u = next(_n)
    fs = 9 if small else 10.5
    halo = 'paint-order:stroke;stroke:#fff;stroke-width:3px;stroke-linejoin:round'
    tx = lambda px, py, t, col=INK, a='middle', w=700, st='': (f'<text x="{px:.1f}" y="{py:.1f}" style="font-size:{fs}px;font-weight:{w};'
                                                              f'text-anchor:{a};{halo};{st}" fill="{col}">{t}</text>')
    o = [f'<defs><clipPath id="q{u}"><rect x="{ml}" y="{mt}" width="{c*(x1-x0):.1f}" height="{c*(y1-y0):.1f}"/></clipPath></defs>']
    g = [f'<g clip-path="url(#q{u})">']
    top = []
    sol = fn.solve() if answers and fn.n != 'max' else []
    # области (промежутки параметра)
    far = 100
    for a, ca, b, cb in sol:
        if a == b:
            continue
        a_, b_ = (y0 - 1 if a == -oo else a), (y1 + 1 if b == oo else b)
        if fn.kind == 'm':
            g.append(f'<rect x="{ml}" y="{Y(b_):.1f}" width="{c*(x1-x0):.1f}" height="{Y(a_)-Y(b_):.1f}" fill="#e3f4ea"/>')
        else:
            ka, kb = (-1000 if a == -oo else float(a)), (1000 if b == oo else float(b))
            for s in (1, -1):
                pa, pb = math.atan(ka), math.atan(kb)
                P = [(0, 0)] + [(s * far * math.cos(pa + (pb - pa) * i / 12), s * far * math.sin(pa + (pb - pa) * i / 12)) for i in range(13)]
                g.append('<polygon points="' + ' '.join(f'{X(p):.1f},{Y(q):.1f}' for p, q in P) + '" fill="#e3f4ea"/>')
    for k in range(x0, x1 + 1):
        g.append(f'<line x1="{X(k):.1f}" y1="{mt}" x2="{X(k):.1f}" y2="{H-mb:.1f}" stroke="{GRID}" stroke-width=".9"/>')
    for k in range(y0, y1 + 1):
        g.append(f'<line x1="{ml}" y1="{Y(k):.1f}" x2="{W-mr:.1f}" y2="{Y(k):.1f}" stroke="{GRID}" stroke-width=".9"/>')
    # параметрические прямые
    vals = [(v, i) for a, ca, b, cb in sol for v, i in (((a, ca),) if a == b else ((a, ca), (b, cb))) if v not in (oo, -oo)]
    vals += [(S(v), True) for v in extra]
    yl = X(0) - 8
    base, g = g, []
    if fn.kind == 'm':
        ys = _spread([Y(v) for v, _ in vals] + [Y(0) + .1], fs + 2)
        xl = ys[-1] + 3.5
        for (v, inc), ly in zip(vals, ys):
            g.append(f'<line x1="{ml}" y1="{Y(v):.1f}" x2="{W-mr:.1f}" y2="{Y(v):.1f}" stroke="{ORANGE}" stroke-width="1.7"'
                     + ('' if inc else ' stroke-dasharray="5 4"') + '/>')
            top.append(tx(W - mr + 4, ly + 3.5, f'm={frac_plain(v)}' if not small else frac_plain(v), '#c2571a', 'start'))
    else:
        ends = []
        for v, inc in vals:
            k = float(v)
            g.append(f'<line x1="{X(-far):.1f}" y1="{Y(-far*k):.1f}" x2="{X(far):.1f}" y2="{Y(far*k):.1f}" stroke="{ORANGE}" stroke-width="1.7"'
                     + ('' if inc else ' stroke-dasharray="5 4"') + '/>')
            yy = k * x1
            if y0 <= yy <= y1:
                ends.append(['r', X(x1) + 4, Y(yy) + 3.5, v])
            else:
                # выход через верх или низ: берём ту сторону, где места больше
                up = y1 >= -y0
                ends.append(['t' if up else 'b', X((y1 if up else y0) / k), mt - 5 if up else H - mb + fs + 2, v])
        ends.append(['r', W - mr + 4, Y(0) + 3.6, None])
        ends.append(['t', X(0) - 8, mt - 5, None])
        wd = fs * (2.6 if small else 3.9)
        for side, ax, gap in (('r', 2, fs + 2), ('t', 1, wd), ('b', 1, wd)):
            E = [e for e in ends if e[0] == side]
            for e, q in zip(E, _spread([e[ax] for e in E], gap)):
                e[ax] = q
        for side, px, py, v in ends:
            if v is None:
                if side == 'r':
                    xl = py
                else:
                    yl = px
                continue
            top.append(tx(px, py, ('k=' if not small else '') + frac_plain(v), '#c2571a', 'start' if side == 'r' else 'middle'))
    # оси
    axs = f'stroke="{INK}" stroke-width="1.2"'
    if y0 <= 0 <= y1:
        yy = Y(0)
        o_ax = f'<line x1="{ml-6}" y1="{yy:.1f}" x2="{W-mr+1:.1f}" y2="{yy:.1f}" {axs}/><path d="M{W-mr+2:.1f} {yy:.1f} l-7 -3 v6 z" fill="{INK}"/>'
        g_ax = [o_ax]
    xx = X(0)
    g_ax.append(f'<line x1="{xx:.1f}" y1="{H-mb+5:.1f}" x2="{xx:.1f}" y2="{mt-3:.1f}" {axs}/><path d="M{xx:.1f} {mt-5:.1f} l-3 7 h6 z" fill="{INK}"/>')
    # график
    curve = []
    for l, h_, r in fn.iv:
        f = lambdify(C.x, r, 'math')
        a, b = max(float(l) if l != -oo else -99, x0 - .5), min(float(h_) if h_ != oo else 99, x1 + .5)
        if a >= b:
            continue
        seg, segs = [], []
        N = 500
        for i in range(N + 1):
            t = a + (b - a) * (i / N if 0 < i < N else (1e-6 if i == 0 else 1 - 1e-6))
            try:
                v = f(t)
            except ZeroDivisionError:
                v = 1e9
            if y0 - 30 < v < y1 + 30:
                seg.append(f'{X(t):.1f},{Y(v):.1f}')
                curve.append((X(t), Y(v)))
            elif seg:
                segs.append(seg)
                seg = []
        segs.append(seg)
        for sg in segs:
            if len(sg) > 1:
                g.append(f'<polyline points="{" ".join(sg)}" fill="none" stroke="{BLUE}" stroke-width="{1.9 if small else 2.4}" stroke-linejoin="round"/>')
    g.append('</g>')
    # граничные и выколотые точки
    R_ = 2.8 if small else 3.8
    for p in fn.br:
        v = fn.at(p)
        L_ = {s for s in fn.sides(p) if s not in (oo, -oo)}
        inside = lambda q: x0 <= p <= x1 and y0 <= q <= y1
        if v is not None and L_ != {v} and inside(v):
            top.insert(0, f'<circle cx="{X(p):.1f}" cy="{Y(v):.1f}" r="{R_}" fill="{BLUE}" stroke="{BLUE}" stroke-width="1.6"/>')
        for q in L_:
            if q != v and inside(q):
                top.insert(0, f'<circle cx="{X(p):.1f}" cy="{Y(q):.1f}" r="{R_}" fill="#fff" stroke="{BLUE}" stroke-width="1.8"/>')
    # единицы и буквы — снаружи или в пустых углах у осей
    top.append(tx(W - mr + 4, xl, 'x', INK, 'start', 600, 'font-style:italic'))
    top.append(tx(yl, mt - 5, 'y', INK, 'middle', 600, 'font-style:italic'))
    if not small:
        busy = [(X(p), Y(q)) for p in fn.br for q in ([fn.at(p)] + fn.sides(p)) if q not in (None, oo, -oo)] + curve
        for v, _ in vals:                                   # прямые параметра тоже обходим
            for i in range(200):
                t = x0 + (x1 - x0) * i / 199
                busy.append((X(t), Y(v if fn.kind == 'm' else float(v) * t)))
        clear = lambda q: min([99] + [math.hypot(q[0] - a, (q[1] - 4) - b) for a, b in busy])
        px, py = max([(X(1), Y(0) + 13), (X(1), Y(0) - 5), (X(1) + 7, Y(0) + 13), (X(1) + 7, Y(0) - 5)], key=lambda q: min(clear(q), 9))
        top.append(tx(px, py, '1', INK, 'middle', 600))
        px, py = max([(xx - 8, Y(1) + 4), (xx + 8, Y(1) + 4), (xx - 8, Y(1) - 3), (xx + 8, Y(1) - 3), (xx - 8, Y(1) + 11), (xx + 8, Y(1) + 11)], key=lambda q: min(clear(q), 9))
        top.append(tx(px, py, '1', INK, 'middle', 600))
    return (f'<svg viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" xmlns="http://www.w3.org/2000/svg">'
            + ''.join(o) + ''.join(base) + '</g>' + ''.join(g_ax) + f'<g clip-path="url(#q{u})">' + ''.join(g) + ''.join(top) + '</svg>')
