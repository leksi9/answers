import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "make_cards.py"), encoding="utf-8").read()
exec(src[: src.index("# ---------- figures ----------")])  # Fig, P, CSS, task_page, INK, MUTED, SECTIONS
from playwright.sync_api import sync_playwright

ORANGE, GREEN, BLUE, VIOLET = "#e0782f", "#1f9d6b", "#2f6fe0", "#8a4fd8"

CSS += """
.fr{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;margin:0 6px;line-height:1.1}
.fr>span:first-child{border-bottom:3px solid currentColor;padding:0 8px 4px}
.fr>span:last-child{padding-top:4px}
.calc{display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;gap:30px;font-size:58px;font-weight:600;padding:40px;text-align:center}
.calc .small{font-size:32px;font-weight:500;color:#6b7390}
"""


def fr(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'


def circle(F, c, r, stroke=INK, sw=3, dash=None):
    x, y = F.T(c)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    F.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*F.s:.1f}" fill="none" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def labels(F, spec):
    for name, dx, dy in spec:
        if len(name) == 2 and name[1].isdigit():
            F.label(name, name[0], dx, dy, sub=name[1])
        else:
            F.label(name, name, dx, dy)


def page(acc, tag, title, body, extra_css=""):
    return f"""<html><head><meta charset="utf-8"><style>{CSS}
.card{{padding-top:60px}}
h1{{font-size:58px;font-weight:700;margin:14px 0 28px}}
.box{{background:#fff;border-radius:26px;padding:30px 36px;box-shadow:0 2px 0 rgba(29,37,64,.05),0 8px 30px rgba(29,37,64,.06)}}
.box h2{{font-size:32px;font-weight:700;margin-bottom:18px;color:var(--acc)}}
.box svg{{width:100%;height:auto;display:block}}
.big{{font-size:46px;font-weight:650;display:flex;align-items:center;gap:6px;flex-wrap:wrap}}
.mid{{font-size:34px;font-weight:600;display:flex;align-items:center;gap:6px;margin:6px 0}}
.txt{{font-size:30px;line-height:1.42}}
.hint{{font-size:26px;color:{MUTED};line-height:1.42;margin-top:12px}}
{extra_css}
</style></head><body><div class="card" style="--acc:{acc}"><div class="bar"></div>
<div class="tag">{tag}</div><h1>{title}</h1>{body}
<div class="foot">{FOOT}</div></div></body></html>"""


def cover(kicker, title, rows):
    r = "".join(f'<div class="row"><span class="dot" style="background:{c}"></span><b>{t}</b><span class="d">{d}</span></div>' for t, d, c in rows)
    grad = "linear-gradient(90deg," + ",".join(c for _, _, c in rows) + ")"
    return f"""<html><head><meta charset="utf-8"><style>{CSS}
.c{{display:flex;flex-direction:column;justify-content:center;height:880px}}
.k{{font-size:34px;font-weight:600;color:{MUTED};letter-spacing:.04em;text-transform:uppercase}}
h1{{font-size:96px;line-height:1.08;font-weight:750;margin:26px 0 70px}}
.row{{display:flex;align-items:center;gap:26px;font-size:40px;margin-bottom:26px}}
.row b{{font-weight:650;min-width:600px}}.d{{color:{MUTED}}}
.dot{{width:26px;height:26px;border-radius:50%}}
</style></head><body><div class="card"><div class="bar" style="background:{grad}"></div>
<div class="c"><div class="k">{kicker}</div><h1>{title}</h1>{r}</div></div></body></html>"""


def answers(title, ans):
    rows = "".join(f'<tr><td class="n">{n}</td><td class="a">{a}</td><td class="s">{s}</td></tr>' for n, a, s in ans)
    return f"""<html><head><meta charset="utf-8"><style>{CSS}
.card{{padding-top:56px}}
h1{{font-size:50px;font-weight:700;margin:10px 0 18px}}
table{{border-collapse:collapse;width:100%}}
td{{padding:10px 14px;border-top:2px solid #eceae2;font-size:30px}}
.n{{font-weight:700;color:var(--acc);width:70px}}.a{{font-weight:650;width:640px}}.s{{color:{MUTED};font-size:26px}}
</style></head><body><div class="card" style="--acc:{ORANGE}"><div class="bar"></div>
<div class="tag">Только для репетитора</div><h1>{title}</h1><table>{rows}</table></div></body></html>"""


def calc(html, note=""):
    n = f'<div class="small">{note}</div>' if note else ""
    return f'<div class="calc"><div style="display:flex;align-items:center;gap:14px">{html}</div>{n}</div>'


