# Count translation classes of "simple cube chains" in Z^4: site sets X that are the union
# of j unit 3-cubes c_1..c_j, consecutive cubes sharing a square, |X| = 4j+4, with exactly
# 5j+1 induced plaquettes, exactly j complete 3-cubes, and consecutive seams distinct. Integers only.
import sys, itertools
E = [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]
def add(a,b): return (a[0]+b[0],a[1]+b[1],a[2]+b[2],a[3]+b[3])
def sub(a,b): return (a[0]-b[0],a[1]-b[1],a[2]-b[2],a[3]-b[3])
def cube(base, omit):
    ax = [i for i in range(4) if i != omit]
    return frozenset(add(base, tuple(sum(E[a][k]*e for a,e in zip(ax,bits)) for k in range(4)))
                     for bits in itertools.product((0,1), repeat=3))
def neighbours(base, omit):
    # cubes sharing a square with cube(base, omit): 6 faces, 3 other cubes each
    ax = [i for i in range(4) if i != omit]
    res = []
    for a in ax:                      # face normal a (within the cube), two sides
        for side in (0,1):
            fb = add(base, tuple(E[a][k]*side for k in range(4)))   # face base, spans ax minus a
            # other cubes containing this face: omit'=omit shifted along a; omit'=a shifted +-omit dir
            res.append((sub(fb, E[a]) if side == 0 else fb, omit))  # straight continuation
            res.append((fb, a))                                      # turn into +omit direction
            res.append((sub(fb, E[omit]), a))                        # turn into -omit direction
    return res
def nfaces(X):
    n = 0
    for x in X:
        for i in range(4):
            for j in range(i+1,4):
                if add(x,E[i]) in X and add(x,E[j]) in X and add(add(x,E[i]),E[j]) in X: n += 1
    return n
def ncubes(X):
    n = 0
    for x in X:
        for om in range(4):
            if cube(x, om) <= X: n += 1
    return n
def canon(X):
    m = tuple(min(p[k] for p in X) for k in range(4))
    return frozenset(sub(p, m) for p in X)
def count(J):
    found = [set() for _ in range(J+1)]
    books = [set() for _ in range(J+2)]
    def rec(X, last, j, seam=None):
        if nfaces(X) == 5*j+1 and ncubes(X) == j:
            found[j].add(canon(X))
        # an extra face or cube can never be removed by adding sites: prune
        else:
            return
        if j == J: return
        for nb in neighbours(*last):
            c = cube(*nb)
            Y = X | c
            if len(Y) == len(X)+4:
                sm = c & cube(*last)
                if sm == seam:
                    books[j+1].add(canon(Y)) if nfaces(Y) == 5*(j+1)+1 else None
                    continue
                rec(Y, nb, j+1, sm)
    for om in range(4):
        rec(cube((0,0,0,0), om), ((0,0,0,0), om), 1)
    print('sets rejected for a repeated seam (book-type), by j:', [len(b) for b in books[1:J+1]])
    return [len(s) for s in found[1:]]
if __name__ == "__main__":
    J = int(sys.argv[1])
    print("chain classes per site, j = 1..%d:" % J, count(J))
