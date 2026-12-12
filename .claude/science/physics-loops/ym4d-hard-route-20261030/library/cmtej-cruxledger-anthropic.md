# Row 2283: the finite-size criterion for SU(2) Wilson theory at one physical size (cmtej-cruxledger-anthropic)

Status: complete (see RESULT at the end). Research text. It grants no status. No other model has read it.
Lane: Claude Fable 5.2, laptop subagent, 2026-12-06, FINISH row 2283 (committee Phase J probe).
Record read at ~/ym4d-lead/clone (read-only). I did not read any other output of this brief.

## 0. Sources read (primary lines)

- library/cmtei-boxgap-fable.md, whole file (row 2262: Lemma E, E1-E3, mechanism (Sigma)).
- library/cmte-pressure-opus.md L95-311 (row 2214: R-E, V + N + C, section 4 spectator and Z2 tests, section 5).
- library/cmtei-signedseams-astra62.md, first 22 kB (row 2272: eqs. (1)-(7), the lower bound (4), the
  fixed-coupling section).
- FINISH.md rows 1948, 1953, 2197, 2206, 2241, 2245, 2249, 2260-2263, 2268, 2271, 2272, 2275, 2277 (the row
  text only, not the notes behind rows 1948, 1953, 2197, 2241, 2245, 2249, 2260, 2261, 2263, 2268, 2271,
  2275, 2277).
Where I use a row whose note I did not read, I say CITED and use the row's or the brief's wording.

## 1. GUIDE criteria, fixed before any computation of this run was written or read

Mechanism under test, (P): "the Wilson property that the twins and the first-order log-affine theories lack
is one-plaquette unimodality". Exactly: let rho_G be the density of x = Re tr U / N under Haar measure of the
gauge group G. (P) says rho_G is log-concave on its support. Then the one-plaquette weight
rho_G(x) exp(beta N x) is log-concave, hence unimodal, at every beta. For SU(2), rho = (2/pi) sqrt(1 - x^2)
is log-concave (one line). For U(1), rho = 1/(pi sqrt(1 - x^2)) is log-convex (one line). So (P) separates
SU(2) from U(1) (T2) and, by construction, from two-bump one-plaquette twins (T4). If (P) also failed for
SU(N >= 5) and held for N = 2, it would be a candidate for the SU(2)-specific property T6 asks for, and the
next step would be a reflection-positivity (chessboard) argument that (P) excludes coexistence.

Known before the run, by thought only:
- (P) is blind to the dimension. Five-dimensional SU(2) has the same one-plaquette law. So any argument
  that uses only (P), reflection positivity and positivity of the transfer passes T3. That is already a K3
  for the dimension-blind use of (P). The GUIDE tests the remaining question, T6.
- My expectation, written before the run: at large N the law of x is governed by the Gross-Witten
  one-plaquette free energy, which is convex and differentiable, so the density should be log-concave for
  large N. I expect (P) to HOLD for SU(5) and SU(6), which kills (P) as the T6 property.

Criteria.
- C1 (sanity). The numerical test must return "log-concave" for SU(2) and "not log-concave" for U(1).
  If not, the test is broken and nothing is concluded.
- C2 (the falsifier). Compute rho_N for SU(3), SU(4), SU(5), SU(6) by Weyl integration (quasi-random or
  grid quadrature of the eigen-angle density). (P) survives T6 only if rho_2 is log-concave AND rho_5, rho_6
  show a violation of log-concavity that is stable under a change of bin width and sample size.
  If rho_5 or rho_6 is log-concave within numerical error, (P) is satisfied by a theory with a bulk
  first-order transition: (P) passes T6. Record K3 for the style "a one-plaquette shape property excludes
  coexistence" and change style.
- C3 (information). The same test for the SO(3) (adjoint SU(2)) action variable y = (4 x^2 - 1)/3, which has
  a bulk first-order transition (literature, recalled). No criterion.
Floating point; a guide, never a proof step.

## 2. GUIDE results (cmtej-cruxledger-anthropic/guide_P.py -> guide_P.out; floating point)

Method: Weyl integration by importance sampling (angles uniform on the maximal torus, weight |Vandermonde|^2),
4e7 to 6e7 samples, histograms of x with 40 and 80 bins; a violation is a positive second difference of the
log histogram above 4 standard errors. SU(2), U(1), SO(3) were also tested from their exact bin integrals.

- C1 PASS. SU(2): log-concave (0 violations, exact and sampled). U(1): every bin violates.
- C2: (P) FAILS THE FALSIFIER, as expected. SU(5) and SU(6): 0 violations at both bin widths (largest second
  difference -7.4e-3 and -1.6e-2 at 80 bins). SU(4): 0 violations. So, to the accuracy of the guide, SU(5) and
  SU(6) satisfy (P). They are the theories with the bulk first-order transition.
