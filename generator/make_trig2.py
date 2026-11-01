import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "make_trig.py"), encoding="utf-8").read()
exec(src[: src.index("# ---------- task figures ----------")])  # helpers, CSS, fr, calc-css, page()

from playwright.sync_api import sync_playwright

OUT = os.path.join(HERE, "trig2_cards")
os.makedirs(OUT, exist_ok=True)

SECTIONS.update({"Острый угол": "#1f9d6b", "Через тангенс": "#2f6fe0", "Тупой угол": "#8a4fd8"})
FOOT = "Тригонометрия · найти остальные функции по одной"
globals()["FOOT"] = FOOT


def given(expr, note):
    return (f'<div class="calc"><div style="display:flex;align-items:center;gap:14px">{expr}</div>'
            f'<div class="small">{note}</div></div>')


def algo():
    acc = SECTIONS["Теория"]
    steps = [
        ("1", "Найти вторую функцию из тождества", "sin²α + cos²α = 1"),
        ("2", "Выбрать знак корня по углу (sin всегда &gt; 0)", "острый: cos &gt; 0,  тупой: cos &lt; 0"),
        ("3", "Найти тангенс", f"tg α = {fr('sin α', 'cos α')}"),
        ("4", "Если дан тангенс — сразу косинус", f"1 + tg²α = {fr('1', 'cos²α')}"),
    ]
    rows = "".join(f'<div class="st"><span class="sn">{n}</span><div><div class="sh">{h}</div><div class="sf">{f}</div></div></div>' for n, h, f in steps)
    body = f"""<div style="display:grid;grid-template-columns:1fr 560px;gap:40px">
<div class="box">{rows}</div>
<div class="box"><h2>Пример</h2>
<div class="ex">sin α = {fr('3','5')}, α острый</div>
<div class="ex">cos²α = 1 − {fr('9','25')} = {fr('16','25')}</div>
<div class="ex">cos α = {fr('4','5')} <span class="m2">(знак +)</span></div>
<div class="ex">tg α = {fr('3','5')} : {fr('4','5')} = {fr('3','4')}</div></div></div>"""
    css = f""".st{{display:flex;gap:28px;align-items:flex-start;margin-bottom:34px}}
.sn{{flex:none;width:64px;height:64px;border-radius:18px;background:var(--acc);color:#fff;font-size:36px;font-weight:700;display:flex;align-items:center;justify-content:center}}
.sh{{font-size:32px;font-weight:600;color:{MUTED};margin-bottom:6px}}.sf{{font-size:42px;font-weight:650;display:flex;align-items:center;gap:6px}}
.ex{{font-size:40px;font-weight:600;display:flex;align-items:center;gap:8px;margin-bottom:26px}}.m2{{font-size:26px;color:{MUTED};font-weight:500}}"""
    return page(acc, "Теория", "Как найти остальные функции по одной", body, css)


