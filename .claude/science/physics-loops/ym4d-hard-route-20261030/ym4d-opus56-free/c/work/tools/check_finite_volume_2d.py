# Theorem 6 (b) in finite volume and (c), tested on the exactly solvable case beta_01 = b, all other couplings 0 (d = 4).
# Z(N) = c^{..}(1+sum_j r_j^A)^{|Y|};  the twist changes the sign of the half-integer spins in EVERY copy y in Y.
# loop in one copy: <1/2 tr U_C>_N with area a=TR inside a torus of area A:
#   sum over (j outside, j' inside) with |j-j'|=1/2 : r_j^{A-a} r_j'^{a} * (multiplicity 1 for each pair in the fusion j x 1/2) / (2 * sum r_j^A)
# (torus: sum_j sum_{j' in j x 1/2} r_j^{A-a} r_{j'}^{a} * d-factors; for a contractible loop the weights are d_j^{chi(out)} d_j'^{chi(in)} with chi(out)=-1, chi(in)=1.)
from math import lgamma,log,exp,log1p
def I(nu,x):
    t=[(2*k+nu)*log(x/2)-lgamma(k+1)-lgamma(k+nu+1) for k in range(int(4*x)+200)]
    m=max(t); return m+log(sum(exp(u-m) for u in t))
def lr(b,J=80):
    l1=I(1,b); return [I(n+1,b)-l1 for n in range(J)]      # n=2j=0,1,...
def lse(v):
    m=max(v); return m+log(sum(exp(u-m) for u in v))
bad=cnt=0; worst=-1e9; wl=-1e9; wp=-1e9
for b in (0.3,0.7,1,2,4,8,16):
    L=lr(b)
    def S(A): return sum(exp(A*x) for x in L[1:])
    for (n0,n1,n2,n3) in ((1,1,1,1),(2,2,1,1),(3,2,1,1),(4,4,1,2),(4,6,2,2),(8,8,1,1),(12,8,3,1),(16,16,1,1)):
        Y=4*n2*n3; A=2*n0*n1
        # log eps without underflow: 2 log(1+S)-log(1+S') = log(1+(2S+S^2-S')/(1+S')); 2S+S^2-S' = 2S + 2 sum_{i<j} x_i x_j
        ls=lse([A*x for x in L[1:]])
        if ls>-30:
            eps=Y*(2*log1p(S(A))-log1p(S(2*A))); leps=log(eps)
        else: leps=log(2*Y)+ls
        if leps>log(0.01): continue
        lq=log(50)+leps; sig=-lq/(2*n0*n1)
        for k in (1,2,3):
            N0,N1=2**k*n0,2**k*n1; YN=4**k*n2*n3; AN=N0*N1
            # g = YN*log((1+S)/(1+S_tw)), S-S_tw = 2*sum over half-integer spins
            lodd=lse([AN*L[i] for i in range(1,len(L),2)])
            lg=log(YN)+(log(log1p(S(AN))-log1p(sum((-1)**i*exp(AN*x) for i,x in enumerate(L) if i>0))) if lodd>-25 else log(2)+lodd)
            lb=log(0.03)-sig*AN; cnt+=1; worst=max(worst,lg-lb)
            if lg>lb+1e-9: bad+=1; print("twist",b,(n0,n1,n2,n3),k,lg,lb)
            lz=log1p(S(AN))
            for T in range(1,N0//2+1):
                for R in range(1,N1//2+1):
                    a=T*R
                    lW=lse([(AN-a)*x+a*L[j]+log((j+1)/(i+1)) for i,x in enumerate(L) for j in (i-1,i+1) if 0<=j<len(L)])-log(2)-lz
                    lB=log(3)-sig*a; cnt+=1; wl=max(wl,lW-lB)
                    if lW>lB+1e-9: bad+=1; print("loop",b,(n0,n1,n2,n3),k,T,R,lW,lB)
            for R in range(1,N1//2+1):
                lc=lse([N0*(N1-R)*x+N0*R*L[j] for i,x in enumerate(L) for j in (i-1,i+1) if 0<=j<len(L)])-log(4)-lz
                lB=log(2)-sig*N0*R; cnt+=1; wp=max(wp,lc-lB)
                if lc>lB+1e-9: bad+=1; print("polyakov",b,(n0,n1,n2,n3),k,R,lc,lB)
print("cases",cnt,"violations",bad,"largest value/bound: twist %.3f loop %.3f polyakov %.3f"%(exp(worst),exp(wl),exp(wp)))
