import sys
def main():
    xs = list(map(int, sys.stdin.read().split()))
    beam, steps, vocab = xs[0], xs[1], xs[2]
    table = xs[3:]
    hyps = [([], 0)]
    for t in range(steps):
        nxt = []
        row = table[t*vocab:(t+1)*vocab]
        for seq, sc in hyps:
            for tok, add in enumerate(row):
                nxt.append((seq + [tok], sc + add))
        nxt.sort(key=lambda h: (-h[1], h[0]))
        hyps = nxt[:beam]
    print(" ".join(map(str, hyps[0][0])))
if __name__ == "__main__":
    main()