# ======================================================================
# SET 1: ПОДОБИЕ
# ======================================================================
def sim_set():
    global FOOT
    SECTIONS.clear()
    SECTIONS.update({"Теория": ORANGE, "Разминка": GREEN, "Признаки и параллельные прямые": BLUE, "Применения подобия": VIOLET})
    FOOT = "Подобие треугольников · 8 класс"
    globals()["FOOT"] = FOOT

    # --- theory 1: definition
    k = 1.6
    A, B, C = (0, 0), (4, 0), (1.2, 2.6)
    A1, B1, C1 = (6, 0), (6 + 4 * k, 0), (6 + 1.2 * k, 2.6 * k)
    F = Fig({"A": A, "B": B, "C": C, "A1": A1, "B1": B1, "C1": C1}, W=900, H=500, margin=60)
    F.poly("ABC", fill=BLUE, opacity=0.10); F.poly(["A1", "B1", "C1"], fill=BLUE, opacity=0.10)
    for v, a, b, col in (("A", "B", "C", ORANGE), ("B", "C", "A", GREEN), ("A1", "B1", "C1", ORANGE), ("B1", "C1", "A1", GREEN)):
        F.angle(v, a, b, r=40, color=col)
    F.text_at((2, 0), "c", dy=-30, size=36, weight=700); F.text_at((6 + 2 * k, 0), "kc", dy=-30, size=36, weight=700)
    F.text_at((0.6, 1.3), "b", dx=-28, size=36, weight=700); F.text_at((6 + 0.6 * k, 1.3 * k), "kb", dx=-36, size=36, weight=700)
    F.text_at((2.6, 1.3), "a", dx=26, dy=6, size=36, weight=700); F.text_at((6 + 2.6 * k, 1.3 * k), "ka", dx=34, dy=6, size=36, weight=700)
    labels(F, [("A", -26, -16), ("B", 26, -16), ("C", 0, 34), ("A1", -26, -16), ("B1", 26, -16), ("C1", 0, 34)])
    t1 = page(ORANGE, "Теория · 1", "Подобные треугольники", f"""
<div style="display:grid;grid-template-columns:1fr 780px;gap:36px">
<div class="box"><h2>Определение</h2>
<div class="txt">Треугольники подобны, если их углы соответственно равны, а стороны пропорциональны:</div>
<div class="big" style="margin:10px 0;font-size:40px">{fr(P('A1')+P('B1'), P('AB'))} = {fr(P('B1')+P('C1'), P('BC'))} = {fr(P('A1')+P('C1'), P('AC'))} = {P('k')}</div>
<div class="txt">Число {P('k')} — <b>коэффициент подобия</b>. Запись: △{P('ABC')} ∼ △{P('A1')}{P('B1')}{P('C1')}.</div>
<h2 style="margin:18px 0 8px">Что меняется в {P('k')} раз</h2>
<div class="mid">Периметры: {fr('P₁','P')} = {P('k')}</div>
<div class="mid">Площади: {fr('S₁','S')} = {P('k')}²</div>
<div class="hint">Стороны, высоты, медианы, биссектрисы — в {P('k')} раз. Площадь — в {P('k')}² раз!</div></div>
<div class="box" style="display:flex;align-items:center;padding:16px">{F.svg()}</div></div>""", ".txt{font-size:28px}.mid{font-size:32px;margin:2px 0}")

    # --- theory 2: признаки
    def pair(marks):
        A, B, C = (0, 0), (4, 0), (1.3, 2.4)
        s = 1.45
        A1, B1, C1 = (5.6, 0), (5.6 + 4 * s, 0), (5.6 + 1.3 * s, 2.4 * s)
        F = Fig({"A": A, "B": B, "C": C, "A1": A1, "B1": B1, "C1": C1}, W=500, H=260, margin=34)
        F.poly("ABC", fill=BLUE, opacity=0.10, sw=3); F.poly(["A1", "B1", "C1"], fill=BLUE, opacity=0.10, sw=3)
        if "A" in marks:
            F.angle("A", "B", "C", r=26, color=ORANGE); F.angle("A1", "B1", "C1", r=26, color=ORANGE)
        if "B" in marks:
            F.angle("B", "C", "A", r=26, color=GREEN); F.angle("B1", "C1", "A1", r=26, color=GREEN)
        if "sides2" in marks or "sides3" in marks:
            for a, b in (("A", "B"), ("A", "C"), ("A1", "B1"), ("A1", "C1")):
                F.line(a, b, stroke=VIOLET, sw=5)
        if "sides3" in marks:
            F.line("B", "C", stroke=VIOLET, sw=5); F.line("B1", "C1", stroke=VIOLET, sw=5)
        return F.svg()
    items = [
        ("1", "По двум углам", f"∠{P('A')} = ∠{P('A1')}, ∠{P('B')} = ∠{P('B1')}", pair("AB"), "Самый частый признак в задачах."),
        ("2", "По двум сторонам и углу между ними", f"{fr(P('A1')+P('B1'),P('AB'))} = {fr(P('A1')+P('C1'),P('AC'))}, ∠{P('A')} = ∠{P('A1')}", pair("A sides2"), "Угол — именно между этими сторонами."),
        ("3", "По трём сторонам", f"{fr(P('A1')+P('B1'),P('AB'))} = {fr(P('B1')+P('C1'),P('BC'))} = {fr(P('A1')+P('C1'),P('AC'))}", pair("sides3"), "Сравнивать: меньшая с меньшей, большая с большей."),
    ]
    boxes = "".join(f'<div class="box pr"><h2>{n}. {t}</h2>{svg}<div class="cond">{c}</div><div class="hint">{h}</div></div>' for n, t, c, svg, h in items)
    t2 = page(ORANGE, "Теория · 2", "Три признака подобия", f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:28px">{boxes}</div>',
              ".pr h2{font-size:30px;min-height:84px}.cond{font-size:34px;font-weight:600;display:flex;align-items:center;justify-content:center;gap:4px;flex-wrap:wrap;margin-top:8px;min-height:110px}")

    # --- theory 3: applications
    A, B, C = (0, 0), (10, 0), (3.5, 6.5)
    mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    F1 = Fig({"A": A, "C": B, "B": C, "M": mid(A, C), "N": mid(B, C)}, W=480, H=300, margin=38)
    F1.poly("ACB", fill=BLUE, opacity=0.08, sw=3); F1.line("M", "N", stroke=ORANGE, sw=5)
    F1.ticks("A", "M", 1); F1.ticks("M", "B", 1); F1.ticks("B", "N", 2); F1.ticks("N", "C", 2)
    labels(F1, [("A", -20, -12), ("C", 20, -12), ("B", 0, 28), ("M", -26, 4), ("N", 26, 4)])
    O = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    F2 = Fig({"A": A, "B": B, "C": C, "M": mid(B, C), "K": mid(A, C), "O": O}, W=480, H=300, margin=38)
    F2.poly("ABC", fill=BLUE, opacity=0.08, sw=3); F2.line("A", "M", stroke=ORANGE, sw=4); F2.line("B", "K", sw=2.5, dash="8 6")
    F2.dot("O"); F2.dot("M")
    labels(F2, [("A", -20, -12), ("B", 20, -12), ("C", 0, 28), ("M", 24, 6), ("O", 0, -28)])
    Ab, Cb = (0, 0), (10, 0)
    Bb = (3, 5.2)
    ab, cb = math.dist(Ab, Bb), math.dist(Cb, Bb)
    Lb = (10 * ab / (ab + cb), 0)
    F3 = Fig({"A": Ab, "C": Cb, "B": Bb, "L": Lb}, W=480, H=300, margin=38)
    F3.poly("ACB", fill=BLUE, opacity=0.08, sw=3); F3.line("B", "L", stroke=ORANGE, sw=4)
    F3.angle("B", "A", "L", r=40, color=ORANGE); F3.angle("B", "L", "C", r=48, color=ORANGE)
    F3.dot("L")
    labels(F3, [("A", -20, -12), ("C", 20, -12), ("B", 0, 28), ("L", 0, -30)])
    t3 = page(ORANGE, "Теория · 3", "Применения подобия", f"""
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:28px">
<div class="box ap"><h2>Средняя линия</h2>{F1.svg()}<div class="mid">{P('MN')} ∥ {P('AC')}</div><div class="mid">{P('MN')} = {fr('1','2')}{P('AC')}</div>
<div class="hint">Соединяет середины двух сторон. Отсекает треугольник, подобный исходному, с {P('k')} = ½.</div></div>
<div class="box ap"><h2>Точка пересечения медиан</h2>{F2.svg()}<div class="mid">{P('AO')} : {P('OM')} = 2 : 1</div>
<div class="hint">Медианы пересекаются в одной точке и делятся ею в отношении 2 : 1, считая от вершины.</div></div>
<div class="box ap"><h2>Свойство биссектрисы</h2>{F3.svg()}<div class="mid">{fr(P('AL'),P('LC'))} = {fr(P('AB'),P('BC'))}</div>
<div class="hint">Биссектриса делит сторону на отрезки, пропорциональные прилежащим сторонам.</div></div></div>""",
              ".ap .mid{justify-content:center}")

    # --- theory 4: right triangle
    F4 = Fig({"A": (0, 0), "B": (10, 0), "H": (3.6, 0), "C": (3.6, 4.8)}, W=760, H=440, margin=60)
    F4.poly(["A", "H", "C"], fill=GREEN, opacity=0.14, sw=0, stroke="none")
    F4.poly(["H", "B", "C"], fill=BLUE, opacity=0.14, sw=0, stroke="none")
    F4.poly("ABC", fill="none"); F4.line("C", "H", stroke=ORANGE, sw=4)
    F4.right("C", "A", "B", s=20); F4.right("H", "B", "C", s=16)
    F4.text_at((1.8, 0), "a<tspan font-size='24' dy='8'>c</tspan>", dy=-34, size=34, color=GREEN, weight=700)
    F4.text_at((6.8, 0), "b<tspan font-size='24' dy='8'>c</tspan>", dy=-34, size=34, color=BLUE, weight=700)
    F4.text_at((3.6, 2.4), "h", dx=22, size=36, color=ORANGE, weight=700)
    labels(F4, [("A", -26, -14), ("B", 26, -14), ("C", 0, 34), ("H", 0, -40)])
    sub = lambda x, s: f"{P(x)}<sub>{s}</sub>"
    t4 = page(ORANGE, "Теория · 4", "Подобие в прямоугольном треугольнике", f"""
<div style="display:grid;grid-template-columns:780px 1fr;gap:36px">
<div class="box" style="padding:16px;display:flex;align-items:center">{F4.svg()}</div>
<div class="box"><h2>Высота к гипотенузе</h2>
<div class="txt">Высота {P('CH')} делит треугольник на два, подобных исходному: △{P('ACH')} ∼ △{P('CBH')} ∼ △{P('ABC')}.</div>
<div class="big" style="margin-top:22px">{P('h')}² = {sub('a','c')} · {sub('b','c')}</div>
<div class="mid" style="margin-top:14px">{P('AC')}² = {P('AB')} · {sub('a','c')}</div>
<div class="mid">{P('BC')}² = {P('AB')} · {sub('b','c')}</div>
<div class="hint">{sub('a','c')}, {sub('b','c')} — проекции катетов на гипотенузу (отрезки, на которые {P('H')} делит {P('AB')}).</div></div></div>""")

    # --- tasks
    def f1():
        bx = 116 / 24; by = math.sqrt(36 - bx * bx); s = 1.5; o = 0; oy = -8.5
        F = Fig({"A": (0, 0), "C": (12, 0), "B": (bx, by), "A1": (o, oy), "C1": (o + 12 * s, oy), "B1": (o + bx * s, oy + by * s)}, margin=60)
        F.poly("ACB", fill=GREEN, opacity=0.10); F.poly(["A1", "C1", "B1"], fill=GREEN, opacity=0.10)
        F.text_at((6, 0), "12", dy=-26, size=32); F.text_at((bx / 2, by / 2), "6", dx=-24, size=32); F.text_at(((bx + 12) / 2, by / 2), "8", dx=22, size=32)
        F.text_at((o + bx * s / 2, oy + by * s / 2), "9", dx=-26, size=34, color=GREEN, weight=700)
        F.text_at((o + 6 * s, oy), "?", dy=-28, size=36, color=GREEN, weight=700)
        F.text_at((o + (bx + 12) * s / 2, oy + by * s / 2), "?", dx=24, size=36, color=GREEN, weight=700)
        labels(F, [("A", -22, -14), ("C", 22, -14), ("B", 0, 30), ("A1", -22, -14), ("C1", 22, -14), ("B1", 0, 30)])
        return F.svg()

    def f3():
        bx = 116 / 24; by = math.sqrt(36 - bx * bx)
        A, C, B = (0, 0), (12, 0), (bx, by)
        m = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        F = Fig({"A": A, "C": C, "B": B, "M": m(A, B), "N": m(B, C), "K": m(A, C)})
        F.poly("ACB", fill=GREEN, opacity=0.06)
        F.poly(["M", "N", "K"], fill=GREEN, opacity=0.22, stroke=GREEN, sw=4)
        F.side("A", "C", "12", size=34); F.side("A", "B", "6", size=34); F.side("B", "C", "8", size=34)
        for k in ("M", "N", "K"): F.dot(k)
        return F.svg()

    def tri_de(acc, shade=False, lab=True):
        A, C, B = (0, 0), (10, 0), (4, 6)
        D, E = (2.4, 3.6), (6.4, 3.6)
        F = Fig({"A": A, "C": C, "B": B, "D": D, "E": E})
        if shade:
            F.poly(["D", "B", "E"], fill=acc, opacity=0.25, sw=0, stroke="none")
        F.poly("ACB", fill=acc, opacity=0.06); F.line("D", "E", stroke=acc, sw=5)
        for k in "ABCDE": F.dot(k)
        labels(F, [("A", -22, -14), ("C", 22, -14), ("B", 0, 32), ("D", -28, 6), ("E", 28, 6)])
        return F

    def f4():
        F = tri_de(BLUE)
        F.text_at((3.2, 4.8), "4", dx=-26, size=34); F.text_at((1.2, 1.8), "6", dx=-26, size=34)
        F.side("A", "C", "15", size=34); F.text_at((4.4, 3.6), "?", dy=26, size=40, color=BLUE, weight=700)
        return F.svg()

    def f5():
        F = Fig({"A": (0, 0), "D": (12, 0), "B": (3, 4), "C": (7, 4), "O": (5.25, 3)})
        F.poly(["A", "O", "D"], fill=BLUE, opacity=0.16, sw=0, stroke="none")
        F.poly(["B", "O", "C"], fill=BLUE, opacity=0.30, sw=0, stroke="none")
        F.poly("ADCB", fill="none"); F.line("A", "C", sw=3); F.line("B", "D", sw=3)
        F.side("A", "D", "12", size=34); F.side("B", "C", "4", size=34)
        F.text_at((2.6, 1.5), "9", dx=-6, dy=26, size=34, color=BLUE, weight=700)
        F.text_at((6.1, 3.5), "?", dx=-22, size=38, color=BLUE, weight=700)
        F.dot("O")
        labels(F, [("A", -22, -14), ("D", 22, -14), ("B", -10, 30), ("C", 10, 30), ("O", 0, -32)])
        return F.svg()

    def f6():
        bx = 60.75 / 18; by = math.sqrt(36 - bx * bx)
        F = Fig({"A": (0, 0), "C": (9, 0), "B": (bx, by), "D": (4, 0)})
        F.poly("ACB", fill=BLUE, opacity=0.08); F.line("B", "D", stroke=BLUE, sw=4, dash="12 8")
        F.text_at((2, 0), "4", dy=-26, size=34); F.text_at((bx / 2, by / 2), "6", dx=-24, size=34)
        F.text_at(((bx + 9) / 2, by / 2), "7,5", dx=34, size=34)
        F.text_at(((bx + 4) / 2, by / 2), "?", dx=18, size=38, color=BLUE, weight=700)
        for k in "ABCD": F.dot(k)
        labels(F, [("A", -22, -14), ("C", 22, -14), ("B", 0, 32), ("D", 0, -34)])
        return F.svg()

    def f7():
        F = Fig({"P": (0, 0), "L": (0, 7.2), "M": (12, 0), "H": (12, 1.8), "S": (16, 0)})
        F.line("P", "S", sw=3, stroke=MUTED); F.line("P", "L", sw=6); F.line("M", "H", sw=6, stroke=BLUE)
        F.line("L", "S", sw=2.5, dash="10 8", stroke=ORANGE)
        F.dot("L", r=10, fill=ORANGE)
        F.text_at((6, 0), "12 м", dy=-28, size=32); F.text_at((14, 0), "4 м", dy=-28, size=32)
        F.text_at((12, 0.9), "1,8 м", dx=-56, size=30, color=BLUE, weight=700)
        F.text_at((0, 3.6), "?", dx=-30, size=42, color=BLUE, weight=700)
        F.text_at((14, 0.2), "тень", dy=22, size=24, color=MUTED)
        return F.svg()

    def f8():
        bx = 275 / 40; by = math.sqrt(100 - bx * bx)
        F = Fig({"A": (0, 0), "C": (20, 0), "B": (bx, by), "L": (8, 0)})
        F.poly("ACB", fill=VIOLET, opacity=0.08); F.line("B", "L", stroke=VIOLET, sw=4)
        F.angle("B", "A", "L", r=50, color=VIOLET); F.angle("B", "L", "C", r=58, color=VIOLET)
        F.text_at((bx / 2, by / 2), "10", dx=-30, size=34); F.text_at(((bx + 20) / 2, by / 2), "15", dx=28, size=34)
        F.text_at((10, 0), "20", dy=-66, size=34)
        F.dot("L")
        labels(F, [("A", -22, -14), ("C", 22, -14), ("B", 0, 32), ("L", 0, -32)])
        return F.svg()

    def f9():
        A, B, C = (0, 0), (10, 0), (4, 6)
        M = (7, 3); K = (2, 3); O = (14 / 3, 2)
        F = Fig({"A": A, "B": B, "C": C, "M": M, "K": K, "O": O})
        F.poly("ABC", fill=VIOLET, opacity=0.08); F.line("A", "M", stroke=VIOLET, sw=5); F.line("B", "K", sw=2.5, dash="8 6")
        F.ticks("B", "M", 1); F.ticks("M", "C", 1)
        F.dot("O"); F.dot("M")
        labels(F, [("A", -22, -14), ("B", 22, -14), ("C", 0, 32), ("M", 28, 4), ("O", -6, 32)])
        return F.svg()

    def f10():
        F = Fig({"A": (0, 0), "B": (25, 0), "H": (9, 0), "C": (9, 12)})
        F.poly("ABC", fill=VIOLET, opacity=0.08); F.line("C", "H", stroke=VIOLET, sw=4)
        F.right("C", "A", "B", s=20); F.right("H", "B", "C", s=16)
        F.text_at((4.5, 0), "9", dy=-28, size=34); F.text_at((17, 0), "16", dy=-28, size=34)
        for k in "ABCH": F.dot(k)
        labels(F, [("A", -22, -14), ("B", 22, -14), ("C", 0, 32), ("H", 0, -38)])
        return F.svg()

    def f11():
        F = tri_de(VIOLET, shade=True)
        F.text_at((3.2, 4.8), "2k", dx=-30, size=32, color=VIOLET, weight=700)
        F.text_at((1.2, 1.8), "3k", dx=-30, size=32, color=VIOLET, weight=700)
        return F.svg()

    def f12():
        F = Fig({"A": (0, 0), "D": (10, 0), "B": (2, 4), "C": (8, 4), "O": (5, 2.5)})
        F.poly(["A", "O", "D"], fill=VIOLET, opacity=0.18, sw=0, stroke="none")
        F.poly(["B", "O", "C"], fill=VIOLET, opacity=0.32, sw=0, stroke="none")
        F.poly("ADCB", fill="none"); F.line("A", "C", sw=3); F.line("B", "D", sw=3)
        F.side("A", "D", "10", size=34); F.side("B", "C", "6", size=34)
        F.text_at((5, 3.4), "9", size=34, color=VIOLET, weight=700)
        F.text_at((5, 1.0), "?", size=40, color=VIOLET, weight=700)
        F.dot("O")
        labels(F, [("A", -22, -14), ("D", 22, -14), ("B", -10, 30), ("C", 10, 30), ("O", 30, 0)])
        return F.svg()

    T = [
        ("Разминка", f"△{P('ABC')} ∼ △{P('A1')}{P('B1')}{P('C1')}.<br>{P('AB')} = 6, {P('BC')} = 8, {P('AC')} = 12, {P('A1')}{P('B1')} = 9.",
         f"коэффициент подобия, {P('B1')}{P('C1')} и {P('A1')}{P('C1')}.", f1()),
        ("Разминка", "Площади двух подобных треугольников равны 16 и 36. Сторона первого треугольника равна 4.",
         "сходственную сторону второго треугольника.", calc(f"S<sub>1</sub> = 16 &nbsp; S<sub>2</sub> = 36", "подсказка: площади относятся как k²")),
        ("Разминка", "Стороны треугольника равны 6, 8 и 12.", "периметр треугольника, вершины которого — середины сторон данного.", f3()),
        ("Признаки и параллельные прямые", f"{P('DE')} ∥ {P('AC')}, точка {P('D')} на {P('AB')}, точка {P('E')} на {P('BC')}.<br>{P('BD')} = 4, {P('DA')} = 6, {P('AC')} = 15.",
         f"{P('DE')}.", f4()),
        ("Признаки и параллельные прямые", f"Диагонали трапеции {P('ABCD')} (основания {P('AD')} = 12, {P('BC')} = 4) пересекаются в точке {P('O')}, {P('AO')} = 9.",
         f"{P('OC')}.", f5()),
        ("Признаки и параллельные прямые", f"В треугольнике {P('ABC')}: {P('AB')} = 6, {P('AC')} = 9, {P('BC')} = 7,5. На стороне {P('AC')} взята точка {P('D')}, {P('AD')} = 4.",
         f"{P('BD')}. Докажите подобие треугольников {P('ABD')} и {P('ACB')}.", f6()),
        ("Признаки и параллельные прямые", "Человек ростом 1,8 м стоит на расстоянии 12 м от столба с фонарём. Длина его тени 4 м.",
         "на какой высоте висит фонарь (в метрах).", f7()),
        ("Применения подобия", f"В треугольнике {P('ABC')}: {P('AB')} = 10, {P('BC')} = 15, {P('AC')} = 20. {P('BL')} — биссектриса.",
         f"{P('AL')} и {P('LC')}.", f8()),
        ("Применения подобия", f"{P('AM')} — медиана треугольника {P('ABC')}, {P('AM')} = 15. {P('O')} — точка пересечения медиан.",
         f"{P('AO')} и {P('OM')}.", f9()),
        ("Применения подобия", f"В прямоугольном треугольнике {P('ABC')} (∠{P('C')} = 90°) проведена высота {P('CH')}, {P('AH')} = 9, {P('HB')} = 16.",
         f"{P('CH')}, {P('AC')} и {P('BC')}.", f10()),
        ("Применения подобия", f"Площадь треугольника {P('ABC')} равна 50. {P('DE')} ∥ {P('AC')}, {P('BD')} : {P('DA')} = 2 : 3.",
         f"площадь треугольника {P('DBE')}.", f11()),
        ("Применения подобия", f"<b>★</b> Основания трапеции {P('ABCD')} равны 6 и 10, диагонали пересекаются в точке {P('O')}. Площадь треугольника {P('BOC')} равна 9.",
         f"площадь треугольника {P('AOD')}.", f12()),
    ]
    ANS = [
        ("1", "k = 1,5;  B₁C₁ = 12,  A₁C₁ = 18", "k = 9 : 6"),
        ("2", "6", "k² = 36 : 16 ⇒ k = 1,5; 4 · 1,5"),
        ("3", "13", "стороны — средние линии: 3, 4, 6"),
        ("4", "DE = 6", "△DBE ∼ △ABC, k = BD : BA = 4 : 10"),
        ("5", "OC = 3", "△AOD ∼ △COB (по двум углам), k = 12 : 4 = 3"),
        ("6", "BD = 5", "AD : AB = AB : AC = 2/3, ∠A общий ⇒ BD = 2/3 · 7,5"),
        ("7", "7,2 м", "x : 1,8 = 16 : 4"),
        ("8", "AL = 8,  LC = 12", "AL : LC = 10 : 15 = 2 : 3"),
        ("9", "AO = 10,  OM = 5", "2 : 1 от вершины"),
        ("10", "CH = 12,  AC = 15,  BC = 20", "CH² = 9 · 16;  AC² = 25 · 9;  BC² = 25 · 16"),
        ("11", "8", "k = 2/5,  S = 50 · 4/25"),
        ("12", "25", "△AOD ∼ △COB, k = 10/6 = 5/3,  9 · 25/9"),
    ]
    pages = [("00_cover", cover("Геометрия · 8 класс", "Подобие<br>треугольников", [
        ("Теория", "определение, признаки, применения", ORANGE), ("Разминка", "задачи 1–3", GREEN),
        ("Признаки и параллельные прямые", "задачи 4–7", BLUE), ("Применения подобия", "задачи 8–12", VIOLET)])),
        ("01_teoriya_podobie", t1), ("02_teoriya_priznaki", t2), ("03_teoriya_primeneniya", t3), ("04_teoriya_pryamougolny", t4)]
    for i, (sec, txt, ask, fig) in enumerate(T, 1):
        pages.append((f"{i+4:02d}_zadacha_{i:02d}", task_page(i, sec, txt, ask, fig)))
    return "podobie", pages, answers("Ответы: подобие треугольников", ANS)


