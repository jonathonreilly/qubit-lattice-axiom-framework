# PROVED-input (exact rational): finest-shell first-order coefficient lower bound.
# Level-2 noise field a^(2) = (1+P) xi_2 / 4, per-colour cov C2 = (1+P)^2/16, same direction only.
from common import *
P1 = {}  # P = (1/8) sum of 8 unit shifts
for mu in range(4):
    for s in (1,-1):
        v=[0]*4; v[mu]=s; P1[tuple(v)] = Fr(1,8)
def conv(A,B):
    C={}
    for x,a in A.items():
        for y,b in B.items():
            z=add(x,y); C[z]=C.get(z,0)+a*b
    return C
I = {(0,0,0,0):Fr(1)}
onepP = dict(I);
for k,v in P1.items(): onepP[k]=onepP.get(k,0)+v
C2 = {k:v/16 for k,v in conv(onepP,onepP).items()}
print("C2 stencil values:", sorted(set((sum(abs(c) for c in k), max(abs(c) for c in k), v) for k,v in C2.items())))
def cov2(l1,l2):
    (x,m),(y,n) = l1,l2
    if m!=n: return 0
    return C2.get(sub(x,y),0)
res={}
for mu in range(4):
    e = ((0,0,0,0),mu)
    T = Y_terms(e)
    q = EYY(T,T,cov2)
    res[mu]=q
    print(f"direction {mu}: #terms {len(T)}, E|Y^(2)|^2 = {q} = {float(q):.6f}")
