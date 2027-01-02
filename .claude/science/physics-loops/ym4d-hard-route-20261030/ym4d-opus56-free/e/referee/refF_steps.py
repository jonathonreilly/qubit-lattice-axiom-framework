# Referee F.  Random tests of the two elementary lemmas of Theorem FL.
# (1) sum_{j>m} x_j <= (r! e_r(x))^{1/r};  e_r(x^u) <= e_r(x)^u, u>=1;  sum x_j <= m+(r!)^{1/r} if x_1<=1, e_r<=1.
# (2) exact worst constant: for nodes z_1..z_d in (0,1] the best bound of |G(h)| by max_l |G(r+l)| is sum_l |q_l|, q = interpolation of z^{h-r}.
#     Claim: sum |q_l| <= D 2^D (1+h)^{D-1} for all real h >= r+D.  For non-integral h < r+D-1 no bound exists (the text never uses such h).
# (*) the fractions sum_{i>m} w_i for the ceilings.        Standard library only.  Run: python3 -I refF_steps.py
import math, random, itertools
from decimal import Decimal as D, getcontext
getcontext().prec = 120
random.seed(7)
def e_list(x, r):
    e = [D(1)]+[D(0)]*r
    for y in x:
        for l in range(r, 0, -1): e[l] += e[l-1]*y
    return e
w1 = w2 = w3 = D(0)
for it in range(4000):
    r = random.randint(2, 6); m = r-1; n = random.randint(1, 25)
    s = random.choice((.3, 1, 3, 8))
    x = sorted((D(math.exp(-s*random.expovariate(1))) for _ in range(n)), reverse=True)
    if random.random() < .3: x = sorted([D(1)]*random.randint(1, m)+[D(10)**D(-random.uniform(0, 9)) for _ in range(random.randint(0, 20))], reverse=True)
    er = e_list(x, r)[r]
    tail = sum(x[m:], D(0))
    if er > 0: w1 = max(w1, tail/((math.factorial(r)*er)**(D(1)/r)))
    else: assert tail == 0
    u = D(random.uniform(1, 6)); a = e_list([y**u for y in x], r)[r]
    if er > 0: w2 = max(w2, a/er**u)
    if x[0] <= 1 and er <= 1: w3 = max(w3, sum(x)/(m+D(math.factorial(r))**(D(1)/r)))
print('(1) max tail/(r! e_r)^(1/r) = %.6f;  max e_r(x^u)/e_r(x)^u = %.6f;  max sum x/(m+(r!)^(1/r)) = %.6f  (all must be <= 1)' % (w1, w2, w3))
def newton_coeffs(z, f):
    """monomial coefficients of the interpolation polynomial"""
    d = len(z); c = f[:]
    for j in range(1, d):
        for i in range(d-1, j-1, -1): c[i] = (c[i]-c[i-1])/(z[i]-z[i-j])
    q = [D(0)]*d
    for i in range(d-1, -1, -1):        # Horner: q = q*(x-z_i)+c_i
        n = [D(0)]*d
        for k in range(d-1): n[k+1] += q[k]
        for k in range(d): n[k] -= z[i]*q[k]
        n[0] += c[i]; q = n
    return q
worst = D(0); low = D(0)
for it in range(6000):
    r = random.randint(2, 4); DD = random.randint(1, 9); d = random.randint(1, DD)
    mode = random.random()
    if mode < .4: z = [D(random.random()) for _ in range(d)]
    elif mode < .7: z = [1-D(10)**D(-random.uniform(0, 4)) for _ in range(d)]
    else: z = [D(10)**D(-random.uniform(0, 12)) for _ in range(d)]
    if len(set(z)) < d or min([abs(a-b) for a, b in itertools.combinations(z, 2)] or [1]) < D(10)**-14: continue
    h = D(r+DD)+D(random.choice((0, random.random(), random.uniform(0, 5), random.uniform(0, 200))))
    q = newton_coeffs(z, [y**(h-r) for y in z])
    b = sum(abs(t) for t in q)/(DD*D(2)**DD*(1+h)**(DD-1))
    worst = max(worst, b)
print('(2) max of sum|q_l| / (D 2^D (1+h)^(D-1)) over real h >= r+D: %.4e  (must be <= 1)' % worst)
for eps in ('1e-4', '1e-8', '1e-12'):
    z = [D(eps), 2*D(eps)]; h = D('2.5'); q = newton_coeffs(z, [y**(h-2) for y in z])
    print('    non-integral h = r+1/2 below M, two nodes of size %s: sum|q_l| = %.2e (unbounded, so h >= M is needed in (2) and (4))' % (eps, sum(abs(t) for t in q)))
# fractions beyond m levels for the scale-invariant data at aspect 2
def fractions(mult8, ms, cut=5.2):
    """fermion modes exp(-pi|k|), k in (N0+1/2)^3, each with multiplicity mult8"""
    modes = []
    R = int(cut)+1
    for a in range(R):
        for b in range(R):
            for c in range(R):
                k = math.sqrt((a+.5)**2+(b+.5)**2+(c+.5)**2)
                if k < cut: modes += [math.pi*k]*mult8
    modes.sort()
    N = math.exp(sum(math.log1p(math.exp(-x)) for x in modes))
    # enumerate subset sums in increasing order (heap)
    import heapq
    out = [0.0]; hp = [(modes[0], 0)]
    while len(out) < max(ms):
        s, i = heapq.heappop(hp); out.append(s)
        if i+1 < len(modes):
            heapq.heappush(hp, (s+modes[i+1], i+1)); heapq.heappush(hp, (s-modes[i]+modes[i+1], i+1))
    return [1-sum(math.exp(-x) for x in out[:m])/N for m in ms]
print('(*) fraction of Z(n;(2n)^3) beyond m levels, m = 1,2,4,8:  F*/16:', ['%.4f' % x for x in fractions(1, (1, 2, 4, 8))], ' Weyl:', ['%.4f' % x for x in fractions(16, (1, 2, 4, 8), 4.2)], ' m+1 vacua:', ['%.4f' % (1/(m+1)) for m in (1, 2, 4, 8)])