# ======================================================================
# SET 2: ТЕОРЕМЫ СИНУСОВ И КОСИНУСОВ
# ======================================================================
def law_set():
    global FOOT
    SECTIONS.clear()
    SECTIONS.update({"Теория": ORANGE, "Теорема косинусов": BLUE, "Теорема синусов": GREEN, "Задача со звёздочкой": VIOLET})
    FOOT = "Теоремы синусов и косинусов"
    globals()["FOOT"] = FOOT

    def tri(A, B, C, acc, ang=None, sides=None, lab=None, q_ang=None, circ=None):
        pts = {"A": A, "B": B, "C": C}
        extra = []
        if circ:
            o, r = circ
            pts["O"] = o
            extra = [(o[0] - r, o[1] - r), (o[0] + r, o[1] + r)]
        F = Fig(pts, extra=extra)
        if circ:
            circle(F, circ[0], circ[1], stroke=MUTED, dash="10 8")
        F.poly("ABC", fill=acc, opacity=0.10)
        for v, a, b, t in (ang or []):
            F.angle(v, a, b, r=62, text=t, color=acc, off=34)
        for a, b, t, kw in (sides or []):
            F.side(a, b, t, size=36, **kw)
        for k in "ABC": F.dot(k)
        if circ:
            F.dot("O", r=6)
        labels(F, lab or [("A", -22, -14), ("B", 22, -14), ("C", 0, 32)])
        return F

    # theory 1: cosines
    F = tri((0, 0), (10, 0), (3.2, 5.6), ORANGE, ang=[("A", "B", "C", "α")],
            sides=[("B", "C", "a", {}), ("A", "C", "b", {}), ("A", "B", "c", {})])
    t1 = page(ORANGE, "Теория · 1", "Теорема косинусов", f"""
<div style="display:grid;grid-template-columns:1fr 760px;gap:36px">
<div style="display:flex;flex-direction:column;gap:26px">
<div class="box"><h2>Формула</h2><div class="big">{P('a')}² = {P('b')}² + {P('c')}² − 2{P('bc')} · cos α</div>
<div class="hint">Квадрат стороны = сумма квадратов двух других сторон минус их удвоенное произведение на косинус угла между ними. При α = 90° это теорема Пифагора.</div></div>
<div class="box"><h2>Как найти угол</h2><div class="big">cos α = {fr(P('b')+'² + '+P('c')+'² − '+P('a')+'²', '2'+P('bc'))}</div>
<div class="hint">cos α &lt; 0 ⇒ угол тупой. Вид треугольника — по наибольшей стороне {P('a')}: {P('a')}² &lt; {P('b')}² + {P('c')}² — остроугольный, = — прямоугольный, &gt; — тупоугольный.</div></div></div>
<div class="box" style="padding:16px;display:flex;align-items:center">{F.svg()}</div></div>""")

    # theory 2: sines
    R = 5
    pol = lambda d: (R * math.cos(math.radians(d)), R * math.sin(math.radians(d)))
    F = tri(pol(205), pol(335), pol(80), ORANGE, ang=[("A", "B", "C", "α"), ("B", "C", "A", "β"), ("C", "A", "B", "γ")],
            sides=[("B", "C", "a", {}), ("A", "C", "b", {}), ("A", "B", "c", {})], circ=((0, 0), R),
            lab=[("A", -26, -10), ("B", 26, -10), ("C", 0, 34), ("O", 0, -28)])
    F.line("O", pol(20), stroke=ORANGE, sw=3, dash="8 6"); F.text_at(pol(20), "R", dx=-70, dy=26, size=36, color=ORANGE, weight=700)
    t2 = page(ORANGE, "Теория · 2", "Теорема синусов", f"""
<div style="display:grid;grid-template-columns:1fr 760px;gap:36px">
<div style="display:flex;flex-direction:column;gap:26px">
<div class="box"><h2>Формула</h2><div class="big">{fr(P('a'),'sin α')} = {fr(P('b'),'sin β')} = {fr(P('c'),'sin γ')} = 2{P('R')}</div>
<div class="hint">Стороны треугольника пропорциональны синусам противолежащих углов. {P('R')} — радиус описанной окружности.</div></div>
<div class="box"><h2>Не забыть</h2><div class="mid">α + β + γ = 180°</div>
<div class="mid">sin (180° − α) = sin α</div>
<div class="hint">Против большей стороны лежит больший угол. Если известны два угла — сразу найди третий.</div></div></div>
<div class="box" style="padding:16px;display:flex;align-items:center">{F.svg()}</div></div>""")

    # theory 3: which to use + values
    rows = [
        ("Две стороны и угол между ними", "третья сторона", "косинусов", BLUE),
        ("Три стороны", "любой угол", "косинусов", BLUE),
        ("Два угла и сторона", "остальные стороны", "синусов", GREEN),
        ("Сторона и противолежащий угол", f"радиус {P('R')}", "синусов", GREEN),
    ]
    tb = "".join(f'<tr><td>{a}</td><td>{b}</td><td style="color:{c};font-weight:700">{t}</td></tr>' for a, b, t, c in rows)
    hv = ["30°", "45°", "60°", "90°", "120°", "135°", "150°"]
    sinv = [fr('1', '2'), fr('√2', '2'), fr('√3', '2'), "1", fr('√3', '2'), fr('√2', '2'), fr('1', '2')]
    cosv = [fr('√3', '2'), fr('√2', '2'), fr('1', '2'), "0", "−" + fr('1', '2'), "−" + fr('√2', '2'), "−" + fr('√3', '2')]
    vt = ("<tr><th></th>" + "".join(f"<th>{h}</th>" for h in hv) + "</tr>"
          + "<tr><td class='rn'>sin</td>" + "".join(f"<td>{v}</td>" for v in sinv) + "</tr>"
          + "<tr><td class='rn'>cos</td>" + "".join(f"<td>{v}</td>" for v in cosv) + "</tr>")
    t3 = page(ORANGE, "Теория · 3", "Какую теорему выбрать", f"""
<div style="display:flex;flex-direction:column;gap:26px">
<div class="box"><table class="ch"><tr><th>Дано</th><th>Найти</th><th>Теорема</th></tr>{tb}</table></div>
<div class="box"><table class="tv">{vt}</table></div></div>""",
              f""".ch{{border-collapse:collapse;width:100%;font-size:32px}}.ch th{{text-align:left;font-size:24px;color:{MUTED};text-transform:uppercase;letter-spacing:.04em;padding-bottom:8px}}
.ch td{{padding:12px 6px;border-top:2px solid #eceae2}}
.tv{{border-collapse:collapse;width:100%;font-size:36px;font-weight:600;text-align:center}}.tv th{{color:var(--acc);font-size:30px;padding-bottom:10px}}
.tv td{{padding:12px 4px;border-top:2px solid #eceae2}}.tv .rn{{text-align:left;font-weight:700}}""")

    def deg(a): return math.radians(a)
    def at(r, a): return (r * math.cos(deg(a)), r * math.sin(deg(a)))

    q = {"color": BLUE, "bold": True}
    f1 = tri((0, 0), (8, 0), at(5, 60), BLUE, ang=[("A", "B", "C", "60°")], sides=[("A", "B", "8", {}), ("A", "C", "5", {}), ("B", "C", "?", q)]).svg()
    f2 = tri((0, 0), (8, 0), at(7, 120), BLUE, ang=[("A", "B", "C", "120°")], sides=[("A", "B", "8", {}), ("A", "C", "7", {}), ("B", "C", "?", q)],
             lab=[("A", 4, -36), ("B", 22, -14), ("C", -24, 20)]).svg()
    f3 = tri((0, 0), (3 * math.sqrt(2), 0), at(5, 45), BLUE, ang=[("A", "B", "C", "45°")], sides=[("A", "B", "3√2", {}), ("A", "C", "5", {}), ("B", "C", "?", q)]).svg()
    cx = 33 / 14; cy = math.sqrt(9 - cx * cx)
    f4 = tri((0, 0), (7, 0), (cx, cy), BLUE, ang=[("C", "A", "B", "?")], sides=[("A", "B", "7", {}), ("A", "C", "3", {}), ("B", "C", "5", {})]).svg()
    cx = 53 / 16; cy = math.sqrt(25 - cx * cx)
    f5 = tri((0, 0), (8, 0), (cx, cy), BLUE, sides=[("A", "B", "8", {}), ("A", "C", "5", {}), ("B", "C", "6", {})]).svg()
    # parallelogram
    Fp = Fig({"A": (0, 0), "D": (8, 0), "B": at(5, 60), "C": (8 + 2.5, 5 * math.sin(deg(60)))})
    Fp.poly("ADCB", fill=BLUE, opacity=0.10); Fp.line("A", "C", sw=3, dash="10 8", stroke=BLUE); Fp.line("B", "D", sw=3, dash="10 8", stroke=BLUE)
    Fp.angle("A", "D", "B", r=60, text="60°", color=BLUE, off=34)
    Fp.side("A", "D", "8", size=36); Fp.side("A", "B", "5", size=36)
    for k in "ABCD": Fp.dot(k)
    labels(Fp, [("A", -22, -14), ("D", 22, -14), ("B", -10, 32), ("C", 10, 32)])
    f6 = Fp.svg()
    g = {"color": GREEN, "bold": True}
    f7 = tri((0, 0), (12 * math.sin(deg(75)), 0), at(12 * math.sin(deg(60)), 45), GREEN, ang=[("A", "B", "C", "45°"), ("B", "C", "A", "60°")],
             sides=[("B", "C", "6√2", {}), ("A", "C", "?", g)]).svg()
    f8 = tri((0, 0), (16 * math.sin(deg(105)), 0), at(16 * math.sin(deg(45)), 30), GREEN, ang=[("A", "B", "C", "30°"), ("B", "C", "A", "45°")],
             sides=[("B", "C", "8", {}), ("A", "C", "?", g)]).svg()
    R9 = 4 * math.sqrt(3)
    p9 = lambda d: (R9 * math.cos(deg(d)), R9 * math.sin(deg(d)))
    F9 = tri(p9(90), p9(150), p9(30), GREEN, ang=[("A", "C", "B", "120°")], sides=[("B", "C", "12", {})], circ=((0, 0), R9),
             lab=[("A", 0, 34), ("B", -28, 6), ("C", 28, 6), ("O", 0, -28)])
    F9.line("O", p9(-60), stroke=GREEN, sw=3, dash="8 6"); F9.text_at(p9(-60), "R = ?", dx=-74, dy=40, size=32, color=GREEN, weight=700)
    f9 = F9.svg()
    p10 = lambda d: (10 * math.cos(deg(d)), 10 * math.sin(deg(d)))
    F10 = tri(p10(240), p10(300), p10(100), GREEN, ang=[("C", "A", "B", "30°")], sides=[("A", "B", "?", g)], circ=((0, 0), 10),
              lab=[("A", -24, -18), ("B", 24, -18), ("C", 0, 34), ("O", 26, 10)])
    F10.line("O", p10(10), stroke=GREEN, sw=3, dash="8 6"); F10.text_at(p10(10), "R = 10", dx=-110, dy=30, size=30, color=GREEN, weight=700)
    f10 = F10.svg()
    A11 = (8.485 * math.cos(deg(105)), 8.485 * math.sin(deg(105)))
    F11 = Fig({"B": (0, 0), "C": (6, 0), "A": A11})
    F11.poly("BCA", fill=GREEN, opacity=0.10)
    F11.angle("B", "C", "A", r=50, text="105°", color=GREEN, off=40); F11.angle("C", "A", "B", r=62, text="45°", color=GREEN, off=34)
    F11.side("B", "C", "6", size=36); F11.side("B", "A", "?", size=36, color=GREEN, bold=True)
    for k in "ABC": F11.dot(k)
    labels(F11, [("B", -22, -14), ("C", 22, -14), ("A", 0, 32)])
    f11 = F11.svg()
    f12 = tri((0, 0), (8, 0), (2.5, 2.5 * math.sqrt(3)), VIOLET, sides=[("A", "B", "8", {}), ("A", "C", "5", {}), ("B", "C", "7", {})]).svg()

    T = [
        ("Теорема косинусов", f"В треугольнике {P('ABC')}: {P('AB')} = 8, {P('AC')} = 5, ∠{P('A')} = 60°.", f"{P('BC')}.", f1),
        ("Теорема косинусов", f"В треугольнике {P('ABC')}: {P('AB')} = 8, {P('AC')} = 7, ∠{P('A')} = 120°.", f"{P('BC')}.", f2),
        ("Теорема косинусов", f"В треугольнике {P('ABC')}: {P('AB')} = 3√2, {P('AC')} = 5, ∠{P('A')} = 45°.", f"{P('BC')}.", f3),
        ("Теорема косинусов", "Стороны треугольника равны 3, 5 и 7.", "наибольший угол треугольника.", f4),
        ("Теорема косинусов", "Стороны треугольника равны 5, 6 и 8.", "вид треугольника: остроугольный, прямоугольный или тупоугольный?", f5),
        ("Теорема косинусов", "Стороны параллелограмма равны 5 и 8, острый угол равен 60°.", "обе диагонали параллелограмма.", f6),
        ("Теорема синусов", f"В треугольнике {P('ABC')}: ∠{P('A')} = 45°, ∠{P('B')} = 60°, {P('BC')} = 6√2.", f"{P('AC')}.", f7),
        ("Теорема синусов", f"В треугольнике {P('ABC')}: ∠{P('A')} = 30°, ∠{P('B')} = 45°, {P('BC')} = 8.", f"{P('AC')} и радиус описанной окружности.", f8),
        ("Теорема синусов", f"В треугольнике {P('ABC')}: ∠{P('A')} = 120°, {P('BC')} = 12.", "радиус описанной окружности.", f9),
        ("Теорема синусов", f"Радиус окружности, описанной около треугольника {P('ABC')}, равен 10, ∠{P('C')} = 30°.", f"{P('AB')}.", f10),
        ("Теорема синусов", f"В треугольнике {P('ABC')}: ∠{P('B')} = 105°, ∠{P('C')} = 45°, {P('BC')} = 6.", f"{P('AB')}.", f11),
        ("Задача со звёздочкой", "<b>★</b> Стороны треугольника равны 5, 7 и 8.", "радиус описанной окружности.", f12),
    ]
    ANS = [
        ("1", "7", "64 + 25 − 2 · 8 · 5 · ½ = 49"),
        ("2", "13", "64 + 49 + 2 · 8 · 7 · ½ = 169"),
        ("3", "√13", "18 + 25 − 2 · 3√2 · 5 · √2/2 = 13"),
        ("4", "120°", "cos = (9 + 25 − 49) / 30 = −½"),
        ("5", "тупоугольный", "8² = 64 > 5² + 6² = 61"),
        ("6", "7 и √129", "25 + 64 ∓ 2 · 5 · 8 · ½ = 49 и 129"),
        ("7", "AC = 6√3", "6√2 / sin 45° = 12;  AC = 12 · sin 60°"),
        ("8", "AC = 8√2,  R = 8", "8 / sin 30° = 16 = 2R;  AC = 16 · sin 45°"),
        ("9", "R = 4√3", "2R = 12 / sin 120° = 24/√3 = 8√3"),
        ("10", "AB = 10", "AB = 2R · sin 30° = 20 · ½"),
        ("11", "AB = 6√2", "∠A = 30°;  6 / sin 30° = 12;  AB = 12 · sin 45°"),
        ("12", "R = 7√3/3", "угол против 7: cos = (25 + 64 − 49)/80 = ½ ⇒ 60°;  2R = 7 / sin 60°"),
    ]
    pages = [("00_cover", cover("Геометрия · решение треугольников", "Теоремы синусов<br>и косинусов", [
        ("Теория", "формулы, выбор теоремы, таблица значений", ORANGE), ("Теорема косинусов", "задачи 1–6", BLUE),
        ("Теорема синусов", "задачи 7–11", GREEN), ("Задача со звёздочкой", "задача 12", VIOLET)])),
        ("01_teoriya_kosinusov", t1), ("02_teoriya_sinusov", t2), ("03_teoriya_vybor", t3)]
    for i, (sec, txt, ask, fig) in enumerate(T, 1):
        pages.append((f"{i+3:02d}_zadacha_{i:02d}", task_page(i, sec, txt, ask, fig)))
    return "sin_cos", pages, answers("Ответы: теоремы синусов и косинусов", ANS)


def render(builder):
    name, pages, ans = builder()
    out = os.path.join(HERE, name + "_cards"); os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1920, "height": 1080})
        for fn, html in pages:
            pg.set_content(html); pg.wait_for_timeout(120)
            pg.screenshot(path=os.path.join(out, fn + ".png"))
        pg.set_content(ans); pg.wait_for_timeout(120)
        pg.screenshot(path=os.path.join(HERE, name + "_answers.png"))
        b.close()
    print(name, len(pages))


which = sys.argv[1:] or ["sim", "law"]
if "sim" in which: render(sim_set)
if "law" in which: render(law_set)
