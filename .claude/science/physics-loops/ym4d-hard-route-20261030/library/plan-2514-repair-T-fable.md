# Repair 2522: the T line of plan 2514 (order 4, the one earned repair)

Author: Claude Fable 5.2 (repair worker, laptop session, 2026-12-20). Not checked by anyone yet. Check 4c follows.
Labels: PROVED (complete written proof here), CHECKED (by whom), ARGUED, GUESSED, CITED (file and line, or paper; "from memory" means I did not open the source in this session).

This file is written in the order of the work. Section 0 was written first, before I read any background file other than the brief.

## First lines (written last, placed first because the brief asks for these points in the first lines)

- **Needs from the owner:** none. No route below needs money, an account or a post.
- **Result:** no repair. T stays OPEN. It is not proved and it is not refuted. Under PLAN rule 6 this ends the T line in this allocation. The details are in section 6.
- **What is wrong with our question.** (1) T asks about the spin-0 part of the stress two-point function. That part changes when the stress is changed by an improvement term. The consumer X0 (the spin-two part) does not change (Lemma I, section 4.2, PROVED). (2) One fact about the long-distance theory decides T: whether N's stress carries an improvement term there (section 4.3, ARGUED with sources). I found no input among those N supplies that decides this fact. Each one that I tested also holds in a control where the term is present (section 5; the free scalar control is PROVED, the Goldstone control is ARGUED with a source). (3) So the repair condition of FINDING, an input that is false in both controls, asks for a new statement about the long-distance phase. That is the whole line. It is not the repair of a style.
- **The question I would ask instead.** Ask X0 directly, with its calibration: "the long-distance stress two-point function of the selected vacuum has zero spin-two weight". If the long-distance stress two-point function has the conformal form with constant C_T, after an improvement where one is needed, then M_T(Z_X) tends to 3 C_T/(160 pi). For SU(2) t^5 Z_X tends to 9/(40 pi^5) at short distance (section 4.3). Before any estimate, ask for the discriminating input: one proved property of the SU(2) Wilson measure that is false in a Goldstone twin, in the Coulomb twin and in a conformal-window twin.
- **Why.** X0 is what the consumer uses. It does not depend on the improvement term. It has no cheap pass and no cheap failure: T passes for Maxwell, T fails for an unimproved massless scalar, and R passes for that scalar with c = 0 (section 3.2). The limits of this advice: X0 has gap strength under V and Q (row 2515 check, item 4), and I found no discriminating input for X0 either.
- **Did our question still earn its place?** Yes, for one purpose. The T line needed a clean end, so I carried out the repair attempt as P specifies (sections 2, 3, 5, 6). The work on the better question is section 4.

## 0. The expert's prompt (written before reading the background)

Person: Zohar Komargodski, who proved the a-theorem with Schwimmer and, with Dymarsky, Schwimmer and Theisen, sorted out what the trace two-point function does and does not control in four dimensions. For the rigorous side the same prompt would borrow Juerg Froehlich's toolbox (reflection positivity, infrared bounds).

The prompt, as I think Komargodski would write it (pronouns in the two lines above were edited later; the content of this section is unchanged):

