# Check 2525: non-author check of PLAN (row 2524, next-plan-2524-astra63.md) and its section 5 first attempt

Checker: Claude Opus 5.5 (claude-opus-5-5), one top-effort non-author check, briefed by
LANE/committee-Y/BRIEF-2525.txt. Started and finished 2026-12-20 local time (2026-12-21 UTC).
PLAN's author is gpt-6.3-astra at max effort. I wrote none of PLAN, its run texts, its Lean file or
the rules applied below.

Status: COMPLETE. Sections 2-5 check the mathematics. Section 6 checks the allocation and the
tests. Section 7 is the register. Section 8 answers the questions of the brief. Section 9 is my Lean
record. The RESULT line is at the end.

Labels. PROVED: a deduction written out here or in PLAN and re-derived by me. CHECKED (this
checker): I re-derived the step from the primary sources. CITED (file:line): taken from a source and
not re-derived. ARGUED: a reasoned judgement, not a proof. "Not verified": I did not check it. Finite
examples are guides, never proof steps.

Order of work. No earlier assessment of PLAN exists. I derived the verdicts on PLAN section 5 from
PLAN and from N's Lean statements before I read any check of another return. I read the checks of
rows 2515, 2517, 2519, 2521 and 2523 only for the premises that PLAN cites (the two-point part of V)
and for the allocation part.

## 0. Sources read

- PLAN: LANE/library/next-plan-2524-astra63.md (571 lines), read in full twice.
- Run texts LANE/ym4d-plan-2524/{0,I,D,U,C,P}.txt: each is byte-identical (after strip) to its PLAN
  §2 block (0: PLAN:104-110; I: 114-140; D: 144-164; U: 168-182; C: 186-192; P: 196-204). BRIEF-2525
  text 0 equals 0.txt. My own comparison script; no differences.
- LANE/ym4d-plan-2524/Window.lean, kernel.zsh, check1-4.{pre,log}, checkpoint.md, packet.log,
  rerun-lead-mini.log, manifest.sha256. Record gap: the manifest lists check1-4.source and PLAN:547
  says "See check4.pre and check4.source", but no *.source file is in the clone's ym4d-plan-2524/
  folder. The manifest hash of check4.source equals the hash of Window.lean (f1297ee6...), so the
  final source is identified. The check4.log axiom lines equal PLAN:552-566 and
  rerun-lead-mini.log (exit 0).
- N, read-only on the Mac mini (_releases/OpenAI-YM-20261104/lean/YangMills): PerturbativeMatching
  (1-61), Existence (1-49), VacuumReconstruction (1-152), CorrelationHierarchy (1-201), Wightman
  (1-283), all in full. Anchors used below: VacuumReconstruction (VR) 39 minkowskiStress, 47
  affineVelocity, 52-87 ContinuedStress with implements at 65 and the charge at 83, 92 PhaseSource,
  102-103 stressAdjoint, 119 sliceGrowth, 129 boundary, 134 tensor, 139-143 Phases.selectedTheory;
  CorrelationHierarchy (CH) 150 centeredTrace, 158 traceTwo, 177-197 TraceTest (191 centered, 194
  amplitudePositive, 195 shortDistance, 197 excludes); Wightman (Wt) 84-88 cyclic vacuum, 226-234 W0
  with uniqueVacuum, 269 locality.
- Rules and record: FINISH.md:69-73 (rules 12-14 and the yardstick front), rows 2337 (FINISH:2426),
  2340 (2431), 2345 (2436), 2371 (2463), 2487 (2595), 2491 (2599), 2496 (2604), 2499 (2607),
  2510-2525 (2618-2633); targeted FINISH searches for overlap (section 6.4);
  library/cmteq-owner-decisions-neon.md:60-75; committee-Y/opus/index.md:40-56;
  library/test-registry.md:1-12, 25-27, 52-53; GOAL.md:18-28; library/cmtev-contract-r8.md: headings,
  32-60, 61-116 (section 0.1 in full), 84-90; library/assembly-status.md:1-7;
  committee-Y/BRIEF-2524.txt (in full).
- Earlier plans and checks: library/next-plan-2514-astra63.md:25-53, 177-189, 212, 278-281, 330-414;
  library/next-plan-2514-astra63-check.md:80-112, 180-295; library/plan-2514-T-astra63-check.md:
  186-240; library/plan-2514-repair-T-fable-check.md:27-41, 93-142, 203-252, 293-303;
  library/plan-2514-R-astra63-check.md:239-247, 286-306, 437; library/plan-2514-S-plus-astra63.md:
  630-750, 870-887; library/plan-2514-S-plus-astra63-check.md:350-480, 637; spot lines of
  plan-A-astra63-check.md:235-251, plan-B-astra63-check.md:756, plan-F-reopened-astra63-check.md:444,
  prior/openai-dec-methods-astra63-check.md:474.
- BLD (ym4d-fresh-attack-astra63/build.md): lines 353-409 only.
- Not read: BLD:654-683, 754, 4522-4639, 34572-34688; Kuckert's §3.3; the Jaffe-Witten pdf; PLAN's
  fetched public-causal/ and public-jw/ folders; r1:89-96; FINISH:2605; the outside thread's
  gap.md. None of them is load-bearing for a verdict below.

## 1. Verdict in brief

- The mathematics of PLAN section 5 HOLDS at its stated premises. I found no failed inference and no
  false conclusion. In particular the implication "projected logarithmic I plus D on the same
  selected vacuum give a full gap of at least a/16" HOLDS. It uses no Q-type premise: no operator
  norm of curls between excited states, no local net or affiliation, no mass-shell regularity, no
  charge identity beyond N's compact implementation on all hierarchy fields.
- Both converses HOLD: a gap gives I and D. So, under N's statements, I ∧ D is equivalent to the gap
  on the witness. This is an exact equivalence, so it is no crux advance under rule 13 (d). PLAN says
  the same.
- The estimates actually obtained on any matched witness HOLD: (5.1), (5.2), (5.3) with (5.4), and the
  clearance bound (5.7). They are proved statements at their scope. None is a new input for the crux.
- X0 ⇒ D (every d) HOLDS at the two-point level. The countertest (X0 fails, D holds) HOLDS on positive
  spectral data only. No strict weakening is demonstrated on the Wilson class, and PLAN claims none.
- Register: 59 rows: HOLD 53, FAIL 1, OPEN 5 (section 7). The one FAIL is a background citation at
  PLAN:21 (what GOAL.md selects in r8). No decision depends on it.
- Safe to send now, unchanged, in PLAN's order: I (with its check), D (with its check), U (with its
  check); P only if earned. No dispatch-changing correction. Four optional wording repairs
  (section 8.5).
- First unsupported step in PLAN's mathematics: none found. First unproved premise: I on one selected
  matched vacuum (the same-radius gain for the imaginary projected triple), then D on the same
  vacuum. U is independent of both.

## 2. Reconstruction of the two- and three-point quantities

CHECKED (this checker), from N and PLAN:31-57.

- Witness: one MatchedRun, one period sequence, its refinement and the selected character
  (Phases.selectedTheory = ⟨T.H, T.theory⟩, VR:139-143). The stress is ContinuedStress's
  minkowskiStress (VR:39), Hermitian on the selected phase (PhaseSource.stressAdjoint, VR:102-103),
  conserved (ContinuedStress.conserved, VR:60-64). Time is the last axis in N.
- Convention. ⟨φ(x)φ(0)⟩ = ∫ e^{-i(Et + k·x)} dμ with E ≥ 0, as in PLAN:31, 35, 123-124.
- The curls W_ij = ∂_i T_0j − ∂_j T_0i are Hermitian with zero mean (⟨T_0j⟩ is constant by
  translation invariance, and the curl of a constant is zero). The summed measure ν is positive.
  w(b)^2 = ν{0 < E ≤ b} is finite and nondecreasing, and v = b^{-5} w. A scale-invariant theory with
  timelike spin two has w^2 ∝ b^{10} (stress of dimension 4, curl of dimension 5), so v is a positive
  constant (PLAN:39).
- Ordered triple. ⟨W_I(x) W_J(0) W_K(z)⟩ = ∫ e^{-iqx + irz} dF_IJK(q, r). Translating a whole suffix of
  the word is a matrix element of the translation representation. So q (bra side) and r (ket side)
  lie in the closed forward cone, and the middle letter carries q − r. The vacuum components at q = 0
  or r = 0 vanish because ⟨W⟩ = 0 and the vacuum is unique (Wt:234).
- Normalization. For a scale-invariant theory b^{-15}⟨dF, φ(q/b, r/b)⟩ is independent of b. So A_M and
  B_M are constant when M is at least the finite order of F on compacta (PLAN:234). A_M uses complex
  tests in the box |u_0|, |z'_0| ≤ 1, |u|, |z'| ≤ 2 with C^M caps 1. B_M uses only the imaginary part of
  the single triple (23, 12, 13), on real tests that are symmetric in their two arguments and invariant
  under simultaneous spatial rotations. B_M ≤ A_M.
- I (PLAN:61) and D (PLAN:62) are well posed. Both are independent of the energy unit: a change of
  unit rescales v by a constant and moves the upper end of D's supremum, which costs at most C a^d.
  If v(b) = 0, every exterior vector of energy at most b vanishes, so B_M(b) = 0. The clause "at zero
  interpret the right side as zero" costs nothing.

