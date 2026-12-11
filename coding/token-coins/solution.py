import sys
def main():
    xs = list(map(int, sys.stdin.read().split()))
    amount, coins = xs[0], xs[2:]
    INF = 10**9
    dp = [INF]*(amount+1)
    dp[0] = 0
    for x in range(1, amount+1):
        for c in coins:
            if c <= x and dp[x-c] + 1 < dp[x]:
                dp[x] = dp[x-c] + 1
    print(-1 if dp[amount] >= INF else dp[amount])
if __name__ == '__main__':
    main()
