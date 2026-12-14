#!/usr/bin/env python3
"""ОГЭ №1–5, сюжет «Листы бумаги»: все типы вопросов по отдельности. HTML -> PDF (Chrome).

python3 make_oge_listy.py [out.pdf]
Ответы проверяет check_oge_listy.py.
Вёрстка просторная: крупный шрифт, каждый тип — с новой страницы.
"""
import sys
from konspekt_lib import T, CSS, ORANGE, BLUE, GREEN, PURPLE, INK

OUT = sys.argv[1] if len(sys.argv) > 1 else 'oge-01-05-listy.pdf'
SIZES = {0: (1189, 841), 1: (841, 594), 2: (594, 420), 3: (420, 297), 4: (297, 210),
         5: (210, 148), 6: (148, 105), 7: (105, 74)}
COLS = [ORANGE, BLUE, GREEN, PURPLE]


# ============================================================ рисунки
def svg(w, h, body, cls=''):
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'


def a0_cut(W=300):
    """Лист А0, последовательно разрезанный до А6."""
    k = W / 1189
    Hh = 841 * k
    o = [f'<rect x="1" y="1" width="{W}" height="{Hh:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>']
    x, y, w, h = 1, 1, W, Hh
    fills = ['#fdf3ea', '#edf2fd', '#eaf6f0', '#f3edfb', '#fdf3ea', '#edf2fd']
    for n in range(1, 7):
        if w >= h:
            w /= 2
            rx, ry, rw, rh = x + w, y, w, h
        else:
            h /= 2
            rx, ry, rw, rh = x, y + h, w, h
        o.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" fill="{fills[n-1]}" stroke="{INK}" stroke-width="1.3"/>')
        fs = max(9, 17 - 2 * n)
        o.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2+fs/3:.1f}" style="font-size:{fs}px;font-weight:700;text-anchor:middle" fill="{INK}">А{n}</text>')
    o.append(f'<text x="{x+w/2:.1f}" y="{y+h/2+3:.1f}" style="font-size:7.5px;font-weight:700;text-anchor:middle" fill="{INK}">А6</text>')
    return svg(W + 2, Hh + 2, ''.join(o))


def halves():
    """Лист А3 и два листа А4: длина и ширина меняются местами."""
    k = 0.42
    L, Wd = 420 * k, 297 * k
    x0, y0 = 30, 18
    o = [f'<rect x="{x0}" y="{y0}" width="{L:.1f}" height="{Wd:.1f}" fill="#edf2fd" stroke="{INK}" stroke-width="2"/>',
         f'<line x1="{x0+L/2:.1f}" y1="{y0-6}" x2="{x0+L/2:.1f}" y2="{y0+Wd+6:.1f}" stroke="{ORANGE}" stroke-width="2" stroke-dasharray="6 4"/>',
         f'<text x="{x0+L/4:.1f}" y="{y0+Wd/2+6:.1f}" style="font-size:16px;font-weight:700;text-anchor:middle" fill="{INK}">А4</text>',
         f'<text x="{x0+3*L/4:.1f}" y="{y0+Wd/2+6:.1f}" style="font-size:16px;font-weight:700;text-anchor:middle" fill="{INK}">А4</text>',
         f'<text x="{x0+L/2:.1f}" y="{y0-9}" style="font-size:11px;font-weight:700;text-anchor:middle" fill="{BLUE}">длина А3 = 420 мм</text>',
         f'<text x="{x0-8}" y="{y0+Wd/2:.1f}" style="font-size:11px;font-weight:700;text-anchor:middle" fill="{BLUE}" transform="rotate(-90 {x0-8} {y0+Wd/2:.1f})">ширина А3 = 297</text>',
         f'<text x="{x0+L/4:.1f}" y="{y0+Wd+17:.1f}" style="font-size:10.5px;font-weight:600;text-anchor:middle" fill="{ORANGE}">ширина А4 = 420 : 2 = 210</text>',
         f'<text x="{x0+L+10:.1f}" y="{y0+Wd/2+4:.1f}" style="font-size:10.5px;font-weight:600" fill="{ORANGE}">длина А4 = 297</text>']
    return svg(x0 + L + 100, y0 + Wd + 24, ''.join(o))


