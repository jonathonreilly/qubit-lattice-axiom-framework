import math
# (S2): (c) for every integer L, 2^k n0 <= L < 2^(k+1) n0, k>=1, same sigma. worst case constants, relative to q-powers, q<=1/2
def S2(k,q,M=40):
    lq=math.log2(q)
    Q=lambda p: 2.0**(lq*2.0**p) if lq*2.0**p>-900 else 0.0
    # start value x^L_k  by (Cc), j=0, ratio <2
    a=0.004 if True else 0; S0E=0.54*0.02; S0N=0.54*0.0041
    xL=(2*(a+S0E)+2*S0N)*Q(k); assert xL<=0.01, xL
    # exponentwise bounds: x^L_m <= 0.1*(10 x^L_k)^(2^(m-k))
    lx=math.log2(10*(2*(a+S0E)+2*S0N)*1.0)+lq*2.0**k
    X=lambda m: 0.1*2.0**max(lx*2.0**(m-k),-1000)
    # y^L_p(m), m>=k+1
    def y(m,p):
        l=math.log2(X(m-1)) if X(m-1)>0 else -1000
        for _ in range(p-(m-1)): l=math.log2(2.42)+2*l
        return 2.0**max(l,-1000)
    def d1(m,p): # d_1(L;[m;p,p]), m>=k,p>=m+1
        v=X(m)
        for pp in range(m+1,p): v=4*v+2*0.6*y(m+1,pp-1)**2+y(m+1,pp)
        return v
    # start of the odd part at m=k, transverse exponent 2k+2
    if k==1: o0=0.54*0.0041*16
    else: o0=0.5*(9*(9*2.7e-4+5.006e-3)+5.006e-3)
    S0=0.54*0.0041*4**(k+1)*Q(k); c=o0*(1+S0); cs=[c]
    for m in range(k+1,min(k+M,60)):
        mp=m-1; pp=k+mp+2
        if mp-k<6: dd=d1(mp,pp)
        else: dd=0.0
        o=math.exp(dd)*c*c            # relative to X_m = q^(2^(m-1) L/n0)
        g=2.01*o
        yy=0.0028                      # y^L_{k+m} <= .0028 q_{k+m} <= .0028 X_m
        if m-k<6 and Q(k+m)>1e-290: assert y(m,k+m)<=0.0028*Q(k+m)*(1+1e-9),(m,y(m,k+m)/Q(k+m))
        c=0.5*(9*g+5.006*yy); cs.append(c)
    return xL,max(cs),cs[:4]
for q in (0.5,0.3,0.01):
    for k in (1,2,3,5): 
        r=S2(k,q); assert r[1]<=0.037; print("q",q,"k",k,"x^L_k %.4g"%r[0],"max const %.4f"%r[1],["%.4f"%z for z in r[2]])
# (S1): stage recursion for arbitrary shapes; u_0(K-1)<=.02 q_{K-1}; u_{f+1}<=3.08u+.972u^2 ; then recursion u->c_f u^2. total error in units q_{K-1}
import itertools
def S1(K,q,gaps,d=4):
    lq=math.log2(q); qK=2.0**(lq*2.0**(K-1)); u=0.02*qK; h=[1,2.006,4.04,8.2]; c=[0,0.6,2.42,10,50]
    err=0.0
    for f in range(d):
        nd=d-f
        if f>0:
            for _ in range(gaps[f-1]):
                assert u<=0.01; err+=4*0.54*sum(h[:nd])*u; u=c[nd]*u*u
        assert u<=0.01; err+=4*0.54*u
        if f<d-1: u=3.08*u+0.972*u*u
    # plus |<F>_{2^K n}-<F>_inf|
    t=0;p=K-1
    while lq*2.0**p>-900 and p<K+12: t+=0.7*2.0**(lq*2.0**p); p+=1
    return (err+t)/qK
print("S1: max total error / q_{K-1}:",max(S1(K,q,g) for K in (4,5,6) for q in (0.5,0.4,0.1) for g in itertools.product(range(4),repeat=3)))
