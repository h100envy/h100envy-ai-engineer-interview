# k-th largest logit

**Easy** · heaps · [Practice online](https://aileak.zip/practice/kth-logit)

A scoring head emitted n logits. Return the k-th largest. k is 1-based, so k = 1 is the maximum. Duplicates count separately.

Input: n k, then n integers. Output: one integer.

- 1 ≤ k ≤ n ≤ 100000

#### Sample input

```text
5 2
3 1 4 1 5
```

#### Expected output

```text
4
```

<details><summary>Hints</summary>

- Sorting descending and indexing k−1 is enough at this size.
- A heap of size k also works if you want the linearithmic memory story.
- Ties are not special. Equal logits still occupy two ranks.

</details>

<details><summary>Reference answer</summary>

Sort descending and read index k−1. A size-k min-heap is the same answer with less memory when n is huge.

[Read the Python implementation](solution.py)

</details>
