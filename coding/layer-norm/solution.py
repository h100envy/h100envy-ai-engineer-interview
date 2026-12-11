import sys, math
def main():
    xs = list(map(float, sys.stdin.read().split()))
    a = xs[1:]
    n = len(a)
    mu = sum(a) / n
    var = sum((x - mu) ** 2 for x in a) / n
    den = math.sqrt(var + 1e-5)
    print(" ".join(f"{(x-mu)/den:.6f}" for x in a))
if __name__ == "__main__":
    main()
