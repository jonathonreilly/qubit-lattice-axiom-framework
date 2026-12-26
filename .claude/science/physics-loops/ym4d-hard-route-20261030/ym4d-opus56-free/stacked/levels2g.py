# Two-gluon levels at order g^2 in the box with twist m=(1,1,1), SU(2), continuum, L=1: degenerate perturbation theory.
# States: two gluons of the same colour a, momenta k1,k2 (units 2 pi) with k_a = 0, other two components +-1/2. omega = sqrt2 pi.
# dE_fi = - A_fi/(4 omega^2), A = -g^2 (exchange + contact)  (tree amplitude aa -> bb, b != a, exchange of the third colour in t and u, contact term)
#         + one-gluon shifts gamma(pol)/(16 pi^2).   Compared with Table 1 of van Baal, hep-ph/0008206.
import numpy as np, itertools
g4=np.diag([1.,-1,-1,-1])
def low(v): return g4@v
def dot(a,b): return a@g4@b
def pols(k):                      # two real linear polarizations: in-plane and along the colour axis a (k_a=0)
    a=[i for i in range(3) if abs(k[i])<1e-9][0]
    e2=np.zeros(3); e2[a]=1; e1=np.cross(e2,k)/np.linalg.norm(k)
    return [np.concatenate([[0],e1]),np.concatenate([[0],e2])]
def V3(e1,p,e2,q,r):              # vertex contracted with e1(p), e2(q), open index rho for r; all incoming, without g f
    return dot(e1,e2)*(p-q)+e2*dot(e1,q-r)+e1*dot(e2,r-p)
def amp(k1,e1,k2,e2,p1,e3,p2,e4): # colours a a -> b b; f_abc^2 = 1; overall sign fixed by the contact term
    # t-channel: a(k1) -> b(p1) + c ; vertices f(a,b,c) f(a,b,c')
    def ch(p1,e3,p2,e4):
        q=k1-p1
        J1=V3(e1,k1,e3,-p1,-q)    # incoming k1, -p1, -q
        J2=V3(e2,k2,e4,-p2,q)
        return dot(J1,J2)/dot(q,q)
    # contact for colours (a,a,b,b): f_abc f_abc structure
    cont=2*dot(e1,e2)*dot(e3,e4)-dot(e1,e3)*dot(e2,e4)-dot(e1,e4)*dot(e2,e3)
    return ch(p1,e3,p2,e4)+ch(p2,e4,p1,e3), cont
om=np.sqrt(2)*np.pi
def states(K):
    S=[]
    for a in range(3):
        o=[i for i in range(3) if i!=a]
        mom=[]
        for s,t in itertools.product((.5,-.5),repeat=2):
            v=np.zeros(3); v[o[0]]=s; v[o[1]]=t; mom.append(v)
        for i in range(4):
            for j in range(i,4):
                if np.allclose(mom[i]+mom[j],K):
                    for l1 in range(2):
                        for l2 in range(2):
                            if i==j and l2<l1: continue
                            S.append((a,2*np.pi*mom[i],2*np.pi*mom[j],l1,l2,i==j))
    return S
def matrix(K,gam,sg):
    S=states(np.array(K,float)); n=len(S); H=np.zeros((n,n))
    for x,(a,k1,k2,l1,l2,s1) in enumerate(S):
        H[x,x]+=gam[l1]+gam[l2]
        for y,(b,p1,p2,m1,m2,s2) in enumerate(S):
            if a==b: continue
            K1=np.concatenate([[om],k1]);K2=np.concatenate([[om],k2]);P1=np.concatenate([[om],p1]);P2=np.concatenate([[om],p2])
            e=pols(k1)[l1],pols(k2)[l2],pols(p1)[m1],pols(p2)[m2]
            ex,ct=amp(K1,e[0],K2,e[1],P1,e[2],P2,e[3])
            M=sg*ex+ct
            nf=1.0
            if s1 and l1==l2: nf/=np.sqrt(2)
            if s2 and m1==m2: nf/=np.sqrt(2)
            H[y,x]+= +M*nf/(4*om**2)*16*np.pi**2   # Feynman rules: amplitude = -g^2 (exchange+contact) = -g^2 M, dE = -amplitude/(4 omega^2)
    return H
# gauge check: replace e1 by k1: amplitude must vanish
def gauge(sg):
    k1=2*np.pi*np.array([.5,.5,0]);k2=-k1;p1=2*np.pi*np.array([.5,0,.5]);p2=-p1
    K=[np.concatenate([[om],v]) for v in (k1,k2,p1,p2)]
    ex,ct=amp(K[0],K[0],K[1],pols(k2)[0],K[2],pols(p1)[0],K[3],pols(p2)[0]); ex2,ct2=amp(K[0],K[0],K[1],pols(k2)[1],K[2],pols(p1)[1],K[3],pols(p2)[0])
    return sg*ex+ct, sg*ex2+ct2
for sg in (1,-1): print('gauge check, sign',sg,gauge(sg))
sg=min((1,-1),key=lambda s:abs(gauge(s)[0])+abs(gauge(s)[1]))
g0=-3.2952394
def show(H):
    w=np.linalg.eigvalsh(H); return ' '.join('%.2f'%x for x in w)
print('sign used',sg,' symmetric:',np.abs(matrix((0,0,0),(0,0),sg)-matrix((0,0,0),(0,0),sg).T).max())
print('K=0, equal one-gluon shifts      :',show(matrix((0,0,0),(g0,g0),sg)))
for d in ((-5.43,-1.16),(-1.16,-5.43)): print('K=0, shifts',d,':',show(matrix((0,0,0),d,sg)))
print('published                   : -92.08 -91.93 (-41.26)x3 (-22.90)x2 (-7.39)x3 (-6.59)x3 (7.53)x3 (14.74)x3 25.56 (36.07)x2 (36.38)x2')
for K in ((1,0,0),(1,1,0),(1,1,1)):
    for d in ((g0,g0),(-5.43,-1.16),(-1.16,-5.43)): print('K=',K,'shifts',d,':',show(matrix(K,d,sg)))
