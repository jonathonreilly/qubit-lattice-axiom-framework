# Row 2336 guide (floating point; never a proof step).
import math, itertools
# (a) one-loop SU(2): beta(L) = (11/(3 pi^2)) ln(1/(L Lambda)); crossover/unit-scale ratio exp(3 pi^2 x/11).
c = 3*math.pi**2/11
print("3pi^2/11 =", c, " doublings per unit inverse coupling = c/ln2 =", c/math.log(2))
print("x=2^1600: log2(r_Lambda/unit) ~ %.4f * 2^1600 ; g^2=4/x -> log2 g^(2/3) = %.1f" % (c/math.log(2), (2-1600)/3))
print("beta drop from unit scale to r=4*2^16*n_S (log r~13.2 for n_S=1):", (11/(3*math.pi**2))*math.log(4*2**16))
# (b) heuristic confined cube spectrum in units sqrt(sigma)=1, box side R (physical), time R.
glue = [(3.78,1),(5.45,5),(5.9,1),(6.3,5)]   # GUESSED SU(2) masses/multiplicities (0++,2++,0-+,2-+), recalled
def theta(R, nmax=4):
    t = 0.0
    for m,mult in glue:
        for n in itertools.product(range(-nmax,nmax+1), repeat=3):
            p2 = sum(k*k for k in n)*(2*math.pi/R)**2
            t += mult*math.exp(-R*math.sqrt(m*m+p2))
    el = 3*math.exp(-(R*R - math.pi/3)) + 3*math.exp(-(math.sqrt(2)*R*R - math.pi/3)) + math.exp(-(math.sqrt(3)*R*R - math.pi/3))
    return t, el
for R in [1.0,1.5,2.0,2.5,3.0,3.5,4.0]:
    t, el = theta(R)
    print("R*sqrt(sigma)=%.1f  glueball part %.3e  electric part %.3e  total %.3e  pass(<=1/4096=%.2e)? %s" % (R,t,el,t+el,1/4096,(t+el)<=1/4096))
