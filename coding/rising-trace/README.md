# Longest strictly rising trace

**Medium** · dp · [Practice online](https://aileak.zip/practice/rising-trace)

A metric is sampled as an integer series. Find the length of the longest subsequence that strictly rises. The samples you keep do not have to be adjacent.

Input: n, then n integers. Output: one integer.

- 1 ≤ n ≤ 2000

#### Sample input

```text
6
1 3 2 4 0 5
```

#### Expected output

```text
4
```

<details><summary>Hints</summary>

- Let best[i] be the longest rising subsequence ending at i.
- Any earlier smaller sample can extend.
- The answer is the max over endings, and a single sample has length 1.

</details>

<details><summary>Reference answer</summary>

O(n²) dynamic programming. best[i] = 1 + max(best[j] for j < i and a[j] < a[i]), or 1 if none.

[Read the Python implementation](solution.py)

</details>
