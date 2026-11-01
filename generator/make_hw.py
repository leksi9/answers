import os, math
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "make_cards.py"), encoding="utf-8").read()
exec(src[: src.index("# ---------- figures ----------")])  # Fig, P, INK, MUTED
from playwright.sync_api import sync_playwright

GREEN, BLUE, VIOLET, ORANGE = "#1f9d6b", "#2f6fe0", "#8a4fd8", "#e0782f"


def fr(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'


def rt(pts, sides, angle_at, color, angle_text=""):
    F = Fig(pts, W=330, H=230, margin=40)
    F.poly("CAB", fill=color, opacity=0.10, sw=3)
    F.right("C", "A", "B", s=13)
    F.angle(angle_at[0], angle_at[1], angle_at[2], r=34, text=angle_text, color=color, off=22, size=20)
    for a, b, t in sides:
        F.side(a, b, t, off=20, size=22)
    for k in "ABC": F.dot(k, r=4)
    F.label("A", "A", 18, -10, size=26); F.label("B", "B", -6, 22, size=26); F.label("C", "C", -18, -10, size=26)
    return F.svg()


fig1 = rt({"C": (0, 0), "A": (12, 0), "B": (0, 5)}, [("C", "A", "12"), ("C", "B", "5")], ("A", "C", "B"), GREEN)
fig2 = rt({"C": (0, 0), "A": (16, 0), "B": (0, 12)}, [("A", "B", "20")], ("A", "C", "B"), GREEN)
fig3 = rt({"C": (0, 0), "A": (12, 0), "B": (0, 9)}, [("C", "B", "9")], ("A", "C", "B"), GREEN)
fig4 = rt({"C": (0, 0), "A": (24, 0), "B": (0, 7)}, [("A", "B", "25"), ("C", "B", "7")], ("B", "A", "C"), GREEN)
# task 4: put AC=7 as the leg opposite B -> relabel: draw with B at right angle side
F4 = Fig({"C": (0, 0), "B": (24, 0), "A": (0, 7)}, W=330, H=230, margin=40)
F4.poly("CBA", fill=GREEN, opacity=0.10, sw=3); F4.right("C", "B", "A", s=13)
F4.angle("B", "C", "A", r=40, color=GREEN)
F4.side("A", "B", "25", off=20, size=22); F4.side("C", "A", "7", off=20, size=22)
for k in "ABC": F4.dot(k, r=4)
F4.label("B", "B", 18, -10, size=26); F4.label("A", "A", -6, 22, size=26); F4.label("C", "C", -18, -10, size=26)
fig4 = F4.svg()
fig8 = rt({"C": (0, 0), "A": (5 * math.sqrt(3), 0), "B": (0, 5)}, [("C", "B", "5")], ("A", "C", "B"), BLUE, "30°")


def task(n, color, text, fig=None):
    f = f'<div class="fig">{fig}</div>' if fig else ""
    return f'<div class="task{" wf" if fig else ""}"><span class="n" style="background:{color}">{n}</span><div class="tx">{text}</div>{f}</div>'


blocks = [
    ("Часть 1. Прямоугольный треугольник", GREEN, [
        task(1, GREEN, f"В треугольнике {P('ABC')} угол {P('C')} прямой, {P('AC')}&nbsp;=&nbsp;12, {P('BC')}&nbsp;=&nbsp;5. Найдите sin&nbsp;{P('A')}, cos&nbsp;{P('A')} и tg&nbsp;{P('A')}.", fig1),
        task(2, GREEN, f"В треугольнике {P('ABC')} угол {P('C')} прямой, {P('AB')}&nbsp;=&nbsp;20, cos&nbsp;{P('A')}&nbsp;=&nbsp;0,8. Найдите {P('AC')} и {P('BC')}.", fig2),
        task(3, GREEN, f"В треугольнике {P('ABC')} угол {P('C')} прямой, {P('BC')}&nbsp;=&nbsp;9, tg&nbsp;{P('A')}&nbsp;=&nbsp;{fr('3','4')}. Найдите {P('AC')} и {P('AB')}.", fig3),
        task(4, GREEN, f"В треугольнике {P('ABC')} угол {P('C')} прямой, {P('AB')}&nbsp;=&nbsp;25, {P('AC')}&nbsp;=&nbsp;7. Найдите sin&nbsp;{P('B')} и cos&nbsp;{P('B')}.<div class='hint'>Внимание: теперь угол {P('B')}, а не {P('A')}. Какой катет для него противолежащий?</div>", fig4),
    ]),
    ("Часть 2. Таблица значений", BLUE, [
        task(5, BLUE, "Вычислите: <span class='ex'>4 cos 60° + √2 · sin 45°</span>"),
        task(6, BLUE, "Вычислите: <span class='ex'>tg 45° − 2 sin²30°</span>"),
        task(7, BLUE, "Вычислите: <span class='ex'>√3 · cos 30° − tg²60°</span>"),
        task(8, BLUE, f"В прямоугольном треугольнике катет, лежащий против угла 30°, равен 5. Найдите гипотенузу и второй катет.", fig8),
    ]),
    ("Часть 3. По одной функции найти остальные (угол α острый)", VIOLET, [
        task(9, VIOLET, f"cos&nbsp;α&nbsp;=&nbsp;0,6. Найдите sin&nbsp;α и tg&nbsp;α."),
        task(10, VIOLET, f"sin&nbsp;α&nbsp;=&nbsp;{fr('7','25')}. Найдите cos&nbsp;α и tg&nbsp;α."),
        task(11, VIOLET, f"cos&nbsp;α&nbsp;=&nbsp;{fr('2','3')}. Найдите sin&nbsp;α и tg&nbsp;α."),
        task(12, VIOLET, f"<b>★</b> sin&nbsp;α&nbsp;=&nbsp;{fr('2','5')}. Найдите cos&nbsp;α и tg&nbsp;α. Избавьтесь от корня в знаменателе."),
    ]),
]

memo = f"""<div class="memo"><div class="mt">Шпаргалка</div>
<div class="mg">
<div>sin α = {fr('противолежащий','гипотенуза')}</div>
<div>cos α = {fr('прилежащий','гипотенуза')}</div>
<div>tg α = {fr('противолежащий','прилежащий')}</div>
<div>sin²α + cos²α = 1</div></div>
<table class="tv"><tr><th></th><th>30°</th><th>45°</th><th>60°</th></tr>
<tr><td>sin</td><td>{fr('1','2')}</td><td>{fr('√2','2')}</td><td>{fr('√3','2')}</td></tr>
<tr><td>cos</td><td>{fr('√3','2')}</td><td>{fr('√2','2')}</td><td>{fr('1','2')}</td></tr>
<tr><td>tg</td><td>{fr('√3','3')}</td><td>1</td><td>√3</td></tr></table></div>"""

body = "".join(f'<h2 style="color:{c}">{t}</h2>' + "".join(ts) for t, c, ts in blocks)

CSSA = f"""
@page{{size:A4;margin:13mm 14mm 14mm}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Inter,sans-serif;color:{INK};font-size:12.5pt;line-height:1.45;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
i.m{{font-family:'Latin Modern Roman',serif;font-style:italic;font-size:1.12em}}
.fr{{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;margin:0 3px;line-height:1.1;font-size:.95em}}
.fr>span:first-child{{border-bottom:1.5px solid currentColor;padding:0 4px 2px}}.fr>span:last-child{{padding-top:2px}}
.head{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid {ORANGE};padding-bottom:8px;margin-bottom:12px}}
.k{{font-size:9.5pt;font-weight:600;color:{ORANGE};letter-spacing:.06em;text-transform:uppercase}}
h1{{font-size:22pt;font-weight:750;line-height:1.1;margin-top:2px}}
.who{{font-size:10pt;color:{MUTED};text-align:right;line-height:2;white-space:nowrap;flex:none}}
.memo{{display:grid;grid-template-columns:1fr 250px;gap:6px 18px;background:#fbf6ef;border-radius:10px;padding:10px 14px;margin-bottom:6px;align-items:center}}
.mt{{grid-column:1/-1;font-size:9.5pt;font-weight:700;color:{ORANGE};text-transform:uppercase;letter-spacing:.05em}}
.mg{{display:grid;grid-template-columns:1fr 1fr;gap:6px 14px;font-size:10.5pt;font-weight:600;align-items:center}}
.tv{{border-collapse:collapse;font-size:10.5pt;font-weight:600;text-align:center;width:100%}}
.tv th{{color:{ORANGE};font-size:9.5pt;padding-bottom:2px}}.tv td{{padding:2px 4px;border-top:1px solid #eadfcf}}.tv td:first-child{{text-align:left}}
h2{{font-size:13pt;font-weight:700;margin:14px 0 6px;break-after:avoid}}
.task{{display:flex;gap:12px;align-items:flex-start;padding:8px 0;border-top:1px solid #eceae2;break-inside:avoid}}
.task.wf{{align-items:center}}
.n{{flex:none;width:28px;height:28px;border-radius:8px;color:#fff;font-weight:700;font-size:11.5pt;display:flex;align-items:center;justify-content:center;margin-top:1px}}
.tx{{flex:1}}
.fig{{flex:none;width:200px}}.fig svg{{width:200px;height:auto;display:block}}
.ex{{font-weight:650;font-size:13.5pt;margin-left:4px}}
.hint{{font-size:10pt;color:{MUTED};margin-top:4px}}
"""

html = f"""<html><head><meta charset="utf-8"><style>{CSSA}</style></head><body>
<div class="head"><div><div class="k">Домашнее задание · 10 класс</div><h1>Тригонометрия: синус, косинус, тангенс</h1></div>
<div class="who">Имя: ____________________<br>Дата: ________</div></div>
{memo}{body}</body></html>"""

ANS = [
    ("1", "sin A = 5/13, cos A = 12/13, tg A = 5/12", "AB = 13 по Пифагору"),
    ("2", "AC = 16, BC = 12", "AC = AB · cos A"),
    ("3", "AC = 12, AB = 15", "AC = BC : tg A"),
    ("4", "sin B = 7/25, cos B = 24/25", "BC = 24; для угла B противолежащий катет — AC"),
    ("5", "3", "4 · ½ + √2 · √2/2 = 2 + 1"),
    ("6", "½", "1 − 2 · ¼"),
    ("7", "−3/2", "√3 · √3/2 − 3 = 3/2 − 3"),
    ("8", "гипотенуза 10, катет 5√3", "против 30° — половина гипотенузы"),
    ("9", "sin α = 0,8, tg α = 4/3", "sin² = 1 − 0,36 = 0,64"),
    ("10", "cos α = 24/25, tg α = 7/24", "cos² = 1 − 49/625 = 576/625"),
    ("11", "sin α = √5/3, tg α = √5/2", "sin² = 1 − 4/9 = 5/9"),
    ("12", "cos α = √21/5, tg α = 2√21/21", "cos² = 21/25; tg = 2/√21"),
]
rows = "".join(f"<tr><td class='an'>{n}</td><td class='aa'>{a}</td><td class='as'>{s}</td></tr>" for n, a, s in ANS)
ans_html = f"""<html><head><meta charset="utf-8"><style>{CSSA}
table.a{{border-collapse:collapse;width:100%;margin-top:6px}}table.a td{{padding:8px 6px;border-top:1px solid #eceae2;font-size:12pt}}
.an{{font-weight:700;color:{ORANGE};width:36px}}.aa{{font-weight:650;width:52%}}.as{{color:{MUTED};font-size:10.5pt}}</style></head><body>
<div class="head"><div><div class="k">Для репетитора</div><h1>Ответы к домашнему заданию</h1></div></div>
<table class="a">{rows}</table></body></html>"""

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.set_content(html); pg.wait_for_timeout(200)
    pg.pdf(path=os.path.join(HERE, "ДЗ_тригонометрия.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
    pg.set_content(ans_html); pg.wait_for_timeout(200)
    pg.pdf(path=os.path.join(HERE, "ДЗ_тригонометрия_ответы.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
    b.close()
print("ok")
