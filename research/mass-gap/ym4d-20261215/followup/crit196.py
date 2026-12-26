"""Finite controls for CS196. Discrete pair laws test algebra only."""
from itertools import product
from random import Random
import numpy as np


def graph(lengths):
    vertices = list(product(*(range(k) for k in lengths)))
    def step(v, j):
        return tuple((w + (k == j)) % lengths[k] for k, w in enumerate(v))
    graph = {(v,j): set() for v in vertices for j in range(4)}
    for v in vertices:
        for j in range(4):
            for k in range(j):
                face = [(v,j), (step(v,j),k), (step(v,k),j), (v,k)]
                for p in face:
                    for q in face:
                        if p != q:
                            assert q not in graph[p]
                            graph[p].add(q)
    return graph


def orders():
    rng = Random(6329)
    for lengths in [(4,4,4,4),(5,5,5,5)]:
        edges = graph(lengths)
        assert {len(adj) for adj in edges.values()} == {18}
        seq = list(edges)
        for i in range(6):
            if i:
                rng.shuffle(seq)
            rank = dict(zip(seq, range(len(seq))))
            sink = {x for x in seq if all(rank[y] < rank[x] for y in edges[x])}
            groups = {x: [] for x in seq if x not in sink}
            for x in seq:
                if x in sink:
                    groups[max(edges[x], key=rank.get)].append(x)
            new = [z for y in groups for z in [y]+groups[y]]
            assert len(new) == len(set(new)) == len(seq)
            def correct(order):
                after = dict(zip(order,range(len(order))))
                return all((rank[x]<rank[y]) == (after[x]<after[y])
                           for x in edges for y in edges[x])
            assert correct(new)
            for y,g in groups.items():
                assert len(g) <= 18
                assert all(not (edges[x] & set(g)) for x in g)
                assert all(x in edges[y] for x in g)
            x = next(iter(sink))
            bad = [x]+[y for y in new if x!=y]
            assert not correct(bad)


def pair():
    x = np.vstack((np.eye(4),-np.eye(4)))
    a, b = x[0], .75*x[1] + .25*x[2]
    dot = x @ x.T
    beta = 3.75
    law = np.exp(beta*(dot+(x@a)[:,None]+x@b))
    law /= law.sum()
    px = law / law.sum(axis=0,keepdims=True)
    py = law / law.sum(axis=1,keepdims=True)
    z = x[:,1,None] - (px*x[:,1,None]).sum(axis=0)
    assert abs((px*z**2).sum(axis=0)[4]-.25)<1.e-14
    # With a rotating neighbor at the cancelling staple the exact response
    # is beta times this variance. Dropping the score predicts zero.
    def mean(h):
        w = np.exp(beta*(x@(a-np.cos(h)*x[0]+np.sin(h)*x[1])))
        return (w@x[:,1])/w.sum()
    step = 1.e-5
    df = (mean(step)-mean(-step))/(2*step)
    assert abs(df-beta/4)<1.e-8 and abs(df)>0.1
    power = (np.sum((x+b)**2,axis=1)[:,None]-((x+b)@x.T)**2)
    w = np.exp(beta*power/48)
    p, q = law.sum(axis=1), law.sum(axis=0)
    score = (px*z).T
    f = np.cos(np.arange(64).reshape(8,8)*.71)
    c = (f*px*z).sum(axis=0)
    err = (law*(f-(px*f).sum(axis=0))**2).sum()
    # Weighted Cauchy through a subsequent projection.
    val = p@((py@c)**2)
    bound = (py*w).sum(axis=1).max()*(((px/w).sum(axis=0))*((px*z*z).sum(axis=0))).max()*err
    assert 1.e-10 < val <= bound
    # Weighted Cauchy before the score on g independent of y.
    g = (py*f).sum(axis=1)
    g -= p@g
    assert np.all((score@g)**2 <= (px*z*z/w).sum(axis=0)*(px*w*g[:,None]**2).sum(axis=0)+1.e-14)
    # Check local and total losses by separate conditionals.
    h = px.T@g
    assert abs(p@g**2-q@h**2-(law*(g[:,None]-h)**2).sum())<1.e-14
    assert abs(p@g**2-q@h**2-(law*(g[:,None]+h)**2).sum())>1.e-4


if __name__ == '__main__':
    orders()
    pair()
    print('CS196 finite checks passed')
