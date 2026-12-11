import sys
def main():
    xs = list(map(int, sys.stdin.read().split()))
    H, W = xs[0], xs[1]
    i = 2
    img = []
    for _ in range(H):
        img.append(xs[i:i+W]); i += W
    kh, kw = xs[i], xs[i+1]; i += 2
    ker = []
    for _ in range(kh):
        ker.append(xs[i:i+kw]); i += kw
    rows = []
    for y in range(H - kh + 1):
        row = []
        for x in range(W - kw + 1):
            s = 0
            for u in range(kh):
                for v in range(kw):
                    s += img[y+u][x+v] * ker[u][v]
            row.append(str(s))
        rows.append(" ".join(row))
    print("\n".join(rows))
if __name__ == "__main__":
    main()
