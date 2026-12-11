# Beam search on a score table

**Hard** · decoding · [Practice online](https://aileak.zip/practice/beam-search)

A tiny decoder has a fixed score table: `steps` rows and `vocab` integer log-scores (already in log space, higher is better). You start from an empty hypothesis. At each step every survivor grows by every token, the new score is the sum, and you keep the `beam` best. Ties break toward the lexicographically smaller token sequence.

Print the single best final sequence as token indices separated by spaces.

Input: beam steps vocab, then steps·vocab scores row-major.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- beam, steps, vocab ≤ 4

#### Sample input

```text
2 2 2
0 -1  -1 0
```

#### Expected output

```text
0 1
```

<details><summary>Hints</summary>

- A hypothesis is a list of token ids plus a running sum.
- Sort by score descending, then by the sequence itself.
- The table is not a probability. Do not exponentiate.

</details>

<details><summary>Reference answer</summary>

Expand, sort, truncate. Because the scores are already logs, addition is the right combination rule.

[Read the Python implementation](solution.py)

</details>
