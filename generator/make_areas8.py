import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "make_cards.py"), encoding="utf-8").read()
exec(src[: src.index("# ---------- figures ----------")])  # Fig, P, INK, MUTED
from playwright.sync_api import sync_playwright

GREEN, BLUE, VIOLET, ORANGE, RED = "#1f9d6b", "#2f6fe0", "#8a4fd8", "#e0782f", "#d64545"


def fr(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'


def fig(pts, draw, W=340, H=230, margin=36):
    F = Fig(pts, W=W, H=H, margin=margin)
    draw(F)
    return F.svg()


def L(F, name, dx, dy):
    F.label(name, name, dx, dy, size=26)


# ---------- figures ----------
def f_rect(F):
    F.poly("ABCD", fill=BLUE, opacity=0.10, sw=3)
    for v, a, b in (("A", "B", "D"), ("B", "C", "A"), ("C", "D", "B"), ("D", "A", "C")):
        F.right(v, a, b, s=11)
    F.side("A", "D", "a", off=20, size=24); F.side("A", "B", "b", off=20, size=24)

def f_par(F):
    F.poly(["A", "H", "B"], fill=ORANGE, opacity=0.25, sw=0, stroke="none")
    F.poly("ABCD", fill=BLUE, opacity=0.10, sw=3)
    F.line("B", "H", dash="7 6", sw=2.5, stroke=BLUE); F.right("H", "D", "B", s=11)
    F.poly(["D", "K", "C"], fill=ORANGE, opacity=0.25, sw=1.5, stroke=ORANGE, dash="5 5")
    F.side("A", "D", "a", off=20, size=24)
    F.text_at((3, 2.5), "h", dx=-14, size=24, color=BLUE, weight=700)
    for k in "ABCD": F.dot(k, r=3.5)
    L(F, "A", -16, -8); L(F, "D", 16, -8); L(F, "B", -6, 20); L(F, "C", 6, 20)

def f_tri(F):
    F.poly("ABC", fill=BLUE, opacity=0.10, sw=3)
    F.poly(["A", "C", "D", "B"], fill="none", sw=2, stroke=MUTED, dash="6 6")
    F.line("C", "H", dash="7 6", sw=2.5, stroke=BLUE); F.right("H", "B", "C", s=11)
    F.side("A", "B", "a", off=20, size=24)
    F.text_at((4, 2.5), "h", dx=-14, size=24, color=BLUE, weight=700)
    for k in "ABC": F.dot(k, r=3.5)
    L(F, "A", -16, -8); L(F, "B", 16, -8); L(F, "C", -4, 20)

def f_rt(F):
    F.poly("CAB", fill=BLUE, opacity=0.10, sw=3); F.right("C", "A", "B", s=12)
    F.side("C", "A", "a", off=20, size=24); F.side("C", "B", "b", off=20, size=24)
    F.poly(["A", "D", "B"], fill="none", sw=2, stroke=MUTED, dash="6 6")

def f_rh(F):
    F.poly("ABCD", fill=BLUE, opacity=0.10, sw=3)
    F.line("A", "C", dash="7 6", sw=2.5, stroke=BLUE); F.line("B", "D", dash="7 6", sw=2.5, stroke=BLUE)
    F.right("O", "C", "B", s=11)
    F.text_at((3, 0), "d₁", dy=-18, size=24, color=BLUE, weight=700)
    F.text_at((0, 1.4), "d₂", dx=20, size=24, color=BLUE, weight=700)
    F.poly(["A", "E", "G", "C"], fill="none", sw=2, stroke=MUTED, dash="6 6")

def f_trap(F):
    F.poly("ABCD", fill=BLUE, opacity=0.10, sw=3)
    F.line("B", "D", sw=2, stroke=ORANGE, dash="7 6")
    F.line("B", "H", dash="7 6", sw=2.5, stroke=BLUE); F.right("H", "D", "B", s=11)
    F.side("A", "D", "a", off=20, size=24); F.side("B", "C", "b", off=20, size=24)
    F.text_at((2, 2.5), "h", dx=-14, size=24, color=BLUE, weight=700)
    for k in "ABCD": F.dot(k, r=3.5)
    L(F, "A", -16, -8); L(F, "D", 16, -8); L(F, "B", -6, 20); L(F, "C", 6, 20)

def f_pyth(F):
    # square side a+b with a=3, b=4, inner square c
    F.poly(["P1", "P2", "P3", "P4"], fill="none", sw=3)
    for t in (("P1", "Q1", "Q4"), ("P2", "Q2", "Q1"), ("P3", "Q3", "Q2"), ("P4", "Q4", "Q3")):
        F.poly(list(t), fill=ORANGE, opacity=0.22, sw=2, stroke=ORANGE)
    F.poly(["Q1", "Q2", "Q3", "Q4"], fill=BLUE, opacity=0.12, sw=3, stroke=BLUE)
    F.side("P1", "Q1", "a", off=18, size=22); F.side("Q1", "P2", "b", off=18, size=22)
    F.side("P2", "Q2", "a", off=18, size=22); F.side("Q2", "P3", "b", off=18, size=22)
    F.text_at((3.5, 3.5), "c²", size=34, color=BLUE, weight=700)

def f_pyth_tri(F):
    F.poly("CAB", fill=GREEN, opacity=0.10, sw=3); F.right("C", "A", "B", s=13)
    F.side("C", "A", "a", off=20, size=26); F.side("C", "B", "b", off=20, size=26)
    F.side("A", "B", "c", off=20, size=26, color=GREEN, bold=True)
    for k in "ABC": F.dot(k, r=3.5)
    L(F, "A", 16, -8); L(F, "B", -6, 20); L(F, "C", -16, -8)


FIG_RECT = fig({"A": (0, 0), "D": (8, 0), "C": (8, 4.5), "B": (0, 4.5)}, f_rect)
FIG_PAR = fig({"A": (0, 0), "D": (8, 0), "B": (3, 4.5), "C": (11, 4.5), "H": (3, 0), "K": (11, 0)}, f_par)
FIG_TRI = fig({"A": (0, 0), "B": (9, 0), "C": (4, 5), "H": (4, 0), "D": (13, 5)}, f_tri)
FIG_RT = fig({"C": (0, 0), "A": (8, 0), "B": (0, 5), "D": (8, 5)}, f_rt)
FIG_RH = fig({"A": (-6, 0), "B": (0, 3), "C": (6, 0), "D": (0, -3), "O": (0, 0), "E": (-6, 3), "G": (6, 3)}, f_rh)
FIG_TRAP = fig({"A": (0, 0), "D": (11, 0), "B": (2, 5), "C": (7, 5), "H": (2, 0)}, f_trap)
FIG_PYTH = fig({"P1": (0, 0), "P2": (7, 0), "P3": (7, 7), "P4": (0, 7), "Q1": (3, 0), "Q2": (7, 3), "Q3": (4, 7), "Q4": (0, 4)}, f_pyth, W=300, H=300, margin=30)
FIG_PT = fig({"C": (0, 0), "A": (8, 0), "B": (0, 6)}, f_pyth_tri)


# ---------- building blocks ----------
def section(num, title, color, inner):
    return f'<section><h2><span class="sn" style="background:{color}">{num}</span>{title}</h2>{inner}</section>'

def theory(text, figure=None, formula=None):
    f = f'<div class="fig">{figure}</div>' if figure else ""
    fm = f'<div class="formula">{formula}</div>' if formula else ""
    return f'<div class="th"><div class="tt">{fm}{text}</div>{f}</div>'

def why(text):
    return f'<div class="why"><b>Почему так?</b> {text}</div>'

def example(cond, steps, ans):
    st = "".join(f"<li>{s}</li>" for s in steps)
    return f'<div class="exm"><div class="et">Пример</div><div class="ec">{cond}</div><ol>{st}</ol><div class="ea">Ответ: {ans}</div></div>'

def warn(items):
    li = "".join(f"<li>{i}</li>" for i in items)
    return f'<div class="warn"><div class="wt">Типичные ошибки</div><ul>{li}</ul></div>'


S = []

S.append(section(1, "Что такое площадь", ORANGE, theory(
    f"""Площадь показывает, сколько места фигура занимает на плоскости. Её измеряют квадратными единицами: 1&nbsp;см² — это площадь квадрата со стороной 1&nbsp;см.
<ul class="props"><li><b>Равные фигуры</b> имеют равные площади.</li>
<li><b>Аддитивность:</b> если фигуру разрезать на части, её площадь равна сумме площадей частей.</li>
<li>Площадь квадрата со стороной 1 равна 1.</li></ul>
<div class="units">1&nbsp;м² = 100&nbsp;дм² = 10&nbsp;000&nbsp;см² &nbsp;·&nbsp; 1&nbsp;см² = 100&nbsp;мм² &nbsp;·&nbsp; 1&nbsp;га = 10&nbsp;000&nbsp;м²</div>
<div class="hint">Аддитивность — главный инструмент: почти все формулы ниже получаются, если разрезать фигуру и переложить части.</div>""")))

S.append(section(2, "Прямоугольник и квадрат", BLUE,
    theory(f"Площадь прямоугольника равна произведению его соседних сторон. Квадрат — частный случай, у него обе стороны равны.",
           FIG_RECT, f"S = {P('a')} · {P('b')} &nbsp;&nbsp;&nbsp; S<sub>квадрата</sub> = {P('a')}²")
    + example("Периметр прямоугольника 30&nbsp;см, одна сторона 9&nbsp;см. Найдите площадь.",
              ["Полупериметр: 30 : 2 = 15 см — это сумма двух соседних сторон.", "Вторая сторона: 15 − 9 = 6 см.", "S = 9 · 6 = 54 см²."], "54&nbsp;см²")))

S.append(section(3, "Параллелограмм", BLUE,
    theory(f"""Площадь параллелограмма равна произведению стороны на высоту, проведённую к этой стороне.
<div class="hint">Высота — перпендикуляр из вершины к противоположной стороне (или её продолжению). Высота не равна боковой стороне!</div>""",
           FIG_PAR, f"S = {P('a')} · {P('h')}")
    + why(f"Отрежем треугольник {P('ABH')} и приложим его справа к стороне {P('CD')}. Получится прямоугольник с теми же основанием {P('a')} и высотой {P('h')}, а площадь не изменилась.")
    + example("Стороны параллелограмма 8 и 5, высота, проведённая к стороне 8, равна 3. Найдите высоту, проведённую к стороне 5.",
              ["S = 8 · 3 = 24.", f"Ту же площадь можно посчитать через другую сторону: 24 = 5 · {P('h')}<sub>2</sub>.", f"{P('h')}<sub>2</sub> = 24 : 5 = 4,8."], "4,8")))

S.append(section(4, "Треугольник", BLUE,
    theory(f"""Площадь треугольника равна половине произведения стороны на высоту, проведённую к этой стороне.""",
           FIG_TRI, f"S = {fr('1','2')} {P('a')} · {P('h')}")
    + why("Достроим треугольник до параллелограмма (пунктир). Два одинаковых треугольника составляют параллелограмм площадью a · h, значит один треугольник — половина.")
    + theory(f"""<b>Прямоугольный треугольник:</b> высота к одному катету — это другой катет. Поэтому площадь равна половине произведения катетов.
<div class="sub"><b>Полезные следствия</b><ul>
<li>Если у треугольников <b>равные высоты</b>, их площади относятся как основания.</li>
<li>Медиана делит треугольник на два треугольника <b>равной площади</b>.</li>
<li>Если угол одного треугольника равен углу другого, площади относятся как произведения сторон, заключающих эти углы.</li></ul></div>""",
           FIG_RT, f"S = {fr('1','2')} {P('a')} · {P('b')}")
    + example(f"В треугольнике {P('ABC')} сторона {P('AB')} = 12, высота к ней равна 5. Найдите высоту, проведённую к стороне {P('BC')} = 10.",
              ["S = ½ · 12 · 5 = 30.", f"30 = ½ · 10 · {P('h')} ⇒ 5{P('h')} = 30.", f"{P('h')} = 6."], "6")))

S.append(section(5, "Ромб", BLUE,
    theory(f"""Ромб — это параллелограмм, поэтому S = {P('a')} · {P('h')}. Но чаще удобнее формула через диагонали: площадь ромба равна половине произведения диагоналей.""",
           FIG_RH, f"S = {fr('1','2')} {P('d')}<sub>1</sub> · {P('d')}<sub>2</sub>")
    + why("Диагонали ромба перпендикулярны. Ромб занимает ровно половину прямоугольника со сторонами d₁ и d₂ (пунктир): четыре треугольника внутри и четыре таких же снаружи.")
    + example("Диагонали ромба равны 10 и 24. Найдите площадь и сторону ромба.",
              ["S = ½ · 10 · 24 = 120.", "Диагонали делятся пополам: половинки 5 и 12.", "Сторона — гипотенуза: √(5² + 12²) = √169 = 13."], "S = 120, сторона 13")))

S.append(section(6, "Трапеция", BLUE,
    theory(f"""Площадь трапеции равна произведению полусуммы оснований на высоту.
<div class="hint">Полусумма оснований — это средняя линия трапеции, поэтому S = средняя линия · высота.</div>""",
           FIG_TRAP, f"S = {fr(P('a')+' + '+P('b'), '2')} · {P('h')}")
    + why(f"Диагональ {P('BD')} делит трапецию на два треугольника с одинаковой высотой {P('h')}: S = ½{P('a')}{P('h')} + ½{P('b')}{P('h')} = ½({P('a')} + {P('b')}){P('h')}.")
    + example("Основания трапеции 6 и 14, высота 5. Найдите площадь.",
              ["Полусумма оснований: (6 + 14) : 2 = 10.", "S = 10 · 5 = 50."], "50")))

S.append(section(7, "Теорема Пифагора", GREEN,
    theory(f"""В прямоугольном треугольнике квадрат гипотенузы равен сумме квадратов катетов.
<div class="hint">Гипотенуза {P('c')} лежит напротив прямого угла и всегда самая длинная сторона.</div>
<div class="sub"><b>Как пользоваться</b><ul>
<li>Найти гипотенузу: {P('c')} = √({P('a')}² + {P('b')}²)</li>
<li>Найти катет: {P('a')} = √({P('c')}² − {P('b')}²)</li></ul></div>""",
           FIG_PT, f"{P('c')}² = {P('a')}² + {P('b')}²")
    + theory(f"""<b>Почему так? Доказательство через площади.</b> Возьмём квадрат со стороной {P('a')} + {P('b')} и разрежем его, как на рисунке: внутри квадрат со стороной {P('c')} и четыре одинаковых прямоугольных треугольника.
<div class="calc">({P('a')} + {P('b')})² = {P('c')}² + 4 · ½{P('a')}{P('b')}</div>
<div class="calc">{P('a')}² + 2{P('a')}{P('b')} + {P('b')}² = {P('c')}² + 2{P('a')}{P('b')}</div>
<div class="calc">{P('a')}² + {P('b')}² = {P('c')}²</div>""", FIG_PYTH)
    + theory(f"""<b>Обратная теорема.</b> Если квадрат одной стороны треугольника равен сумме квадратов двух других сторон, то треугольник прямоугольный.
<div class="sub"><b>Пифагоровы тройки</b> — целые стороны прямоугольных треугольников, их удобно помнить:
<div class="triples"><span>3, 4, 5</span><span>5, 12, 13</span><span>8, 15, 17</span><span>7, 24, 25</span><span>6, 8, 10</span></div>
<div class="hint">Тройка, умноженная на число, тоже подходит: 6, 8, 10 = (3, 4, 5) · 2. Треугольник 3, 4, 5 называют египетским.</div></div>""")
    + example("Катеты прямоугольного треугольника 9 и 12. Найдите гипотенузу.",
              ["c² = 9² + 12² = 81 + 144 = 225.", "c = √225 = 15."], "15")
    + example("Гипотенуза 17, один катет 8. Найдите второй катет и площадь.",
              ["b² = 17² − 8² = 289 − 64 = 225, b = 15.", "S = ½ · 8 · 15 = 60."], "катет 15, S = 60")
    + example("Является ли треугольник со сторонами 7, 8, 11 прямоугольным?",
              ["Проверяем самую длинную сторону: 11² = 121.", "7² + 8² = 49 + 64 = 113 ≠ 121."], "нет")))

S.append(section(8, "Пифагор + площади: главные приёмы", VIOLET,
    example("Боковая сторона равнобедренного треугольника 13, основание 10. Найдите площадь.",
            ["Высота к основанию — это и медиана: делит основание на 5 и 5.", "h² = 13² − 5² = 169 − 25 = 144, h = 12.", "S = ½ · 10 · 12 = 60."], "60")
    + example("Основания равнобедренной трапеции 8 и 20, боковая сторона 10. Найдите площадь.",
              ["Опустим высоты из вершин меньшего основания: по краям отрезаются кусочки (20 − 8) : 2 = 6.", "h² = 10² − 6² = 64, h = 8.", "S = (8 + 20) : 2 · 8 = 112."], "112")
    + example("Катеты прямоугольного треугольника 6 и 8. Найдите высоту, проведённую к гипотенузе.",
              ["Гипотенуза: √(36 + 64) = 10.", "S = ½ · 6 · 8 = 24.", "Та же площадь через гипотенузу: 24 = ½ · 10 · h ⇒ h = 4,8."], "4,8")
    + warn([f"Взять боковую сторону параллелограмма вместо высоты.",
            "Забыть ½ в формуле площади треугольника или ромба.",
            "В теореме Пифагора сложить квадраты, когда ищем катет (нужно вычитать).",
            "Посчитать c² и забыть извлечь корень.",
            "Перепутать единицы: площадь — в квадратных единицах (см², м²)."])))

TASKS = [
    ("Уровень A", GREEN, [
        "Одна сторона прямоугольника 6&nbsp;см, периметр 26&nbsp;см. Найдите площадь.",
        "Площадь квадрата 49&nbsp;см². Найдите его периметр.",
        "Сторона параллелограмма 12, высота, проведённая к ней, 5. Найдите площадь.",
        "Сторона треугольника 10, высота, проведённая к ней, 7. Найдите площадь.",
        "Катеты прямоугольного треугольника 6 и 8. Найдите гипотенузу и площадь.",
    ]),
    ("Уровень B", BLUE, [
        "Диагонали ромба 6 и 8. Найдите площадь, сторону и высоту ромба.",
        "Основания трапеции 5 и 11, высота 4. Найдите площадь.",
        "Сторона прямоугольника 5, диагональ 13. Найдите площадь.",
        "Боковая сторона равнобедренного треугольника 10, основание 12. Найдите площадь.",
        "Стороны параллелограмма 10 и 6, высота к большей стороне 3. Найдите высоту к меньшей стороне.",
        "Какие из треугольников прямоугольные: а) 9, 12, 15; б) 6, 7, 9; в) 10, 24, 26?",
    ]),
    ("Уровень C", VIOLET, [
        "Основания равнобедренной трапеции 7 и 13, боковая сторона 5. Найдите площадь.",
        "Найдите высоту и площадь равностороннего треугольника со стороной 6.",
        "Катеты прямоугольного треугольника 5 и 12. Найдите высоту, проведённую к гипотенузе.",
        "Диагональ квадрата равна 8. Найдите его площадь.",
        "Сторона ромба 10, одна из диагоналей 12. Найдите площадь ромба.",
    ]),
]
n = 0
tasks_html = ""
for lvl, col, items in TASKS:
    tasks_html += f'<h3 style="color:{col}">{lvl}</h3>'
    for t in items:
        n += 1
        tasks_html += f'<div class="task"><span class="n" style="background:{col}">{n}</span><div>{t}</div></div>'
S.append(f'<section><h2><span class="sn" style="background:{ORANGE}">✎</span>Задачи для самостоятельного решения</h2>{tasks_html}</section>')

SUMMARY = f"""<div class="sum"><div class="st">Все формулы на одной странице</div><table>
<tr><td>Прямоугольник</td><td>S = {P('a')}{P('b')}</td><td>Ромб</td><td>S = {fr('1','2')}{P('d')}<sub>1</sub>{P('d')}<sub>2</sub></td></tr>
<tr><td>Квадрат</td><td>S = {P('a')}²</td><td>Трапеция</td><td>S = {fr(P('a')+' + '+P('b'),'2')} · {P('h')}</td></tr>
<tr><td>Параллелограмм</td><td>S = {P('a')}{P('h')}</td><td>Теорема Пифагора</td><td>{P('c')}² = {P('a')}² + {P('b')}²</td></tr>
<tr><td>Треугольник</td><td>S = {fr('1','2')}{P('a')}{P('h')}</td><td>Прямоугольный треугольник</td><td>S = {fr('1','2')}{P('a')}{P('b')}</td></tr></table></div>"""

CSS_DOC = f"""
@page{{size:A4;margin:13mm 14mm 16mm}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Inter,sans-serif;color:{INK};font-size:11.5pt;line-height:1.5;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
i.m{{font-family:'Latin Modern Roman',serif;font-style:italic;font-size:1.12em}}
sub{{font-size:.65em}}
.fr{{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;margin:0 3px;line-height:1.1;font-size:.92em}}
.fr>span:first-child{{border-bottom:1.5px solid currentColor;padding:0 4px 2px}}.fr>span:last-child{{padding-top:2px}}
.cover{{border-bottom:3px solid {ORANGE};padding-bottom:10px;margin-bottom:12px}}
.k{{font-size:9.5pt;font-weight:600;color:{ORANGE};letter-spacing:.06em;text-transform:uppercase}}
h1{{font-size:24pt;font-weight:750;line-height:1.1;margin-top:3px}}
.toc{{font-size:10pt;color:{MUTED};margin-top:6px}}
section{{margin-top:16px}}
.pb{{break-before:page}}
h2{{display:flex;align-items:center;gap:10px;font-size:15pt;font-weight:750;margin-bottom:8px;break-after:avoid}}
h3{{font-size:12pt;font-weight:700;margin:12px 0 4px;break-after:avoid}}
.sn{{width:28px;height:28px;border-radius:8px;color:#fff;font-size:12pt;display:flex;align-items:center;justify-content:center;flex:none}}
.th{{display:flex;gap:16px;align-items:center;margin-bottom:8px;break-inside:avoid}}
.tt{{flex:1}}
.fig{{flex:none;width:210px}}.fig svg{{width:210px;height:auto;display:block}}
.formula{{display:table;font-size:15pt;font-weight:700;background:#eef3fd;border-radius:8px;padding:5px 14px;margin-bottom:8px}}
ul{{padding-left:20px}}li{{margin:2px 0}}
.props{{margin:6px 0}}
.units{{font-size:10.5pt;font-weight:600;background:#fbf6ef;border-radius:8px;padding:6px 10px;margin:6px 0}}
.hint{{font-size:10pt;color:{MUTED};margin-top:4px}}
.sub{{margin-top:8px}}
.why{{background:#fbf6ef;border-left:4px solid {ORANGE};border-radius:0 8px 8px 0;padding:7px 12px;margin:6px 0 10px;font-size:10.8pt;break-inside:avoid}}
.why b{{color:{ORANGE}}}
.exm{{border:1.5px solid #e3e6ef;border-radius:10px;padding:8px 14px 9px;margin:8px 0;break-inside:avoid}}
.et{{font-size:9pt;font-weight:700;color:{GREEN};text-transform:uppercase;letter-spacing:.06em}}
.ec{{font-weight:600;margin:2px 0 4px}}
.exm ol{{padding-left:20px;font-size:10.8pt}}
.ea{{font-weight:700;color:{GREEN};margin-top:3px}}
.calc{{font-weight:600;font-size:12pt;margin:3px 0 0 10px}}
.triples{{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 2px}}
.triples span{{background:#e8f6ef;color:{GREEN};font-weight:700;border-radius:20px;padding:2px 12px;font-size:10.8pt}}
.warn{{background:#fdf0f0;border-radius:10px;padding:8px 14px;margin:10px 0;break-inside:avoid}}
.wt{{font-size:9pt;font-weight:700;color:{RED};text-transform:uppercase;letter-spacing:.06em;margin-bottom:2px}}
.warn ul{{font-size:10.8pt}}
.task{{display:flex;gap:12px;align-items:flex-start;padding:7px 0;border-top:1px solid #eceae2;break-inside:avoid}}
.n{{flex:none;width:26px;height:26px;border-radius:7px;color:#fff;font-weight:700;font-size:10.5pt;display:flex;align-items:center;justify-content:center}}
.sum{{margin-top:22px;break-inside:avoid;background:#fff;border:2px solid {ORANGE};border-radius:14px;padding:14px 18px}}
.sum .st{{font-size:15pt;font-weight:750;margin-bottom:10px}}
.sum table{{border-collapse:collapse;width:100%}}
.sum td{{padding:10px 8px;border-top:1px solid #eceae2;font-size:12pt}}
.sum td:nth-child(odd){{color:{MUTED};width:22%}}.sum td:nth-child(even){{font-weight:700;font-size:13pt}}
"""

html = f"""<html><head><meta charset="utf-8"><style>{CSS_DOC}</style></head><body>
<div class="cover"><div class="k">Геометрия · 8 класс · конспект</div><h1>Площади фигур и теорема Пифагора</h1>
<div class="toc">1 Что такое площадь · 2 Прямоугольник · 3 Параллелограмм · 4 Треугольник · 5 Ромб · 6 Трапеция · 7 Теорема Пифагора · 8 Главные приёмы · Задачи · Шпаргалка</div></div>
{''.join(S)}{SUMMARY}</body></html>"""

ANS = [
    ("1", "42 см²", "вторая сторона 13 − 6 = 7"), ("2", "28 см", "сторона 7"), ("3", "60", "12 · 5"), ("4", "35", "½ · 10 · 7"),
    ("5", "гипотенуза 10, S = 24", "√(36 + 64)"),
    ("6", "S = 24, сторона 5, высота 4,8", "половинки 3 и 4; h = 24 : 5"), ("7", "32", "(5 + 11) : 2 · 4"),
    ("8", "60", "вторая сторона √(169 − 25) = 12"), ("9", "48", "высота √(100 − 36) = 8"),
    ("10", "5", "S = 30; 30 : 6"), ("11", "а) и в)", "81 + 144 = 225; 100 + 576 = 676; 36 + 49 ≠ 81"),
    ("12", "40", "кусочки по 3, высота 4; (7 + 13) : 2 · 4"), ("13", "h = 3√3, S = 9√3", "h² = 36 − 9 = 27"),
    ("14", "60/13", "гипотенуза 13, S = 30; 30 = ½ · 13 · h"), ("15", "32", "квадрат — ромб: ½ · 8 · 8"),
    ("16", "96", "половинки 6 и √(100 − 36) = 8; диагонали 12 и 16"),
]
rows = "".join(f"<tr><td class='an'>{a}</td><td class='aa'>{b}</td><td class='as'>{c}</td></tr>" for a, b, c in ANS)
ans_html = f"""<html><head><meta charset="utf-8"><style>{CSS_DOC}
table.a{{border-collapse:collapse;width:100%;margin-top:6px}}table.a td{{padding:8px 6px;border-top:1px solid #eceae2;font-size:12pt}}
.an{{font-weight:700;color:{ORANGE};width:36px}}.aa{{font-weight:650;width:45%}}.as{{color:{MUTED};font-size:10.5pt}}</style></head><body>
<div class="cover"><div class="k">Для репетитора</div><h1>Ответы: площади и теорема Пифагора</h1></div>
<table class="a">{rows}</table></body></html>"""

FOOTER = f'<div style="width:100%;font-family:Inter,sans-serif;font-size:8pt;color:{MUTED};padding:0 14mm;display:flex;justify-content:space-between"><span>Площади фигур и теорема Пифагора · 8 класс</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.set_content(html); pg.wait_for_timeout(250)
    pg.pdf(path=os.path.join(HERE, "Площади_и_Пифагор_8класс.pdf"), format="A4", print_background=True, prefer_css_page_size=True,
           display_header_footer=True, header_template="<span></span>", footer_template=FOOTER)
    pg.set_content(ans_html); pg.wait_for_timeout(200)
    pg.pdf(path=os.path.join(HERE, "Площади_и_Пифагор_ответы.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
    b.close()
print("ok")
