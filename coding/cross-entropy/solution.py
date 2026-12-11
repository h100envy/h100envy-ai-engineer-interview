import sys, math
def main():
    xs = sys.stdin.read().split()
    n = int(xs[0])
    p = list(map(float, xs[1:1+n]))
    y = int(xs[1+n])
    print(f"{-math.log(p[y]):.6f}")
if __name__ == "__main__":
    main()
