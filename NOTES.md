# Python Handbook: From Fundamentals to Applied Data Science

A practical, reference-style guide to Python—from basic syntax and memory behavior to object-oriented design, concurrency, and the NumPy/pandas/scikit-learn workflow used in this repository.

---

## Table of Contents

1. [Variables, Types, and How Python Thinks About Objects](#1-variables-types-and-how-python-thinks-about-objects)
2. [Operators and Expressions](#2-operators-and-expressions)
3. [Strings and Formatting](#3-strings-and-formatting)
4. [Core Data Structures](#4-core-data-structures)
5. [Control Flow and Loops](#5-control-flow-and-loops)
6. [Comprehensions and Generator Expressions](#6-comprehensions-and-generator-expressions)
7. [Functions, Scope, and Closures](#7-functions-scope-and-closures)
8. [Modules, Packages, and Virtual Environments](#8-modules-packages-and-virtual-environments)
9. [Exceptions and Context Managers](#9-exceptions-and-context-managers)
10. [Files, Paths, and Data Formats](#10-files-paths-and-data-formats)
11. [Object-Oriented Programming](#11-object-oriented-programming)
12. [Iterators, Generators, and Decorators](#12-iterators-generators-and-decorators)
13. [Type Hints](#13-type-hints)
14. [Concurrency: Threading, Multiprocessing, and Asyncio](#14-concurrency-threading-multiprocessing-and-asyncio)
15. [Testing and Debugging](#15-testing-and-debugging)
16. [NumPy, pandas, Matplotlib, and scikit-learn](#16-numpy-pandas-matplotlib-and-scikit-learn)

---

## 1. Variables, Types, and How Python Thinks About Objects

Python variables are names bound to objects in memory, not fixed boxes holding raw bytes. Assigning `x = 10` creates an integer object `10` and attaches the name `x` to it. Reassigning `x = "hello"` moves the name `x` to a string object without touching `10`.

```python
name = "Rahim"      # str
age = 22            # int (arbitrary precision)
cgpa = 3.75         # float (64-bit IEEE 754)
enrolled = True     # bool (subclass of int: True == 1, False == 0)
nothing = None      # NoneType (singleton representing absence of value)
```

### Mutability vs. Immutability

- **Immutable types:** `int`, `float`, `bool`, `str`, `tuple`, `frozenset`, `bytes`. Once created, their value cannot change in place; operations produce new objects.
- **Mutable types:** `list`, `dict`, `set`, `bytearray`, and most custom class instances. Operations can modify them in place.

This distinction explains a common bug:

```python
a = [1, 2, 3]
b = a          # b points to the exact same list object
b.append(4)
print(a)       # [1, 2, 3, 4]

c = a.copy()   # shallow copy: new list object
c.append(5)
print(a)       # [1, 2, 3, 4]
```

If a list contains nested mutable objects (like a list of lists), `copy()` only copies the outer list. Use `copy.deepcopy()` when nested structures must be independent.

### `==` vs. `is`

- `==` checks **value equality** (do two objects have equal contents?).
- `is` checks **identity** (are both names pointing to the exact same object in memory?).

Always use `is` for `None` (`if value is None:`), and `==` for numbers, strings, and collections. Never compare strings or integers with `is`; small integer caching (`-5` to `256` in CPython) can make `is` look like it works in small tests and fail on larger values.

### Truthiness

Every object evaluates to `True` or `False` in a boolean context. Values considered `False`:
- `False`, `None`
- Numeric zero: `0`, `0.0`, `0j`
- Empty collections: `""`, `[]`, `()`, `{}`, `set()`

Everything else is truthy by default.

```python
items = []
if not items:
    print("No items to process")
```

### Type Conversion

```python
int("42")       # 42
float("3.14")   # 3.14
str(100)        # "100"
list("abc")     # ['a', 'b', 'c']
set([1, 1, 2])  # {1, 2}
```

Floating-point numbers cannot represent every base-10 fraction exactly (`0.1 + 0.2 == 0.30000000000000004`). For financial calculations where exact decimal arithmetic matters, use `decimal.Decimal` instead of `float`.

---

## 2. Operators and Expressions

### Arithmetic

| Operator | Meaning | Example | Result |
| --- | --- | --- | --- |
| `+`, `-`, `*` | Add, subtract, multiply | `15 + 4` | `19` |
| `/` | True division (always `float`) | `15 / 4` | `3.75` |
| `//` | Floor division (rounds toward $-\infty$) | `15 // 4`, `-15 // 4` | `3`, `-4` |
| `%` | Remainder (sign matches divisor) | `15 % 4`, `-15 % 4` | `3`, `1` |
| `**` | Exponentiation (right-associative) | `2 ** 3 ** 2` | `512` |

Note how `//` behaves with negative numbers: `-7 // 2` is `-4`, not `-3`, because Python floors toward negative infinity rather than truncating toward zero.

### Chained Comparisons and Boolean Short-Circuiting

Python lets you chain comparisons naturally:

```python
marks = 75
if 60 <= marks < 80:
    grade = "B"
```

Boolean operators `and` and `or` short-circuit and return the deciding operand, not necessarily a `bool`:

```python
username = input_name or "Guest"   # falls back to "Guest" if input_name is empty
```

### Walrus Operator (`:=`)

Introduced in Python 3.8, `:=` assigns a value inside an expression. It is most useful in `while` loops or `if` guards to avoid computing a value twice:

```python
while (line := file.readline().strip()):
    process(line)
```

---

## 3. Strings and Formatting

Strings are immutable sequences of Unicode characters.

### Indexing and Slicing

```python
s = "Python"
s[0]      # 'P'
s[-1]     # 'n'
s[1:4]    # 'yth' (start inclusive, stop exclusive)
s[::-1]   # 'nohtyP' (step -1 reverses)
```

Slicing never raises `IndexError` when bounds exceed length (`"abc"[1:100]` returns `"bc"`), whereas direct indexing does.

### Useful String Methods

```python
text = "  Data Science, Python  "
text.strip()                   # "Data Science, Python"
text.lower()                   # "  data science, python  "
text.replace("Python", "ML")   # "  Data Science, ML  "
"a,b,c".split(",")             # ['a', 'b', 'c']
"-".join(["2026", "12", "01"]) # "2026-12-01"
```

When building a string from many pieces inside a loop, append parts to a list and call `"".join(parts)` at the end instead of repeated `+=` concatenation.

### f-Strings

f-strings are the clearest and fastest way to format values:

```python
mse = 0.752389
name = "Model A"
print(f"{name}: MSE = {mse:.4f}")   # Model A: MSE = 0.7524
print(f"{mse = :.2f}")              # mse = 0.75 (debugging syntax, Python 3.8+)
```

---

## 4. Core Data Structures

Choosing the right container makes code simpler and faster.

| Type | Ordered | Mutable | Duplicates | Lookup Speed | Typical Use |
| --- | --- | --- | --- | --- | --- |
| `list` | Yes | Yes | Yes | $O(n)$ scan, $O(1)$ index | Sequence of items that changes |
| `tuple` | Yes | No | Yes | $O(n)$ scan, $O(1)$ index | Fixed record, function return pair |
| `set` | No | Yes | No | $O(1)$ average | Membership testing, deduplication |
| `dict` | Insertion-ordered | Yes | Keys unique | $O(1)$ average | Key-to-value mapping |

### Lists

```python
marks = [75, 80, 90, 85]
marks.append(95)        # adds to end: O(1) amortized
marks.insert(0, 70)     # shifts elements right: O(n)
last = marks.pop()      # removes and returns last item
marks.sort(reverse=True) # sorts in place; sorted(marks) returns a new list
```

### Tuples and Unpacking

Tuples protect data from accidental mutation and support clean unpacking:

```python
point = (10, 20)
x, y = point

first, *middle, last = [1, 2, 3, 4, 5]
# first = 1, middle = [2, 3, 4], last = 5
```

A single-element tuple requires a trailing comma: `(42,)` is a tuple; `(42)` is just `42`.

### Dictionaries

```python
student = {"name": "Rahim", "cgpa": 3.75}
age = student.get("age", 0)        # avoids KeyError if missing
student.setdefault("courses", []).append("ML")

for key, value in student.items():
    print(f"{key}: {value}")
```

For counting items or grouping values, `collections.Counter` and `collections.defaultdict` remove boilerplate `if key in d` checks.

### Sets

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
a | b   # union: {1, 2, 3, 4, 5, 6}
a & b   # intersection: {3, 4}
a - b   # difference: {1, 2}
a ^ b   # symmetric difference: {1, 2, 5, 6}
```

Use `{}` for an empty dictionary and `set()` for an empty set.

---

## 5. Control Flow and Loops

### Conditionals

```python
if marks >= 80:
    grade = "A"
elif marks >= 60:
    grade = "B"
elif marks >= 40:
    grade = "C"
else:
    grade = "F"
```

### `for` Loops, `enumerate`, and `zip`

Avoid indexing with `range(len(seq))` when you only need items or item+index pairs:

```python
names = ["Rahim", "Karim", "Nila"]
scores = [85, 78, 92]

for idx, name in enumerate(names, start=1):
    print(idx, name)

for name, score in zip(names, scores):
    print(f"{name}: {score}")
```

In Python 3.10+, pass `zip(names, scores, strict=True)` to catch mismatched lengths instead of silently truncating to the shorter sequence.

### Loop `else`

A `for` or `while` loop can have an `else:` block that runs **only if the loop finished normally without hitting `break`**:

```python
for n in numbers:
    if n < 0:
        print("Found negative number:", n)
        break
else:
    print("All numbers are non-negative")
```

### Structural Pattern Matching (`match` / `case`, Python 3.10+)

Useful when dispatching on shape or structure rather than simple equality:

```python
match command.split():
    case ["quit"]:
        stop()
    case ["load", filename]:
        load_file(filename)
    case ["add", *items]:
        add_items(items)
    case _:
        print("Unknown command")
```

---

## 6. Comprehensions and Generator Expressions

Comprehensions express transformations concisely without manual `.append()` boilerplate:

```python
squares = [x ** 2 for x in range(1, 6)]
even_squares = [x ** 2 for x in range(10) if x % 2 == 0]
labels = {name: ("Pass" if mark >= 50 else "Fail") for name, mark in zip(names, scores)}
unique_lengths = {len(w) for w in words}
```

Keep comprehensions readable. Once a comprehension has more than two clauses or complex nested logic, a regular `for` loop is easier to maintain.

Replacing `[]` with `()` creates a **generator expression**, which computes items lazily one at a time instead of allocating the full list in memory:

```python
total = sum(x ** 2 for x in range(1_000_000))
```

---

## 7. Functions, Scope, and Closures

### Parameters and Arguments

```python
def mse(y_true, y_pred):
    total = sum((a - b) ** 2 for a, b in zip(y_true, y_pred))
    return total / len(y_true)
```

Python supports positional, keyword, default, variable positional (`*args`), and variable keyword (`**kwargs`) parameters:

```python
def log(message, *, level="INFO", **metadata):
    # Parameters after * must be passed by keyword
    print(f"[{level}] {message}", metadata)
```

### The Mutable Default Argument Trap

Default argument values are evaluated **once when `def` runs**, not on every call:

```python
# Bug: every call without `items` shares the same list
def add_item(x, items=[]):
    items.append(x)
    return items

# Fix: use None as a sentinel
def add_item(x, items=None):
    if items is None:
        items = []
    items.append(x)
    return items
```

### Scope (LEGB Rule)

Python resolves names in this order:
1. **L**ocal (inside the current function)
2. **E**nclosing (outer function scopes for nested functions)
3. **G**lobal (module level)
4. **B**uilt-in (`len`, `sum`, `print`, etc.)

Never shadow built-in names like `list`, `dict`, `sum`, or `id` with local variable names.

### Closures and First-Class Functions

Functions are objects: you can pass them as arguments, store them in dictionaries, or return them from other functions.

```python
def make_multiplier(factor):
    def multiply(value):
        return value * factor   # remembers `factor` from enclosing scope
    return multiply

double = make_multiplier(2)
double(7)   # 14
```

Use `lambda` only for short, single-expression callbacks such as `sorted(students, key=lambda s: s["marks"], reverse=True)`.

---

## 8. Modules, Packages, and Virtual Environments

Any `.py` file is a module; a directory containing modules (usually with `__init__.py`) is a package.

### The `__main__` Guard

Code at module top level runs whenever a file is imported. Wrap script execution inside:

```python
def main():
    ...

if __name__ == "__main__":
    main()
```

This allows other modules to import functions from the file without running its CLI or plotting logic as a side effect.

### Virtual Environments

Isolate project dependencies so library versions never clash across projects:

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

pip install numpy pandas matplotlib scikit-learn
pip freeze > requirements.txt
```

---

## 9. Exceptions and Context Managers

### Handling Errors Properly

Catch specific exceptions, not bare `except:` (which catches `KeyboardInterrupt` and `SystemExit`):

```python
try:
    value = int(raw_input)
except ValueError as err:
    print(f"Invalid integer: {err}")
else:
    # Runs only if no exception occurred in try
    print("Parsed:", value)
finally:
    # Always runs, even on return or exception
    cleanup()
```

Raise exceptions when preconditions fail rather than returning magic error codes like `-1`:

```python
def mean(values):
    if not values:
        raise ValueError("mean() requires at least one observation")
    return sum(values) / len(values)
```

### Context Managers (`with`)

Context managers guarantee resource cleanup (closing files, releasing locks, closing database connections) even if an exception occurs:

```python
with open("data.txt", "r", encoding="utf-8") as f:
    contents = f.read()
```

You can write custom context managers either as a class implementing `__enter__` / `__exit__`, or with `@contextlib.contextmanager`:

```python
from contextlib import contextmanager
import time

@contextmanager
def timer(label):
    start = time.perf_counter()
    try:
        yield
    finally:
        elapsed = time.perf_counter() - start
        print(f"{label}: {elapsed:.4f}s")
```

---

## 10. Files, Paths, and Data Formats

Prefer `pathlib.Path` over raw string concatenation (`os.path.join`) for cross-platform paths:

```python
from pathlib import Path
import json

base = Path("data")
config_path = base / "config.json"

if config_path.exists():
    config = json.loads(config_path.read_text(encoding="utf-8"))
```

Always pass `encoding="utf-8"` when reading or writing text files, especially on Windows where the system default encoding may not be UTF-8.

---

## 11. Object-Oriented Programming

Classes bundle state and behavior when plain functions and dicts stop scaling cleanly.

```python
class Student:
    passing_mark = 40   # class attribute shared across instances

    def __init__(self, name: str, marks: float):
        self.name = name     # instance attributes
        self.marks = marks

    def has_passed(self) -> bool:
        return self.marks >= self.passing_mark

    def __repr__(self) -> str:
        return f"Student(name={self.name!r}, marks={self.marks!r})"
```

### Key Patterns

- **Dunder (special) methods:** Implement `__repr__` for unambiguous debugging output, `__eq__` for value equality, and `__len__` / `__iter__` when an object represents a collection.
- **`@property`:** Expose computed attributes or add validation later without breaking callers who access `obj.attr`.
- **`@classmethod`:** Alternative constructors (e.g., `Student.from_dict(payload)`).
- **`@staticmethod`:** Helper functions grouped inside a class namespace that do not need `self` or `cls`.
- **Composition over inheritance:** Prefer holding a helper object as an attribute (`self.model = LinearRegression()`) rather than building deep inheritance hierarchies.

### Dataclasses (`@dataclass`)

For data-carrying classes, `@dataclass` eliminates `__init__`, `__repr__`, and `__eq__` boilerplate:

```python
from dataclasses import dataclass, field

@dataclass(frozen=True)
class Observation:
    study_hours: float
    marks: float
    tags: tuple[str, ...] = field(default_factory=tuple)
```

---

## 12. Iterators, Generators, and Decorators

### Iterators and Generators

An **iterable** implements `__iter__()` and returns an **iterator** implementing `__next__()`. Any function containing `yield` returns a generator (a lazy iterator) automatically:

```python
def read_chunks(seq, size):
    for i in range(0, len(seq), size):
        yield seq[i : i + size]
```

Generators pause state between yields, making it practical to process large streams or files line by line without loading everything into RAM. Look into `itertools` (`chain`, `islice`, `groupby`, `product`) before writing custom loop machinery.

### Decorators

A decorator wraps a function to add cross-cutting behavior (logging, timing, caching, access checks) without modifying the function body:

```python
from functools import wraps, lru_cache

def trace(fn):
    @wraps(fn)   # preserves fn.__name__ and fn.__doc__
    def wrapper(*args, **kwargs):
        print(f"Calling {fn.__name__}")
        return fn(*args, **kwargs)
    return wrapper

@trace
@lru_cache(maxsize=None)
def fib(n: int) -> int:
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
```

---

## 13. Type Hints

Type hints are optional at runtime but catch bugs early with tools like `mypy` or `pyright`, and improve editor autocomplete.

```python
from collections.abc import Sequence

def arithmetic_mean(observations: Sequence[float]) -> float:
    if not observations:
        raise ValueError("observations cannot be empty")
    return sum(observations) / len(observations)
```

Modern Python (3.10+) supports `int | None` instead of `Optional[int]`, and built-in generics like `list[str]` and `dict[str, float]` directly without importing `List` or `Dict` from `typing`. For structural duck typing, define a `typing.Protocol`.

---

## 14. Concurrency: Threading, Multiprocessing, and Asyncio

In standard CPython, the Global Interpreter Lock (GIL) allows only one thread to execute Python bytecode at a time. Picking the right concurrency tool depends on the bottleneck:

- **I/O-bound work (network requests, disk I/O, database queries):** Use `concurrent.futures.ThreadPoolExecutor` or `asyncio` (`async def` / `await`). Threads release the GIL while waiting on I/O, and `asyncio` handles thousands of concurrent connections on one thread.
- **CPU-bound work (heavy pure-Python loops, number crunching):** Use `concurrent.futures.ProcessPoolExecutor` (separate OS processes, separate GILs) or vectorized C-backed libraries like NumPy.

```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=4) as pool:
    results = list(pool.map(fetch_url, urls))
```

---

## 15. Testing and Debugging

### Testing with `pytest`

Write small, isolated tests that verify behavior and edge cases (empty inputs, negative values, boundary conditions):

```python
# test_stats.py
import pytest
from stats import mean

def test_mean_basic():
    assert mean([10, 20, 30]) == 20.0

def test_mean_empty_raises():
    with pytest.raises(ValueError):
        mean([])
```

Run tests with `pytest`.

### Debugging

- Use `breakpoint()` anywhere in code to drop into the interactive debugger (`pdb`) in Python 3.7+.
- Useful `pdb` commands: `n` (next line), `s` (step into), `c` (continue), `p expr` (print expression), `l` (list source).
- For production code, replace `print()` debugging with the standard `logging` module so log levels (`DEBUG`, `INFO`, `WARNING`, `ERROR`) can be toggled without editing code.

---

## 16. NumPy, pandas, Matplotlib, and scikit-learn

Part 2 and Part 3 of this repository apply Python to numerical computing, data tables, plotting, and linear regression. A few core concepts prevent most beginner errors.

### NumPy: Vectorization and Shapes

NumPy arrays (`ndarray`) store homogeneous numbers in contiguous memory and run arithmetic in C rather than Python loops:

```python
import numpy as np

a = np.array([2, 4, 6, 8])
b = np.array([1, 3, 5, 7])
a + b          # element-wise addition: array([3, 7, 11, 15])
a ** 2         # element-wise square: array([4, 16, 36, 64])
```

Pay close attention to **array shape**:
- `np.array([10, 20, 30])` has shape `(3,)` — a 1D vector (`ndim == 1`).
- `np.array([[10], [20], [30]])` has shape `(3, 1)` — a 2D column matrix (`ndim == 2`).

Watch `np.var()` and `np.std()` degrees of freedom: NumPy defaults to `ddof=0` (**population** variance/std), whereas `pandas` defaults to `ddof=1` (**sample** variance/std).

### pandas: DataFrames and Feature Extraction

Notice the difference between single-bracket and double-bracket column selection:

```python
df["Study_Hours"]     # returns a 1D Series -> .to_numpy() has shape (n,)
df[["Study_Hours"]]   # returns a 2D DataFrame -> .to_numpy() has shape (n, 1)
```

scikit-learn expects `X` (input features) to be **2D** `(n_samples, n_features)` and `y` (target values) to be **1D** `(n_samples,)`. Using `df[["Study_Hours"]]` or `.reshape(-1, 1)` gives `X` the required 2D shape.

### Matplotlib: Explicit Labeling

Always label axes, add a title, and pass matching dimensions when plotting regression lines:

```python
plt.scatter(x[:, 0], y, label="Actual Data")
plt.plot(x[:, 0], y_pred, label="Regression Line")
plt.xlabel("Study Hours")
plt.ylabel("Examination Marks")
plt.legend()
plt.grid(True)
plt.show()
```

### scikit-learn: Train/Test Split and Evaluation

Every estimator follows the same API: `model.fit(X_train, y_train)` learns parameters, and `model.predict(X_test)` generates predictions.

- **Never evaluate only on training data** when estimating real-world accuracy: split the dataset first with `train_test_split(X, y, test_size=0.2, random_state=42)` so the test set remains unseen during training.
- **Mean Squared Error (MSE):** $\frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2$ — penalizes larger errors heavily; `0` is a perfect fit.
- **$R^2$ Score (Coefficient of Determination):** proportion of variance in $y$ explained by the model; `1.0` is perfect, `0.0` means the model predicts no better than the mean of $y$, and negative values indicate a worse fit than a horizontal mean line.
- For multiple features (`Study_Hours`, `Attendance`), if you pass a `DataFrame` to `.fit()`, pass a `DataFrame` with matching column names to `.predict()` to avoid scikit-learn feature-name warnings.
