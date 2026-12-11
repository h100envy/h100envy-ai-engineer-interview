# Softmax with a padding mask

**Medium** · attention · [Practice online](https://aileak.zip/practice/pad-softmax)

A row of attention scores and a mask of 0/1 (1 means the key is real). Before the softmax, replace every masked-off score with −1e9. Then print the stable softmax, 6 decimals.

Input: n, then n scores, then n mask bits.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- at least one mask bit is 1

#### Sample input

```text
3
1 2 3
1 1 0
```

#### Expected output

```text
0.268941 0.731059 0.000000
```

<details><summary>Hints</summary>

- Do the replacement before the max-subtraction.
- −1e9 is finite, so the softmax is defined.
- A single real key gets probability 1.

</details>

<details><summary>Reference answer</summary>

Masked scores are sent to a large negative constant, then the ordinary stable softmax runs. Mass on padded keys is numerically zero.

[Read the Python implementation](solution.py)

</details>
