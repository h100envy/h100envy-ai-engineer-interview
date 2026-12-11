import sys, math
def main():
    xs = list(map(float, sys.stdin.read().split()))
    t, d = int(xs[0]), int(xs[1])
    i = 2
    def rows(m):
        nonlocal i
        out = []
        for _ in range(m):
            out.append(xs[i:i+d]); i += d
        return out
    K = rows(t)
    V = rows(t)
    K.append(xs[i:i+d]); i += d
    V.append(xs[i:i+d]); i += d
    q = xs[i:i+d]
    scale = math.sqrt(d)
    scores = [sum(q[j] * k[j] for j in range(d)) / scale for k in K]
    m = max(scores)
    ex = [math.exp(s - m) for s in scores]
    z = sum(ex)
    w = [e / z for e in ex]
    ctx = [sum(w[r] * V[r][j] for r in range(len(V))) for j in range(d)]
    print(" ".join(f"{v:.6f}" for v in ctx))
if __name__ == "__main__":
    main()
