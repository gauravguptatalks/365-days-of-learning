"""Names and copies.

One idea explains this whole file:
a variable is a name tag on an object, not a box that holds it.
"""

import copy


# --- What really happens when you write b = a? ---
# Nothing is copied. The same list now has two names.

a = ["tea"]
b = a
b.append("coffee")  # changes the list, so both names see it
print(a)  # ['tea', 'coffee']

a = ["juice"]  # moves only the name 'a' to a new list
print(b)  # ['tea', 'coffee']


# --- Mutable or immutable? ---
# Mutable objects can change:  list, dict, set
# Immutable objects cannot:    int, float, bool, str, bytes, tuple, frozenset

city = "Pune"
old_city = city
city += " West"  # makes a new string, the old one stays the same
print(old_city)  # Pune

# A tuple cannot change, but a list inside it still can.
order = ("order-7", [])
order[1].append("samosa")
print(order)  # ('order-7', ['samosa'])


# --- is vs == ---
# == asks: do they have the same value?
# is asks: are they the same object?

x = [1, 2]
y = [1, 2]
print(x == y)  # True
print(x is y)  # False

# Use 'is' for None.
result = None
print(result is None)  # True


# --- What happens when you pass a list to a function? ---
# The function gets its own name for the same object.


def add_guest(guests):
    guests.append("Meera")  # changes the shared list
    guests = ["nobody"]  # moves only the local name


party = ["Arjun"]
add_guest(party)
print(party)  # ['Arjun', 'Meera']


# --- Shallow copy vs deep copy ---
# Shallow: a new outer dict, but the inner list is shared.
# Deep:    everything is copied, nothing is shared.

menu = {"tea": ["ginger", "lemon"]}
shallow = copy.copy(menu)
deep = copy.deepcopy(menu)

shallow["tea"].append("masala")
print(menu)  # {'tea': ['ginger', 'lemon', 'masala']}
print(deep)  # {'tea': ['ginger', 'lemon']}
