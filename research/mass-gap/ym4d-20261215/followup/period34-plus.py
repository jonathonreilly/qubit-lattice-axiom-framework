"""P34+ and P34H finite algebra. Run OPENBLAS_NUM_THREADS=1 python3 -E period34-plus.py."""
from fractions import Fraction as Q
from itertools import product
import numpy as np


def dpath(pt):
    pos=[0]*len(pt)
    path=[tuple(pos)]
    for j in reversed(range(max(pt).bit_length())):
        for k in range(len(pos)):
            for _ in range(pt[k]&(1<<j)):
                pos[k]+=1
                path.append(tuple(pos))
    return path


def dyadic():
    for dims in [(1,3,5,7),(8,6,4,3),(11,4,5,8)]:
        paths = {pt:dpath(pt) for pt in product(*(range(k) for k in dims))}
        h=max(dims)
        cost=0
        for pt,path in paths.items():
            for l,x in enumerate(path):
                assert paths[x]==path[:l+1]
            for k,m in enumerate(dims):
                if pt[k]+1<m:
                    q=pt[:k]+(pt[k]+1,)+pt[k+1:]
                    s=1<<((pt[k]^q[k]).bit_length())
                    common=sum(a==b for a,b in zip(path, paths[q]))
                    assert len(path)+len(paths[q])-2*common+1<=8*s
                    cost+=s*s
        assert cost<=128*h**5
        print(dims,"sum a^2/h^5 %.5f" % (cost/h**5))


def cuts():
    rng=np.random.default_rng(184)
    def su2():
        w,x,y,z=(lambda t:t/np.linalg.norm(t))(rng.normal(size=4))
        return np.array([[w+1j*x,y+1j*z],[-y+1j*z,w-1j*x]])
    links={(x,y,d):su2() for x,y,d in product(range(9),range(9),range(2))}
    def link(x,y,d,step):
        p=np.eye(2,dtype=complex)
        for k in range(step):
            p=p@links[x+(d==0)*k,y+(d==1)*k,d]
        return p
    def rect(x,x1,y,y1):
        return (link(x,y,0,x1-x)@link(x1,y,1,y1-y)
                @link(x,y1,0,x1-x).conj().T@link(x,y,1,y1-y).conj().T)
    n=0
    for x,xm,x1,y,ym,y1 in product(range(9),repeat=6):
        if not x<xm<x1 or not y<ym<y1:
            continue
        parent=rect(x,x1,y,y1)
        A=rect(x,xm,y,y1)
        B=rect(xm,x1,y,y1)
        P=link(x,y,0,xm-x)
        assert np.max(abs(P@B@P.conj().T@A-parent))<1e-13
        assert np.max(abs(A@P@B@P.conj().T-parent))>1e-8
        A=rect(x,x1,y,ym)
        B=rect(x,x1,ym,y1)
        P=link(x,y,1,ym-y)
        assert np.max(abs(A@P@B@P.conj().T-parent))<1e-13
        assert np.max(abs(P@B@P.conj().T@A-parent))>1e-8
        n+=1
    print(n,"splits per axis, opposite order rejected")


def exponents():
    h=Q(2,5)
    assert h*5==2 and Q(7,2)*h-1==h and 6+4*h+120*(2*h-1)<-1
    r=Q(401,584)
    assert Q(48,25)*r==Q(401,200)-r==2*Q(1203,1825)
    assert Q(22,9)/2-1 < Q(1,4)
    a=Q(1,3)
    for _ in range(24):
        b=(2+3*a)/7
        assert a<b<Q(1,2) and Q(1,2)-b==Q(3,7)*(Q(1,2)-a)
        assert 4*b-1-Q(3,2)*a==b/2
        assert 2*b-1<b/2 and 4*b-1-3*a<b/2
        assert b-1>-Q(3,2)*b if b>Q(2,5) else b-1<=-Q(3,2)*b
        a=b
    print("P34+ exponents and 24 bootstrap steps, absolute local estimate stalls at 2/5")


if __name__ == '__main__':
    dyadic()
    cuts()
    exponents()
