# One SGD step of a tiny MLP

**Hard** · backprop · [Practice online](https://aileak.zip/practice/mlp-one-step)

A two-layer network has 2 inputs, 2 hidden units, and 1 linear output. Hidden activation is ReLU. Loss on one example is 0.5·(prediction − y)².

Parameters, in order: four hidden weights (row-major, input-major inside the row), two hidden biases, two output weights, one output bias. Take one gradient step with learning rate lr and print the nine updated parameters to 6 decimals.

Input, one line of 14 numbers: x1 x2 y w11 w12 w21 w22 b1 b2 v1 v2 c lr.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- a single example
- ReLU derivative is 0 at exactly 0

#### Sample input

```text
1 0 1  0.5 0  0 0.5  0 0  1 1  0  0.1
```

#### Expected output

```text
0.550000 0.000000 0.000000 0.500000 0.050000 0.000000 1.025000 1.000000 0.050000
```

<details><summary>Hints</summary>

- Forward: hidden pre-activation, ReLU, then the linear output.
- The output gradient is (prediction − y).
- A hidden unit with pre-activation ≤ 0 blocks its weight gradient.

</details>

<details><summary>Reference answer</summary>

Forward the ReLU network. dL/dpred = pred − y. That scalar times the hidden activation is the output-weight gradient, and times the output weights (gated by the ReLU) is the hidden gradient. Subtract lr times each gradient.

[Read the Python implementation](solution.py)

</details>
