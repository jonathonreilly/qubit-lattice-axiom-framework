"""FG206b. Exhaust a small correlated coarse display, including an adaptive choice."""
from itertools import product
from math import exp, tanh, cosh, log, prod, sqrt

def close(x,y):
    assert abs(x-y) <= 3e-10*max(1,x,y), (x,y)

def sign_sum(js):
    return sum(exp(sum(j*a*b for j,a,b in zip(js,t,t[1:]+t[:1])))
               for t in product((-1,1),repeat=len(js)))

def weight(js):
    return prod(2*cosh(j) for j in js)

def tau(js):
    return prod(tanh(j) for j in js)

def flip(js,sgn):
    return [sgn*js[0]] + js[1:]

# Four label records with dependent group types and unequal frequencies.
# Each angular subpoint remains near its representative. The two lifts
# can use different subpoints in the same cell. Group weights and the
# classification are independent of seam signs.
Z = Z0 = full = intermediate = rhs = count = 0.
w = tanh(.8)**8
for kinds,prior in [((1,1),7),((0,1),3),((1,0),1),((0,0),2)]:
    ng = sum(kinds)
    reps = [[1.1,1.4,-1.3,1.2] if a else [1.15,.02,-1.2,.97] for a in kinds]
    keep = [min(map(abs,x))>=1 for x in reps]
    assert keep==list(map(bool,kinds))
    for s in product((-1,1),repeat=2):
        # Enumerate signs of groups not selected for each record.
        for fixed in product(list(product((-1,1),repeat=4)),repeat=2-ng):
            key = dict(zip([i for i,x in enumerate(keep) if not x],fixed))
            y=y0=W=W0=0.
            per=[]
            for eps in (-.07,.07):
                js=[flip([j+eps*(-1)**(a+b) for b,j in enumerate(g)],s[a])
                    for a,g in enumerate(reps)]
                g=prior/2
                for a,t in key.items():
                    g*=exp(sum(j*u*v for j,u,v in zip(js[a],t,t[1:]+t[:1])))
                per.append((js,g))
                y+=g*prod(sign_sum(js[a]) for a in range(2) if keep[a])
                y0+=g*prod(weight(js[a]) for a in range(2) if keep[a])
                for j in js:
                    close(sign_sum(j),weight(j)*(1+tau(j)))
            for (j,g),(k,h) in product(per,repeat=2):
                W+=g*h*prod(sign_sum(j[a]+k[a]) for a in range(2) if keep[a])
                W0+=g*h*prod(weight(j[a]+k[a]) for a in range(2) if keep[a])
            close(sqrt(W0),y0)
            assert W>=W0*(1+w)**ng*(1-1e-12)
            Z+=y
            Z0+=y0
            full+=y  # Independent fine lifts, after conditioning on signs.
            intermediate+=sqrt(W)
            count+=ng*y
            rhs+=ng*y0
close(Z,Z0)
close(count,rhs)
assert 2*log(full/intermediate) <= -count/Z*log(1+w)<0
# Without the signed-margin test opposite angular perturbations can harm.
j=[1.,1.,1.,.015]
k=[1.,1.,1.,-.02]
assert sign_sum(j+k) < weight(j+k)
print("FG206b passed: group choices, repeated angular cells, signs, twist cancellation and unstable control")