H1 = "подсказка: sin²α + cos²α = 1"
H2 = f"подсказка: 1 + tg²α = 1 / cos²α"
H3 = "подсказка: у тупого угла cos α &lt; 0"
A = "α"
TASKS = [
    ("Острый угол", f"Известно, что cos {A} = 0,8, угол {A} острый.", f"sin {A} и tg {A}.", given(f"cos {A} = 0,8", H1)),
    ("Острый угол", f"Известно, что cos {A} = {fr('5','13')}, угол {A} острый.", f"sin {A} и tg {A}.", given(f"cos {A} = {fr('5','13')}", H1)),
    ("Острый угол", f"Известно, что sin {A} = {fr('8','17')}, угол {A} острый.", f"cos {A} и tg {A}.", given(f"sin {A} = {fr('8','17')}", H1)),
    ("Острый угол", f"Известно, что cos {A} = 0,28, угол {A} острый.", f"sin {A} и tg {A}.", given(f"cos {A} = 0,28", H1)),
    ("Острый угол", f"Известно, что sin {A} = {fr('1','3')}, угол {A} острый.", f"cos {A} и tg {A}.", given(f"sin {A} = {fr('1','3')}", "ответ будет с корнем")),
    ("Острый угол", f"Известно, что cos {A} = {fr('√7','4')}, угол {A} острый.", f"sin {A} и tg {A}.", given(f"cos {A} = {fr('√7','4')}", "избавьтесь от корня в знаменателе")),
    ("Через тангенс", f"Известно, что tg {A} = {fr('3','4')}, угол {A} острый.", f"sin {A} и cos {A}.", given(f"tg {A} = {fr('3','4')}", H2)),
    ("Через тангенс", f"Известно, что tg {A} = 2, угол {A} острый.", f"sin {A} и cos {A}.", given(f"tg {A} = 2", H2)),
    ("Тупой угол", f"Известно, что cos {A} = −0,6, угол {A} тупой.", f"sin {A} и tg {A}.", given(f"cos {A} = −0,6", "подсказка: у тупого угла sin α &gt; 0")),
    ("Тупой угол", f"Известно, что sin {A} = {fr('12','13')}, угол {A} тупой.", f"cos {A} и tg {A}.", given(f"sin {A} = {fr('12','13')}", H3)),
]

ANS = [
    ("1", "sin α = 0,6;  tg α = 0,75", "sin² = 1 − 0,64 = 0,36"),
    ("2", "sin α = 12/13;  tg α = 12/5", "sin² = 1 − 25/169 = 144/169"),
    ("3", "cos α = 15/17;  tg α = 8/15", "cos² = 1 − 64/289 = 225/289"),
    ("4", "sin α = 0,96;  tg α = 24/7", "sin² = 1 − 0,0784 = 0,9216"),
    ("5", "cos α = 2√2/3;  tg α = √2/4", "cos² = 8/9;  tg = 1/(2√2)"),
    ("6", "sin α = 3/4;  tg α = 3√7/7", "sin² = 1 − 7/16 = 9/16"),
    ("7", "cos α = 4/5;  sin α = 3/5", "1/cos² = 1 + 9/16 = 25/16"),
    ("8", "cos α = √5/5;  sin α = 2√5/5", "1/cos² = 5;  sin = tg · cos"),
    ("9", "sin α = 0,8;  tg α = −4/3", "sin берём с плюсом"),
    ("10", "cos α = −5/13;  tg α = −12/5", "cos берём с минусом"),
]


def answers():
    rows = "".join(f'<tr><td class="n">{n}</td><td class="a">{a}</td><td class="s">{s}</td></tr>' for n, a, s in ANS)
    return f"""<html><head><meta charset="utf-8"><style>{CSS}
.card{{padding-top:60px}}h1{{font-size:54px;font-weight:700;margin:12px 0 26px}}
table{{border-collapse:collapse;width:100%}}td{{padding:16px 14px;border-top:2px solid #eceae2;font-size:36px}}
.n{{font-weight:700;color:var(--acc);width:80px}}.a{{font-weight:650;width:820px}}.s{{color:{MUTED};font-size:30px}}
</style></head><body><div class="card" style="--acc:{SECTIONS['Теория']}"><div class="bar"></div>
<div class="tag">Только для репетитора</div><h1>Ответы: одна функция → остальные</h1><table>{rows}</table></div></body></html>"""


pages = [("00_algoritm", algo())]
for i, (sec, txt, ask, box) in enumerate(TASKS, 1):
    pages.append((f"{i:02d}_zadacha_{i:02d}", task_page(i, sec, txt, ask, box)))

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    for name, html in pages:
        pg.set_content(html); pg.wait_for_timeout(150)
        pg.screenshot(path=os.path.join(OUT, name + ".png"))
    pg.set_content(answers()); pg.wait_for_timeout(150)
    pg.screenshot(path=os.path.join(HERE, "trig2_answers.png"))
    b.close()
print("done", len(pages))
