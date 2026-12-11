import sys, math
def main():
    xs = list(map(float, sys.stdin.read().split()))
    p = xs[1:]
    nll = -sum(math.log(v) for v in p) / len(p)
    print(f"{math.exp(nll):.6f}")
if __name__ == "__main__":
    main()
