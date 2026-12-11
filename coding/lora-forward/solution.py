import sys
def main():
    xs = list(map(float, sys.stdin.read().split()))
    din, dout, r = int(xs[0]), int(xs[1]), int(xs[2])
    i = 3
    x = xs[i:i+din]; i += din
    W = xs[i:i+dout*din]; i += dout*din
    A = xs[i:i+r*din]; i += r*din
    B = xs[i:i+dout*r]
    ax = []
    for row in range(r):
        ax.append(sum(A[row*din+c] * x[c] for c in range(din)))
    y = []
    for row in range(dout):
        wx = sum(W[row*din+c] * x[c] for c in range(din))
        bax = sum(B[row*r+k] * ax[k] for k in range(r))
        y.append(wx + bax)
    print(" ".join(f"{v:.6f}" for v in y))
if __name__ == "__main__":
    main()
