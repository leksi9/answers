import math, os
from playwright.sync_api import sync_playwright

OUT = os.path.join(os.path.dirname(__file__), "cards")
os.makedirs(OUT, exist_ok=True)

INK = "#1d2540"
MUTED = "#6b7390"
SECTIONS = {
    "Разминка": "#1f9d6b",
    "Основной уровень": "#2f6fe0",
    "Мостик к стереометрии": "#8a4fd8",
    "Теория": "#e0782f",
}

# ---------- SVG geometry helpers ----------
class Fig:
    def __init__(self, pts, W=780, H=660, margin=90, extra=()):
        self.p = dict(pts)
        xs = [x for x, y in list(self.p.values()) + list(extra)]
        ys = [y for x, y in list(self.p.values()) + list(extra)]
        self.minx, self.maxx, self.miny, self.maxy = min(xs), max(xs), min(ys), max(ys)
        sx = (W - 2 * margin) / max(self.maxx - self.minx, 1e-9)
        sy = (H - 2 * margin) / max(self.maxy - self.miny, 1e-9)
        self.s = min(sx, sy)
        self.ox = (W - self.s * (self.maxx - self.minx)) / 2
        self.oy = (H - self.s * (self.maxy - self.miny)) / 2
        self.W, self.H = W, H
        self.parts = []

    def T(self, q):
        if isinstance(q, str):
            q = self.p[q]
        x, y = q
        return (self.ox + (x - self.minx) * self.s, self.H - (self.oy + (y - self.miny) * self.s))

    def add(self, s):
        self.parts.append(s)

    def poly(self, names, fill="none", stroke=INK, sw=4, dash=None, opacity=1):
        pts = " ".join(f"{self.T(n)[0]:.1f},{self.T(n)[1]:.1f}" for n in names)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<polygon points="{pts}" fill="{fill}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"{d}/>')

    def line(self, a, b, stroke=INK, sw=4, dash=None):
        (x1, y1), (x2, y2) = self.T(a), self.T(b)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"{d}/>')

    def dot(self, a, r=7, fill=INK):
        x, y = self.T(a)
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"/>')

    def label(self, a, text, dx=0, dy=0, size=44, color=INK, sub=None):
        """Point label in italic serif; dx,dy in screen px (dy positive = up)."""
        x, y = self.T(a)
        subs = f'<tspan font-size="{int(size*0.62)}" dy="10">{sub}</tspan>' if sub else ""
        self.add(f'<text x="{x+dx:.1f}" y="{y-dy:.1f}" font-family="Latin Modern Roman" font-style="italic" font-size="{size}" fill="{color}" text-anchor="middle" dominant-baseline="middle">{text}{subs}</text>')

    def side(self, a, b, text, off=34, size=38, color=INK, flip=False, bold=False):
        (x1, y1), (x2, y2) = self.T(a), self.T(b)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        nx, ny = -(y2 - y1), (x2 - x1)
        L = math.hypot(nx, ny)
        nx, ny = nx / L, ny / L
        pts = [self.T(q) for q in self.p.values()]
        cx = sum(x for x, _ in pts) / len(pts); cy = sum(y for _, y in pts) / len(pts)
        if (mx - cx) * nx + (my - cy) * ny < 0:
            nx, ny = -nx, -ny
        if flip:
            nx, ny = -nx, -ny
        w = "700" if bold else "500"
        self.add(f'<text x="{mx+nx*off:.1f}" y="{my+ny*off:.1f}" font-family="Inter" font-weight="{w}" font-size="{size}" fill="{color}" text-anchor="middle" dominant-baseline="middle">{text}</text>')

    def text_at(self, q, text, dx=0, dy=0, size=38, color=INK, weight=500):
        x, y = self.T(q)
        self.add(f'<text x="{x+dx:.1f}" y="{y-dy:.1f}" font-family="Inter" font-weight="{weight}" font-size="{size}" fill="{color}" text-anchor="middle" dominant-baseline="middle">{text}</text>')

    def angle(self, v, a, b, r=62, text=None, color=None, off=46, size=34):
        color = color or SECTIONS["Теория"]
        V = self.T(v); A = self.T(a); B = self.T(b)
        a1 = math.atan2(A[1] - V[1], A[0] - V[0])
        a2 = math.atan2(B[1] - V[1], B[0] - V[0])
        d = (a2 - a1) % (2 * math.pi)
        if d > math.pi:
            a1, a2 = a2, a1
            d = 2 * math.pi - d
        p1 = (V[0] + r * math.cos(a1), V[1] + r * math.sin(a1))
        p2 = (V[0] + r * math.cos(a2), V[1] + r * math.sin(a2))
        self.add(f'<path d="M {p1[0]:.1f} {p1[1]:.1f} A {r} {r} 0 0 1 {p2[0]:.1f} {p2[1]:.1f}" fill="none" stroke="{color}" stroke-width="4"/>')
        if text:
            m = a1 + d / 2
            self.add(f'<text x="{V[0]+(r+off)*math.cos(m):.1f}" y="{V[1]+(r+off)*math.sin(m):.1f}" font-family="Inter" font-weight="600" font-size="{size}" fill="{color}" text-anchor="middle" dominant-baseline="middle">{text}</text>')

    def right(self, v, a, b, s=22, color=INK):
        V = self.T(v); A = self.T(a); B = self.T(b)
        ua = ((A[0]-V[0]), (A[1]-V[1])); la = math.hypot(*ua); ua = (ua[0]/la, ua[1]/la)
        ub = ((B[0]-V[0]), (B[1]-V[1])); lb = math.hypot(*ub); ub = (ub[0]/lb, ub[1]/lb)
        p1 = (V[0]+ua[0]*s, V[1]+ua[1]*s)
        p2 = (p1[0]+ub[0]*s, p1[1]+ub[1]*s)
        p3 = (V[0]+ub[0]*s, V[1]+ub[1]*s)
        self.add(f'<polyline points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" fill="none" stroke="{color}" stroke-width="3"/>')

    def ticks(self, a, b, n=1, color=INK, size=16):
        (x1, y1), (x2, y2) = self.T(a), self.T(b)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ux, uy = x2 - x1, y2 - y1
        L = math.hypot(ux, uy); ux, uy = ux / L, uy / L
        nx, ny = -uy, ux
        for i in range(n):
            o = (i - (n - 1) / 2) * 10
            cx, cy = mx + ux * o, my + uy * o
            self.add(f'<line x1="{cx-nx*size:.1f}" y1="{cy-ny*size:.1f}" x2="{cx+nx*size:.1f}" y2="{cy+ny*size:.1f}" stroke="{color}" stroke-width="4" stroke-linecap="round"/>')

    def svg(self):
        return f'<svg viewBox="0 0 {self.W} {self.H}" width="{self.W}" height="{self.H}" xmlns="http://www.w3.org/2000/svg">' + "".join(self.parts) + "</svg>"


