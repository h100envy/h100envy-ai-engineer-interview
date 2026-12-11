# Perplexity of a token sequence

**Easy** · eval · [Practice online](https://aileak.zip/practice/perplexity)

You are given the model's probability of each true next token, in order. Perplexity is exp of the mean negative log probability.

Input: n, then n probabilities, all in (0, 1]. Output: one number, 6 decimals.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- n ≤ 20

#### Sample input

```text
3
0.5 0.5 0.5
```

#### Expected output

```text
2.000000
```

<details><summary>Hints</summary>

- Average the negative logs, then exponentiate. Do not average the probabilities.
- Natural log, then natural exp.
- A sequence of perfect predictions has perplexity 1.

</details>

<details><summary>Reference answer</summary>

NLL = −(1/n) Σ log p_t. Perplexity = exp(NLL).

[Read the Python implementation](solution.py)

</details>
