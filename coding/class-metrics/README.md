# Precision, recall, and F1

**Easy** · metrics · [Practice online](https://aileak.zip/practice/class-metrics)

Binary predictions and labels, both in {0, 1}, positive class 1. Print precision, recall, and F1 to 6 decimals. If the denominator of precision or recall is 0, that metric is 0. If precision + recall is 0, F1 is 0. Otherwise F1 is the harmonic mean.

Input: n, then n lines `pred label`.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- n ≤ 1000

#### Sample input

```text
5
1 1
1 0
0 1
0 0
1 1
```

#### Expected output

```text
0.666667 0.666667 0.666667
```

<details><summary>Hints</summary>

- True positives are pred=1 and label=1.
- Precision divides by the number of positive predictions.
- F1 = 2pr / (p+r) when the sum is not zero.

</details>

<details><summary>Reference answer</summary>

Count TP, FP, FN from the pairs. Precision = TP/(TP+FP), recall = TP/(TP+FN), F1 = 2pr/(p+r), with the empty-denominator cases defined as 0.

[Read the Python implementation](solution.py)

</details>
