"""Second derivation of OA60 finite bounds, standard Python 3 without -O.

Same family, separate context (OpenAI GPT-6.3 Astra max, critic60).
The OA60 draft and replay were visible. No independent standing. This program
uses unrestricted adjacency moments, backtrack polynomials and removal of
cyclic tails. It counts BOTH even labels instead of dropping one colour.
It neither imports OA60 nor certifies the Haar or polymer arguments.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product


def shifted(x, y, factor=1):
    return tuple(a+factor*b for a, b in zip(x, y))


def reduced(x):
    return tuple(t % 2 for t in x)


ZERO = (0,)*4
E = [tuple(int(i == j) for j in range(4)) for i in range(4)]
V = list(product(range(2), repeat=4))
masks = [ZERO, (1,1,0,0), (1,0,1,0), (0,1,1,0)]


def atlas(code):
    # Store the residue table by direction and base, then generate all
    # adjacency displacements from the 96 representative plaquettes.
    colour = {}
    for x in V:
        for m, v in enumerate(masks):
            index = sum((a ^ b) * (2**i) for i, (a,b) in enumerate(zip(x, v)))
            axis = int(code[index])
            assert (x, axis) not in colour
            colour[x, axis] = m
    assert len(colour) == 64
    for (x, i), c in colour.items():
        assert c == colour[reduced(shifted(x, E[i])), i]
    moves = defaultdict(list)
    equations = []
    for x in V:
        for i, j in combinations(range(4), 2):
            sides = [(x, i, 0), (x, j, 1), (shifted(x, E[j]), i, 1),
                     (shifted(x, E[i]), j, 0)]
            sides.sort(key=lambda z: colour[reduced(z[0]), z[1]])
            assert [colour[reduced(y), a] for y,a,_ in sides] == list(range(4))
            a, b, c, f = sides
            equations.append(((reduced(a[0]),a[1]), (reduced(b[0]),b[1]), 1 ^ a[2] ^ b[2]))
            for u, w in ((a,b), (b,a)):
                moves[reduced(u[0]), u[1]].append(
                    tuple((shifted(y,u[0],-1), axis) for y,axis,_ in (w,c,f)))
    assert len(moves) == 32
    assert all(len(row) == len({v[0] for v in row}) == 6 for row in moves.values())
    return colour, moves, equations


def consistent(equations):
    # Binary elimination, independent of any spanning-tree convention.
    rows = {}
    for a,b,rhs in equations:
        line = {a,b}
        while line:
            v = min(line)
            if v not in rows:
                rows[v] = (line, rhs)
                break
            line = line ^ rows[v][0]
            rhs ^= rows[v][1]
        if not line and rhs:
            return False
    return True


def symmetry(colour):
    seen = {u:set() for u in colour}
    for perm in permutations(range(4)):
        inv = [perm.index(i) for i in range(4)]
        for offset in V:
            transform = {(x,i):(tuple(x[perm[k]] ^ offset[k] for k in range(4)), inv[i])
                         for (x,i) in colour}
            images = {(colour[a], colour[b]) for a,b in transform.items()}
            if len(images) == 4 and all(i//2 == j//2 for i,j in images):
                for a,b in transform.items():
                    seen[a].add(b)
    assert all(len(z) == 32 for z in seen.values())


def moments(graph, radius, both):
    # For signed adjacency A multiply each traversed edge by one commuting
    # involution per external label. [empty] (A^(2r))_oo is the sum of
    # squared counts at all (endpoint, parity) after r unrestricted steps.
    # The label indices are coordinates of actual links, never just residues.
    values = {0:1}
    layer = {((ZERO,0), ()):1}
    cache = {}
    ids = {}
    for j in range(1, radius+1):
        nxt = defaultdict(int)
        for (vertex, odd), count in layer.items():
            if vertex not in cache:
                x, i = vertex
                row = []
                for triple in graph[reduced(x), i]:
                    y, c, f = [(shifted(x, d), a) for d,a in triple]
                    key = {ids.setdefault(z,len(ids)) for z in (c,f)} if both else None
                    row.append((y,key))
                cache[vertex] = row
            for y, key in cache[vertex]:
                parity = tuple(sorted(set(odd) ^ key)) if both else ()
                nxt[y,parity] += count
        layer = nxt
        assert sum(layer.values()) == 6**j
        values[2*j] = sum(n*n for n in layer.values())
    return values


def polynomial(j):
    # Generating series (1-t^2)/(1-x t+5t^2). Its j-th coefficient
    # counts nonbacktracking paths. This still works with involutions
    # since the two labels of a reversal cancel.
    from math import comb
    out = defaultdict(int)
    for degree, sign in ((j,1),(j-2,-1)):
        for a in range(degree//2+1):
            out[degree-2*a] += sign * comb(degree-a, a) * (-5)**a
    return out


def counts(m):
    closed, square, cyclic = {}, {}, {}
    for k in range(2, max(m)+1, 2):
        closed[k] = sum(b*m[d] for d,b in polynomial(k).items())
        p = polynomial(k//2)
        square[k] = sum(b*c*m[d+e] for d,b in p.items() for e,c in p.items())
        # Sum over roots, then divide by their number using transitivity
        # on a sufficiently large equal-sided torus. Both-even is invariant.
        # A nonempty tail of length a leading to a cyclically reduced walk
        # has 4*5^(a-1) choices, avoiding both first and last edges at its
        # endpoint. Retracing the tail leaves both parity vectors unchanged.
        cyclic[k] = closed[k] - sum(4 * 5**((k-i)//2 - 1) * cyclic[i]
                                   for i in range(2, k, 2))
        assert 0 <= cyclic[k] <= square[k]
    return cyclic, square


def verify():
    code = '0023312112133200'
    colours, graph, eq = atlas(code)
    assert consistent(eq)
    symmetry(colours)
    a,b,r = eq[0]
    assert not consistent(eq + [(a,b,1-r)])
    try:
        atlas("1"+code[1:])
    except AssertionError:
        pass
    else:
        raise AssertionError("incorrect colouring was missed")
    total, sq = counts(moments(graph, 12, False))
    both, _ = counts(moments(graph, 7, True))
    short = range(4,15,2)
    print("cyclic", [total[k] for k in short])
    print("both even", [both[k] for k in short])
    print("squares", [sq[k] for k in range(16,25,2)])
    # The printed OA60 values are comparison targets only. They do not
    # produce any of the above counts. A smaller H is admissible.
    assert [total[k] for k in short] == [4,168,1428,29440,536620,10214792]
    assert [sq[k] for k in range(16,25,2)] == [
        330253218,6553835398,133293520786,2764437834174,58260088966154]
    H = [0,24,4,360,2808,22008]
    assert all(both[k] <= upper for k,upper in zip(short,H))
    q, D, h = Q(187,1000), Q(71,5000), Q(1,500)
    tail = 72*sq[24]*q**26/(1-25*q*q)
    tail += sum(2*q**k*sq[k] for k in range(16,25,2))
    z = tail + sum(2*q**k*total[k] for k in short)
    y = tail + sum(2*q**k*a for k,a in zip(short,H))
    assert 2*z < 1 and y + 2*z*z/(1-2*z) < D
    # Alternative exponential upper by a geometric majorant from term 4.
    b = Q(18,25)
    q0 = b/(4+b*b/(6+b*b/8))
    u = h+4*D
    price = q0*(1+u+u**2/2+u**3/6+u**4/24/(1-u/5))
    assert b*b/24 < q0*q0 and price < q
    assert y+3*z*z/(1-2*z) > D  # would fail with this attachment cost
    print(f"block upper {float(y+2*z*z/(1-2*z)):.10f}, price upper {float(price):.10f}")


if __name__ == '__main__':
    verify()
