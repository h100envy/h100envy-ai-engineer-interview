import sys
def main():
    lines = [ln for ln in sys.stdin.read().splitlines() if ln.strip()]
    n, W = map(int, lines[0].split())
    dp = [0]*(W+1)
    for line in lines[1:1+n]:
        val, wt = map(int, line.split())
        if wt > W: continue
        for c in range(W, wt-1, -1):
            if dp[c-wt] + val > dp[c]:
                dp[c] = dp[c-wt] + val
    print(dp[W])
if __name__ == '__main__':
    main()
