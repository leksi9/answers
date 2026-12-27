"""Общие формулы для разборов второй части ОГЭ: один шрифт (Inter), узкие пробелы вокруг знаков,
системы с фигурной скобкой, таблицы «v · t · s». Подключать: from oge_math import T, sy, tab, MATHCSS; L.T = T."""
import re
from konspekt_lib import M

_REL = re.compile(r'(=|≤|≥|≠|⇔|&lt;|&gt;)')


def _spaced(h):
    parts = re.split(r'(<[^>]+>)', h)
    return ''.join(q if q.startswith('<') else _REL.sub('\u202f\\1\u202f', q) for q in parts)


def T(s):
    parts = s.split('$')
    return ''.join(_spaced(M(q)) if k % 2 else q for k, q in enumerate(parts))


def sy(*rows, sq=False):
    r = ''.join(f'<span>{T(x)}</span>' for x in rows)
    return f'<span class="sys{" sq" if sq else ""}"><span class="rows">{r}</span></span>'


def tab(head, rows, cls=''):
    h = '<tr>' + ''.join(f'<th>{T(x)}</th>' for x in head) + '</tr>'
    b = ''.join('<tr>' + ''.join(f'<td>{T(str(c))}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table class="mv ht {cls}">{h}{b}</table>'


MATHCSS = '''
.v{font-family:Inter,sans-serif;font-style:italic;font-size:1em;line-height:inherit;padding:0 .04em 0 .01em;font-weight:inherit}
.fn{font-family:Inter,sans-serif;font-size:1em}
svg .ax{font-family:Inter,sans-serif}
.sys{display:inline-flex;align-items:center;vertical-align:middle;margin:2px 4px;padding-left:10px;position:relative}
.sys:before{content:"";position:absolute;left:0;top:2px;bottom:2px;width:7px;border:1.6px solid #1d2540;border-right:none;border-radius:8px 0 0 8px}
.sys.sq:before{border-radius:0}
.sys .rows{display:flex;flex-direction:column;line-height:1.5}
.mv{width:auto;margin:6px 0 10px;border-collapse:collapse}.mv td,.mv th{border:1px solid #d9dbe5;padding:5px 14px;text-align:center;white-space:nowrap}
.mv th{background:#f6f5f0;font-size:9pt}.mv td:first-child{text-align:left}
'''
