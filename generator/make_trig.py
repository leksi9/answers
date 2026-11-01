import math, os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "make_cards.py"), encoding="utf-8").read()
exec(src[: src.index("# ---------- figures ----------")])  # Fig, P, CSS, task_page, INK, MUTED, SECTIONS

from playwright.sync_api import sync_playwright

OUT = os.path.join(HERE, "trig_cards")
os.makedirs(OUT, exist_ok=True)

SECTIONS.clear()
SECTIONS.update({
    "Теория": "#e0782f",
    "Определения": "#1f9d6b",
    "Значения и тождества": "#2f6fe0",
    "Применение в геометрии": "#8a4fd8",
})
G, B_, V, O_ = SECTIONS["Определения"], SECTIONS["Значения и тождества"], SECTIONS["Применение в геометрии"], SECTIONS["Теория"]
FOOT = "Тригонометрия для геометрии · подготовка"
globals()["FOOT"] = FOOT

CSS += """
.fr{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;margin:0 6px;line-height:1.1}
.fr>span:first-child{border-bottom:3px solid currentColor;padding:0 8px 4px}
.fr>span:last-child{padding-top:4px}
.calc{display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%%;gap:34px;font-size:60px;font-weight:600;padding:40px}
.calc .small{font-size:32px;font-weight:500;color:%s}
.fill{display:grid;grid-template-columns:auto auto;gap:26px 44px;font-size:52px;font-weight:600;align-items:center}
.fill .q{color:var(--acc)}
""" % MUTED
globals()["CSS"] = CSS


def fr(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'


def circle(F, c, r, stroke=INK, sw=3, dash=None):
    x, y = F.T(c)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    F.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*F.s:.1f}" fill="none" stroke="{stroke}" stroke-width="{sw}"{d}/>')


# ---------- theory cards ----------
def page(acc, tag, title, body, extra_css=""):
    return f"""<html><head><meta charset="utf-8"><style>{CSS}
.card{{padding-top:64px}}
h1{{font-size:60px;font-weight:700;margin:16px 0 30px}}
.box{{background:#fff;border-radius:26px;padding:34px 40px;box-shadow:0 2px 0 rgba(29,37,64,.05),0 8px 30px rgba(29,37,64,.06)}}
.box h2{{font-size:34px;font-weight:700;margin-bottom:24px;color:var(--acc)}}
{extra_css}
</style></head><body><div class="card" style="--acc:{acc}"><div class="bar"></div>
<div class="tag">{tag}</div><h1>{title}</h1>{body}
<div class="foot">{FOOT}</div></div></body></html>"""


def theory_defs():
    F = Fig({"C": (0, 0), "A": (8, 0), "B": (0, 5)}, W=760, H=600, margin=90)
    F.poly("CAB", fill=O_, opacity=0.08)
    F.line("C", "B", stroke=G, sw=8); F.line("C", "A", stroke=B_, sw=8); F.line("A", "B", stroke=INK, sw=5)
    F.right("C", "A", "B", s=26)
    F.angle("A", "C", "B", r=90, text="α", color=O_, off=40, size=46)
    F.text_at((0, 2.5), "a", dx=-46, size=52, color=G, weight=700)
    F.text_at((4, 0), "b", dy=-48, size=52, color=B_, weight=700)
    F.text_at((4, 2.5), "c", dx=30, dy=40, size=52, color=INK, weight=700)
    for k in "ABC": F.dot(k)
    F.label("A", "A", 34, -20); F.label("B", "B", -10, 40); F.label("C", "C", -34, -20)
    svg = F.svg()
    leg = lambda col, t: f'<span style="color:{col};font-weight:700">{t}</span>'
    rows = [
        ("sin α", fr(leg(G, "a"), "c"), f"{leg(G,'противолежащий')} катет<br>к гипотенузе"),
        ("cos α", fr(leg(B_, "b"), "c"), f"{leg(B_,'прилежащий')} катет<br>к гипотенузе"),
        ("tg α", fr(leg(G, "a"), leg(B_, "b")), f"{leg(G,'противолежащий')} к {leg(B_,'прилежащему')}"),
    ]
    tbl = "".join(f'<div class="dr"><div class="dn">{n}</div><div class="dv">= {v}</div><div class="dt">{t}</div></div>' for n, v, t in rows)
    body = f"""<div style="display:grid;grid-template-columns:780px 1fr;gap:40px">
<div class="box" style="padding:20px">{svg}</div>
<div class="box"><h2>Острый угол α прямоугольного треугольника</h2>{tbl}
<div class="hint">Гипотенуза — самая длинная сторона, лежит напротив прямого угла.<br>Поэтому sin α и cos α всегда меньше 1.</div></div></div>"""
    css = """.dr{display:grid;grid-template-columns:150px 200px 1fr;align-items:center;gap:20px;margin-bottom:30px}
.dn{font-size:50px;font-weight:700}.dv{font-size:50px;font-weight:600}.dt{font-size:28px;line-height:1.35}
.hint{margin-top:14px;font-size:27px;color:%s;line-height:1.45}""" % MUTED
    return page(O_, "Теория · 1", "Синус, косинус, тангенс", body, css)


