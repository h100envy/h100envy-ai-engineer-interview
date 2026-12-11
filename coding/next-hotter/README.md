# Next strictly hotter score

**Easy** · stacks · [Practice online](https://aileak.zip/practice/next-hotter)

For each score, print the next score strictly to its right that is strictly larger. If none exists, print -1.

Input: n, then n scores. Output: n integers on one line.

- 1 ≤ n ≤ 100000

#### Sample input

```text
5
2 1 2 4 3
```

#### Expected output

```text
4 2 4 -1 -1
```

<details><summary>Hints</summary>

- A decreasing stack of indices remembers candidates that are still waiting.
- When the current score beats the stack top, that top has found its answer.
- Left-to-right is enough.

</details>

<details><summary>Reference answer</summary>

Monotonic stack. Pop every index whose value is smaller than the current score and record the current score as its answer.

[Read the Python implementation](solution.py)

</details>
