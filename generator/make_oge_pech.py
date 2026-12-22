#!/usr/bin/env python3
"""ОГЭ №1–5, сюжет «Печь для бани»: все типы вопросов по отдельности. HTML -> PDF (Chrome).

python3 make_oge_pech.py [out.pdf]
Данные сюжета и все ответы — в check_oge_pech.py.
Оформление — как у остальных сюжетов: крупный шрифт, тип на странице.
"""
import math
import sys
import make_oge_listy as L
from konspekt_lib import T, CSS, ORANGE, BLUE, GREEN, PURPLE, INK
import check_oge_pech as P

OUT = sys.argv[1] if len(sys.argv) > 1 else 'oge-01-05-pech.pdf'
L.TYPE_NO[0] = 0
TYPE, svg = L.TYPE, L.svg
RED = '#b3262e'
GREY = '#6f7689'


def f(x):
    """17.5 -> 17,5; 18500 -> 18 500"""
    if isinstance(x, float) and x != int(x):
        return str(x).replace('.', ',')
    x = int(x)
    return f'{x:,}'.replace(',', '&nbsp;') if x >= 10000 else str(x)


# ============================================================ таблицы
def pech_tab(st=P.STOVES, hl=()):
    h = ('<tr><th>Номер<br>печи</th><th>Тип</th><th>Объём<br>помещения (куб. м)</th>'
         '<th>Масса<br>(кг)</th><th>Стоимость<br>(руб.)</th></tr>')
    b = ''
    for n, (t, (lo, hi), m, p) in st.items():
        c = ' class="hl"' if n in hl else ''
        b += f'<tr{c}><td><b>{n}</b></td><td>{t}</td><td>{f(lo)} – {f(hi)}</td><td>{m}</td><td>{f(p)}</td></tr>'
    return f'<table class="gv pt ht">{h}{b}</table>'


def match_tab(label, vals):
    c = ''.join(f'<td>{f(v)}</td>' for v in vals)
    e = ''.join('<td>&nbsp;</td>' for _ in vals)
    return f'<table class="mt"><tr><td class="h">{label}</td>{c}</tr><tr><td class="h">Номер печи</td>{e}</tr></table>'


def calc_tab(rows, head=('', 'Стоимость', 'Установка', 'Доставка', 'Итого')):
    h = '<tr>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr>'
    b = ''.join('<tr>' + ''.join(f'<td>{T(str(x))}</td>' for x in r) + '</tr>' for r in rows)
    return f'<table class="gv ct ht">{h}{b}</table>'


