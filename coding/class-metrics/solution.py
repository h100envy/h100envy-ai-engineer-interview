import sys
def main():
    lines = [ln for ln in sys.stdin.read().splitlines() if ln.strip()]
    n = int(lines[0])
    tp = fp = fn = 0
    for line in lines[1:1+n]:
        pred, lab = map(int, line.split())
        if pred == 1 and lab == 1: tp += 1
        elif pred == 1 and lab == 0: fp += 1
        elif pred == 0 and lab == 1: fn += 1
    prec = tp / (tp + fp) if tp + fp else 0.0
    rec = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
    print(f"{prec:.6f} {rec:.6f} {f1:.6f}")
if __name__ == "__main__":
    main()
