# round 18: repairs of referee O (Section B.11 and the places that quote it)
import os,sys
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
files={}
def load(n):
    files[n]=open(os.path.join(base,n)).read()
def rep(n,a,b):
    if n not in files: load(n)
    c=files[n].count(a)
    if c!=1:
        print('FAIL',n,'count',c,repr(a[:80])); sys.exit(1)
    files[n]=files[n].replace(a,b)

A='appB.md'
load(A)
if 'the same for all N and for all couplings' in files[A]:
    print('already done'); sys.exit(0)

# 1. the clause on the kernels
rep(A,""" All these objects at x or e depend on U only at distance <= J_{m+1} + 4 (in units of T_m).""",
""" The sets of tags, the probabilities a and the functions Q_e of this step are fixed by the calendar and by m. They are the same for all N and for all couplings, and the same local functions for all periods; only the noise density n_m contains beta_{m+1}. (This sentence is used only in B.11.)
 All these objects at x or e depend on U only at distance <= J_{m+1} + 4 (in units of T_m).""")
rep(A,"""That the probabilities and Q_e behave under gauge transformations as stated follows from the definitions in `RG/Patch.lean`.)*""" if """follows from the definitions in `RG/Patch.lean`.)*""" in files[A] else """That the probabilities and Q_e behave under gauge transformations as stated follows from the definitions in `RG/Patch.lean`.)""",
"""That the probabilities and Q_e behave under gauge transformations as stated follows from the definitions in `RG/Patch.lean`. That they do not depend on N or on a coupling: `op` in `RG/History.lean` has only the arguments m and the period, and of the functions `likelihood`, `prediction` and `noise` in `RG/Block.lean` only `noise` has the argument beta.)""")
rep(A,"""Not needed, neither for Theorem 8 nor for Corollaries 8.1 and 8.2:""",
"""Corollary 8.2 uses in addition that the kernels of different N agree up to the couplings (third sentence of (R1); Remark 6 in B.11 says how to do without it). Not needed, neither for Theorem 8 nor for Corollaries 8.1 and 8.2:""")
rep(A,"""K_{m,M} depends on N, but only through the couplings beta_{m+1}, ..., beta_M in the noise densities.""",
"""By (R1) K_{m,M} depends on N only through the couplings beta_{m+1}, ..., beta_M in the noise densities.""")

# (b) reflection positivity
rep(A,"""(b) om is invariant under tau_t, t in DD, and under th, and reflection positive in direction 3. There are a Hilbert space""",
"""(b) om is invariant under tau_t, t in DD, and under th, and om(th(F)* . F) >= 0 for the functions F in AA_+^M (the F in AA^M whose links lie in y_3 > c_M; any M). There are a Hilbert space""")
rep(A,"""and for every F in AA_+^M (the F in AA^M whose links lie in y_3 > c_M; any M) a vector [F] in HH,""",
"""and for every F in an AA_+^M a vector [F] in HH,""")

# (c) base sides
rep(A,"""F^ is local, so it acts in the flip-even sector. By Corollary 8.1, for every N and every finite side M_4 >= 8s, and hence in the infinite base,""",
"""F^ is local. If the side M_4 is so large that the links of F^ miss one column of 4-links, F^ acts in the flip-even sector (Section 2.2). So by Corollary 8.1 one has for every N and every such M_4 >= 8s, and hence in the infinite base,""")