## 3. The implication I + D ⇒ gap, step by step

### 3.1 The Ward identity (5.6), PLAN:320-338. HOLD

CHECKED (this checker). N's ContinuedStress.implements (VR:65-87) holds for every field B of every
grade d of the hierarchy, for any curve of proper Lorentz transformations with derivative V, any
translation vector t, any compact real time test f with integral one, and any compact spatial cutoff c
equal to one on a ball outside which every point at times in supp f is spacelike to the test support.
The charge is Σ_b T_0b(J_b) with J_b = (t + Vx)_b c f (VR:47, 83). The identity is
i[charge, B(m)] = (spin part)(m) + Σ_a B(D_a), D_a = −∂_a(u_a m).

- Spin part. The rotation in the ij plane sends the 2-form e_i ∧ e_k to e_j ∧ e_k, so W_ik goes to
  W_jk at the centre (I = ij, J = ik, K = jk). I re-derived PLAN:324: the spin action on j_i plus the
  i-derivative of the orbital term gives ∂_j j_k − ∂_k j_j. The overall sign depends on the
  active/passive convention; (5.7) uses absolute values, so the sign does not matter.
- Charge as a moment. With P = −|x|^2/2, ∫ P W_ij = ∫ (x_i j_j − x_j j_i), by integration by parts.
  Terms with ∇c lie where c ≠ 1, that is spacelike to the word, and commute with it by locality
  (Wt:269).
- Centering. With P_c(x) = −|x − c|^2/2 the moment is ∫P W_I + c·(translation charges) + |c|^2 (a
  term that commutes with the word). So the charge about c is Q_0 − (Vc)·P_transl, and the
  translations are implemented by the same premise (V = 0). The orbital term is (V(x − c))·∂, zero
  at x = c. Both sides are polynomials in c. Equating coefficients as distributions, multiplying by
  the powers of the middle location and summing removes the orbital part. This is legitimate on
  compact joint tests and then by tensor-test density.
- Extension. The identity is linear in the time test: i[Q_f, A] = (∫f)·(rotation derivative of A)
  for real compact f (split f with ∫f = 0 into two probabilities), then for complex compact f by
  linearity. It extends to Schwartz g by continuity, with the shadow cutoff η(x/√(1+t^2)): P g η is a
  Schwartz test that depends continuously on g.
- Contact terms. The identity is an exact identity of smeared operators. No product at coinciding
  points is evaluated or dropped. PLAN:336 "No contact term has been discarded" holds.
- Orderings. Shifting the middle letter to the origin gives
  ⟨W_K(z) W_I(y) W_J(0)⟩ = ∫ e^{-iQz + i(Q−r)y} dF_KIJ(Q, r) and
  ⟨W_K(z) W_J(0) W_I(y)⟩ = ∫ e^{-iQz + iry} dF_KJI(Q, r), as PLAN:338 states. A transfer cutoff alone
  limits only Q − r or r, so the bra cutoff is needed.

### 3.2 The clearance bound (5.7), PLAN:341-373. HOLD

CHECKED (this checker).

- Scaling. In Y = by, Z = bz the two-point side carries b^{-10}, the moment costs b^{-5} (two powers
  from P, three from the volume, and the factor b normalizing the time probability cancels the time
  Jacobian), and the triple carries b^{15}: −10 = −15 + 5 (Lean `normalizations`).
- Bra test ψ_δ ≥ 0, radial, equal to one on {q ∈ V+, q_0 ≤ 1}, supported in |q_0| ≤ 1 + δ/4,
  |q| ≤ 3/2, with k-th derivatives O(δ^{-k}). Since ν_K is carried by V+ and has no atom at 0,
  ∫ψ_δ(p/b) dν_K ≥ ν_K{0 < E ≤ b}. The three choices of K give at least w(b)^2 in sum.
- First part, weight P(X) χ(δX/L) g_δ(T). The time factor has transform ĝ(λ_0/δ), supported in
  |λ_0| < δ/4. In the first ordering λ = q − r', in the second λ = r'. With q_0 ≤ 1 + δ/4 and r' in
  the cone this gives 0 ≤ r'_0 ≤ 1 + δ/2 and |r'| ≤ r'_0 in both orderings. An extra cutoff on r', equal
  to one near this set and supported in |r'_0| < 1 + δ, |r'| < 2(1 + δ), does not change the pairing
  (equality on an open neighbourhood of the support). In units (1 + δ)b both momenta lie in the test
  box. The spatial factor is (L/δ)^5 (Pχ)^(Lλ/δ) (two powers from P, three from the volume). Each
  derivative costs at most C L/δ (L ≥ 1, so the cutoff cost 1/δ is smaller). So the C^M norm is at
  most C(L/δ)^{5+M}, and (1 + δ)^{15} is bounded. The first term holds with m = 5 + M (Lean
  `derivativeCounts`), as PLAN:465 says.
- Second part, the complement. Near the causal support of the commutator (|x| ≤ |t|) the weight
  equals δ^{-1} G_L(δT, δX), G_L = P g (1 − χ(x/L)) η(x/√(1+t^2)): with T, X dimensionless,
  η(δX/√(1+δ^2T^2)) = 1 when |X| ≤ |T|. On supp G_L, |x| ≥ L and |x| ≤ 2√(1+t^2), so |t| ≳ L, and every
  Schwartz seminorm of G_L is O_N(L^{-N}). The transform gives
  |∂^α(δ^{-5}Ĝ_L(λ/δ))| ≤ C δ^{-5-M} L^{-N} (1 + |λ|)^{-J} for |α| ≤ M (δ < 1). On the r'-annulus j
  (radius about 2^j) one of r', q − r' has size ≳ 2^j because q is bounded. In units 2^{j+2}b both
  momenta are in the box. The unit change costs 2^{(j+2)M}, the normalization 2^{15(j+2)}. J > N + M + 15
  makes the annulus sum C_N δ^{-m} L^{-N} Σ 2^{-Nj} A_M(2^{j+2}b). m = 5 + 3M covers δ^{-5-M} from
  Ĝ_L and δ^{-M} from the bra cutoff.
- Tempered majorant. With M at least the finite order of F on compacta, A_M(u) ≤ C(1 + u)^K for
  u ≥ 1, and A_M is bounded on compact positive intervals (the rescaled test costs (1 + 1/u)^M).
  So the annulus sum converges for N > K.
- Failure test, PLAN:375. Correct. (5.3) inserted alone gives v^2 ≤ C b^{-4-4θ} v^{2-θ}, which allows
  every small positive v. The second term cannot be dropped, because the spatial localization
  destroys the band limit of the time test.

### 3.3 The power iteration (5.8)-(5.9), PLAN:377-395. HOLD

CHECKED (this checker). Let e = V_d(a) + a ≤ 1.
- On [a/2, a], v(b) ≤ (a/2)^{-5} w(a) = 2^5 v(a) ≤ 2^5 e (Lean `halfIntervalFactor`).
- On [a, 1], v(u) ≤ V_d(a)(u/a)^d ≤ e(u/a)^d. For a ≤ u ≤ min(1, b_0) the power estimate gives
  A_M(u) ≤ C e^γ (u/a)^{d(γ+p)}, using 1 + e(u/a)^d ≤ 2(u/a)^d. Above that, the tempered bound and
  e ≥ a give (5.8) with k ≥ γ and k ≥ the growth degree. The term a in e exists exactly to supply
  e ≥ a there.
- a_n = a(1 + 2^{-n})/2, δ_n = 2^{-n-3}: (1 + δ_n) a_{n+1} ≤ a_n ⟺ (8u+1)(2u+1) ≤ 16u(u+1) with u = 2^n
  (Lean `nestedStepPoints`, `nestedStepSign`).
- Apply (5.7) at b ∈ [a/2, a_{n+1}] with L = 2^n. The first term is at most C 2^{2mn} s_n^γ, because
  (1 + δ_n)b ∈ [a/2, a_n]. The second is at most C_N 2^{(m−N)n} e^γ, because 2^{j+2}b ≥ 2a ≥ a, b ≤ a and
  N > k.
- Induction s_n ≤ B e 2^{-hn}: base s_0 ≤ 2^5 e ≤ Be. Exponents: 2m − hγ ≤ −2h iff hε ≥ 2m; m − N ≤ −2h
  iff N ≥ m + 2h (Lean `powerIteration`). Closing condition (CB^γ + C_N) e^ε ≤ B^2 2^{-2h}.
- a/2 lies in every interval [a/2, a_n], so v(a/2) ≤ s_n → 0 and w(a/2) = 0. All constants are
  independent of a. D supplies one a below the threshold. HOLD.
- PLAN:395 (ARGUED) is right: an inequality with v(2b) on the right could let weight concentrate
  between the cutoffs, and would not produce an empty band.

### 3.4 The logarithmic iteration (5.12)-(5.13), PLAN:456-487. HOLD

