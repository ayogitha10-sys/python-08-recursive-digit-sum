# 08 · Recursive digit sum

Add all digits in all integers from 1 to n. Split the interval in half to keep recursion shallow. For 12 the total is 45 + 1 + 2 + 3.

**Try first** — What will `solve(12)` return? Write your guess before opening the solution.

<details>
<summary>Solution and line-by-line walkthrough</summary>

```python
def solve(n):
    def total(low, high):
        if low > high:
            return 0
        if low == high:
            return sum(map(int, str(low)))
        mid = (low + high) // 2
        return total(low, mid) + total(mid + 1, high)
    return total(1, n)
if __name__ == "__main__":
    print(solve(12))
```

**Returned value** — `51`

1. `def solve(n):` — Define a function called solve. Its inputs are n.
2. `def total(low, high):` — Define a helper for an inclusive interval.
3. `if low > high:` — Detect an empty interval.
4. `return 0` — An empty interval contributes nothing.
5. `if low == high:` — One number remains, so stop splitting.
6. `return sum(map(int, str(low)))` — Turn the number into characters, convert each digit to an integer and add them.
7. `mid = (low + high) // 2` — Integer division rounds the midpoint down.
8. `return total(low, mid) + total(mid + 1, high)` — Add the two smaller intervals without counting mid twice.
9. `return total(1, n)` — Start with the whole requested interval.
10. `if __name__ == "__main__":` — Run the example only when this file is launched directly.
11. `print(solve(12))` — Call solve with the example values and display what it returns.

</details>

## Practice

1. Predict `solve(0)`.
2. What does 20 contribute by itself?

<details>
<summary>Check your answers</summary>

1. `0`
2. 2 + 0 gives 2.

</details>

## Run it

With Python 3.10 or newer, run `python solution.py` in this folder. Change the last line to try your own input. Run `python test_solution.py` to check both examples.

[Original practice link](https://www.geeksforgeeks.org/problems/compute-sum-of-digits-in-all-numbers-from-1-to-n2855/1)

This is a standalone learning exercise. Online judges may use a different function signature or input format.
