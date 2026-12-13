#!/usr/bin/env python3
"""ОГЭ по номерам: задания 1–5 (практико-ориентированный блок). HTML -> PDF (Chrome).

python3 make_oge_1_5.py [out.pdf]
Числа проверяет check_oge_1_5.py.
"""
import sys
from konspekt_lib import (H, F, P, UL, WHY, ERR, NOTE, EX, ROW, ALG, T, CSS,
                          ORANGE, BLUE, GREEN, PURPLE, INK)

OUT = sys.argv[1] if len(sys.argv) > 1 else 'oge-01-05-praktika.pdf'
TG = 'Канал в Telegram: t.me/oge_ege_konspekty'
GRID = '#c9ccd8'


# ============================================================ рисунки (SVG)
def svg(w, h, body):
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">'
            + body + '</svg>')


def grid(x0, y0, nx, ny, c, col=GRID, sw=0.6):
    o = []
    for i in range(nx + 1):
        o.append(f'<line x1="{x0+i*c}" y1="{y0}" x2="{x0+i*c}" y2="{y0+ny*c}" stroke="{col}" stroke-width="{sw}"/>')
    for j in range(ny + 1):
        o.append(f'<line x1="{x0}" y1="{y0+j*c}" x2="{x0+nx*c}" y2="{y0+j*c}" stroke="{col}" stroke-width="{sw}"/>')
    return ''.join(o)


def num(x, y, k, r=8):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.3"/>'
            f'<text x="{x}" y="{y+3.6}" class="lb" style="font-size:10px;font-weight:800">{k}</text>')


