import sys
def main():
    xs = list(map(int, sys.stdin.read().split()))
    n, target, a = xs[0], xs[1], xs[2:]
    lo, hi = 0, n
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] < target: lo = mid + 1
        else: hi = mid
    print(-1 if lo == n else lo)
if __name__ == '__main__':
    main()
