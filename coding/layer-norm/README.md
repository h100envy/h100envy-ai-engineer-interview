# Layer norm without affine

**Easy** · norm · [Practice online](https://aileak.zip/practice/layer-norm)

Normalize one vector. Mean and variance are over the whole vector (divide by n, not n−1). Epsilon is 1e-5. There is no scale and no shift: y = (x − mean) / sqrt(variance + eps).

Input: n, then n numbers. Output: n numbers, 6 decimals.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- n ≥ 1

#### Sample input

```text
4
1 2 3 4
```

#### Expected output

```text
-1.341635 -0.447212 0.447212 1.341635
```

<details><summary>Hints</summary>

- Use the population variance.
- Add epsilon inside the square root, not outside.
- A constant vector becomes all zeros.

</details>

<details><summary>Reference answer</summary>

μ = (Σx)/n, σ² = (Σ (x−μ)²)/n, y = (x−μ)/sqrt(σ²+1e-5).

[Read the Python implementation](solution.py)

</details>
