"""OW256. Finite controls on normalized lists, not Wilson scaling."""
from math import log, exp, sqrt
e = exp(1)
z = .75
assert 2*log(32)/z**3 + 16*(4/e)/z**2 + 8*(8/e)**2/z < 200
assert 3-7/e > 0
for i in range(1,99):
    t = i/100
    for r in (0., .02, .08):
        xs = [t, r*t]
        u = sum(x*x for x in xs)
        v = sum(xs)
        Z = 1+u
        # Residual list has three Perron-sized entries and three copies
        # of the excited list. Check a redistributed residual as well.
        for phi in (0., .1, .3):
            residual = [1., t, r*t*sqrt(1-phi**2), r*t*phi]*3
            K = (1+v+sum(residual))/4
            if K >= 2:
                continue
            assert abs(sum(x*x for x in residual)-3*Z)<1e-12
            loss = lambda entries: -2*sum(x*x*log(x) for x in entries if x)
            EN = loss(xs)/Z
            EM = loss([1]+xs+residual)/(4*Z)
            E = (EN+3*EM)/4
            lb = 7*(-log(t)-t*(v-t)/e)+9*Z-3*t*(4*K-1-v)
            assert 8*Z*(-2*log(t)-E) >= lb-1e-12
            assert lb >= 4*(1-t)*(4-3*t)-1e-12
            assert -2*log(t)-E >= (1-sqrt(K-1))/4
# A lone unit in the transverse list would not normalize the cube.
assert (1 + 3) / 4 == 1 and log(4) > 1
print("OW256 entropy and crossed multiplicity checks passed")
