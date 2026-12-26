# Referee I: elementary constants of Sections 1-4 (own code)
from math import *

def psi(D, x):
    Q = x; s = 0.0
    for k in range(1, D+1):
        s += 2**(D-k+1)*(exp(Q)-1)**2
        Q = 2*Q + 2*(exp(Q)-1)**2
    return s

print("Psi_D(x)/x^2 at eps_D:")
for D, K, e in ((2,13,1/50.),(3,57,1/1000.),(4,244,1/1000.)):
    m = max(psi(D, e*j/2000.)/(e*j/2000.)**2 for j in range(1,2001))
    print(D, "max ratio on (0,eps] =", m, "claimed K", K, "limit", 2**D*(2**D-1), "theta max", K*e)

# monotone?
for D in (2,3,4):
    prev=0; ok=True
    for j in range(1,200):
        x=j*1e-3/ (1 if D==2 else 4)
        r=psi(D,x)/x**2
        if r<prev-1e-9: ok=False
        prev=r
    print("monotone", D, ok)

# (c): e^{P}-1 <= theta^{2^k} with P <= (8/3)/K theta^{2^k}
for K,th in ((13,0.26),(57,0.057),(244,0.244)):
    P=(8/3.)/K*th
    print("(c) K",K, (8/3.)/K, exp(P)-1, "<=", th)
print("(d) 16/3/244 =", 16/3./244, " 13*that =", 13*16/3./244, " and <= 1/50:", 16/3./244*0.244)

# Section 2 constants
print("arcsinh(s)/s at sqrt3:", asinh(sqrt(3))/sqrt(3))
print("0.279 check: 2*.76/(sqrt3*pi) =", 2*0.76/(sqrt(3)*pi))
print("0.43 check: 0.279*pi/2 =", 0.279*pi/2)
pr=None
for n in range(1,400):
    v=n*2*asinh(sin(pi/(2*n)))
    if pr is not None and v<pr: print("not monotone at",n)
    pr=v
print("n omega_n:", [round(n*2*asinh(sin(pi/(2*n))),5) for n in (1,2,3,4,10,100)])

# Theorem 3
print("Phi^f bound:", 32/64000.+128/506.**2, "<= 1/1000 ;  log(1/.244)=", log(1/.244), " 2/log =", 2/log(1/.244))
print("13*2^-20 =", 13*2.0**-20, "< 1/64000 =", 1/64000.)
# Section 4
print("arcsinh(1) =", asinh(1.0), " .88/2=", .44)
print("(1-e^-y)/y at log2:", .5/log(2), " 0.72*0.4 =", .72*.4)
print("A >= ", 4/log(1/.26))
