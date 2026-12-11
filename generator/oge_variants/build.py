"""Сборка тренировочных вариантов ОГЭ по математике: варианты и ключи в PDF.

python3 build.py            — собрать все варианты
python3 build.py 2 3        — только указанные
Результат: out/oge-matematika-variant-0N.pdf и out/oge-matematika-variant-0N-otvety.pdf
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"

# Ответы части 1 (задания 1–19); десятичная запятая, минус — как в бланке
ANSWERS = {
    1: "5412 20 40 73 6 6,4 3 28 -2 0,28 231 8 2 180 20 63 156 14 2",
    2: "4521 72 19 200 625 -363 2 30 -7 0,3 312 -20 2 61 116 104 8 2 3",
    3: "3214 875 930 50 40 -2,7 2 9 -10,5 0,5 132 4 4 3200 62 36 78 16 1",
    4: "231 8 2800 31000 50 4,5 3 6 -1 0,87 213 11 1 17 90 12 63 5 3",
    5: "10 4 6 150 1,6 -0,8 2 16 36 0,4 312 10 3 10 26 15 40 24 1",
}


def fmt(a):
    return f"${a.replace(',', '{,}')}$" if a.startswith("-") else a


def table(n):
    a = [fmt(x) for x in ANSWERS[n].split()]
    assert len(a) == 19, (n, len(a))
    rows = []
    for i in range(5):
        cells = []
        for col in range(4):
            k = col * 5 + i  # 0-based номер задания
            cells += [str(k + 1), a[k]] if k < 19 else ["", ""]
        rows.append(" & ".join(cells) + r"\\\hline")
    head = r"\textbf{№} & \textbf{Ответ} & " * 3 + r"\textbf{№} & \textbf{Ответ}\\\hline"
    return ("{\\renewcommand{\\arraystretch}{1.35}\\begin{tabular}{|c|c||c|c||c|c||c|c|}\\hline\n"
            + head + "\n" + "\n".join(rows) + "\n\\end{tabular}}\n")


def compile_doc(body, name):
    main = HERE / f"{name}.tex"
    main.write_text("\\input{preamble}\n\\begin{document}\n\\input{" + body + "}\n\\end{document}\n", encoding="utf-8")
    for _ in range(2):
        r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", main.name],
                           cwd=HERE, capture_output=True, text=True)
        if r.returncode:
            print(r.stdout[-3000:])
            raise SystemExit(f"Ошибка сборки {name}")
    OUT.mkdir(exist_ok=True)
    (HERE / f"{name}.pdf").replace(OUT / f"{name}.pdf")
    for ext in ("aux", "log", "out", "tex"):
        (HERE / f"{name}.{ext}").unlink(missing_ok=True)


def main():
    nums = [int(x) for x in sys.argv[1:]] or sorted(ANSWERS)
    for n in nums:
        (HERE / f"k{n}_table.tex").write_text(table(n), encoding="utf-8")
        compile_doc(f"v{n}", f"oge-matematika-variant-{n:02d}")
        compile_doc(f"k{n}", f"oge-matematika-variant-{n:02d}-otvety")
        print(f"Вариант {n}: готово")


if __name__ == "__main__":
    main()
