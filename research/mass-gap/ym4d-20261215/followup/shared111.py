"""SI111. Finite identities and adverse controls, standard library, no Wilson samples."""
from functools import lru_cache
from itertools import product
from math import cos, erf, exp, fsum, pi, sin, sqrt


def close(a, b, eps=3e-12):
    assert abs(a-b) < eps*(1+abs(a)+abs(b)), (a,b)


# Periodic finite difference check of the diagonal and cutoff commutator.
# In a periodic cube the omitted constant frequency costs 1/(2*n^4).
n = 14
axis = range(4)
freq = range(1+n//2)
cosine = [[cos(2*pi*i*j/n) for j in freq] for i in freq]
freqs = []
for k in product(freq, repeat=4):
    if any(k):
        symbol = sum(2*(1-cosine[1][j]) for j in k)
        mult = 2**sum(0 < j < n//2 for j in k)
        freqs.append((*k, mult/(symbol*n**4)))


@lru_cache(None)
def green_sorted(s):
    a,b,c,d = (cosine[j] for j in s)
    return fsum(w*a[i]*b[j]*c[k]*d[l] for i,j,k,l,w in freqs)


def green(x):
    return green_sorted(tuple(sorted(min(v % n, -v % n) for v in x)))


def move(x,i,d):
    return x[:i]+(x[i]+d,)+x[i+1:]


@lru_cache(None)
def h(x,i):
    if i >= 2:
        return 0.
    r = max(map(abs,x))
    if r >= 4:
        return 0.
    chi = min(1., (4-r)*.5)
    return (2*i-1)*chi*(green(move(x,1-i,-1))-green(x))


@lru_cache(None)
def residual(x,i,j):
    f = float(not any(x) and (i,j)==(0,1))-float(not any(x) and (i,j)==(1,0))
    return f-(h(move(x,i,1),j)-h(x,j))+(h(move(x,j,1),i)-h(x,i))


def codiff(x,j):
    return sum(residual(move(x,i,-1),i,j)-residual(x,i,j)
               for i in axis if i != j)


origin = (0,)*4
diag = 1-residual(origin,0,1)
close(diag, .5*(1-n**-4))
for x in product(range(-1,2), repeat=4):
    for j in axis:
        close(codiff(x,j),0.)
assert max(abs(codiff((k,0,0,0),j)) for k in range(2,6) for j in axis) > 1e-6
print("periodic diagonal %.12f, all 324 interior residual divergences vanish" % diag)


# Gamma(3/2,1) Stein test b(t)=exp(-t) via two scaled gamma integrals.
def gamma_cdf(t):
    return erf(sqrt(t))-2*sqrt(t/pi)*exp(-t)


def stein(t):
    return (gamma_cdf(2*t)-gamma_cdf(t))*2**-1.5/(2*t**1.5*exp(-t)/sqrt(pi))


for t in [.03, .1, .4, .75, 1.25, 2.5, 4., 6.]:
    delta = 1.e-5
    derivative = (stein(t+delta)-stein(t-delta))/(2*delta)
    close(t*derivative+(1.5-t)*stein(t), exp(-t)-2**-1.5, 2.e-8)
print("radial generator and Gamma(3/2,1) normalization agree at 8 points")


# Nonuniform ordinary reference p, latent law w, two independent bridges given z.
def normalize(a):
    return [v/sum(a) for v in a]


p = normalize([3,6,4,5,1,4,2,2])
w = normalize([5,2,8])
laws = [normalize(a) for a in ([3,8,1,1,6,7,1,1], [8,6,5,4,1,1,2,3], [1,1,2,1,4,2,2,3])]
D = [0.]*len(p)
m = [0.]*len(p)


def traverse(lo,hi,prod):
    mass = [sum(a[lo:hi]) for a in laws]
    sq = sum(t*v*v for t,v in zip(w,mass))
    if hi-lo == 1:
        D[lo],m[lo] = prod,sqrt(sq)
        return
    mid = (lo+hi)//2
    posterior = [t*v*v/sq for t,v in zip(w,mass)]
    left = [sum(a[lo:mid])/v for a,v in zip(laws,mass)]
    q00 = sum(t*z*z for t,z in zip(posterior,left))
    q11 = sum(t*(1-z)**2 for t,z in zip(posterior,left))
    lam = sqrt(q00)+sqrt(q11)
    traverse(lo,mid,prod/lam)
    traverse(mid,hi,prod/lam)


traverse(0,len(p),1.)
close(sum(a*b for a,b in zip(m,D)),1.)
loss = sum(a*(1-b) for a,b in zip(p,D))
upper = sum(max(0,a-b) for a,b in zip(m,p))
assert 0. < loss < upper
print("ordinary loss %.9f, terminal positive-part upper %.9f" % (loss,upper))

# Small average TV does not suffice at growing dimension. In a rare component
# the common latent index fixes the entire otherwise uniform word.
for d in (8,16,32):
    eps = 2**(-d/2)
    M = 2**d
    prod = 1.
    for i in range(d):
        u = 2.**-i
        share = eps*u/(eps*u+(1-eps)*u*u)
        prod /= 2*sqrt(share/2+(1-share)/4)
    close(prod, 1/sqrt(1+eps*(M-1)))
    print("bits %d, mean TV %.9f, loss %.9f" % (d,eps*(1-1/M),1-prod))

# Extra sign with energy S^-2, plus a massless momentum count.
for S in (64,512,4096):
    wait = sqrt(S)
    r = exp(-wait/S**2)
    purity = (1+r*r)/(1+r)**2
    k = int(S/(2*pi*sqrt(3)*wait))
    assert .5 <= purity < .50001
    print("S %d, sign purity %.10f, massless cube count %d" %
          (S,purity,(2*k+1)**3-1))
