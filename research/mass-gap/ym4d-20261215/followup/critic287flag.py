"""OF287. Rational single-fiber norm inequalities and the four-state obstruction."""
from fractions import Fraction as Q
from itertools import product

def triangle_squared(x, y, z):
    return (x+y-z)**2 <= 4*x*y if z>=x+y else True

samples=0
for a in [Q(i,10) for i in range(11)]:
    b=1-a
    for v,w,Vg,Vb in product((-3,0,2),(-2,0,5),(0,3),(0,7)):
        m=a*v+b*w
        U=a*((v-m)**2+Vg)+b*((w-m)**2+Vb)
        W=b*(a*(v**2+Vg)+b*(w**2+Vb))
        L=a*Vg+b*(w**2+Vb)
        assert triangle_squared(U,L,W) and triangle_squared(W,L,U)
        samples+=1
print('tested fibers', samples)

for n in (10,100,10000):
    p,b=Q(1,n*n),Q(1,n)
    mass=[p/2,p/2,1-p-b,b]
    f=[int(i<2)-p for i in range(4)]
    norm=sum(x*x*y for x,y in zip(f,mass))
    exterior=[0,0,1,0]
    def mean(i):
        chosen=[j for j in range(4) if exterior[j]==exterior[i]]
        return sum(mass[j]*f[j] for j in chosen)/sum(mass[j] for j in chosen)
    U=sum(mass[i]*(f[i]-mean(i))**2 for i in range(4))/norm
    W=sum(mass[i]*f[i]**2*b/(p+b) for i in (0,1,3))/norm
    L=mass[3]*f[3]**2/norm
    assert U==b/((p+b)*(1-p))
    assert W>=(1-p)*b/(p+b)
    assert U>100*L
    assert triangle_squared(U,L,W) and triangle_squared(W,L,U)
    print(n, 'ordinary, opposite, restricted squared costs', float(U),float(W),float(L))
