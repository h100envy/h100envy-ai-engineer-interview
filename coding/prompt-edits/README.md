# Edits between two prompts

**Medium** · dp · [Practice online](https://aileak.zip/practice/prompt-edits)

Two short prompts. An edit is an insertion, a deletion, or a substitution of one character. Print the minimum number of edits that turn the first prompt into the second.

Input: two lines, the two strings. They may be empty.

- each string is at most 40 characters
- no spaces

#### Sample input

```text
kitten
sitting
```

#### Expected output

```text
3
```

<details><summary>Hints</summary>

- dp[i][j] is the edit distance of the prefixes of length i and j.
- A matching character copies the diagonal.
- The first row and column are the pure insertions and deletions.

</details>

<details><summary>Reference answer</summary>

Standard edit distance. The recurrence is the min of delete, insert, and substitute-or-copy.

[Read the Python implementation](solution.py)

</details>