def rad(x, y, num, fs, col, weight=700, prefix='', suffix=''):
    """Знак корня с чертой над подкоренным числом. x — левый край, y — базовая линия."""
    pw = len(prefix) * fs * 0.62
    x1 = x + pw
    w = len(num) * fs * 0.62 + fs * 0.15
    top = y - fs * 0.92
    path = (f'M{x1:.1f} {y-fs*0.38:.1f} l{fs*0.16:.1f} {-fs*0.07:.1f} l{fs*0.2:.1f} {fs*0.45:.1f} '
            f'l{fs*0.26:.1f} {-(fs*0.45+fs*0.92-fs*0.38-fs*0.07):.1f} h{w+fs*0.05:.1f}')
    o = f'<path d="{path}" fill="none" stroke="{col}" stroke-width="{fs*0.085:.2f}" stroke-linejoin="round"/>'
    if prefix:
        o += f'<text x="{x:.1f}" y="{y:.1f}" style="font-size:{fs}px;font-weight:{weight}" fill="{col}">{prefix}</text>'
    o += f'<text x="{x1+fs*0.66:.1f}" y="{y:.1f}" style="font-size:{fs}px;font-weight:{weight}" fill="{col}">{num}</text>'
    if suffix:
        o += f'<text x="{x1+fs*0.66+w:.1f}" y="{y:.1f}" style="font-size:{fs}px;font-weight:{weight}" fill="{col}">{suffix}</text>'
    return o


def diag():
    """Прямоугольник со сторонами 1 и √2 и диагональю."""
    k = 100
    x0, y0, a, b = 30, 12, 1.4142 * k, 1 * k
    o = [f'<rect x="{x0}" y="{y0}" width="{a:.1f}" height="{b}" fill="#f6f5f0" stroke="{INK}" stroke-width="2"/>',
         f'<line x1="{x0}" y1="{y0+b}" x2="{x0+a:.1f}" y2="{y0}" stroke="{ORANGE}" stroke-width="2.2"/>',
         rad(x0+a/2-42, y0+b+21, '2', 14, INK, suffix=' ≈ 1,41'),
         f'<text x="{x0-9}" y="{y0+b/2+5}" style="font-size:13px;font-weight:700;text-anchor:end" fill="{INK}">1</text>',
         rad(x0+a*0.4, y0+b*0.88, '3', 14, ORANGE, suffix=' ≈ 1,73')]
    return svg(x0 + a + 40, y0 + b + 30, ''.join(o))


def font_scale():
    """Тот же текст на А4 и на А3: всё увеличивается в √2 раз."""
    o = []
    for (x, y, w, h, fmt, fs, pt) in [(8, 46, 84, 119, 'А4', 9, '15 пт'), (128, 8, 119, 168, 'А3', 12.7, '≈ 21 пт')]:
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="1.8"/>')
        for i in range(4):
            yy = y + h * 0.2 + i * fs * 1.6
            o.append(f'<rect x="{x+w*0.14:.1f}" y="{yy:.1f}" width="{w*(0.72 if i < 3 else 0.45):.1f}" height="{fs*0.55:.1f}" rx="2" fill="#c8d4f0"/>')
        o.append(f'<text x="{x+w/2}" y="{y+h-10}" style="font-size:13px;font-weight:800;text-anchor:middle" fill="{INK}">{fmt}</text>')
        o.append(f'<text x="{x+w/2}" y="{y+h+16}" style="font-size:11px;font-weight:700;text-anchor:middle" fill="{ORANGE}">{pt}</text>')
    o.append(f'<path d="M96 100 L122 100" stroke="{BLUE}" stroke-width="2"/><path d="M122 100 l-7 -4 v8 z" fill="{BLUE}"/>')
    o.append(rad(96, 92, '2', 11, BLUE, prefix='×'))
    return svg(256, 196, ''.join(o))