CHECKED (this checker).
- The power estimate implies (5.12): v^ε L_*(v)^λ is bounded at zero, and p can be raised for v > 1.
- First term with m = 5 + M (section 3.2). Tail with M' ≥ M large enough for tempered growth and
  m' = 5 + 3M'. For u ≤ b_0, A_{M'} ≤ A_M (smaller test set), and dropping the logarithmic gain gives
  A_{M'}(u) ≤ C e^2 (u/a)^k for u ≥ a. The M in the exponent condition is not increased. Bounding the
  two terms with different M is legitimate: each term's test is bounded in its own C^M norm.
- Gevrey time test: an even real compact density built from infinite convolutions of uniform
  intervals of widths c j^{-ζ}, 1 < ζ < 2, has transform bounded by C exp(−c|t|^{1/ζ}) with
  1/ζ ∈ (1/2, 1) (Lean `gevreyExponent`). Its autocorrelation, normalized at zero, is a real even
  admissible g with real even transform in (−1/4, 1/4). On supp G_L, |t| ≳ L, so L^{-N} becomes
  exp(−c' L^{1/ζ}).
- Radii: Σδ_n < 1/4 gives Π(1 + δ_n) ≤ exp(Σδ_n) ≤ 1/(1 − 1/4) = 4/3 < 2, using e^x ≤ 1/(1 − x) on
  [0, 1) (Lean `logRadiusBound`). So a_n ≥ 3a/4 > a/2 for all n.
- Induction s_n ≤ 2^5 e·exp(−n) with 2^5 e < 1. f(v) = v^2 L_*(v)^{-λ} is increasing on (0, 1) (its
  log-derivative is 2/v + λ/(v L_*) > 0). So the first term is at most
  C B_0^m (n+1)^{(σ+ζ)m} (2^5 e)^2 exp(−2n) (R + n)^{-λ}, with R = 1 + log(1/(2^5 e)). Since n + 1 ≤ R + n
  and (σ+ζ)m < λ, its ratio to (2^5 e)^2 exp(−2n) is at most C B_0^m R^{(σ+ζ)m−λ}, which tends to 0 as
  e → 0. The tail term over the target (2^5 e)^2 exp(−2n−2) is
  C_N (n+1)^{σm'} exp(−c' B_0^{1/ζ}(n+1) + 2(n+1)) / 2^{10}: the factor e^2 cancels. So B_0 is fixed
  first, independent of e, and then e is taken small. The order of choices is correct.
- σ, ζ > 1 with (σ+ζ)m < λ exist iff λ > 2m = 2(5+M) (Lean `logExponent`). At M = 5 the threshold is
  20 (PLAN:540).

### 3.5 Reduction to the single real functional B_M (§5.10), PLAN:517-538. HOLD

CHECKED (this checker), with my own kernel check of the signed permutations.
- All weights can be chosen real and rotation invariant: radial spatial cutoffs, real radial bra and
  partition multipliers, the real even time test with real even transform, and a shadow factor that
  is even in t and radial in x. G_L(−t, −x) = G_L(t, x), so its transform is real.
- Real parts. The two-point side is real and positive. The triple side enters as i times a pairing.
  Taking real parts, only imaginary parts of the triple pairings contribute, separately for each
  ordering and each annulus.
- Adjoint. For Hermitian fields conj⟨W_I(x)W_J(0)W_K(z)⟩ = ⟨W_K(z)W_J(0)W_I(x)⟩, hence
  conj dF_IJK(q, r) = dF_KJI(r, q). For F = F_{23,12,13} the reversed list is (13, 12, 23).
- Signed permutations. s12 (e1 ↔ e2, e3 → −e3) and s23 (e1 → −e1, e2 ↔ e3) have determinant +1 and act
  on 2-forms by A ↦ R A Rᵀ with (23, 12, 13) ↦ (−13, −12, −23) and (23, 12, 13) ↦ (−23, −13, −12)
  (Lean `signedPermsProper`, `curlImages`). The s12 image is the reversed list with three sign flips,
  of product −1 (`adjointSign`). For φ real and invariant under simultaneous proper rotations, the
  change of variables gives conj⟨dF, φ⟩ = −⟨dF, φ^op⟩. Hence Im is unchanged under
  φ → (φ + φ^op)/2, and Re vanishes on symmetric tests (PLAN:536, a correct control).
- Every ordering of three distinct components is reached up to sign by a proper signed permutation:
  one, s12, s23, s12·s23, s23·s12, s12·s23·s12 give the six orderings (Lean `allOrderings`). An
  improper map (the bare swap, det −1) carries W_23 to +W_13 and would reverse the sign; N's covariance
  is for proper transformations only (Lean `improperControl`). The triples in (5.6) are (K, I, J) and
  (K, J, I), always with three distinct components.
- The box and the caps are symmetric in the two arguments, so symmetrization keeps the test in the
  class. On low annuli B_{M'} ≤ B_M; the tail uses B_{M'} ≤ A_{M'} as the tempered majorant. HOLD.
- PLAN:538 (ARGUED): no positivity bound on the imaginary part is offered. I see none either.

### 3.6 From an empty curl band to the full Hilbert space (§5.7), PLAN:398-453. HOLD

CHECKED (this checker).

Support fact. Units: band lower energy 1. Hypotheses: B tempered, supported in |x| ≤ |t| + D, and
B̂ supported in {ω ≤ 2 − |k|} ∪ {ω ≥ 8}.
- Smoothing by a compact probability of radius ξ < 1/8 moves the lower branch by at most √2 ξ ≤ 2ξ (a
  point within ξ of {ω ≤ 2 − |k|} has ω ≤ 2 − |k| + |Δω| + |Δk|) and the upper branch by at most ξ. The zero
  region therefore contains 9/4 − |k| < ω < 31/4 on y = 0, an open set, since 31/4 < 63/8 (Lean
  `smoothingMargins`).
- The multiplier cos(y√(t^2 − |x|^2)) is entire in t^2 − |x|^2. On the thickened support,
  |x|^2 − t^2 ≤ C(1 + |t|), so it grows at most like exp(C|y|√(1+|t|)). The decay exp(−c|(t,x)|^α),
  α > 1/2, of the smoothing kernel's transform dominates that. A smooth cutoff around the support keeps
  the test Schwartz without changing the pairing. U is smooth and satisfies U_ωω = Δ_k U + U_yy
  (both t^2 and |x|^2 enter with the same sign), U|_{y=0} = b_ξ, U_y|_{y=0} = 0. All y-derivatives at
  y = 0 are (∂_ω^2 − Δ_k)^n b_ξ or zero, so the full jet vanishes on the zero region.
- Propagation from a timelike segment. For each spherical harmonic the reduced function solves
  u_rr + ((d_s − 1 + 2l)/r) u_r = u_ωω with d_s = 4. The energy on the shrinking interval
  (−T' + r, T' − r) has derivative −(|u_r|^2 + |u_ω|^2) ± 2Re(ū_r u_ω) at the two ends, each ≤ 0, plus
  −(2(d_s − 1 + 2l)/r)∫|u_r|^2 ≤ 0 inside. It starts at zero by the jet condition, so u = 0 in the double
  cone. The wave equation is invariant under translations and boosts in (ω, k, y), so any timelike
  segment can be moved to the time axis. The open zero region contains the segment between two of its
  timelike-related points: the lower boundary is 1-Lipschitz in k, so ω_s − φ(k_s) ≥ ω_1 − φ(k_1) > 0.
- Geometry. Upper tip (15/2, k, 0); lower tip (5/2 − 20, k + 20n, 0) with |k + 20n| = |k| + 20. Both tips
  lie in the zero region for every k. The segment (Δω = 25, |Δk| = 20) stays inside: along it the lower
  condition reads ω > −75/4 − 5|k|, and −35/2 > −75/4 (Lean `tipsInZeroRegion`, `segmentInside`).
  Points (3, k, y) with |y| ≤ 4 are inside the open double cone: 4 < 9/2 and 20^2 + 4^2 = 416 < (41/2)^2
  (`observationStrip`). For |ω| < 1/2 the forward ball from (ω, k, 0) to time 3 has radius 3 − ω < 7/2 < 4,
  inside the vanishing strip. The expanding-ball energy is nondecreasing (the boundary flux is
  dominated by the energy density) and is zero at time 3, so U(ω, k, 0) = 0. Letting ξ ↓ 0 gives B̂ = 0
  on |ω| < 1/2 for all k. At k = 0 this does not follow from the frequency gap alone (PLAN:407), and
  k = 0 is exactly where the moment below probes B̂. HOLD.

Application.
- w(a/2) = 0 means ν{0 < E ≤ a/2} = 0. ν is a sum of positive measures, so each W_I(f)Ω has no
  spectral weight in (0, a/2], and none at p = 0 (zero mean, unique vacuum). In units a/16 the weight
  is at E > 8 (Lean: 8·(1/16) = 1/2).
- For ψ in the band 0 < H ≤ 1 and a compact word A, B(t,x) = ⟨ψ, [W_I(t,x), A]Ω⟩ is tempered (word
  vectors depend continuously on tests, PLAN:238) and supported in |x| ≤ |t| + D by locality. In the
  e^{iωt} convention: the term ⟨ψ, A W_I(y)Ω⟩ has ω = r^0 ≥ 8; the term ⟨ψ, W_I(y)AΩ⟩ has ω = p^0 − q^0
  with p in the band and q in the forward cone, so ω ≤ 1 − |k − p| ≤ 2 − |k|. I recomputed both phases.
  PLAN's justification through U(u)W_I(f)U(−v) and averaging avoids applying an unbounded field to a
  sharply projected vector. (5.10) holds.
- Moment. With a compact spatial cutoff c_R, the test P c_R g has transform supported in
  supp ĝ × R^3 ⊂ {|ω| < 1/2}, so its pairing with B vanishes by the support fact. As R → ∞ under the
  causal shadow cutoff, P g η (1 − c_R) → 0 in every Schwartz seminorm. So ⟨B, P g η⟩ = 0 for ĝ supported
  in (−1/2, 1/2). For compact time tests the same moment, times i, equals (∫g)⟨ψ, δ_V(A)Ω⟩: the
  implementation identity is an identity of commutators applied to Ω, so no claim QΩ = 0 is needed,
  and U(R)^{-1}Ω = Ω turns δ_V(A)Ω into d/dθ U(R_θ)AΩ. Continuity extends the equality to Schwartz g;
  ∫g = 1 gives ⟨ψ, δ_V(A)Ω⟩ = 0 for the three rotation generators.
- Applying this to rotated words, f(R) = ⟨ψ, U(R)AΩ⟩ has zero derivative along every one-parameter
  subgroup at every point of the connected group SO(3), so f is constant. Cyclicity of compact words
  (Wt:84-88) gives U(R)ψ = ψ on the band. Translations commute with H, so U(Ra)ψ = U(R)U(a)ψ = U(a)ψ; a
  rotation by π with Ra = −a gives U(2a)ψ = ψ, so the band has zero momentum. A boost with nonzero
  rapidity maps the joint spectral set {(E, 0): 0 < E ≤ 1} to a disjoint set, so ⟨ψ, U(Λ)ψ⟩ = 0 for boosts
  arbitrarily near the identity, and strong continuity gives ψ = 0. Energy zero means the vacuum
  (H ≥ |P| and Wt:234). So no spectrum in (0, a/16]: the gap is at least a/16. HOLD.
- Nontriviality. CH:158 defines traceTwo as the selected phase's correlation of the centered trace;
  TraceTest.shortDistance (CH:195) gives r^8 log^2(1/r) traceTwo → 3 dim g/π^4 > 0 (CH:194). So the
  centered trace creates nonvacuum states and the infimum is finite (PLAN:453). This uses none of T.

### 3.7 Converses, PLAN:66, 234. HOLD

CHECKED (this checker). If inf spec(H|Ω⊥) = m > 0, the spectral supports of the bra and ket states
avoid {0 < E < m}, and the vacuum components vanish. So F is carried by {q_0 ≥ m, r_0 ≥ m}, while
φ(q/b, r/b) is supported in |q_0|, |r_0| ≤ b. For b < m the supports are disjoint, so
B_M(b) = A_M(b) = v(b) = 0: I holds with b_0 < m. For D, V_d(a) ≤ (a/m)^d sup_{[m,1]} v → 0. Hence on the
witness, under N's statements, gap ⟺ I ∧ D.

### 3.8 Hidden premises looked for

CHECKED (this checker). The implication uses only:
- N's Wightman structure on the selected character: W0 spectrum and unique vacuum (Wt:226-234), W1
  temperedness and cyclicity (Wt:84-88), covariance, W3 locality (Wt:269);
- ContinuedStress.implements for every hierarchy field (VR:65-87);
- the joint tempered word bounds and tube bounds of PhaseSource (VR:92-136);
- the trace test (CH:177-197);
- the hypotheses I and D.

It does not use: an energy bound ‖P_b W P_b‖ ≤ C(1+b)^p; closability or affiliation with a local von
Neumann net; cyclicity of local algebras; a charge identity on the whole space beyond compact words;
energy bounds for products (these are Q, next-plan-2514-astra63.md:348-352); mass-shell regularity or
a regular spectral density; a phase other than the selected one. No hidden import of Q. Plan 2514's
chain needed Q at the frequency hole ("A growing spatial cutoff is legitimate by Q and locality",
plan-2514-repair-T-fable-check.md:218) and a compression hole for the curl between low states
(next-plan-2514-astra63.md:370). PLAN's chain gets the causal support of B from Wightman locality.
It replaces the compression estimates by the vacuum-side curl hole plus the support fact.

## 4. Estimates obtained on a matched witness, and X0

### 4.1 (5.1), PLAN:240-244. HOLD

CHECKED (this checker), given row 2519's two-point result (CITED: plan-2514-T-astra63-check.md:194-216;
FINISH:2627): positive rest-spin measures ρ_0, ρ_2, locally finite on (0, 1], and a null part of pp
form only. With k along axis 1: W_23 = 0, W_12 = ik j_2, W_13 = ik j_3. The boost gives
j_2, j_3 = (|k|/√s) T^r_12, T^r_13. The two symmetric off-diagonal tests have squared norms
1/2 + 1/2 = 1 against the rest weight s^2 dρ_2. So dν = |k|^4 s dρ_2 d^3k/(2E). The scalar and pp parts
are killed by the curl. w(b)^2 = o(b^8) and v = o(b^{-1}) follow from ρ_2((0, ε]) → 0.

### 4.2 (5.2) and the two-point form of D, PLAN:246-264. HOLD

CHECKED (this checker). For s ≤ b^2, ∫_{|k| ≤ b} |k|^4/(2|k|) d^3k = π b^6/3. For s ≤ b^2/4 the shell
b/4 ≤ |k| ≤ b/2 gives E ≤ b/√2 and at least c b^6 (Lean `shellConstants`). With
h(t) = t^4 ∫ s e^{-t√s} dρ_2 and e^{-√s/b} ≥ e^{-1} on s ≤ b^2: v(b)^2 ≤ C h(1/b). Shell j of h(1/b)
costs at most C e^{-2^{j-1}} 2^{4(j+1)} v(2^{j+1}b)^2. Z_X's exact constant is CITED from row 2514; only
its form s^{3/2}e^{-t√s} matters here. For the same d, D ⟺ liminf_a sup_{a≤b≤1} (a/b)^{2d} h(1/b) = 0,
using temperedness for u ≥ 1. A change of data path, no saving (PLAN:264).

### 4.3 (5.3) with (5.4), PLAN:266-318. HOLD

CHECKED (this checker).
- Step 1. sliceGrowth (VR:119) bounds the continued function by K gap^{-m} for all real points and
  gaps in (0, 1]. At heights 0, 1, ..., n−1 the bound is K. The boundary and tensor clauses (VR:129-136)
  identify the boundary value with the vacuum expectation. Holomorphy in the ordered tube makes the
  pairing with (compact-frequency test) × (inverse shift) independent of the height scale. The L^1
  norm of each inverse-transformed test, with its derivative factor, is at most C b ‖f‖_{C^s}: rescale
  to the fixed box; L^1 is dilation invariant. (5.4) holds.
- Step 2. B is Hermitian on the common domain (real even multiplier). m_j^2 = ⟨YΩ, B^{2j}YΩ⟩ ≤ m_0 m_{2j}.
  m_{2^l}^2 is a vacuum word of 2 + 2^{l+1} curls, so m_{2^l} ≤ C b^{1+2^l}. Iterating gives
  m_1 ≤ m_0^{1-θ} m_{2^l}^θ (exponents 1 − 2^{-k} + 2^{-k-1} = 1 − 2^{-k-1}). ‖XΩ‖, m_0 ≤ w(b). Cost
  C w^{2-θ} b^{1+θ}.
- Step 3. Collars of width 2^{-j}; Taylor at the edge (all derivatives of φ vanish on the box faces);
  ‖φ_jk‖_{H^5} ≤ C 2^{-(j+k)/2}‖φ‖_{C^5}. Fourier series on a larger cube with
  Σ_{Z^8}(1 + |n|^2)^{-5} < ∞ since 10 > 8 (Lean `fourierWeight`). Characters translate and collars
  dilate the inverse transforms, so their L^1 norms are unchanged; the supports stay inside
  |p_0| ≤ b, so the exterior norms still use exactly w(b). Sum C Σ 2^{-(j+k)/2}‖φ‖_{C^5}.
- Exponent: b^{-15} (b^5 v)^{2-θ} b^{1+θ} = b^{-4-4θ} v^{2-θ} (Lean `finiteWordExponents`,
  `finiteWordSamples`). (5.3) HOLDS for every M ≥ 5. (5.5) states the loss correctly.

### 4.4 X0 versus D (§5.9), PLAN:489-514. HOLD

CHECKED (this checker).
- X0 ⇒ D for every d. Z_X(u) = u^{-3}∫(u√s)^3 e^{-u√s} dρ_2 = O(u^{-3}) for u ≥ 1 (bounded z^3e^{-z} for
  bounded s; exponential damping against polynomial mass growth for large s).
  ∫_1^{√T} h dt/t = ∫ Z(u)(min(u, √T)^4 − 1)/4 du, and T^2 ≤ u^4 on [√T, T] (Lean `squareStep`), which
  gives the displayed split; the last term is at most 1/8 times a constant. e^{-4s}H(s) is
  nonincreasing, so H(s) ≤ e^4∫_{s-1}^s H. The discounted supremum is at most
  C_d e^{-2dx} + C_d∫_0^x e^{-2d(x−u)} H(u) du. Integrating in x and Tonelli give a vanishing average on
  [0, (1/2)log T_n] along X0's sequence; on [X_n/2, X_n] the average is at most twice that, so some
  x_n → ∞ has a vanishing supremum. The first comparison of (5.2) converts this to D. HOLD.
- Countertest. Density one with holes at −log√s ∈ [2^{j²}, 2^{j²} + j]. The holes have zero log density.
  Off the thickened holes, t^5 Z_X(t) ≥ (2/5)(32 − 1)e^{-2} > 0, so X0 fails. For −log a = 2^{j²} + j/2 and
  a ≤ b ≤ a e^{j/4}, all masses with a e^{-j/2} < √s ≤ b fall in the hole (Lean `omittedWindow`), so
  v(b)^2 ≤ C e^{-2j}. Beyond, the discount is at most e^{-dj/4} and v is bounded. D holds for every d.
  Scope: positive spectral data only; no three-point law or implementing charge (PLAN:512 says so).
- PLAN:514 (ARGUED): no strict weakening on Wilson vacua. Correct.

## 5. Controls (radiative stress, scalar improvement, hidden spectator, thin soft component)

CHECKED (this checker), each at its own scope. A control that meets only some premises has only
that scope.
- Radiative stress: free Maxwell, and weak 4D U(1) as its free limit. Scale invariant, so B_M and v
  are constants: I can hold, and D fails for every d. The implication draws no conclusion, as it
  should. PLAN's polarization example: two opposite waves along axis 3 with E along axis 1 have
  magnetic fields ±B along axis 2. The cross term of T_11 − T_22 = −E_1^2 + B_2^2 is −4E^aE^b ≠ 0 on a
  timelike two-photon state, so the timelike shear is nonzero. Maxwell meets every premise the
  implication uses except the trace test, which only excludes a vacuum-only space.
- Scalar improvement. δT_μν = (∂_μ∂_ν − g_μν□)φ changes j_i by ∂_i∂_0φ, a gradient, so the curl is zero.
  The curls are independent of improvements.
- Hidden spectator. The stress of one tensor factor commutes with the other factor's fields. So
  i[charge, B_2] = 0 differs from the orbital derivative, and ContinuedStress.implements fails for those
  fields. In N's setting the hierarchy fields generate the space cyclically (Wt:84-88) and implements
  covers all of them, so there is no room for a hidden sector. The proof uses implementation on all
  words exactly in §3.6 (rotation triviality on the band through cyclic compact words). A spectator is
  excluded by a premise, not by the bounds.
- Thin soft component, ρ_2 = e^{-1/s} ds near 0. D holds and there is no hole. Under all premises the
  implication would force a hole, so such a theory must fail I or a premise. No theory meeting all the
  premises with this measure is exhibited, so there is no contradiction.
- Gapped control: passes I and D (section 3.7). Coexistence mixture: two vacua, excluded by the unique
  vacuum. Thin slab and 5D: no continuous 4D Lorentz action, outside the premises.
- No control forces a false conclusion.

## 6. Allocation, rules and tests

### 6.1 Rules pinned (exact text and source)

- Rule 12 (FINISH:69, owner 2026-12-01). Used here: (e) "A numerical GUIDE row (criteria fixed before
  the runs) precedes every new proof attack on a hypothesis", refined by rule 13 (b) to a falsifier
  inside the row; (f) obstruction work about 20 percent unless it is the deliverable; (g) an
  obstruction acted on gets a check, and "until it passes, the route it bears on stays alive and keeps
  its share of runs, and no brief uses it to steer"; (h) a GUIDE states which way it bounds. Rule 12 (c)
  "xhigh, not max" and the provider routing in (d) are superseded for checks by the amended rule 14 (b)
  ("at top effort", "by a model other than its author") and by the owner's 2026-12-18 house rule
  (BRIEF-2524:58).
- Rule 13 (FINISH:70, owner 2026-12-02). "(a) the brief names one inequality, at a named coupling or
  scale, that the row tries to prove; (b) a cheap falsifier (exact small case or a GUIDE, criteria fixed
  in advance) runs first inside the row; (c) the brief states a kill rule, and two rounds of a line
  without a proved lemma at a named coupling in the band end that line; (d) no bridge, wrapper or
  reformulation row: a reduction is recorded as progress only if its new input is proved, or a check
  shows it strictly weaker than the old one". (g): K1 "the target inequality (or the method's own
  input) is false, shown by a counterexample to it"; K2 "a proof step is wrong and a corrected step
  might still work"; K3 "one proof style fails ... while the target stays open"; K4 "rule (c) ended the
  line". "A K2 or K3 kill, and a K4 end whose last failure was K2 or K3, makes the line eligible for one
  repair round, run by a different model from the author ... Only a K1 kill or a failed repair round
  closes a line."
- Rule 14 (FINISH:71, owner 2026-12-09, amended 2026-12-18 by row 2491). (a) "A test is any text used to
  reject, discard, kill or park work: the target contract and its does-not-count list, the milestones,
  the gates (G1'/G2/G3 and row 2340), rule 13 (d), kill verdicts K1-K4, exercise discard filters,
  consumer-scope findings and check verdicts used to stop a line." (b) "before a test rejects anything,
  its exact text and scope are pinned and it is checked once, by a model other than its author, at top
  effort, deriving its own verdict from the primary sources; it is stated in Lean where it can be."
  (c) registry. (d) a wrong test reopens everything it rejected, in registry order.
- r8:55 (inside the contract pinned by GOAL.md:24) still says that before an adverse use a verdict must
  be "checked and confirmed by at least two providers other than its author, each at that provider's
  highest effort". Whether row 2491 overrides this text (and r8:87) is OPEN on record (row 2499,
  FINISH:2607). It bears only on adverse uses, not on sending I, D or U.
- Row 2337 (FINISH:2426; gate texts at cmteq-owner-decisions-neon.md:66-69). G1' (line 66): "Name a
  concrete mechanism/source not already K3 on file ... and state in the brief which step should fail on
  Maxwell, weak 4D U(1), coexistence twins, and a hidden spectator — or, for an interface brief ..., name
  the exact format/handover gap it closes." G2 (line 67): reject current-model briefs targeting
  "(3.7)/L_low, (BI)/(BI-chi), H4/cylinder tail" or "inequalities sandwiched between trace bounds /
  stronger than target in a comparator". G3 (line 68): "No uncalibrated hardcoded physical side".
  Logistics (FINISH:2426): the lead checks each current-model proof brief mechanically "and dispatches
  at most one per wave when the other synthesizer proposes none; checks and new-model crux runs are
  exempt". These are Neon's recommendations applied by the lead under the owner's standing instruction;
  "Not checked by another model" (FINISH:2426). The registry (T-07, test-registry.md:27) records no
  rule 14 (b) check of the gates. So G2 "can defer a run but not reject one" (committee-Y/opus/
  index.md:46-50; row 2499).
- Neon's reversal trigger (cmteq-owner-decisions-neon.md:71): tighten to strict G1-G3 "if the next 2–3
  waves under G1'/G2/G3 yield zero checked Wilson estimates on the low block or crossover interface". The
  row 2337 logistics do not adopt it, it has had no rule 14 (b) check, and its scope is the low block and
  the crossover interface. It cannot park I, D or U.
- Row 2340 (FINISH:2431): committee phases pause until "new top model crux return; daily arXiv scan hit
  or new row naming a concrete G1'-passing mechanism; or owner target/gate change". Row 2345
  (FINISH:2436) amends rows 2337/2340 narrowly for one kernel-first seed campaign and keeps them
  "intact elsewhere"; it does not bear on this allocation.
- Row 2491 (FINISH:2599): one check by a non-author at top effort replaces the two-provider bar; no
  novelty or credit verdicts.
- Row 2499 (FINISH:2607): apply 13 (c) as written (no added "running family" clause). Open: whether
  row 2491 overrides the two-provider text in r8:55 and r8:87; gates G1', G2, G3 unchecked (defer, not
  reject).
- Rows 2515-2523 (FINISH:2623-2631). R: K4 after round two; the application was checked in row 2517
  §9.3 (registry line 52); "Flagged scope question, not decided here: (22) holds at every coupling ...
  the other reading leaves R live with two rounds used". T: the failed repair ends T in that
  allocation, and the K4 count also ends ordinary attempts (application checked in row 2523 §8 item 2;
  registry line 53); exhaustion triggers review. S: "under both readings on record ... further S work
  needs a new decision; which reading holds is still not settled" (FINISH:2629).
- Present owner instructions (BRIEF-2524): the owner's frame (2026-12-18, lines 1-9); "Check our question
  too" (2026-12-20, line 11: the target statement, interface lines and limits "are our best current
  guess"); "Yes, plan now" (2026-12-21, line 19); spare gpt-6.3-astra capacity until 2026-12-25 (line 29).
  House rules (lines 52-60): progress means a proved new input or a checked strict weakening; no base
  verification or replay until a path through the crux (owner 2026-12-19); no bare-coupling pushes
  (2026-12-05); run texts say what and why, not how (2026-11-18, 12-18, 12-20); one top-effort non-author
  check per result (2026-12-18); Lean rules, with decide +kernel allowed (row 2493); models: gpt-6.3-astra
  max on the Mac mini preferred, Claude Opus 5.5 and Fable 5.2 max, Neon and Carbon, not Grok; one Lean
  job and one heavy numerical job at a time on the Mini.

### 6.2 The three headers and the run texts

CHECKED (this checker).
- G3: I (PLAN:117), D (147) and U (171) leave the unit and all box sizes free. Pass.
- G1': I, D and U use the interface branch and name the handover: the nonlinear bound for a vacuum
  three-point distribution with both adjacent energies low (PLAN:115); a low spin-two signal with
  control of the preceding energies (145); the weight-two output of an invariant cluster (169). I and D
  list the controls Maxwell, weak 4D U(1), weak 5D SU(2), coexistence twins, hidden spectator and thin
  slab (137, 161); U names a gauge-noninvariant control (181). No K3 on these mechanisms is on file
  (section 6.4). Pass.
- G2: none of I, D, U is on the blocklist. "Stronger than target in a comparator" needs a comparator
  where the gap holds and the inequality fails; the converses (section 3.7) exclude that for I and D
  under N's statements. "Sandwiched between trace bounds" refers to the row 2335 heat-trace thresholds
  (next-plan-2514-astra63-check.md:205, item 1), not to these texts. Pass; and G2 could only defer.
- One per wave: PLAN starts each author after the previous author files (PLAN:85). This meets the row
  2337 cap. Checks are exempt. D and U do not depend on I's result, so they could also run at the same
  time as I. That would need the lead to rule that the cap does not apply to a single-author plan. It is
  not needed: each run takes about an hour and capacity lasts to 2026-12-25.
- The texts state the target and why, with process rules only (falsifier first with criterion and
  direction, controls, stop rules), and no prescribed method. They forbid base verification. Text I
  matches the consumer exactly: B_M, real symmetric rotation-invariant tests, box, caps,
  λ > 2(5+M), zero at v = 0, any positive power gain allowed. Text D matches D and requires the exponent
  to be fixed before the sequence. Texts C and P carry the rule 14 and rule 13 (g) duties.

### 6.3 Models and checks

CHECKED (this checker). Authors I, D, U: gpt-6.3-astra max on the Mac mini, the owner's preference.
Checks: 1c Claude Fable 5.2, 2c Claude Opus 5.5, 3c Claude Fable 5.2, all at max, none the author. This
meets rule 14 (b) as amended and the owner's 2026-12-18 house rule. Repair P goes to the Claude model
that did not diagnose, a different model from the Astra author (rule 13 (g)); its check 4c is
gpt-6.3-astra. A new proof supplied by a checker needs its own check (PLAN:211). HOLD.

### 6.4 Overlap with earlier attempts, and counts

CHECKED (this checker).
- R (plan 2514 line R; ended by K4, rows 2516-2517) is a sign bound on crossed orientations K + cZ_D in
  logarithmic mean. I bounds a vacuum curl triple. Different functions and inequality. No carry-forward.
- T (ended by the failed repair and K4, rows 2518, 2522, 2523) concerns the scalar trace channel (Z_D,
  inverse moments of σ_D, trace triples). D concerns spin two only; the curl kills the scalar channel.
  No carry-forward. PLAN:92 "omits the scalar channel altogether" is correct.
- X0 and Q were never dispatched lines (X0 followed from R and T under V; Q was an extra hypothesis). D is
  weaker than X0 at the two-point level (section 4.4). No rounds to carry.
- BLD §3 (row 2453): Proposition 3 and Theorem 4 (BLD:353-409) are a Euclidean rotation Ward identity
  with a nonlinear three-point bound (16) iterated toward a gap; BLD itself notes the circular signed
  form (19). PLAN:93 describes this correctly. No FINISH row attacked BLD's (16) as a line. Method
  resemblance only; no counted rounds.
- Other FINISH hits: rows 2210 (a methods survey listing "Ward identities with the commutator" as usable
  with an added hypothesis) and 2251 (lattice Ward identities and the lattice stress norm) concern
  different objects. Searches for "ordered triple", "rotation Ward", "curl spectral" and "double cone"
  found nothing. "Three-point" hits are rows 985 (lattice monotonicity), 2518 and 2523 (scalar trace
  triples).
- The outside thread's detect.md method (rotation envelope, frequency hole) entered plan 2514's (9)
  (row 2515 check §7). PLAN 2524 does not use it. Its last step resembles that frequency hole but
  replaces Q by the support fact. Outside work carries no lane count.
- Counts (PLAN:214): §5 is round one of I and the I dispatch round two; D is round one. This is the
  convention that rows 2515 and 2517 applied to R. A continuum result is never "a lemma at a named
  coupling in the band" (rows 2499, 2515, 2517 read it so). So unless the I dispatch proves or refutes
  I, line I ends by K4 after it. An OPEN result with no failed step earns no repair. This check confirms
  the text and scope of that counting convention. The K4 application itself, after the I return, is a
  test under rule 14 (a) and needs its pinned application and its check first (PLAN:211); check 1c can
  carry it. Which bar applies to that check (one check under rule 14 (b), or two providers under r8:55)
  is the open row 2499 question.
- Rule 13 (a) fit (ARGUED). I names one inequality on a named range of physical scales on a named
  witness. D is a liminf, like the dispatched T. U is an identification equality at every order, like
  S+. All three follow the precedent of rows 2498 and 2514.

### 6.5 U and the S count

CHECKED (this checker).
- U's object is F_a(s, y) of SPLUS:635-648 (sum over all partitions of translated renormalized marked
  blocks). U's limit is S+'s own first open obligation (SPLUS:877-883, order three) taken at every
  order n.
