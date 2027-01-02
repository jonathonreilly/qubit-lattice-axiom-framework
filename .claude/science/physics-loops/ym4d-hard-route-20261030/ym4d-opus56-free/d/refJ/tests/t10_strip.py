# Closing lines for line 1031: twist across a strip pair {N<=|u_2|<=2N} x circle of length L1, N = 2^i L1.
# profile Theta(u_2) linear from 1 (|u_2|<=N) to 0 (|u_2|>=2N).  ||h||^2 = sum over direction-2 bonds of (dTheta)^2.
for L1 in (1,2,3,10,101):
    out=[]
    for i in range(0,7):
        N=2**i*L1
        th=lambda a: 1.0 if a<=N else (0.0 if a>=2*N else 2.0-a/N)
        s=sum((th(a+1)-th(a))**2 for a in range(N,2*N))*2*L1
        out.append(round(s*2**i,6))
    print("L1 =",L1," ||h||^2 * 2^i =",out)
# product prod_{i<=j} min(1, c 2^-i) * 16^j stays bounded:
import math
for c in (1.,10.,1e3,1e6):
    best=0; p=0.
    for i in range(1,200):
        p+=min(0.,math.log(c)-i*math.log(2)); best=max(best,p+i*math.log(16))
    print("c =",c," sup_j 16^j prod = exp(%.1f)"%best)
