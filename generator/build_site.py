import os, shutil, glob, subprocess, html, json
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "site")
shutil.rmtree(SITE, ignore_errors=True)
os.makedirs(SITE)

SETS = [
    # slug, title, label, grade-group, source dir, pdf, accent
    ("podobie", "Подобие треугольников", "Определение, признаки, средняя линия, медианы, биссектриса, прямоугольный треугольник", "8 класс", "podobie_cards", "Подобие_карточки.pdf", "#2f6fe0"),
    ("sin-cos", "Теоремы синусов и косинусов", "Формулы, выбор теоремы, таблица значений, 12 задач", "9 класс", "sin_cos_cards", "Теоремы_синусов_косинусов_карточки.pdf", "#1f9d6b"),
    ("ploshchadi-fales", "Площади и теорема Фалеса", "Повторение планиметрии перед стереометрией", "10 класс", "cards", "Площади_и_Фалес_карточки.pdf", "#e0782f"),
    ("trigonometriya", "Тригонометрия для геометрии", "Определения, таблица, тождества, теоремы", "10 класс", "trig_cards", "Тригонометрия_карточки.pdf", "#8a4fd8"),
    ("trig-trenirovka", "Одна функция → остальные", "Тренировка: найти sin, cos, tg по одной известной", "10 класс", "trig2_cards", "Тригонометрия_тренировка.pdf", "#8a4fd8"),
]
DOCS = [
    ("konspekt-ploshchadi-pifagor", "Площади фигур и теорема Пифагора", "Подробный конспект: теория, доказательства, примеры, 16 задач", "8 класс", "Площади_и_Пифагор_8класс.pdf"),
]
HW = [
    ("dz-svoystva-figur", "Свойства фигур и площади", "8 класс", "ДЗ_свойства_фигур_площади.pdf"),
    ("dz-ploshchadi-pifagor", "Площади фигур и теорема Пифагора", "8 класс", "ДЗ_площади_Пифагор_8класс.pdf"),
    ("dz-trigonometriya", "Тригонометрия: синус, косинус, тангенс", "10 класс", "ДЗ_тригонометрия.pdf"),
]
GRADES = ["8 класс", "9 класс", "10 класс"]


def caption(name):
    if "cover" in name: return "Обложка"
    if "algoritm" in name: return "Алгоритм"
    if "teoriya" in name:
        return "Теория"
    if "zadacha" in name:
        return "Задача " + str(int(name.split("_")[-1]))
    return name


def pdf_thumb(pdf, out_png, width=520):
    tmp = out_png[:-5] + "_tmp"
    subprocess.run(["pdftoppm", "-r", "60", "-f", "1", "-l", "1", "-png", "-singlefile", pdf, tmp], check=True, stderr=subprocess.DEVNULL)
    im = Image.open(tmp + ".png").convert("RGB")
    im.thumbnail((width, 2000))
    im.save(out_png, "WEBP", quality=82)
    os.remove(tmp + ".png")


def pdf_pages(pdf):
    out = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True, stderr=None).stdout
    for line in out.splitlines():
        if line.startswith("Pages:"):
            return int(line.split()[1])
    return 1


def plural(n, one, few, many):
    if n % 10 == 1 and n % 100 != 11: return one
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14: return few
    return many


# ---------- copy material ----------
sets_meta = []
for slug, title, label, grade, src, pdf, acc in SETS:
    d = os.path.join(SITE, "t", slug); os.makedirs(os.path.join(d, "img"), exist_ok=True); os.makedirs(os.path.join(d, "thumb"), exist_ok=True)
    cards = []
    for i, f in enumerate(sorted(glob.glob(os.path.join(HERE, src, "*.png"))), 1):
        name = os.path.splitext(os.path.basename(f))[0]
        fn = f"{i:02d}.png"
        im = Image.open(f).convert("RGB")
        im.save(os.path.join(d, "img", fn), optimize=True)
        th = im.copy(); th.thumbnail((640, 360)); th.save(os.path.join(d, "thumb", f"{i:02d}.webp"), "WEBP", quality=82)
        cards.append({"img": f"img/{fn}", "thumb": f"thumb/{i:02d}.webp", "cap": caption(name)})
    shutil.copy(os.path.join(HERE, pdf), os.path.join(d, "kartochki.pdf"))
    shutil.make_archive(os.path.join(d, "kartochki"), "zip", os.path.join(d, "img"))
    sets_meta.append(dict(slug=slug, title=title, label=label, grade=grade, acc=acc, cards=cards))

