#!/usr/bin/env python3
"""ДЗ «Подобие» (часть 1 — 8 класс, часть 2 — 10–11 класс) и ответы. Нужны konspekt_lib.py, par_figs.py, sim_figs.py."""
from konspekt_lib import *
from par_figs import *
from sim_figs import *

HW_CSS = f'''
body{{font-size:11.6pt;line-height:1.42}}
.head{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid {ORANGE};padding-bottom:8px;margin-bottom:10px}}
.k{{font-size:9.5pt;font-weight:600;color:{ORANGE};letter-spacing:.06em;text-transform:uppercase}}
h1{{font-size:22pt;font-weight:750;line-height:1.1;margin-top:2px}}
.who{{font-size:10pt;color:{MUT};text-align:right;line-height:2;white-space:nowrap;flex:none}}
.memo{{background:#fbf6ef;border-radius:10px;padding:8px 14px;margin-bottom:4px;break-inside:avoid}}
.mt{{font-size:9.5pt;font-weight:700;color:{ORANGE};text-transform:uppercase;letter-spacing:.05em;margin-bottom:3px}}
.mg{{display:grid;grid-template-columns:1fr 1fr;gap:3px 18px;font-size:10pt}}
h3{{font-size:13pt;font-weight:700;margin:12px 0 4px;break-after:avoid}}
.task{{display:flex;gap:12px;align-items:flex-start;padding:7px 0;border-top:1px solid #eceae2;break-inside:avoid}}
.task.wf{{align-items:center}}
.n{{flex:none;width:26px;height:26px;border-radius:8px;color:#fff;font-weight:700;font-size:11pt;display:flex;align-items:center;justify-content:center;margin-top:1px}}
.tx{{flex:1}}.fig{{flex:none}}.fig svg{{display:block}}
.hint{{font-size:9.6pt;color:{MUT};margin-top:3px}}
'''


def task(n, col, text, fig=None, hint=None):
    h = f'<div class="hint">{T(hint)}</div>' if hint else ''
    f = f'<div class="fig">{fig}</div>' if fig else ''
    return f'<div class="task{" wf" if fig else ""}"><span class="n" style="background:{col}">{n}</span><div class="tx">{T(text)}{h}</div>{f}</div>'


parts = [
    ('Часть 1. Подобные треугольники (8 класс)', GREEN, [
        ('$△ABC ∼ △MNK$, $AB = 4$, $BC = 6$, $AC = 7$, $MN = 10$. Найдите $NK$ и $MK$.', None, None),
        ('Стороны двух подобных треугольников относятся как $2 : 5$, площадь большего равна 75. Найдите площадь меньшего.', None, None),
        ('В треугольнике $ABC$ $∠A = 35°$, $∠C = 80°$, в треугольнике $PQR$ $∠P = 35°$, $∠Q = 65°$. Подобны ли треугольники? Запишите подобие с правильным порядком вершин.', None, None),
        ('$MN ∥ AC$, $BM = 5$, $MA = 10$, $MN = 4$. Найдите $AC$.', fig_cut(1 / 3, 180, 104), None),
        ('$MN ∥ AC$ (рисунок к задаче 4), площадь $△ABC$ равна 72, $BM : MA = 1 : 2$. Найдите площадь $△MBN$ и трапеции $AMNC$.', None, 'Коэффициент подобия — это $\\frac{BM}{BA}$, а не $\\frac{BM}{MA}$.'),
        ('В прямоугольном треугольнике $ABC$ ($∠C = 90°$) высота $CH$ делит гипотенузу на отрезки $AH = 4$ и $HB = 25$. Найдите $CH$.', fig_height(), None),
        ('Катет прямоугольного треугольника равен 12, гипотенуза равна 18. Найдите проекцию этого катета на гипотенузу.', None, None),
        ('$BL$ — биссектриса треугольника $ABC$, $AB = 10$, $BC = 14$, $AC = 12$. Найдите $AL$ и $LC$.', None, None),
        ('Основания трапеции $ABCD$ равны $BC = 5$ и $AD = 12$, диагонали пересекаются в точке $O$, $AC = 34$. Найдите $AO$ и $OC$.', fig_trap(5 / 12, 180, 100), None),
        ('★ Диагонали трапеции $ABCD$ ($BC ∥ AD$) пересекаются в точке $O$. Площади треугольников $BOC$ и $AOD$ равны 4 и 25. Найдите площадь трапеции.', None, 'Найди сначала $k$, затем площадь $△AOB$ (она равна площади $△COD$).'),
    ]),
    ('Часть 2. Подобие в пространстве (10–11 класс)', PURPLE, [
        ('Высота пирамиды равна 12, площадь основания 81. Сечение, параллельное основанию, проведено на расстоянии 4 от вершины. Найдите площадь сечения.', fig_pyr_sec(1 / 3, 175, 150, labels=False), None),
        ('Ребро куба уменьшили в 3 раза. Во сколько раз уменьшились площадь поверхности и объём куба?', None, None),
        ('В сосуде-конусе (вершиной вниз) жидкость налита до половины высоты, её объём 25 мл. Сколько миллилитров нужно долить, чтобы наполнить сосуд доверху?', None, None),
        ('Объём пирамиды равен 135. Плоскость, параллельная основанию, делит высоту в отношении $1 : 2$, считая от вершины. Найдите объём усечённой пирамиды.', None, None),
        ('★ Площади поверхностей двух подобных тел равны 16 и 36, объём меньшего тела равен 40. Найдите объём большего.', None, None),
    ]),
]

