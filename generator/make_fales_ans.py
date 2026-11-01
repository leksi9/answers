import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "make_hw.py"), encoding="utf-8").read()
exec(src[: src.index("with sync_playwright() as p:")])
from playwright.sync_api import sync_playwright
ANS = [
 ("1","12","½ · 6 · 8 · sin 30° = 24 · ½","знает ли sin 30° наизусть"),
 ("2","20","5 · 8 · sin 150° = 40 · ½","sin 150° = sin 30°, частая ошибка — взять cos или минус"),
 ("3","S = 120, сторона 13, высота 120/13","½ · 10 · 24; сторона из половин диагоналей 5 и 12; h = S : a","понимает ли, что S ромба = a · h"),
 ("4","80","проекция боковой (16 − 4) : 2 = 6; h = √(100 − 36) = 8; S = ½ · 20 · 8","догадается ли опустить высоту"),
 ("5","S = 84, h = 12","p = 21; S = √(21 · 8 · 7 · 6) = 84; h = 2S : 14","аккуратность в вычислении корня"),
 ("6","20","общая высота из C: S(AMC) = 50 · 2/5","отношение к AB, а не к MB"),
 ("7","36","отсечённый треугольник подобен с k = ½, его S = 48 : 4 = 12; 48 − 12","понимает ли, что площади относятся как k²"),
 ("8","12","медианы делят треугольник на 6 равных по площади частей; AOB — 2 из 6","можно доказать через общую высоту"),
 ("9","7,5","OA : AB = OA₁ : A₁B₁ ⇒ 3 : 5 = 4,5 : x","не путает ли OA₁ и OB₁ в пропорции"),
 ("10","построение","луч из A, на нём 5 равных отрезков; последнюю точку соединить с B; через остальные провести параллельные — по Фалесу AB делится на равные части","объясняет «почему», а не только «как»"),
 ("11","10","провести диагональ AC; по обобщённому Фалесу MN = 12 − (12 − 6) · ⅓","догадается ли провести диагональ"),
]
rows = "".join(f"<tr><td class='an'>{a}</td><td class='aa'>{b}</td><td class='as'>{c}</td><td class='aw'>{d}</td></tr>" for a,b,c,d in ANS)
html = f"""<html><head><meta charset="utf-8"><style>{CSSA}
table.a{{border-collapse:collapse;width:100%;margin-top:6px}}table.a td{{padding:8px 6px;border-top:1px solid #eceae2;font-size:11pt;vertical-align:top}}
table.a th{{text-align:left;font-size:9pt;color:{MUTED};font-weight:600;text-transform:uppercase;letter-spacing:.05em;padding:0 6px 4px}}
.an{{font-weight:700;color:{ORANGE};width:28px}}.aa{{font-weight:650;width:24%}}.as{{width:42%}}.aw{{color:{MUTED};font-size:10pt}}
.note{{margin-top:14px;font-size:10.5pt;color:{MUTED}}}</style></head><body>
<div class="head"><div><div class="k">Для репетитора</div><h1>Ответы: площади и теорема Фалеса</h1></div></div>
<table class="a"><tr><th>№</th><th>Ответ</th><th>Решение</th><th>На что смотреть</th></tr>{rows}</table>
<div class="note">Если задачи 1–4 идут тяжело, стоит повторить формулы площадей до перехода к стереометрии. Если 9–11 решены легко, можно сразу начинать взаимное расположение прямых.</div></body></html>"""
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.set_content(html); pg.wait_for_timeout(200)
    pg.pdf(path=os.path.join(HERE,"Площади_и_Фалес_ответы.pdf"),format="A4",print_background=True,prefer_css_page_size=True); b.close()
