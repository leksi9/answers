# Физика, 9 класс — исходники

Вёрстка — HTML + KaTeX, PDF печатает Chrome через Playwright. Сначала `npm i katex@0.16` в этой папке.

| Материал | Как собрать | Проверка |
|---|---|---|
| Конспект «Работа и энергия» + ответы | `python3 render.py "$PWD/konspekt.html" out.pdf`, `python3 render.py "$PWD/otvety.html" out.pdf` | `check_fizika_energiya.py` |
| Конспект «Кинематика и силы» | `python3 assemble.py kin_body.html kinematika.html "Кинематика и силы — конспект" "Кинематика и силы · 9 класс"`, затем `render.py` | `check_fizika_kinematika.py` |
| Пробная контрольная «Движение и силы» | `python3 assemble.py kr_body.html kr.html "Движение и силы — пробная контрольная" "Пробная контрольная · движение и силы · 9 класс"`, затем `render.py` | там же |
| Решения задач 15–24 «Кинематики» | `python3 assemble.py razbor_body.html razbor.html "Кинематика и силы — решения 15–24" "Кинематика и силы · решения 15–24"`, затем `render.py` | `check_fizika_kinematika.py` |
| Решения задач 15–25 «Работы и энергии» | `python3 assemble.py razbor_energ_body.html razbor_energ.html "Работа и энергия — решения 15–25" "Работа и энергия · решения 15–25"`, затем `render.py` | `check_fizika_energiya.py` |
| ДЗ «Законы сохранения» | `python3 assemble.py dz_body.html dz.html "Законы сохранения — домашнее задание" "ДЗ · законы сохранения · 9 класс"`, затем `render.py`; ответы — `make_otvety_dz_zakony.py` | — |
| Ответы к «Кинематике» и к контрольной | `python3 make_otvety_kinematika.py` | там же |

`konspekt.html` — общий стиль: `assemble.py` берёт из него шапку и подставляет тело нового конспекта.
Конспекты и контрольные кладутся в `studying/docs/`, ответы — в `otvety/konspekty/` и `otvety/kontrolnye/`.
