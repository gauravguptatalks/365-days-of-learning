"""Dicts and sets.

Both use a hash: a number that tells Python where to look.
So Python jumps to the item instead of searching for it.
"""

from collections import defaultdict


# --- What can be a dict key? ---
# A key needs a hash that never changes, so a tuple works and a list does not.

price = {("tea", "small"): 10, ("tea", "large"): 20}
print(price["tea", "large"])  # 20

try:
    price[["tea", "small"]] = 15
except TypeError:
    print("A list cannot be a key")  # A list cannot be a key


# --- What is the rule between __eq__ and __hash__? ---
# Equal objects must have the same hash.
# So build both from the same fields, and do not change those fields later.


class Seat:
    def __init__(self, row, number):
        self.row = row
        self.number = number

    def __eq__(self, other):
        if not isinstance(other, Seat):
            return NotImplemented
        return (self.row, self.number) == (other.row, other.number)

    def __hash__(self):
        return hash((self.row, self.number))


booked = {Seat("A", 1), Seat("A", 1), Seat("B", 2)}
print(len(booked))  # 2


# --- Is dict.keys() a list? ---
# No, it is a live view. It shows changes made later.

marks = {"asha": 80}
names = marks.keys()
marks["ravi"] = 65
print(names)  # dict_keys(['asha', 'ravi'])

# Use & to find the keys that two dicts share.
new_marks = {"ravi": 70, "zoya": 90}
print(marks.keys() & new_marks.keys())  # {'ravi'}


# --- get() vs setdefault() vs defaultdict ---

cart = {}

# get() gives a default and does not change the dict.
print(cart.get("tea", 0))  # 0
print(cart)  # {}

# setdefault() gives a default and also saves it.
print(cart.setdefault("tea", 0))  # 0
print(cart)  # {'tea': 0}

# defaultdict makes the missing value for you. It is great for grouping.
by_letter = defaultdict(list)
for name in ["Asha", "Arjun", "Ravi"]:
    by_letter[name[0]].append(name)
print(dict(by_letter))  # {'A': ['Asha', 'Arjun'], 'R': ['Ravi']}

# Trap: just reading a missing key adds it.
by_letter["Z"]
print("Z" in by_letter)  # True


# --- How do you remove items while looping over a dict? ---
# Changing its size inside the loop is an error, so loop over a copy.

stock = {"pen": 0, "book": 5}
for item in list(stock):
    if stock[item] == 0:
        del stock[item]
print(stock)  # {'book': 5}
