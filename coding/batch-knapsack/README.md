# Pack a GPU batch

**Medium** · dp · [Practice online](https://aileak.zip/practice/batch-knapsack)

A batch has a token budget W. Each candidate example has a value and a token cost, and you take it or you don't. Maximize total value without exceeding the budget.

Input: n W, then n lines `value weight`. Output: one integer.

- 1 ≤ n ≤ 100
- 0 ≤ W ≤ 2000
- weights are non-negative

#### Sample input

```text
3 5
6 2
10 3
12 4
```

#### Expected output

```text
16
```

<details><summary>Hints</summary>

- dp[c] is the best value using exactly or at most capacity c.
- Walk capacities downward so each example is used once.
- A weight of 0 can be taken if it fits, which it does.

</details>

<details><summary>Reference answer</summary>

0/1 knapsack. Iterate items, and for each item update the capacity array from the right so the same item is not reused.

[Read the Python implementation](solution.py)

</details>