# ============================================================ рисунки
def room(a=3.4, b=2.5, c=2.0, dw=70, dh=1.8, labels=True, k=56):
    """Парная (прямоугольный параллелепипед) в косоугольной проекции.
    Размеры — выносными линиями со стрелками снаружи коробки: a (длина), b (ширина), c (высота)."""
    dx, dy = b * k * .5, b * k * .34
    W, H = a * k, c * k
    x0, y0 = 100, 22 + dy + H                 # левый нижний угол передней стены
    E = '#7a5a3a'
    pt = lambda q: ' '.join(f'{x:.1f},{y:.1f}' for x, y in q)
    o = ['<defs><marker id="ra" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
         '<path d="M0 0 L8 4 L0 8 z" fill="context-stroke"/></marker></defs>']
    # невидимые рёбра — тонким пунктиром, под гранями
    hid = 'stroke="#b9a58e" stroke-width=".9" stroke-dasharray="4 3"'
    o.append(f'<line x1="{x0}" y1="{y0}" x2="{x0+dx}" y2="{y0-dy}" {hid}/>'
             f'<line x1="{x0+dx}" y1="{y0-dy}" x2="{x0+W+dx}" y2="{y0-dy}" {hid}/>'
             f'<line x1="{x0+dx}" y1="{y0-dy}" x2="{x0+dx}" y2="{y0-H-dy}" {hid}/>')
    front = [(x0, y0), (x0 + W, y0), (x0 + W, y0 - H), (x0, y0 - H)]
    top = [(x0, y0 - H), (x0 + W, y0 - H), (x0 + W + dx, y0 - H - dy), (x0 + dx, y0 - H - dy)]
    side = [(x0 + W, y0), (x0 + W + dx, y0 - dy), (x0 + W + dx, y0 - H - dy), (x0 + W, y0 - H)]
    o.append(f'<polygon points="{pt(top)}" fill="#f3ece2" fill-opacity=".55" stroke="{E}" stroke-width="1.5" stroke-linejoin="round"/>')
    o.append(f'<polygon points="{pt(side)}" fill="#e8dccb" fill-opacity=".55" stroke="{E}" stroke-width="1.5" stroke-linejoin="round"/>')
    o.append(f'<polygon points="{pt(front)}" fill="#faf5ee" fill-opacity=".55" stroke="{E}" stroke-width="1.5" stroke-linejoin="round"/>')
    # дверь
    ddw, ddh = dw / 100 * k, dh * k
    xd = x0 + W * .14
    o.append(f'<rect x="{xd:.1f}" y="{y0-ddh:.1f}" width="{ddw:.1f}" height="{ddh:.1f}" fill="#c9a27a" stroke="{E}" stroke-width="1.2"/>'
             f'<rect x="{xd+4:.1f}" y="{y0-ddh+4:.1f}" width="{ddw-8:.1f}" height="{ddh-4:.1f}" fill="none" stroke="#a9825a" stroke-width=".8"/>'
             f'<circle cx="{xd+ddw-7:.1f}" cy="{y0-ddh/2:.1f}" r="2.2" fill="#4a3420"/>')
    if labels:
        ext = lambda x1, y1, x2, y2: f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#a7acbf" stroke-width=".8"/>'
        dim = lambda x1, y1, x2, y2, col: (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="1.5" '
                                           f'marker-start="url(#ra)" marker-end="url(#ra)"/>')
        lab = lambda x, y, t, col, anc='middle': (f'<text x="{x:.1f}" y="{y:.1f}" style="font-size:13px;font-weight:800;text-anchor:{anc}" '
                                                   f'fill="{col}">{t}</text>')
        # длина — под передней стеной
        g = 16
        o.append(ext(x0, y0 + 3, x0, y0 + g + 5) + ext(x0 + W, y0 + 3, x0 + W, y0 + g + 5))
        o.append(dim(x0, y0 + g, x0 + W, y0 + g, ORANGE) + lab(x0 + W / 2, y0 + g + 17, f'a = {f(a)} м', ORANGE))
        # ширина — вдоль нижнего правого ребра, со сдвигом вправо-вниз
        ox, oy = 14, 8
        o.append(ext(x0 + W + 3, y0 + 2, x0 + W + ox + 4, y0 + oy + 2)
                 + ext(x0 + W + dx + 3, y0 - dy + 2, x0 + W + dx + ox + 4, y0 - dy + oy + 2))
        o.append(dim(x0 + W + ox, y0 + oy, x0 + W + dx + ox, y0 - dy + oy, BLUE)
                 + lab(x0 + W + dx / 2 + ox + 12, y0 - dy / 2 + oy + 14, f'b = {f(b)} м', BLUE, 'start'))
        # высота — слева от передней стены
        o.append(ext(x0 - 3, y0, x0 - g - 5, y0) + ext(x0 - 3, y0 - H, x0 - g - 5, y0 - H))
        o.append(dim(x0 - g, y0, x0 - g, y0 - H, GREEN) + lab(x0 - g - 7, y0 - H / 2 + 5, f'c = {f(c)} м', GREEN, 'end'))
    return svg(x0 + W + dx + 120, y0 + 44, ''.join(o))


