import math
# (1) line 173: free Maxwell field on a periodic cube of side n, two polarisations, k = 2 pi m / n, m != 0
def maxwell(tau, cut=14):
    s = 0.0
    for a in range(-cut, cut+1):
        for b in range(-cut, cut+1):
            for c in range(-cut, cut+1):
                if a or b or c:
                    x = 2*math.pi*math.sqrt(a*a+b*b+c*c)*tau
                    if x < 60: s += -2*math.log1p(-math.exp(-x))
    return math.expm1(s)
print("Maxwell: full trace-1 at t=n   : %.5f   lowest level only: %.5f" % (maxwell(1.0), 12*math.exp(-2*math.pi)))
print("Maxwell: full trace-1 at t=n/2 : %.5f   lowest level only: %.5f" % (maxwell(0.5), 12*math.exp(-math.pi)))
print("   cutoff check t=n/2, cut=10  : %.5f" % maxwell(0.5, 10))

# (2) lines 1294-1295: Ricci curvature of SU(2)^Y/SU(2), metric g_k on the Fourier modes of Y = (Z/M)^2
def setup(M):
    modes = [(a, b) for a in range(M) for b in range(M) if a or b]
    lam = {(a, b): 4 - 2*math.cos(2*math.pi*a/M) - 2*math.cos(2*math.pi*b/M) for (a, b) in modes}
    return modes, lam
def ricci_one(k, g, modes, M):
    s = 0.0
    for l in modes:
        m = ((k[0]-l[0]) % M, (k[1]-l[1]) % M)
        if m == (0, 0): continue
        s += g[m]/g[l] - g[k]*g[k]/(2*g[l]*g[m])
    return 1 - s/(M*M)
for M in (4, 8, 16, 32):
    modes, lam = setup(M)
    k = (1, 0)
    print("side %2d: Ric/lambda for the lowest mode %+.4f" % (M, ricci_one(k, lam, modes, M)/lam[k]))
# control: product of independent spheres (no quotient) must give 1/2 : drop the quotient and take a flat (k independent) metric
M = 4
allm = [(a, b) for a in range(M) for b in range(M)]
s = sum(1 - 0.5 for l in allm)/(M*M)
print("control: bi-invariant metric without quotient, Ric = %.3f (exact 1/2)" % (1 - s))
# flow: g = beta*ghat, log l = beta*s, d ghat/ds = -Ric/(2 pi), ghat(0)=lambda/4 ; symmetry classes of modes
def flow(M, frac=2e-3):
    modes, lam = setup(M)
    def cl(k):
        a, b = min(k[0], M-k[0]), min(k[1], M-k[1])
        return (min(a, b), max(a, b))
    classes = sorted(set(cl(k) for k in modes))
    gh = {c: None for c in classes}
    for k in modes: gh[cl(k)] = lam[k]/4
    def ric(gc):
        g = {k: gc[cl(k)] for k in modes}
        return {c: ricci_one(c, g, modes, M) for c in classes}
    s = 0.0; g0 = dict(gh); top = 1.0
    while min(gh.values()) > 1e-4*max(g0.values()) and s < 40:
        r = ric(gh)
        ds = min(frac*gh[c]*2*math.pi/abs(r[c]) if r[c] else 1 for c in classes)
        ds = min(ds, 0.05)
        mid = {c: gh[c]-0.5*ds*r[c]/(2*math.pi) for c in classes}
        r = ric(mid)
        gh = {c: gh[c]-ds*r[c]/(2*math.pi) for c in classes}
        s += ds
        top = max(top, max(gh[c]/g0[c] for c in classes))
    return s, max(gh.values()), top
for M, f in ((2, 1e-3), (4, 2e-3), (8, 1e-2)):
    s, rest, top = flow(M, f)
    print("side %2d: all stiffnesses vanish at log(scale) = %.2f beta_M (largest remaining %.1e), largest transient growth %.1f %%" % (M, s, rest, 100*(top-1)))
