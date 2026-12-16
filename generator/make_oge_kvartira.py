#!/usr/bin/env python3
"""ОГЭ №1–5, сюжет «Квартира»: все типы вопросов по отдельности. HTML -> PDF (Chrome).

python3 make_oge_kvartira.py [out.pdf]
План и ответы проверяет check_oge_kvartira.py (план — оттуда).
Оформление — как у «Листов бумаги» и «Участка»: крупный шрифт, тип на странице.
"""
import sys
import make_oge_listy as L
from konspekt_lib import T, CSS, ORANGE, BLUE, GREEN, PURPLE, INK
import check_oge_kvartira as P

OUT = sys.argv[1] if len(sys.argv) > 1 else 'oge-01-05-kvartira.pdf'
L.TYPE_NO[0] = 0
TYPE, svg = L.TYPE, L.svg
WALL = '#5b1f1f'


# ============================================================ план квартиры
def plan(c=17, legend=True):
    W, H = 32, 17
    pad = 8
    X = lambda u: pad + u * c
    Y = lambda v: pad + (H - v) * c
    o = []
    # сетка
    for i in range(-1, W + 2):
        o.append(f'<line x1="{X(i)}" y1="{Y(-1)}" x2="{X(i)}" y2="{Y(H+1)}" stroke="#d3d6e0" stroke-width="0.6"/>')
    for j in range(-1, H + 2):
        o.append(f'<line x1="{X(-1)}" y1="{Y(j)}" x2="{X(W+1)}" y2="{Y(j)}" stroke="#d3d6e0" stroke-width="0.6"/>')
    # стены: единичные отрезки по краям комнат
    units = set()
    for (x0, y0, x1, y1), _ in P.ROOMS.values():
        for x in range(x0, x1):
            units.add(('h', x, y0)); units.add(('h', x, y1))
        for y in range(y0, y1):
            units.add(('v', x0, y)); units.add(('v', x1, y))
    gaps = [d[:4] for d in P.DOORS] + list(P.WINDOWS.values())
    for (a, b, cc, d) in gaps:
        if b == d:
            for x in range(a, cc):
                units.discard(('h', x, b))
        else:
            for y in range(b, d):
                units.discard(('v', a, y))
    for k, u, v in units:
        if k == 'h':
            o.append(f'<line x1="{X(u)}" y1="{Y(v)}" x2="{X(u+1)}" y2="{Y(v)}" stroke="{WALL}" stroke-width="2" stroke-linecap="square"/>')
        else:
            o.append(f'<line x1="{X(u)}" y1="{Y(v)}" x2="{X(u)}" y2="{Y(v+1)}" stroke="{WALL}" stroke-width="2" stroke-linecap="square"/>')
    # окна: две тонкие линии
    for (a, b, cc, d) in P.WINDOWS.values():
        if b == d:
            o.append(f'<line x1="{X(a)}" y1="{Y(b)-2}" x2="{X(cc)}" y2="{Y(b)-2}" stroke="{WALL}" stroke-width="1"/>'
                     f'<line x1="{X(a)}" y1="{Y(b)+2}" x2="{X(cc)}" y2="{Y(b)+2}" stroke="{WALL}" stroke-width="1"/>'
                     f'<line x1="{X(a)}" y1="{Y(b)-3}" x2="{X(a)}" y2="{Y(b)+3}" stroke="{WALL}" stroke-width="1.6"/>'
                     f'<line x1="{X(cc)}" y1="{Y(b)-3}" x2="{X(cc)}" y2="{Y(b)+3}" stroke="{WALL}" stroke-width="1.6"/>')
        else:
            o.append(f'<line x1="{X(a)-2}" y1="{Y(b)}" x2="{X(a)-2}" y2="{Y(d)}" stroke="{WALL}" stroke-width="1"/>'
                     f'<line x1="{X(a)+2}" y1="{Y(b)}" x2="{X(a)+2}" y2="{Y(d)}" stroke="{WALL}" stroke-width="1"/>'
                     f'<line x1="{X(a)-3}" y1="{Y(b)}" x2="{X(a)+3}" y2="{Y(b)}" stroke="{WALL}" stroke-width="1.6"/>'
                     f'<line x1="{X(a)-3}" y1="{Y(d)}" x2="{X(a)+3}" y2="{Y(d)}" stroke="{WALL}" stroke-width="1.6"/>')
    # двери: полотно под углом от петли
    import math
    for (a, b, cc, d, kind) in P.DOORS:
        if b == d:  # горизонтальная стена
            L_ = (cc - a) * c
            ang = math.radians(-35)
            x2 = X(a) + L_ * math.cos(ang); y2 = Y(b) + L_ * math.sin(ang)
            o.append(f'<line x1="{X(a)}" y1="{Y(b)}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{WALL}" stroke-width="1.6"/>')
        else:
            L_ = (d - b) * c
            ang = math.radians(55)
            x2 = X(a) + L_ * math.cos(ang); y2 = Y(b) - L_ * math.sin(ang)
            o.append(f'<line x1="{X(a)}" y1="{Y(b)}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{WALL}" stroke-width="1.6"/>')
    # вход
    o.append(f'<path d="M{X(15)} {Y(-1.6)} V{Y(-0.3)}" stroke="{ORANGE}" stroke-width="2"/>'
             f'<path d="M{X(15)} {Y(-0.3)} l-4 6 h8 z" fill="{ORANGE}"/>'
             f'<text x="{X(16.6)}" y="{Y(-1.25)}" style="font-size:11px;font-weight:700" fill="{ORANGE}">вход</text>')
    # номера
    pos = {'кухня': (4.5, 9.5), 'лоджия у кухни': (4.5, 15.5), 'гостиная': (15, 11), 'лоджия у спальни': (26.5, 15.5),
           'спальня': (26.5, 9.5), 'кладовая': (29, 2), 'коридор': (20.5, 2), 'санузел': (2.5, 2)}
    r = c * 0.78
    for n, (u, v) in pos.items():
        k = P.ROOMS[n][1]
        o.append(f'<circle cx="{X(u):.1f}" cy="{Y(v):.1f}" r="{r:.1f}" fill="#fff" stroke="{WALL}" stroke-width="1.4"/>'
                 f'<text x="{X(u):.1f}" y="{Y(v)+r*0.4:.1f}" style="font-size:{r*1.1:.1f}px;font-weight:800;text-anchor:middle" fill="{WALL}">{k}</text>')
    w_total = X(W + 1) + 4
    if legend:
        lx = X(W + 1) + 18
        y = Y(H) + 6
        o.append(f'<line x1="{lx}" y1="{y+10}" x2="{lx+12}" y2="{y+10}" stroke="{WALL}" stroke-width="2"/>'
                 f'<line x1="{lx+12}" y1="{y+10}" x2="{lx+12+2*c*0.82:.1f}" y2="{y+10-2*c*0.57:.1f}" stroke="{WALL}" stroke-width="1.6"/>'
                 f'<line x1="{lx+12+2*c}" y1="{y+10}" x2="{lx+24+2*c}" y2="{y+10}" stroke="{WALL}" stroke-width="2"/>'
                 f'<text x="{lx}" y="{y+28}" style="font-size:10.5px;font-weight:700" fill="{WALL}">дверь</text>')
        y += 50
        o.append(f'<line x1="{lx}" y1="{y}" x2="{lx+12}" y2="{y}" stroke="{WALL}" stroke-width="2"/>'
                 f'<line x1="{lx+12}" y1="{y-2}" x2="{lx+12+2*c}" y2="{y-2}" stroke="{WALL}" stroke-width="1"/>'
                 f'<line x1="{lx+12}" y1="{y+2}" x2="{lx+12+2*c}" y2="{y+2}" stroke="{WALL}" stroke-width="1"/>'
                 f'<line x1="{lx+12+2*c}" y1="{y}" x2="{lx+24+2*c}" y2="{y}" stroke="{WALL}" stroke-width="2"/>'
                 f'<text x="{lx}" y="{y+18}" style="font-size:10.5px;font-weight:700" fill="{WALL}">окно</text>')
        y += 40
        o.append(f'<line x1="{lx}" y1="{y}" x2="{lx+c}" y2="{y}" stroke="{WALL}" stroke-width="1.6"/>'
                 f'<line x1="{lx}" y1="{y-4}" x2="{lx}" y2="{y+4}" stroke="{WALL}" stroke-width="1.6"/>'
                 f'<line x1="{lx+c}" y1="{y-4}" x2="{lx+c}" y2="{y+4}" stroke="{WALL}" stroke-width="1.6"/>'
                 f'<text x="{lx+c+6}" y="{y+4}" style="font-size:10.5px;font-weight:700" fill="{WALL}">0,4 м</text>')
        w_total = lx + 24 + 2 * c + 10
    return svg(w_total, Y(-2) + 4, ''.join(o))


