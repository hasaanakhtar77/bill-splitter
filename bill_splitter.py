from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction

PAISA = Decimal("0.01")


def to_money(value):
    return Decimal(value).quantize(PAISA, rounding=ROUND_HALF_UP)


def add_tip(bill, tip_percent):
    tip = Decimal(tip_percent) / 100
    return to_money(bill * (1 + tip))


def split_equally(total, people):
    paisa = int(total * 100)
    each, leftover = divmod(paisa, people)
    shares = []
    for i in range(people):
        extra = 1 if i < leftover else 0
        shares.append(Decimal(each + extra) / 100)
    return shares