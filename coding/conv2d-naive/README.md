# Naive conv2d, no padding

**Medium** · conv · [Practice online](https://aileak.zip/practice/conv2d-naive)

A single-channel image and a single kernel, both integers. Stride 1, no padding. Each output is the sum of elementwise products of the kernel with that window.

Input: H W, then the image row-major, then kH kW, then the kernel row-major. Output: the output grid, one row per line.

Python only. Print decimals to 6 places unless the statement asks for an integer.

- the kernel fits inside the image
- sizes ≤ 6

#### Sample input

```text
3 3
1 2 3 4 5 6 7 8 9
2 2
1 0 0 1
```

#### Expected output

```text
6 8
12 14
```

<details><summary>Hints</summary>

- The output height is H − kH + 1.
- Do not flip the kernel. This is cross-correlation, which is what frameworks call conv in this setting.
- Windows start at every in-bounds top-left.

</details>

<details><summary>Reference answer</summary>

For each top-left (i, j) that fits, sum image[i+u][j+v] · kernel[u][v] over the kernel. Print the rows.

[Read the Python implementation](solution.py)

</details>
