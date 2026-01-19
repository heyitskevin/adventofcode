def readfile():
    ingredients = []
    idranges = []
    with open("input.txt") as f:
        for ln in f.readlines():
            if "-" in ln.strip():
                l, r = ln.strip().split("-")
                idranges.append((int(l), int(r)))
            elif ln != "\n":
                ingredients.append(int(ln.strip()))
    return idranges, ingredients


def main():
    idr, _ = readfile()
    
    ranges_to_arrange = sorted(idr, key= lambda x: x[0])
    arranged = []
    while ranges_to_arrange:
        new_ranges = []
        for rleft, rright in ranges_to_arrange:
            updated = False
            for ix, v in enumerate(arranged):
                vl, vr = v
                nl, nr = None, None
                if vl <= rleft <= vr:
                    nl, nr = vl, max(vr, rright)
                elif vl <= rright <= vr:
                    nl, nr = min(vl, rleft), vr
                if nl is not None and nr is not None:
                    arranged[ix] = (nl, nr)
                    updated = True
            if not updated:
                new_ranges.append((rleft, rright))
                arranged.append((rleft, rright))
        ranges_to_arrange = new_ranges
    tot = 0
    for l, r in arranged:
        tot += (r - l) + 1
    
    return tot


print(main())