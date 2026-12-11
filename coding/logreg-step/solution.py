import sys, math
def main():
    x1, x2, y, w1, w2, b, lr = map(float, sys.stdin.read().split())
    z = w1 * x1 + w2 * x2 + b
    p = 1 / (1 + math.exp(-z))
    g = p - y
    w1 -= lr * g * x1
    w2 -= lr * g * x2
    b -= lr * g
    print(f"{w1:.6f} {w2:.6f} {b:.6f}")
if __name__ == "__main__":
    main()
