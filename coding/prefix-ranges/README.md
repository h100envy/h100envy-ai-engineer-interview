# Range sums on a prefix array

**Easy** · prefix · [Practice online](https://aileak.zip/practice/prefix-ranges)

An array of integers, then inclusive range questions. Print the sum from index L through R, 0-based, for each question.

Input: n q, then n values, then q lines `L R`.

- 1 ≤ n, q ≤ 100000

#### Sample input

```text
5 3
1 2 3 4 5
0 4
1 3
4 4
```

#### Expected output

```text
15
9
5
```

<details><summary>Hints</summary>

- Build a prefix sum once.
- The range sum is prefix[R+1] − prefix[L].
- Use 64-bit totals.

</details>

<details><summary>Reference answer</summary>

prefix[0] = 0 and prefix[i+1] = prefix[i] + a[i]. Each question is then a subtraction.

[Read the Python implementation](solution.py)

</details>
