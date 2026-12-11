# Rotate one RoPE pair

**Medium** · rope · [Practice online](https://aileak.zip/practice/rope-pair)

Rotary position encoding turns a 2-wide slice. You are given the pair (x, y), a position pos, and a pair index i inside a model of width d. The angle is

θ = pos / 10000^(2i/d)

The rotated pair is (x cos θ − y sin θ, x sin θ + y cos θ).

Input: x y pos i d. Output: two numbers, 6 decimals.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- d is even
- 0 ≤ i < d/2

#### Sample input

```text
1 0 1 0 4
```

#### Expected output

```text
0.540302 0.841471
```

<details><summary>Hints</summary>

- Pair index 0 has angle equal to the position in radians.
- This is a 2-D rotation, not a concatenation.
- Sine and cosine use the same angle.

</details>

<details><summary>Reference answer</summary>

Compute θ from the pair index, then apply the rotation matrix to (x, y).

[Read the Python implementation](solution.py)

</details>
