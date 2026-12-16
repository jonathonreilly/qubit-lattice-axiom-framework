"""Finite diagnostics for PB22; not an independent proof or uniform limit test."""
import itertools
import math
import numpy as np
from scipy.linalg import eigh_tridiagonal

lower = 14*math.sqrt(2)/math.pi - 2*math.sqrt(2*math.pi**2/3-1)
b0 = 1/3-1/(2*math.pi**2)
assert lower > 1
assert (2*math.pi**2/b0)**0.25 < math.pi
assert 12*34+1 < 512
for k in (0, .1, .5, 1, 4, 16, 64, 256, 1024, 4096):
    l = np.arange(256, dtype=float)
    eig = eigh_tridiagonal(2*l*(l+2)+2*k, np.full(255,-k),
                           select='i',select_range=(0,1))[0]
    gap=eig[1]-eig[0]
    floor=6-2*k if k < 1 else lower*math.sqrt(k)
    assert gap+1e-8 >= floor
    if k == 4096:
        assert abs(eig[0]/math.sqrt(k)-3*math.sqrt(2))<.08
print("One-plaquette sine trial, radial gap floors, and sampled oscillator scaling: pass")

def face(v,i,j,n):
    def add(v,i):
        return tuple((x+(k==i))%n for k,x in enumerate(v))
    return {(v,i),(v,j),(add(v,i),j),(add(v,j),i)}
for n in (6,8):
    sites=list(itertools.product(range(n),repeat=3))
    faces={(v,i,j):face(v,i,j,n) for v in sites for i in range(3) for j in range(i+1,3)}
    retained=[(v,0,1) for v in sites if v[0]%2==v[1]%2==0]
    assert len(retained)==n**3//4
    block={}
    for b,f in enumerate(retained):
        for edge in faces[f]:
            assert edge not in block
            block[edge]=b
    assert len(block)==n**3
    c=len(retained)
    for v in sites:
        for i in range(3):
            if (v,i) not in block:
                block[v,i]=c
                c+=1
    missing=[f for f in faces if f not in retained]
    inc={}
    for f in missing:
        for b in set(block[e] for e in faces[f]):
            inc[b]=inc.get(b,0)+1
    assert max(inc.values())<=16
    for v in sites:
       if v[0]%2:
           assert all(block[e]>=len(retained) for e in faces[v,0,2])
    assert c+len(missing)<=6*n**3
print("Disjoint one-plaquette block incidence, missing singleton faces, bounded factor degree: pass")

# Same-period path-square identity in a finite path model.
P=np.array([[.8,.2],[.2,.8]])
t=5
k=.73
paths=list(itertools.product(range(2),repeat=t))
rw=np.array([math.prod(P[path[j],path[(j+1)%t]] for j in range(t)) for path in paths])
marks=np.array([sum((1,-1)[i] for i in path) for path in paths])
w=np.exp(k*marks)
mean=(rw@w)/rw.sum()
chi2plus=(rw@(w*w))/rw.sum()/mean**2
def Z(a):
    return np.trace(np.linalg.matrix_power(P@np.diag(np.exp(a*np.array([1,-1]))),t))
assert abs(chi2plus-Z(2*k)*Z(0)/Z(k)**2)<1e-10
wrong=Z(2*k)/Z(k)**2
assert abs(wrong-chi2plus)>1e-3
print("Same-period likelihood-square with the reference normalizer; omitted-normalizer control: pass")

# Finite radial truncation is only a check of the oscillator prediction and
# the sign of the exponent, not the full-link finite heat.
def energy(k):
    l=np.arange(256,dtype=float)
    return eigh_tridiagonal(2*l*(l+2),np.full(255,-k),select='i',select_range=(0,0))[0][0]
for k in (256,1024,4096):
    x=(2*energy(k)-energy(2*k))/math.sqrt(k)
    assert x>1
    if k==4096:
        assert abs(x-(2-math.sqrt(2))*3*math.sqrt(2))<.08
for a in (.1,1,3):
    hi,lo=math.exp(a),math.exp(-a)
    scale=2/(hi+lo)
    assert abs(max(abs(scale*hi-1),abs(scale*lo-1))-math.tanh(a))<1e-10
assert math.tanh(10)>.999
# Massless heat at fixed t/n and no uniform-in-n gap.
mu=.01
M=1/(1-math.exp(-4*math.pi*mu))
assert M>5
assert 4*math.pi/100000<math.log(2)/100
print("Sampled strong residual cost coefficient, optimal scalar sup barrier, massless control: pass")
