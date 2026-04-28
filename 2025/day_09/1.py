def readfile():
    arr = []
    with open("input.txt") as f:
        for ln in f.readlines():
            col, row = ln.strip().split(',') # 0-index
            arr.append((int(col), int(row)))
    return arr

def main():
    squares = readfile()
    area = 0
    for first in squares:
        for second in squares:
            fcol, frow = first
            scol, srow = second
            diff_col = abs(fcol - scol) + 1
            diff_row = abs(frow - srow) + 1

            area = max(area, diff_col * diff_row)
    return area

print(main())