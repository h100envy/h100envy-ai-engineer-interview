import sys, math
def main():
    xs = list(map(float, sys.stdin.read().split()))
    d = int(xs[0])
    a, b = xs[1:1+d], xs[1+d:]
    na = math.sqrt(sum(v*v for v in a))
    nb = math.sqrt(sum(v*v for v in b))
    if na == 0 or nb == 0:
        print("0.000000")
    else:
        dot = sum(a[i]*b[i] for i in range(d))
        print(f"{dot/(na*nb):.6f}")
if __name__ == "__main__":
    main()