os.makedirs(os.path.join(SITE, "docs"), exist_ok=True)
docs_meta = []
for slug, title, label, grade, pdf in DOCS:
    shutil.copy(os.path.join(HERE, pdf), os.path.join(SITE, "docs", slug + ".pdf"))
    pdf_thumb(os.path.join(HERE, pdf), os.path.join(SITE, "docs", slug + ".webp"))
    docs_meta.append(dict(slug=slug, title=title, label=label, grade=grade, pages=pdf_pages(os.path.join(HERE, pdf))))

os.makedirs(os.path.join(SITE, "dz"), exist_ok=True)
hw_meta = []
for slug, title, grade, pdf in HW:
    shutil.copy(os.path.join(HERE, pdf), os.path.join(SITE, "dz", slug + ".pdf"))
    pdf_thumb(os.path.join(HERE, pdf), os.path.join(SITE, "dz", slug + ".webp"))
    hw_meta.append(dict(slug=slug, title=title, grade=grade, pages=pdf_pages(os.path.join(HERE, pdf))))

# ---------- shared assets ----------
CSS = r"""
:root{--bg:#fbfaf6;--card:#fff;--ink:#1d2540;--muted:#6b7390;--line:#eceae2;--acc:#e0782f;--shadow:0 1px 0 rgba(29,37,64,.05),0 8px 28px rgba(29,37,64,.07)}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-text-size-adjust:100%}
body{font-family:Inter,"Segoe UI",system-ui,-apple-system,Roboto,Arial,sans-serif;background:var(--bg);color:var(--ink);line-height:1.5}
a{color:inherit}
.wrap{max-width:1180px;margin:0 auto;padding:0 20px}
header.top{border-top:6px solid;border-image:linear-gradient(90deg,#e0782f,#1f9d6b,#2f6fe0,#8a4fd8) 1;padding:28px 0 8px}
.brand{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap}
.brand a{text-decoration:none}
.logo{font-weight:800;font-size:22px;letter-spacing:-.01em}
.logo span{color:var(--acc)}
nav a{text-decoration:none;color:var(--muted);font-weight:600;margin-left:18px;font-size:15px}
nav a.on,nav a:hover{color:var(--ink)}
h1{font-size:clamp(30px,5vw,48px);line-height:1.1;font-weight:800;letter-spacing:-.02em;margin:34px 0 10px}
.lead{color:var(--muted);font-size:18px;max-width:640px}
h2{font-size:22px;font-weight:750;margin:42px 0 16px;display:flex;align-items:center;gap:10px}
h2 .pill{font-size:13px;font-weight:700;color:var(--muted);background:#fff;border:1px solid var(--line);border-radius:20px;padding:2px 10px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px}
.tile{display:block;text-decoration:none;background:var(--card);border-radius:18px;overflow:hidden;box-shadow:var(--shadow);transition:transform .15s ease}
.tile:hover{transform:translateY(-2px)}
.tile img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;background:#f1efe8}
.tile .tb{padding:14px 18px 18px;border-top:4px solid var(--a,var(--acc))}
.tile .kind{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--a,var(--acc))}
.tile .tt{font-weight:750;font-size:18px;margin:2px 0 4px}
.tile .tl{font-size:14px;color:var(--muted)}
.tile.doc img{aspect-ratio:16/10;object-position:top}
.hwlist{display:flex;flex-direction:column;gap:12px}
.hw{display:flex;align-items:center;gap:16px;background:var(--card);border-radius:16px;padding:12px 16px;box-shadow:var(--shadow)}
.hw img{width:64px;height:90px;object-fit:cover;object-position:top;border-radius:6px;border:1px solid var(--line);flex:none}
.hw .info{flex:1;min-width:0}
.hw .tt{font-weight:700;font-size:17px}
.hw .tl{font-size:14px;color:var(--muted)}
.btns{display:flex;gap:8px;flex-wrap:wrap}
.btn{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--line);background:#fff;color:var(--ink);text-decoration:none;font:inherit;font-weight:650;font-size:14px;padding:8px 14px;border-radius:10px;cursor:pointer;white-space:nowrap}
.btn:hover{border-color:#cfcbbd}
.btn.pri{background:var(--ink);color:#fff;border-color:var(--ink)}
.btn.ok{background:#1f9d6b;color:#fff;border-color:#1f9d6b}
.bar{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:18px 0 6px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px;margin-top:10px}
.cards button{all:unset;cursor:zoom-in;display:block;background:#fff;border-radius:14px;overflow:hidden;box-shadow:var(--shadow)}
.cards img{display:block;width:100%;aspect-ratio:16/9}
.cards .cp{font-size:13px;font-weight:650;color:var(--muted);padding:8px 12px}
.crumbs{font-size:14px;color:var(--muted);margin-top:26px}
.crumbs a{color:var(--muted)}
footer{color:var(--muted);font-size:13px;padding:50px 0 30px}
.note{font-size:14px;color:var(--muted);margin-top:8px}
/* lightbox */
.lb{position:fixed;inset:0;background:rgba(14,18,32,.94);display:none;align-items:center;justify-content:center;z-index:50;touch-action:pan-y}
.lb.on{display:flex}
.lb img{max-width:96vw;max-height:86vh;border-radius:10px;box-shadow:0 10px 40px rgba(0,0,0,.4)}
.lb .ctl{position:absolute;left:0;right:0;bottom:18px;display:flex;justify-content:center;align-items:center;gap:10px;color:#cfd3e2;font-size:15px}
.lb .ctl button{all:unset;cursor:pointer;color:#fff;background:rgba(255,255,255,.12);border-radius:10px;padding:8px 14px;font-weight:650}
.lb .ctl button:hover{background:rgba(255,255,255,.22)}
.lb .nav{all:unset;cursor:pointer;position:absolute;top:50%;transform:translateY(-50%);color:#fff;font-size:40px;padding:20px;opacity:.7}
.lb .nav:hover{opacity:1}
.lb .prev{left:4px}.lb .next{right:4px}
.lb .x{all:unset;cursor:pointer;position:absolute;top:12px;right:18px;color:#fff;font-size:30px;opacity:.8}
@media (max-width:600px){nav a{margin-left:12px}.hw{flex-wrap:wrap}.hw .btns{width:100%}.lb .nav{display:none}}
"""

