def readfile():
    grid = []
    with open("input.txt") as f:
        for ln in f.readlines():
            grid.append(list(ln.strip()))
    return grid



def traverse(grid, start_col):
    data = [0 if g != "S" else 1 for g in grid[0]]
    
    for row in grid[1:]:
        for ix, v in enumerate(data):
            if row[ix] == '^': # split
                data[ix - 1] += v
                data[ix + 1] += v
                data[ix] = 0
    return sum(data)


def main():
    grid = readfile()
    start_col = 0
    for ix, v in enumerate(grid[0]):
        if v == "S":
            start_col = ix

    return traverse(grid, start_col)


print(main())