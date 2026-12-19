# Row 2335 · Periodic return tail (H4) on the ordinary Wilson torus, r = 8

Author: Claude Fable 5.2 (laptop subagent), 2026-12-07. Worked blind to committee plans.
`LANE = ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.
Scripts and Lean: `<tmp> (`falsifiers.py`, `falsifiers.out`, `R2335.lean`, `R2335.out`).

Sources read in full: `LANE/library/cmtep-check-pinned-clusters.md` (284 lines), `LANE/ym4d-cmtep-pinned-clusters/gauss_Gret.out` (50 lines). Read in part: `LANE/library/cmtei-checkthermalport-opus.md` L1-70 (§0), `LANE/library/cmteg-couplingwin-astra62.md` L9-26, `LANE/library/cmtep-pinned-clusters.md` L374-392 and L452-458.

Labels: PROVED = complete written proof here. CHECKED = by me, by the stated means. CITED = file and line. ARGUED, GUESSED as usual.

## 0. Outcome in one paragraph

**H4 is not proved and not refuted. No Wilson probability bound was obtained, in either direction, on any October lattice.** Nothing below uses the Wilson action beyond positivity, symmetry and the centre symmetry of the transfer. What is delivered: (1) a proof of the cylinder test as stated in the brief, including threshold pins; (2) the falsifiers, run in exact arithmetic, and the estimator fixed before any data; (3) one new exact identity that turns the finite-m lower test into a two-sided test and prices later threshold crossings by a ground-state quantity at lag 2k; (4) one new necessary condition for H4 in terms of the seven temporally twisted partition functions, which uses no ground state and can be measured or bounded directly; (5) the first unpaid inequality and the allowance left, which is the whole 1/32768.

## 1. Estimator, direction and rejection threshold (fixed before any Wilson data; no Wilson data was then used)

- Law: the ordinary periodic Wilson measure on B_j x 2k at beta = C.path.beta N p N, one marked slice x. Period 2k, never k.
- Event at finite m: E_m = {Q_m(x) > 516/515}, with Q_m built from pinned cylinders of lengths k, (2m-1)k, mk at the same pin. The lag in A stays k.
- Direction: alpha_2k(E_m) is a **lower** bound for alpha_2k(A) at every m (Lemma 1). A rigorous lower bound on alpha_2k(E_m) strictly above 1/32768 refutes H4 on that lattice. A value below 1/32768 at finite m decides nothing.
- Upper direction: only through Lemma 2 below, which needs a second term.

## 2. The cylinder test

Fix one shape, one (p,N), hence one finite lattice. k = 4 d_N is even.

**Lemma 1 (PROVED).** For every pin x: (a) C_(n+1)(x)/C_n(x) is weakly increasing in n >= 1; (b) C_n(x)/(lambda_0^(nk) Omega(x)^2) decreases to 1; (c) Q_1 = 1 and Q_m increases weakly to 1 + R_k(x); (d) alpha_2k(E_m) increases to alpha_2k(A), and a pin with 1 + R_k = 516/515 exactly lies in no E_m and not in A.

Proof. CITED: the transfer kernel is continuous, positive and symmetric on the compact quotient X, with simple top eigenvalue and positive continuous Omega (`cmtep-check-pinned-clusters.md` L46). Since nk/2 is an integer, sewing and symmetry give C_n(x) = ||K_(nk/2)(x,.)||^2. Parseval in an orthonormal eigenbasis psi_i, with the eigen-equation fixing continuous representatives (same file L60), gives the pointwise formula C_n(x) = sum_i lambda_i^(nk) psi_i(x)^2. Put u_i = (lambda_i/lambda_0)^k in [0,1] (k even) and mu_x = sum_i psi_i(x)^2 delta_(u_i). Then M_n(x) := C_n(x)/(lambda_0^(nk) Omega(x)^2) = Omega(x)^(-2) int u^n dmu_x = 1 + R_(nk)(x). The total mass of mu_x may be infinite, but int u^n dmu_x is finite for n >= 1.
(a) For n >= 2, Cauchy-Schwarz on u^n = u^((n-1)/2) u^((n+1)/2) gives C_n^2 <= C_(n-1) C_(n+1). So r_n = C_(n+1)/C_n satisfies r_(n-1) <= r_n for n >= 2.
(b) The atom at u = 1 has mass Omega(x)^2 > 0 by simplicity. Compactness gives u_1 = sup_(i>0) u_i < 1. So 0 <= M_n - 1 <= u_1^(n-1) R_k(x), which tends to 0, and M_n decreases.
(c) Q_m = M_1 M_(2m-1)/M_m^2 (the powers of lambda_0 and Omega cancel). Q_1 = 1. Q_(m+1)/Q_m = r_(2m-1) r_(2m)/r_m^2 >= 1 by (a), since 2m-1 >= m. The limit is M_1 = 1 + R_k by (b).
(d) Each Q_m is continuous, so E_m is open. E_m increases with m by (c). Since Q_m increases to its supremum 1 + R_k, some Q_m exceeds 516/515 exactly when 1 + R_k does. So the union of the E_m is A, and continuity from below of the probability alpha_2k gives the limit. A threshold pin has Q_m <= 516/515 for all m. End of proof.

