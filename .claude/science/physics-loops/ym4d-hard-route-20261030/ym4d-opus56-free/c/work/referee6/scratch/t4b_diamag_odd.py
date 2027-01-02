# Lemma B.1 on the 2 x 3 torus (odd side), Q8 spins; positive control and negative control
import random, itertools
exec(open('t4_diamag.py').read().split("def rand_u")[0].replace("random.seed(3)","random.seed(4)"))
def rand_u(n0,n1): return {(i,j):random.randrange(8) for i in range(n0) for j in range(n1)}
def one(n0,n1): return {(i,j):0 for i in range(n0) for j in range(n1)}
def scan(gen,T,R):
    mx=0
    for t in range(T):
        wt=gen()
        if min(wt)<=0: continue
        z1=Z(wt,2,3,one(2,3),one(2,3))
        for r in range(R): mx=max(mx,Z(wt,2,3,rand_u(2,3),rand_u(2,3))/z1)
    return mx
pos=lambda: weight({'1':2.5,'i':.3*random.random(),'j':.3*random.random(),'k':.3*random.random(),'2':.6*random.random()})
neg=lambda: weight({'1':2.5,'i':-.6*random.random(),'j':-.6*random.random(),'k':.1,'2':-.6*random.random()})
print('2x3 torus, w positive definite    : max Z(u)/Z(1) = %.5f'%scan(pos,4,8))
print('2x3 torus, w not positive definite: max Z(u)/Z(1) = %.5f'%scan(neg,4,8))