- U is not an attempt on (14)/(21). The S+ check shows the two are logically independent: "(21) does not
  imply L_{2,3}=0 ... L_{2,3}=0 does not imply (21)" (plan-2514-S-plus-astra63-check.md:440, §8.3). The
  S comparison (14)/(21) was itself proved and checked HOLD (same file:637).
- Readings on record. (A): rule 13 governs crux rows that name one inequality, so 13 (c) does not end the
  S line, and any S work after S+ "needs a new decision" (row 2515 corrected sentence,
  next-plan-2514-astra63-check.md:215). (B): the S comparison is a crux line and S+ was its last
  ordinary round; a use of 13 (c) to stop it needs its 14 (b) check first (same sentence; S+ check §9,
  lines 461-471: "I make no such use here"). No such check exists, and FINISH:2628-2629 and BRIEF-2524:26
  say the reading is not settled. So there is no binding contrary application in the sense of PLAN:215.
- Under (A), PLAN, once cleared by this check, is the new decision. Under (B), U names a different
  statement on a new target beyond the proved comparison, so it is not the same line's third round.
  Either way U is safe to send.
- Precision on U's start. The S+ author claims L_{2,0} = L_{2,1} = 0 and L_{2,2} = 0 (SPLUS:731-798). Its
  check leaves both OPEN at depth C (plan-2514-S-plus-astra63-check.md:401-402), and the order-three
  limit's existence rests on them (SPLUS:883). Text U already says "Establish existence where used",
  "include any earlier subtractions that actually survive" (PLAN:177) and "Derive any needed unconfirmed
  statements independently in this proof" (PLAN:179). Its phrase "Start at the first unresolved order"
  can be read as order three. Optional clarification in section 8.5 (b); not dispatch-changing.

