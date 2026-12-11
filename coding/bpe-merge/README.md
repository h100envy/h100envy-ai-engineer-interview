# One BPE merge pass

**Medium** · tokenizers · [Practice online](https://aileak.zip/practice/bpe-merge)

Tokens are written separated by spaces. Then you are given m merge rules, in order. A rule `a b` replaces every non-overlapping left-to-right occurrence of the adjacent pair (a, b) with the single token a+b (their characters concatenated). A token produced by a merge is not merged again by the same rule. Later rules see the updated sequence.

Input: the token line, then m, then m rules. Output: the tokens on one line.

This is a teaching step, not a byte-level encoder. Do not copy a known vocabulary.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- tokens are short letter groups
- m ≤ 5

#### Sample input

```text
l o w e r
1
l o
```

#### Expected output

```text
lo w e r
```

<details><summary>Hints</summary>

- Scan left to right and skip a token you just wrote.
- The new token is concatenation, not a special id.
- Apply the rules in the order given, each on the result of the previous one.

</details>

<details><summary>Reference answer</summary>

For each rule, walk the current list with an index. When the pair matches, emit the concatenation and jump two ahead. Otherwise emit the current token and move one.

[Read the Python implementation](solution.py)

</details>
