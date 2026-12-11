import sys, math
def main():
    xs = list(map(float, sys.stdin.read().split()))
    a = xs[1:]
    m = max(a)
    ex = [math.exp(x - m) for x in a]
    s = sum(ex)
    print(" ".join(f"{v/s:.6f}" for v in ex))
if __name__ == "__main__":
    main()