# ============================================================ разметка
def size_table(rows=range(8), hl=()):
    h = '<tr><th>Формат</th><th>Длина, мм</th><th>Ширина, мм</th><th>Площадь</th></tr>'
    b = ''
    area = ['1 м²', '½ м²', '¼ м²', '⅛ м²', '1/16 м²', '1/32 м²', '1/64 м²', '1/128 м²']
    for n in rows:
        L, W = SIZES[n]
        cls = ' class="hl"' if n in hl else ''
        b += f'<tr{cls}><td><b>А{n}</b></td><td>{L}</td><td>{W}</td><td>{area[n]}</td></tr>'
    return f'<table class="sz">{h}{b}</table>'


def given(rows):
    """Таблица из условия: номер листа, длина, ширина."""
    h = '<tr><th>Номер листа</th><th>Длина, мм</th><th>Ширина, мм</th></tr>'
    b = ''.join(f'<tr><td>{i}</td><td>{L}</td><td>{W}</td></tr>' for i, (L, W) in rows)
    return f'<table class="gv">{h}{b}</table>'


def tab(rows, fmt=False):
    """Мини-таблица как в ОГЭ. rows: [(номер или формат, длина, ширина)]."""
    h = '<tr><th>' + ('Формат' if fmt else 'Номер листа') + '</th><th>Длина, мм</th><th>Ширина, мм</th></tr>'
    b = ''.join(f'<tr><td>{a}</td><td>{L}</td><td>{W}</td></tr>' for a, L, W in rows)
    return f'<table class="gv sm">{h}{b}</table>'


def matchtab(fmts):
    c = ''.join(f'<td>{f}</td>' for f in fmts)
    e = ''.join('<td>&nbsp;</td>' for _ in fmts)
    return f'<table class="mt"><tr><td class="h">Форматы</td>{c}</tr><tr><td class="h">Номера листов</td>{e}</tr></table>'


TYPE_NO = [0]


def TYPE(title, ask, idea, ex_q, ex_steps, ex_ans, tries, fig=None, after='', cols=1):
    TYPE_NO[0] += 1
    n = TYPE_NO[0]
    col = COLS[(n - 1) % 4]
    o = [f'<section class="type"><div class="tag" style="color:{col}">Тип {n}</div><h2>{T(title)}</h2>']
    o.append(f'<div class="ask"><div class="k">Как звучит в задании</div>{T(ask)}</div>')
    idea_html = f'<div class="idea" style="border-color:{col}"><div class="k" style="color:{col}">Идея</div>{idea}</div>'
    if fig:
        o.append(f'<div class="row2"><div>{idea_html}</div><div class="fig">{fig}</div></div>')
    else:
        o.append(idea_html)
    st = ''.join(f'<li>{T(s)}</li>' for s in ex_steps)
    if '<table' in ex_q and len(ex_q.split('<tr>')) > 3 and ' ht"' not in ex_q:
        qt, tb = ex_q.split('<table', 1)
        body = (f'<div class="q">{T(qt)}</div><div class="exrow2"><div><table{tb}</div>'
                f'<div><ol>{st}</ol><div class="ans">Ответ: {T(ex_ans)}</div></div></div>')
    else:
        body = f'<div class="q">{T(ex_q)}</div><ol>{st}</ol><div class="ans">Ответ: {T(ex_ans)}</div>'
    o.append(f'<div class="ex2"><div class="k">Пример</div>{body}</div>')
    o.append(after)
    tr = ''.join(f'<div class="tr"><span class="tn" style="background:{col}">{n}.{i+1}</span>'
                 f'<div class="tq">{T(q)}</div><div class="blank">Ответ: ________</div></div>' for i, q in enumerate(tries))
    o.append(f'<div class="try{" two" if cols == 2 else ""}"><div class="k">Проверь себя</div><div class="trs">{tr}</div></div></section>')
    return ''.join(o)


