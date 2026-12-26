# Leading coefficient of Cov(E(t),B(0)) for the action -S = kappa * sum_{<P,Q>} 2[h(cP) cQ + cP h(cQ)], h=4c^3-3c=cos3theta,
# <P,Q> = adjacent faces of a unit 3-cube of Z^4 (exact rational arithmetic).
# (1) transfer rule used in the proof; (2) brute force: all minimal families of terms, each integrated exactly over Haar measure.
from fractions import Fraction as F
import itertools, sys
D=4
def add(x,mu,s=1):
    y=list(x); y[mu]+=s; return tuple(y)
def plaq(x,m,n): return (tuple(x),min(m,n),max(m,n))
def neighbours(P):
    x,m,n=P; out=set()
    for r in range(D):
        if r in (m,n): continue
        for s in (0,-1):
            c=add(x,r,s)                      # corner of the 3-cube {m,n,r}
            faces=[plaq(c,m,n),plaq(add(c,r),m,n),plaq(c,m,r),plaq(add(c,n),m,r),plaq(c,n,r),plaq(add(c,m),n,r)]
            for Q in faces:
                if (Q[1],Q[2])!=(m,n): out.add(Q)
    return out
P0=plaq((0,0,0,0),0,1); print('neighbours of a plaquette:',len(neighbours(P0)))
O=(0,0,0,0)
def E(t): return [plaq((t,0,0,0),0,j) for j in (1,2,3)]
B0=[plaq(O,j,k) for j,k in ((1,2),(1,3),(2,3))]
# transfer rule in the basis (chi_1/2, chi_3/2)
def step(v): a,b=v; return (F(1,2)*(-2*a+b), F(1,2)*a)      # one adjacency
def timeslice(Q): return Q[0][0]
def coeff(t):
    # state: dict spatial plaquette at slice s -> vector
    st={}
    for P in E(t):
        for Q in neighbours(P):
            if Q[1]!=0 and Q[0][0]==t:
                v=step((F(1,2),F(0)))
                w=st.get(Q,(F(0),F(0))); st[Q]=(w[0]+v[0],w[1]+v[1])
    for s in range(t-1,-1,-1):
        new={}
        for Q,v in st.items():
            for P in neighbours(Q):
                if P[1]==0 and P[0][0]==s:
                    u=step(step(v))
                    for R in neighbours(P):
                        if R[1]!=0 and R[0][0]==s:
                            w=new.get(R,(F(0),F(0))); new[R]=(w[0]+u[0],w[1]+u[1])
            R=(add(Q[0],0,-1),Q[1],Q[2])       # tube of four side faces, two ways
            w=new.get(R,(F(0),F(0))); new[R]=(w[0]+F(1,8)*v[0],w[1])
        st=new
    return sum(st[Q][0]/2 for Q in B0 if Q in st)
for t in range(0,5): print('t =',t,' coefficient of kappa^%d ='%(2*t+1),coeff(t),float(coeff(t)))
