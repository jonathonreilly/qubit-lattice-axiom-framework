"""MT 24533-24535: product estimate on one patch with position dependent parameters (s_i nonincreasing, delta_i nonincreasing).
types: o (opposite, 3 visits), h (heavy, 2 visits, factor delta_i), l (light, 4 visits).  Claim: H_last * prod_{h} delta_i * rho^{(3a+2b+4c-4)_+/2} <= prod_o A_i prod_{h,l} H_i"""
import random
from math import sqrt
rng=random.Random(3);g=12/13;bad=0;n=0;w=0
for _ in range(400000):
    m=rng.randint(1,7);rho=rng.uniform(.01,.99)
    s=sorted((rng.uniform(.5,1) for _ in range(m)),reverse=True)
    if rng.random()<.3: s[-1]=.5
    d=[max(sqrt(z**g),rho) for z in s]
    if rng.random()<.3:   # larger admissible, still nonincreasing
        e=rng.uniform(0,.2); d=[min(1,z+e) for z in d]
    H=[z*z for z in d]; A=[max(h,sqrt(h*rho),rho**1.5) for h in H]
    ty=[rng.choice('ohl') for _ in range(m)]
    v=sum({'o':3,'h':2,'l':4}[t] for t in ty)
    L=H[-1]*rho**(max(v-4,0)/2);R=1.
    for t,de,h,a in zip(ty,d,H,A):
        if t=='h': L*=de
        R*=a if t=='o' else h
    n+=1;w=max(w,L/R);bad+=L>R*(1+1e-12)
print('cases',n,'violations',bad,'max ratio',w)
