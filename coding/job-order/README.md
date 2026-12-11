# A safe order for training jobs

**Medium** · graphs · [Practice online](https://aileak.zip/practice/job-order)

n jobs, numbered from 0. Each constraint `u v` means u must finish before v. Print the lexicographically smallest valid order (always pick the smallest ready job), or -1 if the constraints cycle.

Input: n m, then m lines `u v`.

- 1 ≤ n ≤ 1000

#### Sample input

```text
4 3
1 0
2 0
3 1
```

#### Expected output

```text
2 3 1 0
```

<details><summary>Hints</summary>

- A job is ready when every predecessor is done.
- Among ready jobs, pick the smallest index.
- If you finish with jobs left over, there is a cycle.

</details>

<details><summary>Reference answer</summary>

Kahn's algorithm, choosing the smallest ready index at every step so the order is unique.

[Read the Python implementation](solution.py)

</details>
