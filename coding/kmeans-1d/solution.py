import sys
def main():
    xs = list(map(float, sys.stdin.read().split()))
    k, n = int(xs[0]), int(xs[1])
    pts = xs[2:2+n]
    cen = xs[2+n:2+n+k]
    groups = [[] for _ in range(k)]
    for p in pts:
        j = min(range(k), key=lambda t: (abs(p - cen[t]), t))
        groups[j].append(p)
    out = []
    for j in range(k):
        out.append(sum(groups[j]) / len(groups[j]) if groups[j] else cen[j])
    print(" ".join(f"{v:.6f}" for v in out))
if __name__ == "__main__":
    main()
