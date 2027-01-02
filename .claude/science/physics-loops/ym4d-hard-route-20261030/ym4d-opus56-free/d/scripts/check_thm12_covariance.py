# Check of the linear algebra in the proof of Theorem 12 (one colour, phase th).
# On the torus (Z/s)^4 with a flat background (phase e^{i th_mu} on the links that cross in direction mu):
#  K0 = covariance of the curl of Y, Y in N_0 (zero on the comb tree and on the four axis links), precision d^* W d^, W = 1 or a diagonal positive W
#  K1 = the same for all 1-forms (= d Q^{-1} d^* in momentum space)
# Claims: K1 - K0 >= 0, rank <= 4 per colour, trace <= 4/c_2;  K1 is translation invariant away from the crossing links.
import cmath, math, random, sys
random.seed(5)
def run(s, th, wdiag):
    sites=[(a,b,c,d) for a in range(s) for b in range(s) for c in range(s) for d in range(s)]
    idx={x:i for i,x in enumerate(sites)}
    v=len(sites)
    def step(x,mu):
        y=list(x); y[mu]+=1; ph=1
        if y[mu]==s: y[mu]=0; ph=cmath.exp(1j*th[mu])
        return tuple(y),ph
    link=lambda x,mu: 4*idx[x]+mu
    # tree: comb: path from 0: change coordinate 0 first, then 1,2,3. tree links: (x,mu) with x_nu=0 for nu>mu, not crossing
    fixed=set()
    for x in sites:
        for mu in range(4):
            if all(x[nu]==0 for nu in range(mu+1,4)) and x[mu]<s-1: fixed.add(link(x,mu))
    assert len(fixed)==v-1
    for mu in range(4):
        x=[0,0,0,0]; x[mu]=s-1
        fixed.add(link(tuple(x),mu))
    free=[l for l in range(4*v) if l not in fixed]
    assert len(free)==3*v-3
    planes=[(m,n) for m in range(4) for n in range(m+1,4)]
    rows=[]
    for x in sites:
        for (m,n) in planes:
            r={}
            # (dY)_p = Y(x,m) + tau_m Y(x+m,n) - tau_n Y(x+n,m) - Y(x,n), based at x
            xm,pm=step(x,m); xn,pn=step(x,n)
            for (l,c) in ((link(x,m),1),(link(xm,n),pm),(link(xn,m),-pn),(link(x,n),-1)):
                r[l]=r.get(l,0)+c
            rows.append(r)
    P=len(rows)
    W=[wdiag[i%6] for i in range(P)]
    def orth(cols):
        # orthonormal basis (w.r.t. weight W^{1/2}) of the span of the columns W^{1/2} d e_l, modified Gram-Schmidt
        basis=[]
        pos={l:i for i,l in enumerate(cols)}
        M=[[0j]*P for _ in cols]
        for i,r in enumerate(rows):
            for l,c in r.items():
                if l in pos: M[pos[l]][i]+=c*math.sqrt(W[i])
        for vec in M:
            for _ in range(2):
                for b in basis:
                    ip=sum(bi.conjugate()*xi for bi,xi in zip(b,vec) if bi!=0)
                    if ip!=0: vec=[xi-ip*bi for bi,xi in zip(b,vec)]
            nn=math.sqrt(sum(abs(z)**2 for z in vec))
            if nn>1e-9: basis.append([z/nn for z in vec])
        return basis
    # basis of N_0 part first, then add the other links
    b0=orth(free)
    allb=orth(free+sorted(fixed))
    extra=allb[len(b0):]
    # K1-K0 = W^{-1/2} (sum over extra |e><e|) W^{-1/2}
    tr=sum(sum(abs(e[i])**2/W[i] for i in range(P)) for e in extra)
    # diagonal of K1 for plane (0,1): translation invariance in the interior and momentum formula (W=1 only)
    diag=[sum(abs(b[i])**2 for b in allb)/W[i] for i in range(P)]
    d01=[diag[6*idx[x]] for x in sites]
    return len(free),len(b0),len(extra),tr,min(d01),max(d01)
for s,th in ((2,(0.,0.,0.,0.)),(2,(0.7,1.9,-0.4,2.5)),(3,(0.3,0.,1.1,-2.0))):
    for wd in ((1,1,1,1,1,1),(1.0,0.5,0.8,1.3,0.6,1.1)):
        if s==3 and wd!=(1,1,1,1,1,1): continue
        nf,n0,ne,tr,a,b=run(s,th,wd)
        ex=''
        if wd==(1,1,1,1,1,1):
            # momentum formula
            tot=0.
            for k in [(i,j,l,m) for i in range(s) for j in range(s) for l in range(s) for m in range(s)]:
                q=[4*math.sin((2*math.pi*k[m]+th[m])/(2*s))**2 for m in range(4)]
                if sum(q)>1e-12: tot+=(q[0]+q[1])/sum(q)
            ex=' momentum formula %.12f'%(tot/s**4)
        print('s=%d th=%s W=%s: dim N_0=%d rank(d on N_0)=%d extra rank=%d trace(K1-K0)=%.6f bound 4/c_2=%.3f diag K1 in [%.12f, %.12f]%s'%(s,th,'1' if wd==(1,1,1,1,1,1) else 'diag',nf,n0,ne,tr,4/min(wd),a,b,ex))
        sys.stdout.flush()
