# Check 0 of the row 2579 plan (FINISH row 2580)

Checker: Claude Opus 5.6 (claude-opus-5-6, max effort), one session, no subagents. Not the author.
Author: gpt-6.3-astra. Object: PLAN = `LANE/library/next-plan-2579-astra63.md`, SHA-256
`e312f0089c26383624ae654e75ec698583843ca8a8d87fe1d79eca66a3d01182`, and `LANE/ym4d-plan-2579/`.

Paths. LANE = `./.claude/science/physics-loops/ym4d-hard-route-20261030`. `library/` is relative to LANE.
N = `./_releases/OpenAI-YM-20261104/lean/YangMills`, YM = its sibling `YM`. "PLAN:n" is a line of PLAN.
Labels. PROVED = written proof in this file. CHECKED (by whom). ARGUED. GUESSED. CITED (file and line).
Every PROVED below is conditional on the November statements in N and on the checked rows named in 4.1.
I did not replay the base.

## 1. Verdict in brief

1. **The consumer holds.** On one selected SU(2) vacuum, m_phys = 0 implies (W). With (W), L and U contradict
   each other. So L and U together, on the same data, give m_phys > 0 for that vacuum. (Section 4)
2. **The response (D) exists** at every fixed j and epsilon in the stated order of integration, with the outgoing
   cutoff in place. (Sections 5, 6)
3. **The estimates hold at their stated scopes:** (5.5), (5.6), (5.7) with (5.8)-(5.13), (5.14), the control in
   5.1 and the two boundary examples in 5.8. I found no false statement and no broken proof step.
4. **L is OPEN, U is OPEN, the gap is OPEN.** Whether L or U alone is strictly weaker than the gap is OPEN too.
   PLAN claims none of these. L and U together are equivalent to the gap on the witness, so the pair is no
   progress under rule 13(d), as PLAN:74 says.
5. **L can be sent with its text unchanged.** The gates pass and I found no specific reason to hold it. It is
   the second and last ordinary round on that lower bound. A short footer is needed (section 13.7).
6. **U stays held** until a checked lower result on the same data forces positive logarithmic growth in the
   gapless case. N and R are not triggered by this check.
7. **No adverse use closes a line.** The controls exclude proof styles only, at the scopes in section 14.2.

## 2. Sources, integrity, method

- PLAN read in full, more than once. All cited ranges in `library/` and N, YM were opened, except the public papers, which
  PLAN uses only as motivation (PLAN:82).
- `handoff.sha256`: every entry matches except `verification-first.log` and `verification-path.log`, whose
  staged copies have a path redacted. `sources.sha256`: 36 entries match. The mismatches are the ones the
  logistics footer explains (three check files with a section removed, and FINISH.md, which has moved on).
  Five `web-*.json` files were not staged.
- The seven texts in `briefs/` are identical to the fenced texts in PLAN section 2 (script `check-2580/fences.py`).
  `briefs/0.txt` is the task text I was given.
- Sections 4 to 10 are my own derivations from the cited statements, then compared with PLAN. Where I follow the
  author's route I say so. That is not an independent method.
- Left out of my copies and not used: section 7 of check 2571, section 11 of check 2575, section 10 of check 2578.

## 3. The definition (D): signs, normalization, spin

**3.1 Signs.** PROVED.
- *Tensor.* N/`VacuumReconstruction.lean:35-40` sets the Minkowski stress to -z_a z_b times the Euclidean one with
  z_time = -i and z_space = 1. So T_00 = J_00, T_0i = iJ_0i, T_ij = -J_ij, as in PLAN:31. For real v and
  a = (v0, i **v**) this gives T(v,v) = J(a,a) (bilinear), and a.a = v0^2 - |**v**|^2 = v^2. Kernel: `wick_tensor`,
  all three spatial components.
- *Trace.* The metric trace of T is T_00 - sum T_ii = J_00 + sum J_ii, the Euclidean trace. It is Hermitian.
- *Boost.* L_p takes (sqrt s, 0) to p, so p.v = 0 and v^2 = -s/4. Hence k^2 = (p-k)^2 = (1 - lambda^2)s/4 < 0. Kernel:
  `half_difference_square`, `both_virtualities`, at p = (5,3,0,0) with arbitrary n and lambda.
- *Fourier.* In X(y) an intermediate state of momentum (E, **q**) gets e^{-tau E - i **q.x**}. K_eps has
  e^{+tau k0 + i **k.x**}. The space integral selects **q** = **k** and the time integral gives 1/(E - k0). This
  converges because E >= |**k**| > k0. The other time ordering has k replaced by p - k. That is n -> -n, and g is
  even, so [.] already contains both orderings with equal weight. No contact term enters (D).

**3.2 Spin.** PROVED. In the rest frame [v v] = (s/4)G with G = diag(2/15, -2/15, 0), which is traceless. So the
tensor test in Z_j sees only the massive spin-two part. The scalar part is orthogonal to a traceless test. The
vacuum has s = 0 and chi kills it. The null part of the stress is pp only (`plan-2514-T-astra63.md:49-61`), and chi
kills null momenta as well.

**3.3 What the average is.** [.] is a signed angular integral, as PLAN:38 says. No positivity may be read into
B_{j,eps} itself. Only S_j and the squared norms are nonnegative.

**3.4 Constants.** PROVED, with the release's own normalization as a test. For free fields with action F^2/4,
<F_ab(x)F_cd(0)> = (pi^2 x^4)^{-1}(I_ac I_bd - I_ad I_bc) with I = 1 - 2nn^t. With Theta = -F^2/(4 l), l = log(1/r):
- two contractions give 48/16 = 3, that is 3 dim(g)/(pi^4 l^2 r^8), the value in N/`CorrelationHierarchy.lean:195-196`;
- one contraction uses sum F_ab F_cd I_ac I_bd = F^2 - 4|Fn|^2 = +4 J_nn (J as in N/`FreeFields.lean:91-95`) and gives
  (2/pi^2) J_uu/(l^2 r^4), so a_0 = 2/pi^2.
Kernel: `one_contraction` (21 matrices F, which suffice for a quadratic identity, at three rational directions) and
`normalizations`.

## 4. The consumer: from m_phys = 0 to (W) to the contradiction

**4.1 Inputs, at their checked scopes.**

| Input | Where | Checked by | What is used |
|---|---|---|---|
| (1): a kappa > 0 such that l(t) < kappa at ONE t gives a gap on the full physical space | `next-plan-2569-astra63.md:35-65` | Claude Opus 5.6, row 2571 | contrapositive: m_phys = 0 forces l(t) >= kappa at every t |
| (6.3): l(t) <= C[(t_*/t)^D + sup over t_* <= v <= t of (v/t)^D y(v)], any D | `plan-2569-P-astra63.md:282-306` | Gemini 4 Carbon, row 2578 | D = 2 |
| positive spin-two measure rho, polynomial growth, rho((0,1]) finite | `plan-2514-T-astra63.md:29-68`, `plan-2569-E-astra63.md:26-40` | Claude Opus 5.5, row 2519; Claude Opus 5.6, row 2575 | (5.1), (5.2) and the curl formula |

