# Referee R, own test 4.  Is the reflection symmetry of BOTH laws needed in the Claim (B.17)?
# Cycle Z/n, lazy walk (1/4,1/2,1/4) (>= 0, reversible) against its tilt by e^{c.step} (not reversible). s = 8 < n: no loop of length s winds,
# so the two laws on the loops of length s are equal (t_* = 0), but not on the loops of length 2s.  Exact, by traces.
import math
def tr(n,c,L):
    # sum over windings: number of lazy paths with displacement n*W, weight e^{c n W}
    return sum(math.comb(2*L,L+n*W)*math.exp(c*n*W) for W in range(-(L//n),L//n+1))
for n in (10,12):
    for c in (0.3,1.0):
        s=8
        a=math.log(tr(n,c,s)/tr(n,0,s)); 
        for k in (2,3): print("n=%d c=%.1f k=%d: log ratio on s-loops %.3g, (B.17) left side %.4f"%(n,c,k,a,math.log(tr(n,c,k*s)/tr(n,0,k*s))-k*a))
# AM-GM step of Step 3 on random numbers
import random
random.seed(1); w=9
for _ in range(200000):
    a,b,c,d=[10**random.uniform(-6,3) for _ in range(4)]
    l=(a+b+c+d)/4; r=(math.sqrt(a)-math.sqrt(b))**2/4+(a*b*c*d)**0.25
    w=min(w,(l-r)/l)
print("four-number inequality: least relative slack %.3g"%w)
