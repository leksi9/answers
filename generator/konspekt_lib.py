#!/usr/bin/env python3
"""Конспект «Неравенства»: HTML -> PDF (Chrome), в стиле конспекта по геометрии."""
import re, html, itertools, sys

# ---------------------------------------------------------------- math markup
def _group(s, i):
    """s[i] == '{' -> (content, next_index)"""
    assert s[i] == '{', s
    depth = 0
    for j in range(i, len(s)):
        if s[j] == '{': depth += 1
        elif s[j] == '}':
            depth -= 1
            if depth == 0:
                return s[i+1:j], j+1
    raise ValueError(s)

WORDS = ('log', 'lg', 'ln', 'sin', 'cos', 'tg', 'или', 'и', 'нет', 'решений', 'любое', 'ОДЗ')

def M(s):
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if s.startswith(r'\frac', i):
            a, i = _group(s, i+5); b, i = _group(s, i)
            out.append(f'<span class="fr"><span>{M(a)}</span><span>{M(b)}</span></span>')
        elif s.startswith(r'\vec', i):
            a_, i = _group(s, i+4)
            out.append(f'<span class="vec">{M(a_)}</span>')
        elif s.startswith(r'\root', i):
            n_, i = _group(s, i+5); a, i = _group(s, i)
            out.append(f'<span class="nrt"><sup>{n_}</sup>√<span>{M(a)}</span></span>')
        elif s.startswith(r'\sqrt', i):
            a, i = _group(s, i+5)
            out.append(f'<span class="sq">√<span>{M(a)}</span></span>')
        elif s.startswith('\\{', i) or s.startswith('\\}', i):
            out.append(s[i+1]); i += 2
        elif s.startswith('{,}', i):
            out.append(','); i += 3
        elif c == '\\' and i+1 < len(s) and s[i+1].isalpha():
            i += 1
        elif c in '^_':
            tag = 'sup' if c == '^' else 'sub'
            if s[i+1] == '{':
                a, i = _group(s, i+1)
            else:
                a, i = s[i+1], i+2
            out.append(f'<{tag}>{M(a)}</{tag}>')
        elif c.isalpha() and c.isascii():
            j = i
            while j < len(s) and s[j].isalpha() and s[j].isascii(): j += 1
            w = s[i:j]
            if w in ('log', 'lg', 'ln', 'Ox', 'Oy', 'sin', 'cos', 'tg', 'ctg'):
                out.append(f'<span class="fn">{w}</span>')
            else:
                out.extend(f'<i class="v">{ch}</i>' for ch in w)
            i = j
        elif c == '-':
            out.append('−'); i += 1
        elif c == '*':
            out.append('·'); i += 1
        elif c == '<':
            out.append('&lt;'); i += 1
        elif c == '>':
            out.append('&gt;'); i += 1
        elif c == '&':
            out.append('&amp;'); i += 1
        elif c == '~':
            out.append('&nbsp;'); i += 1
        else:
            out.append(c); i += 1
    return '<span class="m">' + ''.join(out) + '</span>'

def T(s):
    """text with $math$"""
    parts = s.split('$')
    return ''.join(M(p) if k % 2 else p for k, p in enumerate(parts))

# ---------------------------------------------------------------- number line
_ids = itertools.count()
ORANGE, BLUE, GREEN, PURPLE, INK = '#e0782f', '#2f6fe0', '#1f9d6b', '#8a4fd8', '#1d2540'

