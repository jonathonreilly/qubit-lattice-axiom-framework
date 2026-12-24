# (ii) of the Gaussian numbers: sup over n, m of  X(pM,2M) e^{p(1-eta/2) omega M}  against the bound of Lemma 2.1; and N_G >= 3 e^{-4 om M}
import math
def om(n): return 2*math.asinh(math.sin(math.pi/(2*n)))
def modes(n,M4):
    o=[]
    for e1,e2 in ((0,1),(1,0),(1,1)):
        A=[math.sin(math.pi*(2*a+e1)/n/2)**2 for a in range(n)];B=[math.sin(math.pi*(2*b+e2)/n/2)**2 for b in range(n)];C=[math.sin(math.pi*q/M4)**2 for q in range(M4)]
        o+=[2*math.asinh(math.sqrt(x+y+z)) for x in A for y in B for z in C]
    return o
for eta in (0.8,0.4,0.2):
    S=lambda y:sum(math.exp(-0.43*y*abs(j)) for j in range(-2000,2001))
    bound=3*S(eta)**3
    w=0;arg=None
    for n in (1,2,3,4,6,8,10):
        for m in (1,2,3,4,6,9,14,20):
            M=n*m
            if n*n*2*M*3>120000: continue
            md=modes(n,2*M);s=sum(math.exp(-M*(x-(1-eta/2)*om(n))) for x in md)
            if s>w:w=s;arg=(n,m)
    print('eta %.1f : sup of  sum e^{-M omega(k)} e^{(1-eta/2) omega M} = %.2f at (n,m)=%s ; bound 3 S(eta m)^2 S(eta) <= %.0f'%(eta,w,arg,bound))