def theory_table():
    # half square
    F1 = Fig({"A": (0, 0), "B": (4, 0), "C": (4, 4)}, W=360, H=300, margin=50)
    F1.poly("ABC", fill=O_, opacity=0.1, sw=3); F1.right("B", "A", "C", s=16)
    F1.angle("A", "B", "C", r=48, text="45°", color=O_, off=34, size=26)
    F1.side("A", "B", "1", size=30); F1.side("B", "C", "1", size=30); F1.side("A", "C", "√2", size=30)
    # half equilateral
    F2 = Fig({"A": (0, 0), "B": (math.sqrt(3) * 2.5, 0), "C": (math.sqrt(3) * 2.5, 2.5)}, W=380, H=300, margin=50)
    F2.poly("ABC", fill=O_, opacity=0.1, sw=3); F2.right("B", "A", "C", s=16)
    F2.angle("A", "B", "C", r=60, text="30°", color=O_, off=30, size=26)
    F2.angle("C", "A", "B", r=40, text="60°", color=O_, off=30, size=26)
    F2.side("A", "B", "√3", size=30); F2.side("B", "C", "1", size=30); F2.side("A", "C", "2", size=30)
    h = lambda t: f'<th>{t}</th>'
    vals = {
        "sin": ["0", fr("1", "2"), fr("√2", "2"), fr("√3", "2"), "1"],
        "cos": ["1", fr("√3", "2"), fr("√2", "2"), fr("1", "2"), "0"],
        "tg": ["0", fr("√3", "3"), "1", "√3", "—"],
    }
    head = "<tr><th></th>" + "".join(h(a) for a in ["0°", "30°", "45°", "60°", "90°"]) + "</tr>"
    rows = "".join(f'<tr><td class="rn">{k}</td>' + "".join(f"<td>{x}</td>" for x in v) + "</tr>" for k, v in vals.items())
    body = f"""<div style="display:grid;grid-template-columns:1fr 820px;gap:40px">
<div class="box"><table class="tv">{head}{rows}</table>
<div class="hint">Синус растёт от 0 до 1, косинус — те же числа в обратном порядке.</div></div>
<div class="box"><h2>Откуда берутся значения</h2>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">
<div class="fg">{F1.svg()}<div class="cap">половина квадрата</div></div>
<div class="fg">{F2.svg()}<div class="cap">половина равностороннего треугольника</div></div></div>
<div class="hint">Катет против угла 30° равен половине гипотенузы.</div></div></div>"""
    css = """.tv{border-collapse:collapse;width:100%%;font-size:44px;font-weight:600;text-align:center}
.tv th{font-size:36px;color:var(--acc);padding:6px 0 18px}
.tv td{padding:18px 6px;border-top:2px solid #eceae2}
.tv .rn{font-weight:700;text-align:left}
.fg svg{width:100%%;height:auto}.cap{text-align:center;font-size:24px;color:%s}
.hint{margin-top:22px;font-size:27px;color:%s;line-height:1.45}""" % (MUTED, MUTED)
    return page(O_, "Теория · 2", "Таблица значений", body, css)


