# A balanced tool-call trace

**Easy** · stacks · [Practice online](https://aileak.zip/practice/bracket-trace)

A tool trace uses three kinds of brackets: () [] {}. Print 1 if the string is perfectly nested and empty at the end, otherwise 0. Any other character makes it invalid.

Input: one string with no spaces. Output: 0 or 1.

- length ≤ 10000

#### Sample input

```text
([]){}
```

#### Expected output

```text
1
```

<details><summary>Hints</summary>

- Push opening brackets.
- A closer must match the latest opener.
- The stack must be empty at the end.

</details>

<details><summary>Reference answer</summary>

A stack of openers. A closer pops only when it matches the top. Anything left over, or a mismatch, is invalid.

[Read the Python implementation](solution.py)

</details>