- Unplanned finding. SU(3) shows one violation at 80 bins, at x = -0.362, 14.6 standard errors, and none at 40
  bins. ARGUED reason: the vertical line Re tr U = -1 is tangent to the deltoid that carries the law of tr U,
  so the marginal has a convex singularity at x = -1/3. I did not prove this. If it is right, (P) fails for
  SU(3) (no bulk transition) and holds for SU(5), SU(6) (bulk transition). (P) is then anticorrelated with T6.
- C3 (information). SO(3) adjoint variable: not log-concave (half of the bins violate; the density has an
  inverse square root singularity at y = -1/3). Here the shape and the bulk transition agree. One agreement
  does not rescue (P).

Verdict. K3 for the style "a one-plaquette shape property of the Wilson weight excludes coexistence":
it passes T6 (SU(5), SU(6) have the property, by the guide and by the large-N argument of section 1) and it
passes T3 (the five-dimensional theory has the same one-plaquette law). The first-order transitions of
SU(N >= 5) and of five-dimensional SU(2) are collective. No property of one plaquette sees them.
This is a guide plus cited literature, not a theorem.

## 3. What T6 does and does not demand (ARGUED; the main finding of this run)

T6 is satisfied by two kinds of proof only.

(a) Proofs that visit fixed intermediate bare couplings on the Wilson axis. Examples: the coupling integral
    d/dbeta Phi_2(D) = 96 D^4 (P_D - P_2D), with P_n the mean of Re tr U_p / 2 on the n^4 torus (the identity
    of row 2214 section 5 (b)(i), CITED; I re-derived it: Z = 1 at beta = 0 and d/dbeta log Z = -6 n^4 (1 - P_n));
    monotonicity of Phi_2 in beta; continuation of the strong interval upward in bare beta. Every such proof
    meets the SU(N >= 5) transition coupling, where the entrance fails at every D (two coexisting phases give
    Phi_2 -> 15 log 2). So it must use a quantitative SU(2) fact at beta of order 2. Section 2 shows that
    this fact is not a one-plaquette shape. I know no structural candidate. For SU(2) the fact is the absence
    of a transition on the Wilson axis, which sits near the end of a first-order line of the mixed
    fundamental-adjoint action (literature, recalled, not re-read: Bhanot and Creutz). ARGUED: a proof of
    kind (a) needs a computer-assisted estimate through the crossover; no inequality of the record has that
    form.
    A side remark on a recorded unknown (row 2214 section 6, "monotonicity of d_2 in beta"). In the log-affine
    class it is false whenever a bulk first-order transition exists: Phi_2(D; beta) is near 15 log 2 at the
    transition and returns to small values above it for large D. ARGUED from the two-phase form
    Z = e^{f_1 V} + e^{f_2 V}; it says nothing about SU(2).

(b) Proofs that never visit an intermediate bare coupling: they start from the calibrated coupling and move
    in scale. For these T6 needs no SU(2)-specific property, for a reason that should be stated in the
    record: SU(N >= 5) Wilson theory on its own calibrated weak-coupling family is expected to SATISFY the
    entrance (it is asymptotically free and confining above its bulk transition). The transition is at a
    fixed bare coupling and is not on the family's tail. What such a proof uses is the sign and size of the
    one-loop coefficient (T2, T3) and the exact Wilson form at the calibrated coupling (T4). After the first
    scale step its effective actions are not on the Wilson axis.
    Consequence, ARGUED: with the record's two ends, kind (b) is the only kind for which T6 is not an extra
    wall. It also means that a bare-beta increment of the strong end is of kind (a).

I found no proof of kind (b). The collective term is untouched by this run.

## 4. The entrance in physical units (ARGUED; lattice numbers recalled, not re-read; a guide for the choice of r)

By Lemma E (row 2262, unchecked; I re-derived its two inequalities and found no error) the entrance needs
theta_0 <= 1/1568 on the cube at period D. With a string tension sigma and torelon energies about sigma r,
the seven flux sectors give about 3 e^{-sigma r^2} + 3 e^{-sqrt2 sigma r^2} + e^{-sqrt3 sigma r^2}. The lightest
glueball (mass about 3.7 sqrt(sigma), recalled) adds e^{-3.7 sqrt(sigma) r}. These reach 1/1568 near
sigma r^2 = 8.5, that is r sqrt(sigma) about 2.9. The flux ledger is the binding one there. In lattice units
this is D about 6, 8, 11, 16 at beta = 2.2, 2.3, 2.4, 2.5 (recalled values of sigma a^2). The recorded strong
end (beta <= 0.816, periods >= 26) is at about 33 string lengths, so the proved interval is far inside the
region where the entrance is expected, and the physical threshold is near 3 string lengths. This suggests no
proof. It says where a numerical check of any proposed intermediate ledger would have to be done.

## 5. Tests T1-T6

