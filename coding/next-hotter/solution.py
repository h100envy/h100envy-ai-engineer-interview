import sys
def main():
    a = list(map(int, sys.stdin.read().split()))[1:]
    ans = [-1]*len(a)
    st = []
    for i, x in enumerate(a):
        while st and a[st[-1]] < x:
            ans[st.pop()] = x
        st.append(i)
    print(" ".join(map(str, ans)))
if __name__ == '__main__':
    main()
