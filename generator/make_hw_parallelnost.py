#!/usr/bin/env python3
"""ДЗ «Параллельность прямых» (часть 1 — 7 класс, часть 2 — 10 класс) и ответы. Нужны konspekt_lib.py и par_figs.py."""
from konspekt_lib import *
from par_figs import *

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
    ('Часть 1. Параллельные прямые на плоскости (7 класс)', GREEN, [
        ('Один из углов, образованных при пересечении двух параллельных прямых секущей, равен $128°$. Найдите остальные семь углов.', None, None),
        ('При пересечении двух параллельных прямых секущей один из односторонних углов на $40°$ меньше другого. Найдите эти углы.', None, None),
        ('Прямые $a$ и $b$ пересечены секущей, накрест лежащие углы равны $2x + 15°$ и $3x - 20°$. При каком $x$ прямые параллельны? Найдите эти углы.', None, None),
        ('Односторонние углы при параллельных прямых и секущей относятся как $5 : 13$. Найдите их.', None, None),
        ('Прямые $a$ и $b$ параллельны. Найдите угол $x$.', fig_zigzag('28°', '44°', 'x', 170, 160), 'Проведи через точку $C$ прямую, параллельную $a$.'),
        ('В треугольнике $ABC$ $∠A = 46°$, $∠B = 78°$. Через вершину $C$ проведена прямая, параллельная $AB$. Найдите углы, которые она образует со сторонами $CA$ и $CB$, и угол $C$ треугольника.', None, None),
        ('Отрезки $AC$ и $BD$ пересекаются в точке $O$, $AB ∥ CD$, $∠BAO = 35°$, $∠ABO = 65°$. Найдите $∠AOB$ и $∠OCD$.', None, None),
        ('В параллелограмме $ABCD$ биссектриса угла $A$ пересекает сторону $BC$ в точке $K$, $BK = 9$, $KC = 4$. Найдите периметр параллелограмма.', fig_pgram('9', '4', hint=False), None),
        ('★ $BD$ — биссектриса треугольника $ABC$. Через точку $D$ проведена прямая, параллельная $BC$, она пересекает $AB$ в точке $E$. Докажите, что треугольник $BDE$ равнобедренный.', None, None),
    ]),
    ('Часть 2. Прямые в пространстве (10 класс)', PURPLE, [
        ('Куб $ABCDA_1B_1C_1D_1$. Определите взаимное расположение прямых: а) $AD$ и $B_1C_1$; б) $AB$ и $CC_1$; в) $A_1C$ и $AC_1$; г) $BD$ и $A_1C_1$.', fig_cube(w=165, h=140), None),
        ('В кубе $ABCDA_1B_1C_1D_1$ найдите угол между прямыми $BB_1$ и $AD$.', None, None),
        ('В кубе $ABCDA_1B_1C_1D_1$ найдите угол между прямыми $AD_1$ и $BC$.', None, None),
        ('В кубе $ABCDA_1B_1C_1D_1$ найдите угол между прямыми $A_1B$ и $B_1D_1$.', None, 'Замени $A_1B$ на параллельную ей диагональ другой грани.'),
        ('В тетраэдре $DABC$ точки $M$ и $N$ — середины рёбер $DA$ и $DB$, $AB = 18$. Найдите $MN$. Каково взаимное расположение прямых $MN$ и $AB$? А прямых $MN$ и $DC$?', None, None),
        ('★ Все рёбра правильной четырёхугольной пирамиды $SABCD$ равны 6; $K$ и $L$ — середины рёбер $SA$ и $SB$. Найдите длину $KL$ и угол между прямыми $KL$ и $SC$.', fig_pyramid(), None),
    ]),
]