def plan_example():
    """Мини-план участка 12×8 клеток для задания 1."""
    c, x0, y0 = 17, 6, 6
    W, Hh = 12, 8
    R = lambda a, b, cc, d: (x0 + a*c, y0 + (Hh-d)*c, (cc-a)*c, (d-b)*c)
    o = [grid(x0, y0, W, Hh, c)]
    for (a, b, cc, d) in [(4, 3, 8, 7), (8, 0, 11, 2), (1, 0, 4, 2)]:
        x, y, w, h = R(a, b, cc, d)
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    o.append(f'<circle cx="{x0+2*c}" cy="{y0+(Hh-5)*c}" r="{c*0.8}" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    o.append(num(x0+6*c, y0+(Hh-5)*c, 3))
    o.append(num(x0+9.5*c, y0+(Hh-1)*c, 1))
    o.append(num(x0+2*c, y0+(Hh-5)*c, 4))
    o.append(num(x0+2.5*c, y0+(Hh-1)*c, 2))
    # забор и калитка
    gx1, gx2 = x0 + 5*c, x0 + 7*c
    yb = y0 + Hh*c
    o.append(f'<path d="M{gx1} {yb} H{x0} V{y0} H{x0+W*c} V{yb} H{gx2}" fill="none" stroke="{INK}" stroke-width="2.4"/>')
    o.append(f'<text x="{(gx1+gx2)/2}" y="{yb+13}" class="cp" style="font-size:9.5px">калитка</text>')
    return svg(x0*2 + W*c, y0 + Hh*c + 18, ''.join(o))


def roads():
    """Шоссе под прямым углом и прямая грунтовая дорога."""
    s = 4.2
    A, L, G, Z = (58, 150), (58 + 9*s, 150), (58 + 33*s, 150), (58 + 33*s, 150 - 32*s)
    o = [f'<polyline points="{A[0]},{A[1]} {G[0]},{G[1]} {Z[0]},{Z[1]}" fill="none" stroke="{INK}" stroke-width="5"/>',
         f'<polyline points="{A[0]},{A[1]} {G[0]},{G[1]} {Z[0]},{Z[1]}" fill="none" stroke="#fff" stroke-width="2.6"/>',
         f'<line x1="{L[0]}" y1="{L[1]}" x2="{Z[0]}" y2="{Z[1]}" stroke="{ORANGE}" stroke-width="2" stroke-dasharray="6 4"/>',
         f'<path d="M{G[0]-10} {G[1]} v-10 h10" fill="none" stroke="{INK}" stroke-width="1"/>']
    for (x, y), lab, dx, dy, anc in [(A, 'Сосновка', -8, 4, 'end'), (L, 'Липки', 0, 16, 'middle'),
                                     (G, 'Горки', 0, 16, 'middle'), (Z, 'Заречная', -8, 4, 'end')]:
        o.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
        o.append(f'<text x="{x+dx}" y="{y+dy}" style="font-size:9.5px;font-weight:600;text-anchor:{anc}" fill="{INK}">{lab}</text>')
    o.append(f'<text x="{(L[0]+G[0])/2}" y="{L[1]-6}" class="cp">24 км</text>')
    o.append(f'<text x="{(A[0]+L[0])/2}" y="{L[1]-6}" class="cp">9 км</text>')
    o.append(f'<text x="{G[0]+6}" y="{(G[1]+Z[1])/2}" class="cp" style="text-anchor:start">32 км</text>')
    o.append(f'<text x="{(L[0]+Z[0])/2-8}" y="{(L[1]+Z[1])/2-6}" class="cp" style="fill:{ORANGE};font-weight:700;text-anchor:end">?</text>')
    return svg(Z[0] + 46, 170, ''.join(o))


def greenhouse():
    """Торец теплицы: полуокружность r = 2 м, вход EFKN."""
    k, cx, cy = 38, 92, 96
    o = [f'<path d="M{cx-2*k} {cy} A{2*k} {2*k} 0 0 1 {cx+2*k} {cy} Z" fill="#f3f5fb" stroke="{INK}" stroke-width="1.8"/>',
         f'<rect x="{cx-1.2*k}" y="{cy-1.6*k}" width="{2.4*k}" height="{1.6*k}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>',
         f'<line x1="{cx}" y1="{cy}" x2="{cx-1.2*k}" y2="{cy-1.6*k}" stroke="{BLUE}" stroke-width="1.4"/>',
         f'<text x="{cx-0.42*k}" y="{cy-0.95*k}" style="font-size:10px;font-weight:700" fill="{BLUE}">r</text>',
         f'<line x1="{cx-1.2*k}" y1="{cy}" x2="{cx}" y2="{cy}" stroke="{BLUE}" stroke-width="2.2"/>',
         f'<circle cx="{cx}" cy="{cy}" r="2.5" fill="{INK}"/>']
    for x, lab in [(cx-2*k, 'A'), (cx-1.2*k, 'E'), (cx+1.2*k, 'N'), (cx+2*k, 'D'), (cx, 'O')]:
        o.append(f'<text x="{x}" y="{cy+14}" class="lb" style="font-style:italic;font-family:Latin Modern Roman,serif;font-size:12px">{lab}</text>')
    o.append(f'<text x="{cx-1.2*k-9}" y="{cy-1.6*k-4}" class="lb" style="font-style:italic;font-family:Latin Modern Roman,serif;font-size:12px">F</text>')
    o.append(f'<text x="{cx+1.2*k+9}" y="{cy-1.6*k-4}" class="lb" style="font-style:italic;font-family:Latin Modern Roman,serif;font-size:12px">K</text>')
    return svg(2*cx, cy + 20, ''.join(o))


def tire():
    """Колесо: протектор, литой диск, размеры H, D диска и D колеса."""
    import math
    cx, cy, R, r = 112, 96, 80, 50
    o = ['<defs>'
         f'<marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         f'<path d="M0 0 L8 4 L0 8 z" fill="context-stroke"/></marker>'
         '<radialGradient id="rim" cx="45%" cy="40%" r="65%"><stop offset="0" stop-color="#f4f6fa"/>'
         '<stop offset="1" stop-color="#c3c9d8"/></radialGradient></defs>']
    # шина и протектор
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#2a2e3b"/>')
    for k in range(48):
        a = math.radians(k * 7.5)
        x1, y1 = cx + (R - 7) * math.cos(a), cy + (R - 7) * math.sin(a)
        x2, y2 = cx + R * math.cos(a), cy + R * math.sin(a)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#454b5e" stroke-width="2.2"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R-9}" fill="none" stroke="#3b4152" stroke-width="1.2"/>')
    # диск
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#rim)" stroke="#8d94a8" stroke-width="2.5"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r-6}" fill="none" stroke="#a9b0c2" stroke-width="1"/>')
    for k in range(5):
        a = math.radians(-90 + k * 72)
        pts = []
        for da, rr in ((-0.33, 12), (-0.13, r - 7), (0.13, r - 7), (0.33, 12)):
            pts.append(f'{cx + rr*math.cos(a+da):.1f},{cy + rr*math.sin(a+da):.1f}')
        o.append(f'<polygon points="{" ".join(pts)}" fill="#dfe3ec" stroke="#9aa1b5" stroke-width="1" stroke-linejoin="round"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="12" fill="#b4bacb" stroke="#8d94a8" stroke-width="1"/>')
    for k in range(5):
        a = math.radians(-90 + 36 + k * 72)
        o.append(f'<circle cx="{cx+7*math.cos(a):.1f}" cy="{cy+7*math.sin(a):.1f}" r="1.6" fill="#6f7689"/>')
    # выносные линии
    xr = cx + R + 22
    for yy in (cy - R, cy - r, cy + r, cy + R):
        o.append(f'<line x1="{cx}" y1="{yy}" x2="{xr+5}" y2="{yy}" stroke="#8d94a8" stroke-width=".7" stroke-dasharray="3 2"/>')
    xl = cx - R - 22
    for yy in (cy - R, cy + R):
        o.append(f'<line x1="{xl-5}" y1="{yy}" x2="{cx}" y2="{yy}" stroke="#8d94a8" stroke-width=".7" stroke-dasharray="3 2"/>')
    # размеры
    def dim(x, y1, y2, col):
        return (f'<line x1="{x}" y1="{y1+1}" x2="{x}" y2="{y2-1}" stroke="{col}" stroke-width="1.5" '
                f'marker-start="url(#ar)" marker-end="url(#ar)"/>')
    o.append(dim(xr, cy - R, cy - r, ORANGE))
    o.append(dim(xr, cy - r, cy + r, BLUE))
    o.append(dim(xr, cy + r, cy + R, ORANGE))
    o.append(dim(xl, cy - R, cy + R, INK))
    o.append(f'<text x="{xr+8}" y="{cy-(R+r)/2+4}" style="font-size:11px;font-weight:700" fill="{ORANGE}">H</text>')
    o.append(f'<text x="{xr+8}" y="{cy-3}" style="font-size:10px;font-weight:700" fill="{BLUE}">D диска</text>')
    o.append(f'<text x="{xr+8}" y="{cy+10}" style="font-size:8.5px" fill="{BLUE}">(R16 → 16″)</text>')
    o.append(f'<text x="{xr+8}" y="{cy+(R+r)/2+4}" style="font-size:11px;font-weight:700" fill="{ORANGE}">H</text>')
    o.append(f'<text x="{xl-6}" y="{cy-3}" style="font-size:10px;font-weight:700;text-anchor:end" fill="{INK}">D колеса</text>')
    o.append(f'<text x="{xl-6}" y="{cy+10}" style="font-size:8.5px;text-anchor:end" fill="{INK}">= D + 2H</text>')
    return svg(cx + R + 92 + 6, 2 * cy, ''.join(o)).replace('<svg ', '<svg style="margin-left:-38px" ', 1) if False else \
        f'<svg viewBox="{xl-62} 0 {xr+80-(xl-62)} {2*cy}" width="{xr+80-(xl-62)}" height="{2*cy}" xmlns="http://www.w3.org/2000/svg">' + ''.join(o) + '</svg>'


def paper():
    """Лист А0, разрезанный на А1…А4."""
    W, Hh = 150, 106
    o = [f'<rect x="1" y="1" width="{W}" height="{Hh}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>']
    x, y, w, h = 1, 1, W, Hh
    names = ['А1', 'А2', 'А3', 'А4']
    for k, nm in enumerate(names):
        if w >= h:
            w2 = w / 2
            o.append(f'<line x1="{x+w2}" y1="{y}" x2="{x+w2}" y2="{y+h}" stroke="{INK}" stroke-width="1.1"/>')
            o.append(f'<text x="{x+w2+w2/2}" y="{y+h/2+4}" class="lb">{nm}</text>')
            w = w2
        else:
            h2 = h / 2
            o.append(f'<line x1="{x}" y1="{y+h2}" x2="{x+w}" y2="{y+h2}" stroke="{INK}" stroke-width="1.1"/>')
            o.append(f'<text x="{x+w/2}" y="{y+h2+h2/2+4}" class="lb">{nm}</text>')
            h = h2
    o.append(f'<text x="{x+w/2}" y="{y+h/2+4}" class="lb" style="font-size:8px">А4</text>')
    return svg(W + 2, Hh + 2, ''.join(o))


def flat():
    """План квартиры: клетка 0,4 × 0,4 м."""
    c, x0, y0, W, Hh = 13, 4, 4, 24, 18
    rooms = [(0, 0, 10, 8, 2), (10, 0, 16, 8, 4), (16, 0, 24, 8, 3), (0, 8, 14, 18, 5), (14, 8, 24, 18, 1)]
    o = [grid(x0, y0, W, Hh, c, col='#b9bdcc', sw=0.55)]
    Y = lambda d: y0 + (Hh - d) * c
    for a, b, cc, d, k in rooms:
        o.append(f'<rect x="{x0+a*c}" y="{Y(d)}" width="{(cc-a)*c}" height="{(d-b)*c}" fill="none" stroke="{INK}" stroke-width="2.2"/>')
        o.append(num(x0 + (a + cc) / 2 * c, Y((b + d) / 2), k, r=9))
    # двери: белые разрывы в стенах
    for (xa, ya, xb, yb) in [(10, 3, 10, 5), (16, 3, 16, 5), (11, 8, 13, 8), (14.5, 8, 15.5, 8)]:
        o.append(f'<line x1="{x0+xa*c}" y1="{Y(ya)}" x2="{x0+xb*c}" y2="{Y(yb)}" stroke="#fff" stroke-width="3.4"/>')
    # входная дверь
    o.append(f'<line x1="{x0+12*c}" y1="{Y(0)}" x2="{x0+14*c}" y2="{Y(0)}" stroke="#fff" stroke-width="3.4"/>')
    o.append(f'<path d="M{x0+12*c} {Y(0)+12} l{2*c} 0" stroke="{ORANGE}" stroke-width="1.6"/>')
    o.append(f'<path d="M{x0+13*c} {Y(0)+20} v-12 l-3 5 m3 -5 l3 5" fill="none" stroke="{ORANGE}" stroke-width="1.6"/>')
    o.append(f'<text x="{x0+15*c}" y="{Y(0)+19}" class="cp" style="text-anchor:start;fill:{ORANGE};font-weight:700">вход</text>')
    return svg(x0 * 2 + W * c, Y(0) + 26, ''.join(o))


# ============================================================ разметка
def table(head, rows, cls=''):
    h = ''.join(f'<th>{T(x)}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td>{T(str(x))}</td>' for x in r) + '</tr>' for r in rows)
    return f'<table class="{cls}"><tr>{h}</tr>{b}</table>'