def theory_ident():
    a = math.radians(40)
    F = Fig({"O": (0, 0), "P": (math.cos(a), math.sin(a)), "Q": (-math.cos(a), math.sin(a)),
             "X1": (1.45, 0), "X0": (-1.45, 0), "Y1": (0, 1.2), "Y0": (0, -1.05)}, W=740, H=560, margin=50)
    F.line("X0", "X1", sw=3, stroke=MUTED); F.line("Y0", "Y1", sw=3, stroke=MUTED)
    circle(F, (0, 0), 1, stroke=INK, sw=3)
    F.line("O", "P", stroke=B_, sw=5); F.line("O", "Q", stroke=V, sw=5)
    F.line("P", (math.cos(a), 0), dash="10 8", sw=3, stroke=B_); F.line("Q", (-math.cos(a), 0), dash="10 8", sw=3, stroke=V)
    F.line("P", "Q", dash="4 8", sw=3, stroke=MUTED)
    F.angle("O", "X1", "P", r=70, text="α", color=B_, off=26, size=38)
    F.dot("P"); F.dot("Q"); F.dot("O", r=5)
    F.text_at("P", "(cos α; sin α)", dx=70, dy=36, size=28, color=B_, weight=600)
    F.text_at("Q", "(−cos α; sin α)", dx=-80, dy=36, size=28, color=V, weight=600)
    F.text_at((-0.15, 1.2), "y", size=30, color=MUTED); F.text_at((1.25, -0.08), "x", size=30, color=MUTED)
    F.angle("O", "Q", "X0", r=70, text="α", color=V, off=26, size=38)
    svg = F.svg()
    body = f"""<div style="display:grid;grid-template-columns:1fr 780px;gap:40px">
<div class="box"><h2>Главное тождество</h2>
<div class="big">sin²α + cos²α = 1</div>
<div class="big">tg α = {fr('sin α', 'cos α')}</div>
<h2 style="margin-top:34px">Тупые углы (90° &lt; α &lt; 180°)</h2>
<div class="mid">sin (180° − α) = sin α</div>
<div class="mid">cos (180° − α) = − cos α</div>
<div class="hint">Синус тупого угла положителен, косинус — отрицателен.<br>Пример: sin 150° = sin 30° = ½, cos 150° = − cos 30° = −√3⁄2</div></div>
<div class="box" style="padding:20px">{svg}<div class="cap">Единичная окружность: углы α и 180° − α дают одну высоту (синус)</div></div></div>"""
    css = """.big{font-size:54px;font-weight:650;margin:0 0 22px}.mid{font-size:44px;font-weight:600;margin-bottom:14px}
.hint{margin-top:20px;font-size:27px;color:%s;line-height:1.5}.cap{text-align:center;font-size:24px;color:%s;margin-top:-6px}""" % (MUTED, MUTED)
    return page(O_, "Теория · 3", "Тождества и тупые углы", body, css)


def theory_laws():
    F = Fig({"A": (0, 0), "B": (10, 0), "C": (3.2, 5.6)}, W=720, H=540, margin=80)
    F.poly("ABC", fill=O_, opacity=0.08)
    F.angle("A", "B", "C", r=60, text="α", color=O_, off=30, size=40)
    F.angle("B", "C", "A", r=60, text="β", color=O_, off=30, size=40)
    F.angle("C", "A", "B", r=50, text="γ", color=O_, off=30, size=40)
    F.side("B", "C", "a", size=46); F.side("A", "C", "b", size=46); F.side("A", "B", "c", size=46)
    for k in "ABC": F.dot(k)
    F.label("A", "A", -30, -20); F.label("B", "B", 30, -20); F.label("C", "C", 0, 40)
    body = f"""<div style="display:grid;grid-template-columns:1fr 760px;gap:40px">
<div style="display:flex;flex-direction:column;gap:30px">
<div class="box"><h2>Теорема косинусов</h2><div class="big">a² = b² + c² − 2bc · cos α</div>
<div class="hint">Две стороны и угол между ними → третья сторона. Три стороны → любой угол.</div></div>
<div class="box"><h2>Теорема синусов</h2><div class="big">{fr('a', 'sin α')} = {fr('b', 'sin β')} = {fr('c', 'sin γ')} = 2R</div>
<div class="hint">R — радиус описанной окружности. Сторона и противолежащий угол → остальное.</div></div></div>
<div class="box" style="padding:20px;display:flex;align-items:center">{F.svg()}</div></div>"""
    css = """.big{font-size:50px;font-weight:650;display:flex;align-items:center;gap:6px}
.hint{margin-top:18px;font-size:27px;color:%s;line-height:1.45}""" % MUTED
    return page(O_, "Теория · 4", "Теоремы косинусов и синусов", body, css)


