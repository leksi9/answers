#!/usr/bin/env python3
"""ОГЭ №1–5, сюжет «Шины»: все типы вопросов по отдельности. HTML -> PDF (Chrome).

python3 make_oge_shiny.py [out.pdf]
Ответы проверяет check_oge_shiny.py (таблица размеров — оттуда).
Оформление — как у остальных сюжетов: крупный шрифт, тип на странице.
"""
import sys
import make_oge_listy as L
from konspekt_lib import T, CSS, ORANGE, BLUE, GREEN, PURPLE, INK
import check_oge_shiny as P
from make_oge_1_5 import tire as _tire


def tire():
    # в этом файле диаметр диска обозначен d
    t = _tire().replace('>D диска<', '>d диска<').replace('>= D + 2H<', '>= d + 2H<')
    # цвета как в маркировке: H — синий, d — фиолетовый
    return t.replace(BLUE, '#__D__').replace(ORANGE, BLUE).replace('#__D__', PURPLE)

OUT = sys.argv[1] if len(sys.argv) > 1 else 'oge-01-05-shiny.pdf'
L.TYPE_NO[0] = 0
TYPE, svg = L.TYPE, L.svg


# ============================================================ рисунки
def marking():
    """Маркировка 205/60 R16: каждая часть с подписью под ней (HTML)."""
    parts = [('205', ORANGE, 'ширина шины <i>B</i>, мм'), ('/', '#9aa0b8', ''),
             ('60', BLUE, 'высота боковины <i>H</i> в % от <i>B</i>'),
             ('R', GREEN, 'радиальная шина'), ('16', PURPLE, 'диаметр диска <i>d</i> в дюймах')]
    cells = ''.join(f'<div class="mkp"><div class="mkn" style="color:{c}">{t}</div>'
                    + (f'<div class="mkl" style="border-color:{c};color:{c}">{l}</div>' if l else '') + '</div>'
                    for t, c, l in parts)
    return f'<div class="mk">{cells}</div>'