# ============================================================ таблицы
def wm_tab():
    money = lambda v: f'{v:,}'.replace(',', '\u2009')
    rows = ''
    for m, (kg, load, price, conn, dlv, (h, w, d)) in P.WM.items():
        rows += (f'<tr><td><b>{m}</b></td><td>{str(kg).replace(".", ",")}</td><td>{load}</td>'
                 f'<td>{money(price)}</td><td>{money(conn)}</td><td>{"бесплатно" if dlv == 0 else dlv}</td>'
                 f'<td>{h}×{w}×{d}</td></tr>')
    return ('<table class="gv sm ht wm"><tr><th>Модель</th><th>Вместимость,<br>кг</th><th>Загрузка</th><th>Цена,<br>руб.</th>'
            '<th>Подключение,<br>руб.</th><th>Доставка, %<br>от цены</th><th>В × Ш × Г,<br>см</th></tr>' + rows + '</table>')


def net_tab(plans):
    rows = ''
    for name, fee, lim, extra in plans:
        if lim is None:
            rows += f'<tr><td>«{name}»</td><td>{fee} руб. за неограниченный трафик</td><td>—</td></tr>'
        else:
            rows += (f'<tr><td>План «{name}»</td><td>{fee} руб. за {lim} Мб в месяц</td>'
                     f'<td>{str(extra).replace(".", ",")} руб. за 1 Мб сверх {lim} Мб</td></tr>')
    return ('<table class="gv sm ht"><tr><th>Тарифный план</th><th>Абонентская плата</th><th>Плата за трафик</th></tr>'
            + rows + '</table>')


