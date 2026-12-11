import sys, math
def main():
    x, y, pos, i, d = sys.stdin.read().split()
    x, y, pos, i, d = float(x), float(y), float(pos), int(i), int(d)
    theta = pos / (10000 ** (2 * i / d))
    c, s = math.cos(theta), math.sin(theta)
    print(f"{x*c - y*s:.6f} {x*s + y*c:.6f}")
if __name__ == "__main__":
    main()