memo = ('<div class="memo"><div class="mt">Шпаргалка</div><div class="mg">' + ''.join(f'<div>{T(x)}</div>' for x in (
    '<b>Признаки:</b> два угла · две стороны и угол между ними · три стороны',
    '<b>Длины</b> — в $k$ раз, <b>площади</b> — в $k^2$, <b>объёмы</b> — в $k^3$',
    '<b>$MN ∥ AC$:</b> $△MBN ∼ △ABC$, $k = \\frac{BM}{BA}$',
    '<b>Высота из прямого угла:</b> $CH^2 = AH * HB$, $AC^2 = AH * AB$',
    '<b>Биссектриса:</b> $\\frac{AL}{LC} = \\frac{AB}{BC}$',
    '<b>Трапеция:</b> $△BOC ∼ △DOA$, $k = \\frac{AD}{BC}$',
)) + '</div></div>')

body = ('<div class="head"><div><div class="k">Домашнее задание · 8 и 10–11 класс</div><h1>Подобие</h1></div>'
        '<div class="who">Имя: ____________________<br>Дата: ________</div></div>' + memo)
n = 0
for title, col, items in parts:
    body += f'<h3 style="color:{col}">{title}</h3>'
    for text, fig, hint in items:
        n += 1
        body += task(n, col, text, fig, hint)

render(body, 'ДЗ — Подобие', '', 'dz-podobie.pdf', HW_CSS, footer=False)
print('dz ok')

ANS = [
    ('$NK = 15$, $MK = 17{,}5$', '$k = \\frac{10}{4} = 2{,}5$'),
    ('$12$', '$k^2 = \\frac{4}{25}$, $75 * \\frac{4}{25}$'),
    ('да: $△ABC ∼ △PQR$', '$∠B = 65° = ∠Q$, $∠R = 80° = ∠C$'),
    ('$12$', '$k = \\frac{5}{15} = \\frac{1}{3}$'),
    ('$8$ и $64$', '$k = \\frac{1}{3}$, $72 * \\frac{1}{9} = 8$'),
    ('$10$', '$CH^2 = 4 * 25$'),
    ('$8$', '$144 = x * 18$'),
    ('$AL = 5$, $LC = 7$', '$AL : LC = 10 : 14 = 5 : 7$'),
    ('$AO = 24$, $OC = 10$', '$AO : OC = 12 : 5$, $34 : 17 = 2$'),
    ('$49$', '$k = \\frac{5}{2}$; $S_{AOB} = S_{COD} = \\sqrt{4 * 25} = 10$; $4 + 25 + 20$'),
    ('$9$', '$k = \\frac{4}{12} = \\frac{1}{3}$, $81 * \\frac{1}{9}$'),
    ('в 9 и в 27 раз', '$k^2$ и $k^3$ при $k = 3$'),
    ('$175$', 'сосуд $25 * 8 = 200$ мл'),
    ('$130$', '$k = \\frac{1}{3}$, отсечённая $135 : 27 = 5$'),
    ('$135$', '$k^2 = \\frac{36}{16}$ ⇒ $k = 1{,}5$, $40 * 3{,}375$'),
]
rows = ''.join(f'<tr><td class="an">{k}</td><td class="aa">{T(x)}</td><td class="as">{T(h)}</td></tr>' for k, (x, h) in enumerate(ANS, 1))
ans = ('<div class="head"><div><div class="k">Для репетитора</div><h1>Ответы к ДЗ: подобие</h1></div></div>'
       f'<table class="a">{rows}</table>')
render(ans, 'Ответы — ДЗ Подобие', '', 'dz-podobie-otvety.pdf', HW_CSS +
       f'table.a{{border-collapse:collapse;width:100%}}table.a td{{padding:7px 6px;border-top:1px solid #eceae2;font-size:11pt;border-bottom:none}}'
       f'.an{{font-weight:700;color:{ORANGE};width:32px}}.aa{{font-weight:650;width:40%}}.as{{color:{MUT};font-size:10pt}}.m{{white-space:normal}}', footer=False)
print('answers ok')