EXTRA2 = '''
.ht{font-size:9.2pt;width:100%}.ht td{padding:4px 8px;white-space:nowrap}.ht th{padding:5px 6px;white-space:nowrap;line-height:1.35}
.wm td{padding:3px 8px}
.storybox{background:#f6f5f0;border-radius:12px;padding:12px 16px;margin:0 0 14px;font-size:10.2pt;line-height:1.6}
.planwrap{text-align:center;margin:6px 0 10px}
.ctab{width:auto;margin:6px 0 4px}.ctab td,.ctab th{padding:4px 14px;text-align:center;border:1px solid #d9dbe5}.ctab th{background:#f6f5f0}
'''

S = []
A = S.append
SM = lambda: f'<div class="planwrap">{plan(13.5)}</div>'
obj = lambda lst: L.matchtab(lst).replace('Форматы', 'Объекты').replace('Номера листов', 'Цифры')

# ---------------------------------------------------------------- стр. 1
A('<div class="eyebrow">ОГЭ · Задания 1–5 · Сюжет «Квартира» · 9 класс</div>')
A('<h1>Квартира</h1>')
A(f'<p class="lead">{T("Дан план двухкомнатной квартиры на клетчатой бумаге: стены, двери и окна. В сюжете 7 типов вопросов — каждый ниже на отдельной странице. Задачи 1–5 решаются по плану, 6–7 — по таблицам.")}</p>')
A('<div class="storybox">' + T(
    'На плане изображена двухкомнатная квартира, <b>сторона клетки — 0,4 м</b>. Вход в квартиру — в коридор. '
    'Если войти, то в левом конце коридора находится санузел, а в правом — кладовая. '
    'Самая большая комната — гостиная, из неё можно пройти на кухню. На кухню можно попасть и из коридора. '
    'Из кухни и из спальни есть выход на застеклённые лоджии.') + '</div>')
