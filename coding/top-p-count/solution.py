import sys
def main():
    xs = list(map(float, sys.stdin.read().split()))
    p = xs[0] / 1000.0
    probs = xs[2:]
    acc = 0.0
    for i, v in enumerate(probs):
        acc += v
        if acc + 1e-12 >= p:
            print(i + 1)
            return
    print(len(probs))
if __name__ == "__main__":
    main()