def TASK(k, text, col=ORANGE):
    return f'<div class="t"><span class="tn" style="background:{col}">{k}</span><div>{text}</div></div>'


def matchtab(objs):
    cells = ''.join(f'<td>{o}</td>' for o in objs)
    empty = ''.join('<td>&nbsp;</td>' for _ in objs)
    return (f'<table class="mt"><tr><td class="h">Объекты</td>{cells}</tr>'
            f'<tr><td class="h">Цифры</td>{empty}</tr></table>')


EXTRA = '''
.mt{width:auto;margin:5px 0}.mt td{border:1px solid #c9ccd8;padding:3px 12px;text-align:center;min-width:62px}.mt td.h{font-weight:700;text-align:left;background:#f6f5f0}
.story{background:#f6f5f0;border-radius:8px;padding:8px 12px;margin:6px 0 8px;font-size:9.3pt;break-inside:avoid}
.story p{margin:3px 0}.story .row{align-items:flex-start}
.kind{display:inline-block;font-size:7pt;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#fff;background:#d9622b;border-radius:4px;padding:1px 6px;margin-right:6px}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:6px 0}
.card{border:1px solid #e6e4dc;border-radius:8px;padding:6px 10px;font-size:8.9pt;break-inside:avoid}
.card .ct{font-weight:700;margin-bottom:2px}
.anst td,.anst th{text-align:center}
.center{text-align:center}
.pb{break-before:page}
h2{break-before:page}
h2#s1{break-before:auto}
'''

