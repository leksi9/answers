"""Ответы к ДЗ «Законы сохранения импульса и энергии».
Шапка и стиль берутся из otvety.html (ответы к «Работе и энергии")."""
import pathlib, subprocess, sys
here = pathlib.Path(__file__).parent
base = (here / "otvety.html").read_text(encoding="utf-8")
head = base[:base.index("<div class=\"kick\">")]
tail = base[base.index("<script>"):]

def build(out, title_tag, foot, kick, h1, sub, groups):
    h = head.replace("<title>Работа и энергия — ответы</title>", f"<title>{title_tag}</title>")
    h = h.replace('content: "Работа и энергия · ответы"', f'content: "{foot}"')
    rows = ""
    for label, color, lvl, items in groups:
        rows += f'<tr class="lv"><td colspan="3" style="color:{color}">{label}</td></tr>'
        for n, a, s in items:
            rows += f'<tr><td class="n {lvl}"><span>{n}</span></td><td class="a">{a}</td><td class="s">{s}</td></tr>'
    body = (f'<div class="kick">{kick}</div><h1>{h1}</h1><div class="sub">{sub}</div>'
            f'<table><tr><th>№</th><th>ОТВЕТ</th><th>КЛЮЧЕВОЙ ШАГ</th></tr>{rows}</table>\n')
    html = here / (out + ".html")
    html.write_text(h + body + tail, encoding="utf-8")
    subprocess.run([sys.executable, str(here / "render.py"), str(html.resolve()), str((here / (out + ".pdf")).resolve())], check=True)


ANS = [
 ("Часть 1. Импульс", "#17955a", "A", [
  (1, "18 000 кг·м/с", r"$p = mv = 1200\cdot15$"),
  (2, "5 кг·м/с", r"ось вверх: $p_0 = -3$, $p = 2$; $\Delta p = 2 - (-3)$"),
  (3, "0,2 м/с", r"$20\,000\cdot0{,}5 = 50\,000\,u$"),
  (4, "2 м/с", r"$40\cdot5 = (40 + 60)\,u$"),
  (5, "1 м/с, в сторону от берега", r"$0 = 60\cdot2 - 120\,v$"),
  (6, "1,2 м/с, в сторону второго шара", r"$3\cdot2 - 2\cdot6 = 5u \Rightarrow u = -1{,}2$"),
  (7, "100 м/с, в том же направлении", r"$10\cdot200 = 4\cdot350 + 6v$"),
 ]),
 ("Часть 2. Энергия", "#2f6fde", "B", [
  (8, "9 Дж; 100 Дж", r"$E_\text{к} = \dfrac{2\cdot9}{2}$; $E_\text{п} = 2\cdot10\cdot5$"),
  (9, "в 9 раз", r"$E_\text{к} \sim v^2$, $(6/2)^2 = 9$"),
  (10, "20 м/с", r"$\dfrac{v^2}{2} = g(45 - 25)$"),
  (11, "20 м/с", r"$\dfrac{v^2}{2} = \dfrac{v_0^2}{2} + gh$: $v^2 = 100 + 300$"),
  (12, "0,4 м", r"$\dfrac{kx^2}{2} = 0{,}2$ Дж $= mgh$, $h = \dfrac{0{,}2}{0{,}5}$"),
  (13, "76 Дж", r"$E_1 = 400$ Дж, $E_2 = \dfrac{8\cdot81}{2} = 324$ Дж"),
 ]),
 ("Часть 3. Импульс и энергия вместе", "#7c4ddb", "C", [
  (14, "4 м/с; 6 Дж", r"$0{,}2\cdot10 = 0{,}5u$; $Q = 10 - \dfrac{0{,}5\cdot16}{2}$"),
  (15, "0,05 м = 5 см", r"$0{,}01\cdot300 = 3u$, $u = 1$ м/с; $h = \dfrac{u^2}{2g}$"),
  (16, "0,8 м", r"$0{,}01\cdot200 = 1\cdot u$, $u = 2$ м/с; $s = \dfrac{u^2}{2\mu g} = \dfrac{4}{5}$"),
 ]),
]
build("otvety-dz-zakony", "Законы сохранения — ответы к ДЗ", "ДЗ · законы сохранения · ответы",
      "ФИЗИКА · 9 КЛАСС · ДОМАШНЕЕ ЗАДАНИЕ · ОТВЕТЫ", "Законы сохранения — ответы",
      r"Часть 1: 1–7 · Часть 2: 8–13 · Часть 3: 14–16 · $g = 10\ \text{м/с}^2$", ANS)
