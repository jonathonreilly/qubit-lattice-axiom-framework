"""Finite posterior and conditioning diagnostic for DY50. Standard Python."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import log

states = range(4)
def k(w, x):
    return Q((8, 3, 1, 2)[(x-w) % 4], 14)

def p(x, y):
    return sum(k(w, x)*k(w, y) for w in states)

def g(w, y):
    return 4*sum(k(w, x)*p(x, y) for x in states)

def mass(table, key):
    out = defaultdict(Q)
    for row, prob in table.items():
        out[key(*row)] += prob
    return out

def info(table):
    # V, observation and the full ordered bit string.
    vo = mass(table, lambda v,o,y: (v,o))
    oy = mass(table, lambda v,o,y: (o,y))
    obs = mass(table, lambda v,o,y: o)
    return sum(float(t)*log(t*obs[o]/(vo[v,o]*oy[o,y]))
               for (v,o,y), t in table.items())

def tree(table):
    total = wrong = 0
    for i in range(len(next(iter(table))[2])):
        def step(v,o,y):
            return (v,o,y[:i],int(y[i]))
        bits = mass(table, step)
        full = mass(table, lambda v,o,y: (v,o,y[:i]))
        pref = mass(table, lambda v,o,y: (o,y[:i]))
        one = mass(table, lambda v,o,y: (o,y[:i],int(y[i])))
        for (v,o,a), t in full.items():
            score = bits[v,o,a,1]/t
            center = one[o,a,1]/pref[o,a]
            total += t*(score-center)**2
            wrong += t*(score-Q(1,2))**2
    return total, wrong

def copies(t, reuse):
    out = {}
    for row, u in t.items():
        v,o,y = row
        for (r,s,z), w in ([(row,Q(1))] if reuse else t.items()):
            out[(v,r),(o,s),y+z] = u*w
    return out

if __name__ == '__main__':
    raw = {((x,z),w,format(y,'02b')): k(w,x)*k(w,z)*p(x,y)*p(z,y)
           for x,z,w,y in product(states,repeat=4)}
    b = sum(raw.values())
    assert b == sum(p(x,y)*p(y,z)*p(z,x) for x,y,z in product(states,repeat=3))
    t = {row:u/b for row,u in raw.items()}
    assert set(mass(t,lambda v,o,y:y).values()) == {Q(1,4)}
    wy = mass(t, lambda v,o,y: (o,int(y,2)))
    assert all(wy[w,y] == g(w,y)**2/(16*b) for w,y in product(states,repeat=2))
    b4 = sum(p(x,y)*p(y,z)*p(z,w)*p(w,x) for x,y,z,w in product(states,repeat=4))
    e = sum(p(y,z)*(g(w,y)-g(w,z))**2/16 for w,y,z in product(states,repeat=3))
    assert e == 2*(b-b4) and e != 2*(b-1)
    base = mass(t, lambda v,o,y:(v,None,y))
    a,_ = tree(base)
    c,wrong = tree(t)
    initial,post = info(base),info(t)
    assert 2*a <= initial <= 4*a and 2*c <= post < 2*wrong
    assert abs(initial-post-info({(w,None,y):u for (w,y),u in wy.items()})) < 1e-12
    print('B3',b,'increment integral',e)
    print('initial and posterior sums',a,c)
    print('initial and posterior information %.12g %.12g' % (initial,post))
    print('twice incorrectly uncentered posterior sum %.12g' % (2*wrong))
    for reuse in (False, True):
        test = copies(t,reuse)
        h = info(test)
        s,_ = tree(test)
        factor = 1 if reuse else 2
        assert s == factor*c and abs(h-factor*post) < 1e-12
        print('reuse',reuse,'sum',s,'information %.12g' % h)
