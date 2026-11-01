import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "make_hw.py"), encoding="utf-8").read()
exec(src[: src.index("with sync_playwright() as p:")])  # CSSA, P, fr, task, colors
from playwright.sync_api import sync_playwright

blocks = [
    ("Часть 1. Свойства фигур", GREEN, [
        "Один из углов параллелограмма равен 52°. Найдите остальные углы.",
        "Периметр параллелограмма 40, одна его сторона на 4 больше другой. Найдите стороны параллелограмма.",
        f"Диагонали прямоугольника {P('ABCD')} пересекаются в точке {P('O')}, {P('AC')}&nbsp;=&nbsp;14. Найдите {P('BO')}.",
        f"Диагональ прямоугольника образует со стороной угол 35°. Найдите острый угол между диагоналями.",
        f"В ромбе {P('ABCD')} угол {P('A')} равен 70°. Найдите угол {P('ABD')}.",
        "Угол при основании равнобедренной трапеции равен 65°. Найдите остальные углы трапеции.",
        f"Биссектриса угла {P('A')} параллелограмма {P('ABCD')} пересекает сторону {P('BC')} в точке {P('K')}, {P('BK')}&nbsp;=&nbsp;6, {P('KC')}&nbsp;=&nbsp;4. Найдите периметр параллелограмма.",
    ]),
    ("Часть 2. Площади и теорема Пифагора", BLUE, [
        "Стороны прямоугольника относятся как 3&nbsp;:&nbsp;5, периметр равен 48. Найдите площадь.",
        "Стороны параллелограмма равны 10 и 6, острый угол 30°. Найдите площадь параллелограмма.",
        "Периметр ромба равен 52, одна из диагоналей 24. Найдите площадь ромба.",
        "Основания равнобедренной трапеции 10 и 22, боковая сторона 10. Найдите площадь трапеции.",
        "Гипотенуза прямоугольного треугольника 26, один из катетов 10. Найдите площадь треугольника.",
        "Боковая сторона равнобедренного треугольника 25, основание 14. Найдите площадь треугольника.",
        "Диагональ квадрата равна 10. Найдите его площадь.",
    ]),
    ("Задачи со звёздочкой", VIOLET, [
        "★ Площадь ромба 24, одна из диагоналей 6. Найдите сторону и высоту ромба.",
        "★ Основания прямоугольной трапеции 6 и 11, большая боковая сторона 13. Найдите площадь трапеции.",
    ]),
]

n = 0
body = ""
for t, c, items in blocks:
    body += f'<h2 style="color:{c}">{t}</h2>'
    for it in items:
        n += 1
        body += task(n, c, it)

memo = f"""<div class="memo" style="grid-template-columns:1fr"><div class="mt">Шпаргалка</div>
<div class="mg" style="grid-template-columns:repeat(3,auto);justify-content:space-between;white-space:nowrap">
<div>Параллелограмм: S = {P('a')}{P('h')}</div><div>Треугольник: S = {fr('1','2')}{P('a')}{P('h')}</div><div>Ромб: S = {fr('1','2')}{P('d')}<sub>1</sub>{P('d')}<sub>2</sub></div>
<div>Трапеция: S = {fr(P('a')+' + '+P('b'),'2')}{P('h')}</div><div>Прямоуг. тр-к: S = {fr('1','2')}{P('a')}{P('b')}</div><div>Пифагор: {P('c')}² = {P('a')}² + {P('b')}²</div></div>
<div class="hint" style="margin-top:6px">Вспомни свойства: у параллелограмма противоположные стороны и углы равны, диагонали делятся пополам; у прямоугольника диагонали равны; у ромба диагонали перпендикулярны и делят углы пополам.</div></div>
<div class="hint" style="margin:2px 0 4px">К каждой задаче сделай чертёж и отметь на нём данные.</div>"""

html = f"""<html><head><meta charset="utf-8"><style>{CSSA}
.task{{padding:3px 0}}h2{{margin:6px 0 2px;font-size:12pt}}body{{font-size:10.8pt;line-height:1.38}}.memo{{padding:7px 12px}}.n{{width:24px;height:24px;font-size:10pt}}.head{{margin-bottom:8px}}</style></head><body>
<div class="head"><div><div class="k">Домашнее задание · 8 класс</div><h1>Свойства фигур и площади</h1></div>
<div class="who">Имя: ____________________<br>Дата: ________</div></div>
{memo}{body}</body></html>"""

ANS = [
    ("1", "52°, 128°, 52°, 128°", "соседние углы в сумме 180°"),
    ("2", "8 и 12", "x + (x + 4) = 20"),
    ("3", "7", "диагонали равны и делятся пополам"),
    ("4", "70°", "△AOB равнобедренный: ∠AOB = 180° − 2 · 35° = 110°, острый — 70°"),
    ("5", "55°", "∠B = 180° − 70° = 110°, диагональ ромба делит угол пополам"),
    ("6", "65°, 115°, 115°", "углы при основании равны, у боковой стороны в сумме 180°"),
    ("7", "32", "△ABK равнобедренный (накрест лежащие углы): AB = BK = 6, BC = 10"),
    ("8", "135", "3x + 5x = 24 ⇒ x = 3; стороны 9 и 15"),
    ("9", "30", "высота — катет против 30°: 6 · ½ = 3; S = 10 · 3"),
    ("10", "120", "сторона 13; половинки диагоналей 12 и 5; d₂ = 10"),
    ("11", "128", "(22 − 10) : 2 = 6; h = √(100 − 36) = 8; S = 16 · 8"),
    ("12", "120", "второй катет √(676 − 100) = 24; ½ · 10 · 24"),
    ("13", "168", "h = √(625 − 49) = 24; ½ · 14 · 24"),
    ("14", "50", "квадрат — ромб: ½ · 10 · 10"),
    ("15", "сторона 5, высота 4,8", "d₂ = 2 · 24 : 6 = 8; половинки 3 и 4; h = 24 : 5"),
    ("16", "102", "h = √(169 − 25) = 12; (6 + 11) : 2 · 12"),
]
rows = "".join(f"<tr><td class='an'>{a}</td><td class='aa'>{b}</td><td class='as'>{c}</td></tr>" for a, b, c in ANS)
ans_html = f"""<html><head><meta charset="utf-8"><style>{CSSA}
table.a{{border-collapse:collapse;width:100%;margin-top:6px}}table.a td{{padding:8px 6px;border-top:1px solid #eceae2;font-size:12pt}}
.an{{font-weight:700;color:{ORANGE};width:36px}}.aa{{font-weight:650;width:38%}}.as{{color:{MUTED};font-size:10.5pt}}</style></head><body>
<div class="head"><div><div class="k">Для репетитора</div><h1>Ответы к ДЗ: свойства фигур и площади</h1></div></div>
<table class="a">{rows}</table></body></html>"""

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.set_content(html); pg.wait_for_timeout(200)
    pg.pdf(path=os.path.join(HERE, "ДЗ_свойства_фигур_площади.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
    pg.set_content(ans_html); pg.wait_for_timeout(200)
    pg.pdf(path=os.path.join(HERE, "ДЗ_свойства_фигур_площади_ответы.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
    b.close()
print("ok")
