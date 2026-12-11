import sys, math
def main():
    th, g, m, v, t, lr, b1, b2, eps = map(float, sys.stdin.read().split())
    t = int(t)
    m = b1 * m + (1 - b1) * g
    v = b2 * v + (1 - b2) * g * g
    mhat = m / (1 - b1 ** t)
    vhat = v / (1 - b2 ** t)
    th = th - lr * mhat / (math.sqrt(vhat) + eps)
    print(f"{th:.6f} {m:.6f} {v:.6f}")
if __name__ == "__main__":
    main()
