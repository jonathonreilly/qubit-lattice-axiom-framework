"""G5 (exact rational arithmetic). One color class = three independent sites with 3 states each, conditional on an exterior with 2 states.
E_i is either 1-P_i or the projection onto the span of one exterior-dependent mean-zero function (the angular type).
FAIL if I != sum k q_k, J != sum k(k-1) q_k, U > ||f-g||^2 for g not depending on the class, I^2 > U(I+J),
or sum_{k<=K} k q_k > K U."""
from fractions import Fraction as Fr
import itertools, random
random.seed(5)
S=3; n=3; bad=0; tests=0
for trial in range(120):
    ext=[Fr(1,3),Fr(2,3)]
    tot={'I':Fr(0),'J':Fr(0),'d':Fr(0)}; q=[Fr(0)]*(n+1); kind=random.choice(['full','angular'])
    for e in range(2):
        pr=[]; lin=[]
        for i in range(n):
            w=[Fr(random.randint(1,9)) for _ in range(S)]; s=sum(w); pr.append([x/s for x in w])
            l=[Fr(random.randint(-5,5)) for _ in range(S)]; m=sum(p*x for p,x in zip(pr[i],l)); lin.append([x-m for x in l])
        pts=list(itertools.product(range(S),repeat=n))
        mu={y:pr[0][y[0]]*pr[1][y[1]]*pr[2][y[2]] for y in pts}
        f={y:Fr(random.randint(-9,9)) for y in pts}; g=Fr(random.randint(-9,9))
        def P(i,h): 
            return {y:sum(pr[i][t]*h[y[:i]+(t,)+y[i+1:]] for t in range(S)) for y in pts}
        def E(i,h):
            if kind=='full':
                p=P(i,h); return {y:h[y]-p[y] for y in pts}
            v=sum(a*b*b for a,b in zip(pr[i],lin[i]))
            if v==0: return {y:Fr(0) for y in pts}
            return {y:lin[i][y[i]]/v*sum(pr[i][t]*lin[i][t]*h[y[:i]+(t,)+y[i+1:]] for t in range(S)) for y in pts}
        nn=lambda h: sum(mu[y]*h[y]**2 for y in pts)
        for i in range(n):
            tot['I']+=ext[e]*nn(E(i,f))
            for l in range(n):
                if l!=i: tot['J']+=ext[e]*nn(E(i,E(l,f)))
        for A in itertools.product((0,1),repeat=n):
            h=f
            for i in range(n):
                z=E(i,h); h=z if A[i] else {y:h[y]-z[y] for y in pts}
            q[sum(A)]+=ext[e]*nn(h)
        tot['d']+=ext[e]*nn({y:f[y]-g for y in pts})
    U=sum(q[1:]); I,J=tot['I'],tot['J']; tests+=1
    ok=(I==sum(k*q[k] for k in range(n+1)) and J==sum(k*(k-1)*q[k] for k in range(n+1)) and U<=tot['d'] and I*I<=U*(I+J)
        and all(sum(k*q[k] for k in range(K+1))<=K*U for K in range(1,n+1)))
    bad+=not ok
print('instances',tests,'violations',bad)
