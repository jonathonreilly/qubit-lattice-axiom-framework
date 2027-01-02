# Floating-point GUIDE for the two comparison laws of PLAN 5.9-5.10. Direction and criteria fixed before the run:
#  (i) law with intensity 1/P: sum of agreements over time splits must grow without bound in log m, largest agreement stay below 1;
#  (ii) pair with intensities 1/P^2 and mu, observed through a shell at distance R: the sum must stay bounded in m,
#       and the largest agreement must approach one as R grows.
# Mark: one column, spin at time 0 (spatial splits have agreement 0 and the coverage fraction cancels from the ratio).
# Boxes are sets of cells; cells have length one here, period P=m, mesh limit taken (sites dense).
import math, itertools
def rho(lam,u): return math.exp(-2*lam*u)
def arc_law(points, lam, P):
    """joint law of spins at sorted points on a circle of length P (sum over sign vectors)"""
    k=len(points); gaps=[(points[(i+1)%k]-points[i])%P if k>1 else P for i in range(k)]
    out={}
    for s in itertools.product((1,-1),repeat=k):
        t=1.0
        for i in range(k): t*=(1+s[i]*s[(i+1)%k]*rho(lam,gaps[i]))
        out[s]=t
    Z=sum(out.values()); return {s:t/Z for s,t in out.items()}
def pred(a,b,u,v,lam):
    x,y=rho(lam,u),rho(lam,v); return (a*x+b*y)/(1+a*b*x*y)
def lcell(n): return (n+1)//2+math.isqrt(n-1)+1
def levels(m):
    n=m; out=[]
    while n>64: l=lcell(n); out.append((n,l)); n=l
    return out,n
def norms(points_coef, lam, P, D, A, B):
    """E<U,V> and E|z|^2 for the mark sum c_i S(t_i); D,A,B open arcs (left,right) or None for the full circle"""
    ends=[]
    for arc in (D,A,B):
        if arc is not None: ends+= [arc[0]%P, arc[1]%P]
    ts=[t%P for t,_ in points_coef]
    pts=sorted(set(ends)|set(ts)); law=arc_law(pts,lam,P); ix={p:i for i,p in enumerate(pts)}
    def inside(t,arc):
        if arc is None: return True
        w=(arc[1]-arc[0]); w=w if w>0 else w%P
        return 0<((t-arc[0])%P)<w
    def F(s,arc):
        tot=0.0
        for t,c in points_coef:
            if inside(t,arc):
                if arc is None: continue
                u=(t-arc[0])%P; v=(arc[1]-t)%P
                tot+=c*pred(s[ix[arc[0]%P]],s[ix[arc[1]%P]],u,v,lam)
            else: tot+=c*s[ix[t%P]]
        return tot
    uv=zz=0.0
    for s,p in law.items():
        d=F(s,D); b=F(s,B); a=F(s,A)
        h=sum(c*s[ix[t%P]] for t,c in points_coef)
        uv+=p*(b-d)*(a-d); zz+=p*(h-d)**2
    return uv,zz
def level_sum(m,n,l,comps):
    """averages over all origins; box = cells o..o+n-1; observed exterior sites touch the box ends"""
    P=float(m); num=den=0.0; e=1e-9
    for o in range(m):
        if n==m: D=None; A=(o+0.5-e,o+0.5+l-e); B=(o+0.5+m//2-e,o+0.5+m//2+l-e)
        else: D=(o+0.5,o+0.5+n); A=(o+0.5,o+0.5+l); B=(o+0.5+n-l,o+0.5+n)
        for lam,pc in comps:
            hit=lambda arc: arc is None or any(0<((t-arc[0])%P)<(arc[1]-arc[0]) for t,_ in pc)
            if not hit(D): continue
            uv,zz=norms(pc,lam,P,D,A,B); num+=uv; den+=zz
    return max(num,0)/den if den else 0.0
def report(name, comps_of_m, ms):
    for m in ms:
        lv,w=levels(m); r=[level_sum(m,n,l,comps_of_m(m)) for n,l in lv]
        print(f'{name} m={m}: levels {len(lv)} leaf {w} sum {sum(r):.4f} max {max(r):.4f} first {r[0]:.4f} rest {sum(r[1:]):.4f}')
print('(i) intensity 1/P, mark S(0)')
report(' slow', lambda m:[(1.0/m,[(0.0,1.0)])], (128,256,512,1024,2048,4096))
print('(ii) intensities 1/P^2 and mu=0.05, each predicted from a shell at distance R')
for R in (10,20,40):
    def comps(m,R=R):
        out=[]
        for lam in (1.0/m**2,0.05):
            x=rho(lam,R); c=x/(1+x*x) if False else x*(1-x*x)/(1-x**4)
            out.append((lam,[(-float(R),c),(float(R),c)]))
        return out
    report(f' R={R}', comps, (512,1024,2048))
