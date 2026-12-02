def readfile():
    res = []
    with open("input.txt") as f:
        for ln in f.readlines():
            res.append(int(ln.strip()))
    return res

def main():
    a = readfile()
    cn = {}
    for e in a:
        if e in cn:
            cn[e] += 1
        else:
            cn[e] = 1
    
    s = sorted(cn, key=lambda x: cn[x])
    ss = s[-3:]
    res = 1
    print(ss)
    for i in ss:
        res *= i
    return res

print(main())