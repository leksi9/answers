"""Варианты ОГЭ в Telegram-канал по расписанию.

Суббота — следующий вариант (PDF с публичного сайта, репозиторий studying).
Пятница — ответы к варианту, вышедшему в прошлую субботу (PDF отсюда, из приватного answers).

Подписи, обложки и клиент Telegram берутся из studying/tools/tg_publish.py,
поэтому workflow выкачивает studying рядом (в папку studying/).
Состояние — tg/variants-state.json в этом репозитории.

    python tg/variants.py variant   # опубликовать следующий вариант
    python tg/variants.py answers   # опубликовать ответы к последнему варианту
"""
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ANSWERS = HERE.parent
STUDYING = ANSWERS / "studying"
STATE = HERE / "variants-state.json"

sys.path.insert(0, str(STUDYING / "tools"))
import tg_publish as tp  # noqa: E402

tp.ROOT = STUDYING
tp.OUT = ANSWERS / "out"


def load():
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {"posted": [], "answered": []}


def save(st):
    STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")


def variants():
    """Варианты из каталога сайта, по номеру: {номер: item}."""
    out = {}
    for pdf, it in tp.parse_catalog().items():
        if it["kind"] == "variant":
            m = re.search(r"variant-(\d+)\.pdf$", pdf)
            if m and (STUDYING / pdf).exists():
                out[int(m.group(1))] = it
    return dict(sorted(out.items()))


def admin(text):
    tp.tg("sendMessage", {"chat_id": os.environ["TELEGRAM_ADMIN_ID"], "text": text})


def today_msk():
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=3))).date()


def recently(st, key, days=5):
    """Защита от повтора: запасные и запоздавшие запуски не публикуют второй раз за неделю."""
    last = st.get(key)
    return bool(last) and (today_msk() - dt.date.fromisoformat(last)).days < days


def post_variant():
    st = load()
    if recently(st, "last_variant"):
        print(f"Вариант уже опубликован {st['last_variant']} — пропускаю")
        return
    all_v = variants()
    left = [n for n in all_v if n not in st["posted"]]
    if not left:
        admin("Варианты ОГЭ закончились — в эту субботу публиковать нечего. Добавь новые в studying/oge и ответы в answers/otvety/oge.")
        return
    n = left[0]
    it = all_v[n]
    if not (ANSWERS / "otvety" / "oge" / Path(it["pdf"]).name).exists():
        admin(f"⚠️ К варианту № {n} нет ответов в answers/otvety/oge — всё равно публикую, но в пятницу ответов не будет.")
    post = tp.post_files(it)
    post["caption"] = post["caption"].replace("📎 PDF", "🗓 Ответы — в пятницу.\n\n📎 PDF", 1)
    tp.send_post(os.environ["TELEGRAM_CHANNEL_ID"], post)
    st["posted"].append(n)
    st["last_variant"] = today_msk().isoformat()
    save(st)
    print(f"Опубликован вариант № {n}")
    if len(left) - 1 <= 1:
        admin(f"Вариантов ОГЭ в запасе осталось: {len(left) - 1}. Пора добавить новые.")


def post_answers():
    st = load()
    if recently(st, "last_answers"):
        print(f"Ответы уже опубликованы {st['last_answers']} — пропускаю")
        return
    waiting = [n for n in st["posted"] if n not in st["answered"]]
    if not waiting:
        print("Нет вариантов, ждущих ответов")
        return
    n = waiting[-1]
    name = f"oge-matematika-variant-{n:02d}.pdf"
    path = ANSWERS / "otvety" / "oge" / name
    if not path.exists():
        admin(f"⚠️ Пятница: нет файла ответов {name} в answers/otvety/oge — ответы к варианту № {n} не опубликованы.")
        return
    caption = (f"✅ Ответы к тренировочному варианту ОГЭ № {n}\n\n"
               "Ответы ко всем 25 заданиям и полные решения части 2. "
               "Сверься и посчитай баллы — сколько получилось?\n\n"
               "#ответы #вариант #математика #9класс #огэ")
    tp.tg("sendDocument", {"chat_id": os.environ["TELEGRAM_CHANNEL_ID"], "caption": caption},
          {"document": (f"otvety-oge-variant-{n:02d}.pdf", path.read_bytes())})
    st["answered"].append(n)
    st["last_answers"] = today_msk().isoformat()
    save(st)
    print(f"Опубликованы ответы к варианту № {n}")


if __name__ == "__main__":
    {"variant": post_variant, "answers": post_answers}[sys.argv[1]]()
