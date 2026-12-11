import sys
def main():
    xs = list(map(int, sys.stdin.read().split()))
    n, m = xs[0], xs[1]
    i = 2
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u, v, w = xs[i], xs[i+1], xs[i+2]; i += 3
        adj[u].append((v, w)); adj[v].append((u, w))
    src, dst = xs[i], xs[i+1]
    INF = 10**18
    dist = [INF]*n
    dist[src] = 0
    used = [False]*n
    for _ in range(n):
        u = -1
        for j in range(n):
            if not used[j] and (u < 0 or dist[j] < dist[u]):
                u = j
        if u < 0 or dist[u] >= INF: break
        used[u] = True
        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    print(-1 if dist[dst] >= INF else dist[dst])
if __name__ == '__main__':
    main()
