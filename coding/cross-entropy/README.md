# Cross-entropy of one label

**Easy** · loss · [Practice online](https://aileak.zip/practice/cross-entropy)

You already have a probability vector over classes, and an integer label. Print the cross-entropy −log(p_label). Natural log. If you implement the log yourself, use the same base.

Input: n, then n probabilities, then the 0-based label. Output: one number, 6 decimals.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- probabilities are positive and sum to 1

#### Sample input

```text
3
0.1 0.2 0.7
2
```

#### Expected output

```text
0.356675
```

<details><summary>Hints</summary>

- Only the probability of the true class enters the loss.
- Natural log, not log10.
- A probability of 1 has loss 0.

</details>

<details><summary>Reference answer</summary>

For a one-hot label the cross-entropy collapses to the negative log of the predicted probability of that class.

[Read the Python implementation](solution.py)

</details>