EXTRA = '''
body{font-size:10.8pt;line-height:1.68}
p{margin:0 0 10px}
.k{font-size:7.5pt;font-weight:700;letter-spacing:.09em;text-transform:uppercase;margin-bottom:4px}
section.type{break-before:page}
.tag{font-size:9pt;font-weight:800;letter-spacing:.1em;text-transform:uppercase;margin-top:2px}
h2{font-size:17pt;font-weight:800;margin:2px 0 16px;display:block}
.ask{background:#f6f5f0;border-radius:10px;padding:12px 16px;margin:0 0 16px;font-style:italic;color:#3a4160}
.ask .k{font-style:normal;color:#6b7390}
.idea{border-left:4px solid;padding:4px 0 4px 16px;margin:0 0 18px;font-size:11.5pt}
.idea p{margin:0 0 8px}
.idea .big{font-size:13.5pt;font-weight:700;margin:6px 0 8px}
.row2{display:flex;gap:24px;align-items:center;margin-bottom:4px}.row2>div:first-child{flex:1}.fig{flex:none}
.ex2{border:1.5px solid #e6e4dc;border-radius:12px;padding:14px 18px;margin:0 0 18px;break-inside:avoid}
.ex2 .k{color:#1f9d6b}
.ex2 .q{font-weight:600;margin:2px 0 8px}
.ex2 ol{margin:0 0 8px 20px}.ex2 li{margin:4px 0}
.ans{color:#1f9d6b;font-weight:800;font-size:11pt}
.try{margin-top:6px;break-inside:avoid}
.try .k{color:#2f6fe0;margin-bottom:8px}
.try.two .trs{display:grid;grid-template-columns:1fr 1fr;gap:0 22px}.try.two .tr{flex-wrap:wrap}.try.two .blank{width:100%;padding-left:42px;margin-top:2px}
.tr{display:flex;gap:12px;align-items:baseline;padding:10px 0;border-top:1px solid #eeece5}
.tn{color:#fff;font-weight:700;font-size:8.5pt;border-radius:6px;min-width:30px;height:21px;display:inline-flex;align-items:center;justify-content:center;flex:none}
.tq{flex:1}
.blank{flex:none;color:#9aa0b8;font-size:9.5pt;white-space:nowrap}
table{font-size:10pt;margin:8px 0 12px}
table.sz,table.gv{width:auto}
.sz td,.sz th,.gv td,.gv th{padding:5px 16px;text-align:center}
.sz tr.hl td{background:#fdf3ea}
.exrow2{display:flex;gap:22px;align-items:flex-start}.exrow2>div:last-child{flex:1}.exrow2 table{margin-top:0}
.gv.sm{margin:8px 0 4px;font-size:9.8pt;font-weight:400;font-style:normal}.gv.sm td,.gv.sm th{padding:4px 18px;border:1px solid #d9dbe5;text-align:center}.gv.sm th{background:#f6f5f0}
.mt{width:auto;margin:10px 0}.mt td{border:1px solid #c9ccd8;padding:6px 16px;text-align:center;min-width:52px}.mt td.h{font-weight:700;text-align:left;background:#f6f5f0}
.facts{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:6px 0 18px}
.fact{background:#f6f5f0;border-radius:12px;padding:12px 16px;break-inside:avoid}
.fact .n{font-size:20pt;font-weight:800;line-height:1;margin-bottom:6px}
.eyebrow{font-size:8.5pt}
h1{font-size:28pt;margin:6px 0 8px}
.lead{font-size:11.5pt;color:#3a4160;margin:0 0 18px}
.story{background:#f6f5f0;border-radius:12px;padding:14px 18px;margin:8px 0 16px;font-size:10.3pt}
.story p{margin:0 0 8px}
.final .t{display:flex;gap:12px;align-items:flex-start;padding:10px 0;border-top:1px solid #eeece5;break-inside:avoid}
.anst td,.anst th{text-align:center;padding:6px 8px}
.anst td:first-child{text-align:left;font-weight:700}
.brk{break-before:page}
.sq2{display:inline-flex;align-items:stretch;vertical-align:-.14em;margin:0 .04em 0 .06em;white-space:nowrap}
.sq2>svg{width:.6em;flex:none;overflow:visible;display:block}
.sq2>span{border-top:1.35px solid currentColor;padding:.1em .1em 0 .04em;line-height:1.08}
.note2{color:#6b7390;font-size:9.5pt;margin-top:6px}
'''

S = []
A = S.append

