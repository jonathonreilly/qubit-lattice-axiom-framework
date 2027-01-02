# P2 report: a new step for a stopped line (rows 1924-2440)

Author: Claude Opus 5.6 (subagent). Started 2026-12-23. Work file, added to as I go.

## 0. What I have read (updated as I go)
- work/pass3/P2_new_step.md, LINES.md, INPUTS.md (all).
- record/library/gap-obstruction-inventory.md (all), test-registry.md (all; the 424 candidate pointers only skimmed),
  gap-crux-skeleton-combined.md (all).
- Log rows (record/FINISH.md): see section 1.

## 1. Log rows and notes read (step 1)

Log rows read in `record/FINISH.md` (row = file line): 2080 (2165), 2100 (2185), 2206 (2292), 2214 (2300), 2216 (2302), 2237 (2323), 2252 (2338), 2261 (2347), 2271 (2357), 2279 (2365), 2280 (2366), 2281 (2367), 2287 (2373), 2291 (2377), 2295 (2381), 2299 (2385), 2300 (2386), 2309 (2395), 2315 (2401), 2319 (2405), 2321 (2407), 2322 (2408), 2330 (2416, cut), 2334 (2422), 2336 (2424, cut), 2431 (2539), 2434 (2542), 2437 (2545), 2441 (2549).
Notes read in part: gap-phi-engine-astra62.md, cmtel-wallrunning.md, gap-select-fable.md, gap-select-astra62.md, cmten-infrared-stress.md; run files T56 and B53 in the pieces listed in my working notes.

## 2. Rough candidates (step 2) and 3. kills (step 3)

Tests: U = compact U(1) at weak coupling; N = neutral spectator; S = scaling count at physical length; X = exact small case; T = deconfined/coexisting twin; R = the seed or the gap under another name; F = on file.

1. Reverse hypercontractivity of the slice transfer (method: Markov semigroups). At one fixed physical box: <f,P^t g> >= ||f||_p ||g||_q for p,q<1. KILLED R: with f=1+eps a, g=1-eps a it gives <a,Pa> <= (1-p) Var a, so the volume-uniform form is at least the neutral gap; the box form has constants exp(-C beta).
2. Hamiltonian truncation with a rigorous error (method: numerical spectral theory). KILLED S: overlap of the true vacuum with a truncated space is exp(-c (R/a)^3); energies are extensive in lattice units.
3. Temple-Lehmann lower bound for the first neutral level with an explicit trial vacuum. KILLED S: the variance of H in any trial state is about (R/a)^3 a^-2.
4. Ground-state representation + local gap threshold (Knabe, Gosset-Mozgunov). Doob form is frustration free. KILLED S/T: free fields have gap 1/L where finite-range frustration-free gapless models have at most C/L^2, so the ground-state density is long range (kernel |k|, r^-4) and "faster than r^-4" is correlation decay again; frozen exterior wells exp(-c beta) kill the box form.
5. Torus bootstrap (positivity in four directions, integer multiplicities, integer momenta, SL(4,Z), twist floors). KILLED T: Georgi-Glashow Coulomb phase and photons satisfy everything used.
6. Conformal bootstrap or anomaly matching to exclude an infrared conformal theory. KILLED T: Maxwell phase, same Z_2 one-form symmetry, no anomaly at theta=0.
7. a-theorem / averaged-null-energy sum rule as a finite budget. KILLED T: Maxwell^k with k<=2 fits in the budget.
8. Trace-anomaly sign eps>=3P. KILLED: QED has the opposite sign, so no soft proof; gives only boundedness of T^4-normalized pressure; SIGN is on file (F).
9. Topological charge sum rule (<q(x)q(0)><=0 for x != 0 by reflection positivity, chi_t>=0). KILLED: only a bound, only the 0^-+ channel.
10. Stochastic localization on links (Eldan; Chen-Eldan). KILLED T: the localized measure is a gauge theory in a frozen Nishimori Higgs field; the flow crosses the Higgs transition at time O(1).
11. Path in the hopping of a fundamental Higgs field (Fradkin-Shenker). KILLED T: transition at kappa_c>0 for large beta.
12. Neutral energies from charged ones by completeness of loops. KILLED T: critical endpoint of the fundamental-adjoint plaquette action has a massless scalar and a nonzero string tension.
13. Dual subadditive energies (quantitative homogenization). KILLED N: no gauge-invariant linear tilt; only the charged response is seen.
14. Gaussian domination with group-valued plaquette sources for neutral energies. KILLED X: second-order terms vanish by local gauge invariance unless the sources sit at the same base point.
15. Induced lattice action / Howe duality (Budczies-Zirnbauer) with horospherical convexity. KILLED: other action, universality unproved; Brascamp-Lieb only gives massless-type bounds.
16. Diamagnetic loss at every scale against T^8 X(T) >= c. KILLED T: N=4 SYM and every conformal gauge theory have fluctuating loops at all scales and exact T^-8.
17. Replica rotation as a soft move for the purity swap. KILLED X: only Gaussian measures have it; replica response is on file (row 2288).
18. Concavity of 1/g^2 in log D ("H_b(s)-b nondecreasing in b"). KILLED N/T: Georgi-Glashow Coulomb phase; charged only; integrated form on file (row 2312).
19. Lossy transport of the seed in beta (differential inequality for Phi_2). Alive after the first tests; see section 4.
20. Zero-free strip of the partition functions in complex beta + two-constants theorem. Alive after the first tests; see section 4.
21. Reduction of the neutral rest problem to the scalar channel by iterated abelian projections (cubic group is solvable). Alive after the first tests; see section 4.
22. Short list, one reason each: OSSS/switching lemma (needs monotone or random-current structure); spectral independence at block scale (= susceptibility, R); coupling from the past (= block mixing, R); parallel tempering (needs restricted gaps, R); non-gradient hydrodynamics (needs a linear conserved field); tensor renormalization near the trivial tensor (= exit, R); infrared defect gas in slack boxes (only renormalizes the marginal coupling).

