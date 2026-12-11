import sys
from collections import deque
def main():
    lines = [ln.rstrip('\n') for ln in sys.stdin.read().splitlines() if ln.strip()]
    R, C = map(int, lines[0].split())
    g = lines[1:1+R]
    sr = sc = er = ec = 0
    for r in range(R):
        for c in range(C):
            if g[r][c] == 'S': sr, sc = r, c
            if g[r][c] == 'E': er, ec = r, c
    q = deque([(sr, sc, 0)])
    seen = {(sr, sc)}
    while q:
        r, c, d = q.popleft()
        if (r, c) == (er, ec):
            print(d)
            return
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr, nc = r+dr, c+dc
            if 0 <= nr < R and 0 <= nc < C and g[nr][nc] != '#' and (nr, nc) not in seen:
                seen.add((nr, nc))
                q.append((nr, nc, d+1))
    print(-1)
if __name__ == '__main__':
    main()