def cover():
    rows = "".join(f'<div class="row"><span class="dot" style="background:{c}"></span><b>{t}</b><span class="d">{d}</span></div>' for t, d, c in [
        ("Теория", "определения, таблица, тождества, теоремы", O_),
        ("Определения", "задачи 1–3", G),
        ("Значения и тождества", "задачи 4–8", B_),
        ("Применение в геометрии", "задачи 9–13", V),
    ])
    grad = f"linear-gradient(90deg,{O_},{G},{B_},{V})"
    return f"""<html><head><meta charset="utf-8"><style>{CSS}
.c{{display:flex;flex-direction:column;justify-content:center;height:880px}}
.k{{font-size:34px;font-weight:600;color:{MUTED};letter-spacing:.04em;text-transform:uppercase}}
h1{{font-size:96px;line-height:1.08;font-weight:750;margin:26px 0 70px}}
.row{{display:flex;align-items:center;gap:26px;font-size:40px;margin-bottom:26px}}
.row b{{font-weight:650;min-width:560px}}.d{{color:{MUTED}}}
.dot{{width:26px;height:26px;border-radius:50%}}
</style></head><body><div class="card"><div class="bar" style="background:{grad}"></div>
<div class="c"><div class="k">Подготовка к стереометрии</div><h1>Тригонометрия<br>для геометрии</h1>{rows}</div></div></body></html>"""


# ---------- task figures ----------
def tri_right(pts, side_labels, angle_at=None, color=G, angle_text="", extra=None):
    F = Fig(pts)
    F.poly("CAB", fill=color, opacity=0.10)
    F.right("C", "A", "B")
    if angle_at:
        F.angle(angle_at[0], angle_at[1], angle_at[2], r=80, text=angle_text, color=color, off=40)
    for a, b, t, kw in side_labels:
        F.side(a, b, t, **kw)
    for k in "ABC": F.dot(k)
    F.label("A", "A", 34, -20); F.label("B", "B", -10, 40); F.label("C", "C", -34, -20)
    if extra: extra(F)
    return F.svg()


def f1():
    return tri_right({"C": (0, 0), "A": (4, 0), "B": (0, 3)}, [("C", "A", "4", {}), ("C", "B", "3", {})], ("A", "C", "B"), G, "")

def f2():
    return tri_right({"C": (0, 0), "A": (8, 0), "B": (0, 6)}, [("A", "B", "10", {})], ("A", "C", "B"), G, "")

def f3():
    return tri_right({"C": (0, 0), "A": (6, 0), "B": (0, 8)}, [("C", "A", "6", {})], ("A", "C", "B"), G, "")

def calc(expr_html, note=""):
    n = f'<div class="small">{note}</div>' if note else ""
    return f'<div class="calc"><div style="display:flex;align-items:center;gap:14px">{expr_html}</div>{n}</div>'

def f6():
    return tri_right({"C": (0, 0), "A": (6 * math.sqrt(3), 0), "B": (0, 6)}, [("A", "B", "12", {})], ("A", "C", "B"), B_, "30°")

def f9():
    a = math.radians(120)
    F = Fig({"A": (0, 0), "B": (6, 0), "C": (4 * math.cos(a), 4 * math.sin(a))})
    F.poly("ABC", fill=V, opacity=0.10)
    F.angle("A", "B", "C", r=60, text="120°", color=V, off=44)
    F.side("A", "B", "6"); F.side("A", "C", "4")
    for k in "ABC": F.dot(k)
    F.label("A", "A", 6, -40); F.label("B", "B", 30, -20); F.label("C", "C", -30, 20)
    return F.svg()

