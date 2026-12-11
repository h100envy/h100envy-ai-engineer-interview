import sys
def main():
    a = list(map(int, sys.stdin.read().split()))[1:]
    best = [1]*len(a)
    for i in range(len(a)):
        for j in range(i):
            if a[j] < a[i] and best[j] + 1 > best[i]:
                best[i] = best[j] + 1
    print(max(best))
if __name__ == '__main__':
    main()
