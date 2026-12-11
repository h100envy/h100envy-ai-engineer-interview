# Two heads, no output projection

**Hard** · attention · [Practice online](https://aileak.zip/practice/two-head-attention)

Same matrices as scaled dot-product attention, but d is even and you split the width into two heads of d/2. Run scaled attention in each head, concatenate the head outputs along the width, and stop. There is no output projection.

Input: n d, then Q, K, V row-major. Output: n·d numbers, 6 decimals.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- d is 2 or 4
- n ≤ 3

#### Sample input

```text
2 2
1 0  0 1
1 0  0 1
5 6  7 8
```

#### Expected output

```text
5.537883 7.000000 6.000000 7.462117
```

<details><summary>Hints</summary>

- Each head sees only its own slice of every token.
- The scale uses the head width, d/2, not the full width.
- Concatenate head 0's outputs with head 1's, per token.

</details>

<details><summary>Reference answer</summary>

Slice Q, K, and V on the last axis. Attention inside a head is identical to the single-head drill. Concatenation restores the original width.

[Read the Python implementation](solution.py)

</details>
