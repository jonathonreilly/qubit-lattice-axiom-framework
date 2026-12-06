"""Exact counts of closed cyclically non-backtracking words on G (Z^4, no wrap) rooted at one node:
all words, zero-mark words, and zero-mark words that are node-simple circuits.
Meet in the middle on (endpoint, mark-hash); every candidate is then re-checked with the exact mark.
Usage: python3 -I zero_mark_words.py MAXLEN [root-node as 5 ints]"""
import sys
from collections import defaultdict, Counter
from fractions import Fraction as Q
from math import factorial
sys.dont_write_bytecode = True
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graph import Indexed, neighbours

def run(maxlen, root):
    G = Indexed()
    r = G.id(root)
    # half paths: tuple of node ids; store by length
    layer = [((r, n), h) for n, h in G.nb(r)]
    half = {1: layer}
    for L in range(2, maxlen // 2 + 1):
        nxt = []
        for path, h in layer:
            prev, cur = path[-2], path[-1]
            for n, hh in G.nb(cur):
                if n != prev:
                    nxt.append((path + (n,), h ^ hh))
        layer = nxt; half[L] = layer
    def exact_mark(word):
        m = Counter()
        for a, b in zip(word, word[1:]):
            for n, u in neighbours(G.nodes[a]):
                if G.ids.get(n) == b:
                    m[u[0]] += 1; m[u[1]] += 1
                    break
            else:
                raise AssertionError
        return all(v % 2 == 0 for v in m.values())
    print("root", root)
    print("m | all cyclic NB words | zero mark | zero mark, node-simple | zero mark, root visited once | W = sum of prod_v 2^n_v/(n_v+1)! over zero-mark words | by max node visits")
    om = [None] + [Q(2**n, factorial(n+1)) for n in range(1, 40)]
    for m in range(4, maxlen + 1, 2):
        h1 = half[m // 2]
        by = defaultdict(list)
        for path, h in h1:
            by[(path[-1], h)].append(path)
        allc = Counter()
        for path, h in h1:
            allc[path[-1]] += 1
        # all cyclic NB words: pairs with same end, different first and different last-before-end
        ends = defaultdict(list)
        for path, h in h1:
            ends[path[-1]].append((path[1], path[-2]))
        tot = 0
        for e, lst in ends.items():
            n = len(lst); f = Counter(a for a, b in lst); l = Counter(b for a, b in lst); fl = Counter(lst)
            tot += n * n - sum(v * v for v in f.values()) - sum(v * v for v in l.values()) + sum(v * v for v in fl.values())
        zero = 0; simple = 0; byvis = Counter(); W = Q(0); prime = 0
        for key, lst in by.items():
            if len(lst) < 2:
                continue
            for p in lst:
                for q in lst:
                    if p[1] == q[1] or p[-2] == q[-2]:
                        continue
                    word = p + q[-2::-1]          # r ... end ... r
                    assert word[0] == r and word[-1] == r and len(word) == m + 1
                    assert exact_mark(word)       # hash zero must be exact zero here, else stop
                    zero += 1
                    vis = Counter(word[:-1])
                    mv = max(vis.values()); byvis[mv] += 1
                    w = Q(1)
                    for nv in vis.values():
                        w *= om[nv]
                    W += w
                    if vis[r] == 1:
                        prime += 1
                    if mv == 1:
                        simple += 1
        print(m, "|", tot, "|", zero, "|", simple, "|", prime, "|", W, "~", float(W), "|", dict(sorted(byvis.items())), flush=True)

if __name__ == "__main__":
    maxlen = int(sys.argv[1])
    root = tuple(int(x) for x in sys.argv[2:7]) if len(sys.argv) >= 7 else (0, 0, 0, 0, 0)
    run(maxlen, root)
