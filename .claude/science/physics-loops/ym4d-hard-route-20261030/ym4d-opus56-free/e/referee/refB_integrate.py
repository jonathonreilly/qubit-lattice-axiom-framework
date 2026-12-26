# Referee B: where do the two phases of the 4D finite-group theory have equal free energy?
# per site:  unfrozen branch  S_u(b) = 6 int_0^b (1-e_u) db' ,  frozen branch  S_f(b) = 3 log|G| - 6 int_b^inf (1-e_f) db'
# (three independent links per site after gauge fixing; log Z per site is 6 b - S).  Equal S  =  transition.
# input: refB_runs.txt, or any batch file with sections "== U name" (from beta = db upwards) and "== F name"
import sys
from math import log, exp
order = {"Q8": 8, "2T": 24, "2O": 48, "2I": 120}
sec = {}; cur = None
for line in open(sys.argv[1]):
    if line.startswith("== "): cur = tuple(line.split()[1:3]); sec[cur] = []; continue
    if line.startswith("########") or line.startswith("done"): cur = None
    if line.startswith("#") or cur is None: continue
    t = line.split()
    if len(t) > 2 and t[1] == "1-e": sec[cur].append((float(t[0]), float(t[2].split("(")[0])))
def integ(pts):                                  # cumulative integral, cubic (Simpson-like) correction by local parabolas
    out = [0.0]
    n = len(pts)
    for i in range(n-1):
        x0, y0 = pts[i]; x1, y1 = pts[i+1]; h = x1-x0
        def d2(k):
            if k <= 0 or k >= n-1: return None
            return (pts[k+1][1]-2*pts[k][1]+pts[k-1][1])/h**2
        c = [z for z in (d2(i), d2(i+1)) if z is not None]
        out.append(out[-1] + h*(y0+y1)/2 - h**3/12*(sum(c)/len(c) if c else 0))
    return out
for g, N in order.items():
    if ("U", g) not in sec or ("F", g) not in sec or len(sec[("F", g)]) < 5: continue
    u = [(0.0, 1.0)] + sec[("U", g)]; f = sec[("F", g)]
    # leave out points where a branch has jumped to the other phase
    k = 1
    while k < len(u) and u[k][1] > 0.55*u[k-1][1]: k += 1
    u = u[:k]
    def eu(b):                                   # unfrozen value at the same coupling
        for (p, v), (q, w) in zip(u, u[1:]):
            if p <= b <= q: return v+(w-v)*(b-p)/(q-p)
        return u[-1][1]
    j = 0                                        # drop cold-start points that have melted
    while j < len(f)-1 and f[j][1] > 0.5*eu(f[j][0]): j += 1
    f = f[j:]
    Iu = integ(u); If = integ(f)
    b1, y1 = f[-1]; b0, y0 = f[-4]; rate = log(y0/y1)/(b1-b0); tail = y1/rate
    Su = [(b, 6*s) for (b, _), s in zip(u, Iu)]
    Sf = [(b, 3*log(N) - 6*(If[-1]-s+tail)) for (b, _), s in zip(f, If)]
    # linear interpolation of the frozen branch, find the crossing
    res = None
    def interp(T, b):
        for (p, v), (q, w) in zip(T, T[1:]):
            if p <= b <= q: return v+(w-v)*(b-p)/(q-p)
        return None
    prev = None; b = f[0][0]
    while b < u[-1][0]:
        a, c = interp(Su, b), interp(Sf, b)
        if a is not None and c is not None:
            d = a-c
            if prev is not None and prev[1] < 0 <= d: res = b; break
            prev = (b, d)
        b += 0.001
    print("%s: |G| = %d, unfrozen branch up to %.2f, frozen from %.2f, tail %.1e; 3 log|G| = %.4f" % (g, N, u[-1][0], f[0][0], 6*tail, 3*log(N)))
    for bb in sorted(set([round(f[0][0], 2), round(u[-1][0], 2)] + ([round(res, 3)] if res else []))):
        a, c = interp(Su, bb), interp(Sf, bb)
        if a is not None and c is not None: print("    beta %.3f: S_u = %.4f  S_f = %.4f  S_u - S_f = %+.4f" % (bb, a, c, a-c))
    if res is None:                              # frozen branch melts before the crossing: continue both branches linearly by one step
        b = f[0][0]; d = interp(Su, b)-interp(Sf, b); sl = 6*(eu(b)-f[0][1])
        print("    frozen branch starts at %.2f with S_u - S_f = %+.4f, slope %.3f: equal free energy at beta = %.3f (extrapolated by %.3f)" % (b, d, sl, b-d/sl, d/sl))
    else: print("    equal free energy at beta = %.3f" % res)
