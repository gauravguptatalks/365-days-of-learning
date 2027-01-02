"""Lists.

Slicing and sorting, and two traps that catch almost everyone once.
"""

# --- How does slicing work? ---
# [start:stop:step] takes items from start up to stop, but not stop itself.

word = "PYTHON"
print(word[0:2])  # PY
print(word[-3:])  # HON
print(word[::2])  # PTO
print(word[::-1])  # NOHTYP

# Trap: word[50] is an error, but a slice out of range is just empty.
print(repr(word[50:60]))  # ''


# --- Why does [[0] * 3] * 3 behave strangely? ---
# It makes one row and repeats it, so all three rows are the same list.

seats = [[0] * 3] * 3
seats[0][0] = 1
print(seats)  # [[1, 0, 0], [1, 0, 0], [1, 0, 0]]

# The fix: make a new row each time.
seats = [[0] * 3 for _ in range(3)]
seats[0][0] = 1
print(seats)  # [[1, 0, 0], [0, 0, 0], [0, 0, 0]]


# --- Why should you not change a list while looping over it? ---
# After a remove, the other items move left and the loop skips one.

numbers = [2, 4, 6, 7]
for number in numbers:
    if number % 2 == 0:
        numbers.remove(number)
print(numbers)  # [4, 7]

# The fix: build a new list.
numbers = [2, 4, 6, 7]
odd_numbers = [number for number in numbers if number % 2 != 0]
print(odd_numbers)  # [7]


# --- sort() vs sorted() ---
# sorted() returns a new list.
# sort() changes the list itself and returns None.

scores = [45, 90, 60]
print(sorted(scores))  # [45, 60, 90]
print(scores)  # [45, 90, 60]
print(scores.sort())  # None
print(scores)  # [45, 60, 90]

# Sort by two things: highest score first, then name from A to Z.
players = [("Rohan", 45), ("Asha", 90), ("Dev", 45)]
ranking = sorted(players, key=lambda player: (-player[1], player[0]))
print(ranking)  # [('Asha', 90), ('Dev', 45), ('Rohan', 45)]

# Sorting is stable: Rohan and Dev are equal, so they keep their old order.
by_score = sorted(players, key=lambda player: player[1])
print(by_score)  # [('Rohan', 45), ('Dev', 45), ('Asha', 90)]