def nl(pts, sh=(), signs=None, w=300, cap=None, iso=()):
    """pts: [(label, filled)], sh: [(i, j)] i=-1 left edge, j=n right edge,
    or (i, j, level). signs: list of n+1 strings. iso: indices drawn as solution points."""
    n = len(pts)
    uid = next(_ids)
    m = 14
    xs = [m + 10 + (k+1)*(w-2*m-20)/(n+1) for k in range(n)]
    L, R = m - 4, w - m + 2
    top = 26 if signs else 8
    ay = top + 22
    hgt = ay + 24 + (14 if cap else 0)
    pos = lambda k: L if k == -1 else (R - 6 if k == n else xs[k])
    o = [f'<svg class="nl" viewBox="0 0 {w} {hgt}" width="{w}" height="{hgt}" xmlns="http://www.w3.org/2000/svg">',
         f'<defs><pattern id="h{uid}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         f'<line x1="0" y1="0" x2="0" y2="6" stroke="{BLUE}" stroke-width="1.4"/></pattern>'
         f'<pattern id="g{uid}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">'
         f'<line x1="0" y1="0" x2="0" y2="6" stroke="{ORANGE}" stroke-width="1.4"/></pattern></defs>']
    for s in sh:
        i, j = s[0], s[1]; lev = s[2] if len(s) > 2 else 0
        x1, x2 = pos(i), pos(j)
        hh = (16 if not signs else 9) if lev == 0 else 10
        fill = f'url(#h{uid})' if lev == 0 else f'url(#g{uid})'
        o.append(f'<rect x="{x1:.1f}" y="{ay-hh}" width="{x2-x1:.1f}" height="{hh}" fill="{fill}" opacity=".85"/>')
    o.append(f'<line x1="{L}" y1="{ay}" x2="{R}" y2="{ay}" stroke="{INK}" stroke-width="1.3"/>')
    o.append(f'<path d="M{R} {ay} l-7 -3.5 v7 z" fill="{INK}"/>')
    o.append(f'<text x="{R-2}" y="{ay+15}" class="ax">x</text>')
    if signs:
        edges = [L+2] + xs + [R-8]
        for k in range(n+1):
            a, b = edges[k], edges[k+1]
            mid = (a+b)/2
            col = ORANGE if signs[k] == '+' else BLUE
            o.append(f'<path d="M{a:.1f} {ay} Q{mid:.1f} {ay-24} {b:.1f} {ay}" fill="none" stroke="#9aa0b8" stroke-width=".9"/>')
            o.append(f'<text x="{mid:.1f}" y="{ay-17}" class="sg" fill="{col}">{"+" if signs[k]=="+" else "−"}</text>')
    for k, (lab, filled) in enumerate(pts):
        x = xs[k]
        f = INK if filled else '#fff'
        o.append(f'<circle cx="{x:.1f}" cy="{ay}" r="3.6" fill="{f}" stroke="{INK}" stroke-width="1.3"/>')
        if k in iso:
            o.append(f'<circle cx="{x:.1f}" cy="{ay}" r="7" fill="none" stroke="{BLUE}" stroke-width="1.2"/>')
        o.append(f'<text x="{x:.1f}" y="{ay+17}" class="lb">{lab}</text>')
    if cap:
        o.append(f'<text x="{w/2}" y="{hgt-3}" class="cp">{cap}</text>')
    o.append('</svg>')
    return ''.join(o)

# ---------------------------------------------------------------- parabolas
def par(kind, up=True, w=150, h=96, title=''):
    """kind: 'two' | 'one' | 'none'; sign zones shown."""
    ax = 62
    sx = lambda x: w/2 + x*22
    if kind == 'two':  f = lambda x: (x*x - 1.6)*13
    elif kind == 'one': f = lambda x: x*x*13
    else: f = lambda x: (x*x + .9)*13
    if not up:
        g = f; f = lambda x: -g(x)
    pts = []
    x = -3.2
    while x <= 3.2001:
        y = ax - f(x)
        if 4 <= y <= h - 4: pts.append(f'{sx(x):.1f},{y:.1f}')
        x += .05
    o = [f'<svg class="pb" viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">']
    o.append(f'<line x1="6" y1="{ax}" x2="{w-6}" y2="{ax}" stroke="{INK}" stroke-width="1.1"/>')
    o.append(f'<path d="M{w-6} {ax} l-6 -3 v6 z" fill="{INK}"/>')
    o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{PURPLE}" stroke-width="2"/>')
    if kind == 'two':
        r = 1.6 ** .5
        for v, l in ((-r, 'x₁'), (r, 'x₂')):
            o.append(f'<circle cx="{sx(v):.1f}" cy="{ax}" r="3" fill="{INK}"/>')
            o.append(f'<text x="{sx(v):.1f}" y="{ax+14 if up else ax-6}" class="lb">{l}</text>')
        s_out, s_in = ('+', '−') if up else ('−', '+')
        o.append(f'<text x="{sx(-2.6):.1f}" y="{ax-6 if up else ax+16}" class="sg" fill="{ORANGE if up else BLUE}">{s_out}</text>')
        o.append(f'<text x="{sx(2.6):.1f}" y="{ax-6 if up else ax+16}" class="sg" fill="{ORANGE if up else BLUE}">{s_out}</text>')
        o.append(f'<text x="{sx(0):.1f}" y="{ax+16 if up else ax-6}" class="sg" fill="{BLUE if up else ORANGE}">{s_in}</text>')
    elif kind == 'one':
        o.append(f'<circle cx="{sx(0):.1f}" cy="{ax}" r="3" fill="{INK}"/>')
        o.append(f'<text x="{sx(0):.1f}" y="{ax+14}" class="lb">x₀</text>')
        for v in (-2, 2):
            o.append(f'<text x="{sx(v):.1f}" y="{ax-6}" class="sg" fill="{ORANGE}">+</text>')
    else:
        for v in (-2.4, 2.4):
            o.append(f'<text x="{sx(v):.1f}" y="{ax-6}" class="sg" fill="{ORANGE}">+</text>')
    o.append('</svg>')
    return ''.join(o)

