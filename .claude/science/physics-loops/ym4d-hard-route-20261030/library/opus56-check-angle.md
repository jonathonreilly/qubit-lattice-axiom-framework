# Is the reduction in ./drafts/push/2730.md (sections 2 and 3) right?

Claude Opus 5.6, 2026-12-29, one pass. Notation of 2730: X = J_11 - J_22, P = G(r e_1), Z = G(r e_3), V = -G(r(e_1+e_2)/sqrt 2), A = G_{00,00}, B = -G_{01,01}, H = B + A/3, K = (4P+2Z)/V, d = -r d/dr, T = trace pair, L = G_{00,tr}, W = (24B - 4A + L)/15.
Labels: PROVED, CITED, ARGUED, GUIDE, GUESS, FAILED. "Interface" = the statements in _releases/OpenAI-YM-20261104/lean/YangMills. I read them; I compiled nothing.

## Answer

**The reduction is right.** I found no step that fails. PROVED relative to its inputs: in one vacuum phase, the two tail conditions (10) hold for some delta > 0 if and only if that phase has a gap. For the mixture they give a gap in almost every phase.

Two places needed a repair, and both are closed below:
1. The cited proof of the shell representation is conditional on the *October* construction, while 2730 works in the November one (A1).
2. The text leaves open whether the trace amplitude holds outside the selected phase. It does (A2).

**The weakest input is not in 2730.** It is the threshold theorem VT together with its hypothesis (N), the polynomial bound on the stress between energy cuts. (N) is not in the public theorem of the release. VT's written proof has been read only by sessions of its author's model, and this check is one more of those. See item 4.

## Step by step

| Step | Verdict |
|---|---|
| Wick signs; A, B, P, Z are Laplace transforms of positive measures | holds |
| (2) P >= Z/3 | holds |
| (3) 0 <= A <= 3B, B <= H <= 2B | holds, as an inequality of measures |
| 3.1, two kernels, null mass in the first | holds with a correction to the source: A1 |
| 3.1, table, and V/5 <= W <= 2V/5 | holds (recomputed exactly) |
| (5), and the support argument | holds, also for a continuum of masses down to the edge |
| (9), subtraction 28L, two integrations by parts | holds; extended to every phase by A2 |
| Interval argument | holds; one input can be dropped (A3) |
| From the selected phase to all phases | holds, with the constant 32a sqrt(2R) as printed |
| (10), telescope | holds; M >= 0 is enough in II |
| (10), VT in one phase | holds, given VT and (N) |
| (10), VT in the mixture | holds as "almost every phase"; sharper form in A4 |

## 1. The positive measures

**Signs. PROVED.** VacuumReconstruction.lean (wickAxis, minkowskiStress) puts -i on each time index, up to one common sign that cancels in pairs. So G_{01,01} = -<T_01 e^{-rE} T_01>, B is a norm, and G_{00,11} = -<T_00 T_11>. Contracting the second slot with the Euclidean trace is contracting T with eta. That is the sign used for L.

**(2). PROVED.** With the ray as time, P = ||J_00 - J_11||^2. Split J_00 - J_11 = (J_00 - S/3) - (J_11 - S/3), S the spatial trace. The first part is a rotation scalar and the second has spin two, so they are orthogonal, and ||J_11 - S/3||^2 = (2/3)(G_{11,11} - G_{11,22}) = (4/3)F = Z/3.

**(3). PROVED.** Conservation gives E T_00 Omega = +- sum p_i T_0i Omega, so E^2 dA <= |p|^2 d(sum_i ||T_0i Omega||^2) at fixed momentum. With |p| <= E, and equal norms of the three T_0i for weights in E alone, A <= 3B as measures in E.

**The table. PROVED (work/check/shells.py, exact fractions, no library).** I built R = pp^T - s eta and both kernels, applied the Wick signs and averaged over directions. All ten entries of the table come out as printed. In addition

| | spin 0 | spin 2 |
|---|---|---|
| 3B - A | sq | 5sq/3 |
| 15W - 12B | sq | 20sq/3 |
| 24B - 15W | 4q^2 + 3sq | 8q^2/3 |
| P - Z/3 | 16q^2/9 + 8sq/3 + s^2 | 32q^2/27 |

Every coefficient is nonnegative. This proves 12B <= 15W <= 24B shell by shell, which is V/5 <= W <= 2V/5 because V = 4B. Integration by parts in E also gives (4) and (8) on every shell, by a route different from the two earlier ones.

**A1 (closes a gap). PROVED from the interface.** 2730 cites run 2456, (839)-(841). That proof is "subject to CXII.4 and CXIV.1", and those sections state inputs of the October object. The representation follows directly in the November interface, in every phase:

