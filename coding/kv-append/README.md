# Append one token to a KV cache

**Hard** · kv-cache · [Practice online](https://aileak.zip/practice/kv-append)

A cache already holds t keys and values of width d. A new token arrives with its own key, value, and query. Append the new key and value, then run scaled dot-product attention of this single query against the whole cache, including the token you just appended. Print the context vector, 6 decimals.

Input: t d, then the past keys row-major (t·d), the past values, the new key, the new value, and the query.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- t ≤ 3
- d ≤ 4

#### Sample input

```text
1 2
1 0
4 1
0 1
0 5
0 1
```

#### Expected output

```text
1.320954 3.679046
```

<details><summary>Hints</summary>

- The new token is the last key, not a replacement.
- The scale is sqrt(d).
- One query means one softmax over t+1 keys.

</details>

<details><summary>Reference answer</summary>

Concatenate the new key and value onto the cache, score the query against every key, softmax, and take the weighted sum of values. Nothing from earlier tokens is recomputed except the attention of this query.

[Read the Python implementation](solution.py)

</details>