JS = r"""
(function(){
  // copy-link buttons
  document.querySelectorAll('[data-copy]').forEach(function(b){
    b.addEventListener('click',function(){
      var url=new URL(b.getAttribute('data-copy'),location.href).href;
      var done=function(){var t=b.textContent;b.textContent='Ссылка скопирована';b.classList.add('ok');setTimeout(function(){b.textContent=t;b.classList.remove('ok')},1600)};
      if(navigator.clipboard){navigator.clipboard.writeText(url).then(done,function(){prompt('Ссылка:',url)})}else{prompt('Ссылка:',url)}
    });
  });
  // lightbox
  var items=[].slice.call(document.querySelectorAll('.cards button'));
  if(!items.length)return;
  var lb=document.getElementById('lb'),img=lb.querySelector('img'),cnt=lb.querySelector('.cnt'),i=0;
  function show(n){i=(n+items.length)%items.length;img.src=items[i].getAttribute('data-full');img.alt=items[i].getAttribute('data-cap');cnt.textContent=(i+1)+' / '+items.length+' · '+items[i].getAttribute('data-cap');
    var nx=new Image();nx.src=items[(i+1)%items.length].getAttribute('data-full');}
  function open(n){show(n);lb.classList.add('on');document.body.style.overflow='hidden'}
  function close(){lb.classList.remove('on');document.body.style.overflow='';if(document.fullscreenElement)document.exitFullscreen()}
  items.forEach(function(b,n){b.addEventListener('click',function(){open(n)})});
  lb.querySelector('.prev').onclick=function(e){e.stopPropagation();show(i-1)};
  lb.querySelector('.next').onclick=function(e){e.stopPropagation();show(i+1)};
  lb.querySelector('.x').onclick=close;
  lb.querySelector('.fs').onclick=function(e){e.stopPropagation();if(document.fullscreenElement)document.exitFullscreen();else if(lb.requestFullscreen)lb.requestFullscreen()};
  lb.addEventListener('click',function(e){if(e.target===lb)close()});
  document.addEventListener('keydown',function(e){if(!lb.classList.contains('on'))return;
    if(e.key==='ArrowRight'||e.key===' '){e.preventDefault();show(i+1)}else if(e.key==='ArrowLeft')show(i-1);else if(e.key==='Escape')close();else if(e.key==='f'||e.key==='а')lb.querySelector('.fs').click()});
  var x0=null;lb.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
  lb.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>40)show(i+(dx<0?1:-1));x0=null});
  var h=location.hash.match(/^#(\d+)$/);if(h)open(parseInt(h[1],10)-1);
})();
"""
os.makedirs(os.path.join(SITE, "assets"), exist_ok=True)
open(os.path.join(SITE, "assets", "style.css"), "w", encoding="utf-8").write(CSS)
open(os.path.join(SITE, "assets", "app.js"), "w", encoding="utf-8").write(JS)
open(os.path.join(SITE, ".nojekyll"), "w").close()
# favicon
fav = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1d2540"/><path d="M14 48 L32 14 L50 48 Z" fill="none" stroke="#e0782f" stroke-width="5" stroke-linejoin="round"/></svg>'
open(os.path.join(SITE, "assets", "favicon.svg"), "w").write(fav)