A(f'<div class="planwrap">{plan(17)}</div>')
A('<div class="facts">'
  f'<div class="fact"><div class="n" style="color:{ORANGE}">1</div>{T("Клетка 0,4 м — её площадь <b>0,16 м²</b>, а не 0,4. Удобнее: стороны в метрах, потом перемножить.")}</div>'
  f'<div class="fact"><div class="n" style="color:{BLUE}">2</div>{T("Какая комната где — решают <b>двери</b>: смотрите, откуда в комнату можно попасть.")}</div>'
  f'<div class="fact"><div class="n" style="color:{GREEN}">3</div>{T("Клетка 40×40 см: в неё помещается 1 плитка 40×40 или 20×80, 2 плитки 20×40, 4 плитки 20×20.")}</div>'
  f'<div class="fact"><div class="n" style="color:{PURPLE}">4</div>{T("В таблицах техники и тарифов сначала <b>отбросьте неподходящее</b>, потом считайте полную цену.")}</div>'
  '</div>')

# ---------------------------------------------------------------- типы
A(TYPE('Какая комната какой цифрой',
       'Для объектов, указанных в таблице, определите, какими цифрами они обозначены на плане.',
       T('<p>Начните со входа: от него — коридор. Дальше идите по дверям: «из гостиной можно пройти на кухню» — значит, между ними есть дверь.</p>'
         '<p>Самая большая комната — считайте клетки, если не видно на глаз.</p>'),
       'Объекты: кухня, спальня, санузел, кладовая.' + obj(['кухня', 'спальня', 'санузел', 'кладовая']),
       ['Вход внизу, он ведёт в коридор — 7. В левом конце коридора санузел — 8, в правом кладовая — 6.',
        'Самая большая комната — 3, гостиная. Дверь из неё ведёт в комнату 1 — это кухня.',
        'Оставшаяся комната с лоджией — 5, спальня. Лоджии — 2 и 4.',
        'По столбцам: кухня 1, спальня 5, санузел 8, кладовая 6.'],
       '1586',
       ['Объекты: гостиная, коридор, кладовая, кухня.', 'Объекты: санузел, спальня, гостиная, коридор.'],
       after=SM()))

A(TYPE('Ширина окна',
       'Найдите ширину окна в гостиной. Ответ дайте в сантиметрах.',
       T('<p>Окно на плане — двойная линия в стене. Посчитайте, сколько клеток она занимает:</p>'
         '<div class="big">ширина = число клеток × 40 см</div>'
         '<p>Ответ просят в <b>сантиметрах</b> — не переводите в метры.</p>'),
       'Найдите ширину окна в гостиной.',
       ['Окно гостиной — в верхней стене, оно занимает 5 клеток.', '$5*40=200$ см.'],
       '200',
       ['Найдите ширину окна между кухней и лоджией.', 'Найдите ширину окна в спальне (в правой стене).'],
       after=SM()))

A(TYPE('Площадь комнаты',
       'Найдите площадь кухни. Ответ дайте в квадратных метрах.',
       T('<p>Переведите стороны в метры и перемножьте:</p>'
         '<div class="big">площадь = (клетки × 0,4) × (клетки × 0,4)</div>'
         '<p>Или: число клеток × 0,16 м². Ответ часто получается дробным — это нормально.</p>'),
       'Найдите площадь кухни.',
       ['Кухня — прямоугольник 9 × 10 клеток.', 'Стороны: $9*0{,}4=3{,}6$ м и $10*0{,}4=4$ м.', '$3{,}6*4=14{,}4$ м².'],
       '14,4',
       ['Найдите площадь коридора.', 'Найдите площадь большей лоджии.', 'Найдите площадь санузла.'],
       after=SM()))

A(TYPE('Проценты',
       'На сколько процентов площадь гостиной больше площади кладовой?',
       T('<p>Делим разность на то, <b>с чем сравнивают</b>. Хитрость: проценты можно считать <b>прямо в клетках</b> — масштаб 0,16 сократится.</p>'
         '<div class="big">$\\frac{A-B}{B}*100%$ — для «больше» · $\\frac{A-B}{A}*100%$ — для «меньше»</div>'),
       'На сколько процентов площадь гостиной больше площади кладовой?',
       ['Гостиная $12*10=120$ клеток, кладовая $6*4=24$ клетки.', '$\\frac{120-24}{24}*100%=400%$.'],
       '400',
       ['На сколько процентов площадь кладовой больше площади санузла?',
        'На сколько процентов площадь лоджии, примыкающей к кухне, меньше площади кухни?',
        'На сколько процентов площадь коридора больше площади кладовой?'],
       after=SM()))

