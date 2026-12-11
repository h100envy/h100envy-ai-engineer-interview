# First bucket that can hold it

**Easy** · search · [Practice online](https://aileak.zip/practice/first-fit-bucket)

Bucket capacities are sorted non-decreasing. A request of size target must go in the first bucket whose capacity is at least target. Print that index, or -1 if none fits.

Input: n target, then n sorted capacities.

- 1 ≤ n ≤ 100000
- the array is sorted

#### Sample input

```text
5 7
1 3 7 7 9
```

#### Expected output

```text
2
```

<details><summary>Hints</summary>

- Binary search, not a scan, though a scan is correct.
- You want the first index with value ≥ target.
- If the last bucket is still too small, return -1.

</details>

<details><summary>Reference answer</summary>

Lower bound on a sorted array. The search window shrinks until the left edge is the first sufficient bucket.

[Read the Python implementation](solution.py)

</details>