The last input is a result of return T, not an addition of its checker. In (1) the infimum over the row
separation comes after the lower limit in the row length, as PLAN:212 says. The step to the full space is inside (1).
W does not argue that stress words generate all fields.

**4.2 (5.1) and (5.2). HOLD.** PROVED. The rest form is s^2 |Q|^2 d rho against d^3p/2p0. With Q = (s/4)G this gives
S_j = a t^12 times the integral of chi^2 s^4 d^3p/2p0 d rho, a = |G|^2/16 (numerically 1/450). On the support s is of order
t^{-2} and the shell integral is of order t^{-2}. So S_j is of order t^2 rho(shell), from above and from below. The
shells overlap boundedly and 4^{-i} t_i^2 is constant, so sum 4^{-i} S_i <= C rho((0,4/t_*^2)), which is finite.

**4.3 (5.3). HOLD.** PROVED. In y(v)^2 = (v^4/3) int s I(v^2 s) d rho with v about 2^h:
- shell i >= h costs C 2^{4h} 4^{-i} rho(I_i) <= C 2^{-4(i-h)} S_i;
- shell i < h costs the growing factor 2^{4(h-i)} times exp(-2^{h-i-1}), which is at most C 2^{-4(h-i)};
- masses above 1 cost C e^{-v/2} <= C 2^{-4h}.
Squaring (6.3) at D = 2 gives the discount 2^{-4(j-h)}, and |j-h| + |h-i| >= |i-j|. This is (5.3).

