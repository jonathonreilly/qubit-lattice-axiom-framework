# Independent test of the theorem in port1796.txt (Z(v) <= A for every v in a gapless vacuum):
# free photons with the stress P(-Box) T, P(0)=1. P = Chebyshev polynomial of degree n on [1,S], S=4^K, normalised at 0.
# It is tiny on K octaves, so w'(b) = o(b^5) there, and it must explode above S.
# r(b) = w'(b)^2/w(b)^2.   dZ(v) = Z'(v)-Z(v) = -1/2 sum_j 2^{-j-1} log r(2^j v).   Compare the weight 3*4^{-j-1}.
import math
def logabsP(s,n,S):
    c0=(S+1)/(S-1); L0=n*math.acosh(c0)              # log 2T_n(c0) up to exp small
    l0=L0+math.log1p(math.exp(-2*L0))
    y=(S+1-2*s)/(S-1)
    if abs(y)<=1:
        v=2*abs(math.cos(n*math.acos(max(-1,min(1,y)))))
        return (math.log(v) if v>1e-300 else -700)-l0
    a=n*math.acosh(abs(y)); return a+math.log1p(math.exp(-2*a))-l0
def inner(m,b):     # int_m^b (w^2-m^2)^{5/2} dw
    if m>=b: return 0.0
    q=math.sqrt(b*b-m*m); m2=m*m
    if q/b<0.05:    # near the end: w=m+u, (2mu)^{5/2}
        u=b-m; return (2*m)**2.5*u**3.5/3.5*(1+u/(2*m)*2.5*3.5/4.5)
    return b*q**5/6-5*m2*b*q**3/24+5*m2*m2*b*q/16-5*m2**3/16*math.log((b+q)/m) if m>0 else b**6/6
def logr(b,n,S,N):
    # midpoint rule in m on [0,b], refined near 0 and spread logarithmically
    xs=[]; tot0=0.0; logs=[]
    lo=math.log(1e-3*min(b,1.0)); hi=math.log(b); h=(hi-lo)/N
    for i in range(N):
        m=math.exp(lo+(i+.5)*h); w=m**4*inner(m,b)*h
        if w<=0: continue
        tot0+=w; logs.append(math.log(w)+2*logabsP(m*m,n,S))
    M=max(logs); return M+math.log(sum(math.exp(x-M) for x in logs))-math.log(tot0)
def run(K,Lv,N=6000):
    S=4.0**K; n=max(1,round((Lv+math.log(2))/math.acosh((S+1)/(S-1))))
    J=26; ks=list(range(-3,K+3)); cache={}
    for e in range(-3,K+3+J): cache[e]=logr(2.0**e,n,S,N if e<=K+3 else 1500)
    a=[(-.5*sum(2.0**(-j-1)*cache[k+j] for j in range(J)),k) for k in ks]
    c=[(-.5*sum(3*4.0**(-j-1)*cache[k+j] for j in range(J)),k) for k in ks]
    dip=max((-.5*cache[k],k) for k in ks)
    return n,dip,max(a),max(c)
if __name__=="__main__":
    print("  K    L     n   largest dip z'-z (at k)   max dZ, weights 2^-j-1 (at k)   max with weights 3*4^-j-1 (at k)")
    for K in (1,2,3,4,5,6):
        for Lv in (2.0,5.0*K*math.log(2)/2+1,5.0*K*math.log(2)+2,10.0*K*math.log(2)+4):
            n,d,a,c=run(K,Lv)
            print("%3d %5.1f %5d   %7.3f (%d)              %7.3f (%d)                     %7.3f (%d)"%(K,Lv,n,d[0],d[1],a[0],a[1],c[0],c[1]))