S = []
A = S.append

# ---------------------------------------------------------------- шапка
A('<div class="eyebrow">ОГЭ · Задания 1–5 · Практические задачи · 9 класс</div>')
A('<h1>Практико-ориентированный блок</h1>')
A('<div class="toc">1 · Что за задания · 2 · Задание 1: читаем план · 3 · Площади, клетки и упаковки · '
  '4 · Проценты · 5 · Геометрия в сюжетах · 6 · Тарифы и выгодный выбор · 7 · Форматы бумаги · '
  '8 · Алгоритм и ошибки · 9 · Тренировка · Ответы</div>')
A(P('<b>Как устроен файл.</b> Задания 1–5 — это пять вопросов к одному сюжету: участок, квартира, дорога, '
    'тарифы, шины, теплица… Сюжеты меняются, а умения внутри одни и те же. Разделы 2–7 — эти умения с короткими '
    'примерами, раздел 8 — порядок работы и ошибки, в конце — два полных сюжета по 5 заданий и ответы.'))

# ---------------------------------------------------------------- 1
A(H('Что за задания'))
A(ROW(
    P('Дан текст и к нему план, схема или таблица. По ним нужно ответить на 5 вопросов — каждый по <b>1 баллу</b>. '
      'Ответ — число или последовательность цифр. Задание 1 почти всегда на <b>соответствие</b>: какой цифрой на плане '
      'обозначен каждый объект или какой номер у каждой строки таблицы.')
    + P('<b>Главное:</b> всё нужное есть в тексте и на рисунке. Ничего «знать про шины» или «про теплицы» заранее не надо — '
        'надо внимательно читать и аккуратно считать. Задания идут в первой части, но по времени они самые долгие: '
        'закладывайте на блок 20–25 минут.'),
    '<div class="card" style="width:205px"><div class="ct">Частые сюжеты</div>' + UL(
        'план участка или квартиры', 'дороги и маршруты', 'тарифы, счётчики, связь', 'шины и колёса',
        'теплица, печь, баня', 'листы бумаги формата А') + '</div>'))
