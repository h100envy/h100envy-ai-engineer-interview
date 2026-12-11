import sys
def main():
    xs = list(map(int, sys.stdin.read().split()))
    n, m = xs[0], xs[1]
    adj = [[] for _ in range(n)]
    indeg = [0]*n
    i = 2
    for _ in range(m):
        u, v = xs[i], xs[i+1]; i += 2
        adj[u].append(v); indeg[v] += 1
    ready = [j for j in range(n) if indeg[j] == 0]
    order = []
    while ready:
        ready.sort()
        u = ready.pop(0)
        order.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                ready.append(v)
    if len(order) < n: print(-1)
    else: print(" ".join(map(str, order)))
if __name__ == '__main__':
    main()
