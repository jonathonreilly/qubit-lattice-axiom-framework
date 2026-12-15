"""Exercise the worst-case recursion with rational upper and lower bounds."""
from fractions import Fraction as Q
from itertools import product

for r, q, w, p in product([1, 5, 31], [Q(1,8),Q(1,2)], [Q(3,4),Q(7,8)], [2,101]):
    # Toy values of fixed geometry and C_* test the recursion only.
    R, J0, Cstar = 3, 4, 9
    A=R*J0*p*w
    a=1-w
    J=0
    while 2**J*a < A-w:
        J+=1
    rho=w-q
    L=Q(r)  # upper bound log(r+1)
    g0=Q(101*r)
    E=(4*(Cstar+4))*(g0+2**(3*J)*(r+L/a))/rho
    assert g0-rho*E/2 <= -Cstar*r
    initial=E
    v=q+rho/2
    j=0
    for axis in range(3):
        x=Q(1)
        while x < A:
            y=min(A, 2*x-w)
            assert (y-v)/(x-v)<=2 and y/(x-v) <= 2+1/a
            j+=1
            dt=rho*Q(2)**(j-3*J)/4
            E=E/2-L/a
            assert E>=initial/2**j-2*L/a
            assert (2+1/a)*L-dt*E <= -Cstar*r
            v+=dt
            assert v<w
            x=y
    assert j==3*J and v==w-rho*Q(2)**(-j-1)
    assert (2+1/a)*L-rho*Q(2)**(-3*J-2)*r>0 # weak energy would miss
# Heat data supported on two separate copies of a 3-cycle with translations.
# Products of eigenfunctions on different copies vanish even for kernels
# which are positive semidefinite with nonnegative entries.
assert sum(abs(x*y) for x,y in zip([1]*3+[0]*3,[0]*3+[1]*3)) == 0
print("One-box time budgets, distortion and failed small-energy control passed.")

# Three-time criterion. A common time-linear shift must cancel.
from itertools import combinations_with_replacement
def read(z2,z3,z4):
    H=z2**2/z4
    return H,H*(1-z3**2/(z2*z4))
for low in combinations_with_replacement([Q(0),Q(1,20),Q(1,2),Q(4,5),Q(1)],4):
    x=(Q(1),)+low
    a,b,c=[sum(u**j for u in x) for j in (2,3,4)]
    H,D=read(a,b,c)
    assert read(9*a,27*b,81*c)==(H,D)
    assert 1<=a<=H
    assert sum(u**2*(1-u*b/c)**2 for u in x)==a-b*b/c<=D
    assert sum(u>Q(1,2) for u in x)<=4*H
    if D<=Q(1,4):
        assert sum(u**2 for u in x if u<=Q(1,2))<=16*D
    # A moving position in the leading band contradicts a small moving sum.
    for mask in range(1<<len(x)):
        moving=[u for i,u in enumerate(x) if (1<<i)&mask]
        if sum(u**4 for u in moving)<Q(1,16):
            assert all(u<=Q(1,2) for u in moving)
H,D=read(10000+Q(1,4),10000+Q(1,8),10000+Q(1,16))
assert D/H<Q(1,100000) and D>Q(1,20)
print("Three partition sums, moment identities, level exclusions and normalization passed.")

# Two colors of cuts in periodic time. Test before taking any limits.
import sympy as sp
a,b,u=sp.symbols("a b u")
pairs=[(("AB","AB"),("ABAB",)),(("AB","AABB"),("AAB","ABB"))]
def cuts(words,c):
    lengths=[]
    for w in words:
        idx=[j for j,k in enumerate(w) if k==c]
        if not idx: return None
        lengths += [j-i for i,j in zip(idx,idx[1:]+[idx[0]+len(w)])]
    return sorted(lengths)
# Transfer with a rank-one open cut at zero. The matrices need not commute.
def trprod(words):
    z=sp.Integer(1)
    for word in words:
        M=sp.eye(2)
        for char in word:
            x=a if char=="A" else b
            M=M*sp.Matrix([[1+2*x,2],[2,4+x]])
        z*=M.trace()
    return sp.expand(z)
def Z(j):
    return trprod(("A"*j,)).subs(a,u)
for i,(pos,neg) in enumerate(pairs):
    for color in "AB":
        assert cuts(pos,color)==cuts(neg,color)==([2,2] if i==0 else [1,2,3])
    P,N=trprod(pos),trprod(neg)
    for x in a,b:
        assert (P-N).subs(x,0)==0
    assert sp.expand(P.subs({a:u,b:u})-(Z(2)**2 if not i else Z(2)*Z(4)))==0
    assert sp.expand(N.subs({a:u,b:u})-(Z(4) if not i else Z(3)**2))==0
assert (trprod(("AB","ABAB"))-trprod(("AAB","ABB"))).subs(a,0).expand()!=0
print("Two-color seam cuts, noncommuting transfer control and failed recoloring passed.")
