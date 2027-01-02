"""Choose the right one.

List, tuple, set or dict? The choice changes how fast your code runs.
"""

import sys
from timeit import timeit


# --- List, tuple, set or dict: how do you choose? ---

marks = [71, 85, 71]  # list: keeps order, allows repeats
home = (18.52, 73.85)  # tuple: a fixed record
tags = {"python", "sql", "python"}  # set: only unique items
stock = {"pen": 40, "book": 12}  # dict: look up by key

print(marks.count(71))  # 2
print(home[0])  # 18.52
print(len(tags))  # 2
print(stock["pen"])  # 40

# Trap: {} is an empty dict, and a tuple with one item needs a comma.
print(type({}).__name__)  # dict
print(type(set()).__name__)  # set
print(type((5,)).__name__)  # tuple


# --- How does a list grow? ---
# When a list is full, Python makes a bigger block with some spare room.
# So most appends are fast, because they only fill the spare room.

numbers = []
last_size = sys.getsizeof(numbers)
grew_at = []

for number in range(20):
    numbers.append(number)
    size = sys.getsizeof(numbers)
    if size != last_size:
        grew_at.append(len(numbers))
        last_size = size

# 20 appends, but the list grew only 4 times.
# The exact points can change between Python versions.
print(grew_at)  # [1, 5, 9, 17]


# --- How fast is "is it there?" ---
# list: checks the items one by one, O(n)
# set:  jumps straight to the item, O(1) on average

big_list = list(range(100_000))
big_set = set(big_list)

list_time = timeit(lambda: 99_999 in big_list, number=100)
set_time = timeit(lambda: 99_999 in big_set, number=100)
print(set_time < list_time)  # True