e = html.escape


def page(title, body, depth=0, active=""):
    up = "../" * depth
    nav = f'<nav><a href="{up}index.html" class="{"on" if active=="cat" else ""}">Материалы</a><a href="{up}dz/index.html" class="{"on" if active=="dz" else ""}">Домашние задания</a></nav>'
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><link rel="icon" href="{up}assets/favicon.svg"><link rel="stylesheet" href="{up}assets/style.css"></head><body>
<header class="top"><div class="wrap brand"><a href="{up}index.html" class="logo">Геометрия<span>.</span>карточки</a>{nav}</div></header>
<main class="wrap">{body}</main>
<footer class="wrap">Материалы для занятий по математике.</footer>
<script src="{up}assets/app.js"></script></body></html>"""


# ---------- index ----------
body = '<h1>Карточки и материалы по геометрии</h1><p class="lead">Теория и задачи в формате карточек для онлайн-доски, конспекты и домашние задания.</p>'
for g in GRADES:
    tiles = ""
    for s in sets_meta:
        if s["grade"] != g: continue
        n = len(s["cards"])
        tiles += f'''<a class="tile" style="--a:{s["acc"]}" href="t/{s["slug"]}/index.html"><img src="t/{s["slug"]}/{s["cards"][0]["thumb"]}" alt="" loading="lazy">
<div class="tb"><div class="kind">Карточки · {n} {plural(n,"шт.","шт.","шт.")}</div><div class="tt">{e(s["title"])}</div><div class="tl">{e(s["label"])}</div></div></a>'''
    for d in docs_meta:
        if d["grade"] != g: continue
        tiles += f'''<a class="tile doc" style="--a:#1d2540" href="docs/{d["slug"]}.pdf"><img src="docs/{d["slug"]}.webp" alt="" loading="lazy">
<div class="tb"><div class="kind">Конспект · PDF, {d["pages"]} стр.</div><div class="tt">{e(d["title"])}</div><div class="tl">{e(d["label"])}</div></div></a>'''
    if tiles:
        body += f'<h2>{g}</h2><div class="grid">{tiles}</div>'
body += f'<h2>Домашние задания <span class="pill">{len(hw_meta)}</span></h2><p class="note"><a href="dz/index.html">Все домашние задания →</a></p>'
open(os.path.join(SITE, "index.html"), "w", encoding="utf-8").write(page("Геометрия — карточки и материалы", body, 0, "cat"))

# ---------- set pages ----------
for s in sets_meta:
    btns = "".join(
        f'<button data-full="{c["img"]}" data-cap="{e(c["cap"])}"><img src="{c["thumb"]}" alt="{e(c["cap"])}" loading="lazy"><div class="cp">{i}. {e(c["cap"])}</div></button>'
        for i, c in enumerate(s["cards"], 1))
    body = f'''<div class="crumbs"><a href="../../index.html">Материалы</a> / {s["grade"]}</div>
<h1>{e(s["title"])}</h1><p class="lead">{e(s["label"])}</p>
<div class="bar"><div class="btns"><button class="btn pri" onclick="document.querySelector('.cards button').click()">▶ Показ на весь экран</button>
<a class="btn" href="kartochki.pdf">Скачать PDF</a><a class="btn" href="kartochki.zip">Скачать PNG (zip)</a>
<button class="btn" data-copy="index.html">Скопировать ссылку</button></div></div>
<p class="note">Клик по карточке открывает её крупно. Листать — стрелками ← →, пробелом или свайпом; F — полный экран, Esc — выход.</p>
<div class="cards">{btns}</div>
<div class="lb" id="lb"><button class="x" aria-label="Закрыть">✕</button><button class="nav prev" aria-label="Назад">‹</button><img alt=""><button class="nav next" aria-label="Вперёд">›</button>
<div class="ctl"><button class="fs">⛶ Полный экран</button><span class="cnt"></span></div></div>'''
    open(os.path.join(SITE, "t", s["slug"], "index.html"), "w", encoding="utf-8").write(page(s["title"], body, 2, "cat"))

# ---------- homework page ----------
rows = ""
for h in hw_meta:
    rows += f'''<div class="hw" id="{h["slug"]}"><img src="{h["slug"]}.webp" alt="" loading="lazy"><div class="info"><div class="tt">{e(h["title"])}</div>
<div class="tl">{h["grade"]} · PDF, {h["pages"]} {plural(h["pages"],"страница","страницы","страниц")}</div></div>
<div class="btns"><a class="btn pri" href="{h["slug"]}.pdf">Открыть</a><button class="btn" data-copy="{h["slug"]}.pdf">Скопировать ссылку</button></div></div>'''
body = f'''<h1>Домашние задания</h1><p class="lead">Ссылку на PDF можно отправить ученику — файл откроется прямо в браузере.</p>
<h2>Все задания</h2><div class="hwlist">{rows}</div>'''
open(os.path.join(SITE, "dz", "index.html"), "w", encoding="utf-8").write(page("Домашние задания", body, 1, "dz"))

# ---------- readme ----------
open(os.path.join(SITE, "README.md"), "w", encoding="utf-8").write(
"""# Геометрия — карточки и материалы

Статический сайт для GitHub Pages.

- `index.html` — каталог
- `t/<тема>/` — набор карточек: PNG, превью, PDF и zip
- `docs/` — конспекты
- `dz/` — домашние задания (PDF)

Ответы на сайт не выкладываются: репозиторий и сайт публичные.
""")

total = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(SITE) for f in fs)
nfiles = sum(len(fs) for _, _, fs in os.walk(SITE))
print("files", nfiles, "MB", round(total / 1e6, 1))
