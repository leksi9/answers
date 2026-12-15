"""Собирает HTML конспекта по физике из общей шапки (стиль «Работа и энергия») и тела.
python3 assemble.py <body.html> <out.html> "<Заголовок для title>" "<Подвал слева>" """
import sys, pathlib
here = pathlib.Path(__file__).parent
base = (here / "konspekt.html").read_text(encoding="utf-8")
head = base[:base.index("</style></head><body>") + len("</style></head><body>")]
tail = base[base.index("<script>\nrenderMathInElement"):]
body_f, out_f, title, foot = sys.argv[1:5]
head = head.replace("<title>Работа и энергия — конспект</title>", f"<title>{title}</title>")
head = head.replace('content: "Работа и энергия · 9 класс"', f'content: "{foot}"')
body = (here / body_f).read_text(encoding="utf-8")
(here / out_f).write_text(head + "\n" + body + "\n" + tail, encoding="utf-8")
