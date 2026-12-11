# Inverted dropout with a fixed generator

**Medium** · dropout · [Practice online](https://aileak.zip/practice/dropout-mask)

Training-time inverted dropout. The generator is

state ← (1664525 · state + 1013904223) mod 2^31

starting from seed masked to 31 bits. For each unit, draw one state and keep the unit if (state mod 1000) < keep_millis. A kept unit is multiplied by 1000/keep_millis. A dropped unit becomes 0.

Input: seed keep_millis n, then n values. Output: n numbers, 6 decimals.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- 1 ≤ keep_millis ≤ 1000
- n ≤ 16

#### Sample input

```text
1 500 4
1 1 1 1
```

#### Expected output

```text
0.000000 2.000000 2.000000 0.000000
```

<details><summary>Hints</summary>

- Draw a fresh state per unit, in order.
- The comparison is against keep_millis, not against a dropout rate.
- Scaling uses the keep probability so the expectation matches the input.

</details>

<details><summary>Reference answer</summary>

The same linear congruential stream as the Monte Carlo drill. Inverted dropout scales survivors by 1/p so a later eval-mode pass can skip the mask.

[Read the Python implementation](solution.py)

</details>
