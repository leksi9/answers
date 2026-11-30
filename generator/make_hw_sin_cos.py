#!/usr/bin/env python3
"""ДЗ «Теоремы синусов и косинусов» (часть 1 — 9 класс, часть 2 — 10–11 класс) и ответы. Нужны konspekt_lib.py, par_figs.py, sc_figs.py."""
from konspekt_lib import *
from par_figs import *
from sc_figs import *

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
    ('Часть 1. Решение треугольников (9 класс)', GREEN, [
        ('Найдите значение выражения $2\\cos 120° + \\sqrt{2}\\sin 135°$.', None, None),
        ('Две стороны треугольника равны 8 и 9, угол между ними $30°$. Найдите площадь треугольника.', None, None),
        ('В треугольнике $ABC$ $AB = 12$, $∠C = 30°$. Найдите радиус описанной окружности.', None, None),
        ('В треугольнике $ABC$ $∠A = 45°$, $∠B = 60°$, $BC = 4\\sqrt{2}$. Найдите $AC$.', None, 'Сторона делится на синус противолежащего угла.'),
        ('Две стороны треугольника равны 5 и 3, угол между ними $120°$. Найдите третью сторону.', None, 'Не потеряй знак: $\\cos 120° = -\\frac{1}{2}$.'),
        ('Стороны треугольника равны 7, 15 и 13. Найдите угол, лежащий против стороны 13.', None, None),
        ('Определите вид треугольника со сторонами 5, 7 и 9.', None, None),
        ('Стороны параллелограмма равны 3 и 5, один из углов равен $120°$. Найдите диагонали параллелограмма.', fig_pgram_diag(), None),
        ('Стороны треугольника $a = 5$, $b = 7$, $c = 6$. Найдите медиану, проведённую к стороне $c$.', None, None),
        ('★ Стороны треугольника $ABC$ равны $AB = 5$, $BC = 6$, $AC = 7$. Найдите $\\cos B$ и площадь треугольника.', None, 'Найди $\\cos B$, затем $\\sin B = \\sqrt{1 - \\cos^2 B}$.'),
    ]),
    ('Часть 2. Углы в пространстве (10–11 класс)', PURPLE, [
        ('В правильной треугольной пирамиде $SABC$ сторона основания равна 8, боковое ребро равно 5. Найдите косинус угла $ASB$.', None, None),
        ('В правильной четырёхугольной пирамиде $SABCD$ $AB = 4$, $SA = 3$. Найдите косинус угла между прямыми $SB$ и $AD$.', fig_pyr4(160, 140, ('S', 'B', 'C')), 'Замени $AD$ на параллельную ей прямую $BC$.'),
        ('В кубе $ABCDA_1B_1C_1D_1$ точка $M$ — середина ребра $BB_1$. Найдите косинус угла между прямыми $AM$ и $D_1C$.', None, '$D_1C ∥ A_1B$.'),
        ('В прямоугольном параллелепипеде $ABCDA_1B_1C_1D_1$ $AB = AD = 2$, $AA_1 = 1$. Найдите косинус угла между прямыми $BD_1$ и $B_1D$.', None, None),
        ('★ В правильной треугольной призме $ABCA_1B_1C_1$ сторона основания равна 1, боковое ребро равно $\\sqrt{2}$. Найдите угол между прямыми $AB_1$ и $BC_1$.', None, None),
    ]),
]

memo = ('<div class="memo"><div class="mt">Шпаргалка</div><div class="mg">' + ''.join(f'<div>{T(x)}</div>' for x in (
    '<b>Тупой угол:</b> $\\sin(180° - α) = \\sin α$, $\\cos(180° - α) = -\\cos α$',
    '<b>Площадь:</b> $S = \\frac{1}{2}ab \\sin C$',
    '<b>Синусов:</b> $\\frac{a}{\\sin A} = \\frac{b}{\\sin B} = \\frac{c}{\\sin C} = 2R$',
    '<b>Косинусов:</b> $c^2 = a^2 + b^2 - 2ab \\cos C$',
    '<b>Медиана:</b> $m_c^2 = \\frac{2a^2 + 2b^2 - c^2}{4}$',
    '<b>Угол между прямыми:</b> от $0°$ до $90°$, косинус берём по модулю',
)) + '</div></div>')