def profile():
    """Разрез колеса вертикальной плоскостью через ось: сверху и снизу — срезы шины на диске.
    Видно ширину шины B, высоту боковины H, диаметр диска d и диаметр колеса D."""
    cx, B, Hh, d = 120, 84, 46, 118          # центр по x, ширина шины, боковина, диаметр диска (px)
    top = 30                                  # верх колеса
    x0, x1 = cx - B / 2, cx + B / 2
    yt0, yt1 = top, top + Hh                  # верхний срез шины
    yr0, yr1 = yt1, yt1 + d                   # диск
    yb0, yb1 = yr1, yr1 + Hh                  # нижний срез шины
    cy = (yr0 + yr1) / 2
    r = 16
    o = ['<defs><marker id="ar3" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         '<path d="M0 0 L8 4 L0 8 z" fill="context-stroke"/></marker>'
         '<pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         '<line x1="0" y1="0" x2="0" y2="6" stroke="#8d94a8" stroke-width="1.2"/></pattern></defs>']
    # диск (в разрезе) и ось
    o.append(f'<rect x="{x0+8}" y="{yr0}" width="{B-16}" height="{d}" fill="url(#hatch)" stroke="#6f7689" stroke-width="1.4"/>')
    o.append(f'<rect x="{x0-10}" y="{cy-7}" width="{B+20}" height="14" fill="#b4bacb" stroke="#6f7689" stroke-width="1"/>')
    o.append(f'<line x1="{x0-34}" y1="{cy}" x2="{x1+34}" y2="{cy}" stroke="{INK}" stroke-width=".8" stroke-dasharray="8 3 2 3"/>')
    o.append(f'<text x="{x0-38}" y="{cy+4}" style="font-size:10px;text-anchor:end" fill="#6f7689">ось</text>')
    # срезы шины: скруглены снаружи, плоские со стороны диска
    o.append(f'<path d="M{x0} {yt1} V{yt0+r} Q{x0} {yt0} {x0+r} {yt0} H{x1-r} Q{x1} {yt0} {x1} {yt0+r} V{yt1} Z" fill="#2f3342"/>')
    o.append(f'<path d="M{x0} {yb0} V{yb1-r} Q{x0} {yb1} {x0+r} {yb1} H{x1-r} Q{x1} {yb1} {x1} {yb1-r} V{yb0} Z" fill="#2f3342"/>')
    for k in range(1, 6):
        xx = x0 + B * k / 6
        o.append(f'<line x1="{xx:.1f}" y1="{yt0}" x2="{xx:.1f}" y2="{yt0+6}" stroke="#555b70" stroke-width="2"/>'
                 f'<line x1="{xx:.1f}" y1="{yb1}" x2="{xx:.1f}" y2="{yb1-6}" stroke="#555b70" stroke-width="2"/>')
    o.append(f'<text x="{cx}" y="{yt0+Hh/2+5}" style="font-size:10.5px;font-weight:700;text-anchor:middle" fill="#fff">шина</text>')
    o.append(f'<text x="{cx}" y="{yr0+28}" style="font-size:10.5px;font-weight:800;text-anchor:middle" fill="{INK}">диск</text>')
    # выносные линии
    for yy in (yt0, yt1, yb0, yb1):
        o.append(f'<line x1="{x1}" y1="{yy}" x2="{x1+96}" y2="{yy}" stroke="#9aa0b8" stroke-width=".7" stroke-dasharray="3 2"/>')
    def dim(x, y1, y2, col):
        return (f'<line x1="{x}" y1="{y1+1}" x2="{x}" y2="{y2-1}" stroke="{col}" stroke-width="1.6" '
                f'marker-start="url(#ar3)" marker-end="url(#ar3)"/>')
    # B — над верхним срезом
    o.append(f'<line x1="{x0}" y1="{yt0-6}" x2="{x0}" y2="{yt0-20}" stroke="#9aa0b8" stroke-width=".7"/>'
             f'<line x1="{x1}" y1="{yt0-6}" x2="{x1}" y2="{yt0-20}" stroke="#9aa0b8" stroke-width=".7"/>'
             f'<line x1="{x0+1}" y1="{yt0-14}" x2="{x1-1}" y2="{yt0-14}" stroke="{ORANGE}" stroke-width="1.6" marker-start="url(#ar3)" marker-end="url(#ar3)"/>'
             f'<text x="{x0-6}" y="{yt0-10}" style="font-size:14px;font-weight:800;text-anchor:end" fill="{ORANGE}">B</text>')
    # H, d, H — справа; D — дальше справа
    xa = x1 + 26
    o.append(dim(xa, yt0, yt1, BLUE) + dim(xa, yr0, yr1, PURPLE) + dim(xa, yb0, yb1, BLUE))
    o.append(f'<text x="{xa+7}" y="{yt0+Hh/2+5}" style="font-size:14px;font-weight:800" fill="{BLUE}">H</text>'
             f'<text x="{xa+7}" y="{cy+5}" style="font-size:14px;font-weight:800" fill="{PURPLE}">d</text>'
             f'<text x="{xa+7}" y="{yb0+Hh/2+5}" style="font-size:14px;font-weight:800" fill="{BLUE}">H</text>')
    xD = x1 + 80
    o.append(dim(xD, yt0, yb1, INK) + f'<text x="{xD+7}" y="{cy+5}" style="font-size:14px;font-weight:800" fill="{INK}">D</text>')
    return svg(xD + 30, yb1 + 12, ''.join(o))


def allowed_tab(hl=None):
    disks = [16, 17, 18]
    h = '<tr><th rowspan="2">Ширина<br>шины, мм</th><th colspan="3">Диаметр диска, дюймы</th></tr><tr>' + ''.join(f'<th>{d}</th>' for d in disks) + '</tr>'
    b = ''
    for w, v in P.ALLOWED.items():
        cells = ''
        for d in disks:
            txt = '; '.join(f'{w}/{p}' for p in v.get(d, [])) or '–'
            cls = ' class="hl"' if hl == d and d in v else ''
            cells += f'<td{cls}>{txt}</td>'
        b += f'<tr><td><b>{w}</b></td>{cells}</tr>'
    return f'<table class="gv sm at">{h}{b}</table>'


EXTRA2 = '''
.storybox{background:#f6f5f0;border-radius:12px;padding:12px 16px;margin:0 0 14px;font-size:10.2pt;line-height:1.6}
.figrow{display:flex;justify-content:space-around;align-items:center;margin:4px 0 12px}
.at{width:auto;margin:8px auto 6px}.at td,.at th{padding:5px 16px;text-align:center;border:1px solid #d9dbe5;white-space:nowrap}.at th{background:#f6f5f0}
.at td.hl{background:#fdf3ea;font-weight:700}
.cap{text-align:center}.cap>div{font-size:9pt;font-weight:700;color:#6b7390;margin-top:2px}
.mk{display:flex;justify-content:center;align-items:flex-start;gap:10px;margin:6px 0 14px}
.mkp{display:flex;flex-direction:column;align-items:center}
.mkn{font-size:38pt;font-weight:800;line-height:1.05;font-family:Inter}
.mkl{border-top:2.5px solid;margin-top:4px;padding-top:4px;font-size:9.5pt;font-weight:700;text-align:center;max-width:118px;line-height:1.3}
.ftab{width:100%;margin:6px 0 10px;table-layout:fixed}.ftab th{background:#f6f5f0;font-size:8.5pt;padding:6px}.ftab td{text-align:center;font-size:12.5pt;font-weight:700;padding:8px;border:1px solid #e6e4dc}
.fstrip{display:flex;gap:10px;flex-wrap:wrap;margin:4px 0 14px}.fstrip span{background:#edf2fd;border-radius:8px;padding:6px 12px;font-weight:700;font-size:11pt}
'''

S = []
A = S.append

# ---------------------------------------------------------------- стр. 1
A('<div class="eyebrow">ОГЭ · Задания 1–5 · Сюжет «Шины» · 9 класс</div>')
A('<h1>Шины</h1>')
A(f'<p class="lead">{T("Плана здесь нет — есть маркировка шины, рисунок колеса и таблица разрешённых размеров. В сюжете 6 типов вопросов, каждый ниже на отдельной странице. Почти всё решается двумя формулами.")}</p>')
A('<div class="storybox">' + T(
    'Колесо автомобиля — металлический диск с надетой на него резиновой шиной. На шине есть маркировка, например <b>205/60 R16</b>. '
    'Первое число — ширина шины $B$ в миллиметрах. Второе — высота боковины $H$ <b>в процентах от ширины</b>. '
    'Буква R означает радиальную конструкцию шины, а число после неё — диаметр диска $d$ <b>в дюймах</b> (1 дюйм = 25,4 мм).<br>'
    'Завод выпускает автомобили с шинами <b>205/60 R16</b> и разрешает ставить другие размеры из таблицы.') + '</div>')
A(marking())
A(f'<div class="figrow"><div class="cap">{profile()}<div>Колесо в разрезе</div></div>'
  f'<div class="cap">{tire()}<div>Колесо сбоку</div></div></div>')
A('<table class="ftab"><tr><th>Высота боковины</th><th>Диаметр диска</th><th>Диаметр колеса</th><th>Радиус колеса</th></tr><tr>'
  + ''.join(f'<td>{T(x)}</td>' for x in ['$H=B*p:100$', '$d=$ дюймы $*25{,}4$', '$D=d+2H$', '$R=D:2$']) + '</tr></table>')

# ---------------------------------------------------------------- типы
A(TYPE('Наименьшая или наибольшая ширина',
       'Шины какой наименьшей ширины можно устанавливать на автомобиль, если диаметр диска равен 18 дюймам? Ответ дайте в миллиметрах.',
       T('<p>Найдите в таблице столбец с нужным диаметром диска. Выпишите ширины строк, где в этом столбце есть шина (не прочерк), и выберите наименьшую или наибольшую.</p>'
         '<p>Ширину берите из первого столбца — или первое число маркировки, это одно и то же.</p>'),
       'Наименьшая ширина при диаметре диска 18 дюймов.' + allowed_tab(hl=18),
       ['Столбец «18»: у ширин 195 и 205 стоят прочерки.', 'Шины есть у ширин 215 и 225 — наименьшая 215.'],
       '215',
       ['Шины какой наибольшей ширины можно ставить на диски 16 дюймов?',
        'Шины какой наименьшей ширины можно ставить на диски 17 дюймов?',
        'Шины какой наибольшей ширины можно ставить на диски 17 дюймов?'],
       cols=1))

A(TYPE('Высота боковины',
       'Сколько миллиметров составляет высота боковины шины, имеющей маркировку 205/60 R16?',
       T('<p>Второе число маркировки — это <b>проценты</b> от ширины, а не миллиметры.</p>'
         '<div class="big">$H=B*\\frac{p}{100}$</div>'
         '<p>Диаметр диска (R16) для этого вопроса не нужен.</p>'),
       'Найдите высоту боковины шины 205/60 R16.',
       ['$B=205$ мм, $p=60%$.', '$H=205*0{,}6=123$ мм.'],
       '123',
       ['Найдите высоту боковины шины 215/45 R18.', 'Найдите высоту боковины шины 195/65 R16.'],
       fig=profile()))

A(TYPE('Диаметр колеса',
       'Найдите диаметр колеса автомобиля, выходящего с завода. Ответ дайте в миллиметрах.',
       T('<p>Колесо — это диск и <b>две</b> боковины: сверху и снизу. Диаметр диска сначала переведите в миллиметры.</p>'
         '<div class="big">$D=d*25{,}4+2H$</div>'),
       'Найдите диаметр колеса с заводскими шинами 205/60 R16.',
       ['Диск: $16*25{,}4=406{,}4$ мм.', 'Боковина: $205*0{,}6=123$ мм, две боковины — 246 мм.', '$D=406{,}4+246=652{,}4$ мм.'],
       '652,4',
       ['Найдите диаметр колеса с шиной 225/40 R18.', 'Найдите диаметр колеса с шиной 195/65 R16.'],
       fig=tire()))

A(TYPE('На сколько изменится диаметр',
       'На сколько миллиметров уменьшится диаметр колеса, если заменить колёса, установленные на заводе, колёсами с шинами 205/50 R17?',
       T('<p>Посчитайте оба диаметра и вычтите из большего меньший. Слово «увеличится» или «уменьшится» в условии подсказывает, какой больше.</p>'
         '<div class="big">разница = $D_{новое}-D_{заводское}$</div>'
         '<p>Заводской диаметр 652,4 мм удобно посчитать один раз — он нужен почти в каждом вопросе.</p>'),
       'На сколько миллиметров уменьшится диаметр, если заменить заводские колёса колёсами с шинами 205/50 R17?',
       ['Заводское колесо: $D=652{,}4$ мм.', 'Новое: $17*25{,}4+2*205*0{,}5=431{,}8+205=636{,}8$ мм.', '$652{,}4-636{,}8=15{,}6$ мм.'],
       '15,6',
       ['На сколько миллиметров уменьшится диаметр колеса при замене заводских шин на 215/45 R18?',
        'На сколько миллиметров увеличится диаметр колеса при замене заводских шин на 195/65 R16?']))

A(TYPE('Пробег за один оборот',
       'На сколько процентов увеличится пробег автомобиля при одном обороте колеса, если заменить колёса, установленные на заводе, колёсами с шинами 195/65 R16? Результат округлите до десятых.',
       T('<p>За один оборот колесо проезжает длину своей окружности πD. Число π сократится — сравниваем просто диаметры:</p>'
         '<div class="big">$\\frac{D_{новое}}{D_{заводское}}*100%-100%$</div>'
         '<p>Не округляйте промежуточные результаты — только итоговый процент.</p>'),
       'На сколько процентов увеличится пробег за один оборот при замене заводских шин на 195/65 R16? Округлите до десятых.',
       ['Заводское колесо: 652,4 мм.', 'Новое: $406{,}4+2*126{,}75=659{,}9$ мм.',
        '$\\frac{659{,}9}{652{,}4}≈1{,}0115$, то есть больше на ≈1,15% → 1,1.'],
       '1,1',
       ['На сколько процентов уменьшится пробег за один оборот при замене заводских шин на 205/50 R17? Округлите до десятых.',
        'На сколько процентов уменьшится пробег за один оборот при замене заводских шин на 225/45 R17? Округлите до десятых.']))

A(TYPE('Разница радиусов',
       'На сколько миллиметров радиус колеса с шиной 195/65 R16 больше, чем радиус колеса с шиной 215/55 R16?',
       T('<p>Радиус — половина диаметра: $R=\\frac{d}{2}+H$.</p>'
         '<div class="big">диски одинаковые → разница радиусов = разница боковин</div>'
         '<p>Если диски разные — считайте оба диаметра полностью и делите разницу пополам.</p>'),
       'На сколько миллиметров радиус колеса с шиной 195/65 R16 больше радиуса колеса с шиной 215/55 R16?',
       ['Диски одинаковые (R16) — сравниваем боковины.', '$195*0{,}65=126{,}75$ мм и $215*0{,}55=118{,}25$ мм.', '$126{,}75-118{,}25=8{,}5$ мм.'],
       '8,5',
       ['На сколько миллиметров радиус колеса с шиной 225/40 R18 меньше радиуса колеса с шиной 215/45 R18?',
        'На сколько миллиметров радиус колеса с шиной 205/55 R16 меньше радиуса колеса с шиной 205/60 R16?',
        'На сколько миллиметров радиус колеса с шиной 215/50 R17 меньше радиуса колеса с шиной 205/60 R16? Диски разные!']))

# ---------------------------------------------------------------- полный набор
A('<section class="type"><div class="tag" style="color:#d9622b">Как на экзамене</div><h2>Полный набор: 5 заданий</h2>')
A(f'<p>{T("Завод устанавливает шины <b>205/60 R16</b>. Разрешённые размеры — в таблице. Маркировка и формулы — на первой странице.")}</p>')
A(allowed_tab())
fin = ['Шины какой наибольшей ширины можно устанавливать на автомобиль, если диаметр диска равен 18 дюймам? Ответ дайте в миллиметрах.',
       'Сколько миллиметров составляет высота боковины шины, имеющей маркировку 225/45 R17?',
       'Найдите диаметр колеса автомобиля, выходящего с завода. Ответ дайте в миллиметрах.',
       'На сколько миллиметров уменьшится диаметр колеса, если заменить колёса, установленные на заводе, колёсами с шинами 215/55 R16?',
       'На сколько процентов уменьшится пробег автомобиля при одном обороте колеса, если заменить колёса, установленные на заводе, колёсами с шинами 215/55 R16? Результат округлите до десятых.']
A('<div class="final">' + ''.join(
    f'<div class="t"><span class="tn" style="background:#d9622b">{i+1}</span><div class="tq">{T(q)}</div></div>'
    for i, q in enumerate(fin)) + '</div></section>')

# ---------------------------------------------------------------- ответы
A('<section class="type"><div class="tag" style="color:#1f9d6b">Проверка</div><h2>Ответы</h2>')
A('<table class="anst"><tr><th>Тип</th><th>1</th><th>2</th><th>3</th></tr>'
  '<tr><td>1. Наименьшая / наибольшая ширина</td><td>215</td><td>195</td><td>225</td></tr>'
  '<tr><td>2. Высота боковины</td><td>96,75</td><td>126,75</td><td>—</td></tr>'
  '<tr><td>3. Диаметр колеса</td><td>637,2</td><td>659,9</td><td>—</td></tr>'
  '<tr><td>4. Изменение диаметра</td><td>1,7</td><td>7,5</td><td>—</td></tr>'
  '<tr><td>5. Пробег за оборот, %</td><td>2,4</td><td>2,8</td><td>—</td></tr>'
  '<tr><td>6. Разница радиусов</td><td>6,75</td><td>10,25</td><td>2,8</td></tr></table>')
A('<p style="margin-top:18px"><b>Полный набор:</b></p>')
A('<table class="anst"><tr><th>Задание</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr>'
  '<tr><td>Ответ</td><td>225</td><td>101,25</td><td>652,4</td><td>9,5</td><td>1,5</td></tr></table>')
A(f'<p class="note2">{T("Тип 5: 205/50 R17 — $636{,}8:652{,}4≈0{,}9761$, меньше на ≈2,39% → 2,4; 225/45 R17 — $634{,}3:652{,}4≈0{,}9723$ → 2,8. "
                       "Тип 6, задача 3: диаметры 646,8 и 652,4 мм, разница 5,6 мм, радиусы различаются на 2,8 мм. "
                       "Набор, задание 4: $215/55$ R16 — $406{,}4+236{,}5=642{,}9$ мм; $652{,}4-642{,}9=9{,}5$.")}</p></section>')

BODY = ''.join(S).replace('<span class="sq">√<span>', L.RAD)


def render(out_pdf):
    import pathlib
    from playwright.sync_api import sync_playwright
    html_ = (f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><title>ОГЭ №1–5. Шины</title>'
             f'<style>{CSS}{L.EXTRA}{EXTRA2}</style></head><body>{BODY}</body></html>')
    hp = pathlib.Path(out_pdf).with_suffix('.html')
    hp.write_text(html_, encoding='utf-8')
    link = ('<span style="color:#d9622b;font-weight:700">Канал в Telegram: '
            '<a style="color:#d9622b;text-decoration:none" href="https://t.me/oge_ege_konspekty">t.me/oge_ege_konspekty</a></span>')
    head = f'<div style="width:100%;font-family:Inter;font-size:9px;text-align:center;padding-top:5mm">{link}</div>'
    foot = ('<div style="width:100%;font-family:Inter;font-size:7.5px;color:#1d2540;padding:0 16mm;display:flex;'
            'justify-content:space-between;align-items:center"><span>ОГЭ · Задания 1–5 · Шины</span>'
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