A(F('площадь — по клеткам', 'проценты', 'теорема Пифагора', 'окружность', 'округление вверх', 'время = путь : скорость'))
A(NOTE('Это шесть «кирпичиков», из которых собраны почти все вопросы блока.'))

# ---------------------------------------------------------------- 2
A(H('Задание 1: читаем план'))
A(ROW(
    P('Текст описывает расположение объектов словами: «справа от ворот», «напротив входа», «слева от дома». '
      'Направления даются <b>с точки зрения того, кто входит</b> — то есть встаньте на план у входа лицом внутрь.')
    + ALG('Как заполнить таблицу',
          'Найдите на плане вход (ворота, калитку, дверь) — это точка отсчёта.',
          'Разворачивайте план «к себе входом»: справа от входящего — справа на рисунке, если вход внизу.',
          'Идите по тексту фраза за фразой и подписывайте объекты прямо на плане.',
          'Использованные цифры вычёркивайте. Последний объект часто определяется «методом исключения» — но проверьте и его по тексту.',
          'Записывайте цифры <b>в порядке столбцов таблицы</b>, а не по порядку цифр на плане.'),
    plan_example()))
A(EX('Если войти через калитку, справа будет сарай, слева — гараж. Напротив калитки стоит дом, слева от дома — колодец. '
     'Заполните таблицу: дом, сарай, колодец, гараж.',
     ['Калитка внизу, входим вверх: справа от неё — прямоугольник 1 (сарай), слева — 2 (гараж).',
      'Напротив калитки, в глубине — 3 (дом). Слева от дома — круг 4 (колодец).',
      'Выписываем по столбцам: дом 3, сарай 1, колодец 4, гараж 2.'],
     '3142'))

# ---------------------------------------------------------------- 3
A(H('Площади, клетки и упаковки'))
A(P('На планах обычно дана клетка: «сторона клетки равна 1 м» или «0,4 м». Площадь объекта = <b>число клеток × площадь одной клетки</b>. '
    'Для прямоугольника удобнее посчитать клетки по сторонам: $a$ клеток на $b$ клеток.'))
A(F('клетка 1 м → 1 м²', 'клетка 0,4 м → 0,16 м²', 'клетка 2 м → 4 м²'))
A(WHY('Сторона клетки 0,4 м, значит, её площадь $0{,}4*0{,}4=0{,}16$ м², а не 0,4. Дом $10*8$ клеток — это $80*0{,}16=12{,}8$ м².',
      title='Площадь клетки — это квадрат её стороны.'))
A(P('<b>Плитка и упаковки.</b> Сначала площадь в м², потом сколько плиток на 1 м², потом упаковки. Покупают целые упаковки, '
    'поэтому результат округляют <b>вверх</b>, даже если «чуть-чуть не хватает».'))
A(table(['Плитка', 'Площадь одной', 'Штук на 1 м²'],
        [['$50*50$ см', '0,25 м²', '4'], ['$25*25$ см', '0,0625 м²', '16'], ['$20*20$ см', '0,04 м²', '25']]))
