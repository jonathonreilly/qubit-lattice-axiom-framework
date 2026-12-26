# Leading coefficient Q_t of Cov(E(t),B(0)) in the model of 6.6.6: plaquette couplings with independent signs on sites and links,
# two "flavours": 1 = fundamental, 2 = adjoint character.  Vectors al (sites), a (links) already multiplied by sqrt(b).
# method 1: transfer matrix on the space links; method 2: brute force from the 4-dim geometry (t = 0, 1, 2)
import numpy as np, itertools, sys
def Q(ts,al,a):
    T=max(ts); L=2*T+5; o=T+2
    al=np.array(al,float); a=np.array(a,float)
    # field f[flavour? no: 2-vector][j][x,y,z] ; start with B: sum over the three plaquettes at o
    sa=np.zeros((3,L,L,L)); sc=np.zeros((L,L,L)); O=np.array([o,o,o]); e=np.eye(3,dtype=int)
    for j,k in ((0,1),(0,2),(1,2)):
        for (jj,base) in ((j,O),(j,O+e[k]),(k,O),(k,O+e[j])): sa[(jj,)+tuple(base)]+=1
        for c in (O,O+e[j],O+e[k],O+e[j]+e[k]): sc[tuple(c)]+=1
    def Dt(s): return np.stack([s+np.roll(s,-1,axis=j) for j in range(3)])   # link <- sites at its ends
    def D(l): return sum(l[j]+np.roll(l[j],1,axis=j) for j in range(3))       # site <- links
    # state after S acting on flavour-1 of B:  psi[i] (i flavour) = a_i a_1 sa + al_i al_1 Dt(sc)
    psi=np.stack([a[i]*a[0]*sa+al[i]*al[0]*Dt(sc) for i in range(2)])
    out=[]; 
    for t in range(T+1):
        out.append(sum(psi[0][(j,)+tuple(O)] for j in range(3)))
        pa=a[0]*psi[0]+a[1]*psi[1]; ps=D(al[0]*psi[0]+al[1]*psi[1])
        q=Dt(ps); psi=np.stack([a[i]*pa+al[i]*q for i in range(2)])
    return out
def brute(t,al,a):
    # plaquettes of Z^4 as (corner tuple, dirs); cells: sites and links
    e=np.eye(4,dtype=int)
    def cells(x,m,n):
        x=np.array(x); s=[tuple(x),tuple(x+e[m]),tuple(x+e[n]),tuple(x+e[m]+e[n])]
        l=[(tuple(x),m),(tuple(x+e[n]),m),(tuple(x),n),(tuple(x+e[m]),n)]
        return set(s),set(l)
    def C(P,R):
        s=len(P[0]&R[0]); l=len(P[1]&R[1]); return s*np.outer(al,al)+l*np.outer(a,a)
    B=[cells((0,0,0,0),j,k) for j,k in ((1,2),(1,3),(2,3))]
    E=[cells((t,0,0,0),0,j) for j in (1,2,3)]
    r=range(-t-1,t+2)
    V=[[cells((s,)+x,0,j) for x in itertools.product(r,repeat=3) for j in (1,2,3)] for s in range(t)]
    tot=0
    for b in B:
        cur=[(b,np.eye(2))]
        for s in range(t):
            new=[]
            for v in V[s]:
                m=sum((C(v,p)@M for p,M in cur if p[0]&v[0]),np.zeros((2,2)))
                if np.any(m): new.append((v,m))
            cur=new
        for p in E: tot+=sum((C(p,q)@M)[0,0] for q,M in cur)
    return tot
if __name__=='__main__':
    al,a=(1.,1.3),(.7,-2.1)
    q=Q([2],al,a); print('check',q,[brute(t,al,a) for t in (0,1,2)])
