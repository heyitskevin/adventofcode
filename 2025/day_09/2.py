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