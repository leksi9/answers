"""Рисунки к разбору ОГЭ №21 (текстовые задачи): схемы движения, реки, трассы, растворов, сушки."""
import math
from konspekt_lib import ORANGE, BLUE, GREEN, PURPLE, INK

GREY = '#8a90a6'
WATER = '#d8e8fb'


def svg(w, h, body):
    defs = ('<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            '<path d="M0 0 L10 5 L0 10 z" fill="context-stroke"/></marker></defs>')
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">{defs}{body}</svg>'


def tx(x, y, t, c=INK, s=12, a='middle', w=700, it=False):
    st = f'font-size:{s}px;font-weight:{w};text-anchor:{a}' + (';font-style:italic' if it else '')
    return f'<text x="{x:.1f}" y="{y:.1f}" style="{st}" fill="{c}">{t}</text>'


def arrow(x1, y1, x2, y2, c=INK, w=2, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" marker-end="url(#ar)"{d}/>'


def line(x1, y1, x2, y2, c=INK, w=1.5, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{d}/>'


def dot(x, y, c=INK, r=4):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>'


def brace(x1, x2, y, label, c=INK, up=False):
    """размерная скобка под (над) отрезком"""
    d = -1 if up else 1
    o = line(x1, y, x1, y - 6 * d, c, 1) + line(x2, y, x2, y - 6 * d, c, 1) + line(x1, y, x2, y, c, 1)
    return o + tx((x1 + x2) / 2, y + 14 * d + (4 if not up else 0), label, c, 11.5)


# ---------------------------------------------------------------- 1 участки пути
def legs(parts, W=300):
    """parts: [(км, км/ч)]"""
    tot = sum(p for p, _ in parts)
    x0, x1, y = 16, W - 16, 40
    o = [line(x0, y, x1, y, INK, 2.2)]
    cols = [ORANGE, BLUE, GREEN, PURPLE]
    x = x0
    for i, (s, v) in enumerate(parts):
        w = (x1 - x0) * s / tot
        o.append(line(x, y, x + w, y, cols[i], 5))
        o.append(tx(x + w / 2, y - 12, f'{v} км/ч', cols[i], 11.5))
        o.append(brace(x + 2, x + w - 2, y + 14, f'{s} км', GREY))
        x += w
    o.append(dot(x0, y) + dot(x1, y) + ''.join(dot(x0 + (x1 - x0) * sum(p for p, _ in parts[:k]) / tot, y, INK, 3) for k in range(1, len(parts))))
    return svg(W, 80, ''.join(o))


# ---------------------------------------------------------------- 2 два автомобиля / работа по времени
def race(S, top, bot, W=300, unit='км'):
    """две полосы одной длины: сверху быстрее, снизу медленнее"""
    x0, x1 = 30, W - 30
    o = [tx(x0 - 10, 34, 'А', INK, 13, 'end'), tx(x1 + 10, 34, 'Б', INK, 13, 'start'),
         line(x0, 18, x0, 72, GREY, 1, '3 3'), line(x1, 18, x1, 72, GREY, 1, '3 3')]
    o.append(arrow(x0, 30, x1 - 2, 30, ORANGE, 2.4) + tx((x0 + x1) / 2, 23, top, ORANGE, 11.5))
    o.append(arrow(x0, 58, x1 - 2, 58, BLUE, 2.4) + tx((x0 + x1) / 2, 51, bot, BLUE, 11.5))
    o.append(brace(x0, x1, 82, f'{S} {unit}', GREY))
    return svg(W, 104, ''.join(o))


# ---------------------------------------------------------------- 3 туда и обратно
def there_back(S, go, back, W=300, b='Б'):
    x0, x1 = 30, W - 30
    o = [dot(x0, 44) + dot(x1, 44), tx(x0 - 10, 49, 'А', INK, 13, 'end'), tx(x1 + 10, 49, b, INK, 13, 'start')]
    o.append(arrow(x0 + 4, 30, x1 - 6, 30, ORANGE, 2.2) + tx((x0 + x1) / 2, 22, go, ORANGE, 11.5))
    o.append(arrow(x1 - 4, 58, x0 + 6, 58, BLUE, 2.2) + tx((x0 + x1) / 2, 76, back, BLUE, 11.5))
    o.append(brace(x0, x1, 92, f'{S} км', GREY))
    return svg(W, 112, ''.join(o))


# ---------------------------------------------------------------- 4 половины пути
def halves(first, h1, h2, W=300):
    x0, x1 = 30, W - 30
    xm = (x0 + x1) / 2
    o = [tx(x0 - 10, 34, 'А', INK, 13, 'end'), tx(x1 + 10, 34, 'Б', INK, 13, 'start')]
    o.append(arrow(x0, 28, x1 - 2, 28, ORANGE, 2.4) + tx(xm, 20, f'первый: {first}', ORANGE, 11.5))
    o.append(arrow(x0, 60, xm - 3, 60, BLUE, 2.4) + tx((x0 + xm) / 2, 52, h1, BLUE, 11.5))
    o.append(arrow(xm + 3, 60, x1 - 2, 60, PURPLE, 2.4) + tx((xm + x1) / 2, 52, h2, PURPLE, 11.5))
    o.append(line(xm, 40, xm, 74, GREY, 1, '3 3'))
    o.append(brace(x0, xm - 2, 84, 's', GREY) + brace(xm + 2, x1, 84, 's', GREY))
    return svg(W, 106, ''.join(o))


# ---------------------------------------------------------------- 5–6 река
def river(S, u_lbl_down, u_lbl_up, v=None, raft=None, W=310):
    x0, x1 = 40, W - 40
    o = [f'<rect x="8" y="22" width="{W-16}" height="70" rx="10" fill="{WATER}"/>']
    for k in (0, 3):
        xx = 30 + k * (W - 60) / 3
        o.append(f'<path d="M{xx-14:.1f} 86 q7 -5 14 0 t14 0" fill="none" stroke="#9cc0ea" stroke-width="1.3"/>')
    o.append(dot(x0, 57, INK, 5) + dot(x1, 57, INK, 5) + tx(x0 - 10, 62, 'А', INK, 13, 'end') + tx(x1 + 10, 62, 'В', INK, 13, 'start'))
    o.append(arrow(x0 + 6, 42, x1 - 8, 42, ORANGE, 2.2) + tx((x0 + x1) / 2, 36, u_lbl_down, ORANGE, 11.5))
    o.append(arrow(x1 - 6, 70, x0 + 8, 70, BLUE, 2.2) + tx((x0 + x1) / 2, 64 + 20, u_lbl_up, BLUE, 11.5))
    o.append(arrow(W - 70, 14, W - 20, 14, '#3d7fd1', 1.6) + tx(W - 76, 18, f'течение {v}' if v else 'течение', '#3d7fd1', 10.5, 'end'))
    if raft:
        k, lbl = raft
        xr = x0 + (x1 - x0) * k
        o.append(f'<rect x="{xr-9:.1f}" y="51" width="18" height="12" fill="#b98a5c" stroke="#6e4d2e"/>')
        o.append(arrow(x0, 104, xr, 104, '#6e4d2e', 1.6) + tx(xr + 8, 108, lbl, '#6e4d2e', 10.5, 'start'))
    o.append(brace(x0, x1, 130 if raft else 122, f'{S} км', GREY))
    return svg(W, 150 if raft else 142, ''.join(o))


# ---------------------------------------------------------------- 7 круговая трасса
def ring(left_m, W=260):
    cx, cy, r = W / 2, 96, 60
    o = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#e3e5ec" stroke-width="12"/>']
    sx, sy = cx, cy - r
    a = math.radians(-90 + 310)                       # первый прошёл 310° по часовой
    px, py = cx + r * math.cos(a), cy + r * math.sin(a)
    o.append(f'<path d="M{sx:.1f} {sy:.1f} A{r} {r} 0 1 1 {px:.1f} {py:.1f}" fill="none" stroke="{BLUE}" stroke-width="4"/>')
    o.append(f'<path d="M{px:.1f} {py:.1f} A{r} {r} 0 0 1 {sx:.1f} {sy:.1f}" fill="none" stroke="{ORANGE}" stroke-width="4" stroke-dasharray="5 4"/>')
    o.append(line(sx, sy - 11, sx, sy + 11, INK, 2.4) + tx(sx + 6, sy - 16, 'старт', INK, 11, 'start'))
    o.append(dot(px, py, BLUE, 6) + tx(px - 10, py + 4, 'первый', BLUE, 11, 'end'))
    o.append(tx(cx - 34, sy - 14, f'осталось {left_m}', ORANGE, 10.5, 'end'))
    b = math.radians(-90 + 40)
    qx, qy = cx + r * math.cos(b), cy + r * math.sin(b)
    o.append(dot(qx, qy, GREEN, 6) + tx(qx + 10, qy + 4, 'второй', GREEN, 11, 'start'))
    o.append(tx(cx, cy - 2, 'второй уже', GREY, 10.5) + tx(cx, cy + 12, 'на втором круге', GREY, 10.5))
    return svg(W, 170, ''.join(o))


# ---------------------------------------------------------------- 9 трубы
def pipes(t1, t2, both, W=260, pre='вместе: '):
    o = [f'<rect x="70" y="50" width="120" height="80" rx="4" fill="#fff" stroke="{INK}" stroke-width="1.6"/>',
         f'<rect x="72" y="92" width="116" height="36" fill="{WATER}"/>']
    o.append(f'<path d="M20 30 H96 V50" fill="none" stroke="{ORANGE}" stroke-width="7"/>' + tx(20, 22, f'1-я: {t1}', ORANGE, 11.5, 'start'))
    o.append(f'<path d="M240 30 H164 V50" fill="none" stroke="{BLUE}" stroke-width="7"/>' + tx(240, 22, f'2-я: {t2}', BLUE, 11.5, 'end'))
    o.append(tx(130, 150, f'{pre}{both}', INK, 12))
    return svg(W, 160, ''.join(o))


# ---------------------------------------------------------------- 10 сушка
def drying(f_water, d_water, fresh, dried, W=300):
    """два столбика: вода сверху, сухое вещество снизу (одинаковой массы)"""
    o = []
    H = 120
    bars = [(40, 'свежие', fresh, f_water), (190, 'сушёные', dried, d_water)]
    for x, name, m, wpc in bars:
        dry = 100 - wpc
        hw, hd = H * wpc / 100, H * dry / 100
        o.append(f'<rect x="{x}" y="{20}" width="70" height="{hw:.1f}" fill="{WATER}" stroke="{INK}" stroke-width="1.2"/>')
        o.append(f'<rect x="{x}" y="{20+hw:.1f}" width="70" height="{hd:.1f}" fill="#f2d3a8" stroke="{INK}" stroke-width="1.2"/>')
        o.append(tx(x + 35, 20 + hw / 2 + 4, f'вода {wpc}%', '#2a5a9a', 10.5))
        o.append(tx(x + 35, 20 + hw + hd / 2 + 4, f'сухое {dry}%', '#8a5a1a', 10.5))
        o.append(tx(x + 35, 158, name, INK, 11.5) + tx(x + 35, 172, m, INK, 11.5, w=800))
    o.append(arrow(118, 80, 182, 80, GREY, 1.6) + tx(150, 72, 'сушка', GREY, 10.5))
    o.append(tx(150, 108, 'сухое — одно', '#8a5a1a', 10.5) + tx(150, 121, 'и то же', '#8a5a1a', 10.5))
    return svg(W, 180, ''.join(o))


# ---------------------------------------------------------------- 11–12 сосуды
def beaker(x, y, w, h, fill_k, lbl_top, lbl_in, col='#b9d4f5'):
    fh = h * fill_k
    return (f'<path d="M{x} {y} V{y+h} H{x+w} V{y}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
            f'<rect x="{x+1.5}" y="{y+h-fh:.1f}" width="{w-3}" height="{fh-1.5:.1f}" fill="{col}"/>'
            + tx(x + w / 2, y - 8, lbl_top, INK, 11.5, w=800) + tx(x + w / 2, y + h - fh / 2 + 4, lbl_in, INK, 11))


def mixing(a, b, res, W=310):
    """a, b, res: (масса/объём, процент-подпись)"""
    o = [beaker(14, 30, 64, 80, .55, a[0], a[1], '#cfe2f8'),
         tx(96, 82, '+', INK, 20), beaker(116, 30, 64, 80, .75, b[0], b[1], '#9ec3ef'),
         tx(198, 82, '=', INK, 20), beaker(218, 30, 80, 80, .9, res[0], res[1], '#b6d2f3')]
    return svg(W, 124, ''.join(o))


def two_vessels(m1, m2, p, q, W=330):
    """первая строка: всё вместе; вторая: равные массы"""
    o = [tx(4, 10, 'Слили всё:', GREY, 10.5, 'start')]
    o.append(beaker(10, 36, 54, 60, .8, f'{m1} кг', 'x', '#cfe2f8'))
    o.append(tx(80, 74, '+', INK, 18) + beaker(96, 36, 54, 60, .6, f'{m2} кг', 'y', '#9ec3ef'))
    o.append(tx(166, 74, '=', INK, 18) + beaker(182, 36, 66, 60, .9, f'{m1+m2} кг', f'{p}%', '#b6d2f3'))
    y2 = 142
    o.append(tx(4, y2 - 26, 'Равные массы:', GREY, 10.5, 'start'))
    o.append(beaker(10, y2, 54, 44, .7, '1 кг', 'x', '#cfe2f8'))
    o.append(tx(80, y2 + 30, '+', INK, 18) + beaker(96, y2, 54, 44, .7, '1 кг', 'y', '#9ec3ef'))
    o.append(tx(166, y2 + 30, '=', INK, 18) + beaker(182, y2, 66, 44, .85, '2 кг', f'{q}%', '#b6d2f3'))
    return svg(W, 196, ''.join(o))


# ---------------------------------------------------------------- добавлено 27.12: встречное движение, поезда, забор
def toward(S, v1, v2, stop, W=310):
    x0, x1, xm = 24, W - 24, 24 + (W - 48) * .36
    o = [line(x0, 52, x1, 52, '#c9ccd8', 2), dot(x0, 52) + dot(x1, 52), tx(x0, 74, 'А', INK, 13), tx(x1, 74, 'Б', INK, 13)]
    o.append(arrow(x0 + 6, 40, xm - 8, 40, ORANGE, 2.4) + tx((x0 + xm) / 2, 31, v1, ORANGE, 11.5))
    o.append(arrow(x1 - 6, 40, xm + 8, 40, BLUE, 2.4) + tx((x1 + xm) / 2, 31, v2, BLUE, 11.5))
    o.append(line(xm, 18, xm, 58, GREEN, 1.4, '3 3') + dot(xm, 52, GREEN, 5) + tx(xm, 12, 'встреча', GREEN, 11))
    o.append(tx((x0 + xm) / 2 + 6, 90, stop, '#b98a5c', 10.5))
    o.append(brace(x0, x1, 102, f'{S} км', GREY))
    return svg(W, 122, ''.join(o))


def trains(l1, l2, v1, v2, W=320):
    def train(x, y, w, col, n):
        s = ''.join(f'<rect x="{x+i*w/n+1:.1f}" y="{y}" width="{w/n-2:.1f}" height="16" rx="3" fill="{col}"/>' for i in range(n))
        return s + line(6, y + 20, W - 6, y + 20, '#c9ccd8', 1.5)
    o = [train(16, 34, 160, ORANGE, 5), train(176, 74, 128, BLUE, 4)]
    o.append(arrow(182, 42, 226, 42, ORANGE, 2.2) + tx(232, 46, v1, ORANGE, 11.5, 'start'))
    o.append(arrow(170, 82, 126, 82, BLUE, 2.2) + tx(120, 86, v2, BLUE, 11.5, 'end'))
    o.append(tx(96, 26, l1, ORANGE, 11.5) + tx(240, 112, l2, BLUE, 11.5))
    o.append(tx(W / 2, 134, 'за это время вместе проходят сумму длин', GREY, 10.5))
    return svg(W, 142, ''.join(o))


def fence(rows, W=300):
    """rows: [(имена, часов)] — какая часть забора красится за час"""
    o = [tx(0, 12, 'За 1 час красят:', GREY, 11, 'start')]
    for i, (nm, t) in enumerate(rows):
        y = 24 + i * 34
        w = 170
        o.append(tx(0, y + 15, nm, INK, 11, 'start'))
        o.append(f'<rect x="84" y="{y}" width="{w}" height="22" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
                 f'<rect x="84" y="{y}" width="{w/t:.1f}" height="22" fill="{[ORANGE, BLUE, GREEN][i]}"/>')
        o.append(tx(262, y + 15, f'1/{t}', [ORANGE, BLUE, GREEN][i], 12, 'start'))
    return svg(W, 24 + 34 * len(rows), ''.join(o))
