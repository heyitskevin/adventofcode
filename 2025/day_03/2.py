def readfile():
    banks = []
    with open('input.txt') as f:
        for ln in f.readlines():
            banks.append(ln.strip())
    return banks


def main():
    max_jolt = 0
    banks = readfile()

    for b in banks:
        m = 0