def f10():
    b = (6 * math.cos(math.radians(45)), 6 * math.sin(math.radians(45)))
    F = Fig({"A": (0, 0), "D": (10, 0), "B": b, "C": (b[0] + 10, b[1])})
    F.poly("ABCD", fill=V, opacity=0.10)
    F.angle("A", "D", "B", r=70, text="45°", color=V, off=40)
    F.side("A", "D", "10"); F.side("A", "B", "6")
    for k in "ABCD": F.dot(k)
    F.label("A", "A", -30, -20); F.label("D", "D", 30, -20); F.label("B", "B", -14, 38); F.label("C", "C", 26, 30)
    return F.svg()

def f11():
    a = math.radians(120)
    F = Fig({"A": (0, 0), "B": (5, 0), "C": (3 * math.cos(a), 3 * math.sin(a))})
    F.poly("ABC", fill=V, opacity=0.10)
    F.angle("A", "B", "C", r=56, text="120°", color=V, off=44)
    F.side("A", "B", "5"); F.side("A", "C", "3"); F.side("B", "C", "?", color=V, bold=True, size=50)
    for k in "ABC": F.dot(k)
    F.label("A", "A", 6, -40); F.label("B", "B", 30, -20); F.label("C", "C", -30, 20)
    return F.svg()

def f12():
    # sides AB=8, AC=5, BC=7, angle A = 60
    F = Fig({"A": (0, 0), "B": (8, 0), "C": (2.5, 2.5 * math.sqrt(3))})
    F.poly("ABC", fill=V, opacity=0.10)
    F.angle("A", "B", "C", r=64, text="?", color=V, off=34, size=44)
    F.side("A", "B", "8"); F.side("A", "C", "5"); F.side("B", "C", "7")
    for k in "ABC": F.dot(k)
    F.label("A", "A", -30, -20); F.label("B", "B", 30, -20); F.label("C", "C", 0, 40)
    return F.svg()

def f13():
    pol = lambda d: (5 * math.cos(math.radians(d)), 5 * math.sin(math.radians(d)))
    pts = {"O": (0, 0), "A": pol(110), "B": pol(-150), "C": pol(-90)}
    # angle A = half of arc BC = 60/2 = 30 deg
    F = Fig(pts, extra=[(-5, -5), (5, 5)])
    circle(F, (0, 0), 5, stroke=MUTED, sw=3, dash="10 8")
    F.poly("ABC", fill=V, opacity=0.10)
    F.angle("A", "B", "C", r=90, text="30°", color=V, off=40)
    F.side("B", "C", "5", color=INK)
    F.line("O", pol(-20), dash="8 8", sw=3, stroke=V); F.text_at(pol(-20), "R", dx=-110, dy=10, size=40, color=V, weight=700)
    for k in "ABCO": F.dot(k, r=6)
    F.label("A", "A", -10, 40); F.label("B", "B", -34, -10); F.label("C", "C", 10, -40); F.label("O", "O", -6, 36)
    return F.svg()


