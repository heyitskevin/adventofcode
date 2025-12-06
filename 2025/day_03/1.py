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
        for left in range(len(b)):
            for right in range(left + 1, len(b)):
                m = max(m, int(f"{b[left]}{b[right]}"))
        max_jolt += m
    return max_jolt


print(main())