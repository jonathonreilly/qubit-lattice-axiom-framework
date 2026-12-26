"""HC193 finite tests. Python 3 and NumPy. No Monte Carlo or continuum fit."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import math
import numpy as np

I = np.eye(2, dtype=complex)
A = 1j*np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])

def near(a,b,tol=1e-10):
    np.testing.assert_allclose(a,b,atol=tol,rtol=tol)

def rot(X,t):
    s = np.linalg.norm(X)/math.sqrt(2)
    if s < 1e-14:
        return I
    return math.cos(s*t)*I+math.sin(s*t)*X/s

def ad(U):
    return np.array([[np.trace(Y.conj().T@U@X@U.conj().T).real/2
                      for X in A] for Y in A])

def adstar(U,X):
    return U.conj().T@X@U

def check_modes():
    for th in [0.05, 0.2, math.pi/4]:
        U,V = rot(A[0],th),rot(A[1],th)
        near(np.trace(ad(U)),1+2*math.cos(2*th))
        for fun,c in [(lambda x:x,1.),(ad,7/8)]:
            P,Q=fun(U),fun(V)
            E=np.eye(len(P))
            for i,j in product(range(21),repeat=2):
                B=E-np.exp(2j*np.pi*i/21)*P
                C=E-np.exp(2j*np.pi*j/21)*Q
                assert np.linalg.eigvalsh(B.conj().T@B+C.conj().T@C)[0] >= c*math.sin(th)**2-1e-12
        def cost(t):
            R,S=rot(A[0],th+t),rot(A[1],th-t)
            return 1-(R@S@R.conj().T@S.conj().T).trace().real/2
        h=2e-4
        near(cost(0),2*math.sin(th)**4)
        near((cost(h)+cost(-h)-2*cost(0))/h**2,-8*math.sin(th)**2,6e-7)
        # Two links rotating about the same direction retain an adjoint invariant.
        near(ad(U)@np.array([1.,0.,0.]),np.array([1.,0.,0.]))

def local(d):
    k=2*(d-1)
    origin=(0,)*d
    def step(x,j,h=1):
        return tuple(a+h*(b==j) for b,a in enumerate(x))
    def edge(x,j,h=1):
        return ((x if h==1 else step(x,j,-1)), j), h
    def square(x,i,j,h=1):
        return [edge(x,i),edge(step(x,i),j,h),edge(step(step(x,i),j,h),i,-1),
                edge(step(x,j,h),j,-h)]
    loops=[square(origin,0,j,h) for j in range(1,d) for h in (1,-1)]
    center=(origin,0)
    rough=set(e for loop in loops for e,s in loop)
    assert len(rough)==3*k+1
    faces={}
    for x in product(range(-2,3),repeat=d):
        for i,j in combinations(range(d),2):
            p=square(x,i,j)
            j0=sum(e in rough for e,_ in p)
            if j0:
                faces[tuple(p)]=j0
    hist=Counter(faces.values())
    assert hist[4]==k and hist[3]==0 and hist[2]==8*math.comb(d-1,2)
    assert hist[1]+2*hist[2]==3*k*(k-1)
    outer=Fraction(hist[1]+4*hist[2],k*k)
    slope=Fraction((k+3)**2,k)
    amin=outer/slope
    assert amin=={3:Fraction(13,49),4:Fraction(23,81)}[d]
    assert 1/(6*(1+amin))=={3:Fraction(49,372),4:Fraction(27,208)}[d]
    a=0.43
    for delta in [0,0.0003]:
        def frame(x):
            return rot(A[1],0.31*sum(x))@rot(A[2],0.23*(x[0]+1))
        def link(e):
            x,j=e
            U=rot(A[0],math.acos(-a)) if e==center else rot(A[(j+1)%3],delta*(sum(x)+1))
            return frame(x)@U@frame(step(x,j)).conj().T
        edges={e for p in faces for e,_ in p}
        U={e:link(e) for e in edges}
        def hol(p,Z):
            W=I
            for e,s in p:
                W=W@(Z[e] if s==1 else Z[e].conj().T)
            return W
        X={e:np.zeros_like(I) for e in edges}
        for p in loops:
            W=hol(p,U)
            n=(W-W.conj().T)/2
            n=n/(np.linalg.norm(n)/math.sqrt(2)*k)
            for e,s in p:
                if s==1:
                    X[e]+=n
                    n=adstar(U[e],n)
                else:
                    n=adstar(U[e].conj().T,n)
                    X[e]-=n
        def div(X):
            out={}
            for (x,j),Y in X.items():
                y=step(x,j)
                out[x]=out.get(x,0)+Y
                out[y]=out.get(y,0)-adstar(U[(x,j)],Y)
            return max(np.linalg.norm(z) for z in out.values())
        near(div(X),0.)
        bad=X.copy()
        bad[center]=-bad[center]
        assert div(bad)>1
        norm2=sum(np.linalg.norm(Y)**2/2 for Y in X.values())
        assert 3/k <= norm2 <= 1+3/k+1e-12
        def H(t):
            Z={e:rot(X[e],t)@U[e] for e in edges}
            return np.array([sum(1-hol(p,Z).trace().real/2 for p,j in faces.items()
                                 if (j==4)==central) for central in (True,False)])
        h=0.0004
        hess=(H(h)+H(-h)-2*H(0))/h**2
        if not delta:
            near(hess[0],-a*float(slope),1e-6)
        assert abs(hess[1])<=float(outer)+1e-6
        assert sum(hess)<0

if __name__=="__main__":
    check_modes()
    for dimension in (3,4):
        local(dimension)
    print("HC193 adjoint phase, color, Hessian, incidence and horizontal controls passed.")