# ---------------------------------------------------------------- blocks
COLORS = [ORANGE, BLUE, GREEN, PURPLE]
_sec = itertools.count(1)

def H(title, grade=None):
    k = next(_sec)
    col = COLORS[(k-1) % 4]
    g = f'<span class="gr">{grade}</span>' if grade else ''
    return f'<h2 id="s{k}"><span class="num" style="background:{col}">{k}</span>{T(title)}{g}</h2>'

def F(*items):
    return '<div class="f">' + '<span class="sep"></span>'.join(f'<span>{T(x)}</span>' for x in items) + '</div>'

def P(s, cls=''):
    return f'<p class="{cls}">{T(s)}</p>'

def UL(*items):
    return '<ul>' + ''.join(f'<li>{T(x)}</li>' for x in items) + '</ul>'

def WHY(s, title='Почему так?'):
    return f'<div class="why"><b>{title}</b> {T(s)}</div>'

def ERR(*items, title='Типичные ошибки'):
    return f'<div class="err"><div class="k">{title}</div>' + UL(*items) + '</div>'

def NOTE(s):
    return f'<p class="note">{T(s)}</p>'

def EX(q, steps, ans, fig=None):
    st = ''.join(f'<li>{T(x)}</li>' for x in steps)
    body = f'<div class="q">{T(q)}</div><ol>{st}</ol><div class="ans">Ответ: {T(ans)}</div>'
    if fig:
        body = f'<div class="exrow"><div>{body}</div><div class="exfig">{fig}</div></div>'
    return f'<div class="ex"><div class="k">Пример</div>{body}</div>'

def ROW(text, fig):
    return f'<div class="row"><div class="rt">{text}</div><div class="rf">{fig}</div></div>'

def ALG(title, *steps):
    return (f'<div class="alg"><div class="k">{title}</div><ol>' +
            ''.join(f'<li>{T(s)}</li>' for s in steps) + '</ol></div>')


