# One step of logistic regression

**Medium** · logistic · [Practice online](https://aileak.zip/practice/logreg-step)

One example, two features, labels in {0, 1}. z = w·x + b, p = 1/(1+e^(−z)). The gradient of binary cross-entropy in (p − y) is (p−y)·x for the weights and (p−y) for the bias. Take one step of size lr.

Input: x1 x2 y w1 w2 b lr. Output: the updated w1 w2 b, 6 decimals.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- one example

#### Sample input

```text
1 0 1  0 0 0  0.1
```

#### Expected output

```text
0.050000 0.000000 0.050000
```

<details><summary>Hints</summary>

- Sigmoid the logit before you form the residual.
- The residual is p − y, not y − p, because we descend.
- Bias is a weight on a constant feature of 1.

</details>

<details><summary>Reference answer</summary>

Compute p from the sigmoid, then subtract lr·(p−y)·x_i from each weight and lr·(p−y) from the bias.

[Read the Python implementation](solution.py)

</details>
