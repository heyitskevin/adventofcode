def readfile():
    lights, buttons, jolts = [], [], []
    with open("input.txt") as f:
        for ln in f.readlines():
            arr = ln.strip().split(' ')
            bb = []
            for i in arr:
                if "[" in i:
                    lights.append(i[1:-1])
                elif "(" in i:
                    bb.append([int(x) for x in i[1:-1].split(',')])
                elif "{" in i:
                    jolts.append([int(x) for x in i[1:-1].split(',')])
            buttons.append(bb)
    return lights, buttons, jolts

def toggle(s, btn):
    s = list(s)
    for s_ix in btn:
        if s[s_ix] == ".":
            s[s_ix] = "#"
        else:
            s[s_ix] = "."
    return "".join(s)

def main():
    l, b, j = readfile()
    p = 0
    for ix in range(len(l)):
        ll = l[ix]
        bb = b[ix]
        a = ["." * len(ll)]
        presses = 0
        while True:
            aa = []
            for ix, tog in enumerate(bb):
                for t in a:
                    aa.append(toggle(t, tog))
            presses += 1
            a = aa
            if any([x == ll for x in aa]):
                p += presses
                break
    return p



print(main())