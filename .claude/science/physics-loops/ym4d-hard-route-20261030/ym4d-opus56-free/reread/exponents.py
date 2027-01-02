# Independent recomputation of the reference exponents (length = exp(c*beta), beta = 4/g^2, SU(2)).
from math import pi, log
C0 = 3*pi**2/11            # one-loop truth: d beta/d log(1/a) = 11/(3 pi^2)
wide, narrow = 1.5*C0, 1.25*C0
print("truth %.4f  wide %.4f  narrow %.4f" % (C0, wide, narrow))
# Migdal-Kadanoff step (move b^2, convolve b^2) on the geodesic action, own derivation:
#  exp(-B phi^2/2) = heat kernel of time s with 1/s = B + 1/3 (van Vleck factor phi/sin phi = 1 + phi^2/6 ..)
#  b^2 convolutions: time b^2 s; read back: beta' = 1/(b^2 s) - 1/3 = beta - (b^2-1)/(3 b^2)
for b in (2,3,4,5):
    B = 1000.0
    s = 1/(b*b*B+1/3.)
    drop = B-(1/(b*b*s)-1/3.)
    print("MK b=%d drop %.4f (formula %.4f) c=%.3f" % (b, drop, (b*b-1)/(3.*b*b), log(b)/drop))
print("2D O(4) sheets: c = pi = %.4f ; coupling factor allowed %.3f (narrow %.3f)" % (pi, wide/pi, narrow/pi))
print("strip: c = pi/(2W): W wide %.4f narrow %.4f truth %.4f" % (pi/(2*wide), pi/(2*narrow), pi/(2*C0)))
print("drop of beta needed per doubling: wide %.4f narrow %.4f truth %.4f" % (log(2)/wide, log(2)/narrow, log(2)/C0))
print("drop needed per factor 3: wide %.4f narrow %.4f truth %.4f" % (log(3)/wide, log(3)/narrow, log(3)/C0))
print("extra doublings beyond the physical scale: %.4f * beta" % ((wide-C0)/log(2)))
print("instantons at lattice scale: S = pi^2 beta/... -> exponent pi^2/2 = %.3f" % (pi**2/2))
