import sys
def main():
    xs = list(map(int, sys.stdin.read().split()))
    n, k, a = xs[0], xs[1], xs[2:]
    a.sort(reverse=True)
    print(a[k-1])
if __name__ == '__main__':
    main()
