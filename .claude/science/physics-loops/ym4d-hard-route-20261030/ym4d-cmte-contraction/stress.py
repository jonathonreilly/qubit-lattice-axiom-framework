# Guide only (floating point). Stress test of the single-axis step and of (1),(2)
# on models that satisfy the per-direction trace structure exactly:
# F(x) = sum_terms m(x) * log(1 + sum_n c_n mu_n^{a(x)}), m = prod_{S1} x_i, a = prod_{S2} x_i,
# S1 disjoint union S2 = {0,1,2,3}, S2 nonempty, c_n positive integers, 0<mu_n<1.
import math, random, itertools
from fractions import Fraction as Fr
random.seed(2206)
# 1. single-axis step: z=-log P <= 1/12  =>  -log P' <= (11/20) z^2 ; record worst ratio
worst=0
for _ in range(20000):
    n=random.randint(2,6)
    w=[Fr(random.random())**random.choice([1,3,10]) for _ in range(n)]
    w[0]=Fr(1); s=sum(w); p=[x/s for x in w]
    P=sum(x*x for x in p); z=-math.log1p(-float(1-P))
    if z>1/12 or z<1e-9: continue
    Pp=sum(x**4 for x in p)/P**2; zp=-math.log1p(-float(1-Pp))
    worst=max(worst, zp/z**2)
# two-state exact family
two=max((lambda e:( -math.log(sum(x**4 for x in (1-e,e))/sum(x*x for x in (1-e,e))**2))/(-math.log(sum(x*x for x in (1-e,e))))**2)(e) for e in [i/100000 for i in range(1,4300)])
print("single-axis worst zp/z^2 (random) =",round(worst,4)," two-state sup on z<=1/12 =",round(two,4)," bound 11/20=0.55")
def rand_model():
    terms=[]
    for _ in range(random.randint(1,4)):
        S2=[i for i in range(4) if random.random()<0.5] or [random.randrange(4)]
        S1=[i for i in range(4) if i not in S2]
        exc=[(random.randint(1,30), random.random()**random.choice([0.2,1,3])) for _ in range(random.randint(1,3))]
        terms.append((S1,S2,exc))
    return terms
def F(model,x):
    tot=0.0
    for S1,S2,exc in model:
        m=math.prod(x[i] for i in S1); a=math.prod(x[i] for i in S2)
        tot+=m*math.log1p(sum(c*math.exp(a*math.log(mu)) for c,mu in exc))
    return tot
def dq(model,D,q): return F(model,(D,)*4)-F(model,(q*D,)*4)/q**4
w1=0; w2=0; hits=0
for _ in range(30000):
    mdl=rand_model()
    for D in (3,4,5,6):
        x0=tuple(random.choice([D,D,D+1,D+2]) for _ in range(4))
        s=16*F(mdl,x0)-F(mdl,tuple(2*v for v in x0))
        if 1e-6<s<=1/100:
            s2=16*F(mdl,tuple(2*v for v in x0))-F(mdl,tuple(4*v for v in x0))
            w2=max(w2,s2/s**2)
        for q in (2,3,256):
            d=dq(mdl,D,q)
            if 1e-6<d<=1/1600:
                hits+=1; w1=max(w1,dq(mdl,2*D,q)/d**2)
print("models tested; (1)-hits",hits," worst d(2D)/d(D)^2 =",round(w1,3)," (bound 1200);  worst A(2x)/A(x)^2 =",round(w2,3)," (bound 70)")