# ---------------------------------------------------------------- стр. 1: главное
A('<div class="eyebrow">ОГЭ · Задания 1–5 · Сюжет «Листы бумаги» · 9 класс</div>')
A('<h1>Листы бумаги</h1>')
A(f'<p class="lead">{T("В этом сюжете 8 типов вопросов. Все они решаются с помощью трёх фактов о форматах А. "
                      "Сначала — эти факты, потом каждый тип на отдельной странице: пример и задачи «Проверь себя». "
                      "В конце — полный набор из 5 заданий, как на экзамене, и ответы.")}</p>')
A('<div class="facts">'
  f'<div class="fact"><div class="n" style="color:{ORANGE}">1</div>{T("Площадь листа А0 равна <b>1 м²</b>. Каждый следующий формат — <b>половина</b> предыдущего: А1 — ½ м², А2 — ¼ м² и так далее.")}</div>'
  f'<div class="fact"><div class="n" style="color:{BLUE}">2</div>{T("Лист режут пополам поперёк длинной стороны. Поэтому <b>длина нового листа = ширина старого</b>, а <b>ширина нового = половина длины старого</b>.")}</div>'
  f'<div class="fact"><div class="n" style="color:{GREEN}">3</div>{T("Все форматы подобны: большая сторона больше меньшей примерно в <b>1,41 раза</b> $(\\sqrt{2})$. При переходе на соседний формат все размеры меняются в $\\sqrt{2}$ раз.")}</div>'
  f'<div class="fact"><div class="n" style="color:{PURPLE}">!</div>{T("<b>Больше номер — меньше лист.</b> А4 меньше А3, А3 меньше А2.<br>Из одного листа получается: следующего формата — 2 листа, через один — 4, через два — 8, через три — 16.")}</div>'
  '</div>')
A(f'<div class="row2"><div>{size_table()}<p class="note2">{T("Размеры даны с точностью до миллиметра. Наизусть учить не нужно: в задании всегда есть таблица с четырьмя форматами, остальные получаются по факту 2.")}</p></div>'
  f'<div class="fig">{a0_cut(270)}</div></div>')

# ---------------------------------------------------------------- типы
A(TYPE('Какой лист какого формата',
       'В таблице даны размеры четырёх листов, среди которых есть по одному листу форматов А1, А3, А4 и А6. Установите соответствие между форматами и номерами листов.',
       T('<p>Чем <b>меньше номер</b> формата, тем <b>больше лист</b>. Отсортируйте листы по длине: самый длинный — формат с наименьшим номером.</p>'
         '<p>Проверка: длина следующего формата = ширина предыдущего.</p>'),
       'В таблице даны размеры четырёх листов форматов А1, А3, А4 и А6. Какой лист какого формата?' + tab([(1, 148, 105), (2, 841, 594), (3, 297, 210), (4, 420, 297)]),
       ['Упорядочим по длине: 841 (лист 2) > 420 (лист 4) > 297 (лист 3) > 148 (лист 1).',
        'Значит, А1 — лист 2, А3 — лист 4, А4 — лист 3, А6 — лист 1.',
        'Проверка: длина А4 = 297 = ширина А3 ✓.'],
       '2431',
       ['Листы форматов А0, А2, А5 и А7. Запишите номера листов в порядке А0, А2, А5, А7.'
        + tab([(1, 594, 420), (2, 210, 148), (3, 1189, 841), (4, 105, 74)]),
        'Листы форматов А2, А4, А5 и А6. Запишите номера листов в порядке А2, А4, А5, А6.'
        + tab([(1, 148, 105), (2, 297, 210), (3, 594, 420), (4, 210, 148)])], cols=2,
       ))

A(TYPE('Сколько листов получится',
       'Сколько листов формата А5 получится из одного листа формата А1?',
       T('<p>Каждый шаг на один номер — лист режут пополам, листов становится вдвое больше.</p>'
         '<div class="big">из А$n$ в А$m$ получается $2^{m-n}$ листов</div>'
         '<p>Удобно запомнить: $2^1=2$, $2^2=4$, $2^3=8$, $2^4=16$, $2^5=32$.</p>'),
       'Сколько листов формата А5 получится из одного листа формата А1?',
       ['Разница номеров $5-1=4$.', 'Значит, лист режут пополам 4 раза: $2^4=16$.'],
       '16',
       ['Сколько листов формата А3 получится из одного листа формата А0?',
        'Сколько листов формата А7 получится из одного листа формата А2?'],
       fig=a0_cut(200)))

