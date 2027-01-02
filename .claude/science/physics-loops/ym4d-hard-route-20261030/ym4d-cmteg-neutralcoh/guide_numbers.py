# GUIDE numerics only (floating point). Not a proof step.
import math

def I3(mu, N=20000, K=80.0):
    # 4*pi*int_0^K k^2 exp(-sqrt(mu^2+k^2)) dk, Simpson
    h=K/N; tot=0.0
    for i in range(N+1):
        k=i*h; w=1 if i in (0,N) else (4 if i%2 else 2)
        tot+=w*k*k*math.exp(-math.sqrt(mu*mu+k*k))
    return 4*math.pi*tot*h/3
def brentq(f,lo,hi):
    for _ in range(60):
        mid=(lo+hi)/2
        if f(lo)*f(mid)<=0: hi=mid
        else: lo=mid
    return (lo+hi)/2
a = 2*math.pi/512          # u*|k| per unit |j| at aspect n/u = 512, continuum dispersion
S1 = 8*math.pi/a**3        # sum_{j in Z^3} e^{-a|j|} leading Poisson term
zeta4 = math.pi**4/90
lam4 = math.pi**4/96       # sum over odd m of m^-4
dof = 6                    # 3 colours x 2 polarizations, zero modes excluded
print("S1 = sum_j e^{-a|j|} ~", S1)
print("free field log(1+s_+) ~ dof*zeta4*S1 =", dof*zeta4*S1)
print("free field -log P ~ 2*dof*lam4*S1 =", 2*dof*lam4*S1)
theta = math.sqrt(457)/25
s_theta = 1/theta - 1
print("theta =", theta, " s_theta =", s_theta, " log(1/theta) =", math.log(1/theta))
pref = (512/(2*math.pi))**3*4*math.pi
for d in (1, 6, 12):
    f = lambda mu: d*(512/(2*math.pi))**3*I3(mu) - math.log(1/theta)
    print("glueball gas, degeneracy", d, ": mu = m*ell/512 needed >=", brentq(f, 5, 60))
# Gaussian-cap worst case (|r_k|=1) cap term, free field, w = kappa*u
for kappa in (0.25, 1, 4, 16, 64):
    val = dof/2*zeta4*S1*((4*kappa)**-3 - (4*kappa+2)**-3)
    print("worst Gaussian cap term, kappa =", kappa, ":", val)
