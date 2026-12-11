# LoRA forward

**Medium** · lora · [Practice online](https://aileak.zip/practice/lora-forward)

A frozen matrix W is d_out by d_in, row-major. The low-rank update is B A, where A is r by d_in and B is d_out by r. There is no scaling. Compute y = (W + B A) x.

Input: d_in d_out r, then x (d_in), then W, then A, then B. Output: y, 6 decimals.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- d_in, d_out ≤ 4
- r ≤ 2

#### Sample input

```text
2 2 1
1 0
1 0  0 1
0.5 0
0 2
```

#### Expected output

```text
1.000000 1.000000
```

<details><summary>Hints</summary>

- Apply A to x first. That vector has length r.
- Then apply B, and add W x.
- You do not need to materialize the sum matrix, but it is legal.

</details>

<details><summary>Reference answer</summary>

y = W x + B (A x). The second term is the only place the rank shows up.

[Read the Python implementation](solution.py)

</details>
