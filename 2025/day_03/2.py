def readfile():
    banks = []
    with open('input.txt') as f:
        for ln in f.readlines():
            banks.append(ln.strip())
    return banks


def compute_max_joltage(bank_string):
    res = ""
    nums = "9876543210"
    threshold = 12
    lookup = {}
    for ix, val in enumerate(bank_string):
        if val in lookup:
            lookup[val].append(ix)
        else:
            lookup[val] = [ix]
    
    prev_loc = -1
    for ix in range(threshold):
        for n in nums:
            if n in lookup:
                updated = False
                for vix, v in enumerate(lookup[n]):
                    if len(bank_string) - v >= threshold - len(res) and v > prev_loc:
                        res += n
                        updated = True
                        prev_loc = v
                        break
                if updated:
                    break
    return res

                
        


def main():
    max_jolt = 0
    banks = readfile()
    for b in banks:
        max_jolt += int(compute_max_joltage(b))
    return max_jolt

print(main())