# How many replica groups

**Easy** · union-find · [Practice online](https://aileak.zip/practice/replica-groups)

n workers start alone. Each undirected message `u v` means those two workers can already reach each other, directly or through a chain. Print how many separate groups remain.

Input: n m, then m lines `u v`. Workers are numbered from 0.

- 1 ≤ n ≤ 100000
- 0 ≤ m ≤ 200000

#### Sample input

```text
4 2
0 1
2 3
```

#### Expected output

```text
2
```

<details><summary>Hints</summary>

- Union-find, or a DFS on the undirected graph.
- A self-message does not merge anything new.
- Count roots after every union.

</details>

<details><summary>Reference answer</summary>

Union by parent with path compression. Each successful union reduces the group count by one. The starting count is n.

[Read the Python implementation](solution.py)

</details>
