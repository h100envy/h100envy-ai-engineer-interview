import sys, math
def main():
    pos, d = map(int, sys.stdin.read().split())
    out = []
    for i in range(d // 2):
        ang = pos / (10000 ** (2 * i / d))
        out.append(math.sin(ang))
        out.append(math.cos(ang))
    print(" ".join(f"{v:.6f}" for v in out))
if __name__ == "__main__":
    main()
