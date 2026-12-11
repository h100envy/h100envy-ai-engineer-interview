import sys, math
def cos(a, b):
    na = math.sqrt(sum(v*v for v in a))
    nb = math.sqrt(sum(v*v for v in b))
    if na == 0 or nb == 0:
        return -2.0
    return sum(x*y for x, y in zip(a, b)) / (na * nb)
def main():
    xs = list(map(float, sys.stdin.read().split()))
    n, d = int(xs[0]), int(xs[1])
    i = 2
    rows = []
    for _ in range(n):
        rows.append(xs[i:i+d]); i += d
    q = xs[i:i+d]
    best_i, best = 0, -3
    for j, row in enumerate(rows):
        c = cos(row, q)
        if c > best:
            best, best_i = c, j
    print(best_i)
if __name__ == "__main__":
    main()
