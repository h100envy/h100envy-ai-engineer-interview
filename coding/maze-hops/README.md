# Shortest path across a mask

**Medium** · graphs · [Practice online](https://aileak.zip/practice/maze-hops)

A grid uses `.` for open cells, `#` for blocked cells, `S` for the start, and `E` for the exit. Moves are up, down, left, right, one cell at a time. Print the fewest moves from S to E, or -1 if E cannot be reached. Stepping on E counts as a move onto that cell. S and E are open.

Input: R C, then R lines of length C.

- 1 ≤ R, C ≤ 100

#### Sample input

```text
3 3
S.#
...
..E
```

#### Expected output

```text
4
```

<details><summary>Hints</summary>

- Breadth-first search, because every move costs 1.
- Mark cells when you first enqueue them.
- The distance of S is 0.

</details>

<details><summary>Reference answer</summary>

BFS from S. The first time you reach E, that distance is the answer.

[Read the Python implementation](solution.py)

</details>
