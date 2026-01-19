from functools import reduce
CHARA_BLOCK = "X"

def transposereadfile():
    arr = []
    with open("input.txt") as f:
        for ln in f.readlines():
            arr.append(ln.replace("\n", "").replace(" ", CHARA_BLOCK))
    
    tpose = [[arr[j][i] for j in range(len(arr))] for i in range(len(arr[0]))]
    tpose.append([CHARA_BLOCK for _ in range(len(tpose))]) # synthetic buffer
    zeros = []
    for ix, v in enumerate(tpose):
        allzero = True
        for vv in v:
            if vv != CHARA_BLOCK:
                allzero = False
                break
        if allzero:
            zeros.append(ix)
    splits = []
    prev = 0
    for zix in zeros:
        spl, _ = tpose[prev:zix], tpose[zix+1:]
        prev = zix + 1
        splits.append(spl)
    
    return splits

def find_op(op_row):
    for e in op_row:
        if e != CHARA_BLOCK:
            return e
    raise Exception("couldnt find op")

def construct_block(block):
    left_to_right_numbers = []
    for b in block:
        left_to_right_numbers.append(int("".join(b[:-1]).replace(CHARA_BLOCK, "")))
    return left_to_right_numbers


def main():
    a = readfile()
    trans = transposereadfile()
    res = 0
    for block in trans:
        bb = construct_block(block)
        op = find_op([b[-1] for b in block])
        if op == "+":
            res += sum(bb)
        else:
            res += reduce(lambda x, y: x*y, bb, 1)
    
    return res


print(main())