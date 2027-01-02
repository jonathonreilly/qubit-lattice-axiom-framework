# Size count for Item 2 (rows 2389, 2423, 2425): how many block steps does the remainder method of row 2389 allow at Y = 2^(2^41)?
# Row 2389 treats parent and pinned output as ONE finite-range law in Gaussian coordinates. Its cost per label is
#   H0 >= (2 M/m)^(D/2) * moment,  D = scalar coordinates per label support, m = coercivity, M = upper bound of the Hessian,
# and it needs h <= 1/(H0 * lower-order factors), remainder rho = 2 b^-2 h^-6 / Y.
# For n steps treated in the same way (joint law of all layers, cells of side 3^n) the free links per cell are
#   F(n) = 244 * (81^(n-1) + 81^(n-2) + ... + 1), scalars 3 F(n), and a label reads the 5^4 cells within distance 2.
from math import log2
Ylog=2**41
def row(n, m_bits, M_bits=24):
    F=244*sum(81**j for j in range(n)); d=3*F; D=625*d
    lH0=(1+M_bits+m_bits)*D/2.0           # Gaussian normalisation only
    lh=lH0*2                              # the note leaves about a factor 2 in the exponent for tree and marking costs
    need=6*lh                             # log2 of h^-6
    return F,D,log2(lH0),log2(need)
print("steps n | free links per cell | scalars per label (log2) | log2 log2 H0 | log2 of the exponent needed for Y (Y=2^(2^41) gives 41)")
for n in range(1,6):
    for mb in ((32,) if n==1 else (32,32*n)):
        F,D,a,b=row(n,mb)
        print(n,"m=2^-%d"%mb,F,round(log2(D),2),round(a,2),round(b,2),"ok" if b<41 else "FAILS")
# number of steps needed to bring Y down to order one at the universal rate g1 log 3 = 0.408 per step
from math import pi,log
g1=11/(3*pi**2); print("universal drop per step g1*log 3 =",round(g1*log(3),4)," guide second step 0.503; steps needed ~ 10^%.3g"%(Ylog*log(2)/log(10)))
# check of the note's own numbers for n = 1
print("note: d0=2^10 >= 3*244 =",3*244,"; D=2^20 >= 625*732 =",625*732,"; H0=2^(2^26); h=2^(-2^30)")