memo = ('<div class="memo"><div class="mt">Шпаргалка</div><div class="mg">' + ''.join(f'<div>{T(x)}</div>' for x in (
    '<b>При $a ∥ b$:</b> накрест лежащие и соответственные углы равны',
    '<b>При $a ∥ b$:</b> односторонние углы в сумме $180°$',
    '<b>Признак:</b> то же самое в обратную сторону ⇒ $a ∥ b$',
    '<b>В пространстве:</b> пересекаются, параллельны или скрещиваются',
    '<b>Угол между скрещивающимися:</b> перенести одну прямую параллельно',
    '<b>Средняя линия</b> параллельна стороне и равна её половине',
)) + '</div></div>')

body = ('<div class="head"><div><div class="k">Домашнее задание · 7 и 10 класс</div><h1>Параллельность прямых</h1></div>'
        '<div class="who">Имя: ____________________<br>Дата: ________</div></div>' + memo)
n = 0
for title, col, items in parts:
    body += f'<h3 style="color:{col}">{title}</h3>'
    for text, fig, hint in items:
        n += 1
        body += task(n, col, text, fig, hint)

render(body, 'ДЗ — Параллельность прямых', '', 'dz-parallelnost.pdf', HW_CSS, footer=False)
print('dz ok')

ANS = [
    ('четыре по $128°$, четыре по $52°$', 'углы двух величин: $α$ и $180° - α$'),
    ('$70°$ и $110°$', '$x + x + 40° = 180°$'),
    ('$x = 35$, углы по $85°$', 'накрест лежащие равны: $2x + 15 = 3x - 20$'),
    ('$50°$ и $130°$', '$5x + 13x = 180°$, $x = 10°$'),
    ('$72°$', '$28° + 44°$, третья параллельная через $C$'),
    ('$46°$ и $78°$; $∠C = 56°$', 'накрест лежащие с $∠A$ и $∠B$'),
    ('$∠AOB = 80°$, $∠OCD = 35°$', '$180° - 35° - 65°$; $∠OCD = ∠BAO$ (накрест при $AB ∥ CD$)'),
    ('$44$', '$AB = BK = 9$, $BC = 13$'),
    ('доказательство', '$∠EDB = ∠DBC$ (накрест при $ED ∥ BC$) $= ∠EBD$ ⇒ $EB = ED$'),
    ('а) параллельны; б) скрещиваются; в) пересекаются; г) скрещиваются', 'а) $AD ∥ BC ∥ B_1C_1$; в) диагонали прямоугольника $AA_1C_1C$; г) $BD ∥ B_1D_1$, а $B_1D_1$ пересекает $A_1C_1$'),
    ('$90°$', '$AD ∥ BC$, $BB_1 ⊥ BC$'),
    ('$45°$', '$BC ∥ AD$, $∠D_1AD = 45°$'),
    ('$60°$', '$A_1B ∥ D_1C$, $△B_1D_1C$ равносторонний'),
    ('$9$; $MN ∥ AB$; $MN$ и $DC$ скрещиваются', 'средняя линия $△DAB$; $DC$ пересекает плоскость $DAB$ в точке $D$, не лежащей на $MN$'),
    ('$KL = 3$, угол $60°$', '$KL ∥ AB ∥ DC$, $△SDC$ равносторонний'),
]
rows = ''.join(f'<tr><td class="an">{k}</td><td class="aa">{T(x)}</td><td class="as">{T(h)}</td></tr>' for k, (x, h) in enumerate(ANS, 1))
ans = ('<div class="head"><div><div class="k">Для репетитора</div><h1>Ответы к ДЗ: параллельность прямых</h1></div></div>'
       f'<table class="a">{rows}</table>')
render(ans, 'Ответы — ДЗ Параллельность прямых', '', 'dz-parallelnost-otvety.pdf', HW_CSS +
       f'table.a{{border-collapse:collapse;width:100%}}table.a td{{padding:7px 6px;border-top:1px solid #eceae2;font-size:11pt;border-bottom:none}}'
       f'.an{{font-weight:700;color:{ORANGE};width:32px}}.aa{{font-weight:650;width:40%}}.as{{color:{MUT};font-size:10pt}}.m{{white-space:normal}}', footer=False)
print('answers ok')
