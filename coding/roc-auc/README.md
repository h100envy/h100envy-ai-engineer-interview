# AUC from a handful of scores

**Medium** · metrics · [Practice online](https://aileak.zip/practice/roc-auc)

Binary labels and real scores, higher means more positive. Print the area under the ROC curve using the rank method: a tied score between a positive and a negative counts as half a win. Equivalently, walk the ROC with ties as diagonal steps.

AUC = (number of correctly ordered positive-negative pairs + half the ties) / (n_pos · n_neg). If either class is missing, print 0.

Input: n, then n lines `score label`. Output: one number, 6 decimals.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- n ≤ 30

#### Sample input

```text
4
0.9 1
0.8 0
0.4 1
0.1 0
```

#### Expected output

```text
0.750000
```

<details><summary>Hints</summary>

- Compare every positive with every negative.
- A higher positive score is a win. An equal score is half.
- Divide by the product of the class counts.

</details>

<details><summary>Reference answer</summary>

The Mann–Whitney form of AUC. Count pairwise wins. Ties contribute 1/2. Divide by n_pos·n_neg.

[Read the Python implementation](solution.py)

</details>
