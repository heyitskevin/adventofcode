import math

def readfile():
    coords = []
    with open("input.txt") as f:
        for ln in f.readlines():
            coords.append(tuple([int(x) for x in ln.strip().split(',')]))
    return coords


def dist(c1, c2):
    return math.sqrt(sum([(c2[i] -  c1[i])**2 for i in range(len(c1))]))


def main():
    co = readfile()
    distances = []
    circuits = {k: set() for k in co}
    dvis = set()
    for c in co:
        for cc in co:
            if c != cc and (c, cc) not in dvis:
                distances.append((c, cc, dist(c, cc)))
                dvis.add((c, cc))
                dvis.add((cc, c))
    distances = sorted(distances, key=lambda x: x[2])
    print("dist", len(distances))
    for m in distances:
        circuits[m[0]].add(m[1])
        circuits[m[1]].add(m[0])
        # make connection then traverse
        visited = set()
        q = [m[0]]
        while q:
            n = q.pop(0)
            if n not in visited:
                visited.add(n)
                for c in circuits[n]:
                    q.append(c)
        if len(visited) == len(co):
            return m[0][0] * m[1][0]
        
    return -1


print(main())