def panel(h, w, mode='center', top=None, sol=False, sc=None):
    """Передняя панель печи с кожухом.
    mode='center': дуга с центром в середине нижней стороны, размеры h (до концов дуги) и w.
    mode='seg': дуга-сегмент; размеры w, h (до концов дуги) и top (до верха дуги)."""
    if mode == 'center':
        R = math.hypot(h, w / 2)
        apex = R
    else:
        s = top - h
        R = (w / 2) ** 2 / (2 * s) + s / 2
        apex = top
    full = apex + 0.42 * h                    # высота передней стенки
    sc = sc or 190 / full
    X0, Y0 = (58 if mode == 'center' else 80), 22 + full * sc
    p = lambda x, y: (X0 + x * sc, Y0 - y * sc)
    o = ['<defs><marker id="pa" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
         '<path d="M0 0 L8 4 L0 8 z" fill="context-stroke"/></marker></defs>']
    # стенка печи
    x, y = p(0, full)
    o.append(f'<rect x="{x}" y="{y}" width="{w*sc}" height="{full*sc}" fill="#dfe1ea" stroke="{INK}" stroke-width="1.3"/>')
    wx, wy = p(w * .3, full - .12 * h)
    o.append(f'<rect x="{wx}" y="{wy}" width="{w*.4*sc}" height="{.16*h*sc}" fill="#fff" stroke="#9aa0b8" stroke-width="1"/>')
    # дверца топки
    dx_, dy_ = p(w * .27, h * .56)
    # дуга кожуха
    ax, ay = p(0, h)
    bx, by = p(w, h)
    o.append(f'<path d="M{ax:.1f} {ay:.1f} A{R*sc:.1f} {R*sc:.1f} 0 0 1 {bx:.1f} {by:.1f}" fill="none" stroke="{RED}" stroke-width="2.6"/>')
    lab = lambda x, y, t, c=INK, anc='middle', fs=12: (f'<text x="{x:.1f}" y="{y:.1f}" style="font-size:{fs}px;font-weight:800;'
                                                         f'text-anchor:{anc};paint-order:stroke;stroke:#fff;stroke-width:3.5px;stroke-linejoin:round" fill="{c}">{t}</text>')
    dim = lambda x1, y1, x2, y2, c: (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" '
                                     f'stroke-width="1.3" marker-start="url(#pa)" marker-end="url(#pa)"/>')
    ext = lambda x1, y1, x2, y2: f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#9aa0b8" stroke-width=".7"/>'
    bl, br = p(0, 0), p(w, 0)
    # ширина снизу
    o.append(ext(bl[0], bl[1], bl[0], bl[1] + 20) + ext(br[0], br[1], br[0], br[1] + 20))
    o.append(dim(bl[0], bl[1] + 14, br[0], br[1] + 14, BLUE) + lab((bl[0] + br[0]) / 2, bl[1] + 30, f(w), BLUE))
    if mode == 'center':
        # высота до концов дуги — слева
        o.append(ext(ax, ay, ax - 22, ay) + ext(bl[0], bl[1], bl[0] - 22, bl[1]))
        o.append(dim(ax - 16, ay, bl[0] - 16, bl[1], GREEN) + lab(ax - 22, (ay + bl[1]) / 2 + 4, f(h), GREEN, 'end'))
        cx, cy = p(w / 2, 0)
        o.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{RED}" stroke-width="1.5"/>'
                 f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3" fill="{RED}"/>')
        mx, my = p(w / 4, h / 2)
        o.append(lab(mx + 9, my - 2, 'R', RED, 'start', 14))
        o.append(lab(ax - 4, ay - 7, 'A', INK, 'end') + lab(bl[0] - 4, bl[1] + 13, 'B', INK, 'end')
                 + lab(cx + 9, cy - 5, 'C', INK, 'start') + lab(br[0] + 5, br[1] + 13, 'D', INK, 'start'))
        if sol:
            o.append(f'<path d="M{ax+6:.1f} {bl[1]:.1f} V{bl[1]-6:.1f} H{ax:.1f}" fill="none" stroke="{INK}" stroke-width="1"/>'
                     f'<line x1="{bl[0]:.1f}" y1="{bl[1]-1:.1f}" x2="{cx:.1f}" y2="{cy-1:.1f}" stroke="{ORANGE}" stroke-width="3"/>'
                     + lab((bl[0] + cx) / 2, bl[1] - 6, f(w / 2), ORANGE))
    else:
        # h — внутренний размер, top — внешний
        tx, ty = p(0, top)
        o.append(ext(ax, ay, ax - 20, ay) + ext(bl[0], bl[1], bl[0] - 46, bl[1]))
        o.append(f'<line x1="{p(w/2, top)[0]:.1f}" y1="{ty:.1f}" x2="{ax-46:.1f}" y2="{ty:.1f}" stroke="#9aa0b8" stroke-width=".7" stroke-dasharray="3 2"/>')
        o.append(dim(ax - 14, ay, bl[0] - 14, bl[1], GREEN) + lab(ax - 18, (ay + bl[1]) / 2 + 18, f(h), GREEN, 'end'))
        o.append(dim(ax - 40, ty, bl[0] - 40, bl[1], ORANGE) + lab(ax - 46, (ty + bl[1]) / 2 - 8, f(top), ORANGE, 'end'))
        o.append(lab(ax - 3, ay - 6, 'A', INK, 'end') + lab(bx + 3, by - 6, 'B', INK, 'start'))
        if sol:
            mx, my = p(w / 2, top)
            hx, hy = p(w / 2, h)
            ox, oy = p(w / 2, top - R)
            o.append(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{INK}" stroke-width="1.2" stroke-dasharray="5 3"/>')
            o.append(f'<line x1="{mx:.1f}" y1="{my:.1f}" x2="{ox:.1f}" y2="{oy:.1f}" stroke="{PURPLE}" stroke-width="1.5"/>')
            o.append(f'<line x1="{ox:.1f}" y1="{oy:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{PURPLE}" stroke-width="1.5"/>')
            o.append(f'<path d="M{hx+7:.1f} {hy:.1f} V{hy+7:.1f} H{hx:.1f}" fill="none" stroke="{INK}" stroke-width="1"/>')
            o.append(f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="3" fill="{PURPLE}"/>')
            o.append(lab(mx, my - 6, 'M', PURPLE) + lab(hx - 5, hy + 13, 'H', INK, 'end') + lab(ox - 6, oy + 4, 'O', PURPLE, 'end')
                     + lab((ox + bx) / 2 + 6, (oy + by) / 2 + 4, 'R', PURPLE, 'start', 14))
        else:
            hx, hy = p(w / 2, h)
            o.append(lab(hx, hy + 18, 'R — ?', RED, 'middle', 13))
    return svg(X0 + w * sc + 40, Y0 + 40, ''.join(o))


# ============================================================ стили
EXTRA2 = '''
.storybox{background:#f6f5f0;border-radius:12px;padding:12px 16px;margin:0 0 14px;font-size:10.2pt;line-height:1.6}
.figrow{display:flex;justify-content:space-around;align-items:center;margin:4px 0 12px}
.pt{width:auto;margin:8px auto 10px;flex:none}.pt td,.pt th{padding:5px 14px;text-align:center;border:1px solid #d9dbe5;white-space:nowrap}
.pt2{font-size:9.2pt}.pt2 td,.pt2 th{padding:5px 7px}
.pt th{background:#f6f5f0;font-size:8.6pt;line-height:1.3}.pt tr.hl td{background:#fdf3ea;font-weight:700}
.ct{width:auto;margin:6px 0 8px}.ct td,.ct th{padding:4px 12px;text-align:center;border:1px solid #d9dbe5;white-space:nowrap}.ct th{background:#f6f5f0;font-size:8.6pt}
.ftab{width:100%;margin:6px 0 10px;table-layout:fixed}.ftab th{background:#f6f5f0;font-size:8.5pt;padding:6px}.ftab td{text-align:center;font-size:12pt;font-weight:700;padding:8px;border:1px solid #e6e4dc}
.traps{display:grid;grid-template-columns:1fr 1fr;gap:8px 14px;margin:8px 0 0}.traps div{background:#fdf3ea;border-radius:9px;padding:8px 12px;font-size:9.8pt;line-height:1.5}
.traps b{color:#d9622b}
.cap{text-align:center}.cap>div{font-size:9pt;font-weight:700;color:#6b7390;margin-top:2px}
'''

S = []
A = S.append
st = P.STOVES
a_, b_, c_ = P.ROOM
STORY = (f'Хозяин дачного участка строит баню с парным отделением. Парное отделение имеет размеры: длина {f(a_)}~м, ширина {f(b_)}~м, '
         f'высота {f(c_)}~м. Окон в парном отделении нет, для доступа внутрь планируется дверь шириной {P.DOOR[0]}~см, высота дверного проёма '
         f'{f(P.DOOR[1])}~м. Для прогрева парного отделения можно использовать электрическую или дровяную печь. '
         f'Для установки дровяной печи дополнительных затрат не потребуется. Установка электрической печи потребует подведения специального кабеля, '
         f'что обойдётся в <b>{f(P.CABLE)}~руб.</b>')

# ---------------------------------------------------------------- стр. 1
A('<div class="eyebrow">ОГЭ · Задания 1–5 · Сюжет «Печь для бани» · 9 класс</div>')
A('<h1>Печь для бани</h1>')
A(f'<p class="lead">{T("Плана здесь нет — есть размеры парной, таблица трёх печей и чертёж кожуха. В сюжете 11 типов вопросов, каждый ниже на отдельной странице. Почти все примеры — по одной истории, она здесь.")}</p>')
A(f'<div class="storybox">{T(STORY)}</div>')
A(f'<div class="figrow"><div class="cap">{room()}<div>Парное отделение</div></div></div>')
A(pech_tab())
A('<table class="ftab"><tr><th>Объём парной</th><th>Площадь пола (потолка)</th><th>Площадь стен</th><th>Печь подходит, если</th></tr><tr>'
  + ''.join(f'<td>{T(x)}</td>' for x in ['$V=abc$', '$S=ab$', '$2(a+b)c-S_{двери}$', 'мин ≤ $V$ ≤ макс']) + '</tr></table>')
A('<div class="traps">'
  '<div><b>Дверь в сантиметрах</b>, а стены — в метрах: 70 см = 0,7 м.</div>'
  '<div><b>Наибольший объём</b> — правое число диапазона, наименьший — левое.</div>'
  '<div><b>«Подходящая по объёму»</b> — сначала посчитайте объём парной и найдите её диапазон.</div>'
  '<div><b>Скидка «в прошлом году»</b> — цена сейчас составляет (100 − скидка)% старой.</div></div>')

# ---------------------------------------------------------------- типы
A(TYPE('Соответствие: масса или стоимость',
       'Установите соответствие между массами и номерами печей. Заполните таблицу, в бланк ответов перенесите последовательность трёх цифр.',
       T('<p>Самый простой вопрос: каждое число из строки найдите в нужном столбце таблицы и запишите номер печи <b>в том же порядке</b>, в каком идут числа.</p>'
         '<p>Числа в строке нарочно перемешаны — не пишите 123 по привычке.</p>'),
       'Массы: 55, 18, 42.' + match_tab('Масса (кг)', [55, 18, 42]) + pech_tab(),
       ['55 кг — печь 2.', '18 кг — печь 3.', '42 кг — печь 1.'],
       '231',
       ['Стоимости: 17~600, 18~500, 23~000 рублей. Запишите номера печей.',
        'Массы: 42, 55, 18 кг. Запишите номера печей.']))

A(TYPE('Соответствие: наибольший и наименьший объём',
       'Установите соответствие между объёмами помещения и номерами печей, для которых данный объём является <b>наибольшим</b> для отопления помещений.',
       T('<p>В столбце «Объём помещения» у каждой печи диапазон «от – до».</p>'
         '<div class="big">наибольший — правое число, наименьший — левое</div>'
         '<p>Прочитайте, какое слово в вопросе: от него зависит, с какой стороны тире искать.</p>'),
       'Наибольший объём: 17,5; 14; 18.' + match_tab('Объём (куб. м)', [17.5, 14, 18]) + pech_tab(),
       ['Правые числа диапазонов: печь 1 — 14, печь 2 — 18, печь 3 — 17,5.', '17,5 → 3; 14 → 1; 18 → 2.'],
       '312',
       ['Наименьший объём: 12; 9; 8. Запишите номера печей.',
        'Наибольший объём: 14; 18; 17,5. Запишите номера печей.']))

A(TYPE('Объём и площадь пола',
       'Найдите объём парного отделения строящейся бани. Ответ дайте в кубических метрах.',
       T('<p>Парная — прямоугольный параллелепипед.</p>'
         '<div class="big">$V=a*b*c$, $S_{пола}=S_{потолка}=a*b$</div>'
         '<p>Площадь пола и площадь потолка одинаковые — высота в них не участвует.</p>'),
       f'Найдите объём парной: длина {f(a_)} м, ширина {f(b_)} м, высота {f(c_)} м.',
       [f'$V={f(a_)}*{f(b_)}*{f(c_)}$.', '$3{,}4*2{,}5=8{,}5$; $8{,}5*2=17$ куб. м.'],
       '17',
       [f'Найдите площадь пола той же парной ({f(a_)} × {f(b_)} × {f(c_)} м).',
        'Парная: длина 3,2 м, ширина 2,5 м, высота 2,1 м. Найдите её объём.',
        'Парная: длина 3,6 м, ширина 2 м, высота 2,2 м. Найдите площадь потолка.'],
       fig=room(k=40)))

A(TYPE('Площадь стен без двери',
       'Найдите суммарную площадь стен парного отделения строящейся бани (без площади двери). Ответ дайте в квадратных метрах.',
       T('<p>Четыре стены вместе — это прямоугольник: периметр пола на высоту. Потом вычтите дверь.</p>'
         '<div class="big">$S=2(a+b)*c-S_{двери}$</div>'
         '<p>Ширина двери дана <b>в сантиметрах</b> — переведите в метры.</p>'),
       f'Парная {f(a_)} × {f(b_)} × {f(c_)} м, дверь шириной 70 см и высотой 1,8 м.',
       ['Стены: $2*(3{,}4+2{,}5)*2=23{,}6$ кв. м.', 'Дверь: $0{,}7*1{,}8=1{,}26$ кв. м.', '$23{,}6-1{,}26=22{,}34$ кв. м.'],
       '22,34',
       ['Парная 3,2 × 2,5 × 2,1 м, дверь шириной 60 см и высотой 1,8 м. Найдите площадь стен без двери.',
        'Парная 3 × 2,4 × 2,2 м, дверь шириной 64 см и высотой 2 м. Найдите площадь стен без двери.']))

hl2 = (P.wood_fit(st, P.ROOM), 3)
A(TYPE('Подходящая печь: дешевле или дороже',
       'На сколько рублей покупка дровяной печи, подходящей по объёму парного отделения, обойдётся дешевле электрической с учётом установки?',
       T('<p>Три шага:</p><ol style="margin:0 0 8px 20px"><li>посчитайте объём парной;</li>'
         '<li>среди <b>дровяных</b> найдите ту, в диапазон которой он попадает;</li>'
         '<li>сравните цены. «С учётом установки» — к электрической прибавьте кабель, «без учёта» — не прибавляйте.</li></ol>'),
       f'Объём парной — 17 куб. м (тип 3). Кабель для электрической печи — {f(P.CABLE)}~руб.' + pech_tab(hl=hl2),
       ['17 не входит в 8 – 14, но входит в 12 – 18 → дровяная печь 2, 23~000 руб.',
        'Электрическая с установкой: $17~600+5~900=23~500$ руб.', '$23~500-23~000=500$ руб.'],
       '500',
       ['На сколько рублей та же дровяная печь обойдётся <b>дороже</b> электрической <b>без учёта</b> установки?',
        'Если бы объём парной был 13 куб. м, сколько подошло бы дровяных печей? (Подумайте, почему в ОГЭ так не бывает.)']))

A(TYPE('Покупка с доставкой и установкой',
       'Во сколько рублей обойдётся покупка дровяной печи, подходящей по объёму парного отделения, с доставкой, если доставка печи до дачного участка будет стоить 1300 рублей?',
       T('<p>Сложите всё, что придётся заплатить. Удобно записать в строчку:</p>'
         '<div class="big">цена + установка + доставка</div>'
         '<p>Установка (кабель) нужна <b>только электрической</b> печи. У дровяной её нет.</p>'),
       'Дровяная печь, подходящая по объёму (печь 2), доставка 1300 руб.'
       + calc_tab([['Печь 2', '23~000', '—', '1~300', '24~300']]),
       ['По объёму подходит дровяная печь 2 (тип 5): 23~000 руб.', '$23~000+1~300=24~300$ руб.'],
       '24~300',
       ['Сколько обойдётся та же дровяная печь с доставкой за 1500 рублей?',
        'Сколько обойдётся электрическая печь с установкой и доставкой, если доставка стоит 900 рублей?']))

A(TYPE('Скидка на печь',
       'На дровяную печь, масса которой 42 кг, сделали скидку 15%. Сколько рублей стала стоить печь?',
       T('<p>Сначала по массе (или типу) найдите в таблице, о какой печи речь. Потом:</p>'
         '<div class="big">новая цена = цена · (100% − скидка)</div>'
         '<p>Скидка 15% — значит, платим 85%, то есть умножаем на 0,85.</p>'),
       'Дровяная печь массой 42 кг, скидка 15%.' + pech_tab(hl=(1,)),
       ['42 кг — печь 1, она стоит 18~500 руб.', '$18~500*0{,}85=15~725$ руб.'],
       '15~725',
       ['На электрическую печь сделали скидку 10%. Сколько рублей стала стоить печь?',
        'На печь массой 55 кг сделали скидку 12%. Сколько рублей стала стоить печь?']))

A(TYPE('Сколько стоила в прошлом году',
       'В прошлом году печи стоили дороже. На них были сделаны скидки: на печь номер 1 — 26%, на печь номер 2 — 20%, на печь номер 3 — 20%. Сколько рублей стоила печь номер 3 в прошлом году?',
       T('<p>Скидку считают от <b>старой</b> цены, а в таблице — новая. Поэтому вычитать проценты из нынешней цены нельзя.</p>'
         '<div class="big">новая = старая · (100% − скидка) → старая = новая : (1 − скидка)</div>'),
       'Печь 3 сейчас стоит 17~600 руб., скидка составила 20%.',
       ['Сейчас печь стоит $100%-20%=80%$ старой цены.', '$17~600:0{,}8=22~000$ руб.',
        'Проверка: $22~000*0{,}8=17~600$ ✓'],
       '22~000',
       ['Печь 1 стоит 18~500 руб., скидка на неё была 26%. Сколько она стоила в прошлом году?',
        'Печь 2 стоит 23~000 руб., скидка на неё была 20%. Сколько она стоила в прошлом году?']))

A(TYPE('Скидки на товар и доставку',
       'Доставка любой печи из магазина до участка стоит 1200 рублей. При покупке печи стоимостью больше 20~000 рублей магазин делает скидку 10% на товар и 25% на доставку. Сколько рублей будет стоить покупка печи номер 2 с доставкой на этих условиях?',
       T('<p>Сначала проверьте условие: <b>дороже ли печь порога</b>? Если нет — скидок нет вообще.</p>'
         '<p>Если да — две разные скидки: одна на печь, другая на доставку. Считайте их отдельно и сложите.</p>'),
       'Печь 2, доставка 1200 руб., порог 20~000 руб., скидки 10% и 25%.'
       + calc_tab([['Печь 2', '23~000', '10%', '$23~000*0{,}9=20~700$'], ['Доставка', '1~200', '25%', '$1~200*0{,}75=900$']],
                  head=('', 'Цена', 'Скидка', 'К оплате')),
       ['$23~000>20~000$ — скидки есть.', 'Итого: $20~700+900=21~600$ руб.'],
       '21~600',
       ['Те же условия. Сколько рублей будет стоить покупка печи номер 1 с доставкой?',
        'Доставка стоит 1000 рублей. При покупке печи дороже 17~000 рублей скидка 5% на товар и 30% на доставку. Сколько будет стоить печь номер 3 с доставкой?']))

A(TYPE('Радиус арки: центр внизу',
       'Верхняя часть кожуха выполнена в виде арки, приваренной к передней стенке печки по дуге окружности с центром в середине нижней части кожуха. Найдите радиус закругления арки R в сантиметрах.',
       T('<p>Центр C — середина нижней стороны BD. Радиус CA — гипотенуза прямоугольного треугольника ABC:</p>'
         '<div class="big">$R^2=AB^2+BC^2$, где $BC=BD:2$</div>'
         '<p>Частая ошибка — взять всю ширину BD вместо половины.</p>'),
       'Размеры на рисунке: AB = 48 см, BD = 40 см.',
       ['$BC=40:2=20$ см.', '$R^2=48^2+20^2=2304+400=2704$.', '$R=\\sqrt{2704}=52$ см.'],
       '52',
       ['AB = 45 см, BD = 56 см. Найдите R.', 'AB = 40 см, BD = 60 см. Найдите R.'],
       fig=panel(48, 40, sol=True), cols=2))

A(TYPE('Радиус арки по ширине и высоте',
       'Верхняя часть кожуха выполнена в виде арки по дуге окружности. Размеры кожуха показаны на рисунке. Найдите радиус R в сантиметрах (дополнительное задание).',
       T('<p>Центр O неизвестен. Опустите из него перпендикуляр OM на хорду AB: он делит её пополам в точке H. '
         'Высота «шапки» $HM$ — разница двух вертикальных размеров.</p>'
         '<div class="big">$R^2=(R-HM)^2+HB^2$</div>'
         '<p>$R^2$ сократится — останется линейное уравнение.</p>'),
       'Ширина кожуха 48 см, высота до концов дуги 40 см, до верха арки 48 см.',
       ['$HB=48:2=24$, $HM=48-40=8$.', '$R^2=(R-8)^2+24^2$ → $R^2=R^2-16R+64+576$.', '$16R=640$, $R=40$ см.'],
       '40',
       ['Ширина 40 см, высота до концов дуги 45 см, до верха 50 см. Найдите R.',
        'Ширина 60 см, высота до концов дуги 40 см, до верха 50 см. Найдите R.'],
       fig=panel(40, 48, mode='seg', top=48, sol=True), cols=2))

# ---------------------------------------------------------------- полный набор
F = P.STOVES_F
af, bf, cf = P.ROOM_F
A('<section class="type"><div class="tag" style="color:#d9622b">Как на экзамене</div><h2>Полный набор: 5 заданий</h2>')
A('<div class="storybox">' + T(
    f'Хозяин дачного участка строит баню с парным отделением. Парное отделение имеет размеры: длина {f(af)}~м, ширина {f(bf)}~м, высота {f(cf)}~м. '
    f'Окон в парном отделении нет, для доступа внутрь планируется дверь шириной {P.DOOR_F[0]}~см, высота дверного проёма {f(P.DOOR_F[1])}~м. '
    f'Для прогрева парного отделения можно использовать электрическую или дровяную печь. В таблице представлены характеристики трёх печей. '
    f'Для установки дровяной печи дополнительных затрат не потребуется. Установка электрической печи потребует подведения специального кабеля, '
    f'что обойдётся в {f(P.CABLE_F)}~руб.') + '</div>')
A(f'<div class="figrow" style="justify-content:space-between;gap:10px"><div style="flex:none">{pech_tab(F).replace("gv pt", "gv pt pt2")}</div>'
  f'<div class="cap">{panel(36, 30, sc=2.8)}<div>К заданию 5</div></div></div>')
fin = ['Установите соответствие между массами и номерами печей. В ответ запишите последовательность трёх цифр.' + match_tab('Масса (кг)', [20, 52, 45]),
       'Найдите суммарную площадь стен парного отделения строящейся бани (без площади двери). Ответ дайте в квадратных метрах.',
       'На сколько рублей покупка дровяной печи, подходящей по объёму парного отделения, обойдётся дешевле электрической с учётом установки?',
       'В прошлом году печи стоили дороже. На печь номер 1 скидка составила 24%, на печь номер 2 — 10%, на печь номер 3 — 15%. Сколько рублей стоила печь номер 1 в прошлом году?',
       None]
A('<div class="final">' + ''.join(
    f'<div class="t"><span class="tn" style="background:#d9622b">{i+1}</span><div class="tq">{T(q)}</div></div>'
    for i, q in enumerate(fin[:4]))
  + '<div class="t"><span class="tn" style="background:#d9622b">5</span><div class="tq">'
  + T('Хозяин выбрал дровяную печь. Верхняя часть кожуха — арка по дуге окружности с центром в середине нижней части кожуха. '
      'Размеры (в см) показаны на рисунке. Найдите радиус закругления арки R в сантиметрах.') + '</div></div></div></section>')

# ---------------------------------------------------------------- ответы
A('<section class="type"><div class="tag" style="color:#1f9d6b">Проверка</div><h2>Ответы</h2>')
rows = [('1. Масса / стоимость', '312', '123', '—'),
        ('2. Наибольший / наименьший объём', '231', '123', '—'),
        ('3. Объём и площадь пола', '8,5', '16,8', '7,2'),
        ('4. Площадь стен без двери', '22,86', '22,48', '—'),
        ('5. Подходящая печь', '5400', 'две', '—'),
        ('6. С доставкой и установкой', '24500', '24400', '—'),
        ('7. Скидка на печь', '15840', '20240', '—'),
        ('8. Цена в прошлом году', '25000', '28750', '—'),
        ('9. Скидки на товар и доставку', '19700', '17420', '—'),
        ('10. Радиус арки: центр внизу', '53', '50', '—'),
        ('11. Радиус арки по ширине и высоте', '42,5', '50', '—')]
A('<table class="anst"><tr><th>Тип</th><th>1</th><th>2</th><th>3</th></tr>'
  + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table>')
A('<p style="margin-top:18px"><b>Полный набор:</b></p>')
A('<table class="anst"><tr><th>Задание</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr>'
  '<tr><td>Ответ</td><td>321</td><td>22,52</td><td>400</td><td>25000</td><td>39</td></tr></table>')
A(f'<p class="note2">{T("Тип 5.2: 13 куб. м входит и в 8 – 14, и в 12 – 18 — подошли бы обе дровяные печи, поэтому в ОГЭ размеры подбирают так, чтобы подходила ровно одна. "
                       "Тип 9.1: печь 1 стоит 18~500 руб. — меньше порога, скидок нет: $18~500+1~200=19~700$. "
                       "Набор: объём $3{,}5*2{,}4*2=16{,}8$ → дровяная печь 2 (10 – 17,5); $18~400+6~000-24~000=400$; "
                       "$19~000:0{,}76=25~000$; $R^2=36^2+15^2=1521$, $R=39$.")}</p></section>')

BODY = ''.join(S).replace('<span class="sq">√<span>', L.RAD).replace('~', '&nbsp;')


def render(out_pdf):
    import pathlib
    from playwright.sync_api import sync_playwright
    html_ = (f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><title>ОГЭ №1–5. Печь для бани</title>'
             f'<style>{CSS}{L.EXTRA}{EXTRA2}</style></head><body>{BODY}</body></html>')
    hp = pathlib.Path(out_pdf).with_suffix('.html')
    hp.write_text(html_, encoding='utf-8')
    link = ('<span style="color:#d9622b;font-weight:700">Канал в Telegram: '
            '<a style="color:#d9622b;text-decoration:none" href="https://t.me/oge_ege_konspekty">t.me/oge_ege_konspekty</a></span>')
    head = f'<div style="width:100%;font-family:Inter;font-size:9px;text-align:center;padding-top:5mm">{link}</div>'
    foot = ('<div style="width:100%;font-family:Inter;font-size:7.5px;color:#1d2540;padding:0 16mm;display:flex;'
            'justify-content:space-between;align-items:center"><span>ОГЭ · Задания 1–5 · Печь для бани</span>'
            f'<span style="font-size:9px">{link}</span>'
            '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = b.new_page()
        pg.goto('file://' + str(hp.resolve()))
        pg.wait_for_timeout(300)
        pg.pdf(path=out_pdf, format='A4', print_background=True, display_header_footer=True,
               header_template=head, footer_template=foot,
               margin={'top': '18mm', 'bottom': '16mm', 'left': '16mm', 'right': '16mm'})
        b.close()


if __name__ == '__main__':
    render(OUT)
    print('готово:', OUT)
