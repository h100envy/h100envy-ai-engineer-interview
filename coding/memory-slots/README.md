# Non-adjacent memory slots

**Easy** · dp · [Practice online](https://aileak.zip/practice/memory-slots)

A machine has a row of memory banks, each worth an integer number of tokens if you claim it. You may not claim two adjacent banks. Maximize the tokens you claim. Banks may be worth zero, but not negative.

Input: n, then n values. n can be 0, in which case the answer is 0. For n = 0 the only line is `0`.

- 0 ≤ n ≤ 100000
- values are ≥ 0

#### Sample input

```text
5
2 7 9 3 1
```

#### Expected output

```text
12
```

<details><summary>Hints</summary>

- The best ending at i either skips i or takes i plus the best ending at i−2.
- Keep only the last two answers.
- An empty row is worth nothing.

</details>

<details><summary>Reference answer</summary>

House-robber recurrence: best = max(skip this bank, take this bank + best two steps back).

[Read the Python implementation](solution.py)

</details>
