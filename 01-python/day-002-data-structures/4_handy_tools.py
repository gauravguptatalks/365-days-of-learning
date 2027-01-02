"""Handy tools.

Python already has these. Knowing them saves you a lot of code.
"""

import bisect
import heapq
from collections import ChainMap, Counter, deque, namedtuple
from itertools import accumulate, chain, combinations, groupby


# --- When should you use a comprehension? ---
# Use it to build something in one clear line. Otherwise write a normal loop.

prices = {"tea": 10, "dosa": 60, "thali": 150}

# A filter goes after the loop.
cheap = [item for item, price in prices.items() if price < 100]
print(cheap)  # ['tea', 'dosa']

# An if-else that picks a value goes before the loop.
labels = ["ok" if price < 100 else "costly" for price in prices.values()]
print(labels)  # ['ok', 'ok', 'costly']


# --- Which collections tools should you know? ---

# Counter counts things.
votes = Counter(["tea", "coffee", "tea", "juice", "tea", "coffee"])
print(votes.most_common(2))  # [('tea', 3), ('coffee', 2)]

# deque is fast at both ends. With maxlen, old items fall off.
last_three = deque(maxlen=3)
for page in ["home", "cart", "pay", "done"]:
    last_three.append(page)
print(list(last_three))  # ['cart', 'pay', 'done']

# namedtuple is a small record with named fields.
Point = namedtuple("Point", ["x", "y"])
print(Point(3, 4).x)  # 3

# ChainMap looks in the first dict, then in the next one.
user = {"theme": "dark"}
default = {"theme": "light", "size": 12}
settings = ChainMap(user, default)
print(settings["theme"])  # dark
print(settings["size"])  # 12


# --- When would you use heapq or bisect? ---

# heapq: when you keep needing the smallest item.
tasks = [(3, "sweep"), (1, "fix server"), (2, "reply")]
heapq.heapify(tasks)
print(heapq.heappop(tasks))  # (1, 'fix server')
print(heapq.nlargest(2, [40, 95, 60, 88]))  # [95, 88]

# bisect: when the list is already sorted and you need a position.
grades = [40, 60, 75, 90]
print(bisect.bisect_right(grades, 75))  # 3


# --- Why can groupby return the same key twice? ---
# It groups only neighbours. Sort first if you want all equal items together.

days = ["sun", "sun", "rain", "sun"]

streaks = [(day, len(list(group))) for day, group in groupby(days)]
print(streaks)  # [('sun', 2), ('rain', 1), ('sun', 1)]

totals = [(day, len(list(group))) for day, group in groupby(sorted(days))]
print(totals)  # [('rain', 1), ('sun', 3)]


# --- More from itertools ---

print(list(chain([1, 2], [3])))  # [1, 2, 3]
print(list(accumulate([10, 20, 30])))  # [10, 30, 60]
print(list(combinations("ABC", 2)))  # [('A', 'B'), ('A', 'C'), ('B', 'C')]
