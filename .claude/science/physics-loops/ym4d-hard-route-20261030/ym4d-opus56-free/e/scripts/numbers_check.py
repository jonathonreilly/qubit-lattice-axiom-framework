# Small arithmetic checks used in attack.md. Standard library only.
from math import log, exp, pi, sqrt, cosh, acosh
kappa = 11/(3*pi**2)
print("kappa", kappa, " 1/kappa", 1/kappa)
# comparison window: xi_2D(b) ~ exp(pi b) for O(4); allowed rate tol/kappa per unit beta
for tol in (1.5, 2.0, 7/3):
    print("tolerance %.4f: c < %.4f" % (tol, tol/kappa/pi))
print("U(1) ratio", 1.1199/1.0111331)
# target for purity tools: -log P <= eta on T^(2u) over (3u)^3  ==>  (3/2) log(1+a) <= bound
def bound(eta):
    P = exp(-eta)                      # P <= p0^2+(1-p0)^2, p0 >= P > 1/2
    q = 1-P                            # 2x(1-x) <= q, x = 1-p0 < 1/2
    x = (1-sqrt(1-2*q))/2
    return 1.5*(-log(1-x)), x
for den in (90, 91, 92, 63, 64, 65):
    b, x = bound(1/den)
    print("eta=1/%d: x=%.6f  (3/2)log(1+a)=%.6f  1/120=%.6f 1/85=%.6f" % (den, x, b, 1/120, 1/85))
# consequences for the tools, target eta = 1/91
eta = 1/91; q = 1-exp(-eta)
print("window-energy: V0 target", q, " return-direction: Qtilde <=", q/2, "= 1/%.1f" % (2/q), " LQ <=", q*q/8, "= 1/%.0f" % (8/(q*q)))
v = sqrt(1-exp(-eta/2)); print("slab-purity: v <=", v, "= 1/%.2f" % (1/v))
# large-m form of the window test, C = gamma m^2: V0 <= 1/cosh^2(sqrt(2/gamma))
for target in (1/1537, q):
    g = 2/acosh(1/sqrt(target))**2
    print("target %.6f: C = m^2/%.2f, omega*D >= %.2f" % (target, 1/g, 4*sqrt(2/g)))
print("with the constant m^2/12 as printed: omega*D >=", 4*sqrt(24))
