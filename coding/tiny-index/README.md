# Brute-force nearest vector

**Easy** · retrieval · [Practice online](https://aileak.zip/practice/tiny-index)

A toy vector index is just a list. Given n vectors of width d and one query, return the index of the nearest vector by cosine similarity (higher is closer). A zero-norm row has similarity −2 so it never wins unless every row is zero, in which case return 0. Ties go to the smaller index.

Input: n d, then n vectors, then the query. Output: one integer.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- n ≤ 20
- d ≤ 8

#### Sample input

```text
3 2
1 0
0 1
1 1
1 0.1
```

#### Expected output

```text
0
```

<details><summary>Hints</summary>

- Reuse the cosine definition, including the zero-norm case.
- Higher cosine wins. This is not Euclidean nearest.
- Scan once. You do not need a real index structure at this size.

</details>

<details><summary>Reference answer</summary>

Compute cosine against every row and keep the argmax, breaking ties toward the smaller index. Zero rows are sent to −2 so they lose to any well-defined cosine.

[Read the Python implementation](solution.py)

</details>