# (d) Gaussian pair, rates
rep(A,"""Y Gaussian with covariance Q_V^{-1}. As s -> infinity (that is, as B -> infinity) the pair (x_p, x_{p'}) converges in law to a Gaussian pair with E x_p x_p^T = G(0) 1 and E x_p x_{p'}^T = G(R) 1, where G(R) is the Fourier coefficient at R e_3 of the entry (12,12) of d(q) Q(q)^{-1} d(q)*. (The signs of the vacuum V in the directions 3, 4 do not matter, and there is no rotation between two plaquettes over the same point of the thin torus.)""",
"""Y Gaussian with covariance Q_V^{-1}. (Here beta = B, by part (e) of B.9.) Let G(R) be the Fourier coefficient at R e_3 of the entry (12,12) of d(q) Q(q)^{-1} d(q)*, on the infinite lattice. On Lam the pair (x_p, x_{p'}) is a Gaussian pair with E x_p x_p^T = E x_{p'} x_{p'}^T = G(0) 1 + O(1/s) and E x_p x_{p'}^T = G(R) 1 + O((1 + R)/s): the covariances on Lam are sums over a shifted grid of mesh pi/s or less, and the gradient of the entry is at most C(c_2, C_2)/|q|. (The signs of the vacuum V in the directions 3, 4 do not matter, and there is no rotation between two plaquettes over the same point of the thin torus.) W, and so G, may depend on B and N, but only within the bounds of (G2); all constants below depend on c_2, C_2 and ka_0 alone. In particular 1/(2 C_2) <= G(0) <= 1/(2 c_2), because the average over q of (|q^_1|^2 + |q^_2|^2)/|q^|^2 is 1/2 (q^ the lattice momentum).""")
rep(A,"""f_k the component of f in the k-th Hermite chaos. f is even, so only even k occur, and f_2 is not 0. So the covariance is at least a constant c_R > 0, and for large B it is at least c_R/2 under P* on Lam.""",
"""f_k the component of f in the k-th Hermite chaos. f is even, so only even k occur; and |f_2| is bounded from below, since G(0) stays in a compact interval. So the covariance is at least a constant c_R > 0, and for large B it is at least c_R/2 under P* on Lam.""")
rep(A,"""By Theorem 1 with a = (2sm', 2sm') and Lemma 1.4 (iii) the passage from <.>_+ on Lam to <.>_N changes it by at most C Phi_+(2sm') <= C (Phi_G(2sm') + o(1)), and by Lemma 2.1 this is at most c_R/8 if m' is large.""",
"""The passage from <.>_+ on Lam to <.>_N changes it by at most C Phi_+(2sm') <= C (Phi_G(2sm') + o(1)): this is the first step in the proof of Lemma 1.4 (iii), for a = (2sm', 2sm') and the box Lam of the sides 2a, summed over the doublings with Theorem 1. (It needs that the two functions, read as functions of U_N, live in a slab of width at most 2sm'. The width is at most R + 4 ka_0 + 4, so this is true for large B.) By Lemma 2.1 Phi_G(2sm') is so small that the change is at most c_R/8, if m' is large.""")

# remarks
rep(A,"""1. *What this is.* It is node T4 of your Route T for small s, in the sense of subsequences and given the theorem of the release: a continuum theory""",
"""1. *What this is.* It is node T4 of your Route T for small s, for the blocked fields in place of the renormalised local fields, in the sense of subsequences and given the theorem of the release: a continuum theory""")
rep(A,"""It says nothing about large s.
2. *Order of the limits.* In Theorem 1 the error in the base size depends only on Phi_+. So the convergence of the twisted tori to the infinite base is uniform in N, and om is also the limit of the continuum limits on finite tori.""",
"""It says nothing about large s. (The form of T4 in your file gap-skeleton-max.md, node N4, speaks of the connected functions of O(f), f a test function and O the local field tr F^2. For them the decay at the rate m_1, relative to the value at a fixed distance, follows from Corollary 8.1 as in Proposition 5 (ii). That their limits exist is not shown here.)
2. *Order of the limits.* In Theorem 1 the error in the base size depends only on Phi_+. So for the flip-even states <.>_+ the convergence of the twisted tori to the infinite base is uniform in N, and om is also the limit of the continuum limits of <.>_+ on finite tori, along a further subsequence. (For the untwisted base alone there is one more error, tanh(beta n^2)^{M_3 M_4 - |Q|} in the notation of Step 5 of Section 2.2, which goes to 0 for every N, but not uniformly by this argument.)""")
open_tail_old="""In the release each period has its own bare coupling, and I found no such comparison there. The draft does not have uniqueness either (its sections 665 to 668)."""
if files[A].count(open_tail_old)!=1:
    print('tail'); sys.exit(1)
for n in files:
    open(os.path.join(base,n),'w').write(files[n])
print('ok')
