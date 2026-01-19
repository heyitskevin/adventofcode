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
    idr, ing = readfile()
    fresh = 0
    for i in ing:
        for l, r in idr:
            if l <= i <= r:
                fresh += 1
                break
    return fresh

print(main())