A(TYPE('Ширина листа',
       'Найдите ширину листа бумаги формата А4. Ответ дайте в миллиметрах и округлите до ближайшего целого числа, кратного 10.',
       T('<p>Ищем в таблице формат на номер <b>меньше</b> (больший лист). Ширина нужного листа — половина его длины:</p>'
         '<div class="big">ширина А$n$ = длина А$(n-1)$ : 2</div>'
         '<p>Если в таблице есть лист на номер <b>больше</b>, ещё проще: ширина А$n$ = длина А$(n+1)$.</p>'),
       'Найдите ширину листа А4, округлив до числа, кратного 10.' + tab([('А3', 420, 297)], fmt=True),
       ['А4 получается из А3 разрезанием пополам поперёк длинной стороны.',
        'Ширина А4 $=420:2=210$ мм. Число 210 уже кратно 10.'],
       '210',
       ['Найдите ширину листа А2 (округлите до числа, кратного 10).' + tab([('А1', 841, 594)], fmt=True),
        'Найдите ширину листа А0 (округлите до числа, кратного 10).' + tab([('А1', 841, 594)], fmt=True)],
       fig=halves()))

A(TYPE('Длина листа',
       'Найдите длину листа бумаги формата А1. Ответ дайте в миллиметрах и округлите до ближайшего целого числа, кратного 10.',
       T('<p>Длина нового листа — это ширина того, из которого его вырезали:</p>'
         '<div class="big">длина А$n$ = ширина А$(n-1)$</div>'
         '<p>Если в таблице есть только лист на номер больше: длина А$n$ = ширина А$(n+1)$ × 2.</p>'),
       'Найдите длину листа А1, округлив до числа, кратного 10.' + tab([('А0', 1189, 841)], fmt=True),
       ['Длина А1 = ширина А0 = 841 мм.', 'Ближайшее число, кратное 10, — 840.'],
       '840',
       ['Найдите длину листа А3 (округлите до числа, кратного 10).' + tab([('А2', 594, 420)], fmt=True),
        'Найдите длину листа А5 (округлите до числа, кратного 10).' + tab([('А4', 297, 210)], fmt=True)],
       fig=halves(),
       after=f'<p class="note2">{T("Округление: 841 → 840 (ближе к 840, чем к 850); 845 и больше — к 850.")}</p>'))

A(TYPE('Отношение сторон и диагонали',
       'Найдите отношение длины большей стороны листа формата А6 к меньшей. Ответ округлите до десятых.',
       T('<p>У всех форматов отношение одно и то же — ответ <b>не зависит</b> от номера формата.</p>'
         '<div class="big">большая : меньшая ≈ 1,4</div><div class="big">меньшая : большая ≈ 0,7</div>'
         '<p>Диагональ к меньшей стороне: по теореме Пифагора $\\sqrt{1^2+(\\sqrt{2})^2}=\\sqrt{3}≈1{,}7$.</p>'),
       'Найдите отношение большей стороны листа А6 к меньшей, округлив до десятых.' + tab([('А6', 148, 105)], fmt=True),
       ['$148:105≈1{,}409…$', 'До десятых: 1,4.'],
       '1,4',
       ['Найдите отношение меньшей стороны листа А3 к большей. Ответ округлите до десятых.',
        'Найдите отношение диагонали листа А5 к его меньшей стороне. Ответ округлите до десятых.'],
       fig=diag()))

