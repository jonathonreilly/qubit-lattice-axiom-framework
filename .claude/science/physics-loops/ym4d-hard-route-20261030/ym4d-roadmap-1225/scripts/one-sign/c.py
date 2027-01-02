# (5) and the shape for a single massive shell, spin 0 and 2, by the kernels of the table: weights exp(-rE) q^{1/2} dq/(2E)
from mpmath import mp,quad,exp,sqrt,inf
mp.dps=20
def rd(r,m,spin):
    s=m*m
    k={0:(lambda q:s*s+8*s*q/3+28*q*q/15,lambda q:4*q*q/15,lambda q:4*(q*q+s*q)/3),2:(lambda q:2*s*s/3+4*s*q/9+56*q*q/45,lambda q:2*s*s+4*s*q/3+8*q*q/45,lambda q:4*(2*q*q+5*s*q)/9)}[spin]
    return [quad(lambda p:f(p*p)*p*p*exp(-r*sqrt(s+p*p))/sqrt(s+p*p),[0,1,5,20,60]) for f in k]
for spin in (0,2):
    for r in (2,8,30,100): P,Z,V=rd(r,1,spin); print(spin,r,'(4P+2Z)/(rV)=%.4f I/V=%.3f M/V=%.3f'%((4*P+2*Z)/(r*V),(7*P+Z-8*V)/V,(P+3*Z-4*V)/V))