A(EX('Дорожку $1*6$ м выкладывают плиткой $25*25$ см, в упаковке 20 плиток. Сколько упаковок купить?',
     ['Площадь дорожки $6$ м², на 1 м² уходит 16 плиток: $6*16=96$ плиток.',
      '$96:20=4{,}8$ — четырёх упаковок не хватит, берём 5.'],
     '5'))

# ---------------------------------------------------------------- 4
A(H('Проценты'))
A(P('Самый частый вопрос: «на сколько процентов $A$ больше (меньше) $B$». Делить разность надо на то, <b>с чем сравнивают</b> — '
    'на число после слова «чем» (или «по сравнению с»).'))
A(F('на сколько % $A$ больше $B$: $\\frac{A-B}{B}*100%$', 'на сколько % $B$ меньше $A$: $\\frac{A-B}{A}*100%$'))
A(EX('Дом занимает 72 м², баня — 24 м². На сколько процентов площадь дома больше площади бани? А на сколько процентов баня меньше дома?',
     ['Дом больше бани: сравниваем с баней, $\\frac{72-24}{24}*100%=200%$.',
      'Баня меньше дома: сравниваем с домом, $\\frac{72-24}{72}*100%≈66{,}7%$. Ответы разные — это нормально.'],
     '200; ≈66,7'))
A(P('<b>Скидки.</b> Цена после скидки $p$% — это $(100-p)$% старой цены. Чтобы найти старую цену, делим: '
    '$24~800$ руб. после скидки 20% → $24~800:0{,}8=31~000$ руб.'))
A(ERR('«Было 31 000, скидка 20% — значит, теперь 24 800. Значит, до скидки было $24~800+20%$ от 24 800» — неверно: 20% считаются от <b>старой</b> цены, а не от новой.',
      title='Не путайте'))

# ---------------------------------------------------------------- 5
A(H('Геометрия в сюжетах'))
A(ROW(
    P('<b>Дороги и маршруты.</b> Если две дороги пересекаются под прямым углом, прямая дорога между ними — гипотенуза: '
      '$\\sqrt{24^2+32^2}=40$ км. Время в пути: $t=\\frac{S}{v}$; чтобы получить минуты, умножьте часы на 60.')
    + EX('По шоссе 60 км/ч, по грунтовке 50 км/ч. Сколько минут занимает каждый маршрут из Сосновки в Заречную?',
         ['По шоссе $9+24+32=65$ км: $\\frac{65}{60}$ ч $=65$ мин.',
          'Через Липки: 9 км по шоссе — 9 мин, 40 км по грунтовке — $\\frac{40}{50}*60=48$ мин; всего 57 мин.'],
         '65 и 57 минут'),
    roads()))
A(ROW(
    P('<b>Окружность.</b> В теплицах и арках встречается полуокружность. Её длина $πr$ — так по длине дуги находят радиус: '
      '$πr=6{,}28$, $r=2$ м (при $π=3{,}14$). Высота входа $EF$ — катет прямоугольного треугольника $OEF$, где '
      'гипотенуза $OF=r$: при $AE=0{,}8$ м $OE=1{,}2$ м и $EF=\\sqrt{2^2-1{,}2^2}=1{,}6$ м.'),
    greenhouse()))
A(ROW(
    P('<b>Шины.</b> Маркировка 205/55&nbsp;R16: ширина 205 мм, высота боковины $H$ — 55% ширины, диаметр диска 16 дюймов '
      '(1 дюйм = 25,4 мм). Диаметр колеса = диаметр диска + <b>две</b> боковины:')
    + F('$H=205*0{,}55=112{,}75$ мм', '$D=16*25{,}4+2*112{,}75=631{,}9$ мм'),
    tire()))
A(ERR('Боковина у колеса сверху и снизу — прибавляйте её дважды.',
      'Длину дуги $πr$ не путайте с длиной окружности $2πr$: дуга теплицы — <b>половина</b> окружности.',
      'Минуты: $0{,}4$ ч — это 24 мин, а не 40.', title='Не путайте'))

# ---------------------------------------------------------------- 6
A(H('Тарифы и выгодный выбор'))
A(P('Вопросы «сколько заплатит», «какой вариант дешевле», «через сколько месяцев окупится». Всегда одна схема: '
    'посчитать <b>полную стоимость каждого варианта</b> за один и тот же срок и сравнить.'))