A(TYPE('Площадь листа',
       'Найдите площадь листа формата А3. Ответ дайте в квадратных сантиметрах.',
       T('<p>Не перемножайте размеры — считайте от А0. 1 м² = 10 000 см², и каждый номер делит площадь пополам:</p>'
         '<div class="big">площадь А$n$ = $10~000:2^n$ см²</div>'
         '<p>А1 — 5000, А2 — 2500, А3 — 1250, А4 — 625, А5 — 312,5 см².</p>'),
       'Найдите площадь листа формата А3 в квадратных сантиметрах.',
       ['$2^3=8$, значит, площадь А3 составляет ⅛ м².', '$10~000:8=1250$ см².'],
       '1250',
       ['Найдите площадь листа формата А5. Ответ дайте в квадратных сантиметрах.',
        'Найдите площадь листа формата А1. Ответ дайте в квадратных сантиметрах.'],
       after=f'<p class="note2">{T("Почему не по размерам: $42*29{,}7=1247{,}4$ см² — размеры округлены до миллиметра, и ответ получается неточным. Точная площадь — 1250.")}</p>'))

A(TYPE('Масса пачки бумаги',
       'Бумагу формата А2 упаковали в пачки по 120 листов. Найдите массу пачки, если масса бумаги площадью 1 кв. м равна 180 г. Ответ дайте в граммах.',
       T('<p>Масса пропорциональна площади. Найдите общую площадь всех листов в м² и умножьте на массу 1 м²:</p>'
         '<div class="big">масса = число листов × площадь листа (м²) × масса 1 м²</div>'),
       'Пачка: 120 листов А2, 1 м² бумаги весит 180 г. Найдите массу пачки.',
       ['Площадь листа А2 — ¼ м².', 'Площадь всех листов: $120*\\frac{1}{4}=30$ м².', 'Масса: $30*180=5400$ г.'],
       '5400',
       ['Пачка: 500 листов А4, 1 м² бумаги весит 80 г. Найдите массу пачки в граммах.',
        'Пачка: 250 листов А3, 1 м² бумаги весит 100 г. Найдите массу пачки в граммах.']))

A(TYPE('Размер шрифта',
       'Текст напечатан шрифтом высотой 20 пунктов на листе формата А2. Какой высоты нужен шрифт (в пунктах), чтобы текст был расположен на листе формата А3 таким же образом? Размер шрифта округляется до целого.',
       T('<p>Листы подобны, поэтому при переходе на соседний формат <b>всё</b> на листе — и шрифт — меняется в $\\sqrt{2}≈1{,}41$ раза.</p>'
         '<div class="big">лист меньше → делим на 1,41</div><div class="big">лист больше → умножаем на 1,41</div>'
         '<p>Через два формата — ровно в 2 раза ($\\sqrt{2}*\\sqrt{2}=2$). Сведения о пунктах и дюймах в условии для решения не нужны.</p>'),
       'Шрифт 20 пт на листе А2. Какой нужен шрифт на А3?',
       ['А3 меньше А2 на один формат — делим на $\\sqrt{2}$.', '$20:1{,}414≈14{,}1$.', 'Округляем до целого: 14.'],
       '14',
       ['Шрифт 15 пт на листе А4. Какой нужен шрифт на листе А3?',
        'Шрифт 12 пт на листе А5. Какой нужен шрифт на листе А3?',
        'Шрифт 18 пт на листе А3. Какой нужен шрифт на листе А5?'],
       fig=font_scale()))

# ---------------------------------------------------------------- итоговый набор
A('<section class="type"><div class="tag" style="color:#d9622b">Как на экзамене</div><h2>Полный набор: 5 заданий</h2>')
A('<div class="story">' + T(
    '<p>Форматы листов бумаги обозначают буквой А и номером: А0, А1, А2 и так далее. Лист А0 — прямоугольник площадью 1 кв. м. '
    'Если разрезать лист пополам параллельно меньшей стороне, получатся два одинаковых листа следующего формата. '
    'Отношение большей стороны к меньшей у всех форматов одинаковое, поэтому все листы подобны.</p>'
    '<p>В таблице даны размеры (с точностью до мм) четырёх листов форматов А0, А2, А4 и А6.</p>')
  + given([(1, (297, 210)), (2, (1189, 841)), (3, (148, 105)), (4, (594, 420))]) + '</div>')
