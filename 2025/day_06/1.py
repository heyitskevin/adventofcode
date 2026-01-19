def readfile():
    arr = []
    with open("input.txt") as f:
        for ln in f.readlines():
            a = []
            for v in ln.strip().split(" "):
                if v:
                    try:
                        v = int(v)
                    except Exception:
                        v = v
                    a.append(v)
            arr.append(a)
    return arr


def main():
    a = readfile()
    tot = 0
    for cix in range(len(a[0])):
        operation = a[-1][cix]
        vv = 0
        if operation == "*":
            vv = 1
            for r in a[:-1]:
                vv *= r[cix]
        elif operation == "+":
            for r in a[:-1]:
                vv += r[cix]
        tot += vv
    return tot


print(main())