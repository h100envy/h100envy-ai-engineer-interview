import sys
def main():
    lines = [ln for ln in sys.stdin.read().splitlines() if ln.strip()]
    k, n = map(int, lines[0].split())
    rows = []
    for i in range(n):
        x, y, lab = lines[1+i].split()
        rows.append((float(x), float(y), int(lab), i))
    qx, qy = map(float, lines[1+n].split())
    rows.sort(key=lambda r: ((r[0]-qx)**2 + (r[1]-qy)**2, r[3]))
    from collections import Counter
    cnt = Counter(r[2] for r in rows[:k])
    best = max(cnt.items(), key=lambda kv: (kv[1], -kv[0]))[0]
    print(best)
if __name__ == "__main__":
    main()
