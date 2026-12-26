"""Own enumeration of short walks on Z^4 (own geometry): flats, six-step marks, unique completions."""
import sys, itertools
from functools import lru_cache
from collections import Counter, defaultdict
sys.path.insert(0, '.')
from geom import arcs, plaquettes_at, selected, sides, comp_sides, other_selected

@lru_cache(None)
def arcs_c(l): return tuple(arcs(l))

def canon(faces):
    n = len(faces); cands = []
    for seq in (faces, faces[::-1]):
        for r in range(n): cands.append(tuple(seq[r:] + seq[:r]))
    return min(cands)

def mark(faces):
    m = Counter()
    for p in faces:
        for s in comp_sides(p): m[s] += 1
    return frozenset(s for s, k in m.items() if k % 2)

def closed_from(v, first_face, L):
    """closed NB cyclic walks of length L whose first arc is (v -> other) via first_face."""
    out = []
    def rec(u, walk, prev):
        if len(walk) == L:
            if u == v and walk[-1] != walk[0]: out.append(list(walk))
            return
        for p, t in arcs_c(u):
            if p == prev: continue
            walk.append(p); rec(t, walk, p); walk.pop()
    rec(other_selected(first_face, v), [first_face], first_face)
    return out

def words_through_vertex(v, L):
    W = {}
    for p in plaquettes_at(v):
        for w in closed_from(v, p, L): W[canon(w)] = w
    return W

def words_through_comp(e, L):
    W = {}
    for p in plaquettes_at(e):
        a, b = [s for s in sides(p) if selected(s)]
        for w in closed_from(a, p, L): W[canon(w)] = w
    return W

@lru_cache(None)
def marks_at_comp(e, L):
    return Counter(mark(list(k)) for k in words_through_comp(e, L))

def unique_completion(word):
    m = mark(list(word))
    if not m: return False
    e = min(m)
    return marks_at_comp(e, 6)[m] == 1

def through_count(word, e):
    return sum(1 for p in word if e in comp_sides(p))

sel = ((0, 0, 0, 0), [i for i in range(4) if selected(((0, 0, 0, 0), i))][0])
comp = ((0, 0, 0, 0), [i for i in range(4) if not selected(((0, 0, 0, 0), i))][0])
# flats
F_s = words_through_vertex(sel, 4); F_c = words_through_comp(comp, 4)
print('flats through selected', len(F_s), 'through complementary', len(F_c))
fm = [mark(list(k)) for k in F_c]
print('flat marks sizes', [len(m) for m in fm], 'distinct', len(set(fm)))
# six-step words
S_s = words_through_vertex(sel, 6); S_c = words_through_comp(comp, 6)
oriented_s = sum(2*sum(1 for p in k if sel in sides(p)) for k in S_s)  # rooted oriented words at the vertex
oriented_c = sum(2*through_count(k, comp) for k in S_c)
cubes_s = sum(1 for k in S_s if not mark(list(k)))
print('six-step words through selected: unoriented', len(S_s), 'rooted oriented (2 per visit)', sum(2*sum(1 for p in k if sel in sides(p))//2 for k in S_s), 'zero-mark', cubes_s)
print('six-step through complementary: unoriented', len(S_c), 'oriented through-words', oriented_c, 'zero mark', sum(1 for k in S_c if not mark(list(k))))
cls = Counter(mark(list(k)) for k in S_c if mark(list(k)))
print('complementary anchor: nonzero mark classes by size (counting unoriented words)', sorted(Counter(cls.values()).items()))
size1_once = [k for k in S_c if mark(list(k)) and cls[mark(list(k))] == 1 and through_count(k, comp) == 1]
print('  unique-completion walks through anchor once:', len(size1_once))
# selected root
uniq_s = [k for k in S_s if unique_completion(k)]
print('selected root: unique-completion six-step walks', len(uniq_s), 'of', len(S_s))
# six-step marks vs flat marks (global): any six-step mark equal to a flat mark?
flatmarks = set()
for p in plaquettes_at(comp):
    pass
allflat = set(mark(list(k)) for k in F_c)
print('six-step marks equal to a flat mark at the anchor:', sum(1 for k in S_c if mark(list(k)) in allflat))
# visits: six-step words have 6 distinct vertices
def verts(word, start):
    out = [start]; v = start
    for p in word: v = other_selected(p, v); out.append(v)
    return out
print('six-step words with repeated vertex:', sum(1 for k, w in S_s.items() if len(set(verts(w, sel)[:-1])) != 6))