For mechanism (P) (one-plaquette unimodality as the separating property):
- T1: nothing to test; (P) gives no bound.
- T2: fails as required at the first step (the U(1) density is log-convex). Ledger: none reached.
- T3: PASSES (same one-plaquette law in five dimensions). Kill.
- T4: the twins of rows 1948, 1953 are within 2^-369 of Wilson in normalized weight (row text, CITED). I did
  not read their weights, so I do not know whether they are log-concave in x. Not established.
- T5: (P) is a property of the compact weight; a Gaussian weight is log-concave. PASSES. Kill.
- T6: PASSES (section 2). Kill.
(P) is a K3. I changed style to the classification of section 3, which is an argument about proofs, not a
proof.

For kind (b) (scale flow from the calibrated coupling; row 2262's (Sigma) is one form): T1 holds by the record
only; T2 and T3 fail at the infrared step through the sign of the one-loop coefficient (row 2262 section 7,
CITED); T4 is NOT met (no step of mine uses the exact Wilson form); T5 fails at the vacuum and thermal ledgers
(row 2262 G1, G2, CITED guides); T6 is met by section 3 (b) (ARGUED). Kind (b) is a specification. It has no
proved step in this run.

## 6. Proved statements of this run

Only two one-line facts, neither at a named coupling and neither on the collective term:
- PROVED. For SU(2), the Haar density of x = Re tr U / 2 is (2/pi) sqrt(1 - x^2), and
  (log rho)'' = -(1 + x^2)/(1 - x^2)^2 < 0. For U(1), rho = 1/(pi sqrt(1 - x^2)) and (log rho)'' has the
  opposite sign.
- PROVED (re-derivation of a cited identity). Phi_2(D; beta) = 96 D^4 int_0^beta (P_D(b) - P_2D(b)) db.
No lemma at a calibrated coupling or scale was proved. No Lean job was run: no finite computation is a proof
step here. The Mac mini was not used.

## 7. First unproved step

Of (P): the step "(P) and reflection positivity exclude coexistence" is not unproved but, on the literature
for SU(N >= 5) and five-dimensional SU(2) together with the guide, false. (P) ends there.

Of kind (b), in order: the ultraviolet anchor, which row 2262 listed as GUESSED and then stepped over.
Exactly: there are a physical side r_0 > 0 and a number S_max such that Phi_2(D; beta) <= S_max at
D = r_0 / a for all late cutoffs of one calibrated family. This is not the entrance and not a restatement of
it. It is bounded, not small, and at a side where the entrance is expected to fail. It is false along
beta -> infinity at fixed D, where Phi_2 grows like (45/2) log beta (row 2214, CITED one-loop count; I
re-counted the modes: 9V + 1 gauge-invariant directions, 4 flat, for SU(2) on T^4). So it already needs the
running of the zero-mode coupling over exp(beta / g_1) lattice units. ARGUED: that is the weak end of the band
as the record states it (stiffness controlled only to a polynomial range; rows 2246, 2268, 2275, CITED). The
step after it is row 2262's (Sigma-2), and given the anchor that IS the entrance. I say it plainly, as rule
13 (d) requires: this run names no unproved step that is both new and short of the two known ends.

## 8. Labels

- GUIDE: section 2 (floating point). The SU(3) singularity at x = -1/3: ARGUED, seen once at 14.6 standard
  errors, not proved.
- ARGUED: all of section 3; section 4 (with recalled lattice numbers); the status of the ultraviolet anchor.
- CITED, not re-read in the literature: bulk first-order transitions of SU(N >= 5) and five-dimensional SU(2),
  the SO(3) transition, the mixed-action phase diagram, Gross-Witten.
- PROVED: the two facts of section 6. CHECKED by me only: Lemma E's two inequalities (same model family as
  its author; not an independent check).
- Ledgers paid by this run: none (neutral, charged and vacuum all open).

RESULT: The entrance is not proved on either family, no lemma at a named coupling or scale is proved, and nothing in this run bears on the collective term. GUIDE (pre-registered, floating point): the candidate separating property (P), log-concavity of the Haar density of Re tr U / N, holds for SU(2) and fails for U(1), but SU(4), SU(5), SU(6) show no violation, SU(3) shows one near x = -1/3, and five-dimensional SU(2) has the same one-plaquette law; so (P) passes T3, T5 and T6 and is a K3 for the style "a one-plaquette shape property excludes coexistence". ARGUED finding: T6 is an extra wall only for proofs that visit fixed intermediate bare couplings (coupling integral, monotonicity in beta, bare-beta increments of the strong end), because SU(N >= 5) on its own calibrated family is expected to satisfy the entrance; a proof that moves in scale from the calibrated coupling needs the one-loop sign and the exact Wilson form but no SU(2)-specific property. ARGUED guide for r: the entrance is expected from about r sqrt(sigma) = 2.9, with the flux ledger binding. FAILED: no mechanism of this run meets T4, and none has a proved step. First unproved step of the surviving style: the ultraviolet anchor (Phi_2 <= S_max at one small physical side for all late cutoffs), which is the record's weak end and not new; the step after it is the entrance itself.
