import matplotlib.pyplot as plt
import math
import itertools

def readfile():
    arr = []
    rmax, cmax = 0, 0
    with open("input.txt") as f:
        for ln in f.readlines():
            col, row = ln.strip().split(',') # 0-index
            rmax = max(int(row), rmax)
            cmax = max(int(col), cmax)
            arr.append((int(col), int(row)))
    return arr, rmax, cmax

def main():
    squares, _, __ = readfile()
    area = 0
    for (c1, r1), (c2, r2) in itertools.combinations(squares, 2): # pick two points as vertexes
        rmin, rmax = min(r1, r2), max(r1, r2)
        cmin, cmax = min(c1, c2), max(c1, c2)
        for test1, test2 in itertools.pairwise(squares):
            # any side of rectangle intersects with any pair of connected tests, invalid
            # inclusive okay
            t1c, t1r = test1
            t2c, t2r = test2
            # if segment inside bounding box then false
            if t1c == t2c: # vertical
                # if vertical segment is not above or below bounding box it's in it
                if cmin < t1c < cmax:
                    if not ((t1r >= rmax and t2r >= rmax) or (t1r <= rmin and t2r <= rmin)):
                        break
            else:
                if rmin < t1r < rmax:
                    if not ((t1c >= cmax and t2c>= cmax) or (t1c <= cmin and t2c <= cmin)):
                        break
        else:
            area = max(area, (abs(rmax - rmin) + 1) * (abs(cmax - cmin) + 1))
    return area


print(main())