### 6.6 Owner frame, question audit, finish line

CHECKED (this checker). PLAN:6 and 221 (no owner action) are right: nothing needs money, accounts or
posts. PLAN:8 keeps the Jaffe-Witten problem and treats identification as part of it; this matches r8
§0.1 and GOAL.md:24. PLAN:23-27's finish line matches r8:61-116: (E) the Wightman axioms with a unique
vacuum; (F) joint identification with allowed mixing (F2); (S) every finite order with the stress and
the OPE; (G) 0 < m < ∞; (L) one phase; and the fixed-order case goes to the owner under r8:88. The group
class is Neon's row 2371 Q2 (a) recommendation, not an owner decision (row 2371 correction,
FINISH:2463); PLAN calls it "the working convention". HOLD.

### 6.7 Background claims

- PLAN:21, pointer. GOAL.md:24 says the current target contract is "section 0 of
  library/cmtev-contract-r8.md (SHA-256 4a527a76...)". Section 0 is r8:32-231; its Done clause is
  r8:61-116. The pinned digest is the digest of the whole file (my shasum: 4a527a761560b4b5...81357f11,
  equal); no line range has it. PLAN's "GOAL.md:22–24 selects library/cmtev-contract-r8.md:63–115, whose
  digest matches the pin" is therefore wrong as written. No decision depends on it. Repair 8.5 (a).
