"""Карточки «Законы сохранения импульса и энергии» (физика, 9 класс).
Шаблон — make_sets.py (обложка, страницы теории, task_page, ответы).
Запуск: python3 make_fizika_zakony.py  ->  fizika_zakony_cards/*.png и fizika_zakony_answers.png"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "make_sets.py"), encoding="utf-8").read()
exec(_src[: _src.index("# ======================================================================")])

FOOT = "Законы сохранения импульса и энергии · 9 класс"
SECTIONS.clear()
SECTIONS.update({"Теория": ORANGE, "Импульс": BLUE, "Энергия": GREEN, "Импульс + энергия": VIOLET})

TG = "Канал в Telegram: t.me/oge_ege_konspekty"
CSS += """
.tg{position:absolute;right:100px;font-size:24px;font-weight:600;color:#e0782f}
.tg.t1{top:40px}.tg.t2{bottom:48px}
.v{font-family:'Latin Modern Roman',serif;font-style:italic;font-size:1.12em}
.arrow{position:relative;display:inline-block}
.big,.mid{display:block !important}
.big sub,.mid sub,.txt sub{font-size:.62em;vertical-align:-.25em}
.box{padding:24px 32px !important}
.arrow::before{content:'→';position:absolute;left:50%;top:-.62em;transform:translateX(-50%);font-size:.7em;font-style:normal}
"""


def tg(html):
    i = html.rindex("</div></body>")
    return html[:i] + f'<div class="tg t1">{TG}</div><div class="tg t2">{TG}</div>' + html[i:]


def V(x):  # векторная величина со стрелкой
    return f'<span class="arrow v">{x}</span>'


def it(x):
    return f'<span class="v">{x}</span>'


# ---------------------------------------------------------------- SVG
def svg(body, w=780, h=660):
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" '
            f'font-family="Inter" font-size="30">{body}</svg>')


def arr(x1, y1, x2, y2, c, sw=6):
    import math
    a = math.atan2(y2 - y1, x2 - x1); L = 26
    p1 = (x2 - L * math.cos(a - .42), y2 - L * math.sin(a - .42))
    p2 = (x2 - L * math.cos(a + .42), y2 - L * math.sin(a + .42))
    xe, ye = x2 - 14 * math.cos(a), y2 - 14 * math.sin(a)
    return (f'<line x1="{x1}" y1="{y1}" x2="{xe:.1f}" y2="{ye:.1f}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>'
            f'<polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{c}"/>')


def txt(x, y, s, c=INK, size=30, w=600, anchor="middle", italic=False):
    st = ' font-style="italic"' if italic else ""
    return f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{w}" text-anchor="{anchor}"{st}>{s}</text>'


def cart(x, y, w, h, fill, label=None):
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" fill-opacity=".18" stroke="{INK}" stroke-width="4"/>'
         f'<circle cx="{x + w*0.25}" cy="{y + h + 14}" r="14" fill="{INK}"/><circle cx="{x + w*0.75}" cy="{y + h + 14}" r="14" fill="{INK}"/>')
    if label:
        s += txt(x + w / 2, y + h / 2 + 11, label, INK, 30, 700)
    return s


def ground(y, x1=40, x2=740):
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#b9bccb" stroke-width="4"/>'


def ball(x, y, r, c, op=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity="{op}" stroke="{INK}" stroke-width="3"/>'


# ---------------------------------------------------------------- теория
def theory_impulse():
    fig = svg(
        txt(60, 70, "до", MUTED, 28, 600, "start") +
        cart(80, 120, 170, 90, BLUE, "m₁") + arr(260, 165, 380, 165, BLUE) + txt(320, 145, "v₁", BLUE, 30, 700, italic=True) +
        cart(480, 120, 170, 90, VIOLET, "m₂") + arr(660, 165, 720, 165, VIOLET) + txt(690, 145, "v₂", VIOLET, 30, 700, italic=True) +
        ground(240) +
        txt(60, 340, "после", MUTED, 28, 600, "start") +
        cart(120, 390, 170, 90, BLUE, "m₁") + arr(300, 435, 350, 435, BLUE) + txt(325, 415, "v₁′", BLUE, 30, 700, italic=True) +
        cart(430, 390, 170, 90, VIOLET, "m₂") + arr(610, 435, 730, 435, VIOLET) + txt(670, 415, "v₂′", VIOLET, 30, 700, italic=True) +
        ground(510) +
        txt(390, 600, "сумма импульсов до = сумма после", INK, 30, 650), 780, 640)
    body = f"""<div style="display:grid;grid-template-columns:1fr 820px;gap:40px">
<div style="display:flex;flex-direction:column;gap:24px">
<div class="box"><h2>Импульс тела</h2>
<div class="big">{V('p')} = {it('m')}{V('v')}</div>
<div class="txt" style="margin-top:12px">Импульс — <b>вектор</b>, направлен так же, как скорость. Единица: <b>кг·м/с</b>.<br>
В задачах берём проекцию на ось: по оси — «+», против оси — «−».</div>
<div class="mid" style="margin-top:14px">Изменение импульса: Δ{it('p')} = {it('m')}{it('v')} − {it('m')}{it('v')}<sub>0</sub> = {it('F')}Δ{it('t')}</div></div>
<div class="box"><h2>Закон сохранения импульса</h2>
<div class="big">{it('m')}<sub>1</sub>{V('v')}<sub>1</sub> + {it('m')}<sub>2</sub>{V('v')}<sub>2</sub> = {it('m')}<sub>1</sub>{V('v')}<sub>1</sub>′ + {it('m')}<sub>2</sub>{V('v')}<sub>2</sub>′</div>
<div class="txt" style="margin-top:12px">Выполняется в <b>замкнутой</b> системе: тела взаимодействуют только друг с другом (удар, выстрел, взрыв, прыжок с тележки).</div>
</div>
</div>
<div class="box" style="display:flex;align-items:center">{fig}</div></div>"""
    return tg(page(ORANGE, "Теория · 1", "Импульс и закон его сохранения", body))


def theory_udar():
    fig1 = svg(
        ball(120, 90, 34, BLUE) + arr(165, 90, 300, 90, BLUE) + txt(230, 66, "v", BLUE, 30, 700, italic=True) +
        ball(420, 90, 44, VIOLET) + txt(420, 172, "покоится", MUTED, 26, 500) +
        ball(300, 260, 34, BLUE) + ball(372, 260, 44, VIOLET) + arr(430, 260, 560, 260, GREEN) + txt(495, 236, "u", GREEN, 30, 700, italic=True) +
        txt(330, 340, "слиплись — движутся вместе", INK, 28, 600), 780, 360)
    fig2 = svg(
        f'<rect x="250" y="70" width="300" height="46" rx="10" fill="{ORANGE}" fill-opacity=".2" stroke="{INK}" stroke-width="4"/>'
        f'<rect x="250" y="100" width="70" height="80" rx="10" fill="{ORANGE}" fill-opacity=".2" stroke="{INK}" stroke-width="4"/>' +
        f'<circle cx="610" cy="93" r="10" fill="{INK}"/>' + arr(630, 93, 740, 93, INK) + txt(690, 66, "пуля", INK, 26, 600) +
        arr(230, 150, 90, 150, ORANGE) + txt(150, 200, "отдача", ORANGE, 26, 700), 780, 230)
    body = f"""<div style="display:grid;grid-template-columns:1fr 1fr;gap:36px">
<div class="box"><h2>Неупругий удар (тела слипаются)</h2>
<div class="big">{it('m')}<sub>1</sub>{it('v')}<sub>1</sub> + {it('m')}<sub>2</sub>{it('v')}<sub>2</sub> = ({it('m')}<sub>1</sub> + {it('m')}<sub>2</sub>){it('u')}</div>
<div style="margin-top:10px">{fig1}</div>
<div class="txt">Скорость после удара — <b>только через импульс</b>. Механическая энергия при таком ударе <b>не сохраняется</b>: часть уходит в тепло.</div></div>
<div class="box"><h2>Отдача и реактивное движение</h2>
<div class="big">0 = {it('m')}<sub>1</sub>{it('v')}<sub>1</sub> − {it('m')}<sub>2</sub>{it('v')}<sub>2</sub> &nbsp;⇒&nbsp; {it('v')}<sub>1</sub> = {fr(it('m') + '<sub>2</sub>' + it('v') + '<sub>2</sub>', it('m') + '<sub>1</sub>')}</div>
<div style="margin-top:14px">{fig2}</div>
<div class="txt">До выстрела всё покоилось — импульс был <b>0</b>. После выстрела импульсы пули и ружья равны по модулю и направлены в разные стороны. Так же отталкивается ракета от выброшенных газов.</div></div></div>"""
    return tg(page(ORANGE, "Теория · 2", "Удары и отдача", body))


def theory_energy():
    bars = ""
    for i, (y, ep) in enumerate([(70, 1.0), (300, 0.5), (530, 0.0)]):
        bars += ball(150, y + 40, 28, BLUE, [1, .6, .35][i])
        bars += txt(220, y + 50, ["h, v = 0", "h/2", "0"][i], MUTED, 28, 600, "start")
        H = 130
        bars += f'<rect x="470" y="{y}" width="90" height="{H*ep:.0f}" fill="{VIOLET}"/>'
        bars += f'<rect x="470" y="{y + H*ep:.0f}" width="90" height="{H*(1-ep):.0f}" fill="{ORANGE}"/>'
    bars += f'<line x1="150" y1="150" x2="150" y2="300" stroke="#b9bccb" stroke-width="3" stroke-dasharray="10 8"/>'
    bars += f'<line x1="150" y1="380" x2="150" y2="530" stroke="#b9bccb" stroke-width="3" stroke-dasharray="10 8"/>'
    bars += ground(612, 60, 380)
    bars += f'<rect x="600" y="250" width="30" height="30" fill="{VIOLET}"/>' + txt(645, 275, "Eп", INK, 28, 600, "start")
    bars += f'<rect x="600" y="300" width="30" height="30" fill="{ORANGE}"/>' + txt(645, 325, "Eк", INK, 28, 600, "start")
    fig = svg(bars, 780, 640)
    body = f"""<div style="display:grid;grid-template-columns:1fr 760px;gap:40px">
<div style="display:flex;flex-direction:column;gap:24px">
<div class="box"><h2>Механическая энергия</h2>
<div class="mid">{it('E')}<sub>к</sub> = {fr(it('mv') + '<sup>2</sup>', '2')} &nbsp;&nbsp; {it('E')}<sub>п</sub> = {it('mgh')} &nbsp;&nbsp; {it('E')}<sub>п</sub> = {fr(it('kx') + '<sup>2</sup>', '2')}</div>
<div class="txt" style="margin-top:8px">Энергия — <b>скаляр</b>, измеряется в <b>джоулях</b>. Направление скорости не важно.</div></div>
<div class="box"><h2>Закон сохранения энергии</h2>
<div class="big">{it('E')}<sub>к1</sub> + {it('E')}<sub>п1</sub> = {it('E')}<sub>к2</sub> + {it('E')}<sub>п2</sub></div>
<div class="txt" style="margin-top:10px">Без трения и сопротивления энергия только переходит из одного вида в другой: тело падает — {it('E')}<sub>п</sub> переходит в {it('E')}<sub>к</sub>.</div>
<div class="mid" style="margin-top:12px">С трением: {it('E')}<sub>2</sub> = {it('E')}<sub>1</sub> + {it('A')}<sub>тр</sub>, &nbsp;{it('A')}<sub>тр</sub> &lt; 0</div>
</div>
</div>
<div class="box" style="display:flex;align-items:center">{fig}</div></div>"""
    return tg(page(ORANGE, "Теория · 3", "Энергия и закон её сохранения", body))


def theory_choice():
    rows = [
        ("Удар, выстрел, взрыв, прыжок", "сохраняется", "не сохраняется при неупругом ударе"),
        ("Падение, бросок, горка, маятник", "не сохраняется (действует тяжесть)", "сохраняется без трения"),
        ("Пружина выталкивает тело", "—", "сохраняется: " + it('kx') + "<sup>2</sup>/2 → " + it('mv') + "<sup>2</sup>/2"),
        ("Есть трение", "—", it('E') + "<sub>2</sub> = " + it('E') + "<sub>1</sub> + " + it('A') + "<sub>тр</sub>"),
    ]
    tr = "".join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows)
    body = f"""<div class="box"><table class="tb"><tr><th>Ситуация</th><th style="color:{BLUE}">Импульс</th><th style="color:{GREEN}">Механическая энергия</th></tr>{tr}</table></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:36px;margin-top:28px">
<div class="box"><h2>Задача в два этапа</h2><div class="txt">Пуля застревает в бруске на нити:<br>
<b>1) удар</b> — импульс: {it('mv')} = ({it('m')} + {it('M')}){it('u')};<br><b>2) подъём</b> — энергия: {fr(it('u') + '<sup>2</sup>', '2')} = {it('gh')}.</div></div>
<div class="box"><h2>Главное отличие</h2><div class="txt">Импульс — <b>вектор</b>: у двух тел, летящих навстречу, суммарный импульс может быть равен нулю.<br>Энергия — <b>скаляр</b>: она всегда складывается и не «гасится» направлениями.</div></div></div>"""
    css = """.tb{width:100%;border-collapse:collapse}.tb th{text-align:left;font-size:28px;padding:10px 18px;border-bottom:3px solid #e2e0d8}
.tb td{font-size:30px;padding:7px 18px;border-bottom:2px solid #efede6}.tb td:first-child{font-weight:650;width:620px}"""
    return tg(page(ORANGE, "Теория · 4", "Какой закон применять", body, css))


def summary():
    body = f"""<div style="display:grid;grid-template-columns:1fr 1fr;gap:36px">
<div class="box"><h2 style="color:{BLUE}">Импульс</h2><div class="txt" style="font-size:33px;line-height:1.7">
{it('p')} = {it('mv')}, кг·м/с, вектор<br>Δ{it('p')} = {it('F')}Δ{it('t')}<br>
{it('m')}<sub>1</sub>{it('v')}<sub>1</sub> + {it('m')}<sub>2</sub>{it('v')}<sub>2</sub> = {it('m')}<sub>1</sub>{it('v')}<sub>1</sub>′ + {it('m')}<sub>2</sub>{it('v')}<sub>2</sub>′<br>
слиплись: ({it('m')}<sub>1</sub> + {it('m')}<sub>2</sub>){it('u')}<br>отдача: {it('m')}<sub>1</sub>{it('v')}<sub>1</sub> = {it('m')}<sub>2</sub>{it('v')}<sub>2</sub><br>
навстречу — со знаком «−»</div></div>
<div class="box"><h2 style="color:{GREEN}">Энергия</h2><div class="txt" style="font-size:33px;line-height:1.7">
{it('E')}<sub>к</sub> = {it('mv')}<sup>2</sup>/2, &nbsp;{it('E')}<sub>п</sub> = {it('mgh')}, &nbsp;{it('kx')}<sup>2</sup>/2<br>
без трения: {it('E')}<sub>1</sub> = {it('E')}<sub>2</sub><br>с трением: {it('E')}<sub>2</sub> = {it('E')}<sub>1</sub> + {it('A')}<sub>тр</sub><br>
{it('v')} = √(2{it('gh')}), &nbsp;{it('h')} = {it('v')}<sup>2</sup>/(2{it('g')})<br>теплота при ударе: {it('Q')} = {it('E')}<sub>до</sub> − {it('E')}<sub>после</sub><br>
масса часто сокращается</div></div></div>
<div class="box" style="margin-top:28px"><div class="txt" style="font-size:34px"><b style="color:{ORANGE}">Правило:</b> удар — считаем по импульсу; движение без ударов (полёт, горка, пружина) — по энергии; всё вместе — по этапам.</div></div>"""
    return tg(page(ORANGE, "Итог", "Шпаргалка", body))


# ---------------------------------------------------------------- рисунки к задачам
def f_wall():
    return svg(f'<rect x="600" y="90" width="40" height="420" fill="#d9d6cc" stroke="{INK}" stroke-width="4"/>' +
               ball(420, 200, 46, ORANGE) + arr(480, 200, 580, 200, ORANGE) + txt(530, 170, "5 м/с", ORANGE, 30, 700) +
               ball(420, 400, 46, ORANGE, .5) + arr(360, 400, 240, 400, ORANGE) + txt(300, 370, "5 м/с", ORANGE, 30, 700) +
               txt(200, 210, "до", MUTED, 28, 600) + txt(140, 410, "после", MUTED, 28, 600) +
               arr(120, 560, 320, 560, INK, 4) + txt(330, 570, "x", INK, 32, 600, "start", True))


def f_carts():
    return svg(cart(70, 220, 200, 100, BLUE, "6 кг") + arr(285, 270, 400, 270, BLUE) + txt(342, 245, "3 м/с", BLUE, 28, 700) +
               cart(460, 220, 180, 100, VIOLET, "3 кг") + txt(550, 380, "покоится", MUTED, 26, 500) + ground(350) +
               txt(390, 480, "после удара сцепляются", INK, 30, 600) + txt(390, 530, "и едут вместе: u = ?", INK, 30, 600))


def f_gun():
    return svg(f'<rect x="150" y="260" width="360" height="56" rx="12" fill="{ORANGE}" fill-opacity=".2" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="150" y="296" width="90" height="110" rx="12" fill="{ORANGE}" fill-opacity=".2" stroke="{INK}" stroke-width="4"/>' +
               txt(330, 245, "4 кг", INK, 30, 700) +
               f'<circle cx="575" cy="288" r="12" fill="{INK}"/>' + arr(600, 288, 740, 288, INK) + txt(660, 255, "600 м/с", INK, 28, 700) +
               txt(575, 335, "10 г", MUTED, 26, 600) +
               arr(130, 360, 30, 360, ORANGE) + txt(80, 410, "v = ?", ORANGE, 30, 700))


def f_meet():
    return svg(ball(170, 250, 56, BLUE) + txt(170, 260, "2 кг", "#fff", 26, 700) + arr(240, 250, 360, 250, BLUE) + txt(300, 222, "3 м/с", BLUE, 28, 700) +
               ball(600, 250, 44, VIOLET) + txt(600, 260, "1 кг", "#fff", 24, 700) + arr(540, 250, 420, 250, VIOLET) + txt(480, 222, "4 м/с", VIOLET, 28, 700) +
               arr(120, 420, 360, 420, INK, 4) + txt(370, 430, "x", INK, 32, 600, "start", True) +
               txt(390, 520, "навстречу — со знаком «−»", MUTED, 28, 600))


def f_fall():
    return svg(ball(330, 90, 34, GREEN) + f'<line x1="330" y1="135" x2="330" y2="560" stroke="#b9bccb" stroke-width="4" stroke-dasharray="12 10"/>' +
               arr(470, 90, 470, 570, INK, 4) + arr(470, 570, 470, 92, INK, 4) + txt(500, 340, "20 м", INK, 32, 700, "start") +
               ground(590, 150, 630) + arr(250, 470, 250, 570, GREEN) + txt(220, 530, "v = ?", GREEN, 30, 700, "end"))


def f_spring():
    pts = " ".join(f"{120 + i*30},{300 + (40 if i % 2 else -40) if 0 < i < 8 else 300}" for i in range(9))
    return svg(f'<rect x="80" y="220" width="30" height="160" fill="#d9d6cc" stroke="{INK}" stroke-width="4"/>' +
               f'<polyline points="{pts}" fill="none" stroke="{GREEN}" stroke-width="6"/>' +
               ball(400, 300, 40, ORANGE) + arr(460, 300, 640, 300, ORANGE) + txt(550, 270, "v = ?", ORANGE, 30, 700) +
               ground(345, 110, 740) + txt(250, 430, "k = 800 Н/м,  сжата на 5 см", INK, 28, 600) +
               txt(250, 480, "шарик 20 г", INK, 28, 600))


def f_up():
    return svg(ball(330, 520, 34, GREEN) + arr(330, 470, 330, 330, GREEN) + txt(355, 410, "8 м/с", GREEN, 30, 700, "start") +
               ball(330, 110, 34, GREEN, .35) + txt(380, 120, "v = 0", MUTED, 28, 600, "start") +
               f'<line x1="330" y1="150" x2="330" y2="300" stroke="#b9bccb" stroke-width="4" stroke-dasharray="12 10"/>' +
               arr(560, 500, 560, 112, INK, 4) + arr(560, 110, 560, 498, INK, 4) + txt(590, 320, "h = ?", INK, 32, 700, "start") +
               ground(560, 150, 630))


def f_plast():
    return svg(txt(80, 120, "до", MUTED, 28, 600, "start") +
               ball(200, 200, 40, ORANGE) + txt(200, 209, "0,3", "#fff", 24, 700) + arr(250, 200, 380, 200, ORANGE) + txt(315, 170, "4 м/с", ORANGE, 28, 700) +
               ball(520, 200, 30, VIOLET) + txt(520, 260, "0,1 кг", MUTED, 26, 600) +
               txt(80, 380, "после", MUTED, 28, 600, "start") +
               ball(300, 460, 40, ORANGE) + ball(368, 460, 30, VIOLET) + arr(410, 460, 540, 460, GREEN) + txt(475, 430, "u = ?", GREEN, 28, 700) +
               txt(390, 590, "Q = ?", INK, 32, 700))


def f_pendulum():
    return svg(f'<line x1="200" y1="60" x2="700" y2="60" stroke="{INK}" stroke-width="6"/>'
               f'<line x1="450" y1="60" x2="450" y2="380" stroke="{MUTED}" stroke-width="3"/>'
               f'<rect x="385" y="380" width="130" height="90" rx="8" fill="#e9dcc3" stroke="{INK}" stroke-width="4"/>'
               f'<line x1="450" y1="60" x2="600" y2="330" stroke="{MUTED}" stroke-width="3" stroke-dasharray="10 8"/>'
               f'<rect x="540" y="320" width="130" height="90" rx="8" fill="#e9dcc3" fill-opacity=".45" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8"/>' +
               f'<circle cx="120" cy="425" r="10" fill="{INK}"/>' + arr(140, 425, 360, 425, ORANGE) + txt(250, 395, "500 м/с", ORANGE, 28, 700) +
               txt(120, 470, "9 г", MUTED, 26, 600) + txt(450, 515, "1,491 кг", MUTED, 26, 600) +
               f'<line x1="515" y1="470" x2="740" y2="470" stroke="#b9bccb" stroke-width="3" stroke-dasharray="8 6"/>' +
               arr(720, 466, 720, 414, INK, 4) + arr(720, 412, 720, 466, INK, 4) + txt(705, 560, "h = ?", INK, 30, 700))


TASKS = [
    ("Импульс", "Мяч массой 0,4 кг летит к стене со скоростью 5 м/с и отскакивает с такой же по модулю скоростью.", "изменение импульса мяча.", f_wall),
    ("Импульс", "Тележка массой 6 кг едет со скоростью 3 м/с и сцепляется с покоящейся тележкой массой 3 кг.", "скорость тележек после сцепки.", f_carts),
    ("Импульс", "Из ружья массой 4 кг вылетает пуля массой 10 г со скоростью 600 м/с.", "скорость отдачи ружья.", f_gun),
    ("Импульс", "Шар массой 2 кг, движущийся со скоростью 3 м/с, сталкивается с шаром массой 1 кг, летящим навстречу со скоростью 4 м/с. Шары слипаются.", "скорость и направление движения шаров после удара.", f_meet),
    ("Энергия", "Камень падает без начальной скорости с высоты 20 м. Сопротивлением воздуха пренебречь.", "скорость камня у земли.", f_fall),
    ("Энергия", "Пружину жёсткостью 800 Н/м сжали на 5 см и выстрелили шариком массой 20 г по гладкому столу.", "скорость шарика.", f_spring),
    ("Энергия", "Мяч бросили вертикально вверх со скоростью 8 м/с.", "максимальную высоту подъёма.", f_up),
    ("Импульс + энергия", "Пластилиновый шарик массой 0,3 кг летит со скоростью 4 м/с и прилипает к покоящемуся шарику массой 0,1 кг.", "скорость после удара и сколько энергии перешло в тепло.", f_plast),
    ("Импульс + энергия", "Пуля массой 9 г, летящая горизонтально со скоростью 500 м/с, застревает в бруске массой 1,491 кг, подвешенном на нити.", "на какую высоту поднимется брусок.", f_pendulum),
]

ANS = [
    ("1", "4 кг·м/с", "ось к стене: p₀ = 2, p = −2;  |Δp| = |−2 − 2| = 4 (не ноль!)"),
    ("2", "2 м/с", "6 · 3 = (6 + 3) · u"),
    ("3", "1,5 м/с", "4 · v = 0,01 · 600 = 6"),
    ("4", "≈ 0,67 м/с, в сторону первого шара", "2 · 3 − 1 · 4 = 2 = 3u;  u = 2/3"),
    ("5", "20 м/с", "v = √(2gh) = √400"),
    ("6", "10 м/с", "kx²/2 = 800 · 0,0025/2 = 1 Дж = 0,02 · v²/2"),
    ("7", "3,2 м", "h = v²/(2g) = 64/20"),
    ("8", "3 м/с; 0,6 Дж", "0,3 · 4 = 0,4u;  E: 2,4 → 1,8 Дж"),
    ("9", "0,45 м", "0,009 · 500 = 1,5u ⇒ u = 3 м/с;  h = 9/20"),
]


def build():
    pages = [("00_cover", tg(cover("Физика · 9 класс", "Законы сохранения<br>импульса и энергии", [
        ("Теория", "импульс, удары, энергия, какой закон выбрать", ORANGE),
        ("Импульс", "задачи 1–4", BLUE), ("Энергия", "задачи 5–7", GREEN), ("Импульс + энергия", "задачи 8–9", VIOLET)]))),
        ("01_teoriya_impuls", theory_impulse()), ("02_teoriya_udar", theory_udar()),
        ("03_teoriya_energiya", theory_energy()), ("04_teoriya_vybor", theory_choice())]
    for i, (sec, t, a, f) in enumerate(TASKS, 1):
        pages.append((f"{i+4:02d}_zadacha_{i:02d}", tg(task_page(i, sec, t, a, f()))))
    pages.append(("14_itog", summary()))
    return "fizika_zakony", pages, answers("Ответы: законы сохранения импульса и энергии", ANS)


def render(builder):
    name, pages, ans = builder()
    out = os.path.join(HERE, name + "_cards"); os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        try:
            b = p.chromium.launch()
        except Exception:
            b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": 1920, "height": 1080})
        for fn, html in pages:
            pg.set_content(html); pg.wait_for_timeout(150)
            pg.screenshot(path=os.path.join(out, fn + ".png"))
        pg.set_content(ans); pg.wait_for_timeout(150)
        pg.screenshot(path=os.path.join(HERE, name + "_answers.png"))
        b.close()
    print(name, len(pages))


if __name__ == "__main__":
    render(build)
