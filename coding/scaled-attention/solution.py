import sys, math
def main():
    xs = list(map(float, sys.stdin.read().split()))
    n, d = int(xs[0]), int(xs[1])
    i = 2
    def take():
        nonlocal i
        rows = []
        for _ in range(n):
            rows.append(xs[i:i+d]); i += d
        return rows
    Q, K, V = take(), take(), take()
    scale = math.sqrt(d)
    out = []
    for qi in range(n):
        scores = []
        for kj in range(n):
            dot = sum(Q[qi][t] * K[kj][t] for t in range(d))
            scores.append(dot / scale)
        m = max(scores)
        ex = [math.exp(s - m) for s in scores]
        z = sum(ex)
        w = [e / z for e in ex]
        for t in range(d):
            out.append(sum(w[j] * V[j][t] for j in range(n)))
    print(" ".join(f"{v:.6f}" for v in out))
if __name__ == "__main__":
    main()
