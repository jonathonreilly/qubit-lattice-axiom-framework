# Migdal-Kadanoff map for the SU(2) Wilson weight, dimension d, scale factor b.
# f(chi) = exp(beta(cos chi - 1)), U ~ diag(e^{i chi}, e^{-i chi}); characters sin((n)chi)/sin chi, n = 2j+1.
# One step L -> bL:  coefficients c_n -> c_n^(b^2)  (tiling b^2 plaquettes), then weight -> weight^(b^(d-2)) (moving).
import math
def coeffs(w, M, nmax):
    # w: values at Gauss-type nodes chi_k = pi k/(M+1); class integral (2/pi) int sin^2 f
    out=[]
    for n in range(1,nmax+1):
        s=0.0
        for k in range(1,M+1):
            x=math.pi*k/(M+1)
            s+=w[k-1]*math.sin(n*x)*math.sin(x)
        out.append(s*2/(M+1))
    return out           # a_n = int f * character_n
def step(w,M,b,d,nmax):
    a=coeffs(w,M,nmax)
    c=[a[n-1]/(n*a[0]) for n in range(1,nmax+1)]   # f = a_1 (1+ sum n c_n char_n)
    cc=[x**(b*b) for x in c]
    new=[]
    for k in range(1,M+1):
        x=math.pi*k/(M+1); sx=math.sin(x)
        s=0.0
        for n in range(1,nmax+1):
            s+=n*cc[n-1]*math.sin(n*x)/sx
        new.append(max(s,0.0)**(b**(d-2)))
    m=max(new)
    return [v/m for v in new]
def step_move_first(w,M,b,d,nmax):
    # order used in the record: weight -> weight^(b^(d-2)) (moving), then c_n -> c_n^(b^2) (tiling)
    v=[x**(b**(d-2)) for x in w]
    a=coeffs(v,M,nmax)
    c=[a[n-1]/(n*a[0]) for n in range(1,nmax+1)]
    cc=[x**(b*b) for x in c]
    new=[]
    for k in range(1,M+1):
        x=math.pi*k/(M+1); sx=math.sin(x)
        new.append(max(sum(n*cc[n-1]*math.sin(n*x)/sx for n in range(1,nmax+1)),0.0))
    m=max(new)
    return [y/m for y in new]
def c2(w,M):
    a=coeffs(w,M,2); return a[1]/(2*a[0])
def bess(n,x):
    # I_n(x) e^{-x} by trapezoid in (1/pi) int_0^pi e^{x(cos t-1)} cos nt dt
    K=4000; s=0.5*(1+math.exp(-2*x)*(-1)**n)
    for k in range(1,K):
        t=math.pi*k/K; s+=math.exp(x*(math.cos(t)-1))*math.cos(n*t)
    return s/K
def beta_eff(c):
    lo,hi=1e-6,200.0
    for _ in range(60):
        mid=(lo+hi)/2
        if bess(2,mid)/bess(1,mid)<c: lo=mid
        else: hi=mid
    return (lo+hi)/2
if __name__=="__main__":
    M=600; nmax=90
    for name,st in (("move then tile (record's order)",step_move_first),("tile then move",step)):
        for b in (2,):
            for beta in (12.0,16.0,20.0):
                w=[math.exp(beta*(math.cos(math.pi*k/(M+1))-1)) for k in range(1,M+1)]
                be=[beta_eff(c2(w,M))]
                for _ in range(4):
                    w=st(w,M,b,4,nmax); be.append(beta_eff(c2(w,M)))
                print(name,"b",b,"beta",beta,"drops",[round(be[i]-be[i+1],4) for i in range(4)])