A(TYPE('Плитка и паркет',
       'Паркетная доска размером 20 см на 40 см продаётся в упаковках по 8 штук. Сколько упаковок понадобилось, чтобы выложить пол в спальне?',
       T('<p>Клетка 40×40 см. Узнайте, сколько штук ложится в одну клетку, и умножьте на число клеток:</p>'
         '<table class="ctab"><tr><th>Размер</th><th>40×40</th><th>20×80</th><th>20×40</th><th>20×20</th></tr>'
         '<tr><td>штук на клетку</td><td>1</td><td>1</td><td>2</td><td>4</td></tr></table>'
         '<p>Упаковки — делим и округляем <b>вверх</b>.</p>'),
       'Паркет 20×40 см, в упаковке 8 штук. Сколько упаковок на спальню?',
       ['Спальня — $11*10=110$ клеток.', 'В клетку ложатся 2 доски 20×40: $110*2=220$ досок.', '$220:8=27{,}5$ — нужно 28 упаковок.'],
       '28',
       ['Плитка 40×40 см, в упаковке 12 штук. Сколько упаковок нужно на пол кухни?',
        'Паркет 20×80 см, в упаковке 14 штук. Сколько упаковок нужно на пол гостиной?',
        'Плитка 20×40 см, в упаковке 8 штук. Сколько упаковок нужно на пол обеих лоджий?'],
       after=SM()))

A(TYPE('Выбор техники по таблице',
       'Планируется купить стиральную машину с фронтальной загрузкой вместимостью не менее 6 кг. Сколько рублей будет стоить наиболее дешёвый подходящий вариант вместе с подключением и доставкой?',
       T('<p>Сначала вычеркните модели, которые не подходят по условию. Для остальных посчитайте полную цену:</p>'
         '<div class="big">цена + подключение + доставка (% от цены)</div>'
         '<p>Самая дешёвая машина не всегда дешевле всех с доставкой — считайте каждую.</p>'),
       'Фронтальная загрузка, не менее 6 кг.' + wm_tab(),
       ['Подходят: А, В, Е, Ж (Г — только 5 кг).',
        'А: $26~000+2000=28~000$; В: $23~000+3500+2300=28~800$.',
        'Е: $31~000+1000=32~000$; Ж: $22~500+4000+3375=29~875$.',
        'Дешевле всего А.'],
       '28000',
       ['По той же таблице: вертикальная загрузка, не менее 6 кг.',
        'По той же таблице: фронтальная загрузка, глубина не больше 42 см.']))

A(TYPE('Интернет-тариф',
       'Предполагается, что трафик составит 850 Мб в месяц, и исходя из этого выбирается наиболее дешёвый тариф. Сколько рублей нужно будет заплатить за месяц?',
       T('<p>Посчитайте стоимость месяца на каждом тарифе при данном трафике и выберите наименьшую:</p>'
         '<div class="big">абонплата + (трафик − лимит) × цена 1 Мб</div>'
         '<p>Если трафик не больше лимита — платите только абонплату.</p>'),
       'Трафик 850 Мб в месяц.' + net_tab([('500', 450, 500, 2), ('1000', 780, 1000, 1.5), ('Безлимитный', 900, None, None)]),
       ['«500»: $450+350*2=1150$ руб.', '«1000»: 850 Мб меньше лимита — 780 руб.', '«Безлимитный»: 900 руб.', 'Дешевле всего «1000».'],
       '780',
       ['Трафик 650 Мб.' + net_tab([('600', 520, 600, 2), ('800', 700, 800, 1.5), ('Безлимитный', 820, None, None)]),
        'Трафик 1100 Мб.' + net_tab([('700', 600, 700, 2), ('1000', 850, 1000, 1.5), ('Безлимитный', 980, None, None)])]))

