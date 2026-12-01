import itertools as it
from collections import defaultdict
from math import factorial
import os
import resource
import sys
import threading

for name in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS","BLIS_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[name] = "1"
os.nice(10)

def watch_memory():
    scale = 1 if sys.platform == "darwin" else 1024
    timer = threading.Event()
    while True:
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * scale
        if peak >= 2_000_000_000:
            print("Stopped at the 2 GB memory limit.", file=sys.stderr, flush=True)
            os._exit(75)
        timer.wait(0.25)

threading.Thread(target=watch_memory, daemon=True).start()
sys.path.insert(0, '/Users/jonreilly/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-1868-check'); import shim_sp as sp

def finite_step(d=4, BG=None):
    # The first coordinate has two coarse sites. Each other coordinate has one.
    periods = (6,) + (3,) * (d-1)
    cell = tuple(it.product((-1,0,1), repeat=d))
    den = 3**d * factorial(d)
    def shift(x, j, sign):
        y = list(x)
        y[j] = (y[j]+sign) % periods[j]
        return tuple(y)

    # Delete the root tree. The parent removes the first nonzero offset.
    tree = set()
    for r in cell:
        for j in range(d):
            if r[j]:
                a = list(r)
                if r[j] > 0:
                    a[j] -= 1
                tree.add((tuple(a), j))
                break
    bonds = [(r,j) for r in cell for j in range(d) if (r,j) not in tree]
    loc = {b:i for i,b in enumerate(bonds)}
    size = len(bonds)+d
    def bond_id(x,j):
        r = tuple((v+1)%3-1 for v in x)
        u = loc.get((r,j))
        return None if u is None else (((x[0]-r[0])//3)%2)*size+u

    def path(x, word):
        f, row = 0, []
        for step in word:
            j, sign = abs(step)-1, (1 if step>0 else -1)
            u = x if sign>0 else shift(x,j,-1)
            a = sign*BG[u[0]] if j==1 else 0
            e = bond_id(u,j)
            if e is not None:
                row.append((e,sign,2*f+a))
            f += a
            x = shift(x,j,sign)
        return f,row

    flat, neutral, charged, odd, wilson = [defaultdict(int) for _ in range(5)]
    def pair(M,e,g,value,skew=False):
        M[e,g] += value
        M[g,e] += -value if skew else value
    def gram(M,row,weight):
        for e,s,_ in row:
            for g,r,_ in row:
                M[e,g] += weight*s*r

    for x in it.product(*(range(L) for L in periods)):
        for j,k in it.combinations(range(1,d+1),2):
            f,row = path(x,(j,k,-j,-k))
            gram(flat,row,den)
            gram(wilson,row,-den*f*f)
            for i,(e,s,u) in enumerate(row):
                charged[e,e] -= den*f*f
                for g,r,v in row[i+1:]:
                    h = v-u-f
                    pair(odd,e,g,den*s*r*h,True)
                    pair(charged,e,g,-den*s*r*h*h)
    neutral.update(wilson)

    norm_sum = 0
    for cellno in range(2):
        x = (3*cellno,)+(0,)*(d-1)
        for j in range(d):
            c = cellno*size+len(bonds)+j
            mu = 0
            wsum = 0; fsum = 0
            for r in cell:
                steps = [(k+1)*s for k,s in enumerate(r) if s]
                weight = factorial(d)//factorial(len(steps))
                for out in it.permutations(steps):
                    word = out+(j+1,)*3+tuple(-s for s in reversed(out))
                    f,row = path(x,word)
                    wsum += weight; fsum += weight*f
            v = fsum/wsum
            for r in cell:
                steps = [(k+1)*s for k,s in enumerate(r) if s]
                weight = factorial(d)//factorial(len(steps))
                for out in it.permutations(steps):
                    word = out+(j+1,)*3+tuple(-s for s in reversed(out))
                    f,row = path(x,word)
                    D = f-v
                    norm_sum += weight*D*D
                    for i,(e,s,u) in enumerate(row):
                        pair(flat,c,e,weight*s)
                        pair(neutral,c,e,-weight*s*D*D)
                        pair(odd,c,e,weight*s*(u-f),True)
                        pair(charged,c,e,-weight*s*(u-f)**2)
                        if mu:
                            charged[e,e] += 2*weight*mu*D
                            for g,rsg,vv in row[i+1:]:
                                pair(odd,e,g,weight*mu*s*rsg,True)
                                pair(charged,e,g,-2*weight*mu*s*rsg*(vv-u-D))
                    if mu:
                        gram(neutral,row,2*weight*mu*D)

    # Even matrices preserve the two translation characters. The odd matrix interchanges them.
    def component(M,eta):
        a = defaultdict(int)
        for (i,j),v in M.items():
            if i<size and v:
                a[i,j%size] += v if j<size else eta*v
        return sp.MutableSparseMatrix(size,size,{k:v for k,v in a.items() if v})
    def prodtrace(A,B):
        return sum(A[j,i]*v for (i,j),v in B.todok().items())
    X, Y = {}, {}
    ntrace, ctrace, wtrace = 0,0,0
    for eta in (1,-1):
        X[eta] = component(flat,eta).inv(method="DM")
        ntrace += prodtrace(X[eta],component(neutral,eta))
        ctrace += prodtrace(X[eta],component(charged,eta))
        wtrace += prodtrace(X[eta],component(wilson,eta))
    for eta in (1,-1):
        Y[eta] = X[-eta]*component(odd,eta)
    ctrace += 2*prodtrace(Y[1],Y[-1])
    geom = sp.Rational(norm_sum,den)
    divisor = 2*4*11**2
    circle = -(ntrace/2+geom)/divisor
    su2 = -(ntrace/2+ctrace+3*geom)/divisor
    k7_shift_per_alpha = -5*wtrace/divisor
    return ntrace/2+geom, ctrace+2*geom, su2, circle

import math
res = {}
for name, prof in (("cos", [math.cos(math.pi*x/3)/3 for x in range(6)]), ("sin", [math.sin(math.pi*x/3)/3 for x in range(6)])):
    gn, gc, _, _ = finite_step(BG=prof)
    res[name] = (gn, gc)
    print(name, "G''_neutral =", repr(gn), "G''_charged =", repr(gc))
gn = res["cos"][0] + res["sin"][0]; gc = res["cos"][1] + res["sin"][1]
print("decrement form per coarse site, a* lift, p = pi, no current:")
print("neutral", repr(-gn/2), "charged", repr(-gc/2))
