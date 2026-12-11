# Cosine of two embeddings

**Easy** · retrieval · [Practice online](https://aileak.zip/practice/cosine-pair)

Two dense vectors of width d. Print their cosine, 6 decimals. If either vector has norm 0, print 0.

Input: d, then the first vector, then the second.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- d ≤ 16

#### Sample input

```text
3
1 0 0
1 0 0
```

#### Expected output

```text
1.000000
```

<details><summary>Hints</summary>

- Cosine is the dot product divided by the product of Euclidean norms.
- Do not L2-normalize in place unless you put the norms back.
- A zero vector is defined here as cosine 0, not NaN.

</details>

<details><summary>Reference answer</summary>

cos = (a·b) / (|a| |b|), with the zero-norm case returning 0.

[Read the Python implementation](solution.py)

</details>
