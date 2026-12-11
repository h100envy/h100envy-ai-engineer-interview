# Fewest coins for a context bill

**Medium** · dp · [Practice online](https://aileak.zip/practice/token-coins)

You pay a token bill of `amount` using coin denominations. You may use each denomination any number of times. Print the fewest coins that sum exactly to the amount, or -1 if it is impossible.

Input: amount n, then n denominations.

- 0 ≤ amount ≤ 10000
- 1 ≤ coin ≤ 10000

#### Sample input

```text
11 3
1 5 6
```

#### Expected output

```text
2
```

<details><summary>Hints</summary>

- Let dp[x] be the fewest coins that make x.
- Try every coin that does not overshoot.
- A zero amount costs zero coins.

</details>

<details><summary>Reference answer</summary>

Unbounded knapsack on the amount. dp[0] = 0, and dp[x] = min over coins of dp[x−coin] + 1.

[Read the Python implementation](solution.py)

</details>
