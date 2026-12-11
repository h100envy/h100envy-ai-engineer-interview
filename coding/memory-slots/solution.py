import sys
def main():
    xs = list(map(int, sys.stdin.read().split()))
    if not xs or xs[0] == 0:
        print(0)
        return
    a = xs[1:]
    prev, cur = 0, 0
    for x in a:
        prev, cur = cur, max(cur, prev + x)
    print(cur)
if __name__ == '__main__':
    main()
