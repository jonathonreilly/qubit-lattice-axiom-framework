"""Finite checks for FV260 and PW260. Standard library. No continuum extrapolation."""
from itertools import product
from fractions import Fraction as Q
from math import log
from collections import defaultdict

# Build the actual strong/weak successor pairs on the four runs.
P, Qw = (1,3,4,2), (2,1,4,3)
for strong, weak in ((P,Qw),(Qw,P)):
    pairs = [(x,y) for x,y in zip(strong,weak) if x!=y]
    assert len(pairs) == 3 and set(x for x,y in pairs) == {1,2,3}
    for s in (4,5,6):
        links, faces = [], []
        for v in product(range(s),repeat=3):
            for axis in range(3):
                u = list(v)
                u[axis] = (u[axis]+1)%s
                links.append((v,tuple(u)))
        for v,u in links:
            for x,y in pairs:
                faces.append(frozenset([(x,v),(x,u),(y,v),(y,u)]))
        assert len(faces) == len(set(faces)) == 9*s**3
        incident = defaultdict(list)
        for f in faces:
            assert len(f) == 4
            for z in f:
                incident[z].append(f-{z})
        colors = {}
        for z,row in incident.items():
            # The central-sign characters of the twelve coefficient
            # summands are different, hence pairwise Haar orthogonal.
            assert len(set(row)) == len(row) == 12
            neighbors = set().union(*row)
            assert len(neighbors) <= 36
            used = {colors[i] for i in neighbors if i in colors}
            colors[z] = next(i for i in range(37) if i not in used)
        assert all(len({colors[j] for j in f})==4 for f in faces)
        # A duplicated destination pair loses distinct sign characters.
        assert len(set(incident[z][:-1]+[incident[z][0]])) == 11
        # Triangular spatial recovery for PW260.
        free = set()
        for v,u in links:
            axis = next(i for i in range(3) if v[i]!=u[i])
            if axis==0 and (v[0]!=s-1 or v[1:]==(0,0)):
                free.add((v,axis))
            if axis==1 and v[0]==0 and (v[1]!=s-1 or v[2]==0):
                free.add((v,axis))
            if axis==2 and v[:2]==(0,0):
                free.add((v,axis))
        assert len(free)==s**3+2
        def bump(v,i):
            w=list(v)
            w[i]=(w[i]+1)%s
            return tuple(w)
        squares=[{(v,i),(v,j),(bump(v,i),j),(bump(v,j),i)}
                 for v in product(range(s),repeat=3)
                 for i,j in ((0,1),(0,2),(1,2))]
        while len(free)<3*s**3:
            prev=len(free)
            for square in squares:
                if len(square-free)==1:
                    free.update(square)
            assert len(free)>prev
print("Both three-cycles, incident signs, colors and triangular recovery passed")

# Proxy F''(z)=V b^2/d(z)^2. Compare the conditional variance
# contribution on the log mesh with uniform strata at the same count.
for b in (2,3,10,100,10000):
    end = Q(1,2)
    grid = [Q(0),Q(1,b)]
    while grid[-1]<end:
        grid.append(min(2*grid[-1],end))
    J = 2*(len(grid)-1)
    price = 2*sum((y-x)*b*(1/(1+b*x)-1/(1+b*y))
                  for x,y in zip(grid,grid[1:]))
    flat = 2*b*(1-1/(1+b*end))
    length = 2*log(1+b/2)
    assert length**2 <= float(price*J)+1e-10
    assert float(price*J) <= 8*log(1+b)**2
    if b==10000:
        assert price*J < flat/50
print("Log-grid lower and upper controls passed")
