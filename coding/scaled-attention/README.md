# Scaled dot-product attention

**Medium** · attention · [Practice online](https://aileak.zip/practice/scaled-attention)

One head. You are given query, key, and value matrices with n tokens and width d, row-major. Scores are Q Kᵀ / sqrt(d). Softmax each row (stably), then multiply by V. Print the n·d outputs row-major, 6 decimals.

Input: n d, then n·d query values, n·d keys, n·d values.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- 1 ≤ n ≤ 4
- 1 ≤ d ≤ 4

#### Sample input

```text
2 2
1 0  0 1
1 0  0 1
1 2  3 4
```

#### Expected output

```text
1.660477 2.660477 2.339523 3.339523
```

<details><summary>Hints</summary>

- The scale is the square root of the head width, not of n.
- Softmax is per query row.
- A single token attends to itself with weight 1.

</details>

<details><summary>Reference answer</summary>

scores_ij = (q_i · k_j) / sqrt(d). Row-softmax, then a weighted sum of the value rows.

[Read the Python implementation](solution.py)

</details>