TASKS = [
    (1, "Определения", f"В треугольнике {P('ABC')} угол {P('C')} прямой, {P('AC')} = 4, {P('BC')} = 3.", f"sin {P('A')}, cos {P('A')}, tg {P('A')}.", f1()),
    (2, "Определения", f"В треугольнике {P('ABC')} угол {P('C')} прямой, {P('AB')} = 10, sin {P('A')} = 0,6.", f"{P('BC')} и {P('AC')}.", f2()),
    (3, "Определения", f"В треугольнике {P('ABC')} угол {P('C')} прямой, {P('AC')} = 6, tg {P('A')} = {fr('4','3')}.", f"{P('BC')} и {P('AB')}.", f3()),
    (4, "Значения и тождества", "Вычислите, пользуясь таблицей значений.", "значение выражения.", calc("2 sin 30° + √3 · tg 60°")),
    (5, "Значения и тождества", "Вычислите, пользуясь таблицей значений.", "значение выражения.", calc("sin²45° + cos²60°")),
    (6, "Значения и тождества", f"Гипотенуза прямоугольного треугольника равна 12, один из острых углов равен 30°.", "оба катета.", f6()),
    (7, "Значения и тождества", f"Известно, что sin α = {fr('3','5')}, угол α острый.", "cos α и tg α.", calc(f"sin α = {fr('3','5')}", "подсказка: sin²α + cos²α = 1")),
    (8, "Значения и тождества", "Сведите тупой угол к острому по формулам для 180° − α.", "значения в таблице.",
     calc('<div class="fill"><span>sin 120°</span><span class="q">= ?</span><span>cos 120°</span><span class="q">= ?</span><span>sin 150°</span><span class="q">= ?</span><span>cos 135°</span><span class="q">= ?</span></div>')),
    (9, "Применение в геометрии", "Две стороны треугольника равны 4 и 6, угол между ними 120°.", "площадь треугольника.", f9()),
    (10, "Применение в геометрии", "Стороны параллелограмма равны 6 и 10, острый угол равен 45°.", "площадь параллелограмма.", f10()),
    (11, "Применение в геометрии", "Две стороны треугольника равны 3 и 5, угол между ними 120°.", "третью сторону.", f11()),
    (12, "Применение в геометрии", "Стороны треугольника равны 5, 7 и 8.", "угол, лежащий против стороны 7.", f12()),
    (13, "Применение в геометрии", f"В треугольнике {P('ABC')} угол {P('A')} равен 30°, {P('BC')} = 5.", "радиус описанной окружности.", f13()),
]

ANS = [
    ("1", f"sin A = 3/5, cos A = 4/5, tg A = 3/4", "AB = 5 по Пифагору"),
    ("2", "BC = 6, AC = 8", "BC = AB · sin A"),
    ("3", "BC = 8, AB = 10", "BC = AC · tg A"),
    ("4", "4", "2 · ½ + √3 · √3 = 1 + 3"),
    ("5", "3/4", "½ + ¼"),
    ("6", "6 и 6√3", "против 30° — половина гипотенузы"),
    ("7", "cos α = 4/5, tg α = 3/4", "cos α = √(1 − 9/25)"),
    ("8", "√3/2;  −1/2;  1/2;  −√2/2", "через 60°, 60°, 30°, 45°"),
    ("9", "6√3", "½ · 4 · 6 · sin 120° = 12 · √3/2"),
    ("10", "30√2", "6 · 10 · sin 45°"),
    ("11", "7", "9 + 25 − 2·3·5·(−½) = 49"),
    ("12", "60°", "cos = (25 + 64 − 49)/80 = ½"),
    ("13", "R = 5", "5 / sin 30° = 2R"),
]

def answers():
    rows = "".join(f'<tr><td class="n">{n}</td><td class="a">{a}</td><td class="s">{s}</td></tr>' for n, a, s in ANS)
    return f"""<html><head><meta charset="utf-8"><style>{CSS}
.card{{padding-top:56px}}
h1{{font-size:52px;font-weight:700;margin:12px 0 22px}}
table{{border-collapse:collapse;width:100%}}
td{{padding:11px 14px;border-top:2px solid #eceae2;font-size:31px}}
.n{{font-weight:700;color:var(--acc);width:70px}}.a{{font-weight:650;width:720px}}.s{{color:{MUTED};font-size:27px}}
</style></head><body><div class="card" style="--acc:{O_}"><div class="bar"></div>
<div class="tag">Только для репетитора</div><h1>Ответы и ключевые шаги</h1><table>{rows}</table></div></body></html>"""


pages = [("00_cover", cover()), ("01_teoriya_opredeleniya", theory_defs()), ("02_teoriya_tablitsa", theory_table()),
         ("03_teoriya_tozhdestva", theory_ident()), ("04_teoriya_teoremy", theory_laws())]
for n, sec, txt, ask, fig in TASKS:
    pages.append((f"{n+4:02d}_zadacha_{n:02d}", task_page(n, sec, txt, ask, fig)))

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    for name, html in pages:
        pg.set_content(html); pg.wait_for_timeout(150)
        pg.screenshot(path=os.path.join(OUT, name + ".png"))
    pg.set_content(answers()); pg.wait_for_timeout(150)
    pg.screenshot(path=os.path.join(HERE, "trig_answers.png"))
    b.close()
print("done", len(pages))