# ---------------------------------------------------------------- полный набор
A('<section class="type"><div class="tag" style="color:#d9622b">Как на экзамене</div><h2>Полный набор: 5 заданий</h2>')
A(f'<p>{T("План и описание квартиры — на первой странице.")}</p>')
A(f'<div class="planwrap">{plan(13.5)}</div>')
fin = [
    'Для объектов, указанных в таблице, определите, какими цифрами они обозначены на плане. В ответ запишите последовательность четырёх цифр.'
    + obj(['спальня', 'кладовая', 'гостиная', 'санузел']),
    'Найдите площадь спальни. Ответ дайте в квадратных метрах.',
    'На сколько процентов площадь лоджии, примыкающей к спальне, меньше площади спальни?',
    'Паркетная доска размером 20 см на 80 см продаётся в упаковках по 12 штук. Сколько упаковок понадобилось, чтобы выложить пол в коридоре?',
    'Предполагается, что трафик составит 750 Мб в месяц, и исходя из этого выбирается наиболее дешёвый тариф. Сколько рублей нужно будет заплатить за месяц?'
    + net_tab([('600', 500, 600, 2), ('1000', 760, 1000, 1.5), ('Безлимитный', 850, None, None)])]
A('<div class="final">' + ''.join(
    f'<div class="t"><span class="tn" style="background:#d9622b">{i+1}</span><div class="tq">{T(q)}</div></div>'
    for i, q in enumerate(fin)) + '</div></section>')

# ---------------------------------------------------------------- ответы
A('<section class="type"><div class="tag" style="color:#1f9d6b">Проверка</div><h2>Ответы</h2>')
A('<table class="anst"><tr><th>Тип</th><th>1</th><th>2</th><th>3</th></tr>'
  '<tr><td>1. Какая комната какой цифрой</td><td>3761</td><td>8537</td><td>—</td></tr>'
  '<tr><td>2. Ширина окна</td><td>120</td><td>160</td><td>—</td></tr>'
  '<tr><td>3. Площадь</td><td>13,44</td><td>5,28</td><td>3,2</td></tr>'
  '<tr><td>4. Проценты</td><td>20</td><td>70</td><td>250</td></tr>'
  '<tr><td>5. Плитка и паркет</td><td>8</td><td>9</td><td>15</td></tr>'
  '<tr><td>6. Выбор техники</td><td>28870</td><td>23000</td><td>—</td></tr>'
  '<tr><td>7. Интернет-тариф</td><td>620</td><td>980</td><td>—</td></tr></table>')
A('<p style="margin-top:18px"><b>Полный набор:</b></p>')
A('<table class="anst"><tr><th>Задание</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr>'
  '<tr><td>Ответ</td><td>5638</td><td>17,6</td><td>70</td><td>7</td><td>760</td></tr></table>')
A(f'<p class="note2">{T("Тип 6, задача 1: подходят Б и Д; Б — $29~500+1500+2950=33~950$, Д — $25~400+2200+1270=28~870$. "
                       "Тип 6, задача 2: подходят В, Г, Ж; Г — $21~000+2000=23~000$. "
                       "Набор, задание 5: «600» — $500+150*2=800$, «1000» — 760, безлимит — 850.")}</p></section>')

BODY = ''.join(S).replace('<span class="sq">√<span>', L.RAD)


def render(out_pdf):
    import pathlib
    from playwright.sync_api import sync_playwright
    html_ = (f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><title>ОГЭ №1–5. Квартира</title>'
             f'<style>{CSS}{L.EXTRA}{EXTRA2}</style></head><body>{BODY}</body></html>')
    hp = pathlib.Path(out_pdf).with_suffix('.html')
    hp.write_text(html_, encoding='utf-8')
    link = ('<span style="color:#d9622b;font-weight:700">Канал в Telegram: '
            '<a style="color:#d9622b;text-decoration:none" href="https://t.me/oge_ege_konspekty">t.me/oge_ege_konspekty</a></span>')
    head = f'<div style="width:100%;font-family:Inter;font-size:9px;text-align:center;padding-top:5mm">{link}</div>'
    foot = ('<div style="width:100%;font-family:Inter;font-size:7.5px;color:#1d2540;padding:0 16mm;display:flex;'
            'justify-content:space-between;align-items:center"><span>ОГЭ · Задания 1–5 · Квартира</span>'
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
