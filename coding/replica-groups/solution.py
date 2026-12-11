import sys
def main():
    xs = list(map(int, sys.stdin.read().split()))
    n, m = xs[0], xs[1]
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    groups = n
    i = 2
    for _ in range(m):
        a, b = find(xs[i]), find(xs[i+1]); i += 2
        if a != b:
            parent[a] = b
            groups -= 1
    print(groups)
if __name__ == '__main__':
    main()