- PLAN:21, the rest. assembly-status.md:1 says "this file is history for status": holds. FINISH:73
  still opens with 0.8160, and row 2496 (FINISH:2604) records the bare strong endpoint 0.8165 for even
  periods ≥ 10^9 given the walk inputs: holds. PLAN's "Neither a running-family entrance nor a new
  endpoint follows" is ambiguous next to row 2496's "the bare strong endpoint is 0.8165 for even periods
  >= 10^9"; read as "no endpoint for the running family" it holds. r1:89-96 not read. Repair 8.5 (d).
- PLAN:92 citations: CHECKED at the cited lines (2515 check §6, §11; repair-T check §3, §7, §8, §10; T
  check N1; R check §7, §9.3, RESULT). The clause "The correction at the author's line 505 stands" is not
  verified.
- PLAN:94 citations: spot-checked (plan-A check 235-251: an open frequency ceiling; plan-B check 756: B
  OPEN; F-reopened check 444; methods check 474; FINISH:2595, 2607). FINISH:2605 and the outside gap.md
  not read. ARGUED allocation, not load-bearing.
- Record issue outside PLAN: test-registry.md:27 (T-07) calls G3 "a mechanism/consumer gate" and
  attributes the gates to an "Owner via gemini-4-neon-xhigh decision". The pinned text defines G3 as "No
  uncalibrated hardcoded physical side" (cmteq-owner-decisions-neon.md:68), and by the row 2371
  correction a Neon answer is a recommendation applied by the lead, not an owner decision. PLAN uses the
  pinned meaning. A G3 application taken from the registry wording would be a wrong test under 14 (d).
  Registry edits are the lead's.

