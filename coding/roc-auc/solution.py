import sys
def main():
    lines = [ln for ln in sys.stdin.read().splitlines() if ln.strip()]
    n = int(lines[0])
    rows = []
    for line in lines[1:1+n]:
        s, y = line.split()
        rows.append((float(s), int(y)))
    pos = [s for s, y in rows if y == 1]
    neg = [s for s, y in rows if y == 0]
    if not pos or not neg:
        print("0.000000")
        return
    wins = 0.0
    for p in pos:
        for q in neg:
            if p > q: wins += 1
            elif p == q: wins += 0.5
    print(f"{wins / (len(pos)*len(neg)):.6f}")
if __name__ == "__main__":
    main()
