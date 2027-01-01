# Day 001: Python basics

Is Python compiled or interpreted? **Both.**
Python first compiles your code into bytecode, then the interpreter runs that bytecode.

```mermaid
flowchart LR
    A[Your code] --> B[Tokens] --> C[Syntax tree] --> D[Bytecode] --> E[Interpreter] --> F[Output]
```

## Code

| File | What you will learn |
| --- | --- |
| [1_how_python_runs.py](1_how_python_runs.py) | See every step between your code and its output |
| [2_names_and_copies.py](2_names_and_copies.py) | Names, mutable types, `is` vs `==`, function arguments, copies |
| [3_truth_and_numbers.py](3_truth_and_numbers.py) | Falsy values, division, rounding, floats, money |
| [4_text_and_time.py](4_text_and_time.py) | Joining, cleaning and formatting text, bytes, timezones |

Run any file like this:

```bash
python 1_how_python_runs.py
```

## Remember these five

1. A variable is a name tag on an object, not a box that holds it.
2. Use `==` to compare values. Use `is` only for `None` and other single objects.
3. A shallow copy still shares the inner objects.
4. Never store money as a float.
5. Never build SQL with an f-string.

## Guess the output

**1.**

```python
a = [1, 2]
b = a
b += [3]
print(a is b, len(a))
```

<details>
<summary>Answer</summary>

`True 3`. For a list, `+=` changes the same object, and both names still point to it.

</details>

**2.**

```python
print(bool("False"), int(-7.9), -7 // 2)
```

<details>
<summary>Answer</summary>

`True -7 -4`. `"False"` is a non-empty string, so it is truthy. `int()` cuts toward zero, `//` goes down.

</details>

**3.**

```python
t = ([1], 2)
u = t + (3,)
u[0].append(9)
print(t)
```

<details>
<summary>Answer</summary>

`([1, 9], 2)`. `u` is a new tuple, but it holds the same inner list.

</details>
