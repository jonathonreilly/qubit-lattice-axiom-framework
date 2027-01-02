# Independent test of the two-loop coefficient c_1 of 6.4.1 in long twisted boxes N x S^3 (twist in three planes), N odd, N -> infinity:
#   c_1(N/2)/V^2 * e^{N w} = B' N + const,   B' = - sum_{f,i} v_E(f) [beta dE(f,i)] v_B(i)   (sum over the pairs of gluons of the lowest shell),
# dE = first-order shift of the pair energy from the LATTICE tree amplitude (Wilson's action): contact term + exchange of one gluon in the t and u channel.
# The self-energies of the single gluons cancel between the pairs and the gluon that goes around the box.
# The vertices are not taken from a formula: the plaquette is multiplied out over an algebra with nilpotent parameters c_i (c_i^2 = 0),
# and the coefficient of c_1 c_2 c_3 c_4 (or c_1 c_3 c_5) is read off.
import numpy as np, itertools, sys
# ---- algebra: arrays of length 2^n indexed by subsets
def amul(a,b,n):
    r=np.zeros(2**n,complex)
    for i in np.nonzero(a)[0]:
        for j in np.nonzero(b)[0]:
            if i&j==0: r[i|j]+=a[i]*b[j]
    return r
def qmul(p,q,n):                       # (a0 + i a.sigma)(b0 + i b.sigma)
    m=lambda x,y: amul(x,y,n)
    a0,a1,a2,a3=p; b0,b1,b2,b3=q
    return [m(a0,b0)-m(a1,b1)-m(a2,b2)-m(a3,b3),
            m(a0,b1)+m(a1,b0)-(m(a2,b3)-m(a3,b2)),
            m(a0,b2)+m(a2,b0)-(m(a3,b1)-m(a1,b3)),
            m(a0,b3)+m(a3,b0)-(m(a1,b2)-m(a2,b1))]
def qexp(A,n):                          # exp(i A.sigma), A = 3 algebra elements without constant part
    s=sum(amul(x,x,n) for x in A); s2=amul(s,s,n); one=np.zeros(2**n,complex); one[0]=1
    c=one-s/2+s2/24; f=one-s/6
    return [c]+[amul(x,f,n) for x in A]
def plaq(links,n):                      # links: list of 4 (field, sign); returns 1 - (1/2) tr U_p
    r=None
    for A,sg in links:
        q=qexp([sg*x for x in A],n); r=q if r is None else qmul(r,q,n)
    d=-r[0]; d[0]+=1; return d
# ---- fields: leg = (colour, momentum k, polarization e(4), kappa) :  A_mu^colour(x,t) = e_mu exp(i k.(x+mu/2)) exp(kappa (t + mu0/2))
def field(legs,mu,x,t,n):
    A=[np.zeros(2**n,complex) for _ in range(3)]
    for i,(a,k,e,kap) in enumerate(legs):
        if e[mu]==0: continue
        y=np.array(x,float); tt=t
        if mu>0: y=y.copy(); y[mu-1]+=.5
        else: tt=t+.5
        A[a][1<<i]+=e[mu]*np.exp(1j*(k@y))*np.exp(kap*tt)
    return A
def density(legs):                      # coefficient of the product of all c_i in the action per site and time step at (0,0)
    n=len(legs); tot=0
    pos=lambda mu: (np.eye(3,dtype=int)[mu-1],0) if mu>0 else (np.zeros(3,int),1)
    for mu in range(4):
        for nu in range(mu+1,4):
            xm,tm=pos(mu); xn,tn=pos(nu); o=np.zeros(3,int)
            L=[(field(legs,mu,o,0,n),1),(field(legs,nu,xm,tm,n),1),(field(legs,mu,xn,tn,n),-1),(field(legs,nu,o,0,n),-1)]
            tot+=plaq(L,n)[2**n-1]
    return tot
hat=lambda k: 2*np.sin(k/2)
def shell(S):
    best=None; out=[]
    for a in range(3):
        for m in itertools.product(range(S),repeat=3):
            k=np.array([2*np.pi/S*(m[j]+(0 if j==a else .5)) for j in range(3)]); k=(k+np.pi)%(2*np.pi)-np.pi; k[abs(k+np.pi)<1e-9]=np.pi
            out.append((round((hat(k)**2).sum(),9),a,k))
    lo=min(o[0] for o in out); return lo,[(a,k) for v,a,k in out if v==lo]
