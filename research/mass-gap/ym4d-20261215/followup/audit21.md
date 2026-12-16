# Signed-word domination still allows a normalized-heat crossover

R21 same-lineage adversarial note, 16 December 2026 UTC. This is an abstract counterexample to deductions from the R19--20 *estimates and transfer algebra alone*, not a negative theorem about isotropic Wilson dynamics. In contrast to the rank-two counterexample in defect20, it satisfies the complete signed-history bound used as input in soft20/replica20, with the same exact spatial cochain group, a strictly positive PSD convolution and a strictly positive spatial multiplier. It is collected here to identify exactly where additional continuous background control is necessary.

## 1. Positive example with the exact Wilson sign group

Fix spatial side n>=5, N=n^3, and let B=im d_sp be the exact binary spatial face cochains, with size b=|B|. Its character group is the neutral kinetic label group of D20.1. Write |w| for face Hamming weight. Every nonzero w has |w|>=4. For 0<a<1, set
```
 A = [[1, eps], [eps, 1]],    0<eps<1,
 L(w) = A^T diag(a^|w|, 1_{w=0}) A .
```
The Hilbert space is counting-measure l^2(B x {1,2}); the continuous-sector surrogate is the two-element color index. Define C(x,i;y,j)=L(x+y)_{ij}. This is a translation-invariant PSD convolution in the sign variable: at character q, its Fourier multiplier is A^T diag(sum_w a^|w| chi_q(w),1) A. The first diagonal entry is nonnegative (indeed strictly positive) since a^|w| is the restriction to B of the characteristic function of independent Bernoulli((1-a)/2) face bits. Equivalently it is b times the pushforward dual-reference probability. C is strictly positive entrywise because of its first rank-one term. No fictitious independent physical face field is assumed.

Translations U_w commute with C. Let M(x,i)=1 on x=0 and =h otherwise, where 0<h<=1. It is a strictly positive multiplication operator. Put X_w=M^(1/2) C U_w M^(1/2) and H_eta=sum_w eta^|w| X_w for 0<=eta<=1. Then V=C^(1/2) M^(1/2) gives X_w=V* U_w V exactly, and H_eta is PSD by the same Fourier positivity as D20.1. Its kernel is strictly positive, so the Perron eigenvalue is simple. All finite traces and normalizations are those of these genuine operators. The scalar g(eta)=sum_w eta^|w| multiplies the normalized sign convolution just as in soft20, and cancels only in the full heat ratio.

## 2. Arbitrary signed history bound, uniformly in the period

Write C_min>0 and C_max<infinity for the extreme matrix entries of C. Let L0=max(1,(C_max/C_min) a^(-max_w |w|)). For every nonzero word w,
```
 C_w(x,i;y,j)/C(x,i;y,j)
    <= a^|w| L0^(1_{x!=0}+1_{y!=0}),
 C_w(x,i;y,j) = L(x+y+w)_{ij}.
```
Indeed at x=y=0 the ratio is <=a^|w| because L(w)=a^|w| A^T diag(1,0) A <=a^|w| L(0) entrywise. If at least one endpoint is nonzero, the definition of L0 pays the worst matrix entry ratio. For w=0 the ratio equals one (no L0 factor).

The untwisted period-P path law of H_0 has weight product M(x_j,i_j) C(x_j,i_j;x_{j+1},i_{j+1}) on the cycle. At every vertex, condition on all colors and every other x. For P>=3, its conditional probability of a particular nonzero x relative to x=0 is at most h (C_max/C_min)^2. Thus
```
 E[L0^(2 1_{x_j!=0}) | all other x, all colors]
    <=1+h (b-1) (C_max/C_min)^2 (L0^2-1) <=2
```
if h is sufficiently small, independent of the period and of the selected histories. Iterated conditioning bounds the expectation of the product of these single-vertex factors on *any deterministic vertex set* S by 2^|S|; it is a conditional bound, not an independence assertion. For a cyclic word history (w_1,...,w_P), let m be the number of its nonzero words and D=sum_j |w_j|. The set of endpoints of marked edges has at most 2m vertices, each touched at most twice. The signed-history ratio is exactly the expectation under the untwisted law of the product of the crossing ratios above, hence
```
 Tr(X_{w_1} ... X_{w_P})/Tr(H_0^P) <= a^D 2^(2m) <= (sqrt(2)*a)^D.
```
Use m<=D/4. Choose a=t/2 with t any sufficiently small positive number. This gives the **whole D19.2 signed-history coefficient bound t^D**, with no seam factor 8, for all P>=3 and every word history simultaneously. The same exact cochain Eulerian component counting applies. In particular all the hypotheses used for the kinetic-law deductions in hard20, soft20 and replica20 hold at the compressed neutral sign-space algebra level. This does not obtain the bound by assuming a particular field in the trace or conditioning on a defect-free path.

## 3. Actual top subtraction fails to give a vanishing residual

