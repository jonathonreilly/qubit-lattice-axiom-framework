# Remark 3: Pin(2), three classes of twist eaters, one colour with momenta shifted by (e1,e2) in {(0,1),(1,0),(1,1)}; thin sides n1, n2
import math
def om(k1,k2,k4): return 2*math.asinh(math.sqrt(math.sin(k1/2)**2+math.sin(k2/2)**2+math.sin(k4/2)**2))
def ld(n1,n2,M3,M4,e1,e2):
    t=0.0
    for a in range(n1):
        for b in range(n2):
            for c in range(M4):
                w=om(math.pi*(2*a+e1)/n1,math.pi*(2*b+e2)/n2,2*math.pi*c/M4)
                t+=M3*w+2*math.log1p(-math.exp(-M3*w))
    return t
def W(n1,n2,M):
    l=[-ld(n1,n2,M,M,*e) for e in ((0,1),(1,0),(1,1))]
    m=max(l); return m+math.log(sum(math.exp(x-m) for x in l)), [x-m for x in l]
for n1,n2 in ((1,1),(2,2),(3,3),(1,2),(2,3),(2,4),(3,4),(3,6),(4,6),(4,5)):
    for m in (4,6,8):
        M=m*max(n1,n2)
        if M*max(n1,n2)**2*2>4000 and M>40: continue
        a,la=W(n1,n2,M); b,lb=W(n1,n2,2*M)
        print((n1,n2),'M=%d'%M,'Phi=%.5f'%(4*a-b),'log weights',['%.2f'%x for x in la],['%.2f'%x for x in lb])
