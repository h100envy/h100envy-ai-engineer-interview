import sys
def main():
    lines = [ln for ln in sys.stdin.read().splitlines() if ln.strip()]
    n = int(lines[0]) if lines else 0
    segs = []
    for line in lines[1:1+n]:
        l, r = map(int, line.split())
        segs.append([l, r])
    segs.sort()
    out = []
    for l, r in segs:
        if not out or out[-1][1] < l:
            out.append([l, r])
        elif r > out[-1][1]:
            out[-1][1] = r
    print("\n".join(f"{l} {r}" for l, r in out))
if __name__ == '__main__':
    main()