fin = [
    'Установите соответствие между форматами и номерами листов. В ответ запишите последовательность четырёх цифр.'
    + matchtab(['А0', 'А2', 'А4', 'А6']),
    'Сколько листов формата А6 получится из одного листа формата А2?',
    'Найдите ширину листа формата А5. Ответ дайте в миллиметрах и округлите до ближайшего целого числа, кратного 10.',
    'Найдите площадь листа формата А4. Ответ дайте в квадратных сантиметрах.',
    'Текст напечатан шрифтом высотой 14 пунктов на листе формата А4. Какой высоты нужен шрифт (в пунктах), '
    'чтобы текст был расположен на листе формата А2 таким же образом? Размер шрифта округляется до целого.']
A('<div class="final">' + ''.join(
    f'<div class="t"><span class="tn" style="background:#d9622b">{i+1}</span><div class="tq">{T(q)}</div></div>'
    for i, q in enumerate(fin)) + '</div></section>')

# ---------------------------------------------------------------- ответы
A('<section class="type"><div class="tag" style="color:#1f9d6b">Проверка</div><h2>Ответы</h2>')
A('<table class="anst"><tr><th>Тип</th><th>1</th><th>2</th><th>3</th></tr>'
  '<tr><td>1. Какой лист какого формата</td><td>3124</td><td>3241</td><td>—</td></tr>'
  '<tr><td>2. Сколько листов</td><td>8</td><td>32</td><td>—</td></tr>'
  '<tr><td>3. Ширина</td><td>420</td><td>840</td><td>—</td></tr>'
  '<tr><td>4. Длина</td><td>420</td><td>210</td><td>—</td></tr>'
  '<tr><td>5. Отношение</td><td>0,7</td><td>1,7</td><td>—</td></tr>'
  '<tr><td>6. Площадь</td><td>312,5</td><td>5000</td><td>—</td></tr>'
  '<tr><td>7. Масса пачки</td><td>2500</td><td>3125</td><td>—</td></tr>'
  '<tr><td>8. Шрифт</td><td>21</td><td>24</td><td>9</td></tr></table>')
A('<p style="margin-top:18px"><b>Полный набор:</b></p>')
A('<table class="anst"><tr><th>Задание</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr>'
  '<tr><td>Ответ</td><td>2413</td><td>16</td><td>150</td><td>625</td><td>28</td></tr></table>')
A(f'<p class="note2">{T("Задание 3: ширина А5 = длина А4 : 2 = 297 : 2 = 148,5 → 150. Задание 5: А2 больше А4 на два формата — шрифт в 2 раза больше: 28.")}</p></section>')

RAD = ('<span class="sq2"><svg viewBox="0 0 10 20" preserveAspectRatio="none" aria-hidden="true">'
       '<path d="M0.6 11.6 L3 10.2 L5.7 19.3 L10 0.75" fill="none" stroke="currentColor" stroke-width="1.35" '
       'stroke-linejoin="round" vector-effect="non-scaling-stroke"/></svg><span>')
BODY = ''.join(S).replace('<span class="sq">√<span>', RAD)
assert '<span class="sq">' not in BODY


def render(out_pdf):
    import pathlib
    from playwright.sync_api import sync_playwright
    html_ = (f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><title>ОГЭ №1–5. Листы бумаги</title>'
             f'<style>{CSS}{EXTRA}</style></head><body>{BODY}</body></html>')
    hp = pathlib.Path(out_pdf).with_suffix('.html')
    hp.write_text(html_, encoding='utf-8')
    link = ('<span style="color:#d9622b;font-weight:700">Канал в Telegram: '
            '<a style="color:#d9622b;text-decoration:none" href="https://t.me/oge_ege_konspekty">t.me/oge_ege_konspekty</a></span>')
    head = f'<div style="width:100%;font-family:Inter;font-size:9px;text-align:center;padding-top:5mm">{link}</div>'
    foot = ('<div style="width:100%;font-family:Inter;font-size:7.5px;color:#1d2540;padding:0 16mm;display:flex;'
            'justify-content:space-between;align-items:center"><span>ОГЭ · Задания 1–5 · Листы бумаги</span>'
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
