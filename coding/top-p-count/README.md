# How many tokens top-p keeps

**Easy** · sampling · [Practice online](https://aileak.zip/practice/top-p-count)

Probabilities are already sorted from largest to smallest and sum to 1. A nucleus threshold p is given in thousandths (900 means 0.90). Return the size of the smallest prefix whose probability mass is at least p.

Input: p_millis n, then n probabilities. Output: one integer.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- n ≤ 20
- the list is sorted descending

#### Sample input

```text
900 4
0.5 0.3 0.15 0.05
```

#### Expected output

```text
3
```

<details><summary>Hints</summary>

- Walk from the left, the large probabilities first.
- Stop at the first prefix that reaches the threshold.
- A threshold of 0 still keeps the first token. Use ≥.

</details>

<details><summary>Reference answer</summary>

Cumulative sum from the sorted head. The answer is the first index where the sum reaches p, plus one. If p is 0, the first token already qualifies.

[Read the Python implementation](solution.py)

</details>
