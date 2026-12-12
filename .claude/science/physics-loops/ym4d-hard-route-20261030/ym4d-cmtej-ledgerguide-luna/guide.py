#!/usr/bin/env python3
"""Plain-Python dilute-spectrum / Nambu-Goto guide; never proof evidence."""
import math

# (mass/sqrt(sigma), spin multiplicity); low states only, cited Athenodorou-Teper Table 23.
STATES = [(3.781,1), (5.343,5), (6.017,1), (7.037,5)]

# rectangular torus momenta, dimensionless length ratios are 1 or 2.
def neutral_theta(x, doubled_axes):
    lengths = [2.0 if i < doubled_axes else 1.0 for i in range(3)]
    total = 0.0
    for mass, degeneracy in STATES:
        term = 0.0
        # Tail is exponentially negligible at x >= 1.6; ±4 grid is conservative there.
        for n0 in range(-4, 5):
          for n1 in range(-4, 5):
           for n2 in range(-4, 5):
            ns = (n0,n1,n2)
            en = math.sqrt(mass*mass + sum((2*math.pi*ns[k]/(lengths[k]*x))**2 for k in range(3)))
            term += math.exp(-x*en)
        total += degeneracy*term
    return total

def flux_theta(x, doubled_axes):
    # GUESSED Nambu-Goto energy for each nonzero Z2^3 vector on this torus.
    lengths = [2.0 if i < doubled_axes else 1.0 for i in range(3)]
    d = 0.0
    for mask in range(1,8):
        ell = x*math.sqrt(sum(lengths[i]**2 for i in range(3) if mask & (1<<i)))
        action = x*(ell-math.pi/(3*ell))
        d += math.exp(-action)
    return d

def flux_deficit(x):
    # Cube-sector deficit diagnostic, modeled by the same tails (not a proven Z-ratio).
    return flux_theta(x, 0)

def pressure_over_T4(z):
    # Boltzmann/Bose ideal-gas pressure by radial momentum trapezoid.
    # p/T^4 = d/(2pi^2) int q^2[-log(1-exp(-sqrt(q^2+z^2)))] dq.
    # Composite Simpson over [0,16], 8000 intervals; plain stdlib only.
    h=16.0/8000
    s=0.0
    for i in range(8001):
        q=i*h
        e=math.sqrt(q*q+z*z)
        f=0.0 if e>745 else q*q*(-math.log1p(-math.exp(-e)))
        s += f*(1 if i in (0,8000) else 4 if i%2 else 2)
    return s*h/3/(2*math.pi*math.pi)

def casimir(x):
    # Only lightest 4 cited levels; P(T)-P(T/2), both normalized by T^4.
    return sum(g*(pressure_over_T4(m*x)-pressure_over_T4(2*m*x)/16) for m,g in STATES)

def ledgers(x):
    neutral=[neutral_theta(x,j) for j in range(4)]
    charged=[flux_theta(x,j) for j in range(4)]
    th=[neutral[j]+charged[j] for j in range(4)]
    n=[8*neutral[0],4*neutral[1],2*neutral[2],neutral[3]]
    c=[8*charged[0],4*charged[1],2*charged[2],charged[3]]
    f=flux_deficit(x)
    v=16*casimir(x)
    W=sum(n)+sum(c)+v
    return th,n,c,f,v,W

def bisect(fn,target,lo=1.0,hi=8.0):
    while fn(hi)>target: hi*=2
    for _ in range(60):
        mid=(lo+hi)/2
        if fn(mid)>target: lo=mid
        else: hi=mid
    return hi

if __name__=='__main__':
    # modeled criterion W <= 0.005; compare with 1.0203 allowance as separate sensitivity.
    for target in (0.005,0.005*1.0203):
        x=bisect(lambda y: ledgers(y)[5],target,1.5,8)
        print('full',target,x,ledgers(x))
    xn=bisect(lambda y: sum(ledgers(y)[1])+ledgers(y)[4],0.005,1.5,8)
    print('neutral-only',xn,ledgers(xn))
    print('rows x theta0 theta1 theta2 theta3 weighted neutral weighted charged cube_flux_deficit V W')
    for x in (2.0,2.5,3.0,3.5,4.0,4.5):
        print(x,*ledgers(x))
    print('pressure_difference_over_T4_at_full',casimir(bisect(lambda y: ledgers(y)[5],.005,1.5,8)))
    # Scale values: 2.30 and 2.40 from Lucini-Teper 2001 Table 1; later points interpolated from Table 1 in AT2021.
    scales={2.3:.3108,2.4:.2634,2.5:.1867,2.6:.13283,2.7:.09737,2.85:.0630}
    x=bisect(lambda y: ledgers(y)[5],.005,1.5,8)
    for b,a in scales.items(): print('D',b,x/a)