A(F('стоимость = подключение + плата × срок', 'окупится через = $\\frac{доплата}{экономия за месяц}$, округлить вверх'))
A(EX('Двухтарифный счётчик стоит на 5000 руб. дороже, зато экономит 320 руб. в месяц. Через сколько месяцев он окупится?',
     ['$5000:320=15{,}625$.', 'За 15 месяцев сэкономится только 4800 руб. — меньше 5000. Значит, окупится на 16-й месяц.'],
     '16'))
A(WHY('Если вопрос «через сколько месяцев окупится» или «сколько упаковок купить», дробный ответ округляют вверх. '
      'Если «сколько полных … получится» — вниз. Решайте по смыслу.', title='Вверх или вниз?'))

# ---------------------------------------------------------------- 7
A(H('Форматы бумаги'))
A(ROW(
    P('Лист А0 имеет площадь 1 м². Лист А1 — половина А0, А2 — половина А1 и так далее: каждый следующий формат получается '
      'разрезанием предыдущего пополам поперёк длинной стороны. Отношение сторон у всех форматов одно и то же, примерно 1,41.')
    + UL('Из А0 получается 2 листа А1, 4 листа А2, 8 листов А3, $2^4=16$ листов А4.',
         'Площадь А4: $\\frac{1}{16}$ м² $=625$ см². По размерам $21*29{,}7=623{,}7$ см² — почти то же (размеры округлены до миллиметров).',
         'Чтобы найти, во сколько раз один формат больше другого по площади, возведите 2 в степень разности номеров: А2 больше А5 в $2^3=8$ раз.'),
    paper()))

# ---------------------------------------------------------------- 8
A(H('Алгоритм и ошибки'))
A(ALG('Порядок работы с блоком',
      'Прочитайте весь текст до конца, а не только первый вопрос: данные для задания 5 часто стоят в начале текста.',
      'Задание 1 решайте первым и подпишите объекты прямо на плане — дальше вы будете ими пользоваться.',
      'Выпишите данные с единицами: км, м, см, м², руб., %. Перед вычислением переведите всё в одни единицы.',
      'Считайте по шагам и записывайте промежуточные результаты — так проще найти ошибку.',
      'Посмотрите, в каких единицах просят ответ, и решите, нужно ли округлять (и в какую сторону).',
      'Проверьте ответ на здравый смысл: дом не бывает площадью 4000 м², а дорога в соседнее село — 0,3 км.'))
A(ERR('В задании 1 цифры записывают в порядке номеров на плане, а не в порядке столбцов таблицы.',
      'Площадь клетки берут равной её стороне (0,4 вместо 0,16).',
      'В процентах делят не на ту величину — на «что», а не на «с чем сравнивают».',
      'Количество упаковок, рулонов, месяцев округляют вниз — получается, что материала не хватит.',
      'Забывают перевести: см ↔ м, минуты ↔ часы, дюймы ↔ мм.',
      'Отвечают не на тот вопрос: нашли стоимость, а спрашивали разницу; нашли площадь, а спрашивали периметр.',
      title='Типичные ошибки'))

# ---------------------------------------------------------------- 9 тренировка
A(H('Тренировка'))
A(P('Два сюжета в формате ОГЭ, по 5 заданий. Ответы — на последней странице.'))
A('<div class="story"><span class="kind">Сюжет 1</span><b>Квартира</b>'
  + ROW(P('На плане изображена квартира. Сторона каждой клетки на плане равна 0,4 м. Вход в квартиру — через прихожую. '
          'Если войти в прихожую, то слева от неё находится кухня, а справа — санузел. Прямо из прихожей ведут две двери: '
          'левая — в гостиную, правая — в спальню.')
        + P('Пол в прихожей планируется выложить плиткой размером $20*20$ см, плитка продаётся в упаковках по 15 штук.'),
        flat())
  + '</div>')
A('<div class="tasks">')
A(TASK(1, T('Для объектов, указанных в таблице, определите, какими цифрами они обозначены на плане. В ответ запишите последовательность четырёх цифр.')
       + matchtab(['кухня', 'санузел', 'гостиная', 'спальня'])))
