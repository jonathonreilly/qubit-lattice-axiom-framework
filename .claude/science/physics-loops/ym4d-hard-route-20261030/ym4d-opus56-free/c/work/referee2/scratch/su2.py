import math, cmath, random
I2=((1+0j,0j),(0j,1+0j))
def mul(a,b):
    return ((a[0][0]*b[0][0]+a[0][1]*b[1][0], a[0][0]*b[0][1]+a[0][1]*b[1][1]),
            (a[1][0]*b[0][0]+a[1][1]*b[1][0], a[1][0]*b[0][1]+a[1][1]*b[1][1]))
def inv(a):  # inverse for det 1 (also SL(2,C))
    return ((a[1][1],-a[0][1]),(-a[1][0],a[0][0]))
def htr(a): return 0.5*(a[0][0]+a[1][1])
def prod(*ms):
    r=ms[0]
    for m in ms[1:]: r=mul(r,m)
    return r
def e(z,xi):
    # exp(i z xi.sigma/2), z complex, xi real 3-vector
    n=math.sqrt(sum(x*x for x in xi))
    if n==0: return I2
    th=z*n/2
    c=cmath.cos(th); s=1j*cmath.sin(th)
    x,y,w=[t/n for t in xi]
    return ((c+s*w, s*(x-1j*y)),(s*(x+1j*y), c-s*w))
def haar():
    while True:
        q=[random.gauss(0,1) for _ in range(4)]
        n=math.sqrt(sum(t*t for t in q))
        if n>1e-9: break
    a,b,c,d=[t/n for t in q]
    return ((complex(a,d),complex(c,b)),(complex(-c,b),complex(a,-d)))
def vec():
    return [random.gauss(0,1) for _ in range(3)]
def near(eps):
    return e(eps,vec())
