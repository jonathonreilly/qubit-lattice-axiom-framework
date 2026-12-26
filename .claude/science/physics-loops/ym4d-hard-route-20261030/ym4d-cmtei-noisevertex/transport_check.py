# Guide (exact symbolic): the first-order Stein shift u = sum_k grad F_k / k removes the order-g vertex.
# Two plaquettes sharing a link; link fields a_i = r_i + sum_w c_{iw} xi_w (xi_w in R^3 fine noises, r_i coarse).
import sympy as sp
from itertools import combinations
import random
random.seed(3)
S=[1,1,-1,-1]
xi = {w: sp.Matrix(sp.symbols(f'x{w}_0:3')) for w in range(3)}
r  = {i: sp.Matrix(sp.symbols(f'r{i}_0:3')) for i in range(7)}
# 7 links; plaquette A uses links 0,1,2,3 ; plaquette B uses links 3,4,5,6 (link 3 shared)
coef = {(i,w): sp.Rational(random.randint(-3,3),random.randint(1,4)) for i in range(7) for w in range(3)}
a = {i: r[i] + sum((coef[(i,w)]*xi[w] for w in range(3)), sp.zeros(3,1)) for i in range(7)}
def vhat(L):
    return -sp.Rational(1,2)*sum(S[i]*S[j]*S[t]*sp.Matrix.hstack(a[L[i]],a[L[j]],a[L[t]]).det()
                                for i,j,t in combinations(range(4),3))
V = sp.expand(vhat([0,1,2,3]) + vhat([3,4,5,6]))
xs = [s for w in range(3) for s in xi[w]]
V0 = V.subs({s:0 for s in xs})
F = sp.expand(V - V0)
# split by total degree in the fine noises
t = sp.Symbol('t')
Ft = sp.expand(F.subs({s:t*s for s in xs}, simultaneous=True))
Fk = {k: Ft.coeff(t,k) for k in range(0,5)}
assert Fk[0]==0 and Fk[4]==0
u = [sum(sp.diff(Fk[k],s)/k for k in (1,2,3)) for s in xs]
div = sp.expand(sum(sp.diff(u[n],xs[n]) for n in range(len(xs))))
delta = sp.expand(sum(xs[n]*u[n] for n in range(len(xs))) - div)
lap = [sp.expand(sum(sp.diff(Fk[k],s,2) for s in xs)) for k in (1,2,3)]
print("div u == 0:", div==0)
print("Laplacians of F_1,F_2,F_3 vanish:", all(l==0 for l in lap))
print("delta(u) - F == 0:", sp.expand(delta-F)==0)
print("degrees present:", [k for k in (1,2,3) if Fk[k]!=0])
