# k nearest labels

**Easy** · knn · [Practice online](https://aileak.zip/practice/knn-label)

Training rows are (x, y, label). A query is a point. Take the k nearest rows by Euclidean distance. If distances tie, the earlier row wins. Predict the majority label. If labels tie, predict the smaller label.

Input: k n, then n lines `x y label`, then `qx qy`. Output: one integer.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- 1 ≤ k ≤ n ≤ 30

#### Sample input

```text
1 3
0 0 1
1 1 0
5 5 1
0.1 0.1
```

#### Expected output

```text
1
```

<details><summary>Hints</summary>

- Sort by (distance, row index).
- Count labels in the first k of that order.
- Break a vote tie toward the smaller label.

</details>

<details><summary>Reference answer</summary>

Stable k nearest neighbors: distance, then original order, then a majority vote with the smaller label on a tie.

[Read the Python implementation](solution.py)

</details>
