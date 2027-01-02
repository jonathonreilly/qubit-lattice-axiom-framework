"""Z^4 marked counts (row 2166 check). Paths of arcs on G over Z^4; marks are XOR bitsets of
unselected links. Meet in the middle for closed words."""
import itertools, sys, os
from collections import Counter, defaultdict
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import *

LID = {}
def lid(l):
    k = LID.get(l)
    if k is None:
        k = LID[l] = len(LID)
    return k

PL = {}
def pinfo(p):
    r = PL.get(p)
    if r is None:
        s, u = split(p)
        r = PL[p] = (s[0], s[1], (1 << lid(u[0])) ^ (1 << lid(u[1])))
    return r

def norm_link(z, i):
    return (z, i)

def arcs_out(node):
    """arcs (plaq, tail, head) leaving selected node"""
    z, i = node
    res = []
    for p in plaqs_at_link(z, i):
        s0, s1, m = pinfo(p)
        h = s1 if s0 == node else s0
        assert node in (s0, s1)
        res.append((p, node, h))
    return res

NB = {}
def succ(arc):
    r = NB.get(arc)
    if r is None:
        p, t, h = arc
        r = NB[arc] = [b for b in arcs_out(h) if b[0] != p]
    return r

def paths(a0, k):
    """all k-arc paths starting with arc a0: yields (first plaq, last arc, mark of all k plaqs)"""
    out = []
    def rec(arc, depth, mark):
        if depth == k:
            out.append((arc, mark)); return
        for b in succ(arc):
            rec(b, depth + 1, mark ^ pinfo(b[0])[2])
    rec(a0, 1, pinfo(a0[0])[2])
    return out

def closed_counts_marked(start_arcs, k, marked=True):
    """number of closed cyclically nonbacktracking words of length 2k whose first arc is in start_arcs
    (and zero total mark if marked)"""
    total = 0
    for a in start_arcs:
        P1 = paths(a, k)                 # a_1..a_k
        w = a[1]
        Pb = []
        for b in arcs_out(w):
            if b[0] == a[0]:
                continue                 # closing junction nonbacktracking
            Pb.extend(paths(b, k))       # reversed: a_{k+1}..a_{2k}
        g1 = defaultdict(Counter); g2 = defaultdict(Counter)
        for arc, m in P1:
            g1[(arc[2], m if marked else 0)][arc[0]] += 1
        for arc, m in Pb:
            g2[(arc[2], m if marked else 0)][arc[0]] += 1
        for key, c1 in g1.items():
            c2 = g2.get(key)
            if not c2:
                continue
            t = sum(c1.values()) * sum(c2.values()) - sum(c1[p] * c2[p] for p in c1 if p in c2)
            total += t
    return total

def sel_reps():
    return [(z, i) for z in itertools.product(range(2), repeat=4) for i in range(4) if colour(z, i) in SEL]
def uns_reps():
    return [(z, i) for z in itertools.product(range(2), repeat=4) for i in range(4) if colour(z, i) not in SEL]

def unsel_start_arcs(l, both=False):
    z, i = l
    res = []
    for p in plaqs_at_link(z, i):
        s0, s1, m = pinfo(p)
        res.append((p, s0, s1))
        if both:
            res.append((p, s1, s0))
    return res