> Your integral is not a new object. The quantity "integral of t^4 Z(t) from 1 to T" is the two-point sum rule for the box-R trace anomaly, cut off in the infrared (Anselmi's Delta a'; the spin-0 stress spectral function of Cappelli, Friedan and Latorre; in two dimensions it is Zamolodchikov's Delta c). T says that the dimensionless spin-0 stress spectral density has zero logarithmic mean at zero mass.
> What wins is a classification by operator content, not one more estimate. Know three facts first. (1) In d = 2 the claim is a theorem: conservation leaves one spectral function, and its total mass is c_UV. (2) In d = 4 the claim is not protected. The coefficient a' multiplies a local R^2 term, spin 0 decouples from spin 2, and Delta a' diverges like a logarithm exactly when the long-distance trace is box O for a scalar O of dimension two. Two models have such an O: the free massless scalar with the non-improved stress, and Goldstone pions (trace = -(d pi)^2, so <pi pi|trace|0> = s). (3) Every protected tool (on-shell dilaton scattering and the a-theorem, entanglement monotones, null-energy bounds) is blind to box O by construction.
> So: (i) write T as the response it is (minus the vacuum energy per volume, at second order, in a static potential with constant Laplacian, which is the induced R^2 coefficient) and check the constants in a kernel; (ii) fix the falsifier before any proof: a proposed input counts only if it is false for the non-improved scalar and for pions; (iii) look for the one thing pure Yang-Mills has and those two models lack, and test whether it forbids O; (iv) if the only such thing is a gap in the 0++ channel, say so, end the line, and tell the consumer what the protected four-point replacement can and cannot exclude.
> Runners-up and why they lose. Two-point positivity with ultraviolet normalization (ours): dies on the non-improved scalar. Three-point Ward and OPE signs (ours): at the needed precision they are functionals of the same two-point data. The a-theorem, entanglement monotones, collider bounds: protected, hence blind to box O. Reflection-positivity infrared bounds (Gaussian domination on plaquette shifts): they bound the plaquette field at the contact scale a^-4, not a k^4 log k tail of a dimension-4 operator. Khuri-type superconvergence for induced gravity: it uses ultraviolet input only. Lattice numerics or a loop-equation bootstrap: data at finite distance cannot bound a tail at zero mass.
> Demands: keep the liminf and the logarithm exactly as posed; one named object for the missing input, not a reformulation; exact numbers go to the kernel; do not call T progress toward the gap unless the input you add would also survive the spin-2 channel.

What this prompt changes relative to the brief: it treats T as a question about the operator content of the long-distance limit, and it says in advance which classes of argument cannot work. The sections below test that view against the record, then carry out (i) to (iv).


## 1. The check of the question, in full

Sources named below. PLAN = LANE/library/next-plan-2514-astra63.md. PLAN check = LANE/library/next-plan-2514-astra63-check.md (row 2515). T return = LANE/library/plan-2514-T-astra63.md (row 2518, gpt-6.3-astra). FINDING = the row 2519 check by Claude Opus 5.5, sections 6 to 11, as printed in the brief. N = the November release as copied read-only to ~/ym4d-lead/repair-2522/work/N/. Papers were read only through the stored crawl files in ~/ym4d-lead/repair-2522/work/sources1-data/ (copies of the row 2518 run's source files). I fetched nothing from the web.

Notation (PLAN:30-37). J is the Euclidean stress, D its centered trace, X = J_11 - J_22, Y_i = J_ii - J_44, time axis 4. Z_AB(t) is the rest projection, M_T(Z) = (1/log T) ∫_1^T t^4 Z dt, Z_D = Z_DD, Z_X = Z_XX, K = Z_{Y1 Y2}. T: liminf M_T(Z_D) = 0. R: one finite c ≥ 0 with liminf M_T(K + c Z_D) ≥ 0 (PLAN:112-114). X0: liminf M_T(Z_X) = 0 (PLAN check:34).

**1.1 What the record already has (CITED).** R and T give X0 (PLAN:49). Under V and Q, X0 gives the gap, and the gap gives R and T (PLAN check:36-39). "Given T, R is equivalent to the gap; given R, T is equivalent to the gap" (PLAN check:39). Free Maxwell satisfies T and fails R. The canonical massless scalar satisfies R "with large c" and fails T (PLAN check:40). FINDING section 8 adds massless QCD as an ARGUED control with no source checked, and says that its stress allows no improvement term at leading chiral order.

**1.2 What I add to that picture.**

1. (PROVED, Lemma I, section 4.2.) The pair (R, T) is one member of a family. For each local scalar field O the improved stress J + (∂∂ - δ□)O gives its own pair (R_O, T_O), and every pair of the family implies the same X0. X0 itself does not depend on O. So the split of X0 into a "trace half" and a "mixed half" is a choice of coordinate. N's trace D is the choice O = 0.
2. (PROVED on the free family, section 3.2; ARGUED for the Goldstone control.) The controls move between the halves when O changes. For the canonical massless scalar, T is false and R is true already with c = 0. For the improved scalar, T is true and R is false for every c. X0 is false for both, with the same number 1/(160 pi^5).
3. (ARGUED, section 4.3.) What the T half measures is the improvement term of N's stress in the long-distance limit. T holds when that term is absent. It is absent in a gapped phase, in a Maxwell phase and at an interacting fixed point without a scalar of dimension two. It is present when the long-distance theory has free massless scalars with a non-conformal coupling. Goldstone bosons are the case where the term cannot run away.
4. (Result of sections 3 and 5.) Every input of N that I tested is also true in a control where the term is present. If the Goldstone control is right (ARGUED), a proof of T must add a statement about the long-distance phase.
5. (CITED.) The record already has both controls in qualitative form: the canonical scalar (PLAN check:40) and the Goldstone control (row 2519 check, section 8). The T return's expert prompt names the same person as my Section 0 (T return L1). When I wrote Section 0 I had read the brief, which prints FINDING with its Goldstone control. I had not read the T return itself or the other checks. So Section 0 is not an outside view of the record. What this file adds is the exact family, Lemma I, the source for the Goldstone control and the calibration.

**1.3 The judgment.** The question is not badly written. Its quantifiers are right: the liminf and the logarithmic mean are needed (section 4.3 (c) gives a case where T holds and the fourth moment diverges). The question is aimed at a step that cannot be closed by a changed style, and whose content is the least invariant part of the consumer. The one earned repair was the right way to find that out. I would not spend a further round on T.

**1.4 The question I would ask instead, stated once more with its limits.** Target: X0, calibrated as in section 4.3. First deliverable: the discriminating input, tested against three twins before any estimate. Goldstone twin: T false, R true, X0 false. Coulomb twin (weak compact U(1), free Maxwell at long distance): T true, R false, X0 false. Conformal-window twin (an interacting fixed point with traceless stress): T true, R false, X0 false. The only discriminating statement I can name is this: the weak-coupling end of the Wilson axis lies in the same phase as the strong-coupling end, where the gap is a theorem (from memory: Osterwalder and Seiler 1978). It is false for compact U(1), where a phase transition intervenes (from memory: Guth 1980; Froehlich and Spencer 1982). In a Goldstone twin the strong-coupling phase is itself gapless, and in a conformal-window twin a transition is expected (ARGUED, from memory). That is the band problem of FINISH rule 13. So this advice changes the order of work (discriminating input first, channel second). It does not make the crux smaller.

**1.5 Corrections to my own Section 0, found during the work.**

- Item (2) said the fourth moment diverges "exactly when" the long-distance trace is box O with O of dimension two. Two refinements. If O has long-distance dimension below two, the mean M_T grows like a power (the T return's (2) allows this). If the scalar is not a Goldstone boson and has a non-derivative self-coupling, the improvement coefficient runs to the conformal value, the fourth moment diverges like (log T)^(1/3), and T still holds (section 4.3 (c), ARGUED).
- Item (3) said that every protected tool is blind to box O. I tested this for the on-shell dilaton amplitude. It holds there by an identity (section 4.4 (c)). A draft of this file said the opposite. That was my error: I had put the dilaton on shell with □τ = 0, and the mass shell is □e^(-τ) = 0. I did not test the entanglement and null-energy statements.
- The runner-up line "three-point Ward and OPE signs are functionals of the same two-point data" is right for the integrated dilation identity (FINDING section 8). It is not right for the area-weighted three-point moment of the cited sum rule (section 4.4). That moment is new data. T is equivalent to a bound on it, so it is still no repair.

## 2. What the correction must accomplish (fixed before I relied on anything)

From P, from FINDING section 10 ("The changed style must add an input that fails for the constant-density control, and also for massless QCD if the ARGUED control of §8 is right") and from the interface lines. A correction is an input I with all of the following.

(a) I is a statement about the same witness: one MatchedRun, the selected vacuum, N's stress and its centered trace (N/lean/YangMills/CorrelationHierarchy.lean:145-152). If I uses an improved stress instead, Lemma I must cover the replacement and R must use the same stress.
(b) I is false for the constant low density with ultraviolet completion (T-a). That control has only two-point data. So I must also be false for a full field theory that realizes the constant low density. The free massless scalar with an unimproved stress is one (section 3.2).
(c) I is false in the Goldstone control (section 3.3).
(d) I has a written proof on the witness from N's statements. Otherwise it is a named premise, and P ends the attempt ("an unsupported extra premise").
(e) I implies T with T's quantifiers, or the replacement is proved to pay the same consumer.
(f) I is not T in other coordinates and not a seed, low-block, physical-covariance or cylinder-tail statement (G2; PLAN rule 3).

The correction does not have to bound spin two, give a gap, or fail for Maxwell-type phases ("Maxwell may pass", PLAN:123).

## 3. Falsifier first: criteria, the control family, the Goldstone control, the re-test

### 3.1 Criteria

The binding criterion is item (ii) of Section 0, fixed before the reading: a proposed input counts only if it is false for the unimproved scalar and for pions. In the form used below:

- F1. Evaluate the candidate on the free massless scalar with stress J(ξ), ξ ≠ 1/6 (section 3.2). If it is true there, it cannot imply T. Reject.
- F2. The same test on the Goldstone control at leading chiral order (section 3.3).
- F3. If it is false in both, ask for the proof on the witness that it holds and that it implies T. No proof: unsupported premise.
- F4. If it is equivalent to T on the witness: reformulation.

F3 and F4 restate clauses of P. I wrote the list in this form before I filled in the table of section 5. I had looked at several candidates informally while I read; the table records all of them, including the ones I liked.

### 3.2 The control family, exact (PROVED here; kernel for the arithmetic; exact machine algebra as a guide)

**Statement P1.** Take the free massless real scalar field φ in four Euclidean dimensions, ⟨φ(x)φ(0)⟩ = G(x) = 1/(4 pi^2 |x|^2), with the stress

 J_ab(ξ) = ∂_aφ ∂_bφ - (1/2) δ_ab (∂φ)^2 - ξ (∂_a∂_b - δ_ab □) φ^2 (normal ordered).

Then for every real ξ and every t > 0:

 C_D(r) = 6 (1-6ξ)^2 / (pi^4 r^8),
 Z_D(t) = 3 (1-6ξ)^2 / (32 pi^5 t^5), Z_X(t) = 1 / (160 pi^5 t^5), K(t) = (120 ξ^2 - 40 ξ + 3) / (320 pi^5 t^5),

and M_T equals the coefficient of t^-5 for every T > 1 (no limit is needed). Hence in this theory: T holds if and only if ξ = 1/6. R holds with a given c ≥ 0 if and only if (10 + 90 c)(1-6ξ)^2 ≥ 1. X0 fails for every ξ. For N fields with a symmetric matrix ξ, replace (1-6ξ)^2 by the trace of (1-6ξ)^2 and multiply Z_X by N.

**Proof.** (i) Wick's rule for normal-ordered bilinears at separated points gives ⟨∂_aφ(x) ∂_cφ(0)⟩ = -∂_a∂_c G = -H_ac/(4 pi^2) with H_ac = -2 δ_ac/|x|^4 + 8 x_a x_c/|x|^6, and ⟨(∂_aφ∂_bφ)(x) (∂_cφ∂_dφ)(0)⟩ = (H_ac H_bd + H_ad H_bc)/(16 pi^4). The trace of H is zero, so G is harmonic away from the origin and insertions of □φ vanish at separated points.
(ii) Trace. δ_ab J_ab = -(∂φ)^2 + 3ξ □φ^2 = -(1-6ξ)(∂φ)^2 at separated points, because □φ^2 = 2(∂φ)^2 + 2φ□φ. So C_D = (1-6ξ)^2 · 2 tr(H^2)/(16 pi^4). tr(H^2) |x|^8 = 4·4 - 32 + 64 = 48 (kernel: hessianTraceGrid, hessianTraceCoefficients). So C_D = 6(1-6ξ)^2/(pi^4 r^8) (kernel: wickTrace).
(iii) Rest projection. The integrands are O(|x|^-8) at fixed t > 0, so the Gaussian cutoff is removed by dominated convergence. With ρ = |x| in R^3, ∫ ρ^(2k) (ρ^2+t^2)^(-n) d^3x = t^(3+2k-2n) · 2 pi Γ(k+3/2) Γ(n-k-3/2)/Γ(n). The values used are pi^2/8 (k=0, n=4), 3 pi^2/64 (1, 5), 3 pi^2/128 (2, 6), 5 pi^2/64 (0, 5), 7 pi^2/128 (0, 6) (kernel: radialIntegrals). Hence Z_D = (2 pi)^-3 · (6(1-6ξ)^2/pi^4) · (pi^2/8) t^-5 = 3(1-6ξ)^2/(32 pi^5 t^5) (kernel: restTrace).
(iv) Spin two. X = (∂_1φ)^2 - (∂_2φ)^2 - ξ(∂_1^2 - ∂_2^2)φ^2. The ξ term is a second spatial derivative of φ^2. The two-point functions of φ^2 with itself and with the bilinears are 2G^2 and 2 ∂G ∂G. At fixed t > 0 they are O(|x|^-4) and integrable over R^3. By translation invariance the derivatives act on the two-point function. Under the Gaussian cutoff they move to the cutoff by integration by parts and cost a factor L^-2 or L^-4 times an absolutely convergent integral. So the ξ term drops in the limit, and Z_X does not depend on ξ. Then ⟨X X⟩ = 2 (H_11^2 + H_22^2 - 2 H_12^2)/(16 pi^4) and H_11^2 + H_22^2 - 2 H_12^2 = 8/|x|^8 - 32 (x_1^2 + x_2^2)/|x|^10 + 64 (x_1^2 - x_2^2)^2/|x|^12. The means over the unit 2-sphere are 2/3 and 4/15 (kernel: sphereMoments). The rest integral is pi^2 (1 - 1 + 2/5) t^-5 = (2 pi^2/5) t^-5, so Z_X = (2 pi)^-3 (1/(8 pi^4)) (2 pi^2/5) t^-5 = 1/(160 pi^5 t^5) (kernel: restSpinTwo).
(v) Mixed term. Rest correlators with a J_44 leg vanish, because conservation makes them constant in t and they decay. PLAN (6) then gives K = Z_D/9 - Z_X/6 for any stress with the rest form (PLAN:293; CHECKED by Claude Opus 5.5 in row 2515). That gives K = [(1-6ξ)^2/96 - 1/960] pi^-5 t^-5 = (120ξ^2 - 40ξ + 3)/(320 pi^5 t^5) (kernel: familyPolynomial, familyValues). I also computed K at ξ = 0 directly: ⟨Y_1 Y_2⟩ = 2 (H_12^2 - H_14^2 - H_24^2 + H_44^2)/(16 pi^4), rest integral pi^2 (1/10 - 1 + 3/2) = 3 pi^2/5, K = 3/(320 pi^5 t^5) (kernel: restMixed, restRelation). The two routes agree.
(vi) M_T. ∫_1^T t^4 · w t^-5 dt = w log T. The three conditions follow: Z_D coefficient zero iff ξ = 1/6; 960 pi^5 t^5 (K + c Z_D) = (10 + 90c)(1-6ξ)^2 - 1 (kernel: familyValues); Z_X coefficient positive. For several fields the contractions carry the matrix 1-6ξ twice. □

**Guide, not a proof step.** ~/ym4d-lead/repair-2522/work/num/free_scalar_family.py does the same computation with exact rational algebra in sympy: full Wick contraction of J(ξ) including the improvement term (no on-shell shortcut), exact sphere means and Gamma functions, no floating point. Its log prints the three coefficients above, the value 0 for the rest correlators of J_44 with J_44 and with D, K equal to the rest correlator of J_11 with J_22, and 0 for four difference checks. Direction of the guide: it confirms the hand values. One earlier run of the script printed unreduced Beta symbols because of my use of a sympy simplifier; I replaced that call by Gamma functions and reran. The log on disk is the rerun.

**Two consequences used later.**

- The low end of the T return's constant-density control is realized by a full field theory. In the T return's normalization dμ = c ds with c = (1-6ξ)^2/(256 pi^5), and 24c is the value above (kernel: measureNormalisation). That theory has a conserved symmetric stress that generates translations, all Ward identities of that stress at every number of points, reflection positivity, a positive Gaussian Euclidean measure, a unique vacuum and exact scale covariance (standard facts about the free field, from memory; no proof written here). It does not have N's ultraviolet trace normalization: r^8 log^2(1/r) C_D tends to infinity, not to A.
- The PLAN check's remark that the canonical scalar satisfies R "with large c" (PLAN check:40) sharpens: at ξ = 0, R holds with c = 0, since t^5 K = 3/(320 pi^5) > 0.

### 3.3 The Goldstone control, now with a source (CITED; the control itself stays ARGUED)

FINDING section 8 gave massless QCD with broken chiral symmetry as a control "ARGUED from general knowledge, no source checked here". The source is Prochazka and Zwicky, "On the flow of the box-R Weyl anomaly", arXiv:1703.01239, read through the stored crawl ks.json (sha256 e991e771...) and primary.json (sha256 a5432dad...). Markers are line@page of the crawl.

- Their equation (2) is the object of T: the flow of the box-R coefficient equals 1/(2^9·3) times ∫ x^4 ⟨Θ(x)Θ(0)⟩ d^4x and is nonnegative (primary.json L98-L107@P2).
- With spontaneously broken chiral symmetry the Goldstone bosons are free scalars in the far infrared, and the operator part of the trace contains Θ = -(1/2) □π^2 at the classical level; this stress cannot be improved (ks.json L1412-L1419@P14). The stored text has lost the box symbol in this formula. I restored it: the trace has dimension four, and on shell -(∂π)^2 = -(1/2) □π^2.
- Their summary says the integral representation may fail for the chirally broken phase and for the non-conformally coupled free scalar, where the integral diverges in the infrared (ks.json L1500-L1513@P15). In their words: "IR-divergences occur for non-conformally coupled spin 0 fields" (ks.json L2186-L2187@P20).
- They state that removing the □π^2 term by the usual improvement seems prohibited, that the Euler flow stays well defined, and that the box-R flow either diverges or the formulas need to be amended (ks.json L2204-L2217@P21; footnote 11 at L1520-L1540@P15).
- They add that a phase with spontaneously broken scale symmetry and a dilaton might allow the improvement (ks.json L2217-L2219@P21). The control below is the phase without a dilaton.

With P1 this gives numbers (ARGUED: leading chiral order, and the existence of the theory is assumed). For N Goldstone bosons the trace is -(∂π^a)^2, so C_D → 6N/(pi^4 r^8), M_T(Z_D) → 3N/(32 pi^5), M_T(Z_X) → N/(160 pi^5), M_T(K) → 3N/(320 pi^5), and R holds with c = 0. Two fundamental flavours for three colours: N = 3, value 9/(32 pi^5). Three flavours: N = 8, value 3/(4 pi^5). The closest twin of the witness, SU(2) colour with two fundamental Dirac flavours, has the breaking SU(4) to Sp(4) and N = 5, value 15/(32 pi^5) (from memory for the breaking pattern; kernel: goldstoneValues for the arithmetic).

What stays ARGUED: no one has constructed these theories, and the statement about the trace is a statement of chiral perturbation theory. The control cannot refute T. It refutes proof styles.

### 3.4 Re-test of ORIGINAL's controls

| Control | T | What the re-test adds |
|---|---|---|
| Positive scalar continuum (the example that broke T-a) | fails, M_T → 24c (CHECKED by Claude Opus 5.5 in row 2519, T-a) | Realized by the free family of 3.2 with c = (1-6ξ)^2/(256 pi^5) (PROVED). The realization keeps every multi-point Ward law and loses N's ultraviolet normalization. |
| Free Maxwell | holds, trace zero (T return L512, PROVED there) | X0 fails with t^5 Z_X = 3/(40 pi^5) per field (CITED PLAN:458). This is 12 times the scalar value of 3.2 (kernel: maxwellRatio), as the conformal form of 4.3 requires. T passes for a reason the consumer does not share. |
| Weak four-dimensional U(1) | holds if the long-distance stress is Maxwell (ARGUED, T return L513) | No change. In the classification of 4.3 this is "no scalar of dimension two". |
| Weak five-dimensional SU(2) | scope differs: critical weight t^5 (T return L514) | In 4.3 this is the one mechanism that needs no scalar and cannot be improved away: the five-dimensional Maxwell trace is proportional to (5-4)F^2 (T return L514), so that limit is scale invariant and not conformal (from memory: El-Showk, Nakayama, Rychkov 2011). It is a control for the claim that the four-dimensional case needs a scalar of dimension two. |
| Coexistence twins | mixture adds a zero-frequency part (T return L515, PROVED there) | No change. T concerns one selected phase. No candidate of section 5 touches this. |
| Hidden spectator | total stress adds trace spectra (T return L516) | A decoupled unimproved scalar breaks T and also breaks N's short-distance normalization (N/lean/YangMills/CorrelationHierarchy.lean:195-197). A decoupled improved scalar or Maxwell factor leaves T true and breaks X0. Spectators are controls for X0, not for T. |
| Thin slab | scope break (T return L517) | No change. |
| Goldstone control (added by FINDING) | fails, 3N/(32 pi^5) (ARGUED, section 3.3) | Source supplied. R holds there with c = 0. |

## 4. Work on the better question: what T is, what the consumer needs, and its calibration

### 4.1 The object of T is the box-R sum rule (PROVED identity; CITED identification)

**Statement P4.** On a matched witness C_D(r) ≥ 0 and C_D depends on r only (T return, (1) and the rest formula; CHECKED by Claude Opus 5.5 in row 2519). Then, as an identity in [0, ∞],

 ∫_0^∞ t^4 Z(t) dt = (1/(128 pi^3)) ∫_{R^4} |x|^4 C_D(|x|) d^4x.

**Proof.** By monotone convergence Z(t) = (2 pi)^-3 ∫_{R^3} C_D((|x|^2+t^2)^(1/2)) d^3x. Tonelli gives ∫_0^∞ t^4 Z dt = (2 pi)^-3 ∫_{x_4>0} x_4^4 C_D d^4x. The half space gives 1/2. The mean of n_4^4 over the unit 3-sphere is 3/(4·6) = 1/8. And 8·2·8 = 128 (kernel: fourthMoment). □

The short-distance end converges because Z ~ A I t^-5/log^2(1/t) (T return (3), (4)). So T says: the fourth moment of the trace two-point function, cut off at distance T, grows more slowly than log T along a sequence. The literature knows this moment as the flow of the box-R coefficient of the trace anomaly (CITED: arXiv:1703.01239 equation (2), primary.json L98-L107@P2; they credit earlier proposals in their references [3, 6, 7]). In their normalization ∫_0^∞ t^4 Z dt = (12/pi^3) times that flow, when the trace fields agree and the integral converges (kernel: fourthMoment for 1536/128 = 12). For the free family the density per unit of log r is (6/pi^4)(2 pi^2)/(128 pi^3) = 3/(32 pi^5), which is P1 again.

A reading as a response (ARGUED, formal, not used in any proof). Couple a source σ to D by ∫ σ D, and let σ depend on one coordinate. The derivative expansion of the second-order response contains the term (1/48) (σ'')^2 ∫ y_4^4 C_D d^4y per unit volume. That is (pi^3/3) (σ'')^2 ∫_0^T t^4 Z dt when the range of C_D is cut at T. A Weyl factor is such a source. T fails when this coefficient of the induced curvature-squared term grows like log T.

### 4.2 Lemma I: the consumer does not see the improvement term (PROVED under the stated hypotheses)

**Hypotheses.** (H1) J is symmetric and conserved. The vacuum state is invariant under translations and under the permutations of the three spatial axes. J satisfies what PLAN uses for (6): the rest correlators of J_44 with any stress component vanish, and the three Y_i have a common diagonal rest covariance a and a common off-diagonal rest covariance b (PLAN:291-298, proved there under V). (H2) O is a Hermitian scalar field on the same vacuum, covariant under the same translations and permutations. The connected two-point functions of O with itself and with the components of J are smooth away from coinciding points. They and their derivatives up to order four are O(|x|^-p) for one p > 3 as the four-dimensional distance |x| tends to infinity. So at each t > 0 all rest projections below converge absolutely, locally uniformly in t.

**Statement.** Put J'_ab = J_ab + (∂_a∂_b - δ_ab □) O, D' = δ_ab J'_ab = D - 3 □O, Y'_i = J'_ii - J'_44, K' = Z_{Y'_1 Y'_2}. Then J' is symmetric and conserved, and

 Z_{X'X'} = Z_XX, Z_XX = (2/3) Z_{D'D'} - 6 K'.

Hence for every such O and every c ≥ 0: if liminf M_T(Z_{D'D'}) = 0 (call it T_O) and liminf M_T(K' + c Z_{D'D'}) ≥ 0 (call it R_O), then X0 holds, the same X0 as for O = 0.

**Proof.** (i) Conservation: ∂_a(∂_a∂_b - δ_ab□)O = 0. The trace of the added term is (1-4)□O (kernel: improvementTrace).
(ii) Spatial derivatives drop at rest. By translation invariance a spatial derivative on either field is a spatial derivative of the two-point function. Under the Gaussian cutoff it moves to the cutoff by integration by parts. The k-th derivatives of the cutoff are bounded by C L^-k uniformly in x. With (H2) the remaining integral converges absolutely, so the term is at most C L^-k and tends to zero, locally uniformly in t. Therefore, inside rest projections, (∂_i∂_j - δ_ij□)O may be replaced by -δ_ij ∂_4^2 O for spatial i, j, and J'_44 - J_44 = -(∂_1^2+∂_2^2+∂_3^2)O may be dropped.
(iii) J_44 legs. Let A be O or ∂_4^2 O. Conservation gives ∂_t ⟨J_44(x,t) A(0)⟩ = -∂_i ⟨J_i4(x,t) A(0)⟩ at t > 0. By (ii) the rest correlator of J_44 with A does not depend on t. By (H2) it is O(t^(3-p)) as t → ∞. So it is zero. With (H1) and (ii), every rest correlator with a J'_44 leg vanishes.
(iv) At rest X' = X (the shift is the same for i = 1 and i = 2), and Y'_i = Y_i - W for all three i, with W = ∂_4^2 O. The permutations of the spatial axes fix W and permute the Y_i. So the rest covariance of Y_i with W does not depend on i, and the three Y'_i have a common diagonal covariance a' and a common off-diagonal covariance b' = K'.
(v) As fields D' = Y'_1 + Y'_2 + Y'_3 + 4 J'_44. By (iii) the last term drops at rest. So Z_{D'D'} = 3a' + 6b' and Z_XX = Z_{(Y'_1-Y'_2)(Y'_1-Y'_2)} = 2(a' - b'). Eliminate a'.
(vi) The last sentence is PLAN:49 with primes: along a good sequence for T_O, 0 ≤ M_T(Z_XX) ≤ (2/3 + 6c) M_T(Z_{D'D'}) - 6 M_T(K' + c Z_{D'D'}), and along that sequence the upper limit of the right side is at most 0. Z_XX ≥ 0 by positivity. □

**Remarks.**

1. (PROVED.) The free family is one orbit: J(ξ') = J(ξ) + (∂∂ - δ□)O with O = -(ξ'-ξ) φ^2, and (H2) holds with p = 4 (the two-point function of φ^2 is 2G^2). So the two cases of item 2 in section 1.2 are the same theory in two coordinates.
2. (PROVED.) Improving by a multiple of D itself changes nothing at the low end. For O = κD the trace is D' = (1 - 3κ□)D. In the spectral form (1) of the T return each mass shell satisfies □ = s at separated points, so the scalar measure is multiplied by (1 - 3κs)^2, which tends to 1 as s → 0. To change the truth value of T one needs a field whose vacuum vector is larger than that of D by a factor of order 1/s at small mass, that is a scalar with an r^-4 tail.
3. (ARGUED.) The non-local choice O = (1/3) □^-1 D removes the trace completely. Then T_O is empty and R_O is the statement lim M_T(Z_X) = 0. So the family of pairs runs from the plan's pair (O = 0) to X0 itself.

**Use and limits.** The consumer can take T_O and R_O with any admissible O in place of T and R. This is a proved replacement that pays the same consumer (P: "unless you prove the replacement suffices"). It does not pay the debt. For the witness, T_O needs the same knowledge of the long-distance phase as T: with a gap every O works, without a gap one must know which O. Under PLAN rule 3 nothing moves: T implies T_O for some O (take O = 0), but I can show that the converse fails only on the free family. "An outside toy cannot supply that last step." (PLAN:185, rule 3.)

### 4.3 Classification of T by the long-distance improvement term (ARGUED, with sources), and the calibration of X0

Assume the long-distance limit of the selected vacuum is scale invariant at the two-point level (empty, free, or an interacting fixed point). I do not prove this assumption.

(a) The long-distance limit of J is a conserved symmetric tensor of dimension four. Its trace two-point function is a/r^8 with a ≥ 0, and T holds if and only if a = 0.
(b) a > 0 needs an improvement term: the trace is □L for a scalar L of dimension two. CITED: Hartman and Mathys, arXiv:2309.14409, hm.json L962-L965@P15-16 (typically the stress tensor is the only primary operator with these quantum numbers; the one other contribution they name is the improvement term built from a scalar primary of dimension two). From memory: Dymarsky, Komargodski, Schwimmer and Theisen 2013 argue the same structure for unitary scale-invariant theories. Among free fields only scalars supply such an L. Free Maxwell and free fermions have no gauge-invariant scalar of dimension two. For free scalars a = 6 tr((1-6ξ)^2)/pi^4 by P1.
(c) Which scalars keep ξ ≠ 1/6 at long distance. Goldstone bosons do: the shift symmetry forbids φ^2, so ξ = 0 (CITED, section 3.3; the source excepts a phase with a dilaton). A massless scalar with a non-derivative self-coupling does not: at one loop (ξ - 1/6) is proportional to λ^(1/3) for one field, and λ → 0 like 1/log r, so r^8 C_D ~ (log r)^(-2/3) (from memory, standard one-loop coefficients; kernel: rgExponent for the exponent). Then T holds, and the fourth moment still diverges like (log T)^(1/3). This is why the liminf of the logarithmic mean is the right form of T and "finite fourth moment" is not.
(d) If a scalar of long-distance dimension below two mixes into the stress, M_T grows like a power. The T return's bound (2) allows every dimension above one.
(e) In five dimensions the Maxwell limit is scale invariant, not conformal, and its trace cannot be improved (section 3.4). In four dimensions that mechanism is believed absent for unitary theories (from memory: the same 2013 paper; Luty, Polchinski and Rattazzi 2012). It is not a theorem.

So, under the assumption: **T holds if and only if N's stress carries no improvement term in the long-distance limit.** A physical handle (ARGUED): for a massless spin-0 particle with gravitational form factors A(0) = 1 and D(0), the trace has the matrix element -(q^2/2)(1 + 3 D(0)); the free family has D(0) = -1 + 4ξ (kernel: dTerm); T fails when some massless spin-0 particle has D(0) ≠ -1/3.

For pure SU(2) this leaves three ways to fail T. Goldstone bosons need an exact continuous symmetry that the vacuum breaks. I know of no such symmetry of the gauge-invariant local fields (GUESSED; I wrote no proof from N; the T return L348 finds only the unit and D among the invariant outputs through weight five). An exactly free scalar that decouples from everything. An interacting fixed point with a scalar of dimension at most two in the stress. No theorem excludes the last two. This is the content of the first unproved step in section 6.

**Calibration of X0 (PROVED as a computation; the use for a limit is ARGUED).** Statement P5: if the stress two-point function has the conformal form C_T I_{ab,cd}(x)/|x|^8 with I_{ab,cd} = (I_ac I_bd + I_ad I_bc)/2 - δ_ab δ_cd/4 and I_ab = δ_ab - 2 x_a x_b/|x|^2, then for all t > 0

 t^5 Z_X = 3 C_T/(160 pi), t^5 Z_D = 0, t^5 K = -C_T/(320 pi).

Proof: I_11^2 + I_22^2 - 2 I_12^2 = 2 - 4 (x_1^2+x_2^2)/|x|^2 + 4 (x_1^2-x_2^2)^2/|x|^4; with the integrals of 3.2 the rest integral is C_T pi^2 (1/4 - 1/8 + 1/40) = 3 pi^2 C_T/20; divide by 8 pi^3. The trace of I vanishes. K = -Z_X/6 by PLAN (6) (kernel: conformalDictionary; the guide script repeats the three values). □ For the free scalar C_T = 1/(3 pi^4) (from memory), which returns 1/(160 pi^5) and agrees with P1, where I did not use the conformal form.

Consequences. (i) In units where a real scalar counts 1, a Weyl fermion 3 and a vector 12 (from memory), t^5 Z_X = c/(160 pi^5). (ii) For SU(2) the short-distance value is 36/(160 pi^5) = 9/(40 pi^5); PLAN (13) gives the same number, (4 d I/pi^4)(6/5) with d = 3 and I = 1/(64 pi) (CITED PLAN:423-425; kernel: uvSpinTwo). (iii) X0 says that the long-distance value is zero in the logarithmic mean. Any long-distance limit with C_T > 0 violates it, and a unitary scale-invariant limit with C_T = 0 has no stress at all (ARGUED: a field with zero two-point function annihilates the vacuum). (iv) At an exactly conformal long-distance limit R fails for every c, because K + c Z_D → -C_T/(320 pi) t^-5 < 0. So in the Coulomb twin and in the conformal-window twin the whole discrimination sits in R, and in the Goldstone twin with N's stress it sits in T. After the improvement of Lemma I it sits in R in all three.

### 4.4 Protected quantities: what they can and cannot exclude

(a) The Euler coefficient (ARGUED, with sources). Its flow is finite and nonnegative (from memory: Komargodski and Schwimmer 2011). It does not see the improvement term: the cited paper says that the chirally broken phase troubles at most the formula, not the a-theorem, and removes the Goldstone part by a two-step subtraction (ks.json L1533-L1540@P15). So it cannot exclude a scalar tail. It bounds only the number of Goldstone scalars: at most 62·3 = 186 for SU(2) in units where a real scalar counts 1 (from memory for the counts; kernel: anomalyCount). A tail of 186 scalars would give M_T → 279/(16 pi^5).
(b) The three-point sum rule (CITED). Prochazka and Zwicky, arXiv:1807.06915, appendix B (pzfull.json L1491-L1521@P15, sha256 bc3ac8dc...): the Euler flow equals twice the box-R flow minus a three-point term. In position space the three-point term is an integral of the trace three-point function against (x·y)^2 - x^2 y^2, which vanishes on collinear triples; they credit the position-space form to Anselmi (L1528-L1529@P15). They note that a local curvature-squared term shifts the two-point part and the three-point part by amounts that cancel (L1522-L1527@P15). For gauge theories in the conformal window they construct a scheme in which the three-point term vanishes, so that the Euler flow is computed from the two-point function alone (same file, L10-L20@P0, L1046-L1051@P10; their stated main assumption is that the ultraviolet and infrared solutions of their flow equation match continuously). I did not re-derive either formula.
 What this means for T. If the sum rule holds on the witness, then T's fourth moment equals a protected finite number plus the area-weighted three-point moment. T is then equivalent to a bound on that moment. This is new three-point data, unlike the collar integrals of the T return. It is still no repair: (i) N has no statement from which the sum rule follows on the witness; (ii) in the Goldstone control the left side is finite and the two-point term diverges, so the three-point moment cannot stay bounded if the sum rule keeps its form there (ARGUED; the first paper leaves open whether the flow diverges or the formulas need to be amended, ks.json L2214-L2217@P21); (iii) given the sum rule, the bound is T in new coordinates.
 A conditional number (GUESSED, not used). If the two-point form held for a gapped pure SU(2) vacuum, the fourth moment would be fixed by the ultraviolet Euler coefficient, up to their conventions and one contact constant. I did not find a derivation for a confining theory.
(c) The dilaton amplitude (identity PROVED; its use ARGUED). In the metric Ω^2 δ the scalar with any ξ has the action (1/2) ∫ [Ω^2 (∂φ)^2 - 6ξ Ω □Ω φ^2]. Here the curvature is -6 □Ω/Ω^3 (from memory; the Weyl invariance of the case ξ = 1/6 fixes the normalization, as the next line shows). Put φ = φ'/Ω. Then Ω^2 (∂φ)^2 = (∂φ')^2 + φ'^2 □Ω/Ω up to a total derivative, and the action is (1/2) ∫ [(∂φ')^2 + (1-6ξ)(□Ω/Ω) φ'^2]. The dilaton of the a-theorem argument is proportional to 1 - Ω and has a free kinetic term, so its mass shell is □Ω = 0 (from memory: Komargodski and Schwimmer 2011). A superposition of on-shell waves has □Ω = 0 exactly, because Ω is linear in the dilaton field. On such a background the scalar is free for every ξ. So the dilaton amplitude does not see ξ, and the dispersive formula has no logarithm from the scalar tail. The cited footnote 11 asks whether the term with the trace two-point function at the total momentum of two dilatons is cancelled on shell. In this free case the two-dilaton contact coupling cancels it. For interacting Goldstone bosons the leading term is the same free action, and the couplings that remain carry more derivatives (ARGUED). Guide: ~/ym4d-lead/repair-2522/work/num/weyl_rescaling_check.py confirms the two identities with exact symbolic algebra.
 The lesson for the consumer: no protected quantity bounds the scalar tail. The Euler coefficient and the dilaton amplitude do not contain it. The formulas that contain it are the two-point sum rule, which is T's object, and the three-point moment of (b).

## 5. The attempt: every candidate input against the criteria

Each line gives the candidate, the test that decides, and the label of that test. "Control" means the free family at ξ ≠ 1/6 (F1) or the Goldstone control (F2).

1. **Positivity, covariance, conservation and local finiteness of the two-point measure, with the ultraviolet trace normalization and OPE asymptotics.** This is T-a. Rejected (CHECKED by Claude Opus 5.5 in row 2519). A repair of this kind is a repetition.
2. **All Ward identities of the implementing stress at any number of points, the Wightman axioms, reflection positivity, a positive Euclidean measure, a unique vacuum, clustering, exact dilation covariance.** True in the free family, which fails T (F1; PROVED for the failure, section 3.2; the listed properties of the free field are standard, from memory). Rejected. This widens the scope of T-a from two-point data to multi-point Ward data, at the price of the ultraviolet normalization. It is a new test claim and needs its own check before use (FINISH rule 14).
3. **Items 1 and 2 together with asymptotic freedom, the trace anomaly identity and a single scale.** True in the Goldstone control (F2; ARGUED and CITED, section 3.3). Rejected at the strength of that control. No rigorous model can replace it: in a sum of free fields the scalar density at high mass is at least the density at zero mass (ARGUED: each field adds a nonnegative term whose high-mass limit is (1-6ξ_i)^2 times the free constant), so no free model has both N's ultraviolet normalization and a constant low end.
4. **A sign or a bound for trace three-point functions.** Pointwise positivity is false on every witness (T-b). The integrated dilation identity returns f' only (FINDING section 8). The collinear residual (31) is T (FINDING section 11 (b)). The area-weighted moment of 4.4 (b) is new data, but the bound is T again and is false in the Goldstone control. Rejected (F4, and F3 for the sum rule itself).
5. **Protected numbers: the a-theorem, null-energy and entanglement statements.** True in the Goldstone control with any number of scalars up to 186 (F2; ARGUED, 4.4 (a)). Rejected.
6. **Positivity of the Wilson density and pointwise domination inequalities** (from memory: Weingarten 1983, Vafa and Witten 1984, West 1996). They hold in vector-like twins after the fermions are integrated out. They order the masses of channels and say which state is lightest. They give no lower bound on the lightest mass. The lane record already says so (CITED: LANE/library/gap-mini-solve-i-fable.md:79). Rejected (F2).
7. **Center symmetry or an area law as a premise.** A gauge theory with two adjoint Weyl flavours keeps the center symmetry and has Goldstone bosons (ARGUED, from memory; the breaking SU(2) to SO(2) gives two; the long-distance phase of that twin is itself disputed, so this item rests on a weak control). Rejected (F2) at that strength. There is also no proof of the premise on the witness.
8. **Low-energy theorems for the trace.** They fix the zeroth moment of trace correlators. The same theorems hold with massless quarks (from memory). The zeroth moment is dominated by contact terms and does not bound the fourth. Rejected (F2).
9. **Reflection-positivity infrared bounds and chessboard estimates.** The lattice Gaussian massless scalar satisfies Gaussian domination and has the same long-distance tail as the free family (ARGUED). Rejected (F1). For SU(2) no Gaussian domination is known to me, and a bound of that type would control the plaquette field at the lattice scale, not the k^4 log k term of its square.
10. **No exact continuous symmetry of the local fields.** False in the free family (the shift current ∂φ is conserved) and in the Goldstone control. It passes F1 and F2. It is the one property I found that pure Yang-Mills has and both controls lack. It fails F3 three times: (i) no written proof from N that the witness has no such symmetry (GUESSED true); (ii) no theorem that an unimproved scalar tail forces an exact shift symmetry (ARGUED by 4.3 (c) only); (iii) it says nothing about an interacting long-distance fixed point with a scalar of dimension at most two. Unsupported premise.
11. **Decay of C_D faster than r^-8 on a set of scales of positive lower logarithmic density, a uniqueness or polymer condition at a physical scale, or a positive threshold in the scalar channel.** Each implies T at once (T return L519 for the threshold). Each is false in both controls. None has a proof on the witness, and G2 excludes them as covariance or seed statements. This is the missing statement itself.
12. **The improved pair of Lemma I.** A proved replacement for the consumer. True in both controls, so it is weaker than T there. For the witness it needs the same long-distance knowledge. No proof.
13. **A lattice lemma at one coupling in the band**, for example a finite fourth moment of the plaquette-energy correlation. P excludes moving only the bare coupling, and such a lemma gives no uniformity along the matched trajectory. Not attempted.

**Outcome of the falsifier.** No candidate passes F1 to F4. I therefore wrote no proof of T, and I did not find a proved input that bypasses the failure. The search itself failed in one more way that I record: for item 10 I looked for a route from "no continuous symmetry" to T and found none that avoids a statement about the long-distance phase.

## 6. Verdict, scope, comparison with the old obligation, assumptions, first unproved step

**6.1 Verdict.** No repair. P says: "An equivalent reformulation, an unsupported extra premise or repetition of the failed method ends the attempt without a repair." Items 1 to 3 and 5 to 9 of section 5 hold in a control where T fails, so a proof from them repeats the failed method at a wider scope. For items 3 and 5 to 8 that control is the Goldstone control, which is ARGUED. Item 4 is false (the pointwise sign) or returns T (the dilation identity, the collinear residual, the area-weighted moment). Items 11 and 12 are T in other coordinates or need the same knowledge. Item 10 is an unsupported premise. Item 13 was not attempted. T is not proved. T is not refuted: no control is a matched witness, and FINDING section 10 records that outside controls cannot refute T.

**6.2 What is proved here, with its exact scope.** These are my written proofs. No one has checked them yet. Check 4c follows.

- P1 (section 3.2): the exact values and the truth table of T, R and X0 for the free massless scalar with stress J(ξ). Scope: that free theory. It says nothing about a matched witness.
- P4 (section 4.1): ∫_0^∞ t^4 Z dt = (128 pi^3)^-1 ∫ |x|^4 C_D d^4x. Scope: any witness with C_D ≥ 0 depending on r only.
- Lemma I (section 4.2): every improved pair (R_O, T_O) implies the same X0. Scope: hypotheses H1 and H2.
- P5 (section 4.3): the rest weights of an exactly conformal stress two-point function. Scope: that functional form.

The kernel checked the finite arithmetic of these four items and nothing else (section 7).

**6.3 Comparison in both directions with the old obligation.** The old obligation is T on the frozen witness, in the E form of row 2519.

- Named object of this attempt: "N's stress carries no improvement term in the long-distance limit". It implies T and T implies it, in both directions only ARGUED and only under the assumption of 4.3. Its rigorous form on the witness is the E form again. So it is a name for the remainder. It is not progress (PLAN rule 3).
- T implies "T_O for some O" (take O = 0; PROVED). The converse fails on the free family (PROVED). I cannot show that it fails on the Wilson class. So there is no checked strict weakening.
- A finite fourth moment implies T (immediate). The converse fails for a tail f(u) = u^(-2/3), whose mean tends to zero and whose integral diverges (elementary); 4.3 (c) argues that a self-coupled massless scalar realizes it.
- A gap implies T (T return L519). T does not imply a gap on the control class (free Maxwell, T return L512).

**6.4 Responsible assumptions.**

- Lemma I: H1 is part of PLAN's hypothesis V for the full stress. The row 2519 check found the two-point part of V proved on matched witnesses with (1) and (2) (its RESULT line). I did not check that this covers the J_44 legs and the common covariances of the Y_i; PLAN:291-298 derives them under V. H2 is a decay hypothesis on the improving field.
- Goldstone control: the theory exists and leading chiral order describes its trace at long distance. The source is a physics paper, not a theorem.
- Classification of 4.3: a scale-invariant long-distance limit at the two-point level, and the dimension-two structure of improvement terms.
- Calibration: the conformal form of the two-point function; the counts 1, 3, 12 and 1, 62 and the value C_T = 1/(3 pi^4) are from memory. The free-scalar value was also computed here without them.
- N's statements enter only as hypotheses, through the T return's (1), (2), (3), (4) and PLAN's (6), (13), as CHECKED by Claude Opus 5.5 in rows 2515 and 2519. I did not re-derive those proofs and I did not replay N.

**6.5 First unproved step.** It is unchanged in content: T itself on the frozen witness,

 liminf_R (log R)^-1 ∫_{1/R ≤ m < 1} dμ(s)/s = 0 for μ = σ_D/s^2 (row 2519, section 14).

Named by mechanism (ARGUED, section 4.3): on the selected vacuum, exclude an improvement term in the long-distance limit of N's stress. That is the exclusion of three things: Goldstone bosons; an exactly free massless scalar with a non-conformal coupling; an interacting fixed point with a scalar of dimension at most two in the stress. Nothing in N or in the lane record excludes any of the three.

**6.6 What moves (PLAN rule 3).** Nothing. No band endpoint moves. There is no proved new input whose use pays the consumer. Additions to the toolbox, each needing its one check before use: P1, P4, Lemma I, P5; the source for the control of FINDING section 8; the wider scope of T-a in item 2 of section 5.

**6.7 Facts for the lead's labels, and my recommendations.** The lead labels kills.

- K1 for T: none. K2: none. I found no error in the T return or in the row 2519 check.
- The repair failed. PLAN rule 6: "A failed repair ends the repaired line in this allocation."
- This attempt proves no lemma at a named coupling in the band. FINDING section 10 says what a second round without such a lemma means; that label and its rule 14 check are the lead's.
- Recommendations, not decisions. (1) Spend no further round on T. (2) If a later plan keeps the pair, state it for an improved stress in the sense of Lemma I, or state X0 with the calibration of 4.3. (3) Ask for the discriminating input against the three twins of 1.4 before any channel estimate. (4) When PLAN check:40 is next used, "with large c" can read "with c = 0". (5) Cite section 3.3 for the massless QCD control.

## 7. Record

**7.1 Files.** I created these and nothing else. I edited no repository and no lane file. I committed, pushed and posted nothing. I fetched nothing from the web.

- ~/ym4d-lead/repair-2522/repair.md (this file).
- ~/ym4d-lead/repair-2522/work/lean/Repair2522.lean, run1.pre, run1.log, run2.pre, run2.log, run3.pre, run3.log, run4.pre, run4.log. The same nine files and a lean-toolchain file are in ~/ym4d-runs/repair-2522/ on the Mac mini.
- ~/ym4d-lead/repair-2522/work/num/free_scalar_family.py (sha256 da8a04ac...), free_scalar_family.log (sha256 0fc2a11d...); weyl_rescaling_check.py (sha256 f451972e...), weyl_rescaling_check.log (sha256 1578924a...); peek_json.py and grep_json.py (two small readers for the stored crawl files).
- ~/ym4d-lead/repair-2522/work/N/ (a read-only copy of N's README, NOTES and Lean sources) and ~/ym4d-lead/repair-2522/work/sources1-data/ (copies of eight crawl files of the row 2518 run). I read the crawl files as data, with python3 -I.
- ~/ym4d-lead/repair-2522/work/repair.section0.backup.md (this file as it stood before I inserted the "First lines" block), repair.pre-fix1.backup.md and repair.pre-fix2.backup.md (two later states, kept so that the corrections of 7.5 can be traced).

**7.2 Lean.** Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release), core only, no imports. Command, in ~/ym4d-runs/repair-2522/ on the Mac mini: `ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 nice ~/.elan/bin/lean -j1 -M 4000 Repair2522.lean`.

- Run 1 (first version of the file, 20 theorems; sha256 fc99579c...): Lean printed 20 axiom lines. Two lines of my wrapper are not evidence. The preflight line "lean or lake processes: 1" counted the sed process of its own pipeline. The final "exit=0" recorded the status of an echo, not of Lean.
- Run 2 (same file, corrected wrapper): preflight 0 processes named lean, 0 named lake, "System-wide memory free percentage: 80%"; exit=0; the same 20 lines.
- Run 3 (two theorems added, 22 theorems; sha256 d6d33198...): preflight clean, 80%; exit=0. Three theorems used `decide +kernel`.
- Between run 3 and run 4 I ran the plain-decide version once under a test file name, to see that it passes (preflight 0 processes named lean, 79% free; exit=0; 22 axiom lines). I then deleted that test file and its log on both machines. Run 4 repeats it under the final name.
- Run 4, the record (sha256 f5ba82f39cebb849a307483c6f79eeb9829230a85e46961582918aea41b55310 on both machines; run4.log sha256 eedb4f3b...): I replaced `decide +kernel` by plain `decide` in the three theorems. Preflight: 0 processes named lean, 0 named lake, "System-wide memory free percentage: 79%". exit=0. 22 theorems, 22 axiom lines, every proof is plain `decide`. The file has no sorry and no native_decide.

Scope: exact finite integer arithmetic. Fractions are cleared of denominators. The integrals, limits, signs and the Wick rule are written proofs outside Lean. Three theorems check a polynomial identity on a grid that determines it by degree (5 points for degree 4, 7 points for degree 2 or 1).

| Theorem | What it supports |
|---|---|
| hessianTraceGrid, hessianTraceCoefficients | tr(H^2) = 48/r^8 (P1 (ii)) |
| wickTrace | C_D = 6(1-6ξ)^2/(pi^4 r^8) |
| radialIntegrals | pi^2/8, 3pi^2/64, 3pi^2/128, 5pi^2/64, 7pi^2/128 (P1 (iii)) |
| sphereMoments | sphere means 2/3 and 4/15 (P1 (iv)) |
| restTrace, restSpinTwo, restMixed, restRelation | the coefficients 3/32, 1/160, 3/320 and K = Z_D/9 - Z_X/6 at ξ = 0 |
| familyPolynomial, familyValues | K for all ξ; the values at ξ = 0, 1/6, 1/12; the threshold (10+90c)(1-6ξ)^2 ≥ 1 |
| goldstoneValues | 9/32, 3/4, 15/32, 3/16 and the coset dimensions 3, 8, 5, 2 |
| measureNormalisation | c = (1-6ξ)^2/(256 pi^5) by two routes (rest integral; Bessel moment 384) |
| fourthMoment | 1/128 in P4; 3/32 again; 1536 = 12·128 |
| dTerm | 1 + 3D = -2(1-6ξ) for D = -1+4ξ |
| improvementTrace | D' = D - 3□O |
| anomalyCount | 186 and 279/16 (4.4 (a)) |
| rgExponent | exponent 1/3, and 2/3 < 1 (4.3 (c)) |
| uvCompletion | A I/24 = 3/(512 pi^5) for SU(2), the completion constant of the T return's control (cross-check, not a proof step here) |
| maxwellRatio | 12/160 = 3/40 = (4/64)(6/5) |
| uvSpinTwo | 9/40 from PLAN (13) and from the count 36 |
| conformalDictionary | 3C_T/(160 pi) at C_T = 1/(3 pi^4); K = -Z_X/6 |

**Verbatim run4.log:**

~~~text
'Repair2522.hessianTraceGrid' does not depend on any axioms
'Repair2522.hessianTraceCoefficients' does not depend on any axioms
'Repair2522.wickTrace' does not depend on any axioms
'Repair2522.radialIntegrals' does not depend on any axioms
'Repair2522.sphereMoments' does not depend on any axioms
'Repair2522.restTrace' does not depend on any axioms
'Repair2522.restSpinTwo' does not depend on any axioms
'Repair2522.restMixed' does not depend on any axioms
'Repair2522.restRelation' does not depend on any axioms
'Repair2522.familyPolynomial' does not depend on any axioms
'Repair2522.familyValues' does not depend on any axioms
'Repair2522.goldstoneValues' does not depend on any axioms
'Repair2522.measureNormalisation' does not depend on any axioms
'Repair2522.fourthMoment' does not depend on any axioms
'Repair2522.dTerm' does not depend on any axioms
'Repair2522.improvementTrace' does not depend on any axioms
'Repair2522.anomalyCount' does not depend on any axioms
'Repair2522.rgExponent' does not depend on any axioms
'Repair2522.uvCompletion' does not depend on any axioms
'Repair2522.maxwellRatio' does not depend on any axioms
'Repair2522.uvSpinTwo' does not depend on any axioms
'Repair2522.conformalDictionary' does not depend on any axioms
exit=0
( ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 nice ~/.elan/bin/lean -j1 -M 4000 ;)  1.07s user 0.07s system 99% cpu 1.153 total
~~~

**7.3 Guide computation.** free_scalar_family.py, run with one BLAS thread and nice, exact rational algebra only. Its log prints: t^5 Z[D,D] = 3(6ξ-1)^2/(32 pi^5); t^5 Z[X,X] = 1/(160 pi^5); t^5 Z[Y1,Y2] = (120ξ^2-40ξ+3)/(320 pi^5); the rest correlators of J_44 with J_44 and with D equal to 0; the rest correlator of J_11 with J_22 equal to the Y1, Y2 value; four difference checks equal to 0; the pointwise value 6(6ξ-1)^2 for |x|^8 pi^4 ⟨D D⟩; and for the conformal form 3C_T/(160 pi), trace zero and -C_T/(320 pi). It is a guide. No proof step rests on it alone: P1 and P5 have written derivations. The second guide, weyl_rescaling_check.py, prints 0 for the residual of the kinetic identity of 4.4 (c), 0 for □τ - (∂τ)^2 + e^τ □e^(-τ), 0 for □Ω on a background of two on-shell waves, and a nonzero value for □τ at second order on that background.

**7.4 What I did not do.** I did not re-derive the T return or its check. I read the R return and its check only at their result lines, and I did not read the S+ return. I did not replay N. I ran no floating-point computation. I did not verify the sources marked "from memory": Osterwalder and Seiler 1978; Guth 1980; Froehlich and Spencer 1982; El-Showk, Nakayama and Rychkov 2011; Dymarsky, Komargodski, Schwimmer and Theisen 2013; Luty, Polchinski and Rattazzi 2012; Komargodski and Schwimmer 2011; Weingarten 1983; Vafa and Witten 1984; West 1996; the one-loop coefficients of 4.3 (c); the anomaly counts; the breaking patterns of 3.3 and of item 7; C_T of the free scalar. None of them carries a proof step.

**7.5 My own errors, found and corrected before the check.**

- The first run of free_scalar_family.py printed unreduced symbols (section 3.2). The log on disk is the rerun.
- The wrapper lines of Lean run 1 (section 7.2).
- A draft of 4.4 (c) put the dilaton on shell with □τ = 0 and claimed that the dispersive formula diverges in a Goldstone phase. The mass shell is □e^(-τ) = 0, and the claim was false. Drafts of 1.5 and of the RESULT line repeated it. The state before the correction is repair.pre-fix2.backup.md.
- A draft of 3.2 (iv) gave a wrong power of L in the cutoff argument. A draft of Lemma I had a decay hypothesis that was too weak (p > 1), and it did not give the argument for the J_44 legs or for the common covariance. The statement of the lemma did not change.
- A draft of the first lines said that every input N supplies holds in a control. I tested a list, not every input. The text now says so.
- Three paraphrases of sources were stronger than the stored text (the Hartman and Mathys passage; "the first paper says so itself" in 4.4 (b); the formula with the lost box symbol in 3.3). I reread the stored text and corrected them.

RESULT: No repair; T stays OPEN on every matched witness (not proved, not refuted), and by PLAN rule 6 the failed repair ends the T line in this allocation. PROVED in writing here (my proofs, not yet checked by anyone; kernel for the arithmetic only: Lean 4.36.0, 22 theorems, plain decide, no axioms): the exact control family of the free massless scalar with stress J(ξ) (t^5 Z_D = 3(1-6ξ)^2/(32 pi^5), t^5 Z_X = 1/(160 pi^5), t^5 K = (120ξ^2-40ξ+3)/(320 pi^5); T iff ξ = 1/6, R with c iff (10+90c)(1-6ξ)^2 ≥ 1, X0 never); the identity ∫_0^∞ t^4 Z dt = (128 pi^3)^-1 ∫ |x|^4 C_D d^4x; Lemma I (every improved pair (R_O, T_O) implies the same X0, under H1 and H2); the conformal calibration t^5 Z_X = 3 C_T/(160 pi). CITED: a source for the massless-QCD control of FINDING section 8 (arXiv:1703.01239 through the stored crawl). FAILED: the search for an input that is false in both controls and implies T (every candidate is true in a control, or is T in other coordinates, or is an unsupported premise about the long-distance phase); two statements of my own Section 0 needed refinement (section 1.5); a draft error of mine about the dilaton mass shell (corrected in section 4.4 (c)); the wrapper lines of Lean run 1 (run 4 is the record). First unproved step: T itself, liminf_R (log R)^-1 ∫_{1/R ≤ m < 1} dμ(s)/s = 0 for μ = σ_D/s^2 on the frozen witness; by section 4.3 (ARGUED) this is the absence of an improvement term in the long-distance limit of N's stress, that is no Goldstone bosons, no exactly free unimproved massless scalar, and no interacting fixed point with a scalar of dimension at most two in the stress.
