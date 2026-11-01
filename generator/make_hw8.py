import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "make_hw.py"), encoding="utf-8").read()
exec(src[: src.index("with sync_playwright() as p:")])  # CSSA, P, fr, task, colors
from playwright.sync_api import sync_playwright

blocks = [
    ("Часть 1. Формулы площадей", GREEN, [
        "Одна сторона прямоугольника 8&nbsp;см, периметр 34&nbsp;см. Найдите площадь прямоугольника.",
        "Площадь квадрата 81&nbsp;см². Найдите его периметр.",
        "Сторона параллелограмма 9, высота, проведённая к ней, 7. Найдите площадь параллелограмма.",
        "Сторона треугольника 16, высота, проведённая к ней, 5. Найдите площадь треугольника.",
        "Катеты прямоугольного треугольника 9 и 12. Найдите гипотенузу и площадь.",
    ]),
    ("Часть 2. Площади + теорема Пифагора", BLUE, [
        "Диагонали ромба 12 и 16. Найдите площадь ромба, его сторону и высоту.",
        "Основания трапеции 7 и 13, высота 6. Найдите площадь трапеции.",
        "Сторона прямоугольника 8, диагональ 17. Найдите площадь прямоугольника.",
        "Боковая сторона равнобедренного треугольника 13, основание 24. Найдите площадь треугольника.",
        "Стороны параллелограмма 12 и 8, высота, проведённая к большей стороне, 4. Найдите высоту, проведённую к меньшей стороне.",
    ]),
    ("Задачи со звёздочкой", VIOLET, [
        "★ Площадь прямоугольного треугольника 30, один из катетов 5. Найдите второй катет и гипотенузу.",
        "★ Площадь параллелограмма 48, его стороны 8 и 12. Найдите обе высоты параллелограмма.",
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
<div>Прямоугольник: S = {P('a')}{P('b')}</div><div>Параллелограмм: S = {P('a')}{P('h')}</div>
<div>Треугольник: S = {fr('1','2')}{P('a')}{P('h')}</div><div>Прямоуг. тр-к: S = {fr('1','2')}{P('a')}{P('b')}</div>
<div>Ромб: S = {fr('1','2')}{P('d')}<sub>1</sub>{P('d')}<sub>2</sub></div><div>Трапеция: S = {fr(P('a')+' + '+P('b'),'2')}{P('h')}</div>
<div>Пифагор: {P('c')}² = {P('a')}² + {P('b')}²</div></div></div>
<div class="hint" style="margin:2px 0 4px">К каждой задаче сделай чертёж и отметь на нём данные.</div>"""

html = f"""<html><head><meta charset="utf-8"><style>{CSSA}
.task{{padding:5px 0}}h2{{margin:8px 0 3px}}body{{font-size:11.5pt}}.memo{{padding:8px 14px}}</style></head><body>
<div class="head"><div><div class="k">Домашнее задание · 8 класс</div><h1>Площади фигур и теорема Пифагора</h1></div>
<div class="who">Имя: ____________________<br>Дата: ________</div></div>
{memo}{body}</body></html>"""

ANS = [
    ("1", "72 см²", "вторая сторона 17 − 8 = 9"),
    ("2", "36 см", "сторона √81 = 9"),
    ("3", "63", "9 · 7"),
    ("4", "40", "½ · 16 · 5"),
    ("5", "гипотенуза 15, S = 54", "√(81 + 144) = √225"),
    ("6", "S = 96, сторона 10, высота 9,6", "половинки 6 и 8; h = 96 : 10"),
    ("7", "60", "(7 + 13) : 2 · 6"),
    ("8", "120", "вторая сторона √(289 − 64) = 15"),
    ("9", "60", "высота √(169 − 144) = 5; ½ · 24 · 5"),
    ("10", "6", "S = 12 · 4 = 48; 48 : 8"),
    ("11", "катет 12, гипотенуза 13", "30 = ½ · 5 · b ⇒ b = 12"),
    ("12", "6 и 4", "48 : 8 = 6 (к стороне 8), 48 : 12 = 4 (к стороне 12)"),
]
rows = "".join(f"<tr><td class='an'>{a}</td><td class='aa'>{b}</td><td class='as'>{c}</td></tr>" for a, b, c in ANS)
ans_html = f"""<html><head><meta charset="utf-8"><style>{CSSA}
table.a{{border-collapse:collapse;width:100%;margin-top:6px}}table.a td{{padding:8px 6px;border-top:1px solid #eceae2;font-size:12pt}}
.an{{font-weight:700;color:{ORANGE};width:36px}}.aa{{font-weight:650;width:45%}}.as{{color:{MUTED};font-size:10.5pt}}</style></head><body>
<div class="head"><div><div class="k">Для репетитора</div><h1>Ответы к ДЗ: площади и Пифагор</h1></div></div>
<table class="a">{rows}</table></body></html>"""

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.set_content(html); pg.wait_for_timeout(200)
    pg.pdf(path=os.path.join(HERE, "ДЗ_площади_Пифагор_8класс.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
    pg.set_content(ans_html); pg.wait_for_timeout(200)
    pg.pdf(path=os.path.join(HERE, "ДЗ_площади_Пифагор_ответы.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
    b.close()
print("ok")
