# Day 002: Data structures

List, tuple, set or dict: how do you choose? **Ask what you need to do with the data.**

```mermaid
flowchart LR
    A{Look up by a key?} -- yes --> B[dict]
    A -- no --> C{Only unique items?}
    C -- yes --> D[set]
    C -- no --> E{Fixed, never changes?}
    E -- yes --> F[tuple]
    E -- no --> G[list]
```

## Code

| File | What you will learn |
| --- | --- |
| [1_choose_the_right_one.py](1_choose_the_right_one.py) | List, tuple, set or dict, how a list grows, Big-O |
| [2_lists.py](2_lists.py) | Slicing, the shared row trap, changing a list in a loop, sorting |
| [3_dicts_and_sets.py](3_dicts_and_sets.py) | Hashing, `__eq__` and `__hash__`, live views, default values |
| [4_handy_tools.py](4_handy_tools.py) | Comprehensions, `collections`, `heapq`, `bisect`, `groupby` |

Run any file like this:

```bash
python 1_choose_the_right_one.py
```

## Remember these five

1. Searching a list checks items one by one. A set or dict jumps straight to the item.
2. `[[0] * 3] * 3` is one row with three names, not three rows.
3. Never add or remove items in a list, dict or set while looping over it.
4. `sort()` changes the list and returns `None`. `sorted()` returns a new list.
5. Objects that are equal must have the same hash.

## Guess the output

**1.**

```python
d = {1: "a", True: "b", 1.0: "c"}
print(d)
```

<details>
<summary>Answer</summary>

`{1: 'c'}`. All three keys are equal and have the same hash, so there is one entry. The first key stays and the last value wins.

</details>

**2.**

```python
x = [3, 1, 2]
y = x.sort()
print(x, y)
```

<details>
<summary>Answer</summary>

`[1, 2, 3] None`. `sort()` changes the list in place and returns `None`.

</details>

**3.**

```python
nums = [1, 2, 3, 4]
nums[1:3] = [9]
print(nums, nums[10:])
```

<details>
<summary>Answer</summary>

`[1, 9, 4] []`. Assigning to a slice replaces that whole part, even with a different length. A slice out of range is just empty.

</details>
