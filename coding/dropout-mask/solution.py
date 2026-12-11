import sys
def main():
    xs = list(map(float, sys.stdin.read().split()))
    seed, keep, n = int(xs[0]), int(xs[1]), int(xs[2])
    vals = xs[3:3+n]
    state = seed & 0x7fffffff
    scale = 1000.0 / keep
    out = []
    for v in vals:
        state = (1664525 * state + 1013904223) & 0x7fffffff
        if state % 1000 < keep:
            out.append(v * scale)
        else:
            out.append(0.0)
    print(" ".join(f"{v:.6f}" for v in out))
if __name__ == "__main__":
    main()
