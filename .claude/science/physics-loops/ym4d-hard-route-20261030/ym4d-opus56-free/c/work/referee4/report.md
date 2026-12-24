# Referee report on Appendix B (Theorem B, Theorem 4)   [referee 4; received as a message, saved here by me]

## (A) Verdict

I found no fatal error and no gap, only minor points. I re-derived every step of A.3-A.5 and B.2-B.6, and Theorems B and 4 follow as stated. The one point that matters is not mathematical: the priority claim in B.7 no longer holds (point 1).

## (B) Points (line numbers of text.md)

All are MINOR for the proof. Point 1 must still be fixed.

1. B.7, lines 242-243, "I found no earlier proof of that".
   - A preprint by D. Z. Liu, Zenodo 23849842 (https://zenodo.org/records/23849842), record created 2026-11-01, claims exponential decay of charged correlations at every beta for compact connected semisimple symmetry groups. Its Example 2.7 is RP^{n-1}, n >= 3.
   - It needs no reflection positivity, and allows either sign of coupling and any boundary condition. Its correlation length is a single exponential in beta; here it is a double exponential.
   - It allows spectator variables, so it appears to cover Theorem 4 for smooth nu.
   - Its companion (https://zenodo.org/records/23849551) already has the fourth-order inequality for general invariant weights, and an annulus twist bound uniform in the boundary data and t.
   - I did not find three things there: the short Whitney-square proof for a pinned square, the chessboard step (5), and the positive-term expansion. The companion says its annulus argument does not cover the pinned square.
   - Both preprints are unrefereed. I read the statements and parts of the proofs and did not verify them.
   - For O(N), also cite Ding-Huang-Yang (https://arxiv.org/abs/2611.04908). What B.7 says about Oshikawa (https://arxiv.org/abs/2610.41256) is accurate.
2. Line 239, U(1): "the other steps have analogues" is false. (B.2) also fails. Phi_{alpha'}Phi_alpha^{-1} can wind around dC_k, and undoing that needs a second rotation axis.
3. Line 241, "non-abelian internal symmetry" is too broad. O(2) and finite groups are non-abelian, and the XY model has O(2) symmetry. The correct condition is that the identity component is non-abelian. For O(n), SO(n)-invariant pseudoscalars such as det(s1,s2,s3) for n = 3 are not covered.
4. Line 132, "beta_T = infinity" is not the limit beta_T -> infinity on a finite torus. Generic commuting holonomies dominate there. For one plaquette, Z = beta^{-1}(1 - e^{-beta} I_0(beta)). Theorem 4 still covers the true limit in directions 0 and 1. The claim for directions 2 and 3 concerns only the trivial-holonomy model.
5. Line 133, "up to the inverse". For fixed phi the exchanged plaquette has a different trace. The symmetry is the exchange of planes combined with phi -> phi^{-1}, which preserves Haar measure.
6. Line 115, "uniformly in the volume". This is proved only for n_1 in 2sN, and for both sides in 4(b).
7. Line 137, heading "Two consequences of positivity". Lemma B.2 uses only (W1). (W2) enters only through Lemma B.1 and t >= 0.
8. Line 245, van Enter-Shlosman weights. (W2) is automatic only for integer p. For p = 4.5, beta = 0.5 on S^2, a Legendre coefficient is -3e-12. Take p integer.
9. Conditions left implicit, all harmless. B.4(2) needs a + delta/2 <= 1/2. B.3(iii) needs s >= 10. Theorem 4(b) at small T uses the trivial bound.

## (C) Step by step

| Step | Result |
|---|---|
| A.2 (not used in B) | re-derived, correct |
| A.3 (a)-(c), also for general L_e | re-derived, correct |
| A.4 Steps 1-3: signs, complex f_i, 4 + 11 partitions, constants 6, 4, 1 | re-derived, correct |
| A.5 (i)-(viii) | re-derived, correct |
| Lemma B.1, both directions | re-derived, correct |
| Cells; Lemma B.2 with shared boundary spins, square roots, N_mu = 2 | re-derived, correct |
| B.3 (i)-(iv): squares, k_e, f_e, ||T||, minima | re-derived, correct (point 9) |
| Comparison (B.1) | re-derived, correct |
| Profiles, (B.2), reflections of P, density of sigma on Gamma | re-derived, correct |
| B.4 (1), (3), (4), (6), (7) | re-derived, correct |
| B.4 (2), net of angles | correct; beta'' = 2beta' - beta stays within 18pi < 24pi |
| B.4 (5), gain (aK/2)^N | legitimate, see below |
| (B.3) | correct: |w'| <= 1, |w' - w| <= 2, |beta' - beta| < 12pi |
| Expansion over S, charge argument, law P, (eps+zeta)^l, (B.4) | re-derived, correct |
| N_0 -> infinity, density, highest weight | re-derived, correct |
| B.6: (W1)-(W3) with b = max(1, d beta_M), (a), (b) | re-derived, correct |
| B.1 "What it covers", B.7 | points 1-5, 8 |

- Step (5). Given sigma on Gamma, the cell interiors are independent. One reflected rotation F* acts consistently on the shared ring spins, so every cell gains at least aK/2 at once. The ring weights cost only e^{-KG-CN}, and the density ratio has expectation 1.
- Order of constants. First a, then K, then s. This is not circular.
- Why B.3 can be short. It bounds -Z''/Z, not -(log Z)'', which is what the preprint controls. The first derivative is handled separately by the chessboard estimate.

Not checked: the quoted theorems (A.1, Whitney, Mercer) and the older citations in Appendix A; the material the text only refers to (1.1, 1.5, Theorem 2, Section 8); the "Expected" remark and the numerical values of the constants C.

## (D) Counterexample attempts (all failed)

| Candidate | Why it fails |
|---|---|
| SU(2) critical points (isotropic six-vertex, WZW, theta = pi) | With SU(2) acting on classical spins, the known realisations have complex weights. Positivity enters through <|Y|^2> >= 0 in A.4 Step 3. |
| Cut actions, rigid clusters, (1 - q.q')^M | (W3) fails (b = infinity). |
| First-order transitions (van Enter-Shlosman) | Hypotheses hold; only invariant states are degenerate. |
| U(2) chiral model, S^2 x S^1 | A massless U(1) sector is SU(2)-invariant, so it is not covered. |
| 3D O(3) slab of thickness M, S = (S^2)^M | b grows like M, so the gap may close as M -> infinity. |
| Large or disconnected S, fixed points, tiny w between orbits | Only w(s,gs')/w(s,s') enters; neutral labels may be critical. |
| Antiferromagnetic RP^2 | (W2) fails. |

## (E) Numerical tests (scripts in referee4/scratch/)

| Test | Result |
|---|---|
| Identity in A.4, general weight, random pins, complex f | defect 0.19 -> 1.6e-3 -> 5.5e-7 as quadrature is refined |
| Same, O(3) coupling with b = beta | defect about 1e-12; inequality holds |
| Lemma B.1, finite group and small continuous twists | Z(u) <= Z(1) always; gauge twists give 1 to within 1e-7 |
| Lemma B.2, N_0 = 2, 4, 6, near-saturation, non-(W2) weights | no violation |
| (B.2), (B.3), reflections | defects about 1e-15; integer bounds confirmed |
| B.3 family, s = 32, 64, 128 | Q = -i lambda h to 1e-16 on every edge; k_e = 0 at the boundary |
| Sums over k_e, up to s = 512 | bounded, as claimed in (iv) |
| ||T_q||^2/(A^2(1+log j)), j = 8 to 48 | falls from 258 to 209 |
| Expansion over S, toy 4x2 coarse lattice | unconnected terms vanish; bound holds |
| Chain lengths, step (4) signs, (W3) constant | confirmed |

||T||^2/lambda still rises between s = 64 and 256. The referee's estimate of the sum over scales peaks near s = 2^10 and then falls, so this is a transient. The log s asymptotics rest on the hand derivation, not on these tests.