**Lemma 2 (PROVED, new; exact finite-m error).** For every pin and every m >= 1,

    Q_m = (1 + R_k)(1 + R_((2m-1)k)) / (1 + R_(mk))^2,   hence   (1 + R_k)/(1 + R_(mk))^2 <= Q_m <= 1 + R_k,

and for all m' >= m: Q_m'/Q_m <= (1 + R_(mk))^2. Consequently, for m >= 2, 0 < h < log(516/515) and eps = exp[(log(516/515) - h)/2] - 1,

    alpha_2k(A) <= alpha_2k(log Q_m > h) + alpha_2k(R_(2k) > eps)
               <= alpha_2k(log Q_m > h) + (1 + 1/eps) theta(2k)/(1 + theta(2k)).

Proof. The identity is the formula for Q_m in the proof of Lemma 1(c). The inequalities use R >= 0 and Q_m' <= 1 + R_k. If x is in A and log Q_m(x) <= h, then (1 + R_(mk))^2 > (516/515) e^(-h), so R_(mk) > eps, and R_(mk) <= R_(2k) for m >= 2 (M_n decreases). The marked 2k law has density (1 + R_(2k))/(1 + theta(2k)) with respect to pi (CITED: `cmtep-check-pinned-clusters.md` L86-91). On {R_(2k) > eps}, 1 + R_(2k) <= (1 + 1/eps) R_(2k), and int R_(2k) dpi = theta(2k). End of proof.

This is the "price of later threshold crossings" asked for: the event sup_m log(Q_m/Q_2) > log(516/515) - h lies inside {R_(2k) > eps}. No independence is used.

Numerical allowances (CHECKED, Lean, §6). Take h = (1/2) log(516/515). Then eps > 1/2063, because (1 + 1/2063)^4 <= 516/515. The second term is at most 2064 theta(2k). The split 1/65536 + 1/65536 = 1/32768 is met if

    (U1)  alpha_2k(Q_2 > sqrt(516/515)) <= 1/65536,     and     (U2)  theta(2k) <= 1/135266304  (about 7.39e-9).

**Neither is paid.** (U2) is a full-time trace bound about 8800 times stronger than the bound 281609/4345181175 that H4 is meant to produce. So Lemma 2 as used here **transfers the burden to a trace assumption**. It is not a proof route for H4 by itself. Its honest scope: it shows that the upper side of the cylinder test needs, in addition to a Q_m tail, a tail for the ground-state-normalized quantity R_(mk) under the marked law, and it identifies that quantity exactly. I found no way to bound alpha_2k(R_(mk) > eps) from pinned cylinders of bounded length alone. The two-state falsifier (§3) shows that no such bound exists without a spectral input.

**Midpoint affinity (PROVED, confirms the brief).** With nu_(n,x)(dz) = K_(nk/2)(x,z)^2 dz/C_n(x), positivity of the kernels and sewing give affinity(nu_(1,x), nu_(2m-1,x)) = int K_(k/2)(x,z) K_((2m-1)k/2)(x,z) dz / sqrt(C_1 C_(2m-1)) = C_m/sqrt(C_1 C_(2m-1)) = Q_m^(-1/2). The bad threshold for 1 - affinity is 1 - sqrt(515/516). Marginalizing to any observable cannot decrease the affinity, so a coarse observable gives a lower test only. I did not evaluate any Wilson link integral for b, c.

## 3. Falsifiers (CHECKED by me; exact rational arithmetic in `falsifiers.py`, output `falsifiers.out`)