Let g(s)=sum_{w in B} s^|w|. At h=0 the nonzero part of H_eta is just the two-color matrix
```
 H_eta|_{x=0} = A^T diag(g(a eta),1) A.
```
The zero endpoint H_0 has eigenvalues (1+eps)^2, (1-eps)^2. The top-normalized heat is exactly 1+((1-eps)/(1+eps))^(2u). If eps=u^(-2), u->infinity, this tends to two. For positive eta, the top eigenvalue is at least g(a eta) (Rayleigh in the first row direction), and its second eigenvalue is at most one (Rayleigh orthogonal to the first row, using ||row2_perp||^2=(1-eps^2)^2/(1+eps^2)<=1). Therefore normalized heat <=1+g(a eta)^(-u).

The spatial dual lattice contains k>=c N edge-disjoint elementary squares for an absolute c>0, for sufficiently large n: greedily choose pairwise separated elementary plaquettes of one orientation, deleting only an absolute number of plaquettes per choice. Every such square is an exact defect word in B (the coboundary of the primal edge dual to the square). Their sums have disjoint supports and weight 4 times the number chosen. Hence
```
 g(a eta) >= (1+(a eta)^4)^k.
```
At any fixed eta in (0,1] and along any sequence a->0 with u N (a eta)^4 ->infinity, the upper heat bound tends to one. For example choose t=e^(-alpha beta/4), alpha=6-3 sqrt(3), and exponential scales n=exp(c1 beta+o(beta)), u=exp(c2 beta+o(beta)) with positive c1,c2 and 3c1+c2>alpha. Then t is no larger than the Wilson t_{beta,min(n,P)} of D19.2 at all periods (increase beta if needed). The normalized heat crossover is of order one, even though the signed defect pressure per site is bounded by O((eta t)^4) using exactly SE20.1.

The hard pin is only a limiting calculation, not an assumption of the counterexample. Choose h>0 small enough both for the conditional bound in section 2 and for the power trace comparison at the selected u. For an explicit permissible choice, let D0=2b and K=b||C||. Write M_h^(1/2)=P+sqrt(h)(I-P), where P projects onto x=0. Since ||sum_w eta^|w| C U_w||<=K uniformly eta in [0,1], the operator-norm difference between H_eta(h) and H_eta(0) is <=(2 sqrt(h)+h)K<=3 sqrt(h)K. If this error is delta<=1/2, Weyl and the lower bound ||H_eta(0)||>=1 imply each top-normalized eigenvalue changes by at most 4delta. Both spectra are nonnegative and bounded by one after normalization; the difference in u-th powers is at most u times the eigenvalue change. Thus |M_eta(h;u)-M_eta(0;u)|<=4D0 u delta. Take h<= (12 D0 u^2 K)^(-2) (and reduce for delta<=1/2 if necessary). This comparison then costs at most 1/u uniformly eta. All H_eta(h) remain strictly positive PSD operators with genuine simple tops, and the signed history estimate holds for *every* period P>=3 at each cutoff, including the stationary limit; no exchange between P and growing n is used.

## 4. Scope and negative control

This counterexample is microscopically non-Wilson: a very strong artificial spatial pin and arbitrary slow color sector, with a non-product convolution in the signs. It leaves open whether *Wilson's actual coupled background* forces local signed insertion differences at inverse-spacetime-volume precision. It strengthens the earlier rank-two trap by preserving the actual D19.2 signed coefficient suppression, full quotient Fourier algebra, and strict spatial multiplier. It is consistent with all R20 bounds, including the sharper law in replica20: the extensive rate times u can be large. At the hard end near two-color degeneracy the normalized trace and stationary law can genuinely distinguish the backgrounds. The normalized residual cannot be bounded merely by saying each dirty history is exponentially suppressed with the correct global normalization. Even choosing n,u so physical aspect stays constant does not cure this abstract crossover.

The geometric/source analogy being tested is genuinely two independent replicas of the entire experiment (not resampled sites) at a common period and actual top subtraction. Their logarithmic heat and raw pressure bounds add; exact signed-history domination is stable under replication. Weighted common-code comparison and common-period multiplicity therefore do not by themselves supply continuous cancellation. As in the distinct reading notes (OpenAI geometry/arithmetic/adelic comparison, and separately Alpoge's original theta-lift outline and December mirror), no arithmetic height, divisibility or automorphic result applies. We reuse those source records and their retrieval/verification limitations, not a new primary reading. Adding a sign-trivial continuous massless oscillator factor also changes neither the signed-history ratios nor the exact parity identities and retains slow physical modes. Thus neither positive physical edge nor a nontrivial matched continuum follows from these data.

Finite diagnostic audit21.py checks exact block algebra, full strictly positive signs and the uniform conditional ratio on a small disjoint-square code, the crossover with actual normalized eigenvalues, and independence of a trivial massless factor. It is a finite algebra check, not a proof of the analytic limit or Wilson result. Next obligation: in the actual Wilson model bound the local normalized defect response across continuous backgrounds, or solve the continuous-sector heat/matching separately using non-binary dynamics.
