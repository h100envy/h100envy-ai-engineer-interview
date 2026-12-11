import sys
def main():
    lines = [ln for ln in sys.stdin.read().splitlines() if ln.strip() != ""]
    toks = lines[0].split()
    m = int(lines[1])
    for r in range(m):
        a, b = lines[2+r].split()
        nxt = []
        i = 0
        while i < len(toks):
            if i + 1 < len(toks) and toks[i] == a and toks[i+1] == b:
                nxt.append(a + b)
                i += 2
            else:
                nxt.append(toks[i])
                i += 1
        toks = nxt
    print(" ".join(toks))
if __name__ == "__main__":
    main()