body = ('<div class="head"><div><div class="k">Домашнее задание · 9 и 10–11 класс</div><h1>Теоремы синусов и косинусов</h1></div>'
        '<div class="who">Имя: ____________________<br>Дата: ________</div></div>' + memo)
n = 0
for title, col, items in parts:
    body += f'<h3 style="color:{col}">{title}</h3>'
    for text, fig, hint in items:
        n += 1
        body += task(n, col, text, fig, hint)

render(body, 'ДЗ — Теоремы синусов и косинусов', '', 'dz-sinusy-kosinusy.pdf', HW_CSS, footer=False)
print('dz ok')

ANS = [
    ('$0$', '$2 * (-\\frac{1}{2}) + \\sqrt{2} * \\frac{\\sqrt{2}}{2} = -1 + 1$'),
    ('$18$', '$\\frac{1}{2} * 8 * 9 * \\frac{1}{2}$'),
    ('$12$', '$2R = \\frac{12}{\\sin 30°} = 24$'),
    ('$4\\sqrt{3}$', '$AC = \\frac{BC \\sin B}{\\sin A} = \\frac{4\\sqrt{2} * \\frac{\\sqrt{3}}{2}}{\\frac{\\sqrt{2}}{2}}$'),
    ('$7$', '$25 + 9 + 15 = 49$'),
    ('$60°$', '$\\cos = \\frac{49 + 225 - 169}{210} = \\frac{1}{2}$'),
    ('тупоугольный', '$81 > 25 + 49$'),
    ('$7$ и $\\sqrt{19}$', '$34 ± 15$'),
    ('$2\\sqrt{7}$', '$m^2 = \\frac{50 + 98 - 36}{4} = 28$'),
    ('$\\cos B = \\frac{1}{5}$, $S = 6\\sqrt{6}$', '$\\sin B = \\frac{2\\sqrt{6}}{5}$, $S = \\frac{1}{2} * 5 * 6 * \\sin B$'),
    ('$-\\frac{7}{25}$', '$\\frac{25 + 25 - 64}{50}$ — угол $ASB$ тупой'),
    ('$\\frac{2}{3}$', '$AD ∥ BC$, $\\cos ∠SBC = \\frac{9 + 16 - 9}{24}$'),
    ('$\\frac{\\sqrt{10}}{10}$', '$D_1C ∥ A_1B$; векторы $(1; 0; \\frac{1}{2})$ и $(1; 0; -1)$: $\\cos = \\frac{\\frac{1}{2}}{\\frac{\\sqrt{5}}{2} * \\sqrt{2}}$'),
    ('$\\frac{7}{9}$', 'диагонали прямоугольника $BB_1D_1D$ ($2\\sqrt{2} × 1$) по 3; $\\cos = \\frac{2{,}25 + 2{,}25 - 1}{4{,}5}$'),
    ('$60°$', '$AB_1 = BC_1 = \\sqrt{3}$, скалярное произведение $\\frac{3}{2}$: $\\cos = \\frac{1}{2}$'),
]
rows = ''.join(f'<tr><td class="an">{k}</td><td class="aa">{T(x)}</td><td class="as">{T(h)}</td></tr>' for k, (x, h) in enumerate(ANS, 1))
ans = ('<div class="head"><div><div class="k">Для репетитора</div><h1>Ответы к ДЗ: теоремы синусов и косинусов</h1></div></div>'
       f'<table class="a">{rows}</table>')
render(ans, 'Ответы — ДЗ Теоремы синусов и косинусов', '', 'dz-sinusy-kosinusy-otvety.pdf', HW_CSS +
       f'table.a{{border-collapse:collapse;width:100%}}table.a td{{padding:7px 6px;border-top:1px solid #eceae2;font-size:11pt;border-bottom:none}}'
       f'.an{{font-weight:700;color:{ORANGE};width:32px}}.aa{{font-weight:650;width:40%}}.as{{color:{MUT};font-size:10pt}}.m{{white-space:normal}}', footer=False)
print('answers ok')