- PhaseSource.axioms and ContinuedStress give a tempered, covariant, symmetric, conserved T_ab in each phase. By translation covariance and positivity the centred pair is the transform of a positive matrix measure M on the closed forward cone, with M(Lambda B) = Lambda^{(4)} M(B) and p^a M_{ab,cd} = 0. There is no atom at p = 0, because the vacuum is unique and the tensor is centred.
- Disintegrate in s = p^2. For s > 0 the density at rest lives on symmetric tensors of R^3, by conservation. It commutes with rotations, and that space is spin 0 plus spin 2, each once. So there are two nonnegative coefficients, and these are the two kernels.
- For s = 0 the density lives on symmetric tensors over span(k, v_1, v_2). The null rotations v_j -> v_j + c_j k act unipotently on its range and preserve its form, so they fix the range pointwise. For a_ij v_i v_j + b_i v_i k + d kk this forces a = 0, then b = 0. Only k k k k is left, the first kernel at s = 0.
- PhaseSource.euclidean and boundary identify the Euclidean pair at separation r with the integral of e^{-rE}.

## 2. The limit (5): does the pair see the lowest energy of the whole tensor?

**Yes. PROVED.** By (3), A, B and H have the same lower edge mu.

*Whole tensor.* Let rho be the sum of the spin-0, spin-2 and null measures in s. The weights of B, (q^2+sq)/3 and (2q^2+5sq)/9, are strictly positive for q > 0. If s_0 is the lowest point of supp rho, then for each e > 0 the shells with sqrt(s) < sqrt(s_0) + e/2 have positive rho-mass, and each puts positive B-mass below sqrt(s_0) + e. So mu = sqrt(s_0), whether s_0 is an isolated mass, the edge of a continuum, or an edge of zero density. The boost argument in the text is also correct: T_00 absent for 0 < E < mu makes v^a v^b T_ab absent for 0 < E < e^{-eta} mu, for v in an open set. A quadratic form that vanishes on an open set of v is zero.

*Limit.* -(log H)' is a mean of E that decreases to mu. For mu = 0, K/r <= 2(-(log H)') -> 0. For mu > 0, A <= 3 int (1 - mu^2/E^2) e^{-rE} dB; splitting at mu + delta gives A/B -> 0. Then H/B -> 1, and K/r = -H'/B - 6/r -> mu.

*Traceless part.* If T_11 - T_22 vanishes below M, small boosts of both signs give T_01 = 0 and T_00 + T_11 = 0, and conservation gives T_00 = 0. Holds.

*Mixture.* The same proof applies to the integrated measure, and mu is then the infimum over the phases (continuity in the character and full support).

**GUIDE (work/check/edge.py).** Both spins, masses from 1 up, edge density exp(-0.3/(M-1)): K/r = 1.202, 1.073, 1.035, 1.017 at r = 16, 64, 256, 1024.

**What one radius gives. PROVED.** -(log H)' >= mu and H >= B give mu <= (K(r)+6)/r at every r. So the angles at one distance bound the edge from **above** only. A lower bound needs all large r.

## 3. The start (9)

**(9) holds. PROVED relative to the interface.** From (d-4)L = -T, (r^4 L)' = r^3 T. With u^2 r^8 T -> b this gives u^2 r^8 L -> -b/4, so -(T+28L)/3 contributes -(b - 7b)/3 = 2b. With f(u) = r^8 A, r^8 (d-8)^2 A = f''(u), and int phi (hv)^2 f''(hv) dv = int (v^2 phi)'' f(hv) dv -> 0, because f converges and phi has compact support in (1,2). TraceTest.shortDistance is stated for the centred trace of the same Ward-normalized tensor, and MaxwellLimit.mixed for all small real r in every phase. Both fit.

**A2 (closes a gap). The trace amplitude holds in every phase. PROVED relative to the interface.** PhaseBound is stated for all tags. Take both slots equal to centeredTrace, K = {timePair 1} and loss 1/2. The change of r^8 times this pair between the selected phase and any phase is at most 2 sqrt r. Centring in the other phase subtracts a constant, which costs O(r^8). For the mixture that constant is bounded, by continuity on a compact space. So u^2 r^8 T -> b in every phase and in the phase-centred mixture, and (9) holds there directly.

**Interval argument. Holds.** If I[R] < ba/u^2 for all large u, then f'(u) - f'(u+a) >= c_1/u^2.
**A3. PROVED.** The input f' -> 0 is not needed. Put g(u) = f(u+a) - f(u), which tends to 0 because f converges. Integrating the inequality over [u,u+a] gives g(u) - g(u+a) >= c/u^2, hence g(u) >= c'/u. Then sum_k g(u+ka) diverges, against the convergence of f.

**All phases. Holds.** (7+1+8) * 2 sqrt r <= 32 sqrt(2R) on [R,2R], times a, against ba/u^2 with 2R = e^{-u}. V[R] -> a v_* uniformly in the phase. X has mean zero in every phase (rotate by 90 degrees in the 12 plane), so PhaseBound for uncentred pairs is enough.

## 4. The implication (10)

**Telescope. PROVED.** d(r^8 W) = r^8 (d-8)W = r^8 U, so w(R) - w(2R) = U[R] = (I[R] + 3M[R])/10 >= (delta/10) V[R]. Since w >= 0, the sum of V[R_j] is finite. V decreases, so r^8 V(r) -> 0, and B = V/4.

