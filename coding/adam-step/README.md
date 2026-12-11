# One Adam update

**Medium** · optim · [Practice online](https://aileak.zip/practice/adam-step)

One scalar parameter. You are given the current parameter θ, the gradient g, the first and second moments m and v before this step, the new step index t (1 on the first update), the learning rate, β1, β2, and ε.

m ← β1·m + (1−β1)·g
v ← β2·v + (1−β2)·g²
m̂ = m / (1−β1^t)
v̂ = v / (1−β2^t)
θ ← θ − lr · m̂ / (sqrt(v̂) + ε)

Input: θ g m v t lr β1 β2 ε. Output: θ m v, 6 decimals.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- t ≥ 1
- β1 and β2 are in (0, 1)

#### Sample input

```text
1 0.5 0 0 1 0.01 0.9 0.999 1e-8
```

#### Expected output

```text
0.990000 0.050000 0.000250
```

<details><summary>Hints</summary>

- Bias correction uses the moments after the update, and the new t.
- The second moment sees the squared gradient.
- Epsilon sits outside the square root.

</details>

<details><summary>Reference answer</summary>

The textbook Adam step on a scalar. Print the updated parameter and both raw moments, not the bias-corrected ones.

[Read the Python implementation](solution.py)

</details>
