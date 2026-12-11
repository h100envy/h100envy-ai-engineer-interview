# Sinusoidal position codes

**Medium** · positions · [Practice online](https://aileak.zip/practice/sinusoid-pe)

The original transformer position code. For a position pos and an even width d,

PE[2i] = sin(pos / 10000^(2i/d))
PE[2i+1] = cos(pos / 10000^(2i/d))

Input: pos d. Output: d numbers, 6 decimals.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- d is even
- 0 ≤ pos ≤ 32
- d ≤ 8

#### Sample input

```text
1 4
```

#### Expected output

```text
0.841471 0.540302 0.010000 0.999950
```

<details><summary>Hints</summary>

- The exponent is 2i/d, and i starts at 0.
- Pair 0 uses frequency 1, so it is sin(pos) and cos(pos).
- Use radians.

</details>

<details><summary>Reference answer</summary>

Walk i from 0 to d/2−1. The angle is pos · 10000^(−2i/d). Emit sine on the even index and cosine on the odd index.

[Read the Python implementation](solution.py)

</details>
