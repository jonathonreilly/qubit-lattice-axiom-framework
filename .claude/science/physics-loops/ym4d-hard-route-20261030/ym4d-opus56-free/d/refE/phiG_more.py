import math
def om(k1,k2,k4): return 2*math.asinh(math.sqrt(math.sin(k1/2)**2+math.sin(k2/2)**2+math.sin(k4/2)**2))
def P(n1,n2,M,L,cols=((0,1),(1,0),(1,1))):
    t=0.0
    for e1,e2 in cols:
        for a in range(n1):
            for b in range(n2):
                for c in range(L):
                    x=math.exp(-M*om(math.pi*(2*a+e1)/n1, math.pi*(2*b+e2)/n2, 2*math.pi*c/L))
                    if x>1e-300: t+=2*(math.log1p(x)-math.log1p(-x))
    return t
def PhiG(n,M): return 2*P(n,n,M,M)+P(n,n,M,2*M)
print('n=1, M=3..7:',['%d:%.5f'%(M,PhiG(1,M)) for M in range(3,8)])
print('n=2, M=5..8:',['%d:%.5f'%(M,PhiG(2,M)) for M in range(5,9)])
print('n=3, M=8..12:',['%d:%.5f'%(M,PhiG(3,M)) for M in range(8,13)])
# continuum limit n->infinity of Phi_G(m n)
def cont(m):
    # omega*M = m*sqrt((pi j1)^2+(pi j2)^2+(k4 n)^2)
    def PP(L):  # cross section L*n, length m*n
        t=0.0
        for e1,e2 in ((0,1),(1,0),(1,1)):
            for a in range(-12,13):
                for b in range(-12,13):
                    for c in range(-60,61):
                        q=math.sqrt((math.pi*(2*a+e1))**2+(math.pi*(2*b+e2))**2+(2*math.pi*c/L)**2)
                        x=math.exp(-m*q)
                        if x>1e-300: t+=2*(math.log1p(x)-math.log1p(-x))
        return t
    return 2*PP(m)+PP(2*m)
print('continuum limit m=3,4,5:',cont(3),cont(4),cont(5))
