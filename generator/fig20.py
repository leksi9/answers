"""Рисунки к разбору ОГЭ №20: графики к уравнениям и системам."""
import math
from konspekt_lib import ORANGE, BLUE, GREEN, PURPLE, INK

GRID = '#eceef4'


def plot(curves, xr, yr, pts=(), W=250, H=210, step=1, labels=()):
    """curves: [(список точек (x, y), цвет)]; pts: [(x, y, подпись)]"""
    x0, x1 = xr
    y0, y1 = yr
    m = 14
    X = lambda x: m + (x - x0) / (x1 - x0) * (W - 2 * m)
    Y = lambda y: H - m - (y - y0) / (y1 - y0) * (H - 2 * m)
    o = [f'<defs><clipPath id="pc{id(curves)}"><rect x="{m}" y="{m}" width="{W-2*m}" height="{H-2*m}"/></clipPath>'
         '<marker id="pa2" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="#1d2540"/></marker></defs>']
    k = math.ceil(x0 / step) * step
    while k <= x1:
        o.append(f'<line x1="{X(k):.1f}" y1="{m}" x2="{X(k):.1f}" y2="{H-m}" stroke="{GRID}"/>')
        k += step
    k = math.ceil(y0 / step) * step
    while k <= y1:
        o.append(f'<line x1="{m}" y1="{Y(k):.1f}" x2="{W-m}" y2="{Y(k):.1f}" stroke="{GRID}"/>')
        k += step
    o.append(f'<line x1="{m}" y1="{Y(0):.1f}" x2="{W-m+2}" y2="{Y(0):.1f}" stroke="{INK}" stroke-width="1.2" marker-end="url(#pa2)"/>')
    o.append(f'<line x1="{X(0):.1f}" y1="{H-m}" x2="{X(0):.1f}" y2="{m-2}" stroke="{INK}" stroke-width="1.2" marker-end="url(#pa2)"/>')
    o.append(f'<text x="{W-m-2}" y="{Y(0)+14:.1f}" style="font-size:11px;font-style:italic;text-anchor:end" fill="{INK}">x</text>')
    o.append(f'<text x="{X(0)+6:.1f}" y="{m+8}" style="font-size:11px;font-style:italic" fill="{INK}">y</text>')
    g = [f'<g clip-path="url(#pc{id(curves)})">']
    for P, c in curves:
        segs, cur = [], []
        for (x, y) in P:
            if y is None or not (y0 - 50 < y < y1 + 50):
                if len(cur) > 1:
                    segs.append(cur)
                cur = []
            else:
                cur.append((x, y))
        if len(cur) > 1:
            segs.append(cur)
        for sg in segs:
            g.append(f'<polyline points="{" ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in sg)}" fill="none" stroke="{c}" stroke-width="2.2"/>')
    g.append('</g>')
    o += g
    for x, y, lab in pts:
        o.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4" fill="#fff" stroke="{INK}" stroke-width="1.8"/>')
        if lab:
            o.append(f'<text x="{X(x)+6:.1f}" y="{Y(y)-6:.1f}" style="font-size:10.5px;font-weight:700;paint-order:stroke;stroke:#fff;stroke-width:3px" fill="{INK}">{lab}</text>')
    for x, y, t, c in labels:
        o.append(f'<text x="{X(x):.1f}" y="{Y(y):.1f}" style="font-size:11px;font-weight:800;paint-order:stroke;stroke:#fff;stroke-width:3px" fill="{c}">{t}</text>')
    return f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">{"".join(o)}</svg>'


def fn(f, a, b, n=400):
    out = []
    for i in range(n + 1):
        x = a + (b - a) * i / n
        try:
            out.append((x, f(x)))
        except ZeroDivisionError:
            out.append((x, None))
    return out


def circle(r, n=200):
    return [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]


def sets(a, b, common, la='корни 1-го', lb='корни 2-го', W=250):
    """два ряда корней, общий выделен"""
    def row(y, vals, lab, col):
        s = f'<text x="8" y="{y+5}" style="font-size:11px;font-weight:700" fill="{col}">{lab}</text>'
        for i, v in enumerate(vals):
            x = 120 + i * 50
            hl = v in common
            s += (f'<rect x="{x-18}" y="{y-13}" width="36" height="24" rx="7" fill="{"#fdf3ea" if hl else "#f4f5f9"}" '
                  f'stroke="{"#d9622b" if hl else "#d9dbe5"}" stroke-width="{2 if hl else 1}"/>'
                  f'<text x="{x}" y="{y+5}" style="font-size:12.5px;font-weight:800;text-anchor:middle" fill="{INK}">{v}</text>')
        return s
    o = row(26, a, la, BLUE) + row(66, b, lb, GREEN)
    o += f'<text x="{W/2}" y="104" style="font-size:11px;font-weight:700;text-anchor:middle" fill="#d9622b">общий корень — ответ</text>'
    return f'<svg viewBox="0 0 {W} 112" width="{W}" height="112" xmlns="http://www.w3.org/2000/svg">{o}</svg>'


def tree(top, left, right, W=270):
    """ветвление: произведение (или замена) → два случая. left/right: (случай, [итоги])"""
    st = 'font-size:12.5px;font-weight:700;text-anchor:middle'
    o = [f'<rect x="35" y="6" width="{W-70}" height="30" rx="8" fill="#f6f5f0" stroke="#d9dbe5"/>'
         f'<text x="{W/2}" y="25.5" style="{st}" fill="{INK}">{top}</text>']
    for cx, (case, res), col in ((W * .25, left, BLUE), (W * .75, right, GREEN)):
        o.append(f'<path d="M{W/2} 36 L{cx} 60" stroke="{col}" stroke-width="1.6" fill="none"/>'
                 f'<rect x="{cx-62}" y="60" width="124" height="28" rx="8" fill="#fff" stroke="{col}" stroke-width="1.6"/>'
                 f'<text x="{cx}" y="78.5" style="{st}" fill="{col}">{case}</text>')
        for i, r in enumerate(res):
            o.append(f'<text x="{cx}" y="{110+i*20}" style="{st}" fill="{INK}">{r}</text>')
    H = 100 + 20 * max(len(left[1]), len(right[1]))
    return f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">{"".join(o)}</svg>'