- beta = 0: the transfer is the rank-one Haar projection, C_n is constant, Q_m = 1, R_k = 0, A is empty. PROVED (trivial).
- Two-state kernel, eigenvalues 1 and u: C_n = (1 + u^n)/2 and Q_m = (1+u)(1+u^(2m-1))/(1+u^m)^2. CHECKED symbolically against the definition for u = 1/2, 9/10, 99/100, 999/1000 and m <= 6; monotone in m up to 39; limit 1 + u. At u = 1 - 10^(-6): Q_2 - 1 = 2.5e-13, Q_16 - 1 = 5.6e-11, while R_k = u on both states. So **every upper test that looks at finitely many m only is rejected**. Lemma 2 passes this falsifier: its second term is alpha(R_(2k) > eps) = 1 there.
- 17-state control (row 2333): R_k(common) = 1/134216704, R_k(rare) = 2097151/1024. Period 2k: alpha(A) = 3145727/137441050624 <= 1/32768. Period k: alpha(A) = 419635/27262976 > 1/32768. Both comparisons Lean-checked (§6). On this chain Q_2 > 516/515 exactly on the rare atoms (Q_2 = 228.1 there, 1 + 7.4e-9 on the common atom), so the m = 2 lower test under the 2k law returns the exact alpha_2k(A), and the same event under the k law fails. The estimator of §1 uses period 2k.
- Lemma 1(a),(c) and Lemma 2: 300 random positive spectral measures, exact arithmetic, all pass.
- 2D SU(2) Wilson circle, exact characters, floating point: Q_m is monotone with limit 1 + R_k on a 4000-point grid at three couplings. This is a scalar-type control. It says nothing about the 4D tail.

## 4. A necessary condition without the ground state (PROVED, new)

For v in (Z_2)^3 let V_v multiply by -1 every spatial link in direction i that leaves the plane x_i = 0, for each i with v_i = 1. V_v preserves product Haar and every spatial plaquette (a plaquette holds zero or two such links). Applied to both end slices, it preserves every temporal plaquette. It commutes with vertex gauges. So V_v is a unitary involution on L^2(X,dx) that commutes with T, and K_t(V_v x, V_v y) = K_t(x,y). By simplicity and positivity V_v Omega = Omega. Put

    z_v = Tr(T^(2k) V_v)/Tr(T^(2k)) = int K_2k(x, V_v x) dx / Tr(T^(2k)).

Then 0 <= z_v <= 1: the integrand is positive, and T^(2k) = (T^k)^2 is a positive trace-class operator that commutes with the involution V_v. Let P_0 = (1/8) sum_v V_v, the projection on zero electric flux. P_0 Omega = Omega, so Tr(T^(2k) P_0) >= lambda_0^(2k). Hence 1 + theta(2k) = Tr T^(2k)/lambda_0^(2k) >= Tr T^(2k)/Tr(T^(2k) P_0) = 8/sum_v z_v, that is

    sum_(v != 0) (1 - z_v) <= 8 theta(2k)/(1 + theta(2k)).

With the row 2333 implication H4 => theta(2k) <= 281609/4345181175 (taken as given), **H4 on a shape implies sum_(v != 0)(1 - z_v) <= 281609/543182848 < 1/1928 on that shape, so each of the seven ratios obeys z_v > 1 - 1/1928** (constant Lean-checked, §6).

ARGUED (standard change of variables, not written out here): z_v is the ratio of the Wilson partition function on B_j x 2k with 't Hooft twist v in the (time, i) planes to the ordinary one, at the same beta.

Direction and use. This is necessary, not sufficient. A rigorous upper bound z_v <= 1 - 1/1928 for one v, on one shape, at one (p,N), refutes H4 there. I have no such bound. The value of the criterion: it is a ratio of two ordinary partition functions, needs no Omega, lambda_0 or pinned cylinder, and is the standard vortex free energy. It is the cheapest rigorous refutation target I can name, and the cheapest quantity to sample first.

## 5. Trace conditions on both sides (PROVED; small sharpening of row 2333)

- Necessary: theta(2k) <= 281609/4345181175 (row 2333, given).
- Sufficient: alpha_2k(A) = [pi(A) + int_A R_(2k) dpi]/(1 + theta(2k)) <= 515 theta(k) + theta(2k) <= 515 theta(k) + theta(k)^2, by Markov for R_k and theta(2k) <= theta(k)^2. So theta(k) <= 1/16875521 suffices (Lean-checked; row 2333 had 1/16908288 from the constant 516). This is a half-time trace bound. It is an assumption, not a Wilson estimate.

Between these two there are more than two orders of magnitude in theta(2k) terms even for a single state, and the Gaussian guide `gauss_Gret.out` L49-50 places the Chernoff pass near m r = 23.8 to 24.5 with a mass parameter that has no Wilson calibration (CITED). No Wilson inequality moved either end.