A(TASK(2, T('Найдите площадь спальни. Ответ дайте в квадратных метрах.')))
A(TASK(3, T('Сколько упаковок плитки нужно купить, чтобы выложить пол в прихожей?')))
A(TASK(4, T('На сколько процентов площадь гостиной больше площади кухни?')))
A(TASK(5, T('Семья выбирает домашний интернет на год. Условия трёх провайдеров приведены в таблице. '
            'Сколько рублей придётся заплатить за год по самому выгодному тарифу?')
       + table(['Провайдер', 'Подключение', 'Абонентская плата', 'Особые условия'],
               [['А', 'бесплатно', '650 руб./мес.', '—'],
                ['Б', '1500 руб.', '520 руб./мес.', '—'],
                ['В', '3000 руб.', '590 руб./мес.', 'первые 3 месяца без абонентской платы']])))
A('</div>')

sizes = [['15', '195/65, 205/60'], ['16', '205/55, 215/55'], ['17', '215/50, 225/45']]
A('<div class="story pb"><span class="kind">Сюжет 2</span><b>Шины</b>'
  + P('Маркировка шины 205/55&nbsp;R16 означает: ширина шины 205 мм, высота боковины составляет 55% ширины, '
      'диаметр диска 16 дюймов (1 дюйм = 25,4 мм). Диаметр колеса складывается из диаметра диска и удвоенной высоты боковины.')
  + P('Завод установил на автомобиль шины 205/55&nbsp;R16. Допустимые размеры шин указаны в таблице.')
  + table(['Диаметр диска, дюймы', 'Допустимые шины'], sizes)
  + '</div>')
A('<div class="tasks">')
A(TASK(1, T('Какой наименьшей ширины шины можно устанавливать на диски диаметром 17 дюймов? Ответ дайте в миллиметрах.'), BLUE))
A(TASK(2, T('Найдите высоту боковины шины, установленной на заводе. Ответ дайте в миллиметрах.'), BLUE))
A(TASK(3, T('Найдите диаметр колеса с шиной, установленной на заводе. Ответ дайте в миллиметрах.'), BLUE))
A(TASK(4, T('На сколько миллиметров увеличится диаметр колеса, если заменить заводские шины на шины 215/50&nbsp;R17?'), BLUE))
A(TASK(5, T('На сколько процентов увеличится путь, который автомобиль проезжает за один оборот колеса, '
            'если заменить заводские шины на шины 215/50&nbsp;R17? Результат округлите до десятых.'), BLUE))
A('</div>')

# ---------------------------------------------------------------- ответы
A('<h2 style="margin-top:22px"><span class="num" style="background:' + GREEN + '">✓</span>Ответы</h2>')
A(table(['Сюжет', '1', '2', '3', '4', '5'],
        [['Квартира', '2351', '16', '13', '75', '7740'],
         ['Шины', '215', '112,75', '631,9', '14,9', '2,4']], cls='anst'))
A(NOTE('Квартира, задание 5: А — $12*650=7800$, Б — $1500+12*520=7740$, В — $3000+9*590=8310$ руб. '
       'Шины, задание 5: $\\frac{646{,}8}{631{,}9}≈1{,}0236$, то есть примерно на 2,4%.'))

BODY = ''.join(S)


def render(out_pdf):
    import pathlib
    from playwright.sync_api import sync_playwright
    html_ = (f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><title>ОГЭ №1–5. Практические задачи</title>'
             f'<style>{CSS}{EXTRA}</style></head><body>{BODY}</body></html>')
    hp = pathlib.Path(out_pdf).with_suffix('.html')
    hp.write_text(html_, encoding='utf-8')
    link = ('<span style="color:#d9622b;font-weight:700">Канал в Telegram: '
            '<a style="color:#d9622b;text-decoration:none" href="https://t.me/oge_ege_konspekty">t.me/oge_ege_konspekty</a></span>')
    head = f'<div style="width:100%;font-family:Inter;font-size:8.5px;text-align:center;padding-top:4mm">{link}</div>'
    foot = ('<div style="width:100%;font-family:Inter;font-size:7px;color:#1d2540;padding:0 14mm;display:flex;'
            'justify-content:space-between;align-items:center"><span>ОГЭ · Задания 1–5 · Практические задачи</span>'
            f'<span style="font-size:8.5px">{link}</span>'
            '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = b.new_page()
        pg.goto('file://' + str(hp.resolve()))
        pg.wait_for_timeout(300)
        pg.pdf(path=out_pdf, format='A4', print_background=True, display_header_footer=True,
               header_template=head, footer_template=foot,
               margin={'top': '15mm', 'bottom': '14mm', 'left': '14mm', 'right': '14mm'})
        b.close()


if __name__ == '__main__':
    render(OUT)
    print('готово:', OUT)
