#!/usr/bin/env python3
"""Проверка всех ответов в разборе «ОГЭ №1–5. Тарифы» (make_oge_tarify.py).

Данные сюжета берутся отсюда и в генератор.
"""
import math

MON = ['январь', 'февраль', 'март', 'апрель', 'май', 'июнь', 'июль', 'август', 'сентябрь', 'октябрь', 'ноябрь', 'декабрь']

# ---------------------------------------------------------------- основной сюжет
MIN = [250, 325, 300, 200, 375, 275, 350, 150, 325, 225, 400, 300]
GB = [2.5, 1.5, 3.25, 2, 2.75, 3.5, 4, 3, 2.25, 3.75, 1.75, 1.25]
TAR = dict(fee=380, mins=300, gb=3, sms=150, p_min=3, p_pack=90, pack=0.5, p_sms=2)
SMS_YEAR = 130
NEW = dict(fee=450, mins=400, gb=4, sms=150, p_min=4, p_pack=120, pack=0.5, p_sms=2)

# ---------------------------------------------------------------- полный набор
MIN_F = [275, 350, 225, 300, 175, 325, 250, 375, 200, 300, 350, 225]
GB_F = [3, 2.5, 3.5, 1.5, 2.75, 3.25, 2, 1, 3.75, 2.25, 4, 1.75]
TAR_F = dict(fee=350, mins=300, gb=3, sms=100, p_min=3, p_pack=100, pack=0.5, p_sms=2)

HOME = [('«0»', 0, 0, 1.5), ('«500»', 450, 500, 1.2), ('«1000»', 800, 1000, 0.6)]   # абонплата, включено Мб, руб./Мб сверх
SALON = [('А', 20000, 20, 12, 1400), ('Б', 19500, 30, 6, 2400), ('В', 21000, 10, 12, 1650)]
BANK = [('А', '4000 руб.', 4000, 12, 1450), ('Б', '25% от стоимости', 5000, 10, 1600), ('В', '40% от стоимости', 8000, 6, 2100)]
PHONE, HAVE = 20000, 6000


def packs(over, pack=0.5):
    return math.ceil(over / pack - 1e-9) if over > 0 else 0


def month_cost(m, gb, t):
    return t['fee'] + max(0, m - t['mins']) * t['p_min'] + packs(gb - t['gb'], t['pack']) * t['p_pack']


def months_of(series, vals):
    return ''.join(str(series.index(v) + 1) for v in vals)


def trend(mins, gbs, a):
    """характеристика периода a → a+1 (месяцы с 1): 1 мин↑ ГБ↓, 2 ГБ↑ мин↓, 3 оба↑, 4 оба↓"""
    dm = mins[a] - mins[a - 1]
    dg = gbs[a] - gbs[a - 1]
    assert dm != 0 and dg != 0, a
    return {(1, -1): 1, (-1, 1): 2, (1, 1): 3, (-1, -1): 4}[(1 if dm > 0 else -1, 1 if dg > 0 else -1)]


def pct(a, b):
    return round((b - a) / a * 100, 6)


def home(traffic):
    return min(fee + max(0, traffic - inc) * p for _, fee, inc, p in HOME)


ERR = []


def eq(name, got, want):
    ok = abs(got - want) < 1e-6 if isinstance(want, (int, float)) else got == want
    print(('OK  ' if ok else 'ERR ') + f'{name}: {got} (ожидалось {want})')
    if not ok:
        ERR.append(name)


assert len(set(GB)) == 12 and len(set(GB_F)) == 12

