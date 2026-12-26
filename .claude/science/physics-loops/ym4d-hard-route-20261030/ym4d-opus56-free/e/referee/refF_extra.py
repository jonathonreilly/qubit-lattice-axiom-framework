# Referee F.  (a) aspect r at which the excited sum of F*/16 reaches 1 (the two-vacua value); (b) stack of two-level systems
#   Z = prod_i (1+e^{-E L_i})^{V/L_i}  with E = E_n, 8 n^3 e^{-E n} = lam: an array that changes with n and loses mass at t = 1/2 only;
# (c) fold test: e_2(w) = (1-e^{-phi})/2, explicit eta_1 from the fold thresholds on file.   Run: python3 -I refF_extra.py
import math
def lnW16(r):
    s = 0.0; R = int(6*r)+3
    for a in range(R):
        for b in range(R):
            for c in range(R):
                x = 2*math.pi/r*math.sqrt((a+.5)**2+(b+.5)**2+(c+.5)**2)
                if x < 45: s += math.log1p(math.exp(-x))
    return s
lo, hi = 3.0, 4.5
for _ in range(30):
    mid = (lo+hi)/2
    if math.expm1(lnW16(mid)) < 1: lo = mid
    else: hi = mid
print('(a) excited sum S(a;(ra)^3) of F*/16 equals 1 at r = %.3f; S at r = 1, 1.4, 1.5, 2, 3: ' % lo, ' '.join('%.4f' % math.expm1(lnW16(r)) for r in (1, 1.4, 1.5, 2, 3)))
print('(b) stack of two-level systems, lam = 8 n^3 e^{-E n}')
for lam in (0.01, 0.1, 1.0):
    for n in (10, 100, 1000, 10000):
        E = math.log(8*n**3/lam)/n
        lz = lambda T, L: L**3*math.log1p(math.exp(-E*T))    # excitations over the ground state of the slice L^3
        e2 = -math.expm1(lz(2*n, 2*n)-2*lz(n, 2*n))/2
        a = 2*n
        # delta_a at v = (6,6,6) : c_a - c(av) = 3[log(1+e^{-E a})/a - log(1+e^{-6 E a})/(6a)]
        ca = 3*math.log1p(math.exp(-E*a))/a; cv = 3*math.log1p(math.exp(-6*E*a))/(6*a)
        y1 = math.exp(-a*(6*a)**3*(ca-cv)); s1 = lz(a, 6*a); s2 = (6*a)**3*math.log1p(math.exp(-2*E*a))
        d = y1**2*(math.exp(2*s1)-math.exp(s2))/2 if s1 < 300 else float('nan')
        print('    lam=%.2f n=%5d  E n=%.2f  e_2(w)=%.3e  e_2(y(6,6,6)) at a=2n: %.3e' % (lam, n, E*n, e2, d))
print('(c) eta_1 = (1-e^{-phi_0})/2 for the fold thresholds phi_0 on file: 1/100 (n>=3): %.5f; 1/18 (large n): %.4f; 0.064 (n>=12, run 2456): %.4f; ceiling F*/16: %.4f'
      % tuple((1-math.exp(-x))/2 for x in (.01, 1/18, .064, 2.65688/16)))
