"""Ответы к конспекту «Кинематика и силы» и к пробной контрольной «Движение и силы».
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

KON = [
 ("Уровень A — одна формула", "#17955a", "A", [
  (1, "108 км", r"$54$ км/ч $\cdot\ 2$ ч"),
  (2, "−20 м; 5 м/с; 0", r"$x = -20 + 5\cdot4 = 0$"),
  (3, "2,5 м/с²", r"$a = \dfrac{25 - 0}{10}$"),
  (4, "8 м/с; −2 м/с²; 4 с", r"$0 = 8 - 2t$"),
  (5, "20 м/с; 20 м", r"$v = gt$, $h = \dfrac{gt^2}{2} = \dfrac{10\cdot4}{2}$"),
  (6, "8 м/с²", r"$a = \dfrac{v^2}{R} = \dfrac{16}{2}$"),
  (7, "3 м/с²", r"$a = \dfrac{F}{m} = \dfrac{15}{5}$"),
  (8, "4 см", r"$x = \dfrac{F}{k} = \dfrac{4}{100} = 0{,}04$ м"),
 ]),
 ("Уровень B — две-три формулы", "#2f6fde", "B", [
  (9, "10 с; x = 100 м", r"$10t = 300 - 20t \Rightarrow t = 10$ с"),
  (10, "10 с; 5 м/с", r"$s = \dfrac{at^2}{2} \Rightarrow t = \sqrt{\dfrac{2\cdot25}{0{,}5}}$; $v = at$"),
  (11, "4 м/с²; 5 с", r"$a = \dfrac{v_0^2}{2s} = \dfrac{400}{100}$; $t = \dfrac{v_0}{a}$"),
  (12, "11,25 м; 3 с", r"$h = \dfrac{v_0^2}{2g} = \dfrac{225}{20}$; $t = \dfrac{2v_0}{g}$"),
  (13, "≈ 9,4 м/с; ≈ 296 м/с²", r"$v = 2\pi R\nu = 2\cdot3{,}14\cdot0{,}3\cdot5$; $a = \dfrac{v^2}{R}$"),
  (14, "2 м/с²", r"$F_\text{тр} = 0{,}2\cdot30 = 6$ Н; $a = \dfrac{12 - 6}{3}$"),
  (15, "1 Н", r"$F \sim \dfrac{1}{r^2}$, $3^2 = 9$; $9 : 9$"),
  (16, "84 м", r"площадь: $\dfrac{12\cdot6}{2} + 12\cdot4 = 36 + 48$"),
 ]),
 ("Уровень C — кинематика и динамика вместе", "#7c4ddb", "C", [
  (17, "4 с; 40 м/с; 35 м", r"$t = \sqrt{\dfrac{2h}{g}}$; за 3 с — 45 м, $80 - 45$"),
  (18, "3500 Н", r"$a = \dfrac{20}{10} = 2$; $F - F_\text{с} = ma \Rightarrow F = 3000 + 500$"),
  (19, "36 Н", r"$a = \dfrac{2s}{t^2} = 0{,}8$; $F = ma + \mu mg = 16 + 20$"),
  (20, "630 Н", r"$P = m(g - a) = 70\cdot9$"),
  (21, "7500 Н", r"$mg - N = \dfrac{mv^2}{R}$; $N = 1000\,(10 - 2{,}5)$"),
  (22, "20 м/с; 20 м", r"подъём 2 с: $v_0 = gt$, $h = \dfrac{gt^2}{2}$"),
  (23, "2 с; 6 м", r"$a = \mu g = 3$; $t = \dfrac{v_0}{a}$; $s = \dfrac{v_0^2}{2a}$"),
  (24, "6400 км", r"$F \sim \dfrac{1}{r^2}$: $r = 2R$, $h = r - R = R$"),
 ]),
]

KR = [
 ("Вариант 1", "#e36d19", "A", [
  (1, "36 км", r"$20$ м/с $\cdot\ 1800$ с $= 36\,000$ м"),
  (2, "4 м; 2 м/с; 2 м/с²; 8 м/с", r"$\dfrac{a}{2} = 1 \Rightarrow a = 2$; $v = 2 + 2\cdot3$"),
  (3, "5 с; 37,5 м", r"$t = \dfrac{v_0}{a} = \dfrac{15}{3}$; $s = \dfrac{v_0^2}{2a} = \dfrac{225}{6}$"),
  (4, "3 с; 30 м/с", r"$t = \sqrt{\dfrac{2h}{g}} = \sqrt{9}$; $v = gt$"),
  (5, "10 м/с", r"$v = \sqrt{aR} = \sqrt{100}$"),
  (6, "2,5 м/с²", r"$F_\text{тр} = 0{,}25\cdot40 = 10$ Н; $a = \dfrac{20 - 10}{4}$"),
  (7, "—", "тела действуют друг на друга с равными по модулю и противоположными силами; пример: отдача ружья, ходьба (нога толкает землю назад)"),
 ]),
 ("Вариант 2", "#2f6fde", "B", [
  (1, "12 км", r"$5$ м/с $\cdot\ 2400$ с $= 12\,000$ м"),
  (2, "10 м; −4 м/с; 4 м/с²; 4 м/с", r"$\dfrac{a}{2} = 2 \Rightarrow a = 4$; $v = -4 + 4\cdot2$"),
  (3, "30 м/с; 300 м", r"$v = at$; $s = \dfrac{at^2}{2} = \dfrac{1{,}5\cdot400}{2}$"),
  (4, "31,25 м; 2,5 с", r"$h = \dfrac{v_0^2}{2g} = \dfrac{625}{20}$; $t = \dfrac{v_0}{g}$"),
  (5, "50 м/с²; ≈ 0,63 с", r"$a = \dfrac{v^2}{R} = \dfrac{25}{0{,}5}$; $T = \dfrac{2\pi R}{v} = \dfrac{3{,}14}{5}$"),
  (6, "1,2 кг", r"$kx = mg$: $m = \dfrac{400\cdot0{,}03}{10}$"),
  (7, "в 4 раза меньше", r"$F = G\dfrac{m_1m_2}{r^2}$ — обратно пропорциональна квадрату расстояния"),
 ]),
]

build("otvety-kinematika", "Кинематика и силы — ответы", "Кинематика и силы · ответы",
      "ФИЗИКА · 9 КЛАСС · ПЁРЫШКИН, ГЛАВА 1 · ОТВЕТЫ", "Кинематика и силы — ответы к задачам",
      r"Уровень A: 1–8 · Уровень B: 9–16 · Уровень C: 17–24 · $g = 10\ \text{м/с}^2$, $\pi \approx 3{,}14$", KON)
build("otvety-kr", "Пробная контрольная — ответы", "Пробная контрольная · движение и силы · ответы",
      "ФИЗИКА · 9 КЛАСС · ПРОБНАЯ КОНТРОЛЬНАЯ · ОТВЕТЫ", "Движение и силы — ответы",
      r"Всего 11 баллов: 10–11 — «5», 8–9 — «4», 5–7 — «3» · $g = 10\ \text{м/с}^2$", KR)