# тип 1
eq('т1 пример ГБ 1,5 4 2,25 3,75', months_of(GB, [1.5, 4, 2.25, 3.75]), '27910')
eq('т1.1 ГБ 3 1,25 2 3,5', months_of(GB, [3, 1.25, 2, 3.5]), '81246')
eq('т1.2 мин 150 375 225 400', months_of(MIN, [150, 375, 225, 400]), '851011')
# тип 2
eq('т2 пример фев–мар, мар–апр, июн–июл, авг–сен', ''.join(str(trend(MIN, GB, a)) for a in (2, 3, 6, 8)), '2431')
eq('т2.1 янв–фев, апр–май, сен–окт, ноя–дек', ''.join(str(trend(MIN, GB, a)) for a in (1, 4, 9, 11)), '1324')
# тип 3
eq('т3 пример наиб. минут', max(MIN), 400)
eq('т3.1 наим. минут', min(MIN), 150)
eq('т3.2 наиб. ГБ', max(GB), 4)
eq('т3.3 наим. ГБ', min(GB), 1.25)
# тип 4
eq('т4 пример июль', month_cost(350, 4, TAR), 710)
eq('т4.1 октябрь', month_cost(MIN[9], GB[9], TAR), 560)
eq('т4.2 ноябрь', month_cost(MIN[10], GB[10], TAR), 680)
eq('т4.3 март', month_cost(MIN[2], GB[2], TAR), 470)
eq('т4.4 август', month_cost(MIN[7], GB[7], TAR), 380)
# тип 5
over_m = [m > TAR['mins'] for m in MIN]
over_g = [g > TAR['gb'] for g in GB]
eq('т5 пример превысил минуты', sum(over_m), 5)
eq('т5.1 не превышал минуты', 12 - sum(over_m), 7)
eq('т5.2 превысил интернет', sum(over_g), 4)
eq('т5.3 превысил и то, и другое', sum(a and b for a, b in zip(over_m, over_g)), 1)
eq('т5.4 ровно абонплата', sum(not a and not b for a, b in zip(over_m, over_g)), 4)
# тип 6
eq('т6 пример минуты янв→фев', pct(MIN[0], MIN[1]), 30)
eq('т6.1 ГБ янв→фев', pct(GB[0], GB[1]), -40)
eq('т6.2 ГБ апр→май', pct(GB[3], GB[4]), 37.5)
eq('т6.3 минуты ноя→дек', pct(MIN[10], MIN[11]), -25)
# тип 7
eq('т7 пример +15%', TAR['fee'] * 1.15, 437)
eq('т7.1 +20%', TAR['fee'] * 1.2, 456)
eq('т7.2 −5%', TAR['fee'] * 0.95, 361)
# тип 8
eq('т8 пример выросла на 25%', TAR['fee'] / 1.25, 304)
eq('т8.1 снизилась на 5%', TAR['fee'] / 0.95, 400)
eq('т8.2 выросла на 52%', TAR['fee'] / 1.52, 250)
# тип 9
eq('т9 пример стала 456', pct(380, 456), 20)
eq('т9.1 стала 494', pct(380, 494), 30)
eq('т9.2 в 2018 было 304', pct(304, 380), 25)
# тип 10
cur = sum(month_cost(m, g, TAR) for m, g in zip(MIN, GB))
new = sum(month_cost(m, g, NEW) for m, g in zip(MIN, GB))
print('   год на «Стандартном»:', cur, ' на новом:', new)
eq('т10 год на «Стандартном»', cur, 5925)
eq('т10 год на новом', new, 5400)
eq('т10 пример: выбранная абонплата', NEW['fee'] if new < cur else TAR['fee'], 450)
NEW2 = dict(NEW, fee=500)
new2 = sum(month_cost(m, g, NEW2) for m, g in zip(MIN, GB))
eq('т10.1 новый за 500 руб.: год', new2, 6000)
eq('т10.1 новый за 500 руб.', NEW2['fee'] if new2 < cur else TAR['fee'], 380)
# тип 11
eq('т11 пример 700 Мб', home(700), 690)
eq('т11.1 950 Мб', home(950), 800)
eq('т11.2 1200 Мб', home(1200), 920)
# тип 12
sal = {n: p * pc / 100 + k * pay for n, p, pc, k, pay in SALON}
print('   салоны:', sal)
eq('т12 пример салоны', min(sal.values()), 20250)
bank = {n: first + k * pay for n, _, first, k, pay in BANK}
ok = {n: v for n, v in bank.items() if dict((b[0], b[2]) for b in BANK)[n] <= HAVE}
print('   банки:', bank, 'доступны:', ok)
eq('т12.1 банки с ограничением', min(ok.values()), 21000)
eq('т12.1 ловушка: самый дешёвый без ограничения', min(bank.values()), 20600)

# полный набор
eq('набор 1: ГБ 2,5 1 4 1,75', months_of(GB_F, [2.5, 1, 4, 1.75]), '281112')
eq('набор 2: ноябрь', month_cost(MIN_F[10], GB_F[10], TAR_F), 700)
eq('набор 3: превысил минуты', sum(m > TAR_F['mins'] for m in MIN_F), 4)
eq('набор 4: ГБ июль→август', pct(GB_F[6], GB_F[7]), -50)
eq('набор 5: интернет 800 Мб', home(800), 800)

print('\nошибок:', len(ERR))
