from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction

PAISA = Decimal("0.01")


def to_money(value):
    return Decimal(value).quantize(PAISA, rounding=ROUND_HALF_UP)


def add_tip(bill, tip_percent):
    tip = Decimal(tip_percent) / 100
    return to_money(bill * (1 + tip))