## 7. Register

Premises: N = the November statements, used as hypotheses (PLAN:19, 238); V2 = row 2519's two-point
result; I, D = PLAN:61-62. "none found" = I found no unsupported line.

| ID | PLAN lines | Claim | Premises | Verdict | Reason (section) | First unsupported line / note |
|---|---|---|---|---|---|---|
| 1 | 6, 221 | No owner action needed | BRIEF-2524 | HOLD | 6.6 | none found |
| 2 | 8 | Question audit: keep JW; identification essential | r8 §0 | HOLD (ARGUED) | 6.6 | none found |
| 3 | 11, 13 | Decision; dispatch 0, then I, D, U with C; P reserved | rules | HOLD | 6 | none found |
| 4 | 19 | N's statements as hypotheses; no replay | owner 12-19 | HOLD | 6.1 | JW pp. 5-6 not re-read |
| 5 | 21 | "GOAL.md:22–24 selects r8:63–115, whose digest matches the pin" | GOAL, r8 | FAIL (citation) | 6.7 | GOAL.md:24 selects section 0 (r8:32-231); the pin is the whole-file digest. No decision depends on it. Repair 8.5 (a) |
| 6 | 21 | Rest of the background pointers | FINISH, assembly-status | HOLD | 6.7 | "nor a new endpoint follows" ambiguous next to FINISH:2604 (repair 8.5 (d)); r1:89-96 not read |
| 7 | 23-27 | Finish line | r8:61-116, 88 | HOLD | 6.6 | none found |
| 8 | 31-39 | Witness, j, W, ν, w, v; v constant if scale invariant | N | HOLD | 2 | none found |
| 9 | 41-57 | Ordered F, cone supports, A_M, B_M, L_* | N | HOLD | 2 | none found |
| 10 | 59-62 | I and D as stated | — | HOLD (well posed, unit independent) | 2, 3 | none found |
| 11 | 64 | Reading of I, D; trace alone cannot give D | — | HOLD | 5 | none found |
| 12 | 66 | I + D ⇒ gap ≥ a/16; gap ⇒ I, D; no Q-type premise | N | HOLD | 3 | none found |
| 13 | 71-87 | Order, models, capacity, overlap rules | 13 (g), 14 (b), 2491, owner | HOLD | 6.2-6.3 | none found |
| 14 | 91 | I before D; each necessary | 3.7 | HOLD (ARGUED; necessity PROVED) | 6.4 | none found |
| 15 | 92 | Comparison with the 2514 returns and checks | record | HOLD | 6.7 | "author's line 505" not verified |
| 16 | 93 | BLD:353-409 rotation bound and its telescoping | BLD | HOLD | 6.4 | none found |
| 17 | 93 | BLD:654-683, 754, 34572-34688 | BLD | OPEN | not read | not load-bearing |
| 18 | 94 | Regulator and pressure background | record | HOLD (ARGUED; spot-checked) | 6.7 | FINISH:2605 and the outside gap.md not read |
| 19 | 95 | Why U | SPLUS, check 2521 | HOLD | 6.5 | none found |
| 20 | 99, 104-110 | Send rule; text 0 | — | HOLD | 0 | none found |
| 21 | 114-140 | Text I dispatchable | consumer | HOLD | 6.2 | none found |
| 22 | 144-164 | Text D dispatchable | — | HOLD | 6.2 | none found |
| 23 | 168-182 | Text U dispatchable | SPLUS | HOLD | 6.5 | optional clarification 8.5 (b) |
| 24 | 186-204 | Texts C and P | rules | HOLD | 6.2 | none found |
| 25 | 208 | Operative sources; one-check rule and row 2491 supersede older counts and efforts | record | OPEN in part | 6.1 | HOLD for rule 14 (b) and efforts; override of r8:55, r8:87 unsettled (row 2499). Bears only on adverse uses. Repair 8.5 (c) |
| 26 | 210 | Rule 1: gates as screens; better question allowed; trigger cannot reject | 2337, owner 12-20 | HOLD | 6.1-6.2 | none found |
| 27 | 211 | Rule 2: one check; new proofs and adverse uses need checks | 14 (b), 2491 | HOLD | 6.1 | none found |
| 28 | 212 | Rule 3: progress and strict relaxation | 13 (d), r8:50 | HOLD | 8.2 | none found |
| 29 | 213 | Rule 4: branches; same-witness intersection; no base work | owner 12-19 | HOLD | 6 | none found |
| 30 | 214 | Rule 5: K labels; K4 verbatim; counts | 13 (c), (g) | HOLD | 6.4 | none found; the later K4 use needs its own check |
| 31 | 215 | Rule 6: old counts; U a new decision | rows 2515-2523 | HOLD | 6.5 | none found; no binding contrary application |
| 32 | 216 | Rule 7: one repair | 13 (g) | HOLD | 6.3 | none found |
| 33 | 217 | Rule 8: review triggers | row 2340 | HOLD | 6.1 | none found |
| 34 | 226-232 | §5 framing; falsifier criteria | — | HOLD | 5 | none found |
| 35 | 234 | Gap ⇒ A_M = v = 0 below m; constant density fails D; homogeneous triple; Maxwell shear; improvement; factor stress | N | HOLD | 3.7, 5 | none found |
| 36 | 236 | ARGUED controls; thin measure passes D | — | HOLD | 5 | none found |
| 37 | 238 | CITED premises; products; continuity of word vectors | N | HOLD | 3.8 | none found |
| 38 | 240-244 | (5.1) | V2 | HOLD | 4.1 | none found |
| 39 | 248-264 | (5.2); D ⟺ two-point form | (5.1) | HOLD | 4.2 | none found |
| 40 | 266-312 | (5.3) with (5.4) | N | HOLD | 4.3 | none found |
| 41 | 314-318 | What failed; (5.5) | — | HOLD | 4.3 | none found |
| 42 | 322-338 | (5.6); orderings; bra cutoff | N | HOLD | 3.1 | none found |
| 43 | 343-373 | (5.7) | (5.6) | HOLD | 3.2 | none found |
| 44 | 375 | Failure test | — | HOLD | 3.2 | none found |
| 45 | 379-395 | (5.8), (5.9); hazard | power estimate | HOLD | 3.3 | none found |
| 46 | 400-435 | Support fact | — | HOLD | 3.6 | none found (Kuckert and BLD:4522-4639 are method citations only) |
| 47 | 437-451 | Band empty; gap ≥ a/16 | N | HOLD | 3.6 | none found |
| 48 | 453 | Trace excludes a vacuum-only space | CH:177-197 | HOLD | 3.6 | none found |
| 49 | 458-487 | (5.12), (5.13) | I | HOLD | 3.4 | none found |
| 50 | 491-506 | X0 ⇒ D for every d | (5.2) | HOLD | 4.4 | none found |
| 51 | 508-512 | Countertest | positive spectral data | HOLD | 4.4 | scope: not a theory |
| 52 | 514, 540 | No strict weakening on the Wilson class | — | HOLD | 8.2 | none found |
| 53 | 519-534 | B_M suffices | (5.6), covariance | HOLD | 3.5 | none found |
| 54 | 536-538 | Real part zero; no positivity bound on Im | — | HOLD | 3.5 | none found |
| 55 | 545-567 | Lean record | — | HOLD | 0 | record gap: check1-4.source absent from the folder |
| 56 | 569, 571 | Disposition; RESULT line | all | HOLD | 1 | none found |
| 57 | 61, 569 | I on the selected matched vacuum | — | OPEN | first unproved premise | the same-radius gain (PLAN:569) |
| 58 | 62 | D on the same vacuum | — | OPEN | unproved | — |
| 59 | 173-177 | U's limit at every order (orders 0-2 unconfirmed) | SPLUS | OPEN | unproved | SPLUS:877-883 |

Count: 59 rows. HOLD 53. FAIL 1 (row 5). OPEN 5 (rows 17, 25, 57, 58, 59).

Incorrect proof versus false conclusion. I found no incorrect proof and no false conclusion in PLAN's
mathematics or allocation. Row 5 is an incorrect citation in a background paragraph; nothing rests on
it. OPEN rows 57-59 are the open targets, with no failed step. Row 17 is unread background. Row 25 is a
rule scope that the record leaves unsettled.

## 8. Answers to the brief

### 8.1 Which result proves a new input

