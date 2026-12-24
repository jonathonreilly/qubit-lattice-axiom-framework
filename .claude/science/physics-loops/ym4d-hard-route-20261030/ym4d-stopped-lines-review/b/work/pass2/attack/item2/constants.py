# Bookkeeping for the item 2 attack. No proof step. Plain floats, one process, no input files.
from math import log, log2, pi, sqrt

LOG2Y = 2.0**41               # Y = 2^(2^41)
lnY = LOG2Y * log(2)
g = 11/(3*pi**2)              # universal one-loop slope in the unit y = 4/g_std^2 (guide L724-728)
b = g*log(3)                  # one factor-3 block
print("A. distances along the flow (one loop, universal rate)")
print("   g = 11/(3 pi^2) = %.6f, one side-3 block = g log 3 = %.6f" % (g, b))
print("   blocks from Y to coupling of order one: Y/(g log 3) = %.4f * 2^(2^41)" % (1/b))
print("   log(correlation length) ~ Y/g = %.4f * 2^(2^41)" % (1/g))
print("   change of stiffness after two blocks (guide): 2.066 out of 2^(2^41) = 2^(%.4e)" % LOG2Y)

print("B. weak-box theorem at Y (rows 2421/2424): Phi >= 1 for all sides n <= sqrt(log(Y)/C_*)")
print("   sqrt(log Y) = %.4e  (divide by sqrt(C_*), C_* existential)" % sqrt(lnY))

print("C. slab theorem (403)-(404) of build.md at beta = Y, heights h <= Y^theta (theta, threshold not explicit)")
print("   factor-3 scales covered: theta * log_3 Y = theta * %.4e" % (lnY/log(3)))
print("   total decrement: g * theta * log Y = theta * %.4e, against Y itself 2^(2^41)" % (g*lnY))

print("D. direct expansion of the joint law of k layers, constants scheme of row 2389")
print("   (support 5^4 cells, three colours, log2(2M_*/m) = 57 at depth one; own estimate, not a no-go)")
D1 = None
for s in (0, 16, 32):         # assumed loss of log2(1/m) per extra layer
    print("   assumed loss per layer in log2(1/m): %d" % s)
    base = None
    for k in range(1, 6):
        free = 244*(81**k - 1)//80
        coords = 625*3*free
        L = 57 + s*(k-1)
        e = coords*L          # exponent of the Gaussian normalisation, two choices per label
        if k == 1:
            base = e
            r = 2.0**27/e     # row 2389 writes H_1 = 2^(2^27)
        tight = 6*e
        paper = 6*e*r
        asused = 6*e*r*8      # row 2389 takes h = 2^(-2^30) where 2^(-2^27...) is needed
        print("     k=%d free links/cell %11d  log2 log2 Y needed: tight %.2f, with 2389's rounding %.2f, with its h %.2f   fits 41? %s %s %s"
              % (k, free, log2(tight), log2(paper), log2(asused), tight <= LOG2Y, paper <= LOG2Y, asused <= LOG2Y))

print("E. star block of rows 1799/1803: decrement (m+2)/(2q), q = 2(d-1)")
for name, m, d in (("SU(2), d=4", 3, 4), ("U(1), d=4", 1, 4), ("SU(2), d=5", 3, 5), ("U(1), d=3", 1, 3)):
    q = 2*(d-1)
    print("   %-11s %d/%d = %.4f" % (name, m+2, 2*q, (m+2)/(2*q)))

print("F. excess over the universal rate (guide values): step 1 %.3f, step 2 %.3f, ratio %.1f"
      % (-1.563 + b, -0.503 + b, (-1.563+b)/(-0.503+b)))

print("G. size check of the guide value against textbook lattice perturbation theory (scheme constant recalled:")
print("   1/g_MSbar^2(1/a) = 1/g_0^2 - t1, t1 = -1/(8N) + 0.169956 N; reproduces Lambda_MSbar/Lambda_L)")
from math import exp
for N in (3, 2):
    t1 = -1/(8*N) + 0.169956*N
    b0 = 11*N/(48*pi**2)
    print("   N=%d: Lambda_MSbar/Lambda_L = %.2f" % (N, exp(t1/(2*b0))))
t1 = -1/16 + 0.169956*2
for k, J in ((1, -1.563), (2, -2.066)):
    print("   depth %d: J = %.3f = -4 t1 (%.3f) - %d g log 3 (%.3f) + rest %.3f"
          % (k, J, -4*t1, k, -k*b, J + 4*t1 + k*b))
print("   rest at depth two, as a change of scale: factor exp(rest/g) = %.2f relative to MSbar at mu = 1/(9a)"
      % exp((-2.066 + 4*t1 + 2*b)/g))

print("H. gapless twin at physics level: SU(2) with N_f Dirac doublets (two-loop coefficients, recalled)")
for Nf in (0, 8, 10):
    B0 = 22/3 - 2*Nf/3                       # mu dg/dmu = -g^3/(16 pi^2) (B0 + B1 g^2/(16 pi^2))
    B1 = 136/3 - 49*Nf/6
    step = 4*2*B0/(16*pi**2)*log(3)          # one-loop drop of y = 4/g^2 over one factor-3 block
    s = "   Nf=%2d: one-loop drop of y per side-3 block %.4f" % (Nf, step)
    if B1 < 0:
        gstar2 = -B0/B1*16*pi**2
        s += ", two-loop fixed point y* = %.2f (drop has one sign for every y > y*, no gap)" % (4/gstar2)
    print(s)