**4.4 Counting. HOLD.** PROVED. S_i <= C 4^i gives a tail over i > 3n of size C 2^{4n} 2^{-6n} = C 2^{-2n} for j <= n.
After discarding finitely many j, the sum over i <= 3n of min(1, C' 2^{-4|i-j|} S_i) is at least 1. For fixed i
the sum over j is at most C'' log(1+S_i): a geometric series if S_i <= 1, and otherwise at most 1 + C log S_i
indices plus a geometric tail. So sum_{i <= 3n} log(1+S_i) >= c n - C for every large n, which is (W) for
every long prefix.

**4.5 Contradiction. HOLD.** PROVED. Take delta with log(1+delta) below half the constant in (W). Then
V_N, the sum of log(1+S_j) over j <= N with S_j >= delta, is at least c N eventually. Abel summation gives
sum w_j/(j+1) >= c' log(2+N) - C'. Kernel: `abel`, for every rational sequence and every N. By (L) at this one
delta, sum A_j >= c_delta c' log(2+N) - C. So the quotient in (U) has a strictly positive lower limit, and U fails.
Only one small delta is needed, although L is stated for all.

**4.6 Attempts to break it.**

| Attempt | Outcome |
|---|---|
| Mass accumulating at zero | rho((0,1]) is finite, but S_i = 4^i rho(I_i) may grow almost like 4^i. Then log(1+S_i) grows like i, and (W) holds with room. Only sum 4^{-i} S_i < infinity is used |
| Sparse enormous peaks | S_i = 4^i at i = 3^k only. A peak at i covers the j with abs(j - i) <= i/2, so these peaks cover everything (kernel `sparse_cover`, j <= 1093) and pass (5.3). They just miss the convergent sum in (5.2); S_i = 4^i/k^2 at i = floor(2.5^k) meets both. In either case the sum of logs up to N stays linear for every N, and sum log(1+S_j)/(1+j) grows like log N. The consumer survives with nothing to spare |
| Peaks sparser than that | excluded by (5.3): some j has no S_i >= c 2^{4 abs(i-j)} within reach |
| A null component | the pp part gives zero to the curls and to Z_j. If only null weight were soft, (5.3) would fail, and (1) with (6.3) would give a gap. So this is not a gapless escape |
| Mixed phases or refinements | l, y, S_j, A_j must belong to the same selected character, refinement, chi, f and t_*. With different data the contradiction disappears. PLAN:27, 63, 149 and the texts L, U, C all require the same data. HOLD as written |
| Gapless only outside the stress sector | covered by (1), which is about the full space |

A numerical guide with 800 random spiky measures (criteria fixed first, `check-2580/guides/`) kept the ratio in
(5.3) below 1.1e3, with no growth from 13 to 26 shells. It is a guide only.

**4.7 Order of limits.** HOLD.
- Inside A_j: epsilon goes to 0 at fixed j, as a lower limit of the squared norm, then the minimum with S_j. After that
  N goes to infinity. L and U must use this order. PLAN never exchanges it.
- At fixed epsilon with j growing, the only bound is (5.14). It says nothing about L or U.
- Another t_* shifts the shells by a bounded index and changes constants only.

**4.8 Converse and scope.** PROVED. If the gap is m > 0, then chi(t_j P) = 0 on the complement of the vacuum once
2/t_j < m, and chi kills the vacuum. So S_j = 0 and B_{j,eps} = 0 for late j, and L and U hold. Two consequences.
(i) L together with U is equivalent to the gap on the witness. (ii) A true refutation of L, or of U, on this witness would
prove that the selected SU(2) vacuum is gapless. A returned "refutation" must be checked as a claim of that size.
The consumer gives only m_phys > 0 for one SU(2) witness. Finiteness of the gap, the other groups and global forms,
and the existence and identification items of the contract stay on the ledger (PLAN:191 says so).

## 5. The pair estimate (5.5), rebuilt

I rebuilt this from the release statements and the single-pair estimate of row 2514. It assumes no covariance of
individual OPE coefficients and applies no fixed-spectator estimate to a shrinking spectator.

**5.1 Inputs.** (5.4) is P (2.2), checked in row 2578: it holds for each stress component, hence for Theta, on the
closed space K of stress words. The release gives, for fixed labels:
- (OPE) coefficient of output grade k at most r^{k - W - eps} and remainder through grade D at most r^{D+1-W-eps}, uniform
  over all shapes and over **all** spectator positions at clearance c, and over phases (N/`CorrelationHierarchy.lean:66-88`);
- (tree) for nested clusters, bounds uniform over all shapes, with one factor ratio^{-weight} per child, a gain
  ratio^{D+1} per truncated child, and powers of logs (N/`PhysicalOPE/FusionTree.lean:12-49`);
- the action of O(4) on labels is continuous and moves correlations covariantly (N/`StressTensor.lean:65-81`).

**5.2 One pair, every direction. HOLD.** PROVED. Row 2514 (1) (`next-plan-2514-astra63.md:216-271`, check `:47-61`) gives,
for two coordinate axes, the centered pair difference against a **fixed** exterior word with error
r^{1-eps} l^2 and one real q_r -> 1 (reality: `plan-2514-R-astra63.md:82-108`, check `:94-105`). It is uniform in the exterior positions.
For orthonormal u, u' take a rotation R with Re_1 = u, Re_2 = u' and rotate the whole correlation back. D is
scalar. The exterior labels become act(R^{-1})b. They stay in bounded sets of fixed finite-dimensional spaces, since
O(4) is compact, so they expand in fixed bases with bounded coefficients. The exterior positions keep their clearance.
Hence the same estimate holds with J_uu - J_u'u', uniformly in (u,u'). For non-orthogonal u, u' choose w orthogonal to
both and subtract two comparisons. Only the whole correlation is rotated, never a single coefficient.

**5.3 The output vector. HOLD.** PROVED. Fix a grade H >= 4. Finitely many free exterior words separate the grade-H fields
(N/`FreeFields.lean:108-110`, finite dimension). At one small **fixed** scale the same words still have a nonzero maximal minor in the
interacting theory (N/`ScalingLimits.lean:94-121`). Freeze them. Tested on them, the normalized difference
r^4 l^2 (out_u - out_u') - a_0 q_r (J_uu - J_u'u') is O(r^{1-eps}), so its vector through grade 4 is O(r^{1-eps}).
Grade k >= 5 costs r^{k-4-eps} by (OPE).
For the raw pair, fields of grade 0 to 3 are multiples of the unit. The only other monomials there are single
curvature jets, and an invariant linear form on the adjoint colors is zero by simplicity. By the channel basis
(N/`PerturbativeMatching/OperatorProducts.lean:28-36`) there is no other channel below grade 4. In a centered
covariance the unit drops out. The raw cost of grade k >= 4 is r^{k-8-eps}.

**5.4 Two shrinking pairs. HOLD.** PROVED. Put the two pairs at centers +-z e_0/2, z = r^gamma. The tree has its root at 0
with scale z, each pair is a child with scale r, a lone stress is attached to the root, and the exterior is empty. All shape
constants are uniform. With n pairs and l = 2 - n lone stresses, the root remainder and the error of iterating the
coefficients are at most
r^{-8n} z^{-4l} [z^{H_o+1} + (r/z)^{H_c+1}] times logs. Replacing the iterated sum by the true two-point functions of the
center fields costs r^{-8n-n eps} z^{H_o+1-4l-eps} prod (r/z)^k. Both are below r^3 when (1-gamma)(H_c+1) and
gamma(H_o+1) exceed 24. An explicit choice for alpha = 4/5, eta = 17/100 is gamma = 1/50, H_c = 25, H_o = 1200
(kernel `two_arm_parameters`). This is where two fixed-spectator estimates would not do: each pair sees the other at
distance z, which shrinks.

**5.5 Costs. HOLD.** PROVED. Two center fields of grades k, k' at distance z cost z^{-k-k'-eps}.
- Raw covariance: r^{-8-2eps} z^{-8-eps} + r^3. Its square root is at most r^{-4-eta} if 4 gamma < eta/2.
- Error covariance: r^3 + z^{-eps}(r^{1-eps} z^{-4} + sum_{k>=5} r^{k-4-eps} z^{-k})^2. The worst term is k = 5, which is
  r^{1-5gamma-eps'}. It beats r^alpha if 1 - 5 gamma > alpha.
The bra carries the time-reflected direction and the reflected stress, with the same real q_r. This is a bilinear moment
after reflection. No adjoint law for coefficients is used. The common factor e^{-zH/2} is removed on P_b at cost
e^{bz/2} <= e^{b/2}. This proves both lines of (5.5), uniformly in directions, at fixed b. The constants depend on b,
alpha and eta. b may not grow as r shrinks.

## 6. The integral at fixed regulator (PLAN 5.3 end, 5.4)

- **Near zero. HOLD.** PROVED. The centered kernel is K' = [exp(lambda(v0 tau + i **v.x**))]. Its constant term vanishes because
  int g = 0, the odd terms vanish under n -> -n, and |v| <= C/t on the support. So |K'| <= C (r/t)^2 for r <= t. With (5.5) the
  integrand after r^3 dr is C_b t^2 r^{1-eta}. This is uniform in eps in (0,1/4).
- **Small time, large distance. HOLD.** PROVED. One unit of heat makes the squared norm a reflected four-point function whose points
  are at mutual distance at least min(r_0, 2). The slab cap (YM/`OS/Slabs.lean:19-31,101-121`, for the chosen phase
  `Phase/Mixture.lean:124-145`) constrains degree, norm, spacing and face distance. It has no condition on the
  positions, so the bound does not grow with the diameter. The spatial decay comes from the kernel:
  lambda n are polar coordinates, **k** = **p**/2 + lambda (sqrt s/2) B n with B the spatial block of L_p, det B > 0, and
  dw d sigma is d^3 zeta/(4 pi eps |zeta|^2). So **k** has a smooth compactly supported density f_eps(p, .) and K_eps falls faster
  than any power of |x| at fixed (j, eps).
- **Large time. HOLD.** PROVED. (|**k**| - k0)(|**k**| + k0) = (lambda^2 - 1)s/4 gives |**k**| - k0 >= c_j eps. Also |**k**| >= c_j > 0,
  because a nonzero null vector has a nonzero spatial part. With e^{-H/2} on both sides of the gap, the factor
  e^{-(tau-1)(H-|P|)} is a contraction by the forward cone. What remains is a smooth compactly supported function of (p, **q**) in
  4 + 3 variables, with p acting on the output and **q** on the intermediate momentum. Its Fourier series is a sum of
  unitaries left and right of a bounded operator, with coefficient sum C (1+tau)^M e^{-c_j eps (tau-1)}. So the
  output-dependent multiplier is handled as an operator statement. No joint spectral measure of the two momenta is assumed.
- **Order.** Space first at fixed tau > 0, then time. HOLD in that order. Absolute joint convergence is claimed only near zero.
- **Single-leg remark, PLAN:327-331. HOLD at its scope:** one scalar leg on a momentum patch away from **q** = 0, massive shells,
  (E - |q|)^{-2} s^2 = (E + |q|)^2. PLAN itself says that it does not control the null limit of the whole response.

All constants in this section may blow up as eps goes to 0, except the bound near zero.

## 7. The calibration (5.6)

**HOLD.** PROVED. For every r the half-sphere integral of K' vanishes exactly. [.] makes the integrand even in u, each even
power of a.u integrates to a multiple of the same power of a.a = -s/4, and this does not depend on n. So a fixed
U_r(u') may be subtracted. The quadratic term gives, with fourth moment b_4 = <u_1^2 u_2^2>,
int over the half sphere of (a.u)^2 u_c u_d = (|S^3|/2) b_4 (delta_cd a.a + 2 a_c a_d).
The trace term dies under g. The other gives J(a,a) = T(v,v). The radial integral of r/l_r^2 is h^2/(2 l_h^2) to
leading order. So c_0 = a_0 |S^3| b_4/4 > 0, with value 1/24 (b_4 = 1/24, kernel `cell_moment`, `normalizations`). The errors are t^4 h^alpha from (5.5) and t^2 h^2 from Taylor's
formula. The estimate is uniform in t >= 1 and in eps.
Independent checks: kernel `cell_moment` (the 24 vertices of the 24-cell), and a quadrature of the full
exponential kernel. The exact zero came out below 3e-15 at r = 1 and 2, and the tensor term agrees with ratio 0.99894 at
r = 0.2 and 0.99973 at r = 0.1 (criteria fixed first, `guides/g1.log`; a guide only).

**Exact scope.** (5.6) is a relative statement only on radii with t^4 h^alpha -> 0. There the measured size is of order h^2/(t^2 l_h^2)
times the norm of Z_j, which tends to 0. It is a normalization of a small piece. It pays nothing toward L, as PLAN:360 says.

## 8. Section 5.6: removing the region up to the cube root

**8.1 The local inverse comparison for the trace, (5.9). HOLD.** PROVED on the basis of P sections 5 and 6 (checked in row 2578 for
the curl block W). I went through `plan-2569-P-astra63.md:170-298` and listed what is used about the field:
symmetry, translation covariance, polynomial band norms, commutation at spacelike separation with every stress smear, the
forward cone, the unique vacuum, the boost representation, and density of compact stress words in K. The transformation law of W itself, its
derivative index and its spin are not used. Theta is a real combination of stress components and the identity, so it
has all of these. The vacuum mean of W vanishes by its form, that of Theta by centering.
The normalization at an energy c that nearly attains the supremum gives band norms at most 2u^D at u >= 1 with constant 2 and
independent of the scale. So L and c_1 are uniform, and M(b) <= C sup (b/c)^D w_Theta(Lc).
This transfers a bound from the band to the vacuum vector. It does **not** transfer the gap theorem (1) from curls to traces, and PLAN
does not say it does (PLAN:395).

**8.2 Summability of d_i. HOLD.** PROVED. w_Theta(b)^2 <= C b^2 int over (0,b^2] of s^2 d mu, with mu finite at 0. Then the sum over i of
2^{6i} w_Theta(L 2^{-i})^2 is at most C int s^2 (sum over 4^i <= L^2/s of 2^{4i}) d mu <= C' mu((0,L^2]). The convolution with 2^{-(D-3)k}
keeps square summability for D > 3. So d_i = (2^{3i} M(2^{-i}))^2 is summable. This is real decay of the trace at low energy. It comes
from positivity and finiteness at zero, not from dynamics.

**8.3 The reflected four-point norm, (5.8). HOLD.** PROVED. With heat R on the output and r in (R/2, R], all four points are at mutual
distance at least R/2. For finitely many directions there is a time axis on which every difference has component at least c > 0 times its length, with
one c for all shapes by compactness. The moment is unchanged by the rotation because Theta is scalar and the vacuum is invariant. This is the
step that fails for a field with indices, unless one also rotates labels. Four insertions with heat sigma R on both sides give
C M(1/R)^4 = C R^{-12} d_i^2 for the squared norm, so the norm is C R^{-6} d_i. Heat is undone on P_{K/R} at cost e^K. The vacuum term
only lowers the norm.

**8.4 From the Euclidean chamber to a covariant matrix measure, (5.12). HOLD.** PROVED.
- F^(l) has rank l = 2 or 4, with D_E = diag(1,i,i,i) on every index. Under reflection each time index gives a minus sign, and conjugation turns i into
  -i on each spatial index. For even rank the signs cancel, so the two-cluster function is the correlation of the same real moments on
  both sides. It is covariant because the half-ball is half of a full ball and the centered four-point function is invariant.
- For the rotation with dx0 = -x^a, dx^a = x0 one finds D_E A D_E^{-1} = iB_a, and the derivative of e^{-tau p0 - i **p.x**} is
  i(p^a d/dp0 + p0 d/dp^a) of the same exponential. The two factors i cancel. This gives (5.12) with the stated sign. I tested the sign on
  dM = p_a p_b d mu with lower indices (kernel `lower_index_generator`) and the finite form
  M(Lambda E') = Lambda^{-1} M(E') Lambda^{-1 t} at an explicit boost (kernel `lower_transport`).
- Only the chamber tau > 2R is used, for real rotations that stay inside it, then analytic continuation in tau and Fourier uniqueness.
  No separated insertion is moved to real time. Polynomial moments are finite after a little more heat, by the forward cone.
- Singular mass distributions are allowed. The smoothing is over the Lorentz group, at fixed mass sets. No conservation law and no locality of F^(l) is assumed.

**8.5 The two boost gains, (5.11). HOLD.** PROVED. Compare the output region sqrt s in [1/(4t), 2/t], |p| <= 2/t with the region of the same masses and
1/R <= |p| <= 2/R, which lies in P_{K/R} for K >= 3.
- *Rank two.* Left squared: t^{-4} t^{-2} nu. Right squared: at least the 00 component. Its test pulls back to w w^t with w = (p0, -**p**)/sqrt s. The
  traceless spatial part has squared norm (2/3)|p|^4/s^2 (kernel `time_component_pullback`), so the right side is at least c R^{-2}(t/R)^4 nu. Scalar and vector
  parts are orthogonal to it. The ratio gives t^{-2}(R/t)^3 in norm. HOLD.
- *Rank four.* Averaging opposite boosts, whose transports are positive inverses of each other, gives at least the rest norm (kernel `inverse_pair`,
  `opposite_boosts`). The shell measures give R/t. HOLD.
The gain needs t >= R and uses positivity of the whole matrix measure, not of single components.

**8.6 The sum, (5.7). HOLD.** PROVED. With (5.10) the degree-two, degree-four and remainder terms cost t^4 t^{-2}(R/t)^3 d_i, t^4 t^{-4}(R/t)R^2 d_i
and t^4 t^{-6} R^4 d_i. For R <= t each is at most C 2^{3i-j} d_i (kernel `annulus_costs`). The sum over j >= 3i is a constant, so the total is C sum d_i.
Everything is uniform in eps in (0,1/4) and in partial radial intervals. A fixed multiple of the cube-root radius also works. **Exact scope:** a Euclidean
ball in the relative separation, norms before squaring, sup over eps inside the sum. A radius t^beta with beta > 1/3 is not covered, and an
angular cutout is not covered.

**8.7 Interference, (5.13). HOLD.** PROVED. The square root of A_j is min(sqrt S_j, lower limit of the norm). The clipping is 1-Lipschitz (kernel
`clip`) and lower limits respect a uniform error e_j. The reverse triangle inequality in l^2 gives the sum statement, and sum e_j^2 is finite by
(5.7). So U is unchanged by the deletion. The literal L is not claimed to be unchanged. Indices where the retained part meets a bound beta_j and the full
one falls below beta_j/2 satisfy beta_j < 2 e_j (kernel `exception_cost`), so the lost sum of beta_j^2 is at most 4 sum e_j^2.
A lower bound on the retained part that forces logarithmic growth therefore serves the original consumer.

## 9. The regulated bound (5.14)

**HOLD.** PROVED. After the weight t^{-2}:
- r <= t: section 8.6 for all i <= j gives C 2^{-3(j-i)} d_i, no loss in eps;
- r > t, tau <= t: heat t on X(y) gives four points at distance at least t, whatever the diameter, so ||P_{K/t} X(y)|| <= C t^{-6} d_j. In units of t the kernel
  has a majorant eps^{-m_1}(1+|x'|)^{-5}. The volume t^4 and the outer t^4 leave eps^{-m_1} t^2 d_j;
- tau >= t: the operator argument of section 6 in units of t, with two factors M(1/t), gives eps^{-m_3} t^8 M(1/t)^2 = eps^{-m_3} t^2 d_j.
Kernel `regulated_costs`. **Exact scope:** a bound with weight t_j^{-2} eps^m, at every eps in (0,1/4). It is not a bound on A_j. A constant
amplitude passes it. The null limit cannot be read from it, because the constant grows like eps^{-m}. It is a first upper estimate on the whole response and no estimate of U.

## 10. Controls and boundary examples

- **Free Maxwell (PLAN 5.1). HOLD at control scope.** Theta = 0. Two back-to-back photons with equal linear polarization have opposite
  magnetic directions, so electric and magnetic parts add in T_11 - T_22 and the spin-two weight is not zero. The free theory is scale
  invariant, so S_j is a positive constant. Then B = 0, U holds and L fails.
- **Decoupled photon below a massive factor. HOLD at control scope.** With the total stress, Theta acts on the massive factor only. Its vacuum output is
  killed by chi and its other outputs are above the mass. So A_j = 0 for late j while S_j stays constant.
- **Weak U(1).** Conditional on decoupling or quantitative asymptotics, as PLAN says. No verdict on the premise.
- **Hidden translating factor. HOLD.** A stress that ignores a translating field violates N/`VacuumReconstruction.lean:50-87` on all fields.
- **Contact ambiguity (PLAN:509-511). HOLD, local scope only.** The ordered band vector has scaling degree at most 4 at the origin. Two extensions
  differ by a point mass (a derivative has degree at least 5), and K'(p;0) = 0 kills it. This concerns this one ordered band distribution. It
  bounds no contact term of a metric variation, time-ordered product or dispersion relation.
- **Radial profiles (PLAN:513-519). HOLD, numbers only.** b and b-tilde satisfy (5.6), the short-ball sum and (5.14). The complete values give A_j of
  order t^{-4} and A_j = 1. So (5.6), (5.7), (5.14) and a favorable radial sign decide neither L nor U. No field theory is attached to the
  profiles, so there is no K1.

## 11. Kernel files and guides

**11.1 The author's two files, replayed. HOLD.** Lean 4.36.0, `lean -j1 -M 4000`, no other Lean process, 80 percent free memory. Both
exit 0. `W.lean` and `Powers.lean` are byte-identical to `W01.source` and `Pow01.source`. My logs are byte-identical to `W01.log` and
`Pow01.log`. Sixteen theorems, no `sorry`, no `native_decide`, axioms within propext, Classical.choice, Quot.sound.
SHA-256: `W.lean` 40e58ccc96ee663443f3bdb46dbc2c48d881e7f1caf2b801d7fb738972c5837e,
`Powers.lean` 4b3216e0287c26d025ac5f12c9894a8076b461c17fd8df8f1587b8ef79ede80c.

What they check, against PLAN:526:

| Theorem | Content | Remark |
|---|---|---|
| `scale_costs`, `cone_sum`, `cutoff_tail` | integer exponents for (5.1)-(5.3) and the tail i >= 3n | arithmetic only |
| `wick`, `boost_phase` | sign algebra with u^2 = -1 on **one** spatial axis | the three-axis form is in my file |
| `angular`, `traceless` | B = 3A from one rotation; 6 > 0 | not a sphere integral |
| `small_region`, `boundary` | exponents of the table in PLAN 5.6 C | arithmetic only |
| `tree_slack` | 8n + 4l <= 16 and + 3 < 24 | the conditions on alpha, gamma, eta are not in it |
| `virtuality`, `null_leg` | k^2 = (1-lambda^2)s/4; (E^2-q^2)^2 = (E-q)^2(E+q)^2 | ring identities |
| `calibration` | 1/2 * 1/2 * 2 * 1/2 = 1/4 | the factor 1/4 in c_0 only |
| `comparison`, `profile` | exponents of (5.8)-(5.14) and of the scalar example | arithmetic only |
| `interference` | the identity behind x^2 <= 2y^2 + 2e^2 | not (5.13) itself |

PLAN:526 describes them correctly and says that they check no analytic step. No verdict here rests on them.

Output of my replay of `W.lean`, verbatim:

~~~text
'ShellResponse.scale_costs' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShellResponse.cone_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
W.lean:21:48: warning: Variable name `hi` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hi

Note: This linter can be disabled with `set_option linter.unusedVariables false`
'ShellResponse.cutoff_tail' depends on axioms: [propext, Quot.sound]
'ShellResponse.wick' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShellResponse.angular' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShellResponse.traceless' does not depend on any axioms
'ShellResponse.small_region' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShellResponse.boundary' depends on axioms: [propext, Classical.choice, Quot.sound]
'ShellResponse.boost_phase' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

Output of my replay of `Powers.lean`, verbatim:

~~~text
'ResponsePowers.tree_slack' depends on axioms: [propext, Classical.choice, Quot.sound]
'ResponsePowers.virtuality' depends on axioms: [propext, Classical.choice, Quot.sound]
'ResponsePowers.null_leg' depends on axioms: [propext, Classical.choice, Quot.sound]
'ResponsePowers.calibration' depends on axioms: [propext, Classical.choice, Quot.sound]
'ResponsePowers.comparison' depends on axioms: [propext, Classical.choice, Quot.sound]
'ResponsePowers.interference' depends on axioms: [propext, Classical.choice, Quot.sound]
'ResponsePowers.profile' depends on axioms: [propext, Quot.sound]
~~~

**11.2 My own file.** `check-2580/lean/Check2580.lean`, SHA-256 220dba9a4f748b03c1808ebdf25eae5fc8a105cc6ecdf110458e37b5a66b2795. Exit 0, 26 theorems,
no `sorry`, no `native_decide`. A first version failed: two theorems did not compile (a pair equality that was only
definitional, and the base case of the Abel sum). It is kept as `Check2580-attempt1.lean` with `Check2580-1.log`. The statements are finite algebra
on explicit vectors, or ring and order identities. They support the steps named in sections 3 to 9 and nothing analytic.

~~~text
'Check2580.half_difference_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2580.both_virtualities' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2580.wick_tensor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2580.lower_index_generator' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2580.lower_transport' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2580.time_component_pullback' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2580.opposite_boosts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2580.inverse_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2580.cell_count' depends on axioms: [propext]
'Check2580.cell_moment' depends on axioms: [propext]
'Check2580.sphere_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2580.sphere_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2580.angular_matrix' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2580.one_contraction' depends on axioms: [propext]
'Check2580.normalizations' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2580.shear_shell' depends on axioms: [propext, Quot.sound]
'Check2580.rank_two_gain' depends on axioms: [propext, Quot.sound]
'Check2580.rank_four_gain' depends on axioms: [propext, Quot.sound]
'Check2580.annulus_costs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2580.regulated_costs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2580.calibration_errors' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2580.two_arm_parameters' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2580.abel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2580.sparse_cover' depends on axioms: [propext, Quot.sound]
'Check2580.clip' depends on axioms: [propext, Classical.choice, Quot.sound]
Check2580.lean:238:40: warning: Variable name `hb` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hb

Note: This linter can be disabled with `set_option linter.unusedVariables false`
'Check2580.exception_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**11.3 Guides (floating point, never a proof step).** Criteria were written first (`guides/CRITERIA.txt`). G1, the angular part of the
calibration: passed, numbers in section 7. G2, the shell bounds of (5.3): passed, numbers in 4.6. Single thread, `nice`, a few seconds each.

## 12. What holds only at fixed regulator or fixed scale

| Statement | Uniform in | Not uniform in |
|---|---|---|
| Existence of (D), spatial decay, large-time integral | nothing: fixed j and eps | eps -> 0, and j |
| Single-leg null remark | mass, on one compact momentum patch away from 0 | the shrinking annulus of the joint multiplier |
| Local integrability near zero | eps in (0,1/4), directions | the output band b is fixed |
| (5.5) | directions, shapes of the pair | b fixed while r -> 0 |
| (5.6) | t >= 1 and eps | relative only if t^4 h^alpha -> 0 |
| (5.7)-(5.13) | eps, h up to a fixed multiple of the cube root, partial radii; summed over j | larger radii, angular cutouts |
| (5.14) | all j and eps, with weight t_j^{-2} eps^m | no statement at eps = 0 |
| (W) | every long prefix N | constants depend on the witness, chi and t_* |

Everything is a continuum statement on the selected phase after all lattice and period limits. Nothing is at a named coupling, so the
yardstick (FINISH.md:73) does not move.

**Optional or needed.** The consumer needs section 4 and the existence of (D), nothing else. (5.6), (5.7), (5.13), (5.14) and PLAN 5.8 are optional. Had one of them
failed, the consumer and the dispatch of L would stand, but L could not import it. None failed.

## 13. The record: obligations, contract, gates, dispatch

**13.1 Earlier lines.** The compared quantity is new. The crux is the same.

| Line | Its exact target | State | Relation to L and U |
|---|---|---|---|
| R | limsup of the log mean of x - A d <= 0, an off-diagonal two-point sign (`plan-2514-R-astra63.md:15-40`) | K4, row 2517; open | different quantity. PLAN reuses its proved error estimate, not its target |
| T | lower limit of the log mean of the scalar two-point function is 0 (`plan-2514-T-astra63.md:26`) | failed repair and K4, row 2523; open | different quantity. (5.8) uses only mu((0,1]) < infinity, which is proved and weaker than T |
| I | gain for a three-point function with two curl legs (`plan-2524-I-astra63.md:33-40`) | open, powers missing | different letters and different order |
| E | lower limit of y(t) is 0 | K4, row 2575; open | W uses its measure formula, no dip |
| P | l(t) <= K y(t)^alpha | K4, row 2578; open | W uses (6.3) at its checked scope, no power bound |

PLAN:186 calls these five different liabilities, and PLAN:81 says that R and T do not supply L. HOLD for all five, by comparing the
exact targets above.

I looked for an earlier charge to the two-source response in `FINISH.md` and `library/` (search terms dilaton, two-trace, absorptive, a-theorem,
null energy, Komargodski, and the plan families 2514 to 2569). I found survey entries (`gap-wall-vectors-max.md:67`,
`gap-kernel-solve-fable.md:146,167`, `gap-purity-mp-strategy-fable.md:416-427`) and the scalar warning in T's repair (`plan-2514-repair-T-fable.md:205-206`,
check `:153`). None is an attempt at a bound on (D). The registry calls its own inventory incomplete (`test-registry.md:70-72`), so the exact
claim is "none found". **No exhausted line is reopened.** If L's author pays L by proving R, T, E or P, that work belongs to those lines and to their counts
(`next-plan-2514-astra63.md:187`: a new title does not reset a count).

**13.2 Is the requested work only an equivalent criterion?** The pair (L, U) is equivalent to the gap on the witness (4.5, 4.8). Given U, L is equivalent to the
gap. Given L, U is. The same was true of R and T (`next-plan-2514-astra63-check.md:39`), of I and D (`next-plan-2524-astra63-check.md:68`), of entry, M and H
(`next-plan-2533-astra63-check.md:410`) and of E and P (row 2578). Those plans earned no progress, and their attacks were sent. L alone follows from the gap. That L alone implies the gap is not shown, and I know no
case on the intended class where L holds without a gap. So "strictly weaker" is OPEN. The job asked of L's author is an estimate on one defined response, which rule 13(d) allows. A returned
criterion in place of an estimate pays nothing, and text L says so.

**13.3 Contract.** PLAN 1.1 reads r8 correctly: compact connected groups with simple Lie algebra, one phase, full field content, 0 < m < infinity. A win here would supply the lower bound
of clause (G) for one SU(2) witness. PLAN:188 uses r8:48-54 as written. The old two-provider wording at r8:55 and row 2491 differ. That does not matter here, because no adverse use ends a line.

**13.4 Gates and rules, dispatch by dispatch.**

| Item | L | U | R | C, N |
|---|---|---|---|---|
| G1' mechanism and falsifiers (Maxwell, weak U(1), coexistence, hidden translating field) | HOLD: all four named; L must fail on the first two | HOLD: says that photons pass U and are stopped at L | HOLD as a conditional text | checks are exempt |
| G2 blocklist, no trace sandwich, not stronger than the target | HOLD: a gap implies L in every theory | HOLD: a gap implies U | HOLD | exempt |
| G3 no fixed physical side | HOLD: t_* free | HOLD | HOLD | exempt |
| One proof brief per wave | HOLD: L only | only after C(L) | only after a check finding | - |
| 13(a) one inequality with its scale | HOLD: (L) on the shells t_j | HOLD: (U) | set by the finding | - |
| 13(b) falsifier first, criterion fixed | falsifier named, no criterion in the text: footer | same | same | - |
| 12(e) GUIDE before a proof attack | not met literally. No numerical guide reaches (D) at late shells. Rows 2571 and 2574 used the first test inside the run instead. Same reading here: footer | same | same | - |
| 12(f) obstruction work at most about 20 percent | not in the text: footer | footer | footer | - |
| 13(c) two-round stop | in PLAN section 3, rule 2, not in the text: footer | footer | - | - |
| Authorized now? | **yes** | **no** | **no** | C(L) after L; N no |

**13.5 The debit. HOLD.** PLAN:186 charges W as round one on the lower bound and (5.14) as round one on the upper bound. Each has one ordinary round left. This matches the practice for R and P, whose
plan sections counted as round one (`test-registry.md:52,56`). It is the cautious reading, since W does not attempt the total response. A continuum lemma does not reset the count, as rows 2515 and 2517 read rule 13(c).
If L comes back open, rule 13(c) ends ordinary rounds on L (K4). C(L) must then make the one rule 14(b) check of that application, and the lead records it.

**13.6 PLAN section 3, rule by rule.** HOLD for all seven as proposed procedure, with these scopes.
- Rule 1: its conditions are met by sections 4 to 9.
- Rule 2: see 13.5.
- Rule 3: a session end is a checkpoint, not a kill. Exhaustion means that every specified calculation is done and the surviving case passes every proved bound. The author reports it, the check decides it.
- Rule 4: agrees with rule 13(d) and r8:48-54. A partial bound that a photon-like deficit passes does not authorize U.
- Rule 5: "forces a strictly positive lower limit in U in the gapless alternative" is the right condition, by 4.5 and 8.7. L itself satisfies it.
- Rule 6: narrower than rule 13(g) in allocation only. Eligible repairs that are not sent stay recorded. Only a checked K1 or a failed repair closes a line.
- Rule 7: compatible with the owner's rules. No base replay.
**Order.** L before U: HOLD. The free photon passes U and fails L, so a proof of U would not separate the Yang-Mills vacuum from it.

**13.7 Can L be sent unchanged?** Yes. The text states (L) with PLAN's quantifiers, points to (D) and 1.1, names the controls, excludes unchecked additions and equivalent criteria, and allows exceptions only with an
accounting that still contradicts U. I looked for a specific reason to hold it: a failed premise, a wrong sign, a spent mechanism, a blocked target, a missing definition. I found none. That a proof looks hard is not a reason to hold.

*Allowed imports, exact scope* (text L refers to this list):
1. The statements of N and the finite Wilson law, as hypotheses.
2. (D) with the signs of section 3, existing at each fixed (j, eps) in the order space, then time.
3. (5.1)-(5.3), (W), and the contradiction of 4.5, on common data.
4. (5.4) on K. (5.5) at fixed output band, uniform in directions, for small r.
5. (5.6) at radii with t^4 h^alpha -> 0, c_0 > 0.
6. (5.8)-(5.13), including (5.9) for Theta, the transport law (5.12) for even rank and both gains (5.11).
7. (5.14) with its losses. The single-leg remark on a patch away from zero momentum.
8. The controls and the local contact statement of section 10, at their scopes.
9. The HOLD items of checks 2571, 2575 and 2578 at the scopes stated there. E, P, R and T are open and may not be assumed.
Not importable: section 15 of this file, the removed sections of the three earlier checks, the scans, the free runs of row 2570, the public sum rules, any infrared endpoint, any scattering identification, and any contact-term bound beyond item 8.

*Footer for L* (logistics, the text stays as it is):
- This is the second and last ordinary round on the lower bound. Round one was PLAN section 5.
- State the criterion of the first test before running it. Limit work explaining obstructions to about a fifth of the run.
- The imports are the list in 13.7 of check 0. Section 15 of check 0 is left out of the copies.
- The radii up to a fixed multiple of t_*(t/t_*)^{1/3} carry a summable norm. Say which radii carry the lower bound.
- A refutation of L on this witness would prove that this vacuum is gapless (4.8). State it as that claim.

**13.8 What a valid L would authorize.** After one check: U, on exactly the data of L (same run, matched refinement, selected character, stress, chi, f, t_*). Nothing else. It would not be a gap, an endpoint, a
statement for other groups or a release of base work. L proved is credited at its scope. Whether the remaining step from U to the gap counts as progress under rule 13(d) is for C(L) to say.

## 14. Registers

### 14.1 Claims

"Unpaid" is the first step missing between the claim and a gap.

| # | Claim | PLAN lines | Verdict | Scope | First failure or unpaid step |
|---|---|---|---|---|---|
| 1 | Witness: SU(2) `publishedRun`, its matched refinement, selected character, order of limits | 27 | HOLD | as a binding, conditional on N | base not replayed |
| 2 | Tensor, trace and Fourier conventions | 31, 44-54 | HOLD | selected phase | none |
| 3 | (D) defined at each fixed (j, eps), space then time | 33-54, 300-325 | HOLD | fixed regulator, outgoing cutoff kept | null limit |
| 4 | (5.1), (5.2) | 214-224 | HOLD | j >= 0 | none |
| 5 | (5.3) | 226-236 | HOLD | gapless case, rows 2571 and 2578 | none |
| 6 | (W), every long prefix | 69-73, 238 | HOLD | same | none |
| 7 | L and U contradict each other if m_phys = 0 | 74, 240-246 | HOLD | same data for both | L, then U |
| 8 | A gap makes L and U hold | 74, 208 | HOLD | any witness | none |
| 9 | "A single scalar from the vacuum cannot see this channel" | 11 | HOLD | two-point level | none |
| 10 | Trace times trace has a nonzero projection on the implementing tensor; the decoupled photon's stress is missed | 11, 131 | HOLD | short distance, fixed band | size at long distance |
| 11 | (5.4) for Theta | 251-255 | HOLD | closed space K | none |
| 12 | (5.5), both lines | 257-298 | HOLD | fixed b, all directions, small r | b may not grow |
| 13 | Local integrability, no prescription | 300-304 | HOLD | uniform in eps | none |
| 14 | Single null leg | 327-331 | HOLD | one leg, patch away from 0 | joint multiplier |
| 15 | (5.6) and "relative calibration" | 335-360 | HOLD | t^4 h^alpha -> 0 for the relative form | size h^2/(t l_h^2) |
| 16 | (5.9) for the trace, d_i summable | 381-405 | HOLD | K, D large | none |
| 17 | (5.8) | 375-379, 407 | HOLD | R = 2^i, i >= 1, output K/R | none |
| 18 | (5.10), (5.12), transport law | 412-453 | HOLD | rank 2 and 4, compact cluster | none |
| 19 | (5.11), rank two and rank four | 424-430, 455-459 | HOLD | t >= R, K >= 3 | none |
| 20 | (5.7) | 363-371, 462-478 | HOLD | ball up to a fixed multiple of the cube root, norms | radii beyond |
| 21 | (5.13), U unchanged, exceptions summable | 480-486 | HOLD | sums; not the literal L | retained part |
| 22 | (5.14) | 488-502 | HOLD | weight t^{-2} eps^m | both losses |
| 23 | Free Maxwell and decoupled photon pass U and fail L | 206-208 | HOLD | control theories | none |
| 24 | Contact ambiguity killed by the angular average | 509-511 | HOLD | this ordered band distribution | other prescriptions |
| 25 | Radial profiles | 513-519 | HOLD | numbers only | none |
| 26 | Kernel receipts and their description | 522-559 | HOLD | finite algebra | all analysis |
| 27 | Conjunction earns zero; no strict weakening claimed | 74, 188 | HOLD | rule 13(d) | - |
| 28 | L or U strictly weaker than the gap | not claimed | OPEN | - | no separating case |
| 29 | Priorities among routes, 1.3 | 77-86 | ARGUED, no verdict | citations read in the record support the quoted facts | public papers not opened |
| 30 | Capacity, model quota | 99, 563 | not checked | - | - |
| 31 | **(L)** | 56-61 | **OPEN** | - | a lower bound on the complete response at radii beyond the cube root |
| 32 | **(U)** | 62-66 | **OPEN** | - | any upper bound without the losses t^2 and eps^{-m} |
| 33 | **Gap for the witness** | - | **OPEN** | - | L |

No FAIL. No wording change is required before use.

### 14.2 Adverse uses

| Use | PLAN lines | Verdict | Exact scope |
|---|---|---|---|
| Maxwell and the decoupled photon refute an axioms-only proof of L | 208, 131 | HOLD | excludes proofs of L that use only Wightman axioms, positivity, an implementing stress and scale covariance. Says nothing about the truth of L on the Wilson vacuum |
| Weak U(1) as a further control | 208 | OPEN premise | conditional on decoupling or quantitative asymptotics |
| "A proof confined to the removed ball cannot alone supply the growing sum" | 486 | HOLD | Euclidean balls up to a fixed multiple of the cube root, sum form |
| (5.14) decides neither input | 325, 502-504 | HOLD | that bound |
| Radial sign plus the known bounds do not prove L | 513-519 | HOLD | that inference. No K1 |
| "That method has spent its case" | 504 | HOLD as a preset stop | only for an argument that uses the local coefficient of (5.5)-(5.6) with no bound on the complement. Before it rejects a return, C must show that the return has this form |
| No new round on E, P, T | 186 | HOLD | as recorded in rows 2575, 2578, 2523 |
| U not before a sufficient L; one repair at most | 96, 189-190 | HOLD | scheduling |
| A refutation on one choice reaches only that choice | 189 | HOLD | see also 4.8 |

None of these closes a line. If the lead uses one to reject work, the registry entry should quote this table.

## 15. New arguments of this checker (UNCHECKED; leave out of the copies for L)

Nothing above uses this section.

**N-1. A free massless scalar with the canonical stress also passes U and fails L.** PROVED here, checked by nobody. Kernel for the algebra
only: `check-2580/extra/Extra2580.lean` (4 theorems, exit 0).
Take Theta = c times box(phi^2), c not 0, any curvature coupling except the conformal one. S_j is a positive constant, because the improvement term is pure spin
zero and two back-to-back scalars have a traceless p_i p_j.
- *Output with four particles.* The first pair has spatial momentum **k** and energy at least |**k**| > k0. The other pair has spatial momentum
  **p** - **k** and energy at least |**p** - **k**| > p0 - k0. The energies add up to p0, a contradiction. So there is none for lambda > 1.
- *Output with two particles.* One exchanged line, l = k - p_2 or k - p_1. The two time orders (n and -n) combine to
  4(l.p_1)(l.p_2)/l^2 minus 4E_1E_2, and the last term does not depend on n (kernel `two_orders`). With k^2 = (p-k)^2 = kappa the exchange is
  2 kappa - l^2 - kappa^2/l^2 (kernel `exchange`). The two exchanges have l_t^2 + l_u^2 = 2 kappa - s (kernel `channel_sum`). So everything except -kappa^2(1/l_t^2 + 1/l_u^2)
  is independent of n and dies under g.
- *Size.* kappa = O(eps), and 1/l^2 averages to O(log(1/eps)), since 4l^2 = -s(1 + lambda^2 - 2 lambda n.m) (kernel `pole_variable`). So B_{j,eps} = O(eps^2 log(1/eps)) in norm
  at fixed j, and A_j = 0.
A small quadrature agrees with this rate (`extra/scalar_limit.log`; a guide).
*Meaning.* L must exclude soft scalar radiation as well as photons. The canonical scalar fails T and passes R, but here it behaves like the photon. This sharpens the warning at PLAN:186 for the
object (D) itself.
*What would need a check:* any use of N-1 as a control in a brief, or to reject a return. *Effect on the decision now:* none. L goes the same way with or without it. I advise against spending the one N slot on it now. It would become
relevant if a return on L uses a mechanism that treats spin-one radiation only.

**N-2 (ARGUED).** In the usual gapless scenarios (free photon, free scalar, an infrared fixed point reached by irrelevant or marginally irrelevant operators) the trace becomes weak at long distance. Then A_j is summable or
nearly so, U holds and L fails. So L carries almost all of the discrimination, as R did in row 2514. This is an expectation about difficulty. It refutes nothing.

## 16. Limits and run record

**Not verified by me.** The November construction. The proofs of rows 2571, 2575, 2576, 2578, 2514, 2516 and 2518 beyond the parts redone above. The public papers (PLAN:17, 82).
The capacity figures. Model identity in other sessions. The five unstaged web files. The lane-wide absence of an earlier charge, beyond the search in 13.1.
**Independence.** I used the same release statements and checked inputs as the author. For (5.5), (5.9), (5.11) and (5.14) I followed the author's route line by line and redid each estimate. Different data paths exist only for the finite facts: explicit
boosts, the 24-cell moments, the Wick contraction at rational directions, the quadrature of the full kernel, the invariant example for (5.12), and the shell guide.
**Run.** One session, 2026-12-22 to 2026-12-23. The conversation context was compacted three times. I re-read PLAN and the decisive sources afterwards. No other model, no subagent, no network. Lean jobs ran one at a time, each after `pgrep -x lean`
returned nothing and with 80 percent memory free: two replays, two runs of my file, one run of the extra file. Nothing was written outside this folder, and nothing in the record was edited, committed or sent.
**Files.** `check-2580/replay/` (author's files, logs), `check-2580/lean/` (my file, both attempts, logs), `check-2580/guides/` (criteria, scripts, logs), `check-2580/extra/` (section 15 only), `check-2580/fences.py`, `check-2580/check.interim.md`.

## 17. Next executable decision

1. **Record this check.** No registry rejection follows from it. Note the count for the row 2579 plan: lower bound L, round one used; upper bound U, round one used.
2. **Look at the returns that are already running** (row 2570, runs b, c, d) before the dispatch, as PLAN:191 asks. A finished result there needs its own check before it is used or displaces L.
3. **Send `briefs/L.txt` unchanged** to gpt-6.3-astra at max effort on the Mac mini, as one continuous job under PLAN section 3, with the footer of 13.7. Stage PLAN, `ym4d-plan-2579/`, the sources of row 2579 and this file without
   section 15 and without `check-2580/extra/` and the interim copy. If a start now would force a restart at the December 26 refresh, start after it (PLAN:99). That is a question of capacity, not of substance.
4. **When L returns,** closed or open, send `briefs/C.txt` unchanged with that one return to a fresh Claude Opus 5.6 at max effort. If a safeguard stops that run, use Gemini 4 Carbon, as PLAN:99 says.
5. **Keep U, N and R unsent.** U needs a checked lower result that forces a strictly positive lower limit in (U) in the gapless case, on the same data. N needs a new claim that the decision would use. R needs one numbered failure with a surviving estimate.

RESULT: Check 0 of row 2579, by Claude Opus 5.6, not the author. HOLD, conditional on the November statements and the checked rows named in 4.1: the gapless logarithmic shear bound (W) and the contradiction of L with U on common data; the definition (D) at each fixed regulator; the uniform pair estimate (5.5); the calibration (5.6) on small radii; the summable norm up to the cube-root radius (5.7) with (5.8)-(5.13); the regulated upper bound (5.14) with both losses; the controls and the two boundary examples at their stated scopes. Failed: nothing in PLAN. The author's 16 kernel theorems replay and check finite algebra only; 26 theorems of my own passed after one failed first version. OPEN: L, U, the gap, and whether L or U is strictly weaker than the gap. First unproved step: a lower bound c_delta log(1+S_j)/(1+j) on the complete response A_j on late shells with S_j >= delta in the selected Wilson vacuum, from radii beyond the cube root. Dispatch: L can go now with its text unchanged and the footer of 13.7, as the last ordinary round on that bound; U, N and R stay unsent. No gap, no strict weakening, no endpoint moved.