## 4. Novelty checks (step 4)

### Candidate 20: KILLED, on file
The chain "no zeros near the real coupling axis => gap, with the rate given by harmonic measure" is `library/gap-zero-transport.md` (Theorem Z, Corollary A, Corollary B, Theorem ZB, Corollary 5') with its check `gap-zero-transport-check.md`, and `gap-zf-box-s.md` (node Z5, half-width pi/(2c) = 0.5836). The warning in Section 6 of `gap-zero-transport.md` says that on a periodic torus the scaling region can only be zero free in a tube of half-width pi/(4 c_a), because of winding sheets. With two constants this gives the rate kappa = 2 kappa_1 = 5.38, which is above the threshold 4.04 of IR-LOSSY, so the periodic version does not even feed Theorem T of the skeleton.

### Candidate 19: KILLED, on file
"Carry the seed along the coupling axis by a differential inequality" is the family F10 / architecture K2 of `library/gap-middle-arch-fable.md` (table line for F10, and "K2. Transport in the coupling on one periodic box"), with Theorem TR and (VIR_K) of row 708, (VIR-band) of row 1867 ("OPEN, five failed attacks on file"), the level form (Hellmann-Feynman) in `gap-vir-sc.md`, and the Gronwall form (NOCRIT-HF) in `gap-brainstorm-max.md`. The only addition of mine was that IR-LOSSY needs the slope below 4.04 and not the exact 2.692; that threshold is Theorem T of the skeleton, so it is on file as well. My inequality was the same open input with another left side.

### Candidate 21: survives the checks; it is a reduction, not a dynamical estimate
Not on file: searches for "octahedral", "cubic group", "hyperoctahedral", "point group", "signed permutation", "A_1", "scalar channel", "non-abelian symmetry", "solvable" in `record/library/`, `record/committee-Y/` and in the eight large run files found no projection of the neutral rest list on the invariants of the cube group. The closest text is T56 (2112), (2115), (2124), (2127), (2145)-(2147), (2846)-(2848), all for ABELIAN groups; (2145) asks for "a finite abelian symmetry group H_0 ... commuting with all spatial translations".

**Lemma NA (proved here by hand).** P a compact positive self-adjoint Markov operator on L^2 of a probability space, G a finite group of measure-preserving maps commuting with P, rho an irreducible representation of G of dimension d. Let w_{rho,1} >= w_{rho,2} >= ... be the eigenvalues of P on the rho part, one per copy of rho, and w_{1,j} those on the G-invariant functions (padded by zeros). Then for every k >= 1
    sum_{j<=k} (1 - w_{1,j}) <= 2 d sum_{i<=k d} (1 - w_{rho,i}).
Proof. h = k d. Take orthonormal f_{i,a} (i<=h, a<=d), f_{i,a}(g^-1 x) = sum_b f_{i,b}(x) rho(g)_{ba}, P f_{i,a} = w_{rho,i} f_{i,a}; M(x) = (f_{i,a}(x)), an h x d matrix with M(g^-1 x) = M(x) rho(g) and E[M M*] = d I_h. Put S = M M*/(sqrt(d) |M|), zero where M = 0 (|.| = Hilbert-Schmidt norm). S is G-invariant.
 (1) |M M*|^2 >= |M|^4/rank M >= |M|^4/d, so E|S|^2 >= E|M|^2/d^2 = h d/d^2 = k.
 (2) E|tr(A* S)|^2 <= E|A* M|^2/d = |A|^2, so R = sum_{ij} |S_ij><S_ij| satisfies 0 <= R <= I, has trace >= k and range in the invariant functions.
 (3) M -> M (x) conj(M)/|M| is sqrt(2)-Lipschitz (proof of T56 (2112)) and S is its contraction with the unit vector d^(-1/2) sum_a e_a (x) conj(e_a), so S is sqrt(2)-Lipschitz in M.
 (4) sum_{j<=k}(1-w_{1,j}) <= Tr((I-P)R) = (1/2) E|S(X)-S(Y)|^2 <= E|M(X)-M(Y)|^2 = 2 d sum_{i<=h}(1-w_{rho,i}), X, Y successive observations of the stationary chain. Fewer than h positive eigenvalues: with h' of them use k' = floor(h'/d); the k-k' <= h-h' missing terms on the left are paid by the h-h' terms on the right. QED.

**Consequence (scalar-rest reduction).** For the ground-state transform of the Wilson transfer on the spatial cube b^3 take G = translations, the 48 signed permutations of the axes and the electric centre cuts. Irreducible representations trivial on translations and cuts factor through the 48-element group; d <= 3 and the sum of the d is 20. So in box energies: if the rest neutral list has 60 (2m+1) levels at or below D, then the (m+1)-st level of the list invariant under ALL of G is at most 36 D. Also Tr(J_rho T^t) <= d^2 Tr(J_G T^t) because every shifted, rotated or flipped closing has a nonnegative integrand. With these two facts the proofs of T56 (2145) (rank bound k |H_0| replaced by 384 k for SU(2)) and (2846)/(2847) go through with other constants for the G-invariant list alone.

Checks run: `na_symmetry_test.py` (random reversible chains with S_3 and S_4 symmetry, 9 families; largest left/right ratio 0.558) and `z2_rest_test.py` (exact 2+1 dimensional Z_2 gauge theory on a 3x3 spatial torus, trivial flux, point group D4 with its 2-dimensional representation, 30 couplings, 5 times; largest ratio 0.4615). No violation.

### Correction and addition to candidate 21 (written after a second pass)
1. Count corrected. If the (k+1)-st weight of the G-invariant list tends to zero, Lemma NA with k+1 in place of k gives w_{rho,(k+1)d} -> 0 for every irreducible rho, so at most (k+1)d-1 copies of rho survive, hence fewer than (k+1) d^2 states. The representations of (centre cuts) x| (cube group) have sum d^2 = 8*48 = 384. So the surviving rank at zero momentum is below 384 (k+1) (I had written 384 k above). For the cube group alone 48 (2m+1) levels suffice in the statement with 36 D (I had written 60 (2m+1)): if every rho had at most (2m+1) d - 1 copies, the number of levels would be at most 48 (2m+1) - 20.
2. The record did consider this reduction, and left it open. `library/gap-channel-astra.md` (row 771, all 42 statements confirmed in row 776):
   L924: "Projection to zero momentum and $A_1^+$ is enough to prove the full even seed | **PROVED unjustified.** The omitted even channels in (13) are nonnegative and need upper bounds"
   L984: "A smaller unestimated set, such as only the lowest $0^{++}$ state | **OPEN; not justified by symmetry** | All omitted terms still need an upper bound."
   L991: "A claim that one irrep suffices must first provide the bound for its complement."
   Lemma NA is that bound for the complement at zero momentum. Its idea (keep the whole family of eigenfunctions in one vector, normalize pointwise, contract to the invariant part) is T56 (2112), written there for abelian groups in December; nobody took it back to row 771.
3. One number is enough (k = 1). With T56 (2127) or (2145), both unreviewed, for one cube of one physical size L with a bounded fold: if L times the lightest excited level that is flux free, at rest and invariant under the cube group exceeds a constant D (depending only on the fold bound), the gap follows. The other representations can hide at most a bounded number of slow levels, and those tests allow any bounded number.

Kill tests for the final statement. Compact U(1): the two-photon state of `gap-channel-astra.md` (33) lies in the tested list at every size, so the hypothesis fails there, as it must. Neutral spectator: its levels at rest force levels in the tested list (that is the lemma), so it cannot hide. Coexistence: a second phase is an invariant slow function, so it is in the list. Scaling count: the constants 384 and 36 do not depend on the spacing or on the size. Small cases: no violation found. "Seed under another name?": the CRITERION is equivalent to the gap, as A1-A3 are. The LEMMA is an unconditional theorem on the finite lattice. It removes every representation but one from what has to be estimated. It gives no estimate on the Wilson law.

### Three later candidates (added after the list of 22), all killed by hand
23. Necks: raise the coupling on two time slabs, so that asymptotic freedom shrinks the cross-section there and the small-volume gap makes each neck a projector on one neutral state (0 notes on a time-dependent coupling). KILLED R/S: the excess of the trace over the cut amplitudes equals the double integral of the covariance of two far slice actions, so its smallness is vacuum dominance again; and in box units the neck's own gap falls like g^(2/3), so it projects worse than the box it replaces. The unconditional bound from the pressure is only O(1).
24. Low states at rest generated from the constant function by slices with different couplings, so that only the response to a time-dependent coupling matters. KILLED T: true or not on a finite lattice, it is not uniform; in an infrared conformal phase the trace of the stress decouples, so the low states become invisible to it.
25. Count of levels at high box energy against the ultraviolet count, using that the tail bound T56 (2846) holds for all m. KILLED T: a hypothetical gapless phase has the same ultraviolet count, so the constant in (2846) can never beat it.
An extra twin that kills most soft ideas: SU(2) with enough massless matter to be infrared conformal. It is asymptotically free and non-abelian and has gapless neutral states, so a dynamical step must use the size of the beta function or the exact pure-gauge weight. (Recalled, not a theorem.)

## 5. Ranking (step 5)

**1. SCALAR-REST (the only survivor). A reduction, proved above, not an estimate.**
- Exact statement. (a) Lemma NA above: for every compact positive self-adjoint Markov operator P, every finite group G of measure-preserving maps commuting with P, every irreducible rho of dimension d and every k >= 1, sum_{j<=k}(1-w_{1,j}) <= 2d sum_{i<=kd}(1-w_{rho,i}). (b) For the SU(2) Wilson transfer on b^3 at every coupling and every b: if 48(2m+1) levels at zero momentum and trivial flux have box energy at most D, then the (m+1)-st level that is also invariant under the 48 symmetries of the cube has box energy at most 36 D. (c) Under the hypotheses of T56 (2127) with k = 1: for every A there is D(A) such that fold h(L) <= A and L E_2^S(L) >= D(A) at one physical size L give the gap, where E_2^S is the lightest excited level at rest that is flux free and cube invariant (the lattice 0++ level).
- Proof idea. Put a whole family of eigenfunctions of type rho into one matrix M(x), normalize pointwise, contract to the invariant matrix M M*/(sqrt(d)|M|). The Gram operator stays below 1, its trace stays at least k, and the map is sqrt(2)-Lipschitz, so the Dirichlet form gives (a). (b) is pigeonhole over the ten representations. (c) puts the rank bound 384(k+1) into the proofs of T56 (2145) and (2127).
- Lines continued. LINES.md "Neutral sector and thermal ledgers": 2299/2306, 2300/2307, 2319 (zero-momentum excess, `cmtem-spatial-trace.md` section 4, "The Wilson bound on the zero-momentum excess — NOT PROVED"), 2437/2441, and the neutral half (ii) of (FU) in 2241/2254 ("including multi-plaquette and parity-odd channels"). Outside this part: row 771.
- Why the recorded reason for stopping does not kill it. Row 771 stopped because "All omitted terms still need an upper bound". The lemma supplies that bound up to a bounded number of levels, and the later finite-rank tests (T56 (2074), (2127), (2145)) allow any bounded number.
- What a success gives. One number, on one cube of fixed physical size, instead of the whole neutral list at rest: condition A3 of INPUTS.md becomes weaker in its hypothesis.
- What is still missing. All of the dynamics: no lower bound on L E_2^S(L) for the Wilson law at any physical size; a check of T56 (2127), (2145) by somebody else, and of the inputs those proofs cite; the short-distance construction those proofs assume.
- Limits. It uses nothing special to a non-abelian group, so by the sheet's first obstacle it cannot be enough alone.

No second or third survivor.

(Order note: I printed the line count and the headings of `review.md` just before writing this section; its text was not read before this ranking was written. The survivor had been fixed in section 4 before that.)

### Final form of (b) and (c) (replaces the wording above where it differs)
(b) At a finite cutoff measure box energy as e = b (1 - w), w the one-step weight relative to the vacuum. Then (b) is exact at every b and every coupling: 48 (2m+1) flux-free levels at rest with e <= D force the (m+1)-st cube-invariant one to have e <= 36 D. For fixed energies e becomes the usual box energy as b grows.
(c) follows from T56 (2127) used as a black box with k = 76. Lemma NA with k = 2 gives E_2^S <= 4 d^2 E_{rho,2d} <= 36 E_{rho,2d}. So if E_2^S(L) >= 36 D(A,76), each rho has at most 2d-1 copies below D(A,76), together at most sum d(2d-1) = 76 levels (vacuum included), hence E^0_77(L) >= D(A,76), and with fold h(L) <= A (2127) applies. No step of that proof has to be changed. D(A,76) is not computed there. (2127) is unreviewed and conditional.

## 6. Comparison with `review.md` (step 6)
Read: L1-345 without L233-276, L672-759, and a keyword search of the whole file (scalar, 0++, cube/cubic group, one channel, row 771, (2112), (2124), (2127), (2145), at rest). Not read: the tests T1-T11 (L345-671), the table of all lines (L760-890), L891-938, except the search hits.
- It does not contain the scalar reduction, and does not mention row 771.
- It does contain the reason that applies to it. L22-25: every line near the crux ends at the seed or a condition that implies it, and "Several of these are good theorems about the seed (weaker constants, fewer boxes, one residue class of momenta instead of all). None names a way to prove it." The scalar reduction is one more theorem of this kind. I agree with that classification.
- It has reasons against my candidates 19 and 20 in other words: the slope bound B2 and leaf M3-C1 (coupling derivative of Phi), and the strip half-width 11/(6 pi) or, with the slack, 11/(9 pi) = 0.389 for zero-free regions; the torus version is expected to fail at half the width.

## 7. Verdict
NONE in the sense of the sheet: no candidate supplies, or names a way to, the missing estimate. One proved side result is worth keeping (SCALAR-REST). It closes the item that row 771 left "OPEN; not justified by symmetry" up to a bounded number of levels, and weakens condition A3.

## 8. What was not done or not read
- No second reader for Lemma NA. The numerical checks are floating point on small chains.
- T56 (2127), (2145), (2846) and the inputs they cite were read as statements and in part as proofs, not checked.
- Log rows not read: 2203, 2238, 2239, 2245, 2262, 2274, 2289, 2297, 2301, 2417, 2420, 2432, 2433 and most rows outside my choice of about thirty. The large run files were searched by keyword and read only at the places cited. `ym4d-plan-*`, `ym4d-opus56-free` and `_astra-thread` were searched for the scalar reduction only by one group of phrases.
- Web: two searches in mode "standard"; neither gave a usable tool, and nothing from them is used.

## 9. Addition after a full search of `_astra-thread` (written last; it corrects sections 4, 5, 7 and 8 where they differ)

### 9.1 "Not on file" was too strong: the restriction to the scalar channel at rest IS on file, for another conclusion
All in `_astra-thread/research/mass-gap/ym4d-20261215/followup/` (F below), checked at the lines given:
- F`neutral110full.md` (NS110a, 20 December): two phases have equal means, so the vacuum is simple, if 2 eta/g_0 < 1 with a strict margin. L14: "The only loss $g_0$ used here is the infimum of the unit quadratic form of $I-R$ on the **zero momentum, cubic invariant, gauge and flat neutral** subspace orthogonal to constants." L23: "... while dropping all other neutral symmetry sectors from its comparison. No loss or pressure bound at physical scaling is proved here." Its forerunner F`neutral110.md` (NS110) L32: "Only the cubic scalar and three nonzero momentum orbits occur." The handoff F`sources110-slow.md` L86 says the two notes "successively reduce the required symmetry sectors to the single neutral scalar", and `_astra-thread/.claude/science/physics-loops/ym4d-gap-20261215/parts/gap--slow-sectors.md` L300 repeats it.
- F`physical16.md` (15 December, conditional on a passing seed): for a bounded local reading minus its average over the signed permutations of the four axes the inverse first moment of the energy is finite, (H16.1). L84: "Even within the covered sector a finite inverse moment permits arbitrarily low positive energies." F`scalar16.md` (S16.1): the first moment of momentum over energy is finite for every such reading, scalar ones included.
What these do not contain: a statement on the GAP (their conclusions are a simple vacuum, and no atom at zero energy outside the scalar), and a comparison of whole lists of levels between representations. The method is different (entropy of a glued extension; diagonal reflections). I found no text in the record that carries T56 (2112)/(2115) over to a non-abelian symmetry group; T56 L107 and L37209 ff. say "abelian". So the new part of candidate 21 is smaller than section 4 claims: the lemma, and with it the scalar channel for the GAP criterion. Nobody estimated g_0 after 20 December as far as my searches show.

### 9.2 The lemma in its final form (sharper than sections 4 and 5)
**Lemma NA.** P compact positive self-adjoint Markov operator on L^2 of a probability space; G a finite group, abelian or not, of measure-preserving maps commuting with P; rho irreducible of dimension d; w_{rho,i} the eigenvalues of P on the rho part, one per copy, w_{1,j} those on the invariant functions, both decreasing, padded by zeros. For every h >= 1, with q = floor(h/d) and r = h/d - q,
    sum_{j<=q} (1-w_{1,j}) + r (1-w_{1,q+1}) <= 2 sum_{i<=h} (1-w_{rho,i}).
In particular (h = kd+1) for every k >= 1: 1-w_{1,k+1} <= 2 d sum_{i<=kd+1} (1-w_{rho,i}).
Proof. As in section 4 with these changes. M is h x d, E|M|^2 = hd, S = M M*/(sqrt(d)|M|), so E|S|^2 >= E|M|^2/d^2 = h/d, and R = sum |S_ij><S_ij| has 0 <= R <= I and trace >= h/d on the invariant functions; the least value of Tr((I-P)R) under these conditions is the left side. New: F(M) = M M*/|M| itself is sqrt(2)-Lipschitz, so S is sqrt(2/d)-Lipschitz and the factor d of section 4 disappears. To see it take |M| = 1, M = diag(s_1,...) by the singular value decomposition, p_i = s_i^2, N any direction, x_i = Re N_ii, t = sum s_i x_i. The derivative has off-diagonal entries N_ij s_j + conj(N_ji) s_i, whose squares add up to at most 2 sum_{i != j} |N_ij|^2, and diagonal entries s_i(2 x_i - t s_i). The squared norm of the diagonal part is at most the top eigenvalue of 4 diag(p) - 3 p p^T times |x|^2. That eigenvalue is <= 2: clear if all p_i <= 1/2; if p_1 = 1/2 + u, then diag(2-4p_i) + 3 p p^T has one negative diagonal term, and it is >= 0 because 1 + 3 sum p_i^2/(2-4p_i) <= 1 + 3 [(1/2-u)^2 - (1/2+u)^2]/(4u) = -1/2 < 0 (convexity of p^2/(2-4p) for the others). Segments through M = 0 are covered by |F(M)| = |M M*|/|M| <= |M|. QED.
The number of copies is right: if G permutes |G| wells freely, all |G| levels can be as low as one likes and the constant is the only invariant function.

Consequences (they replace the constants 2d, 36, 76, 384(k+1) used before; the old statements stay true).
(a) T56 (2115) holds for every finite symmetry group G, abelian or not, with the same number m = k|G|. Proof: N <= |G| N_0 as there, because every Tr U_g P^n >= 0. If the (k+1)-st invariant weight at time n tends to zero, the lemma gives w_{rho,kd+1}^n -> 0, so at most kd copies, that is k d^2 levels, survive for each rho, together k|G|. The rest of that proof is unchanged. This allows the group generated by the electric cuts and the cube symmetries (8 * 48 = 384 elements) without any continuum hypothesis beyond those of (2115).
(b) SU(2) Wilson transfer on b^3, every coupling and every b, e = b(1-w): if more than 48 flux-free levels at rest have e <= D, then the lightest excited one that is also invariant under the 48 symmetries of the cube has e <= 24 D. (Sum of d^2 = 48; 2d(d+1) <= 24.)
(c) With T56 (2127) as a black box, k = 48: fold h(L) <= A and L E_2^S(L) >= 24 D(A,48) at one physical size L give the gap, E_2^S the lightest excited level that is flux free, at rest and cube invariant. (2127) is conditional and unreviewed.

### 9.3 Checks
`na_constant_test.py`/`.log`: largest derivative norm of F at 2100 matrices 1.414214, top eigenvalue of 4 diag(p) - 3 p p^T at most 2.000000, and the two earlier tests repeated with the constant 2: largest ratios 0.5581 (chains) and 0.4615 (Z_2 theory). `na_fraction_test.py`/`.log`: the form with any number of copies, largest ratios 0.5581 and 0.4000; and the free orbit of S_3, six low levels with one invariant. No violation. Run time 6 s and 2 s.
One web search (mode "standard") for a published version of the lemma: only general papers on symmetry of reversible chains, nothing with this statement.

### 9.4 Verdict, unchanged
NONE in the sense of the sheet. The lemma is an unconditional theorem and is new to the record as far as I could search, but it holds for any symmetric chain, compact U(1) included, so it cannot be a step towards the missing estimate. It only says which number is enough. That number (the lightest neutral scalar level at rest against 1/L) has no lower bound in sight, and the criterion is equivalent to the gap, as A1-A3 are.

### 9.5 Conduct
One search in `_astra-thread` ran longer than 120 s and was moved to the background by the tool itself; I stopped it at once and used a smaller search. Its output file lies in the tool's own folder outside this one. To find the path of the Python with numpy I looked into the log of my own session, which is outside this folder. No existing file was changed by me; new files only in `work/pass3/P2/`.
Not read in `_astra-thread`: everything except the notes named in 9.1, F`band107.md`, F`cylinder110.md`, F`scalar33.md`, F`tensor34.md`, F`score34.md`, F`scalar85.md`, F`multiplicity16.md`, F`multiplicity154i.md`, F`alpoge28.md` (each in part) and lines found by keyword.

Two corrections to section 9: the abelian hypothesis of T56 (2115) stands at L37211 (not L37209). In 9.4 read "so by the first obstacle of the sheet it cannot be enough by itself" for "so it cannot be a step towards the missing estimate".
Addition to 9.5: by mistake I also ran one `git status` in this folder, against the rule "No git". It printed nothing and changed nothing (the folder is not a repository).
