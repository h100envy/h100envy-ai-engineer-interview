# One k-means step in one dimension

**Medium** · clustering · [Practice online](https://aileak.zip/practice/kmeans-1d)

Points live on a line. You are given k centers. Assign every point to the nearest center. Ties go to the lower index. Then replace each center by the mean of its points. A center that received nobody stays where it was.

Input: k, n, then n points, then k centers. Output: the new centers, 6 decimals.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- k ≤ 4
- n ≤ 20

#### Sample input

```text
2 5
1 2 3 10 11
2 10
```

#### Expected output

```text
2.000000 10.500000
```

<details><summary>Hints</summary>

- Distance is absolute value.
- On a tie, the smaller index wins.
- Do not update a center until every point has been assigned.

</details>

<details><summary>Reference answer</summary>

One Lloyd iteration: assignment, then the mean. Empty clusters are left unchanged so the step is always defined.

[Read the Python implementation](solution.py)

</details>