CSS = r'''
@page{size:A4;margin:13mm 14mm 14mm 14mm}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,sans-serif;color:#1d2540;font-size:9.6pt;line-height:1.5;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.eyebrow{color:#e0782f;font-weight:700;font-size:8pt;letter-spacing:.08em;text-transform:uppercase}
h1{font-size:23pt;font-weight:800;letter-spacing:-.015em;line-height:1.15;margin:2px 0 3px}
.toc{color:#6b7390;font-size:8pt;padding-bottom:8px;border-bottom:2px solid #e0782f;margin-bottom:6px}
h2{font-size:13pt;font-weight:700;margin:16px 0 7px;display:flex;align-items:center;gap:9px;break-after:avoid}
h2 .num{color:#fff;border-radius:6px;min-width:22px;height:22px;display:inline-flex;align-items:center;justify-content:center;font-size:10.5pt}
h2 .gr{margin-left:auto;font-size:7.5pt;font-weight:600;color:#6b7390;background:#f3f1ea;border-radius:10px;padding:1px 8px;letter-spacing:.02em}
p{margin:4px 0}
ul,ol{margin:4px 0 4px 18px}
li{margin:2px 0}
b.o{color:#d1561a}
.m{white-space:nowrap}
.v{font-family:"Latin Modern Roman",serif;font-style:italic;font-size:1.13em;line-height:1;padding:0 .02em}
.fn{font-family:"Latin Modern Roman",serif;font-size:1.08em;margin-right:.05em}
sup,sub{font-size:.72em;line-height:0}
.fr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;margin:0 .12em;line-height:1.12}
.fr>span:first-child{border-bottom:1px solid currentColor;padding:0 .15em}
.fr>span{font-size:.92em}
.sq>span{border-top:1px solid currentColor;padding:0 .1em;margin-left:.04em}
.f{display:inline-flex;flex-wrap:wrap;align-items:center;gap:6px 0;background:#edf2fd;border-radius:7px;padding:6px 12px;margin:5px 0;font-weight:600;font-size:10pt}
.f .sep{display:inline-block;width:1px;height:16px;background:#c8d4f0;margin:0 12px}
.why{background:#fdf3ea;border-left:3px solid #e0782f;border-radius:0 6px 6px 0;padding:6px 10px;margin:7px 0;font-size:9pt;break-inside:avoid}
.why b:first-child{color:#d1561a}
.note{color:#6b7390;font-size:8.5pt}
.ex{border:1px solid #e6e4dc;border-radius:8px;padding:7px 11px;margin:7px 0;break-inside:avoid}
.ex .k,.alg .k,.err .k{font-size:7pt;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#1f9d6b}
.ex .q{font-weight:600;margin:1px 0 2px}
.ex ol{font-size:9pt}
.ans{color:#1f9d6b;font-weight:700;font-size:9.2pt}
.exrow{display:flex;gap:10px;align-items:center}.exrow>div:first-child{flex:1}
.exfig{flex:none}
.alg{background:#f6f5f0;border-radius:8px;padding:7px 11px;margin:7px 0;break-inside:avoid}
.alg .k{color:#2f6fe0}
.err{background:#fdeeee;border-radius:8px;padding:7px 11px;margin:8px 0;break-inside:avoid;font-size:9pt}
.err .k{color:#c43d3d}
.row{display:flex;gap:14px;align-items:center}.rt{flex:1}.rf{flex:none;display:flex;flex-direction:column;gap:2px}
table{border-collapse:collapse;width:100%;margin:6px 0;font-size:9pt;break-inside:avoid}
th{text-align:left;font-size:7.5pt;text-transform:uppercase;letter-spacing:.05em;color:#6b7390;font-weight:700;border-bottom:1.5px solid #e6e4dc;padding:4px 6px}
td{border-bottom:1px solid #eeece5;padding:3px 6px;vertical-align:middle}
.gaps td.pic{padding:0 4px}.gaps svg{display:block}
.mut{color:#6b7390}
svg text{font-family:Inter,sans-serif}
svg .lb{font-size:10px;text-anchor:middle;fill:#1d2540;font-weight:600}
svg .ax{font-size:11px;font-style:italic;font-family:"Latin Modern Roman",serif;fill:#1d2540;text-anchor:end}
svg .sg{font-size:13px;font-weight:800;text-anchor:middle}
svg .cp{font-size:9px;text-anchor:middle;fill:#6b7390}
.parrow{display:flex;gap:10px;margin:6px 0;break-inside:avoid}
.pc{flex:1;border:1px solid #e6e4dc;border-radius:8px;padding:6px 8px;font-size:8.7pt}
.pc svg{display:block;margin:0 auto}
.pt{font-weight:700;margin:2px 0}
.lvl{font-weight:700;font-size:10pt;margin:10px 0 3px}
.tasks .t{display:flex;gap:9px;align-items:flex-start;padding:4px 0;border-bottom:1px solid #eeece5;break-inside:avoid}
.tn{color:#fff;font-weight:700;font-size:8pt;border-radius:5px;min-width:19px;height:19px;display:inline-flex;align-items:center;justify-content:center;flex:none;margin-top:1px}
.ege{background:#1d2540;color:#fff;font-size:7pt;font-weight:700;border-radius:4px;padding:1px 5px;margin-right:4px;vertical-align:1px}
.cheat{border:2px solid #e0782f;border-radius:10px;padding:10px 14px;margin-top:14px;break-inside:avoid}
.cheat h3{font-size:12pt;margin-bottom:4px}
.cheat td{padding:5px 6px}
.cheat td.c1{color:#6b7390;width:42%}
.err.big{margin-top:16px}
'''

# n-th root support
CSS += '.nrt{white-space:nowrap}.nrt sup{font-size:.62em;margin-right:-.32em;vertical-align:.75em}.nrt>span{border-top:1px solid currentColor;padding:0 .1em;margin-left:.04em}'

def render(body, title, foot_text, out_pdf, extra_css='', footer=True):
    import pathlib
    from playwright.sync_api import sync_playwright
    html_ = f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}{extra_css}</style></head><body>{body}</body></html>'
    hp = pathlib.Path(out_pdf).with_suffix('.html')
    hp.write_text(html_)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = b.new_page()
        pg.goto('file://' + str(hp.resolve()))
        pg.wait_for_timeout(300)
        foot = ('<div style="width:100%;font-family:Inter;font-size:6.5px;color:#1d2540;padding:0 14mm;'
                f'display:flex;justify-content:space-between"><span>{foot_text}</span>'
                '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
        pg.pdf(path=out_pdf, format='A4', print_background=True,
               display_header_footer=footer, header_template='<div></div>', footer_template=foot if footer else '<div></div>',
               margin={'top': '13mm', 'bottom': '14mm', 'left': '14mm', 'right': '14mm'})
        b.close()

CSS += ('.vec{display:inline-block;position:relative;padding-top:.22em;line-height:1}'
        '.vec::before{content:"";position:absolute;left:.08em;right:.12em;top:.05em;border-top:1px solid currentColor}'
        '.vec::after{content:"";position:absolute;right:0;top:-.11em;border-left:.34em solid currentColor;border-top:.17em solid transparent;border-bottom:.17em solid transparent}')
