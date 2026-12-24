from math import *
def g(x): return 2*(log1p(x)-log1p(-x))
# continuum limit of Phi_G(cn): omega n -> |th|
def lim(c):
    tot=0.0
    for (e1,e2) in ((0,1),(1,0),(1,1)):
        for j1 in range(-9,10):
            if (j1-e1)%2: continue
            for j2 in range(-9,10):
                if (j2-e2)%2: continue
                for cc,mult in ((c,2),(2*c,1)):
                    for j4 in range(-6*c,6*c+1):
                        th=sqrt((pi*j1)**2+(pi*j2)**2+(2*pi*j4/cc)**2)
                        tot+=mult*g(exp(-c*th))
    return tot
print("limits c=3,4,5:",lim(3),lim(4),lim(5))
