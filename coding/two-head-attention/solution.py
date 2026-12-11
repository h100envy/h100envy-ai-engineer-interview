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
    hd = d // 2
    scale = math.sqrt(hd)
    out = []
    for qi in range(n):
        heads = []
        for h in range(2):
            sl = slice(h * hd, (h + 1) * hd)
            scores = []
            for kj in range(n):
                dot = sum(Q[qi][sl][t] * K[kj][sl][t] for t in range(hd))
                scores.append(dot / scale)
            m = max(scores)
            ex = [math.exp(s - m) for s in scores]
            z = sum(ex)
            w = [e / z for e in ex]
            ctx = [sum(w[j] * V[j][sl][t] for j in range(n)) for t in range(hd)]
            heads.append(ctx)
        out.extend(heads[0])
        out.extend(heads[1])
    print(" ".join(f"{v:.6f}" for v in out))
if __name__ == "__main__":
    main()
