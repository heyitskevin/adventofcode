def readfile():
    grid = []
    with open("input.txt") as f:
        for ln in f.readlines():
            grid.append(list(ln.strip()))
    return grid

def traverse(grid, start_col, start_row):
    max_col = len(grid[0])
    max_row = len(grid)
    tach_cols = {start_col}
    splits = 0
    for r_ix in range(max_row - 1):
        new_tach = set()
        for tachyon in tach_cols:
            next_node = grid[r_ix + 1][tachyon]
            if next_node == '^':
                left_split, right_split = tachyon - 1, tachyon + 1
                splits += 1
                if 0 <= left_split < max_col:
                    new_tach.add(left_split)
                if 0 <= right_split < max_col:
                    new_tach.add(right_split)
            else:
                new_tach.add(tachyon)
        tach_cols = new_tach
    return len(tach_cols), splits


def main():
    grid = readfile()
    start_col = 0
    for ix, v in enumerate(grid[0]):
        if v == "S":
            start_col = ix

    return traverse(grid, start_col, 0)


print(main())
