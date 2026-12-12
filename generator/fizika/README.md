# Физика — исходники конспектов

Конспект «Работа и энергия» (9 класс, Пёрышкин §25–27) и ответы к нему.
Вёрстка — HTML + KaTeX, PDF печатает Chrome через Playwright.

```
npm i katex@0.16
python3 render.py "$PWD/konspekt.html" "$PWD/konspekt-fizika-rabota-energiya.pdf"
python3 render.py "$PWD/otvety.html"   "$PWD/otvety-fizika-rabota-energiya.pdf"
python3 check_fizika_energiya.py   # численная проверка всех ответов
```

Конспект кладётся в `studying/docs/`, ответы — в `otvety/konspekty/`.
