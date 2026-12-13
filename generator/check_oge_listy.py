#!/usr/bin/env python3
"""Проверка всех ответов в разборе «ОГЭ №1–5. Листы бумаги» (make_oge_listy.py)."""
import math

SIZES = {0: (1189, 841), 1: (841, 594), 2: (594, 420), 3: (420, 297), 4: (297, 210),
         5: (210, 148), 6: (148, 105), 7: (105, 74)}
area_cm2 = lambda n: 10000 / 2 ** n
r10 = lambda x: int(round(x / 10) * 10)
r5 = lambda x: int(round(x / 5) * 5)
errors = 0


def ok(name, got, want):
    global errors
    good = (got == want) if isinstance(want, str) else abs(got - want) < 1e-9
    errors += not good
    print(f"{'OK ' if good else 'ERR'} {name}: {got} (в файле {want})")


def match(rows, formats):
    """rows: номера строк -> размеры; formats: форматы в порядке столбцов таблицы."""
    by_size = {v: k for k, v in rows.items()}
    return ''.join(str(by_size[SIZES[f]]) for f in formats)


# правила: длина A(n+1) = ширина A(n); ширина A(n+1) = длина A(n) / 2 (с точностью до мм)
for n in range(7):
    L, W = SIZES[n]
    assert SIZES[n + 1][0] == W and abs(SIZES[n + 1][1] - L / 2) <= 0.5, n

# тип 1
ok('1 пример', match({1: SIZES[6], 2: SIZES[1], 3: SIZES[4], 4: SIZES[3]}, [1, 3, 4, 6]), '2431')
ok('1 а', match({1: SIZES[2], 2: SIZES[5], 3: SIZES[0], 4: SIZES[7]}, [0, 2, 5, 7]), '3124')
ok('1 б', match({1: SIZES[6], 2: SIZES[4], 3: SIZES[2], 4: SIZES[5]}, [2, 4, 5, 6]), '3241')
# тип 2
ok('2 пример A1→A5', 2 ** (5 - 1), 16)
ok('2 а A0→A3', 2 ** 3, 8)
ok('2 б A2→A7', 2 ** 5, 32)
# тип 3: ширина, кратно 10
ok('3 пример ширина A4 из A3 420×297', r10(420 / 2), 210)
ok('3 а ширина A2 из A1 841×594', r10(841 / 2), 420)
ok('3 б ширина A0 = длина A1 = 841', r10(841), 840)
# тип 4: длина, кратно 10
ok('4 пример длина A1 = ширина A0 841', r10(841), 840)
ok('4 а длина A3 = ширина A2 420', r10(420), 420)
ok('4 б длина A5 = ширина A4 210', r10(210), 210)
# тип 5
ok('5 пример A6 большая/меньшая', round(148 / 105, 1), 1.4)
ok('5 а A3 меньшая/большая', round(297 / 420, 1), 0.7)
ok('5 б A5 диагональ/меньшая', round(math.hypot(210, 148) / 148, 1), 1.7)
ok('5 теория √2', round(math.sqrt(2), 2), 1.41)
ok('5 теория √3', round(math.sqrt(3), 2), 1.73)
# тип 6
ok('6 пример A3, см²', area_cm2(3), 1250)
ok('6 а A5, см²', area_cm2(5), 312.5)
ok('6 б A1, см²', area_cm2(1), 5000)
ok('6 сравнение A4 по размерам', round(29.7 * 21.0, 1), 623.7)
# тип 7
ok('7 пример A2, 120 л., 180 г/м²', 120 * area_cm2(2) / 10000 * 180, 5400)
ok('7 а A4, 500 л., 80 г/м²', 500 * area_cm2(4) / 10000 * 80, 2500)
ok('7 б A3, 250 л., 100 г/м²', 250 * area_cm2(3) / 10000 * 100, 3125)
# тип 8
ok('8 пример A2→A3, 20 пт', round(20 / math.sqrt(2)), 14)
ok('8 а A4→A3, 15 пт', round(15 * math.sqrt(2)), 21)
ok('8 б A5→A3, 12 пт', round(12 * 2), 24)
ok('8 в A3→A5, 18 пт', round(18 / 2), 9)
# итоговый набор
ok('Итог 1', match({1: SIZES[4], 2: SIZES[0], 3: SIZES[6], 4: SIZES[2]}, [0, 2, 4, 6]), '2413')
ok('Итог 2 A2→A6', 2 ** 4, 16)
ok('Итог 3 ширина A5 из A4 297×210', r10(297 / 2), 150)
ok('Итог 4 площадь A4, см²', area_cm2(4), 625)
ok('Итог 5 A4→A2, 14 пт', round(14 * 2), 28)
print('ошибок:', errors)
