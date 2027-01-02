# SU(2), only beta_01 = b nonzero: exactly solvable (product over y of 2d theories). Lemma C.4 (exact SU(2)), test, Theorem 6 against the exact string tension
from math import log,exp,log1p,expm1
def bes(b,nmax):   # ratios a_k = I_k(b)/I_1(b), k=1..nmax, by downward recursion
    N=nmax+40+int(4*b**.5)+int(b); f=[0.]*(N+2); f[N]=1e-300
    for k in range(N,0,-1):
        f[k-1]=f[k+1]+2*k/b*f[k]
        if f[k-1]>1e250: f=[x*1e-250 for x in f]
    return [f[k]/f[1] for k in range(1,nmax+1)]
def z(a,A,tw=0): return sum(((-1)**k if tw else 1)*x**A for k,x in enumerate(a) if x>0 and (A*log(x)>-700))
def o1(a,A): return sum(x**A for k,x in enumerate(a) if k%2==1 and x>0 and A*log(x)>-700)/z(a,A)
worst=0;w2=0;w3=0;cnt=0
for b in [.1,.5,1,2,3,5,8,12,20,40]:
    a=bes(b,60)
    for n0 in (2,3,4,6,10):
        for n1 in (2,3,4,6,10):
            A=n0*n1; Z=z(a,A); o=o1(a,A)
            for R in range(1,n1//2+1):
                p=.25*sum(a[j]**(n0*R)*a[k]**(n0*(n1-R)) for j in range(60) for k in (j-1,j+1) if 0<=k<60)/Z
                th=R/n1; w3=max(w3,p/(o**th+o**(1-th)))
                for T in range(1,n0):
                    S=T*R; W=.5*sum((j+1)/(k+1)*a[j]**S*a[k]**(A-S) for j in range(60) for k in (j-1,j+1) if 0<=k<60)/Z
                    cnt+=1; r=W/(8**(T/n0)*o**(S/A)); r2=W/(4*p)**(T/n0); worst=max(worst,r); w2=max(w2,r2)
print("exact SU(2), %d loops: max W/(8^{T/n0} o^{TR/n0n1}) = %.4f ; max W/(4p)^{T/n0} = %.4f ; max p/(o^th+o^(1-th)) = %.4f"%(cnt,worst,w2,w3))
def L(a,n): # log Z of the box n (d=3 or 4), up to volume factor
    Y=1
    for x in n[2:]: Y*=x
    return Y*log(z(a,n[0]*n[1]))
def eps(a,n):
    m=0
    for i in range(len(n)):
        s=[n[j] if j==i else 2*n[j] for j in range(len(n))]; t=list(s); t[i]*=2
        m=max(m,2*L(a,s)-L(a,t))
    return m
for n in [(1,1,1,1),(2,2,1,1),(4,4,1,1),(10,10,4,4),(6,6,3),(20,20,1)]:
    lo,hi=1e-3,400.
    for _ in range(60):
        m=(lo+hi)/2
        if eps(bes(m,80),n)<=.01: lo=m
        else: hi=m
    a=bes(lo,80); q=50*eps(a,n); A=n[0]*n[1]; sig=-log(a[1])
    best=max((2**k*log(1/q)-4.2)/4**(k+1)/A for k in range(1,9))
    print("n=",n,"largest beta passing the test %.4f; exact sigma*n0n1 = %.3f ; Theorem 6 sigma*n0n1 = %.4f  %s"%(lo,sig*A,best*A,"consistent" if best<=sig else "CONTRADICTION"))
    # Prop C.3 / the chain on the exact values
    for kap in range(1,5):
        Q=q**(2**kap)
        if 65*Q>=1: continue
        ok=True
        for j in range(1,5):
            nn=[2**(kap+j)*n[0],2**(kap+j)*n[1]]; Y=1
            for x in n[2:]: Y*=2**(kap+1+2*j)*x
            AA=nn[0]*nn[1]; lo1=AA*log(a[1])            # log of odd/even in one layer, leading term
            logo=min(log(.5),log(Y)+lo1)                 # o<= Y*o1
            claim=-log(8)+4**(j-1)*(log(65)+2**kap*log(q))
            if logo>claim+1e-9 : ok=False; print("  kappa",kap,"j",j,"exact upper est",logo,"claim",claim)
        print("   Prop C.3 kappa=%d: %s"%(kap,"holds for j=1..4" if ok else "PROBLEM"))
