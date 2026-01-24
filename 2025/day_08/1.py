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
    
    for _ in range(1000):
        m  = distances.pop(0)
        circuits[m[0]].add(m[1])
        circuits[m[1]].add(m[0])
        
    # Make connections, then traverse each connection 
    circuit_lengths = []
    while len(circuits) > 0:
        visited = set()
            # traverse

        q = [list(circuits)[0]]
        while q:
            nxt = q.pop(0)
            if nxt not in visited:
                visited.add(nxt)
                for c in circuits[nxt]:
                    q.append(c)
        for v in visited:
            circuits.pop(v)
        circuit_lengths.append(len(visited))

    sc = sorted(circuit_lengths, reverse=True)
    mult = 1
    for ix in range(3):
        mult *= sc[ix]
    return mult


print(main())