def pols(k):
    h=hat(k); a=[i for i in range(3) if abs(h[i])<1e-9][0]
    e2=np.zeros(3); e2[a]=1; e1=np.cross(e2,h)/np.linalg.norm(h); return [e1,e2]
four=lambda e: np.concatenate([[0],e])
def run(S):
    k2,mom=shell(S); w=2*np.arcsinh(np.sqrt(k2)/2); norm=1/(S**3*2*np.sinh(w))
    gl=[(a,k,l) for a,k in mom for l in range(2)]
    pairs={}                            # unordered pairs of equal colour, sorted by total momentum mod 2 pi
    for i in range(len(gl)):
        for j in range(i,len(gl)):
            if gl[i][0]!=gl[j][0]: continue
            K=tuple(np.round(((gl[i][1]+gl[j][1])/(2*np.pi/S)))%S+0.); pairs.setdefault(K,[]).append((i,j))
    res=0; cache={}
    tl=0
    for K,st in pairs.items():
        n=len(st); vE=np.zeros(n,complex); vB=np.zeros(n,complex); H=np.zeros((n,n),complex)
        for s,(i,j) in enumerate(st):
            (a,k,l),(b,p,m)=gl[i],gl[j]; e,f=pols(k)[l],pols(p)[m]
            fac=norm*(1/np.sqrt(2) if i==j else 1)
            vE[s]=fac*k2*sum(e[r]*f[r]*np.exp(.5j*(k[r]+p[r])) for r in range(3))
            hk,hp=hat(k),hat(p); z=0
            for r in range(3):
                for q in range(r+1,3):
                    z+=(1j*(hk[r]*e[q]-hk[q]*e[r]))*(1j*(hp[r]*f[q]-hp[q]*f[r]))*np.exp(.5j*(k[r]+k[q]+p[r]+p[q]))
            vB[s]=fac*np.conj(z)
        for x,(i,j) in enumerate(st):
            for y,(c,d) in enumerate(st):
                (a,k,l),(_,kk,ll)=gl[i],gl[j]; (b,p,m),(_,pp,mm)=gl[c],gl[d]
                # in: k, kk with e^{-w t}; out: p, pp with e^{+w t} and conjugate phases
                L=[(a,k,four(pols(k)[l]),-w),(a,kk,four(pols(kk)[ll]),-w),(b,-p,four(pols(p)[m]),w),(b,-pp,four(pols(pp)[mm]),w)]
                G=density(L)
                if a!=b:
                    col=3-a-b
                    for (u,v),(r,t) in (((0,2),(1,3)),((0,3),(1,2))):
                        q=L[u][1]+L[v][1]; q2=L[r][1]+L[t][1]
                        h=hat(q); h2=(h**2).sum()
                        jl=np.array([density([L[u],L[v],(col,-q,np.eye(4)[mu],0.)]) for mu in range(4)])
                        # the second current carries momentum q2 = -q up to a multiple of 2 pi; use its own momentum for the test field
                        jr=np.array([density([L[r],L[t],(col,-q2,np.eye(4)[mu],0.)]) for mu in range(4)])
                        # phase between test fields exp(-i q2.(x+mu/2)) and exp(+i q.(x+mu/2)): q2 = -q + 2 pi z gives the factor exp(-i pi z_mu)
                        z=np.round((q2+q)/(2*np.pi)); ph=np.array([1.]+[np.exp(-1j*np.pi*z[r_]) for r_ in range(3)])
                        jr=jr/ph
                        if abs(h@jl[1:])>1e-9 or abs(h@jr[1:])>1e-9: raise SystemExit('current not conserved %g %g'%(abs(h@jl[1:]),abs(h@jr[1:])))
                        G-=jl[0]*jr[0]/h2+(jl[1:]@jr[1:])/h2          # Feynman-type static propagator; conserved currents
                H[y,x]=G*S**3*norm**2*(1/np.sqrt(2) if i==j else 1)*(1/np.sqrt(2) if c==d else 1)
        res+=-(vE@H@vB)
        tl+=(vE@np.conj(vE)+vB@np.conj(vB)).real
    return w,res,len(gl),sum(len(v) for v in pairs.values())
if __name__=='__main__':
    for S in [int(x) for x in sys.argv[1:]]:
        w,B,ng,ns=run(S); print('S=%d  w=%.8f  gluons %d  pairs %d   B\' = %.10f  (imag %.1e)'%(S,w,ng,ns,B.real,abs(B.imag)),flush=True)
