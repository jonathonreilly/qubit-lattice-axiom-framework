"""Compact curl and transported closed walks, finite algebra only."""
from collections import defaultdict
from itertools import combinations
import numpy as np

# Integer axes encoded by +/-1,...,+/-d. Infinite lattice, finite dictionaries.
def shift(x, i):
    z = list(x)
    z[abs(i)-1] += 1 if i > 0 else -1
    return tuple(z)

def walk(x, seq):
    out = []
    for i in seq:
        y = shift(x,i)
        out.append(((x if i>0 else y, abs(i)), 1 if i>0 else -1))
        x = y
    return out

def face(x,i,j):
    return walk(x,[i,j,-i,-j])

def curl(X, p):
    return sum(s*X.get(e,0.) for e,s in p)

def compact(d, M, a):
    zero = (0,)*d
    axis = range(1,d+1)
    core = (zero,1)
    p = {zero:1.}
    g = defaultdict(float)
    for _ in range(M+1):
        nxt = defaultdict(float)
        for x,v in p.items():
            g[x] += v/(4*d)
            nxt[x] += v/2
            for i in axis:
                for j in (i,-i):
                    nxt[shift(x,j)] += v/(4*d)
        p = nxt
    # Construct d* d g from oriented face boundaries.
    circles = []
    X = defaultdict(float)
    for j in range(2,d+1):
        for x in sorted(set(g) | {shift(z,-j) for z in g}):
            c = g.get(x,0.) - g.get(shift(x,j),0.)
            if not c:
                continue
            square = face(x,1,j)
            circles.append((c,square))
            for e,s in square:
                X[e] += c*s
    div = defaultdict(float)
    for (x,i),v in X.items():
        div[x] += v
        div[shift(x,i)] -= v
    assert max(map(abs,div.values())) < 1e-12
    # Compare curl on every possibly touched face with independently diffused impulse.
    sites = {x for x,i in X} | set(p)
    bases = sites | {shift(x,-j) for x in sites for j in axis}
    expected = {(x,1): -v for x,v in p.items()}
    expected[core] += 1
    center = outside = 0.
    for i,j in combinations(axis,2):
        for x in bases:
            square = face(x,i,j)
            z = curl(X,square)
            assert abs(z-curl(expected,square)) < 1e-12
            if any(e==core for e,s in square):
                center += z*z
            else:
                outside += z*z
    return outside-a*center, circles, X

I = np.eye(2,dtype=complex)
pauli = 1j*np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def rot(X,t):
    r = np.linalg.norm(X)/np.sqrt(2.)
    return np.cos(r*t)*I + t*np.sinc(r*t/np.pi)*X

def transported(a, pert, model):
    flat_hessian, circles, X = model
    zero = (0,0,0)
    core = (zero,1)
    ref = face(zero,1,2)
    def reverse(p):
        return [(e,-s) for e,s in reversed(p)]
    def path(x):
        seq = [int(np.sign(v))*i for i,v in enumerate(x,1) for _ in range(abs(v))]
        if seq and seq[0]==1:
            seq[:1] = [2,1,-2]
        return walk(zero,seq)
    # Handle a negative traversal of the center by reversing the entire loop.
    loops = []
    for c,square in circles:
        if any(e==core for e,s in square):
            if (core,-1) in square:
                square,c = reverse(square),-c
            i = square.index((core,1))
            loops.append((c,square[i:]+square[:i]))
        else:
            reach = path(square[0][0][0])
            loops.extend([(c,ref+reach+square+reverse(reach)),(-c,ref)])
    edges = {e for _,p in loops for e,_ in p}
    bases = {x for x,i in edges}
    bases |= {shift(x,-j) for x in list(bases) for j in (1,2,3)}
    affected = [face(x,i,j) for x in bases for i,j in combinations((1,2,3),2)
                if any(e in edges for e,s in face(x,i,j))]
    all_links = {e for p in affected for e,s in p}
    U = {(x,i):rot(pauli[(i+sum(x))%3],pert*(1+sum(x))) for x,i in all_links}
    U[core] = rot(pauli[0],np.arccos(-a))
    Y = {e:np.zeros_like(I) for e in all_links}
    for c,p in loops:
        P = I
        prefixes = []
        for e,s in p:
            prefixes.append(P)
            P = P @ (U[e] if s==1 else U[e].conj().T)
        axis = (P-P.conj().T)/2
        axis *= np.sqrt(2.)/np.linalg.norm(axis)
        for (e,s),V in zip(p,prefixes):
            z = V.conj().T @ axis @ V
            Y[e] += c*(z if s==1 else -U[e]@z@U[e].conj().T)
    if not pert:
        assert max(np.linalg.norm(z-X.get(e,0.)*pauli[0]) for e,z in Y.items()) < 1e-11
    div = defaultdict(lambda:np.zeros_like(I))
    for (x,i),z in Y.items():
        u = U[x,i]
        div[x] += z
        div[shift(x,i)] -= u.conj().T@z@u
    assert max(map(np.linalg.norm,div.values())) < 1e-11
    def action(t):
        V = {e:rot(Y[e],t)@U[e] for e in all_links}
        total = 0.
        for p in affected:
            P = I
            for e,s in p:
                P = P @ (V[e] if s==1 else V[e].conj().T)
            total += 1-P.trace().real/2
        return total
    h = .001
    hessian = (action(h)+action(-h)-2*action(0))/h**2
    assert abs(hessian-flat_hessian) < 2e-5
    assert hessian < 0

if __name__=="__main__":
    a = .03
    for d in (3,4):
        # Shortening the sum too far destroys negativity at this choice of a.
        assert compact(d,1,a)[0] > 0
        trial = compact(d,2,a)
        assert trial[0] < 0
        if d==3:
            for perturbation in (0.,1e-6):
                transported(a,perturbation,trial)
    print("Compact curl, insufficient truncation and transported walk controls passed.")
