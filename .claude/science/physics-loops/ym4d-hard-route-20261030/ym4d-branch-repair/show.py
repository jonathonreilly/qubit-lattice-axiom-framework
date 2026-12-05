import os,sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import itertools
from selsearch2 import make, solve, rect
for L in [(3,2,2,2),(5,2,2,2)]:
    box,red=rect(L); nl,pl=make(box,red)
    r,_=solve(nl,pl)
    sites=list(itertools.product(*[range(b) for b in box]))
    print(L)
    for k,s in enumerate(sites):
        print(s, [next(iter(r[4*k+i])) for i in range(4)])