## 6. Lean record (CHECKED, Lean 4.36.0 kernel on the Mac mini, plain `decide`, exit 0)

Folder `/Volumes/SANDISK SSD/lean-replay/r2335/`, file `R2335.lean`, SHA-256 `739dba1efd48e850eb011bc695ebbc4f3892aa1bc17dfb5272feb725af870d36` (same on both machines). Memory free before the run: 56 percent. Command `~/.elan/bin/lean -j1 -M 4000 R2335.lean`. Output verbatim:

```text
'Row2335.twistConst' does not depend on any axioms
'Row2335.halfTrace' does not depend on any axioms
'Row2335.quarticRoot' does not depend on any axioms
'Row2335.seventeenPass' does not depend on any axioms
'Row2335.seventeenFail' does not depend on any axioms
'Row2335.ceilingEq' does not depend on any axioms
'Row2335.ceilingLt' does not depend on any axioms
```

Meaning: twistConst is 8*281609*1928 < 4345181175 + 281609. halfTrace is (515*16875521 + 1)*32768 <= 16875521^2. quarticRoot is 2064^4 * 515 <= 516 * 2063^4. seventeenPass and seventeenFail are the two period comparisons. ceilingEq and ceilingLt re-derive the row 2333 ceiling and its comparison with 1/4096. These are seven closed natural-number comparisons. They prove no analytic step.

## 7. What was not done, and what failed

- **No Wilson link integral was evaluated or bounded.** No estimate of Q_2 under the marked law, no bound for b, c, no conditional affinity loss. The run found no inequality of the Wilson action that controls a pinned cylinder ratio at beta of order log d_N on a lattice of side 8 d_N. Every upper route I tried ends in a trace or gap assumption:
  - Markov on R_k needs theta(k) (§5).
  - Lemma 2 needs theta(2k) at 7.4e-9 plus an unpaid Q_2 tail. In a gapped system Q_2 - 1 is R_k to leading order, so (U1) is essentially H4 again with threshold sqrt(516/515).
  - A bootstrap that feeds H4's own output theta(2k) <= d^2 + 2 alpha back into Lemma 2 fails: the coefficient of alpha on the right is 2(1 + 1/eps), far above 1.
- No sampling was done. No tail, uncertainty or bias is reported.
- No family-level statement was obtained. The cofinal-p and jointly-good-N quantifiers are untouched: every statement above holds on each finite lattice separately and gives no probability on any of them.
- No obstruction result is claimed. The finite-m falsifier is a statement about tests, not about Wilson.
- The identification of z_v with a twisted partition function is ARGUED only.
- GUESSED, already in the record (`cmtep-pinned-clusters.md` L386-390, L452-458): whether r = 8 is large or small in physical units depends on barbeta; in a weak-coupling range H4 would be expected to fail. I add no evidence to this.

## 8. First unpaid inequality and allowance

First unpaid inequality, on each shape B_j and each jointly good (p,N): any Wilson upper bound

    alpha_2k( Q_2 > e^h ) <= s_1    for one fixed 0 < h < log(516/515),

with Q_2 = K_k(x,x) K_3k(x,x)/K_2k(x,x)^2 under the ordinary B_j x 2k marked law. Second unpaid inequality: alpha_2k(R_(2k) > exp[(log(516/515) - h)/2] - 1) <= s_2 with s_1 + s_2 <= 1/32768. **Nothing is paid, so the allowance left is the whole 1/32768.** The cheapest rigorous refutation target is §4: an upper bound z_v <= 1 - 1/1928 for one temporal twist.

RESULT: PROVED the cylinder test (ratio monotonicity, Q_m increasing to 1 + R_k, convergence of the marked masses including threshold pins), the exact finite-m identity Q_m = (1+R_k)(1+R_((2m-1)k))/(1+R_(mk))^2 with the resulting two-term upper decomposition, and a new necessary condition for H4 (each temporally twisted partition ratio above 1 - 1/1928); seven integer comparisons Lean-checked with no axioms. FAILED to obtain any Wilson bound on alpha_2k(A), upper or lower, on any shape or cutoff; H4 at r = 8 stays open in both directions and no family-level statement was reached. The first unproved step is a Wilson upper bound for the marked period-2k probability of {Q_2 > e^h} (equivalently the R_k tail), with the full 1/32768 allowance still unpaid; the Lemma 2 route additionally needs theta(2k) <= 1/135266304, which is an assumption stronger than H4's own output.
