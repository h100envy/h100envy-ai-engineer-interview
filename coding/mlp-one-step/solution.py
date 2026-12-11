import sys
def main():
    x1, x2, y, w11, w12, w21, w22, b1, b2, v1, v2, c, lr = map(float, sys.stdin.read().split())
    z1 = w11 * x1 + w12 * x2 + b1
    z2 = w21 * x1 + w22 * x2 + b2
    h1 = z1 if z1 > 0 else 0.0
    h2 = z2 if z2 > 0 else 0.0
    pred = v1 * h1 + v2 * h2 + c
    d = pred - y
    g_v1, g_v2, g_c = d * h1, d * h2, d
    dh1, dh2 = d * v1, d * v2
    g1 = dh1 if z1 > 0 else 0.0
    g2 = dh2 if z2 > 0 else 0.0
    w11 -= lr * g1 * x1; w12 -= lr * g1 * x2; b1 -= lr * g1
    w21 -= lr * g2 * x1; w22 -= lr * g2 * x2; b2 -= lr * g2
    v1 -= lr * g_v1; v2 -= lr * g_v2; c -= lr * g_c
    vals = [w11, w12, w21, w22, b1, b2, v1, v2, c]
    print(" ".join(f"{v:.6f}" for v in vals))
if __name__ == "__main__":
    main()
