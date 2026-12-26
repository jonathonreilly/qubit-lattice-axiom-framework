import re,sys
p='attack.md'; s=open(p,encoding='utf-8').read()
def rep(old,new):
    global s
    if s.count(old)!=1: print("COUNT",s.count(old),old[:100]); sys.exit(1)
    s=s.replace(old,new)
rep("""    then Trotter step -> 0, of a path measure with weight (heat kernels, one per link) x exp(-V), and no plaquette crosses the planes; given the path of""",
"""    then time step eps -> 0, of a path measure whose weight is, per time step, (heat kernels, one per link) x exp(-eps t V), and no plaquette crosses the planes; given the path of""")
rep("""using 2(1-cos k) >= 4k^2/pi^2; this is < 0.41 for
L >= 11, and the finite sums for L = 3,5,7,9 are 0.2114, 0.2288, 0.2358, 0.2396 (scripts/green_twist.py). QED""",
"""using 2(1-cos k) >= 4k^2/pi^2: with k = 2pi(n+1/2)/L the
second term is <= (1/4L) sum_{n,m=0}^{(L-1)/2} [(n+1/2)^2+(m+1/2)^2]^-1, the term n = m = 0 is 2, and the rest is <= 2 sum_{n>=1} (n+1)/(n+1/2)^2 <= 2 log((L+1)/2) + 0.94. This is < 0.41 for L >= 11, and the finite sums for
L = 2,...,10 are between 0.187 and 0.241 (scripts/green_twist.py, check_even_twist.py). G_L -> G(0): the upper bound and Fatou's lemma. QED""")
rep("""So for every L >= 2 there is a smooth point of B where Ric_{B,mu} has an eigenvalue <= 6 G_L - (8/g0^4)(1 - 2/L^2) (even L), G_L < 0.41.""",
"""So for even L there is a smooth point of B where Ric_{B,mu} has an eigenvalue <= 6 G_L - (8/g0^4)(1 - 2/L^2), again with G_L < 0.41. For g0^2 <= 1.8 this is negative for every even L as well (L = 2: 1.125 - 4/g0^4).""")
rep("""So the kind of argument PASSES the photon test and is still impossible for SU(2), D = 3, by Theorem 2 |""",
"""So the kind of argument PASSES the photon test, and for SU(2), D = 3, it is excluded by Theorem 2 as soon as there is a state of finite energy |""")
rep("""1. (PROVED above) An argument from the curvature of the orbit space of the cutoff theory has to know the Hessian of log(vacuum), averaged along the light states, to the relative accuracy a m/g0^2. That is
   knowledge of the gap itself.""","""1. (Reading of Theorems 1, 2, 2T) An argument that ends in a lower curvature bound (CI) for the cutoff theory has to know the Hessian of log(vacuum), averaged along the light states, to the relative accuracy a m/g0^2.
   That is knowledge of the gap itself.""")
rep("""  regulator", and expects the Hessian term to be non-negative.""","""  regulator", and expects the Hessian term to be non-negative where the potential has no flat directions.""")
# move log entries A12..A16 to section 0
L=s.split("\n"); keep=[]; moved=[]; i=0
while i<len(L):
    if re.match(r"- \[A1[2-6]\]",L[i]):
        moved.append(L[i]); i+=1
        while i<len(L) and L[i].startswith("  ") and not L[i].startswith("   ("): moved.append(L[i]); i+=1
    else: keep.append(L[i]); i+=1
moved+=["- [A17] Last reading. Elementary steps (1) to (3) of Corollary 2T' tested on the exactly solvable 2D Ising model in place of the gauge theory (GUIDE, scripts/check_fact.py): no violation at 5 couplings, 3 sizes.",
"  Corollary 2T' has been checked by me only. Weight per time step in Theorem 3 and constants in Theorem 4 (vii) written out; range g0^2 <= 1.8 now for all L >= 2. No Lean file was made: nothing here needed one."]
k=next(j for j,l in enumerate(keep) if l.startswith("--------------------")); keep[k:k]=moved+[""]
s="\n".join(keep).rstrip("\n")+"\n"
s+="""
RESULT: PARTIAL (new statement: the curvature budget, Theorems 1, 2, 2T with Corollary 2T' and Theorem 4) - along every light state the SU(2) lattice vacuum cancels the curvature term of the orbit space up to the fraction 2aE/(k_D g0^2), so in three space dimensions no lower curvature bound with a cutoff-independent constant, pointwise or averaged, can yield a finite gap, and the pointwise one is false at weak coupling, while the mass gap itself stays open; the next step I would try is the centre-neutral version of Theorem 3 in boxes g0^(-4/3) << L << g0^(-2), which would make the dimension-dependent part free of any hypothesis.
"""
open(p,'w',encoding='utf-8').write(s)
print("ok")
