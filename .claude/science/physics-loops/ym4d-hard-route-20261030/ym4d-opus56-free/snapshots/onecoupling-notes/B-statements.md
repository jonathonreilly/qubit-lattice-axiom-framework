> Row 2641, snapshot of 2026-12-24T15:40Z of a run that is still going. Author: Claude Opus 5.6 at max effort. NOT CHECKED by another model.

# Statements for the second round of helpers (B1, B2)

Read first: work/COMMON.md (question, file map, notation, report rules). "cym" = canli/nov15-text/cym.txt (line numbers). "App. H" = drafts/run-stress-new.md lines 1205-1341. B_PROOF = canli/canli-continuum-transfer_B_PROOF/B_PROOF.md, ML1 = canli/canli-two-periods_ML1_PROOF/ML1_PROOF.md (read its section 12, the corrections).
Checked already (do not redo): inputs T1-T4 (work/A1.md), T8, T9 (work/A4.md). In progress by others: T5, T6 (work/A2.md), T7 (work/A3.md).

## Fixed data
j_0 >= 5 first smoothing index, L = L(j_0) odd, lam = b_1 log L, b_1 = 11/(3 pi^2); all L(j) and stage constants fixed; B_0 large; J = [B_0, B_0 + (5/4) lam] is contained in |h - B_0| <= r_b/4.
S(K) = set of all admissible schedules with bbar = B_0 (reference couplings bh_m = B_0 + b_1 s_m), whose FIRST plateau has index j_0, factor L and length >= K; everything above that plateau is arbitrary (admissible).
For S in S(K), depth N, period R, target h in J: b_N^S(R;h) = the bare coupling whose period-R run ends at h at level 0 (Prop. 34.1). b_N^S(oo;h) = its limit as R -> oo (exists by P1/P2 of B_PROOF).
D(n;beta) = 16 log Z(n^4;beta) - log Z((2n)^4;beta).

## Proposition C (compactness; to be proved or refuted by helper B2)
Fix a period M in 4N, M >= some R_J (depending on the fixed data only). For every eps > 0 there is K_0 = K_0(M,eps) such that for all h in J, all K >= K_0, all S in S(K), all N >= K:
   | D(M/a_N; b_N^S(oo;h)) - D(M/a_K; b_K^S(oo;h)) | <= eps.
More precisely: there is a continuous function D_oo(M; .) on J, depending on the fixed data only (not on what the schedules do above the first plateau), with | D(M/a_N; b_N^S(oo;h)) - D_oo(M;h) | <= eps for all h in J, S in S(K), N >= K >= K_0.
And for fixed S, N: D(M/a_N; b_N^S(R;h)) -> D(M/a_N; b_N^S(oo;h)) as R -> oo, uniformly in N >= K_0, h in J, S in S(K_0).
*Idea of proof.* If false, take sequences K_i -> oo, h_i -> h, S_i, N_i >= K_i. (1) At each fixed level m the rules and prescribed arrays of depth N_i along S_i converge to those of the infinite chain of L-steps (Theorem 17.1, Prop. 18.2: terms from levels r above are O(M_{m,r}^{-2}); for i large all levels up to K_i -> oo are L-steps). (2) As in Theorem 17.4 and in Lemma P2(ii) of B_PROOF, the runs at period M and at period 2M from the same bare coupling converge at every fixed level to THE solution of the limiting recursion, characterised by z_0(oo) = h and |z_m(M) - z_m(oo)| -> 0 as m -> oo. (3) Scalars: 16 R^4-bracket = sum over m of differences of the one-step scalars at periods M and 2M, dominated by the summable Lambda(M) of ML1 (e), each term converges. (4) The two unit-scale integrals are continuous in the data.
So this is Theorem B2 of B_PROOF, made uniform over the schedules in S(K) and h in J. NO use of the two-cutoff paper TWO_CUTOFFS (T7) is allowed.

## Consequence (Theorem 1, bounded physical size)
For every C >= 1 there is beta_*(C) such that ONE coupling beta >= beta_*(C) with ONE even r in [4, C L^{K(beta)}] and p(r;beta) = 2 log Z(r,2r,2r,2r;beta) - log Z((2r)^4;beta) <= 1/46 gives a continuum theory of the construction with a mass gap. K(beta), h(beta) in J: the number of L-steps and the landing point of beta (App. H, Lemma 3): beta = b_{K(beta)}(oo; h(beta)).
*Proof sketch.* Let M be a fixed multiple of 4 with M >= max(R_J, 2^14 C). Elementary: D(n;beta) <= 2e-25 for all n >= 2^13 r, so for n = M L^{K(beta)}. By Prop. C, D(M/a_N; b_N^S(R;h(beta))) <= 2^-15 for all N >= K(beta), all S in S(K(beta)) and all large R, if K(beta) >= K_0(M, 2^-17). Theorem B1 of B_PROOF (box to gap) does the rest.

## (T11) Exactness of the one-loop decrement (to be checked at the source and, if possible, proved independently by helper B1)
In the recursion beta_{m-1} = beta_m + alpha_m + e_m (cym (17.3), (16.8), Theorem 9.1), alpha_m is a number that depends only on the blocks above level m (their factors and smoothing indices), not on the coupling. For a long chain of steps with constant smoothing index J and constant odd factor q, alpha_m converges (as the number of steps above grows) to a number -A(J,q). Theorem 9.1 gives |A(J,q) - b_1 log q| <= c_beta(J), c_beta(J) independent of q.
**Claim (T11): A(J,q) = b_1 log q EXACTLY.** (Source: cym section 60, end, about lines 29290-29330: "The cubic coefficient of the flow with no linear beta term is additive in log L ... Universality (60.3) and availability of arbitrarily large L ... therefore give beta_X(g) = -11 C_A/(48 pi^2) g^3 + O(g^4)".)
Used in: a zero-one law. The infinite-volume coupling after n steps of factor q and then K steps of factor L from a large bare beta is beta - b_1 (n log q + K log L) + const + o(1), so with log q/log L irrational the landing points are dense modulo one L-step.
**Independent proof wanted (idea, may be wrong).** Exact Gaussian/one-loop bookkeeping in a constant abelian background: take the torus with n^4 sites, n = M q^N, and the constant abelian flux configuration U_F with field strength f = 2 pi k/n^2 in one plane (scale invariant action (1/2) (2 pi k)^2 in units of beta). The one-loop determinant ratio R(n) = det(U_F)/det(1) (gauge fixed, zero modes removed, absolute values; Schur complement identities are algebraic, so negative modes do no harm) is intrinsic to the Wilson lattice of side n. Blocking N times with factor q writes log R(n) as sum over steps of [alpha_m x classical action + r_2 term (vanishes to second order in the momentum) + regular terms (zero affine Hessian, so O(f_m^3) per site, summable)] + a bounded term at the last scale. So sum alpha_m = -b_1 log(q^N) + O(1) uniformly in N follows from the lattice heat kernel expansion of the one-loop determinant in a constant abelian field: coefficient of log n = the a_4 coefficient, i.e. b_1. Dividing by N gives A(J,q) = b_1 log q.
