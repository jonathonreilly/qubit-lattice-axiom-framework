import math
E=((0,1),(1,0),(1,1))
def logdet4(n,M3,M4):   # direct sum over all four momenta
    t=0.0
    for e1,e2 in E:
        for a in range(n):
            for b in range(n):
                for c in range(M3):
                    for d in range(M4):
                        t+=math.log(4*(math.sin(math.pi*(2*a+e1)/(2*n))**2+math.sin(math.pi*(2*b+e2)/(2*n))**2+math.sin(math.pi*c/M3)**2+math.sin(math.pi*d/M4)**2))
    return t
def om(k1,k2,k4): return 2*math.asinh(math.sqrt(math.sin(k1/2)**2+math.sin(k2/2)**2+math.sin(k4/2)**2))
def PG(n,M3,M4):
    t=0.0
    for e1,e2 in E:
        for a in range(n):
            for b in range(n):
                for c in range(M4):
                    x=math.exp(-M3*om(math.pi*(2*a+e1)/n,math.pi*(2*b+e2)/n,2*math.pi*c/M4)); t+=2*(math.log1p(x)-math.log1p(-x))
    return t
print('det L0 at n=M3=M4=1:',math.exp(logdet4(1,1,1)))
for n,M3,M4 in ((1,1,1),(1,3,2),(2,1,3),(2,3,1),(3,2,2),(2,5,4)):
    lhs=-2*logdet4(n,M3,M4)+logdet4(n,2*M3,M4)
    print((n,M3,M4),'2logD(M3,M4)-logD(2M3,M4)=%.12f  formula (2.2)=%.12f'%(lhs,PG(n,M3,M4)))
for n,M in ((1,4),(2,4),(2,6),(3,6)):
    lhs=-4*logdet4(n,M,M)+logdet4(n,2*M,2*M)
    print((n,M),'Phi_G direct %.10f  2P(M,M)+P(M,2M) %.10f'%(lhs,2*PG(n,M,M)+PG(n,M,2*M)))
# Lemma 2.1: smallest integer m for given eta such that all three inequalities hold for n=1..12
def ok(n,m,eta):
    M=m*n; w=2*math.asinh(math.sin(math.pi/(2*n))); e=math.exp(-(1-eta)*w*M)
    if (1-eta)*w*M<2: return False
    if 2*PG(n,M,M)+PG(n,M,2*M)>e/26: return False
    for M4 in sorted(set([1,2,3,max(1,M//2),max(1,M-1),M])):
        if M4<=M and PG(n,M,M4)>e/4: return False
    return True
for eta in (0.5,0.3):
    for m in range(1,40):
        if all(ok(n,m,eta) for n in range(1,7)): print('eta=%.1f: first m that works for n=1..6: %d'%(eta,m)); break
