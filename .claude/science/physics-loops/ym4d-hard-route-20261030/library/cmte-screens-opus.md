# Row 2207: check of the Gaussian-order engine screens (rows 2060, 2064)

Author: Claude (Opus 5.5) committee probe. Status: complete.

## Log (as I go)

- Read in full: LANE/library/gap-engine-screen-astra62.md (204 lines), LANE/library/gap-net-screen-astra62.md (319 lines), FINISH rows 2060 and 2064. Lane clone at fd587b26d.
- Numerics (GUIDE only) in cmte-screens-opus/gslab.py: g_b(p) of 2064 eq (1), d = 4, c_H = 1, computed by 1D reductions of the hyperbolic kernels (not the author's code). Output: g_inf - g_b > 0 at every tested b|p| in [0.25, 48]; b|p|^3 (g_inf - g_b) rises to 0.2345 near b|p| = 4 and tends to 0.23438 = 15/64. The claimed constant in (7a) is 3/8 = 0.375. Scaling (2) reproduced to 6 digits.
- cmte-screens-opus/mix2060.py (GUIDE): end-to-end numerical check of 2060 eq (1). Full SU(2) Wilson temporal plaquettes on a 3x4 periodic spatial lattice, two time slices, symmetric chart, moving Coulomb slice built from projectors and a polar isometry, optional line-mean rotation; coefficient of eps*z*u by a third mixed central difference. With z of zero spatial mean: r=0 numeric 1.360308 vs (1) 1.360326; r=1 numeric 0.371020 vs (1) 0.371024; line rotation changes nothing at this order. With z of NONZERO spatial mean, r=0 still agrees but r=1 does not (-1.070 vs 0.190): the frame term of (1) holds only on the k != 0 temporal sector (the note's line 45 removes k = 0 from the Gaussian, so this is a scope statement, not an error).
- cmte-screens-opus/detcheck.py (GUIDE): direct discretised determinant (N links for u_t, D sites for u_s, spin coupling by link-site averaging) vs 2064 eq (1). Per k, -F'' equals the (1) integrand minus d/dk[k Tr x^2 (G_N+G_D)], converging in the grid (e.g. 0.23912 vs 0.23910 at n=200). The total derivative integrates to a local, centring-dependent term that is the same at both levels of (3) when one global x is used.
- cmte-screens-opus/frac.py (GUIDE): exact continuum net fraction with pinned walls, disk A = 2 pi: L=2,T=Lh 0.9078; L=4 0.9308; L=8 0.9460; T=2Lh: 0.954, 0.965, 0.973.
- cmte-screens-opus/sheet.py, v0.py (GUIDE): the 2060 thin-box sum has log slope 0.03973 at n = 1024 -> 2048 (target 1/(8 pi) = 0.03979); the 2060 bulk sum (3) has slope 0.00823 at n = 64 -> 128, differences halving towards 1/(12 pi^2) = 0.00844. At n of order 16-64 both slopes are 2-10 percent low.
- Lean (Mac mini, ~/lean-replay/r2207/R2207.lean, Lean 4.36.0, `lean -j1 -M 4000`, plain decide): the rational facts used below. Output verbatim, also in cmte-screens-opus/lean-replay.txt: six lines "'<name>' does not depend on any axioms" for f2060_I_fails, f2060_II_passes, f2060_margin, f2060_window, f2064_7b, f2064_wall; exit 0; SHA-256 b8f3b9269b3ef0e115af723fa6c5ff01233c382c712dbc4bf9aa85c1e74888f1.

---

# Report

Who checked: Claude (Opus 5.5). The author of both notes is Codex (gpt-6.2-astra). My route differs from the author's: I re-derived each step by hand, and I wrote my own numerical checks along other data paths: full SU(2) matrices, a direct discretised determinant, and image sums. I did not run or read the author's verify.py. Labels: PROVED means a complete hand derivation written or re-done here. CHECKED means checked by me against the note. GUIDE means numerical evidence only, not a proof step. ARGUED means a reasoned claim without a full proof.

## Row 2060 (LANE/library/gap-engine-screen-astra62.md)

**Step (1), lines 63-77. Verdict: HOLDS WITH CORRECTION (a scope correction; nothing downstream changes).**
- Explicit part. I expanded U+(U-)^{-1} and (U-)^{-1}U+ with the symmetric chart B^{1/2}e^{u}B^{1/2}. The skew mixed parts are +(eps/2)J(b_t u+ - b_{t+1} u-) and its negative. This is line 74. Pairing with z_x and -z_{x+s} gives D<Jz̄,ū> - b̄<Jz̄,Δu>, as at line 77. PROVED (re-derived).
- Frame part. On the moving slice, <D_b ξ, u> = 0 at first order gives <∇ξ, Lu> = -r b_t <J ξ̄_s, u_s> for ξ of zero mean. The flat cross term -<∇z, Δu> then has eps-derivative r(D<Jz̄,ū> + b̄<Jz̄,Δu>). The sign at line 77 is right. PROVED (re-derived).
- Numerical check, GUIDE (mix2060.py). Full SU(2) Wilson plaquettes on a 3x4 periodic spatial lattice, a moving slice built from projectors and the polar isometry, and a third mixed difference. Results: r=0 gives 1.360308 against 1.360326 from (1); r=1 gives 0.371020 against 0.371024. The line-mean rotation does not change the coefficient, which confirms line 89's claim at this order.
- Correction. The frame term needs ξ = z_t to have zero spatial mean. If z has a k = 0 component, the r = 1 coefficient differs (GUIDE: -1.070 against 0.190). Corrected statement: "(1) holds for temporal fluctuations with zero spatial mean on every slice." Line 45 already removes the temporal k = 0 sector, and Y_0 uses only k ≠ 0. So (3)-(5) and the table do not change.

**The factor (1+r)^2, lines 144-151. Verdict: HOLDS as algebra for the registered test.**
- z is independent across times, and odd moments vanish. So Cov(X,Y_0) = (1+r)V_0 + (r-1)[term (4)], and Var Y = (1+r)^2 V_0 + V_h. For design II this gives B_CS = 4V_0 + V_h exactly. CHECKED.
- (5): I re-derived the coefficient c_H/(12 pi^2), both as 4 pi/(2 pi)^3 x 1/2 x 1/2 x 2/3 and from the lattice sum. GUIDE: the slope converges to 0.00844.
- C_n is O(N) in d = 4: I checked the image estimate at line 119. With g_1 = 11c_H/(24 pi^2), the fractions are 2/11 and 8/11. The margin is 8/11 - 2/3 = 2/33 (Lean).
- **Scope correction (the lead's caveat, made sharper).** (1+r)^2 is a property of the chosen lift's score; it is not a property of the measure. With an interior window of fraction w the same proof gives 4w(1+r)^2/11 (line 188). For r = 1 this approaches 16/11 as w → 1. ARGUED: the two end regions add only O(1) to the log coefficient, by the image bounds at lines 117-119.
- Consequence. Var X_II ≥ (16/11 - δ) g_1 log n at Gaussian order. The net one-loop rate is g_1 (2064 (4) and (6)). So in this lift the direct term E V'' must carry at least about (5/11) g_1 log n. ARGUED. A projected score variance can therefore exceed the net response, and it is not a stiffness gain.

**Direction of the bounds. Verdict: correctly stated for what B_CS bounds; misleading if it is read as an engine statement.**
- B_CS = Cov(X,Y)^2/Var Y is a lower bound on sup_Y, which equals Var X, the current variance of one lift.
- The net gain is Var V' - E V''. A lower bound on Var V' bounds the net gain in neither direction.
- "Design II passes, margin 2/33" therefore shows only that Var X_II ≥ (8/11) g_1 log n + O(1). "Design I fails" refutes nothing about design I's current or its net gain; line 184 says this. The RESULT line (204) must be read in this sense only.

**Controls. Verdict: all HOLD.**
- 4D U(1): J = 0, so both tests vanish. CHECKED.
- 5D: the integrand goes as r^3 dr / r^3, so the sum is a finite constant; N = n and there is no log. CHECKED.
- Thin box: GUIDE, sheet.py, slope 0.03973 → 1/(8 pi) per unit c_H; with c_H = 8 this is 1/pi. This equals the O(N) one-loop (N-2)/(2 pi) at N = 4. On this sheet the test equals the whole score, so B_CS = Var X. The direct term there has no log, because nearest-neighbour E|Z_x - Z_y|^2 is bounded. So on the sheet, and only there, the projected variance is the net gain. ARGUED for the direct-term statement.

## Row 2064 (LANE/library/gap-net-screen-astra62.md)

**Step (1), lines 59-72. Verdict: HOLDS at its stated scope:** continuum, Gaussian order, and a shift-invariant treatment of the k integral.
- In d = 4 the y components cancel the ghost, so F_q = (1/2) log det of the (t,s) block, with u_t Neumann and u_s Dirichlet.
- PROVED (re-derived): the spin term -(1/2)Tr(G M' G M') gives -4q^2 ∫∫ G_N G_D. The orbital term, after ∂_k G = -2kG^2 and symmetrisation, gives 2q^2 k^2 ∫∫ (t-v)^2 G^2 plus 2q^2 ∂_k[k Tr(x^2 G)]. The weights are (d-3)/2 and 1/2.
- GUIDE (detcheck.py, a direct discretised determinant on links and sites): per k, -F'' equals the integrand of (1) minus ∂_k[k Tr x^2(G_N+G_D)]. Example: 0.23912 against 0.23910 at n = 200.
- Caveat. Under a hard k cutoff the total derivative integrates to 2∫x^2 dt per slab, which depends on the centring and is not zero. The note handles this correctly, in two ways. (a) The integrand of (1) does not contain x. (b) With one global x the boundary terms equal 2∫_0^T x^2 dt at both levels and cancel in (3), as lines 72 and 242 state. So (1) is valid only inside differences, or under proper-time or lattice-periodic regularisation. It is not valid as an absolute value under a hard cutoff.
- (4), PROVED (re-derived): the two integrals give 1/(4K^3) and 1/(8K^5), and the tangent substitution gives 2/p^2 and 2/(3p^2). So g_∞ = c_H(1 - (d-2)/24)/(pi p^2). In d = 4 the factor is 11/12. This is the standard split 4 - 1/3 = 11/3.

**Step (3), lines 90-98. Verdict: HOLDS.**
- Bookkeeping re-derived: H_h = -∫_{D_h} g_h - ∫_{D_h^c} g_T, and H_{Lh} is the same at Lh. Their difference is (3), because D_{Lh} ⊂ D_h for a star-shaped D.
- The sectors factorise in (k,p) because the background depends only on t. CHECKED.
- Required: one regulator, common to both levels (see (1)).

**Step (6), lines 131-141. Verdict: HOLDS in the bulk**, with the order of limits: spatial density first, then a/h → 0, then T → ∞.
- Scaling (2): GUIDE, g_b(p) = b^2 g_1(bp) reproduced to 6 digits. So I_4(Lh) = I_4(h).
- The ring integral of 11c_H/(12 pi p^2) is (11c_H/(24 pi^2)) log L for every star-shaped D. PROVED (re-derived).

**Step (7a), the input to (7b). Verdict: HOLDS, with room.**
- GUIDE (gslab.py): b|p|^3 (g_∞ - g_b)/c_H is positive on b|p| in [0.25, 48]. Its maximum on b|p| ≥ 4 is about 0.2345, against the claimed 3/8.
- PROVED by an image calculation (leading term only): the two walls give g_∞ - g_b = 15c_H/(64 b|p|^3) + (exponentially small terms). I did not bound the exponentially small terms. I also did not line-check the hand proof of the sign at lines 153-159; the numerics agree with it.

**Step (7b), lines 170-184: is (35/44, 1) right? Verdict: HOLDS, and it is loose.**
- Ring integral 3c_H(L-1)h/(16 pi A T). Relative loss 9 pi (L-1)h/(22 A T log L) < 9/44 for A = 2 pi and T ≥ Lh.
- 35/44 - 2/3 = 17/132. Lean checks the arithmetic, including 4·21 + 3·121 < 512.
- Exact continuum values (GUIDE, frac.py), disk A = 2 pi:

  | | L=2 | L=3 | L=4 | L=8 | L=16 |
  |---|---|---|---|---|---|
  | T = Lh | 0.908 | 0.922 | 0.931 | 0.946 | 0.957 |
  | T = 2Lh | 0.954 | 0.961 | 0.965 | 0.973 | 0.978 |

- The upper end, "strictly below 1", follows from the sign. Scope: Gaussian order, a/h → 0, infinite spatial density, pinned outer walls for all modes, T ≥ Lh, disk with A = 2 pi. For smaller A the bound degrades like 1/A.

**Invariance. Verdict: HOLDS for what is claimed.**
- The quantity is the E-Hessian, per volume, of -log(marginal density of the retained face data at the classical trace).
- Any change of the interior variables leaves it unchanged, Jacobian included, because it is an integral; the 3x3 rescaling check (line 299) shows this. So any interior lift gives the same value. It uses no test and no window.
- It does depend on two things. (a) Which data are retained; in the 4D bulk the step does not depend on the shape of D. (b) The volume on the retained data, fixed by the Haar left frame; an E-dependent reparametrisation of retained data would add the Hessian of a log-Jacobian.
- The claim is correct as worded ("lift, test and window"). "Change-of-variables-invariant" is right for interior variables only.

**Controls. Verdict: all HOLD.**
- U(1): ad H = 0. CHECKED.
- 5D: (4) gives 7c_H/(8 pi p^2), and (9) has no log. PROVED (re-derived).
- Sheet (10): Tr G_D = (b coth(Kb) - 1/K)/(2K) re-derived. The ring gives (1/pi) log L, which is O(4)'s (N-2)/(2 pi). PROVED (re-derived).

**Not checked by me:** the Wilson-lattice-to-continuum section (lines 188-242) and the EMB lattice check (line 287). I read them; they are ARGUED.

**Additional finding (ARGUED).** The 2064 screen cannot tell classes apart at Gaussian order. Take any self-similar filtration that releases complete momentum sectors with exact determinants. In the 4D bulk its step is the universal one-loop g_1 log L, by (3), (4) and the scaling (2). "Net fraction 1" is therefore the value every such class gets. It admits the slab class; it does not select it.

## What the screens do and do not show for a finite slab of height d and spatial side n

Both rows are Gaussian-order (one-loop) statements; neither bounds anything at order-one coupling.

**Row 2060.**
- It gives the asymptotic coefficient of log n in a box with free time ends, with an O(1) remainder whose size is not given.
- At practical sizes the remainder is not small: at n = 16-64 the local log slope of (3) is 5-10 percent below its limit (GUIDE).
- The quantity is a lower bound on one lift's score variance. It depends on the lift and the window (2/11, 8/11, 12/11, up to about 16/11). It is not a net stiffness.
- So 2060 gives no benchmark for a finite (d, n) slab. It also does not support or refute either design as an engine.

**Row 2064.**
- It gives an exact Gaussian-order value of a net quantity, under three idealisations: continuum (a/h → 0, with no rate), infinite spatial density (taken first), and pinned outer walls.
- At height d = T = Lh the continuum net fraction is about 0.91-0.96, not 1. The proved interval is (35/44, 1).
- For a finite spatial side n nothing is proved. The transverse momenta are quantised, and the p = 0 family is removed at cost O(1/n) in d = 4. When n/(Lh) is O(1), the inner edge of the released ring sits at a few lattice momenta, and the lattice sum replacing 2 pi log L carries O(1) relative corrections.
- The existence statement at line 307 gives no rate. Neither does the lattice section.
- So for the running finite-slab calculation the correct benchmark is the exact finite Gaussian sum on that lattice (that d, n, h, L and those walls). It is not g_1 log L, and it is not 35/44. A finite-slab value below 1, or even below 35/44 at small n and h, would not contradict 2064. It would also say nothing about the order-one regime.
- If the running calculation measures a projected score variance (2060 type) and not the net marginal stiffness, it cannot be compared with 2064's value at all.

RESULT: Every named step holds at its stated scope; none is WRONG. 2060 eq (1) is PROVED here by re-derivation and agrees with an end-to-end SU(2) numerical check (GUIDE). Its correction is a scope fix only: it holds on the k ≠ 0 temporal sector, which is the sector the note keeps, so 2/11 and 8/11 stand. The factor (1+r)^2 and coefficient (5) hold, but as a lower bound on a lift- and window-dependent score variance, which reaches about 16/11 g_1 (ARGUED). That bound is not a net gain in either direction. 2064 (1), (3), (4) and (6) hold (re-derived; (1) also checked by a direct determinant, GUIDE), with the total-derivative term cancelling only in differences at a common regulator. (7a) holds with room (sup about 0.2345 against 3/8; asymptote 15/64). (7b)'s interval (35/44, 1) is right and loose (exact about 0.91-0.96 at T = Lh, GUIDE). The invariance claim holds for interior changes, lifts, tests and windows. All controls hold. Lean checks only the rational arithmetic (no axioms). First unproved steps: the end-region bound behind the w → 1 claim for 2060; the sign proof of (7a) (lines 153-159) and the lattice-to-continuum section of 2064 (lines 188-242), which I did not line-check; and any statement for finite spatial side n or finite a/h, which neither note proves.
