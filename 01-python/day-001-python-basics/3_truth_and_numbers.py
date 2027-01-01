"""Truth and numbers.

Small rules that cause real bugs: empty values, rounding, floats and money.
"""

import math
from decimal import ROUND_HALF_UP, Decimal


# --- Which values are falsy? ---
# False, None, zero, and anything empty. Almost everything else is truthy.

print(any([0, 0.0, "", [], {}, None]))  # False
print(all(["0", " ", [0]]))  # True

# Trap: 0 can be a real value, so check for None instead.
discount = 0
print(bool(discount))  # False
print(discount is not None)  # True


# --- What do /, //, % and round() really do? ---

print(7 / 2)  # 3.5
print(7 // 2)  # 3
print(7 % 2)  # 1

# // goes down, int() goes toward zero.
print(-7 // 2)  # -4
print(int(-3.5))  # -3

# round() sends an exact half to the nearest even number.
print(round(2.5))  # 2
print(round(3.5))  # 4

# divmod() gives // and % together: 130 minutes is 2 hours 10 minutes.
print(divmod(130, 60))  # (2, 10)


# --- Why is 0.1 + 0.2 not equal to 0.3? ---
# Computers store floats in binary, and 0.1 has no exact binary form.

print(0.1 + 0.2)  # 0.30000000000000004
print(0.1 + 0.2 == 0.3)  # False
print(math.isclose(0.1 + 0.2, 0.3))  # True


# --- How would you store money? ---
# Use Decimal, and always make it from a string.

print(Decimal("0.10") + Decimal("0.20"))  # 0.30

# Trap: made from a float, it keeps the float's error.
print(Decimal(0.1) == Decimal("0.1"))  # False

# Choose the rounding rule yourself. Here, half goes up.
bill = Decimal("99.995")
print(bill.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))  # 100.00
