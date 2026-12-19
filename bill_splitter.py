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


def split_by_fractions(total, fractions):
    parts = [Fraction(f) for f in fractions]
    if sum(parts) != 1:
        raise ValueError("Parts must add up to 1")
    shares = [to_money(total * p.numerator / p.denominator) for p in parts]
    shares[-1] += total - sum(shares)
    return shares


print("0.1 + 0.2 =", 0.1 + 0.2)
print("0.1 + 0.2 == 0.3 ?", 0.1 + 0.2 == 0.3)
print()

bill = Decimal(input("Bill amount (Rs): "))
tip_percent = input("Tip percent: ")
people = int(input("How many friends? "))

total = add_tip(bill, tip_percent)
print(f"Total with tip: Rs {total:.2f}")

shares = split_equally(total, people)
for i, share in enumerate(shares, start=1):
    print(f"  Friend {i} pays Rs {share:.2f}")
print(f"Check: shares add up to Rs {sum(shares):.2f}")

print()
example = ["1/2", "1/3", "1/6"]
print(f"Uneven split example ({', '.join(example)}):")
for label, share in zip(example, split_by_fractions(total, example)):
    print(f"  {label} -> Rs {share:.2f}")