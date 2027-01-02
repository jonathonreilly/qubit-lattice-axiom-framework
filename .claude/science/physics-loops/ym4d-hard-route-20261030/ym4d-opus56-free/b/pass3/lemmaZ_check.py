# Check of the Z_2 averaging identity behind Lemma Z on small base tori: for arbitrary real couplings J_b,
#   2^{-#links} sum_gamma prod_b exp(J_b gamma(db)) = prod cosh J_b + prod sinh J_b   (and with the twist: minus),
# and with a loop insertion gamma(C): prod_{int} sinh prod_{ext} cosh + prod_{ext} sinh prod_{int} cosh.
import numpy as np, itertools
rng=np.random.default_rng(3)
def run(x,y):
    L=2*x*y; J=rng.normal(size=(x,y))*1.3
    l3=lambda i,j:(i%x)*y+(j%y); l4=lambda i,j:x*y+(i%x)*y+(j%y)
    # rectangle [0,1)x[0,1) of area 1 and a 1x2 one
    def loop(R,T): return [l3(i,0) for i in range(R)]+[l4(R,j) for j in range(T)]+[l3(i,T) for i in range(R)]+[l4(0,j) for j in range(T)]
    C=loop(1,2); inside={(0,0),(0,1)}
    tot=tw=lo=0.0
    for bits in range(2**L):
        g=np.array([1-2*((bits>>k)&1) for k in range(L)])
        e=0.; e2=0.
        for i in range(x):
            for j in range(y):
                s=g[l3(i,j)]*g[l4(i+1,j)]*g[l3(i,j+1)]*g[l4(i,j)]
                e+=J[i,j]*s; e2+=J[i,j]*s*(-1 if (i,j)==(0,0) else 1)
        w=np.exp(e); tot+=w; tw+=np.exp(e2); lo+=w*np.prod(g[C])
    N=2**L; ch,sh=np.cosh(J),np.sinh(J)
    a=ch.prod(); b=sh.prod(); m=np.zeros((x,y),bool)
    for p in inside: m[p]=True
    c=np.where(m,sh,ch).prod()+np.where(m,ch,sh).prod()
    print(x,y,"untwisted",tot/N,a+b,"twisted",tw/N,a-b,"loop",lo/N,c)
run(2,2); run(2,3); run(3,3) if False else None
