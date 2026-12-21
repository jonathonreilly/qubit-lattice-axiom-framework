"""RU130 finite positive controls. No trajectory or random inputs."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log

def test(f, nu, ratio, length, parity=False):
    labels = list(nu)
    mu = {x: sum(f[x,y] for y in labels) for x in labels}
    assert sum(mu.values()) == sum(nu.values()) == 1
    assert all(f[x,y] <= ratio*nu[x]*nu[y] for x,y in f)
    B = log(ratio)
    costs = {}
    for x,y in f:
        row = []
        for i in range(length):
            ys = [w for w in labels if w[:i] == y[:i]]
            a = sum(f[x,w]*w[i] for w in ys)/sum(f[x,w] for w in ys)
            b = sum(mu[w]*w[i] for w in ys)/sum(mu[w] for w in ys)
            row.append((a-b)**2)
        costs[x,y] = row
        if parity:
            assert row[:-1] == [0]*(length-1) and row[-1] > 0
            assert sum(f[x,w]*(2*w[-1]-1) for w in labels) == 0
    assert sum(f[key]*exp(sum(costs[key])/4) for key in f) < exp(B/4)
    good = [key for key in f if key[0][0] == key[1][-1]]
    mass = sum(f[key] for key in good)
    H = sum(f[key]*sum(costs[key]) for key in good)/mass
    assert H <= B-4*log(mass)
    for k in range(1,length+1):
        total = sum(f[key]*costs[key][(z+j)%length] for key in good
                    for z in range(length) for j in range(k))/mass
        assert total == k*H

# Nonuniform stationary law with quarter kernel r I + (1-r) Pi.
xs = list(product((0,1),repeat=2))
pi = {x: Q(i+1,10) for i,x in enumerate(xs)}
for num in (1,3,5,7):
    r = Q(num,8)
    zp, z = 1+3*r*r, 1+3*r**4
    t = {(x,y): 1-r*r+r*r*(x==y)/pi[x] for x in xs for y in xs}
    nu = {x: pi[x]*t[x,x]/zp for x in xs}
    f = {(x,y): pi[x]*pi[y]*t[x,y]**2/z for x,y in t}
    test(f,nu,zp*zp/z,2)
    assert any(f[x,y] > nu[x]*nu[y] for x,y in f)

# The sole nontrivial mode is the parity character.
xs = list(product((0,1),repeat=4))
r = Q(3,4)
nu = {x: Q(1,len(xs)) for x in xs}
f = {(x,y): nu[x]*nu[y]*(1+r*r*(-1)**sum(x+y))**2/(1+r**4)
     for x in xs for y in xs}
test(f,nu,(1+r*r)**2/(1+r**4),4,True)
print("five transfer controls, twelve selected run identities, restart detected")
