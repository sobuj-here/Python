# Python Practice & Applied Machine Learning

A structured set of 28 Python scripts progressing from core programming fundamentals to numerical computing, data visualization, and linear regression—accompanied by a complete Python reference handbook and a single-file PDF compilation.

[![Download PDF](https://img.shields.io/badge/Download%20PDF-All__Codes.pdf-2ea44f?style=for-the-badge)](https://github.com/sobuj-here/Python/raw/main/All_Codes.pdf)
[![Read Notes](https://img.shields.io/badge/Read%20Handbook-NOTES.md-0969da?style=for-the-badge)](NOTES.md)

---

## Study Notes

Looking for explanations alongside the code? Read **[NOTES.md](NOTES.md)**—a self-contained Python handbook covering everything from variables, memory behavior, and OOP to concurrency, testing, and the `NumPy` / `pandas` / `scikit-learn` workflow used in these exercises.

---

## Repository Contents

### Part 1: Python Fundamentals (`Q1. 1` – `Q1. 10`)

| # | Script | Topic |
| --- | --- | --- |
| 1 | [Q1. 1.py](Q1.%201.py) | Variables and data types (student profile) |
| 2 | [Q1. 2.py](Q1.%202.py) | Arithmetic operators (sum, difference, product, division, remainder, power) |
| 3 | [Q1. 3.py](Q1.%203.py) | Evaluating a quadratic function $f(x) = 2x^2 + 3x + 5$ |
| 4 | [Q1. 4.py](Q1.%204.py) | Lists: indexing, appending elements, total, and average |
| 5 | [Q1. 5.py](Q1.%205.py) | Conditional statements (`if`/`else`) for pass/fail evaluation |
| 6 | [Q1. 6.py](Q1.%206.py) | Multi-branch conditionals (`if`/`elif`/`else`) for grade assignment |
| 7 | [Q1. 7.py](Q1.%207.py) | `for` loop summation of the first 10 natural numbers |
| 8 | [Q1. 8.py](Q1.%208.py) | Computing element-wise squares with a `for` loop |
| 9 | [Q1. 9.py](Q1.%209.py) | User-defined function for arithmetic mean |
| 10 | [Q1. 10.py](Q1.%2010.py) | Function to compute Mean Squared Error (MSE) |

### Part 2: NumPy, pandas & Matplotlib (`Q2. 1` – `Q2. 10`)

| # | Script | Topic |
| --- | --- | --- |
| 1 | [Q2. 1.py](Q2.%201.py) | 1D and 2D NumPy arrays: elements, shapes, dimensions, and size |
| 2 | [Q2. 2.py](Q2.%202.py) | Element-wise NumPy array operations and array summation |
| 3 | [Q2. 3.py](Q2.%203.py) | Descriptive statistics with NumPy (mean, variance, standard deviation, min, max) |
| 4 | [Q2. 4.py](Q2.%204.py) | Creating a pandas DataFrame and inspecting shape and leading rows |
| 5 | [Q2. 5.py](Q2.%205.py) | DataFrame summary statistics and derived pass/fail column |
| 6 | [Q2. 6.py](Q2.%206.py) | Line plot of $y = x^2$ with Matplotlib |
| 7 | [Q2. 7.py](Q2.%207.py) | Bar chart of student examination marks |
| 8 | [Q2. 8.py](Q2.%208.py) | Histogram showing frequency distribution of marks |
| 9 | [Q2. 9.py](Q2.%209.py) | Scatter plot of study hours vs. examination marks |
| 10 | [Q2. 10.py](Q2.%2010.py) | Preparing features (`X`) and targets (`y`) as NumPy arrays from a DataFrame |

### Part 3: Linear Regression with scikit-learn (`Q3. 1` – `Q3. 8`)

| # | Script | Topic |
| --- | --- | --- |
| 1 | [Q3. 1.py](Q3.%201.py) | Building a DataFrame and separating 2D input features and 1D targets |
| 2 | [Q3. 2.py](Q3.%202.py) | Fitting a simple `LinearRegression` model and reading intercept and slope |
| 3 | [Q3. 3.py](Q3.%203.py) | Predicting examination marks for unseen study hours |
| 4 | [Q3. 4.py](Q3.%204.py) | Plotting actual observations alongside the fitted regression line |
| 5 | [Q3. 5.py](Q3.%205.py) | Evaluating regression fit using Mean Squared Error (MSE) and $R^2$ score |
| 6 | [Q3. 6.py](Q3.%206.py) | Train/test split (`train_test_split`) and out-of-sample evaluation |
| 7 | [Q3. 7.py](Q3.%207.py) | Multiple linear regression with study hours and attendance percentage |
| 8 | [Q3. 8.py](Q3.%208.py) | Predicting from multiple features and evaluating model MSE and $R^2$ |

---

## Setup & Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/sobuj-here/Python.git
   cd Python
   ```

2. Install the libraries required for Parts 2 and 3:
   ```bash
   pip install numpy pandas matplotlib scikit-learn
   ```

3. Run any script:
   ```bash
   python "Q1. 1.py"
   ```
