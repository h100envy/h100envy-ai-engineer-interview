import sys
def main():
    xs = list(map(int, sys.stdin.read().split()))
    n, q = xs[0], xs[1]
    a = xs[2:2+n]
    pref = [0]
    for v in a: pref.append(pref[-1] + v)
    out = []
    i = 2+n
    for _ in range(q):
        L, R = xs[i], xs[i+1]; i += 2
        out.append(str(pref[R+1] - pref[L]))
    print("\n".join(out))
if __name__ == '__main__':
    main()
