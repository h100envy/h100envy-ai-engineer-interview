# Stable softmax

**Easy** · softmax · [Practice online](https://aileak.zip/practice/stable-softmax)

A vector of logits arrives from a language-model head. Return the softmax. Subtract the max logit before you exponentiate so a large logit does not overflow.

Input: n, then n logits. Output: n probabilities, 6 decimal places, on one line.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- 1 ≤ n ≤ 20

#### Sample input

```text
3
1 2 3
```

#### Expected output

```text
0.090031 0.244728 0.665241
```

<details><summary>Hints</summary>

- Subtract the maximum logit first.
- Divide by the sum of the exponentials.
- The outputs sum to 1, up to rounding.

</details>

<details><summary>Reference answer</summary>

softmax(x)_i = exp(x_i − max x) / Σ_j exp(x_j − max x). The shift does not change the result and keeps every exponent ≤ 0.

[Read the Python implementation](solution.py)

</details>
