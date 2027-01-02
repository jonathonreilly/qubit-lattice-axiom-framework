# Analogue: G = Pin(2) = U(1) u jU(1) inside SU(2), same action, same twist -1.  Lie algebra u(1); Ad(jU(1)) = -1.
# Zero set of S_0: (g1,g2) anticommuting up to conjugation: three classes A=(i,j), B=(j,i), C=(j,k); stabiliser {1,-1} each;
# (h3,h4) in {1,-1}^2.  Laplace: Z_+ -> kappa^N * sum_o 1/det_o,  det_o = prod over one real "photon" with twists (0,1),(1,0),(1,1).
import math
def class_count(m=720):
    # brute force count of conjugacy classes of anticommuting pairs on a fine finite subgroup of Pin(2): <e^{i 2pi/m}, j>
    # element (s,a): s=0 -> e^{i t}, s=1 -> j e^{i t}, t=2 pi a/m ; e^{it} j = j e^{-it}; j^2=-1 -> shift m/2
    def mul(x,y):
        (s,a),(t,b)=x,y
        if t==0: return (s,(a+b)%m)
        # (j^s e^{ia})(j e^{ib}) = j^s j e^{-ia} e^{ib}
        if s==0: return (1,(b-a)%m)
        return (0,(b-a+m//2)%m)
    def inv(x):
        s,a=x
        if s==0: return (0,(-a)%m)
        return (1,(a+m//2)%m)
    neg=lambda x:(x[0],(x[1]+m//2)%m)
    G=[(s,a) for s in (0,1) for a in range(m)]
    assert mul((1,0),(1,0))==(0,m//2)
    pairs=set((x,y) for x in G for y in G if mul(x,y)==neg(mul(y,x)))
    cl=0; rest=set(pairs); reps=[]
    while rest:
        x,y=next(iter(rest)); cl+=1; reps.append((x[0],y[0]))
        for g in G:
            gi=inv(g); rest.discard((mul(mul(g,x),gi),mul(mul(g,y),gi)))
    return len(pairs),cl,sorted(reps)
def logdet(n1,n2,M3,M4,e1,e2):
    s=0.0
    for a in range(n1):
        for b in range(n2):
            q=4*math.sin((2*math.pi*a+math.pi*e1)/(2*n1))**2+4*math.sin((2*math.pi*b+math.pi*e2)/(2*n2))**2
            for c in range(M4):
                w=2*math.asinh(math.sqrt(q+4*math.sin(math.pi*c/M4)**2)/2)
                s+=M3*w+2*math.log1p(-math.exp(-M3*w))
    return s
def Phi(n1,n2,M):
    def lZ(L):
        v=[-logdet(n1,n2,L,L,*e) for e in ((0,1),(1,0),(1,1))]; m=max(v); return m+math.log(sum(math.exp(x-m) for x in v)),[x-m for x in v]
    a,va=lZ(M); b,vb=lZ(2*M)
    return 4*a-b,va
print("anticommuting pairs, classes, types:",class_count(48))
for (n1,n2) in ((2,2),(3,3),(1,2),(2,3),(2,4),(3,5)):
    print("Pin(2) thin %dx%d:"%(n1,n2)," ".join("M=%d Phi=%.4f"%(M,Phi(n1,n2,M)[0]) for M in (6,10,16,24,40)), "  log-weights of A,B,C at M=24:",[round(x,3) for x in Phi(n1,n2,24)[1]])
print("3 log 2 =",3*math.log(2))
