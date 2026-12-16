import sympy as sp

# Elementary proof of I_k(beta) / I_1(beta) upper bound for all k >= 2, beta > 0!
# Recall from row2475-check.md line 183:
# exp(beta * cos(theta)) -> character expansion:
# (2/beta) * k * I_k(beta) = (2/pi) * int_0^pi exp(beta * cos(theta)) * sin(k*theta) * sin(theta) d(theta)
# Wait: for k=1: (2/beta) * I_1(beta) = (2/pi) * int_0^pi exp(beta * cos(theta)) * sin^2(theta) d(theta).
# Notice:
# I_1(beta) - I_k(beta) = (1/pi) * int_0^pi exp(beta*cos t) * (cos t - cos(k t)) dt ?
# Wait: standard integral representation of modified Bessel function I_k(beta) for integer k >= 0:
# I_k(beta) = (1/pi) * int_0^pi exp(beta * cos(theta)) * cos(k * theta) d(theta) !!
# CHECK THIS!
theta = sp.Symbol('theta', real=True)
# At beta -> small or exact power series:
# Let's check I_1(beta) - I_k(beta) = (1/pi) * int_0^pi exp(beta*cos t) * (cos t - cos(k t)) dt?
# Wait: cos(k t) can change sign, whereas using integration by parts:
# (1/pi) int_0^pi exp(beta cos t) cos(k t) dt:
# What about ratio I_{k+1}(beta) / I_k(beta)?
# Classic Amos / Turan / recurrence bound: I_{k+1}(beta) / I_k(beta) < beta / (k + sqrt(k^2 + beta^2)) < beta / (2k) for small beta, and <= exp(-k / beta) or 1 - k/(beta + ...)!
# Let's check exact recurrence: I_{k-1}(b) - I_{k+1}(b) = (2k/b) I_k(b)!
# Since I_{k-1}(b) > I_k(b) > I_{k+1}(b) > 0 for all k >= 1, b > 0:
# Wait: I_{k-1}(b) - I_k(b) < I_{k-1}(b) - I_{k+1}(b) is the WRONG direction for lower-bounding I_{k-1} - I_k,
# EXCEPT: I_{k-1}(b) - I_{k+1}(b) = (I_{k-1} - I_k) + (I_k - I_{k+1})!
#Wait: is I_{k-1} - I_k >= I_k - I_{k+1}? Not necessarily for large b, wait:
# Look at (I_{k-1}(b) + I_{k+1}(b)) = 2 I_k'(b), while I_0(b) > I_1(b) > I_2(b) > ... > 0:
# Look! Since I_{k+1}(b) > 0:
# From I_{k-1}(b) - I_{k+1}(b) = (2k/b) I_k(b), we IMMEDIATELY get TWO elementary inequalities!
# 1) Since I_{k+1}(b) > 0:  I_k(b) < (b / (2k)) * I_{k-1}(b) !! (Super fast decay for k > b!)
# 2) For 1 <= k <= b, how do we upper-bound I_{k+1}(b) / I_1(b) strictly below 1?
# Look! Sum (2j/b) I_j(b) = I_{j-1}(b) - I_{j+1}(b)!
# Even better: I_{k-1}(b) - I_{k+1}(b) = (2k/b) I_k(b) => I_{k+1}(b) = I_{k-1}(b) - (2k/b) I_k(b)!
# For k=1: I_2(b) = I_0(b) - (2/b) I_1(b). Doesn't compare I_2 to I_1 yet unless we bound I_0(b)/I_1(b)!
# Wait: how does I_2(b) compare to I_1(b) from the integral representation?
# Look at SU(2) character! chi_{J}(theta) = sin((2J+1)*theta)/sin(theta), d_J = 2J+1!
# At theta = 0, |chi_J(theta)| <= 2J + 1 = d_J, with STRICT inequality for theta in (0, pi) and 2J+1 >= 2!
# Specifically, for k = 2J+1 >= 2:
# k * I_k(b) / I_1(b) = [ int_0^pi exp(b cos t) sin(k t) sin(t) dt ] / [ int_0^pi exp(b cos t) sin^2(t) dt ]?
# WAIT A SECOND! CHECK THAT FORMULA!
# c_J(b) = (2/b) I_{2J+1}(b), and in Peter-Weyl:
# int_{SU(2)} exp((b/2) ReTr U) chi_J(U) dU = d_J * c_J(b) = (2k/b) I_k(b)!!
# Wait: Haar measure on SU(2) is (2/pi) sin^2(t) dt, and chi_J(t) = sin(k t)/sin(t)!
# SO:
# (2k/b) I_k(b) = (2/pi) int_0^pi exp(b cos t) * (sin(k t)/sin(t)) * sin^2(t) dt?
# NO! Let's check with SymPy for k=1, 2, 3!
b = sp.Symbol('b', positive=True)
for k in [1, 2, 3]:
    # series of (2/pi) int_0^pi (1 + b cos t + b^2 cos^2 t / 2 + b^3 cos^3 t / 6) sin(k t) sin(t) dt
    poly_exp = sum((b * sp.cos(theta))**m / sp.factorial(m) for m in range(6))
    lhs = sp.Rational(2, 1) / sp.pi * sp.integrate(poly_exp * sp.sin(k * theta) * sp.sin(theta), (theta, 0, sp.pi))
    rhs = sp.series(2 * sp.besseli(k, b) / b, b, 0, 5).removeO()
    print(f"k={k}: integral={lhs}, 2*I_k(b)/b={rhs}")
