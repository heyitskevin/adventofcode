def readfile():
    arr = []
    with open("input.txt") as f:
        for ln in f.readlines():
            arr.append(list(ln.strip()))

    return arr

def checker(grid):
    eight_dirs = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    rolls = 0
    for r_ix in range(len(grid)):
        for c_ix in range(len(grid[0])):
            if grid[r_ix][c_ix] == '@':
                adj = 0
                for rr, cc in eight_dirs:
                    n_r = r_ix + rr
                    n_c = c_ix + cc
                    if 0 <= n_r < len(grid) and 0 <= n_c < len(grid[0]):
                        if grid[n_r][n_c] == '@':
                            adj += 1
                if adj < 4:
                    rolls += 1
    return rolls
        

def main():
    a = checker(readfile())

    return a

print(main())