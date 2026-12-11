# Merge overlapping windows

**Easy** · intervals · [Practice online](https://aileak.zip/practice/merge-windows)

Maintenance windows are inclusive integer ranges. Merge the ones that overlap or touch, and print the merged ranges sorted by start, one `L R` per line. If there are no windows, print nothing.

Input: n, then n lines `L R`.

- 0 ≤ n ≤ 10000

#### Sample input

```text
4
1 3
2 6
8 10
9 9
```

#### Expected output

```text
1 6
8 10
```

<details><summary>Hints</summary>

- Sort by the left endpoint.
- A new window starts only when it begins strictly after the current right endpoint.
- Touching ranges merge: [1, 2] and [2, 4] become [1, 4].

</details>

<details><summary>Reference answer</summary>

Sort, then extend the current range whenever the next start is ≤ the current end. Otherwise emit and start a new range.

[Read the Python implementation](solution.py)

</details>
