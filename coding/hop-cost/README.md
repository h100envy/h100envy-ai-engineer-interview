# Cheapest hop path

**Medium** · graphs · [Practice online](https://aileak.zip/practice/hop-cost)

Requests hop across n machines, numbered from 0. Each undirected link has a positive integer cost. Print the cheapest path cost from src to dst, or -1 if dst is unreachable.

Input: n m, then m lines `u v w`, then src dst.

- 1 ≤ n ≤ 200
- weights are positive

#### Sample input

```text
4 4
0 1 1
1 2 2
0 2 10
2 3 1
0 3
```

#### Expected output

```text
4
```

<details><summary>Hints</summary>

- Dijkstra, because weights are positive.
- A simple O(n²) scan is fine at this n.
- Initialize every distance except the source to a huge number.

</details>

<details><summary>Reference answer</summary>

Dijkstra with an array scan: repeatedly pick the unused node of smallest distance and relax its edges.

[Read the Python implementation](solution.py)

</details>
