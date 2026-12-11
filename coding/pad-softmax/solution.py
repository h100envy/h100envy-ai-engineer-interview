import sys, math
def main():
    xs = list(map(float, sys.stdin.read().split()))
    n = int(xs[0])
    scores = xs[1:1+n]
    mask = xs[1+n:1+2*n]
    a = [scores[i] if mask[i] >= 1 else -1e9 for i in range(n)]
    m = max(a)
    ex = [math.exp(s - m) for s in a]
    z = sum(ex)
    print(" ".join(f"{v/z:.6f}" for v in ex))
if __name__ == "__main__":
    main()