None, in the sense of rule 13 (d). The implication replaces the open input of plan 2514's chain (X0 with
Q, or R and T with Q, under V) by I ∧ D, which is not proved. The statements proved on any matched
witness, (5.1) (given V2), (5.2), (5.3) with (5.4) and (5.7), hold at their scope. They are tools for I;
none of them implies I. The implication itself is a checked conditional theorem.

### 8.2 Strict weakening

Not demonstrated on the intended class. Under N's statements I ∧ D ⟺ gap (section 3.7), so I ∧ D
cannot be strictly weaker than the gap. Against the old open input O = (X0 ∧ Q) under V: O ⇒ gap ⇒ I ∧ D
(the old chain, checked in rows 2515 and 2523), and I ∧ D ⇒ gap ⇒ X0. But a gap does not give Q, and no
case of the class with I ∧ D true and Q false is exhibited. So the converse failure is not shown
(r8:50, "Strictly weaker"). D versus X0: X0 ⇒ D is proved; D without X0 is shown only on positive
spectral data, not on the Wilson class. PLAN claims no strict weakening (PLAN:212, 514, 540, 571). I
agree.

### 8.3 Joint consumer and stand-alone value (PLAN:75)

- Joint consumer: HOLDS (§§5.4-5.8, 5.10 and 5.7 of PLAN).
- I alone: a necessary condition for the gap (a refutation on the witness refutes the gap there, under
  N), and a quantitative consumer: with I, one sufficiently small V_d(a) at low a forces a gap of at least
  a/16.
- D alone: a necessary condition. With Q in place of I it would also give a gap. CITED:
  plan-2514-repair-T-fable-check.md:218-225 (checked there as HOLD conditional on Q and V: a gapless
  theory has, for every A, some B in [A, 1] with (A/B)^{2(d_Q−5)} h(1/B) bounded below). Taking
  d_Q ≥ d + 5 contradicts D in its two-point form (ARGUED combination). This is not part of PLAN's proofs.
- U: independent of I, D and the implication.

### 8.4 First unsupported step, and what is safe to send

- In PLAN's mathematics: none found.
- First unproved premise: I on one selected matched vacuum, that is a uniform gain over v^2 for the
  imaginary projected triple at the same exterior radius, through arbitrarily small nonzero signals
  (PLAN:569). Then D on the same vacuum, with the allowed choices intersecting (PLAN:213). For U: the
  order-three coefficient, and an independent proof of orders 0-2 where the argument uses them.
- Safe to send now, as written, in PLAN's order, each followed by its one check:
  1. I (gpt-6.3-astra max, Mac mini), then 1c (Claude Fable 5.2 max);
  2. D (gpt-6.3-astra max), then 2c (Claude Opus 5.5 max);
  3. U (gpt-6.3-astra max), then 3c (Claude Fable 5.2 max);
  4. P only for a checked K2 or K3 with a surviving bound.
- If the implication had failed: I and D would each still be safe as stand-alone necessary conditions
  (the converses do not use §5.7), D would keep the Q-route consumer, and U would be unaffected. It did
  not fail.
- Not safe: using (5.3), (5.7) or the implication as a Wilson estimate; any K4 use without its rule 14 (b)
  check; base verification (owner 2026-12-19).

### 8.5 Corrections

Dispatch-changing errors: none found.

Wording repairs that do not change dispatch (exact text, for the lead to use if wanted):

(a) PLAN:21. Replace "`GOAL.md:22–24` selects `library/cmtev-contract-r8.md:63–115`, whose digest
matches the pin," by: "`GOAL.md:24` selects section 0 of `library/cmtev-contract-r8.md` (lines 32–231;
its Done clause is lines 61–116); the pinned SHA-256 is that of the whole file and matches,"

(b) Text U (PLAN:173 and U.txt). After "The first author-open case is order three." add: "The S+ author's
claims at orders zero to two (SPLUS:731–798) are unconfirmed by its check
(plan-2514-S-plus-astra63-check.md:401–402); prove any of them that your argument uses."

(c) PLAN:208. Replace "The current one-check instruction and row 2491 supersede older counts and effort
levels." by: "The current one-check instruction and row 2491 supersede the two-provider bar of rule 14 (b)
and older effort levels; whether they also override the two-provider text in r8:55 and r8:87 is open
(row 2499) and matters only for an adverse use."

(d) PLAN:21. Replace "Neither a running-family entrance nor a new endpoint follows." by: "Row 2496 moves
the bare endpoint only for even periods of at least 10^9; it gives no running-family entrance and no
endpoint for the running family."

Record correction outside PLAN (the lead's): test-registry.md:27 should describe G3 as "No uncalibrated
hardcoded physical side" and the gates as Neon's recommendations applied by the lead (rows 2337, 2371).

### 8.6 Expected difficulty (ARGUED; no effect on the verdict)

I and D are jointly of gap strength. I alone is open even for general Wightman theories: the available
finite-word bound (5.3) loses b^{-4-4θ} v^{-θ}, and the needed gain must come from the dynamics. D says
that pure Yang-Mills has no persistent spin-two radiation at sparse low scales. It holds in every gapped
theory and fails in the free radiative controls, so a proof will need long-distance input specific to
the dynamics.

## 9. My Lean record

- File: ~/ym4d-runs/check-2525/Check2525.lean on the Mac mini, with the snapshot run2.source, the
  preflight run2.pre and the log run2.log. Local copies in ~/ym4d-lead/check-2525/work/ (Check2525.lean,
  run1.pre, run1.log, run2.pre, run2.log, run-check.zsh). SHA-256 of the file and of run2.source:
  6fa842b8f2ee08ffb6fcb81ea52b57fdae715eb65e919d018595d1f01f118fed. I used the folder named in the
  logistics footer, not the SSD folder named in the process appendix.
- Command: ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 nice ~/.elan/bin/lean -j1 -M 4000 Check2525.lean. It
  started only after the preflight: no other Lean or Lake process, memory free 80 percent
  (memory_pressure), Lean 4.36.0 at commit 611c117b. Exit 0. No sorry and no native_decide. Closed facts
  use decide +kernel (allowed by the house rules, row 2493), linear facts use omega, and one theorem is a
  direct proof term (Nat.mul_le_mul).
- Run 1 (23 theorems) passed with one unused-variable linter warning. Run 2 (final, 24 theorems, adds
  `improperControl`) passed with no warnings.
- What the kernel checked: the determinants and 2-form actions of the signed permutations, all six
  orderings, and an improper control (a different data path from Window.lean, which encodes blade
  digits and checks no determinants); the support-fact margins and geometry; the nested-interval step
  (three evaluations of a degree-two identity, with the written interpolation step, plus a linear
  sign); the iteration and exponent bookkeeping; the (5.2) shell constants; the Fourier weight
  exponent; the X0 square step; the countertest window. It checked no analysis, distribution theory or
  representation theory.
- Verbatim #print axioms output (run2.log):

```text
'Check2525.signedPermsProper' does not depend on any axioms
'Check2525.curlImages' does not depend on any axioms
'Check2525.adjointSign' does not depend on any axioms
'Check2525.allOrderings' does not depend on any axioms
'Check2525.improperControl' does not depend on any axioms
'Check2525.smoothingMargins' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2525.tipsInZeroRegion' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2525.segmentInside' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2525.observationStrip' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2525.gevreyExponent' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2525.halfIntervalFactor' does not depend on any axioms
'Check2525.nestedStepPoints' does not depend on any axioms
'Check2525.nestedStepSign' depends on axioms: [propext, Quot.sound]
'Check2525.powerIteration' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2525.logRadiusBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2525.logExponent' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2525.derivativeCounts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2525.finiteWordExponents' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2525.finiteWordSamples' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2525.normalizations' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2525.shellConstants' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2525.fourierWeight' does not depend on any axioms
'Check2525.squareStep' does not depend on any axioms
'Check2525.omittedWindow' depends on axioms: [propext, Classical.choice, Quot.sound]
exit=0
```

No Python numerics were run. No repository was edited. Nothing was committed, pushed or posted.

RESULT: Check 2525 (Claude Opus 5.5, not the author) of PLAN, row 2524: 59 register rows, HOLD 53,
FAIL 1, OPEN 5. PROVED in PLAN and CHECKED here by my own derivations from N's statements, with my own
Lean 4.36.0 file (24 theorems, exit 0, standard axioms or none): the implication from projected
logarithmic I plus D on one selected vacuum to a full gap of at least a/16, with no Q-type premise (Ward
identity (5.6), clearance bound (5.7), both iterations, the reduction to B_M, the support fact and the
full-space step); both converses, so I ∧ D is equivalent to the gap under N and is no crux advance under
rule 13 (d); the witness estimates (5.1), (5.2), (5.3) with (5.4); X0 ⇒ D, and the countertest on
positive spectral data. FAILED: one background citation (PLAN:21: GOAL.md selects section 0 of r8 and
the pin is the whole-file digest; no decision depends on it); no failed inference and no false
conclusion in the mathematics or the allocation; no new proved input and no strict weakening on the
Wilson class. Safe to send unchanged: I, D, U, each with its one check, and P only if earned; no
dispatch-changing correction; four optional wording repairs. First unproved step: I on one selected
matched vacuum (the same-radius gain for the imaginary projected triple), then D on the same vacuum;
U's order-three coefficient is independent of both.
