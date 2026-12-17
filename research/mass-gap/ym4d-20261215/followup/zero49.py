"""ZM49. Fourier, twisted-heat and common-replica diagnostics."""
from fractions import Fraction as F
from itertools import product
from math import cos, pi, sin, log, exp, gcd

# Even two-state ring, computed directly from the two transfer eigenvalues.
for n, R0 in ((1024, 4), (4096, 10), (8192, 20)):
    u = int(n/(70*R0)) | 1
    a = exp(-2/n)
    C = lambda k: (a**k+a**(n-k))/(1+a**n)
    mass = [(1-a*a)*(1-a**n)/((1+a**n)*n*((1-a)**2+4*a*sin(pi*q/n)**2))
            for q in range(n)]
    def low(q):
        return min(q,n-q,abs(q-n//2)) <= R0
    assert abs(sum(mass)-1)<1e-11
    assert C(u)+C(3*u)>2*C(2*u)
    tail=sum(x for q,x in enumerate(mass) if not low(q))
    loss=sum(x*(1-cos(2*pi*q*u/n)) for q,x in enumerate(mass) if low(q))
    assert loss<=4*tail
    assert 1-mass[0] <= 25*n*tail/u
    assert all(cos(4*pi*q*u/n)>.5 for q in range(n) if low(q))
    # A lone low cosine fails convexity. An even u misses the Nyquist mode.
    frozen = lambda k: cos(2*pi*k/n)
    assert 2*frozen(2*u)>frozen(u)+frozen(3*u)
    assert 1-(-1)**(u+1)==0 and 1-(-1)**u==2
    print("ring n,u,tail,nonconstant", n,u, f"{tail:.8f}",f"{1-mass[0]:.8f}")

# Independent translated bits on a cyclic group. Compare direct enumeration
# of signed characters in product eigenstates to shifted partition sums.
for n in (3,4,6):
    z = F(1,n)
    twists=[]
    for d in range(n):
        a=sum(z**sum(bits) for bits in product((0,1),repeat=n)
              if all(bits[i]==bits[(i+d)%n] for i in range(n)))
        g=gcd(n,d)
        assert a==(1+z**(n//g))**g
        twists.append(a)
    H=twists[0]
    B=sum(twists)/n
    common=sum(x**3 for x in twists)/n
    assert B < H <= n*B
    assert B**3 < common and H**3/n <= common <= H**3
    print("cycle H,B,common/independent",n,H,B,common/B**3)

# Explicit proposal and rejection on three states with transitive shifts.
z=F(3,4)
S = [1-z+3*z*int(i==0) for i in range(3)]
H=sum(x*x for x in S)/3
assert (sum(S)/3)**2==1 and H==1+2*z*z
assert (sum(S)/3)**2/H==F(8,17)
print("projected/full acceptance",1/H)
for L in (512,2048,8192):
    T=3*log(L)
    s=int(L/(12*T))
    floor=-s**3*log(1-exp(-2))
    assert floor>0
    print("massless log zero-sector floor",L,f"{floor:.5f}")