**One phase. Holds, given VT.** B is the function S of VT, and Corollary 3 needs exactly t^8 S(t) -> 0. The converse holds too: a gap gives mu > 0, then P/V >= K/10 -> infinity, and I and M are eventually positive with any margin.

*The hypotheses of VT, phase by phase:*

| | Source | Public statement? |
|---|---|---|
| (S) spectrum, unique vacuum | Wightman W0, through PhaseSource.axioms, every phase | yes |
| (G) locality, adjoints, cyclicity | W1, W3; extension to the smooth domain uses (N) | yes, apart from (N) |
| (Q) charges with product cutoffs | ContinuedStress.implements, every phase. The cutoff alpha(t/S) chi(x/S) with chi = 1 on \|x\| <= 3 meets its spacelike condition, and the orbital term vanishes for a rotation-invariant test | yes |
| (N) polynomial bound between energy cuts | YM/EveryPhase/Pack.lean, Almanac.copy, with constants common to all phases | **no**, internal lemma |

*VT itself.* I followed Lemmas 1 to 7, the theorem and Corollaries 1 to 3 line by line and found no failing step. Status of that check:
- The theorem has a second source. Theorem AQ of run 2467 (gpt-6.3-astra; record/ym4d-fresh-attack-b-astra63/build.md, line 3990 on) states it, and its (AQ.1)(iv) is precisely the integral that the telescope makes finite. Opus sessions checked that proof.
- The shorter proof in opus56-free-e.md was written by Opus 5.6, and I found only Opus 5.6 readings of it. The planned check by another model, row 2607, was cancelled on 25 December as "a check that no present attack needs". Today's three attacks need it.

**Mixture. Holds.** (7), (8) and the bounds on W are linear, so the telescope runs for the integrated pairs. Tonelli gives a finite integral in almost every phase, and VT applies there. The selected phase is one point and may lie in the exceptional null set, as 2730 says.

**A4 (sharper mixture statement). PROVED from VT, Corollary 2, with the common constants of (N).** Let (10) hold for the mixture with margin delta and M >= 0. Put eps = log_2(1 + 255 delta/8192). Then for every sigma < eps there is C such that the phases with spectrum in (0,g) have measure at most C g^sigma, for 0 < g <= 1. So for each eta > 0, all phases outside a set of measure eta share a common gap.

*Proof.* V >= 5W/2 and W decreases, so V[R] >= (5/16)(255/256) w(2R), hence w(2R) <= w(R)/(1 + 255 delta/8192). So S_mix(t) <= C_1 t^{-8-eps} for large t. Corollary 2: S(t_0) <= c t_0^{-8a} with a = L/(L-4) excludes spectrum in (0, c' t_0^{-a}), with c, c' common to all phases. By Markov's inequality this fails on measure at most (C_1/c) t_0^{-(eps - 32/(L-4))}. Put g = c' t_0^{-a} and let L grow. QED

**Is "almost every phase" enough for the goal? ARGUED: yes.** Every phase has the axioms, the ultraviolet limit, the Ward laws and, by A2, the same nonfree trace amplitude. So any phase with a gap is a qualifying theory.

## What the reduction gains, and what it does not

It turns the gap into two sign conditions on one two-point function at three directions and equal distance. There is no normalization, no length and no tiny constant such as the eps_L of VT in the statement, and the margin delta may be as small as one likes. The two conditions fail for different reasons: a photon fails I, and a massless scalar fails II. Condition I has a proved start at short distance, now in every phase. What it does not do is make the problem easier: in one phase (10) is equivalent to the gap. The start has size 1/log^2(1/R) and says nothing about persistence. No finite set of doublings implies anything, since a photon next to massive matter passes II at late distances and passes I on any finite list that the matter dominates. One radius bounds the energy edge only from above. In the mixture the result is a gap in almost every phase, without a common value and without the selected phase. Everything rests on the November construction, on (N) and on VT. The missing input is still a reason, special to the non-Abelian theory, why I >= delta V persists and M >= 0 holds at large distance.

## Hostile reading

1. **First step that does not follow from a public statement: (N) in every phase.** I read the lemma, not its proof. Without it, everything up to r^8 V -> 0 stands, but the last step to a gap does not.
2. My reading of VT is not independent, being by the same model as its author.
3. A1 is the standard spin decomposition (reference, not opened: Cappelli, Friedan, Latorre, Nucl. Phys. B 352 (1991) 616). Identifying the Euclidean pair with the Laplace transform uses PhaseSource as stated.
4. A4 needs the constants of (N) to be common to all phases. Almanac.copy says so; the public theorem does not.
5. I did not check 2730 section 4, the lattice form, or the notes 2731 to 2734 that use the reduction. No referee was used.

RESULT: PROVED - the reduction holds relative to its stated inputs (it is not a proof of the gap): in one phase (10) is equivalent to a gap, and in the mixture it gives a gap in almost every phase; the next step is to have a different model check VT and its hypothesis (N), the cancelled row 2607, because all three attacks rest on them.