def P(t):
    """Italic math letter for HTML text. 'A1' -> A with subscript 1."""
    if len(t) == 2 and t[1].isdigit():
        return f'<i class="m">{t[0]}</i><sub>{t[1]}</sub>'
    return f'<i class="m">{t}</i>'


# ---------- page templates ----------
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1920px;height:1080px;background:#fbfaf6;font-family:Inter,sans-serif;color:%(ink)s;overflow:hidden}
.card{position:relative;width:1920px;height:1080px;padding:84px 100px}
.bar{position:absolute;left:0;top:0;width:100%%;height:14px;background:var(--acc)}
.tag{display:inline-flex;align-items:center;gap:18px;font-size:30px;font-weight:600;color:var(--acc);letter-spacing:.02em;text-transform:uppercase}
.num{display:inline-flex;align-items:center;justify-content:center;width:84px;height:84px;border-radius:22px;background:var(--acc);color:#fff;font-size:46px;font-weight:700;text-transform:none;letter-spacing:0}
.foot{position:absolute;left:100px;bottom:48px;font-size:24px;color:%(muted)s}
i.m{font-family:'Latin Modern Roman',serif;font-style:italic;font-size:1.12em}
sub{font-size:.6em}
""" % {"ink": INK, "muted": MUTED}

FOOT = "Повторение планиметрии · площади и теорема Фалеса"


def task_page(n, section, text_html, ask_html, fig_svg):
    acc = SECTIONS[section]
    return f"""<html><head><meta charset="utf-8"><style>{CSS}
.grid{{display:grid;grid-template-columns:1fr 780px;gap:60px;align-items:center;height:820px;margin-top:20px}}
.cond{{font-size:50px;line-height:1.42;font-weight:450}}
.ask{{margin-top:54px;padding:30px 38px;border-left:10px solid var(--acc);background:color-mix(in srgb,var(--acc) 9%,white);border-radius:0 20px 20px 0;font-size:48px;line-height:1.35;font-weight:600}}
.ask b{{color:var(--acc);font-weight:700}}
.figbox{{width:780px;height:660px;background:#fff;border-radius:28px;box-shadow:0 2px 0 rgba(29,37,64,.06),0 10px 40px rgba(29,37,64,.07)}}
</style></head><body><div class="card" style="--acc:{acc}"><div class="bar"></div>
<div class="tag"><span class="num">{n}</span>{section}</div>
<div class="grid"><div><div class="cond">{text_html.replace(" = ", "&nbsp;=&nbsp;").replace(" : ", "&nbsp;:&nbsp;")}</div><div class="ask"><b>Найдите:</b> {ask_html.replace(" = ", "&nbsp;=&nbsp;")}</div></div>
<div class="figbox">{fig_svg}</div></div>
<div class="foot">{FOOT}</div></div></body></html>"""


# ---------- figures ----------
ACC = SECTIONS

def f1():
    F = Fig({"A": (0, 0), "B": (8, 0), "C": (6 * math.cos(math.radians(30)), 3)})
    F.poly("ABC", fill=ACC["Разминка"], opacity=0.10)
    F.angle("A", "B", "C", r=80, text="30°", color=ACC["Разминка"], off=48)
    F.side("A", "B", "8"); F.side("A", "C", "6")
    for k in "ABC": F.dot(k)
    F.label("A", "A", -34, -18); F.label("B", "B", 34, -18); F.label("C", "C", 10, 40)
    return F.svg()

def f2():
    b = (5 * math.cos(math.radians(30)), 2.5)
    F = Fig({"A": (0, 0), "D": (8, 0), "B": b, "C": (b[0] + 8, b[1])})
    F.poly("ABCD", fill=ACC["Разминка"], opacity=0.10)
    F.angle("B", "A", "C", r=56, text="150°", color=ACC["Разминка"], off=40)
    F.side("A", "D", "8"); F.side("A", "B", "5")
    for k in "ABCD": F.dot(k)
    F.label("A", "A", -30, -20); F.label("D", "D", 30, -20); F.label("B", "B", -10, 40); F.label("C", "C", 30, 30)
    return F.svg()

def f3():
    F = Fig({"A": (-12, 0), "B": (0, 5), "C": (12, 0), "D": (0, -5), "O": (0, 0)})
    F.poly("ABCD", fill=ACC["Разминка"], opacity=0.10)
    F.line("A", "C", dash="12 10", sw=3); F.line("B", "D", dash="12 10", sw=3)
    F.right("O", "C", "B", s=20)
    F.text_at((6, 0), "24", dy=-30, color=ACC["Разминка"], weight=700)
    F.text_at((0, -2.5), "10", dx=-34, color=ACC["Разминка"], weight=700)
    for k in "ABCD": F.dot(k)
    F.label("A", "A", -34, 0); F.label("C", "C", 34, 0); F.label("B", "B", 0, 36); F.label("D", "D", 0, -36)
    return F.svg()

def f4():
    F = Fig({"A": (0, 0), "D": (16, 0), "B": (6, 8), "C": (10, 8), "H": (6, 0)})
    F.poly(["A", "B", "C", "D"], fill=ACC["Разминка"], opacity=0.10)
    F.line("B", "H", dash="12 10", sw=3, stroke=ACC["Разминка"]); F.right("H", "D", "B")
    F.side("A", "D", "16"); F.side("B", "C", "4"); F.side("A", "B", "10"); F.side("C", "D", "10")
    F.text_at((6, 4), "h", dx=-26, color=ACC["Разминка"], weight=700)
    for k in "ABCDH": F.dot(k)
    F.label("A", "A", -30, -20); F.label("D", "D", 30, -20); F.label("B", "B", -12, 38); F.label("C", "C", 12, 38); F.label("H", "H", 0, -40)
    return F.svg()

def f5():
    F = Fig({"A": (0, 0), "C": (14, 0), "B": (5, 12), "H": (5, 0)})
    F.poly("ABC", fill=ACC["Основной уровень"], opacity=0.10)
    F.line("B", "H", dash="12 10", sw=3, stroke=ACC["Основной уровень"]); F.right("H", "C", "B")
    F.side("A", "C", "14"); F.side("A", "B", "13"); F.side("B", "C", "15")
    F.text_at((5, 6), "h", dx=-26, color=ACC["Основной уровень"], weight=700)
    for k in "ABCH": F.dot(k)
    F.label("A", "A", -30, -20); F.label("C", "C", 30, -20); F.label("B", "B", 0, 40); F.label("H", "H", 0, -40)
    return F.svg()

def f6():
    F = Fig({"A": (0, 0), "B": (10, 0), "C": (3, 7), "M": (4, 0)})
    F.poly("AMC", fill=ACC["Основной уровень"], opacity=0.22, sw=0, stroke="none")
    F.poly("ABC"); F.line("M", "C")
    F.side("A", "M", "2k", color=ACC["Основной уровень"], bold=True)
    F.side("M", "B", "3k", color=ACC["Основной уровень"], bold=True)
    for k in "ABCM": F.dot(k)
    F.label("A", "A", -30, -20); F.label("B", "B", 30, -20); F.label("C", "C", 0, 40); F.label("M", "M", 0, -40)
    return F.svg()

def f7():
    A, C, B = (0, 0), (10, 0), (3.5, 7)
    M = ((A[0]+B[0])/2, (A[1]+B[1])/2); N = ((B[0]+C[0])/2, (B[1]+C[1])/2)
    F = Fig({"A": A, "B": B, "C": C, "M": M, "N": N})
    F.poly(["A", "M", "N", "C"], fill=ACC["Основной уровень"], opacity=0.22, sw=0, stroke="none")
    F.poly("ABC"); F.line("M", "N", stroke=ACC["Основной уровень"], sw=5)
    F.ticks("A", "M", 1); F.ticks("M", "B", 1); F.ticks("B", "N", 2); F.ticks("N", "C", 2)
    for k in "ABCMN": F.dot(k)
    F.label("A", "A", -30, -20); F.label("C", "C", 30, -20); F.label("B", "B", 0, 40); F.label("M", "M", -36, 6); F.label("N", "N", 36, 6)
    return F.svg()

def f8():
    A, B, C = (0, 0), (10, 0), (3.5, 7)
    mid = lambda p, q: ((p[0]+q[0])/2, (p[1]+q[1])/2)
    K, L, Q = mid(A, B), mid(B, C), mid(A, C)
    O = ((A[0]+B[0]+C[0])/3, (A[1]+B[1]+C[1])/3)
    F = Fig({"A": A, "B": B, "C": C, "K": K, "L": L, "Q": Q, "O": O})
    F.poly("AOB", fill=ACC["Основной уровень"], opacity=0.22, sw=0, stroke="none")
    F.poly("ABC")
    for a, b in (("A", "L"), ("B", "Q"), ("C", "K")):
        F.line(a, b, sw=3)
    F.ticks("A", "K", 1); F.ticks("K", "B", 1); F.ticks("B", "L", 2); F.ticks("L", "C", 2); F.ticks("A", "Q", 3); F.ticks("Q", "C", 3)
    for k in "ABCO": F.dot(k)
    F.label("A", "A", -30, -20); F.label("B", "B", 30, -20); F.label("C", "C", 0, 40); F.label("O", "O", 0, 38)
    return F.svg()

def f9():
    u = (1, 0); a = math.radians(32); v = (math.cos(a), math.sin(a))
    pt = lambda d, t: (d[0]*t, d[1]*t)
    pts = {"O": (0, 0), "A": pt(u, 3), "B": pt(u, 8), "A1": pt(v, 4.5), "B1": pt(v, 12), "R1": pt(u, 11.5), "R2": pt(v, 14)}
    F = Fig(pts, extra=[(0, -1)])
    acc = ACC["Основной уровень"]
    F.line("O", "R1"); F.line("O", "R2")
    def ext(p, q, k=0.18):
        p, q = F.p[p], F.p[q]; dx, dy = q[0]-p[0], q[1]-p[1]
        return (p[0]-dx*k, p[1]-dy*k), (q[0]+dx*k, q[1]+dy*k)
    F.line(*ext("A", "A1"), stroke=acc, sw=4); F.line(*ext("B", "B1"), stroke=acc, sw=4)
    F.side("O", "A", "3"); F.side("A", "B", "5")
    F.side("O", "A1", "4,5", off=42); F.side("A1", "B1", "?", off=36, color=acc, bold=True, size=48)
    for k in ("O", "A", "B", "A1", "B1"): F.dot(k)
    F.label("O", "O", -30, 4); F.label("A", "A", 18, -34); F.label("B", "B", 18, -34)
    F.label("A1", "A", -4, 48, sub="1"); F.label("B1", "B", -26, 28, sub="1")
    return F.svg()

def f10():
    F = Fig({"A": (0, 0), "B": (10, 0)}, extra=[(0, -2.5), (0, 2.5)])
    F.line("A", "B", sw=5)
    F.dot("A", 9); F.dot("B", 9)
    F.label("A", "A", 0, 44); F.label("B", "B", 0, 44)
    return F.svg()

def f11():
    acc = ACC["Мостик к стереометрии"]
    F = Fig({"A": (0, 0), "D": (12, 0), "B": (3, 6), "C": (9, 6), "M": (1, 2), "N": (11, 2)})
    F.poly(["A", "B", "C", "D"], fill=acc, opacity=0.08)
    F.line("M", "N", stroke=acc, sw=5, dash="14 10")
    F.side("A", "D", "12"); F.side("B", "C", "6")
    F.side("A", "M", "k", off=30, color=acc, bold=True, flip=True); F.side("M", "B", "2k", off=36, color=acc, bold=True, flip=True)
    F.text_at((6, 2), "?", dy=30, size=52, color=acc, weight=700)
    for k in "ABCDMN": F.dot(k)
    F.label("A", "A", -30, -20); F.label("D", "D", 30, -20); F.label("B", "B", -12, 38); F.label("C", "C", 12, 38)
    F.label("M", "M", -36, 0); F.label("N", "N", 36, 0)
    return F.svg()


TASKS = [
    (1, "Разминка", "Две стороны треугольника равны 6 и 8, а угол между ними равен 30°.", "площадь треугольника.", f1),
    (2, "Разминка", "Стороны параллелограмма равны 5 и 8, а один из его углов равен 150°.", "площадь параллелограмма.", f2),
    (3, "Разминка", "Диагонали ромба равны 10 и 24.", "площадь ромба, его сторону и высоту.", f3),
    (4, "Разминка", "Основания равнобедренной трапеции равны 4 и 16, боковая сторона равна 10.", "площадь трапеции.", f4),
    (5, "Основной уровень", "Стороны треугольника равны 13, 14 и 15.", f"площадь треугольника и высоту {P('h')}, проведённую к стороне 14.", f5),
    (6, "Основной уровень", f"Точка {P('M')} лежит на стороне {P('AB')} треугольника {P('ABC')},<br>{P('AM')} : {P('MB')} = 2 : 3.<br>Площадь треугольника {P('ABC')} равна 50.", f"площадь треугольника {P('AMC')}.", f6),
    (7, "Основной уровень", f"Площадь треугольника {P('ABC')} равна 48.<br>{P('MN')} — его средняя линия.", f"площадь трапеции {P('AMNC')}.", f7),
    (8, "Основной уровень", f"Медианы треугольника {P('ABC')} пересекаются в точке {P('O')}.<br>Площадь треугольника {P('ABC')} равна 36.", f"площадь треугольника {P('AOB')}.", f8),
    (9, "Основной уровень", f"Точки {P('A')} и {P('B')} лежат на одной стороне угла {P('O')}, точки {P('A1')} и {P('B1')} — на другой, {P('A')}{P('A1')} ∥ {P('B')}{P('B1')}.<br>{P('OA')} = 3, {P('AB')} = 5, {P('O')}{P('A1')} = 4,5.", f"{P('A1')}{P('B1')}.", f9),
    (10, "Мостик к стереометрии", f"Дан отрезок {P('AB')}. Разделите его на 5 равных частей с помощью циркуля и линейки.", "почему построение верно? Объясните.", f10),
    (11, "Мостик к стереометрии", f"{P('ABCD')} — трапеция, {P('AD')} ∥ {P('BC')}, {P('AD')} = 12, {P('BC')} = 6.<br>Точка {P('M')} на {P('AB')}: {P('AM')} : {P('MB')} = 1 : 2.<br>{P('MN')} ∥ {P('AD')}, точка {P('N')} на {P('CD')}.", f"длину отрезка {P('MN')}.", f11),
]


# ---------- theory cards ----------
def mini(name, svg, formula, note):
    return f'<div class="t"><div class="tn">{name}</div><div class="ts">{svg}</div><div class="tf">{formula}</div><div class="tt">{note}</div></div>'

def small(pts, draw):
    F = Fig(pts, W=300, H=150, margin=24)
    draw(F)
    return F.svg()

def theory1():
    acc = SECTIONS["Теория"]
    def tri(F):
        F.poly("ABC", fill=acc, opacity=0.12, sw=3); F.line("C", "H", dash="7 6", sw=2.5, stroke=acc)
    def tri2(F):
        F.poly("ABC", fill=acc, opacity=0.12, sw=3); F.angle("A", "B", "C", r=30, color=acc)
    def tri3(F):
        F.poly("ABC", fill=acc, opacity=0.12, sw=3)
    def rt(F):
        F.poly("ABC", fill=acc, opacity=0.12, sw=3); F.right("A", "B", "C", s=14)
    def par(F):
        F.poly("ABCD", fill=acc, opacity=0.12, sw=3); F.line("B", "H", dash="7 6", sw=2.5, stroke=acc)
    def rh(F):
        F.poly("ABCD", fill=acc, opacity=0.12, sw=3); F.line("A", "C", dash="7 6", sw=2.5, stroke=acc); F.line("B", "D", dash="7 6", sw=2.5, stroke=acc)
    def tr(F):
        F.poly("ABCD", fill=acc, opacity=0.12, sw=3); F.line("B", "H", dash="7 6", sw=2.5, stroke=acc)
    def q(F):
        F.poly("ABCD", fill=acc, opacity=0.12, sw=3); F.line("A", "C", dash="7 6", sw=2.5, stroke=acc); F.line("B", "D", dash="7 6", sw=2.5, stroke=acc)
    T = {"A": (0, 0), "B": (10, 0), "C": (3.5, 5), "H": (3.5, 0)}
    items = [
        mini("Треугольник", small(T, tri), f"S = ½ · {P('a')} · {P('h')}", "сторона и высота к ней"),
        mini("Треугольник", small(T, tri2), f"S = ½ · {P('a')} · {P('b')} · sin {P('C')}", "две стороны и угол между ними"),
        mini("Формула Герона", small(T, tri3), f"S = √{P('p')}({P('p')}−{P('a')})({P('p')}−{P('b')})({P('p')}−{P('c')})", f"{P('p')} — полупериметр"),
        mini("Прямоугольный треугольник", small({"A": (0, 0), "B": (10, 0), "C": (0, 5)}, rt), f"S = ½ · {P('a')} · {P('b')}", "произведение катетов пополам"),
        mini("Параллелограмм", small({"A": (0, 0), "B": (3, 5), "C": (13, 5), "D": (10, 0), "H": (3, 0)}, par), f"S = {P('a')} · {P('h')} = {P('a')} · {P('b')} · sin α", "основание на высоту"),
        mini("Ромб", small({"A": (0, 0), "B": (6, 3), "C": (12, 0), "D": (6, -3)}, rh), f"S = ½ · {P('d')}<sub>1</sub> · {P('d')}<sub>2</sub>", "через диагонали"),
        mini("Трапеция", small({"A": (0, 0), "B": (3, 5), "C": (8, 5), "D": (13, 0), "H": (3, 0)}, tr), f"S = ½ · ({P('a')} + {P('b')}) · {P('h')}", "полусумма оснований на высоту"),
        mini("Выпуклый четырёхугольник", small({"A": (0, 0), "B": (4, 5), "C": (12, 4), "D": (10, -1)}, q), f"S = ½ · {P('d')}<sub>1</sub> · {P('d')}<sub>2</sub> · sin φ", "φ — угол между диагоналями"),
    ]
    return f"""<html><head><meta charset="utf-8"><style>{CSS}
.card{{padding-top:60px}}
h1{{font-size:60px;font-weight:700;margin:14px 0 26px}}
.g{{display:grid;grid-template-columns:repeat(4,1fr);gap:24px}}
.t{{background:#fff;border-radius:24px;padding:22px 24px 24px;box-shadow:0 2px 0 rgba(29,37,64,.05),0 8px 30px rgba(29,37,64,.06);height:340px;display:flex;flex-direction:column}}
.tn{{font-size:25px;font-weight:600;color:{MUTED}}}
.ts svg{{width:100%;height:auto;display:block;margin:4px 0}}
.tf{{font-size:34px;font-weight:600;margin-top:auto;white-space:nowrap}}
.tt{{font-size:22px;color:{MUTED};margin-top:8px}}
</style></head><body><div class="card" style="--acc:{acc}"><div class="bar"></div>
<div class="tag">Теория · 1</div><h1>Формулы площадей</h1><div class="g">{''.join(items)}</div>
<div class="foot">{FOOT}</div></div></body></html>"""

def theory2():
    acc = SECTIONS["Теория"]
    # Thales figure
    u = (1, 0); a = math.radians(30); v = (math.cos(a), math.sin(a))
    pt = lambda d, t: (d[0]*t, d[1]*t)
    F = Fig({"O": (0, 0), "A": pt(u, 3), "B": pt(u, 7), "A1": pt(v, 4.2), "B1": pt(v, 9.8), "R1": pt(u, 10), "R2": pt(v, 12)}, W=740, H=290, margin=44, extra=[(0, -0.6)])
    F.line("O", "R1"); F.line("O", "R2")
    def ext(p, q, k=0.16):
        p, q = F.p[p], F.p[q]; dx, dy = q[0]-p[0], q[1]-p[1]
        return (p[0]-dx*k, p[1]-dy*k), (q[0]+dx*k, q[1]+dy*k)
    F.line(*ext("A", "A1"), stroke=acc); F.line(*ext("B", "B1"), stroke=acc)
    for k in ("O", "A", "B", "A1", "B1"): F.dot(k)
    F.label("O", "O", -28, 4); F.label("A", "A", 16, -32); F.label("B", "B", 16, -32)
    F.label("A1", "A", -24, 24, sub="1"); F.label("B1", "B", -24, 26, sub="1")
    thales = F.svg()
    return f"""<html><head><meta charset="utf-8"><style>{CSS}
h1{{font-size:60px;font-weight:700;margin:22px 0 30px}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:40px;height:700px}}
.box{{background:#fff;border-radius:26px;padding:34px 40px;box-shadow:0 2px 0 rgba(29,37,64,.05),0 8px 30px rgba(29,37,64,.06)}}
.box h2{{font-size:36px;font-weight:700;margin-bottom:28px;color:var(--acc)}}
.r{{font-size:34px;line-height:1.4;margin-bottom:30px}}
.r b{{font-weight:650}}
.f{{font-size:40px;font-weight:600;display:flex;align-items:center;justify-content:center;gap:18px;margin:0 0 8px}}
.fr{{display:inline-flex;flex-direction:column;align-items:center}}
.fr span:first-child{{border-bottom:3px solid {INK};padding:0 10px 6px}}
.fr span:last-child{{padding-top:6px}}
.note{{font-size:26px;color:{MUTED};line-height:1.4;text-align:center}}
</style></head><body><div class="card" style="--acc:{acc}"><div class="bar"></div>
<div class="tag">Теория · 2</div><h1>Отношения площадей и теорема Фалеса</h1>
<div class="g">
<div class="box"><h2>Отношения площадей</h2>
<div class="r"><b>Общая высота</b> → площади треугольников относятся как их основания.</div>
<div class="r"><b>Медиана</b> делит треугольник на два равновеликих треугольника.</div>
<div class="r"><b>Три медианы</b> делят треугольник на 6 равновеликих частей.</div>
<div class="r"><b>Подобие</b> с коэффициентом {P('k')} → площади относятся как {P('k')}².</div>
</div>
<div class="box"><h2>Теорема Фалеса</h2>
<div class="r" style="margin-bottom:0">Параллельные прямые, пересекающие стороны угла, отсекают на них <b>пропорциональные</b> отрезки:</div>
{thales}
<div class="f"><span class="fr"><span>{P('OA')}</span><span>{P('AB')}</span></span><span>=</span><span class="fr"><span>{P('O')}{P('A1')}</span><span>{P('A1')}{P('B1')}</span></span></div>
<div class="note">Равные отрезки на одной стороне → равные на другой</div>
</div>
</div>
<div class="foot">{FOOT}</div></div></body></html>"""

def cover():
    acc = SECTIONS["Основной уровень"]
    rows = "".join(f'<div class="row"><span class="dot" style="background:{c}"></span><b>{t}</b><span class="d">{d}</span></div>' for t, d, c in [
        ("Теория", "формулы площадей, отношения, теорема Фалеса", SECTIONS["Теория"]),
        ("Разминка", "задачи 1–4", SECTIONS["Разминка"]),
        ("Основной уровень", "задачи 5–9", SECTIONS["Основной уровень"]),
        ("Мостик к стереометрии", "задачи 10–11", SECTIONS["Мостик к стереометрии"]),
    ])
    return f"""<html><head><meta charset="utf-8"><style>{CSS}
.c{{display:flex;flex-direction:column;justify-content:center;height:880px}}
.k{{font-size:34px;font-weight:600;color:{MUTED};letter-spacing:.04em;text-transform:uppercase}}
h1{{font-size:96px;line-height:1.08;font-weight:750;margin:26px 0 70px;max-width:1500px}}
.row{{display:flex;align-items:center;gap:26px;font-size:40px;margin-bottom:26px}}
.row b{{font-weight:650;min-width:520px}}
.d{{color:{MUTED}}}
.dot{{width:26px;height:26px;border-radius:50%}}
</style></head><body><div class="card" style="--acc:{acc}"><div class="bar" style="background:linear-gradient(90deg,{SECTIONS['Теория']},{SECTIONS['Разминка']},{SECTIONS['Основной уровень']},{SECTIONS['Мостик к стереометрии']})"></div>
<div class="c"><div class="k">Повторение планиметрии</div><h1>Площади фигур<br>и теорема Фалеса</h1>{rows}</div></div></body></html>"""


pages = [("00_cover", cover()), ("01_teoriya_ploshchadi", theory1()), ("02_teoriya_fales", theory2())]
for n, sec, txt, ask, fn in TASKS:
    pages.append((f"{n+2:02d}_zadacha_{n:02d}", task_page(n, sec, txt, ask, fn())))

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    for name, html in pages:
        pg.set_content(html)
        pg.wait_for_timeout(150)
        pg.screenshot(path=os.path.join(OUT, name + ".png"))
    b.close()
print("done", len(pages))
