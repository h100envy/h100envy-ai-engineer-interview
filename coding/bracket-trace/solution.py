import sys
def main():
    s = sys.stdin.read().strip()
    pair = {')':'(', ']':'[', '}':'{'}
    st = []
    ok = True
    for ch in s:
        if ch in '([{':
            st.append(ch)
        elif ch in pair:
            if not st or st.pop() != pair[ch]:
                ok = False
                break
        else:
            ok = False
            break
    print(1 if ok and not st else 0)
if __name__ == '__main__':
    main()
