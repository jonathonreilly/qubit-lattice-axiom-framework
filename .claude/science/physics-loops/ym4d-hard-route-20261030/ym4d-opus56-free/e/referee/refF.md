# Referee F: Section 4.3 (Theorem FL, Corollaries N and C, the table, the remarks)

Text refereed: work/referee/sec4-3-as-refereed.md. "Line n" means a line of that file (it has 144 lines). Sections 1 to 9 are about that frozen copy. The present attack.md already contains most of the corrections; Section 10 checks its new wording. Context: attack-as-refereed-F.md.
I did not read the reports of the other referees of this document (refA to refE). Scripts and outputs: work/referee/refF_*.

## 0. Verdict in short

| Item | Verdict |
|---|---|
| Theorem FL, steps (0) to (8) | **HOLDS.** Every step re-derived by hand. Three small repairs of wording (1.2) |
| The Wilson partition function is a torus array | **HOLDS** |
| Corollary N | **HOLDS.** Re-derived; tested on random chains |
| Corollary C | **HOLDS**, given the inputs it names. Re-derived; repairs of notation only (3.2) |
| "What this changes in the crux" | **HOLDS AFTER CORRECTION**: for m = 1 the test is not weaker than the inequality in the brief; (FL-crux) does not name the couplings and the sides P (4.1, 4.2) |
| U(1) test | **HOLDS** (numbers recomputed independently) |
| Ceilings | Numbers right, paragraph **HOLDS AFTER CORRECTION**: there are ceilings lower by factors 6, 100, 10^5, 10^12 (4.4) |
| Table and the text around it | **HOLDS AFTER CORRECTION**: one wrong "checked by", one outdated "not computed"; the closest earlier statement and the explicit tests on the same box are missing (5) |
| Attempts to break Theorem FL | none succeeded (6) |

No step FAILS.

## 1. Theorem FL

### 1.1 Step by step (all re-derived by me, not only read)

- **Setting (lines 22 to 31).** exp(beta Re chi) is a positive definite function on the group, the gauge average is a projection that commutes with the time kernel, and
  the spatial half weights are multiplications. So the transfer operator is >= 0, trace class (continuous kernel, compact space), with strictly positive kernel. The isotropic action gives the symmetry.
  Sides >= 3 avoid double plaquettes. For the action beta sum_p (1 - Re chi/d), log Z/V >= -12 beta (six plaquettes per site, 0 <= 1 - Re chi/d <= 2). The traces at t >= 3 determine the lists, so lam_j(B) does not depend on the axis called time and is symmetric in B. HOLDS.
- **(0)** HOLDS. inf c(B) = f follows from c(B) >= f and log Z/V >= c(B); the cube statement from monotonicity.
- **(1)** HOLDS. (If some e_l(x) = 0 with l <= m the tail is 0.)
- **(2)** HOLDS. The degree of q is less than the number of distinct non-zero z, so at most D - 1. The j-th Newton coefficient is binom(h-r, j) xi^{h-r-j} with h - r >= D > j, so it is at most (1+h)^j, for real h as well.
  sum |q_l| <= D 2^D (1+h)^{D-1}. The restriction h >= M is really needed: for non-integral h between r and r+D-1 there is no bound at all (two nodes of size 10^-12, h = r + 1/2: factor 4*10^5). The text never uses such h.
- **(3)** HOLDS.
- **(4)** HOLDS. Hypothesis used at l = i <= r (for the tails) and at l = h = r,...,r+D-1 <= M-1 (for G). The count m(m+1)^{r-1} <= D is right. v_2, v_3 may be real, which (7) needs.
- **(5)** HOLDS. (1+H)^D d <= C d^{1/2} with gamma = 1/(2D). Three rounds, so three constants K, all depending on m only. M >= 6, so v = (2,2,2) is in the grid.
- **(6)** HOLDS. The factor exp(16 a^4 (c_a - c_{2a}) v_1v_2v_3) is right.
- **(7)** HOLDS after a trivial repair, see 1.2 (a). This is the first place where the text as written needs one. One may take c = (log 2)/(4D) in (i) and c = (log 2)/(2Mr) in (ii), so c does not depend on R_0. The ratios B_i/a_j are real numbers >= M: this is
  why M a_j <= L is needed, and it is what the text has.
- **(8)** HOLDS, also when the array changes with n.
  - The only input on the array is the fold bound A, which depends on m alone. The bound on inf log Z/V of the single arrays is not used.
  - b = 2n makes 1/2 a grid point; the side n >= 3 is admissible.
  - Lower bound of F_b: F_b(s,.) >= (2s-1) F_b(1,.) - 2(s-1) F_b(1/2,.), used four times, with F_b(1/2,.) <= AV. Slopes are bounded, so Arzela-Ascoli applies.
  - The trace at t = 1/2 is only bounded, not convergent: mass can be lost exactly there. (Example with loss: Z = prod_i (1+e^{-E L_i})^{V/L_i} with 8n^3 e^{-En} fixed.) The text claims convergence for t > 1/2 only, which is right, and
    the open interval is enough.
  - Order nu(t): A(t,.) is analytic on the connected interval (1/2,infty) and not identically 0, so its zero at s_0 has finite order; analyticity below 1 matters when s_0 = 1. A > 0 for s slightly above s_0. log A(t,s) is convex in t and is divided by log(s-s_0) < 0, so nu is concave; concave,
    finite and integer-valued on (1,infty) means constant; nu(2t) >= 2 nu(t) then forces nu = 0. Correct.
  - End: the identity y_i(v) = x_{b,i}(v) x_{b,1}(1,1,1)^{-v_1v_2v_3} is right, and x_1(1,1,1) > 0 because Z_*(1,1,1,1) = 1.

### 1.2 Repairs of wording (no mathematics changes)

(a) Line 72. (5) may be used only with d <= d_m, but 2^{-2^k} may exceed d_m for the first few k. Replace the first two sentences after the heading by:

> Let also eps_m <= d_m and K_m eps_m <= 1/2, and a_j = 2^j a. Then delta_{a_j} <= min(eps_m, 2^{-2^j}). By (0) and by (5) at the scales a_k with d = min(eps_m, 2^{-2^k}), c_{a_j} - f = ...

(b) Line 38, last sentence: "So on every large box **whose sides are at most R_0 times the shortest one** at most m levels lie below an energy of order 1/n."

(c) Line 82: "Let B in [1,infty)^3, and let grid points B_b **in [1,infty)^3** tend to B." (With a side below 1 the bound at t = 1/2 is not covered.)

## 2. Corollary N: HOLDS

Re-derived: Theta keeps lengths and has |Theta(u)-Theta(u')|^2 <= 2|u-u'|^2 (radial part, angular part times rho rho', and 1-|z|^2 <= 2(1-Re z)); invariance also for complex characters; R = J J* with ||J|| <= 1 because E u u* = 1 (this uses
exactly q orthonormal functions in one character); Tr R = q; Ky Fan inside the invariant functions; the factor 1/2 in the Dirichlet form; the padding case; N <= |H| N_0 by positivity of the twisted traces; w^n -> 0 if and only if n(1-w) -> infty; the sum of squares outside the k|H| retained levels; fold <= 2 log N.
It is true that (8) uses nothing else after its first item.

Tests (refF_chain): 545 random reversible chains with symmetry Z2, Z3, Z4, Z2xZ2, Z2^3, Z6, free and non-free actions, about 18,500 pairs (chi, q): left/right in the claim is at most 0.534. For a product of d slow two-state chains and q = d it is (d-1)/d. So the factor 2 cannot be lowered.
R was built explicitly in 60 cases: largest eigenvalue 1.000000, Tr R = q, Tr PR <= sum_{j<=q} w_{0,j} up to 10^-15.
On the ordered 2D Ising model (k = 1, |H| = 2) e_2(v) of the even sector and e_3 of the full list go to 0 together while e_2 of the full list goes to 1/4, as the corollary says (refF_sums).

## 3. Corollary C: HOLDS given the stated inputs

### 3.1 What I checked

- *P and a.* (ii) with L = P/a and 2n in the role of a gives sum_{i>m} e^{-PE_i/2} <= C' e^{-cP/(2na)} for P >= 2C'na. As na <= R this tends to 0, and E_i >= c/(2R) for i > m and large P. In the lattice of the release all four periods are equal (WilsonLattice.lean), so the time extent is P, as the proof assumes.
- *Reflection.* The release has exact lattice reflection positivity with an adjoint for each insertion (LatticeFields.lean). G(t) is the two-point function with that adjoint in one place. Fine.
- *Outer levels.* The exponents are right: P/2 + (P-2t'-2s)/2 = P-t'-s, and Tr T^{P-2t'-2s} Y^2 = Tr T^{P-2t'-s} X_t T^s X_t, total time P. Four insertions at times 0, t, t+s, 2t+s (up to the slab widths) at one point of space: distinct, inside the period for large P. The public
  theorem asks for injective configurations only (Geometry.lean, "separated"). Tested on 3000 random matrices.
- *Inner levels, weak limit, uniqueness of Laplace transforms:* correct. e^{t'E_i} -> 1 for i in I is used silently and is true.
- *No atoms.* The planes meet at k^1 = E tanh(theta/2); the projections of psi for different theta are orthogonal, so at most countably many are non-zero. Correct.
- *Almost every to every sector:* characterContinuity and fullSupport (CorrelationHierarchy.lean) give it. *(V):* R^{4-L} sup_{E>=g} C(1+E)^d E^{-L} -> 0 because L > max(4,d). The constants are common to the sectors (Almanac.copy in YM/EveryPhase/Pack.lean).
- *The parenthesis on run 2456:* (2076) and (BN.4) say what is stated.

### 3.2 Notation and one missing word

- `a` is 2n in Theorem FL and the spacing here; `R` is the bound on na, the R of Theorem VT and the side in p(T); `P` is an operator in Corollary N and a side here. Rename at least the bound: "with na <= rho", "g > 0 that depends only on m and rho".
- Line 111: "for arbitrarily large sides P of its sequence, and for each of them for arbitrarily small spacings a **of its sequence**".
- Line 114: "close to their limits" is needed for all t > t_1 on one subsequence. Say: "Fix a countable dense set of times. For the j-th side P take a so small that the two- and four-point functions at the first j times are within 1/j of their limits a -> 0."

## 4. The paragraphs after Corollary C

### 4.1 "a strictly weaker one" (line 133): HOLDS AFTER CORRECTION

Right: Phi(D) <= 1/100 implies the test with m = 1 at a fixed multiple of D. Right: k exact vacua pass the test with m = k and have Phi = 15 log k.

Not said, and it matters: **for m = 1 nothing is gained.**
- e_2(w) = (1 - sum w_i^2)/2 = (1 - e^{-phi})/2, so for m = 1 the test is the fold test (E3) = (E1) of 4.2, the second row of the table in 4.3.
- By (ii) with m = 1 and the bound for T^4 (c(T,T,T) - f) in (7), F(T;T^3) = T^4 (c(T,T,T) - f) + log sum_j (lam_j/lam_1)^T <= C e^{-cT/a}. So Phi(T) <= 16 F(T;T^3) <= 1/100 as soon as T >= C''a. The test with m = 1 and Phi <= 1/100 are equivalent up to a fixed factor in the size.

So the weakening is only in m >= 2 (several vacua, or a bounded number of light levels), and "strictly" is proved for torus arrays, not for Wilson SU(2). Also, for m = 1 explicit constants are on file: phi <= 1/100 for n >= 3 (row 2431) gives eta_1 = 0.0049, and phi <= 1/25.8 for even n >= 64 (critic141.md, section 2, quoted in 2.2 of the document) gives 0.019.

Corrected text for the last two sentences of the paragraph (line 133):

> The converse fails for m >= 2: for k degenerate vacua, Z = k e^{fV}, the test with m = k holds at every scale, while Phi = 15 log k at every scale. For m = 1 the test is the fold test (E3), since e_2(w) = (1 - e^{-phi})/2, and by (ii) and (7) it is equivalent to Phi <= 1/100 up to a fixed factor in the size.
> So, as a condition on torus arrays, the inequality in the brief can be replaced by a strictly weaker one, and what is gained is that several vacua, or a bounded number of light levels, are allowed:

### 4.2 (FL-crux) (line 135): HOLDS AFTER CORRECTION

The text does not say at which couplings. Corollary C needs those of the construction, beta(a,P), and arbitrarily large sides P. (n >= N_m is automatic when na is fixed and a -> 0.) Corrected text:

> **(FL-crux)** For one m and one physical size rho: for arbitrarily large sides P of the construction, and for each of them for arbitrarily small spacing a, there is n >= N_m with na <= rho such that at the coupling beta(a,P) all but a fraction kappa_m of the partition function of the box n x (2n)^3 is carried by m levels. Here kappa_m > 0 depends only on m. By Corollary N ...

The parenthesis in line 137 is right.

### 4.3 U(1) test (line 139): HOLDS

My own program (refF_ceilings, 90 digits) gives 0.42838, 0.11244, 2.9989e-3, 1.9971e-7. "Larger with them" is rigorous: the distribution is a product, and draws that differ in one factor differ.

### 4.4 Ceilings (line 141): HOLDS AFTER CORRECTION

The Weyl numbers are right (0.46492, 0.13718, 4.8538e-3, 6.1564e-7; probabilities 0.930, 0.823, 0.582, 0.223). But they are far from the best ceilings, and the last sentence misleads.

**(a) A better array (new, proof below).** The levels of Proposition W come in sixteens: w_k depends only on the |k_i + 1/2|, each of these values belongs to two k_i, so every level occurs for 8 vectors k, and there are two species. Hence

  e^{F*/16} = e^{-T E_0/16} prod_{k in N_0^3} (1 + e^{-T w_k}),

the trace over a fermionic Fock space with one mode for each k in N_0^3. F*/16 is symmetric because F* is. So **F*/16 is a torus datum too**, with simple top, scale invariant, with the same gap pi sqrt(3)/D on a cube and with T^3 p(T) = 7 pi^2/5760 > 0. It violates (i) and (ii). An exact lattice version on integer sides is

  Z(L) = prod_{0 <= j_i < L_i} sum_i (2 - 2 cos(pi (j_i + 1/2)/L_i)),

because prod_{0<=j<T} (2 cosh E - 2 cos(pi (j+1/2)/T)) = 2 cosh(TE): for each axis Z = prod_k (e^{TE_k} + e^{-TE_k}). Checked numerically in all four directions of non-cubic boxes, for the datum and for the lattice array.

**(b) m+1 exact vacua,** Z = (m+1) e^{fV}, violate (ii), though not (i). For them e_{m+1}(w) = (m+1)^{-(m+1)}. So the vacua do give a ceiling for each m, once there are m + 1 of them.

| m | 1 | 2 | 4 | 8 |
|---|---|---|---|---|
| Weyl (text) | 0.465 | 0.137 | 4.9e-3 | 6.2e-7 |
| m+1 vacua | 0.25 | 0.037 | 3.2e-4 | 2.6e-9 |
| **F*/16** | **0.0765** | **1.36e-3** | **5.18e-8** | **3.9e-19** |
| F*/16: probability that m+1 draws differ | 0.153 | 8.2e-3 | 6.2e-6 | 1.4e-13 |
| F*/16: fraction of Z beyond m levels | 0.0817 | 0.0213 | 0.0112 | 0.0033 |

The last row bounds kappa_m in (FL-crux) from above. More levels allowed means a smaller fraction allowed.

Corrected text:

> *Ceilings.* The levels of Proposition W come in sixteens (w_k depends only on the |k_i + 1/2|, and there are two species), so F*/16 is a torus datum as well: the trace over one fermion mode for each k in N_0^3. It is scale invariant and gapless. Its values at aspect 2 show that eta_m must be below 0.0765, 1.4e-3, 5.2e-8, 3.9e-19 for m = 1, 2, 4, 8, and kappa_m in (FL-crux) below 0.082, 0.021, 0.011, 0.0033.
> (Proposition W itself gives 0.465, 0.137, 4.9e-3, 6.2e-7. The array of m+1 exact vacua violates (ii), not (i), and gives (m+1)^{-(m+1)}.)

*Consequence outside my brief (Section 4.2).* With F*/16 the ceilings of 4.2 become (E0) 0.433, (E1) and (E3) 0.166, (E2) 0.0890, (E4) 0.0399, S(b;b^3) 0.00443. They beat the two-vacua values in every row, and for S(a;(ra)^3) up to r = 3.88. So the sentences "For (E1) to (E4) the two-vacua value stays the better one" and "up to about 1.65" need a change, and the factor 1.5 in the GUIDE on
sizes should be recomputed. No criterion on file is contradicted (thresholds 0.01; 0.01, 1/18, 0.064; 0.02; 1/120), and (E3) is within a factor 2.6 of its ceiling. I found no earlier mention of this datum in the record.

### 4.5 "What it does not do" (line 143): HOLDS

Add after "are not computed": "(for m = 1 explicit values are on file, see 2.2 and 4.2; for the states without electric flux see opus56-free-b.md, section 10)". The constant exp(-e^{Cm}) is (434) of run 2453 and is quoted correctly.

## 5. The table (lines 6 to 16) and the text around it

I opened every cited line. All line numbers are right.

| Row | Verdict |
|---|---|
| brief, S1a, S1b, S12 | HOLDS. S12 is a kernel theorem |
| run 2456, (2036), (2044) | HOLDS. (2036) itself is for large n; "every n >= 12" is Experiment CCCII, where (2044) is. The Lean files cover arithmetic only, as stated |
| S1c, row 2281 | HOLDS (also 4 divides n). Row 2297 says "HOLDS WITH CORRECTION" |
| run 2453, Theorems 142, 144 | HOLDS as a quotation. But see (c) |
| Theorem 499; row 2466, (61) | HOLDS |
| Theorem 1204 | **"rows 2468, 2475" is wrong**, see (a) |
| joint9.md | HOLDS as a quotation; **"not computed" is out of date**: eta = 1/640 for even n, see (b) |
| run 2456, (2064)-(2074) and (2112)-(2115) | HOLDS |

FINISH.md indeed does not mention these results of run 2456 (row 2456 records launch and stop only), and lines 88 to 95 of the skeleton do not contain them.

(a) **Theorem 1204.** Row 2475 takes Theorems 1204 and 1207 as given ("CITED (given as checked)", check-cube-link-equivalence-carbon.md, line 120; also lines 8 and 17). Only row 2468 checks 1204, and its verdict is HOLDS AFTER CORRECTION: add s_0/8 > Q, and read Z in (2567) as the bulk-subtracted limit. Entry: "row 2468 (holds after correction)".

(b) **joint9.** "Absolute, not computed" is right for that file, but explicit constants are in the same folder (followup/, 21 December): critic137.md (1), u <= 2^{-30} n; single138.md (1), 2^{-17} n; period140p.md (1), n/30000; and **scalar140p.md (1): n even, 4 <= M <= n/640, theta(M;n^3) <= 1/4**, with a neutral gap on every cube of side at least 4n.
I read the statements, not the proofs, and found no check of them. Entry: "eta = 1/640 for n even (scalar140p.md); not computed in joint9.md itself".

(c) **The closest earlier statement is missing: Theorem 479 of run 2453** (build.md, line 16633, with the remark at line 16642). On **one cube** of side N it asks for M(x;N^3) <= B at one time 3 <= x <= (1-eta)N and for mu_{r+1}(N^3)^N <= eps (or: a small probability that r+1 draws at time N are all different), and gives (428), hence the conclusion of Theorem 142 on all larger cubes.
The test of Theorem FL implies these hypotheses: take N = 2n, x = n, r = m. If e_{m+1}(w) is small then sum_{i>m} w_i <= 1/2, so M(n;(2n)^3) = 1/w_1 <= 2m, and mu_{m+1}(N^3)^N = (w_{m+1}/w_1)^2 <= 4 m^2 e_{m+1}(w)^{2/(m+1)} is small.
So (ii) for cubes (with exponent L in place of L/2, which is enough for Corollary C) follows from Theorems 479 and 142, and with Theorem 144 the continuum statement, without run 2456. What (2064)-(2074) and Theorem FL add is (i), boxes of bounded shape, and another proof.
The device in (8), the integer order of a zero that must grow with the time, is in Lemma 478 there (line 16602) and in CCCIV.1 of run 2456.

I re-derived (105), Lemmas 140, 141 and 478 and Theorems 142 and 479 by hand. **They hold.** So (ii) on cubes, the part of Theorem FL that Corollary C needs, has a second proof. It uses similar tools in another arrangement: the true top eigenvalue as normalisation, so no step (5), and compactness in one side at a time. I found no other check of Theorem 479; the Astra thread names it as the earlier one-cube criterion (parts/one-box.md, line 3; parts/cube.md, line 69). Proposed row:

> | run 2453, Theorem 479 (line 16633) | on **one** cube of side N: at most B active levels at one time x <= (1-eta)N, and the part beyond r levels at time N small. The test of Theorem FL implies this (N = 2n, x = n, B = 2m) | exists for each r, B, eta | referee F (refF.md, 5 (c)) |

(d) **Explicit tests on the same box n x (2n)^3 are not mentioned,** though the author's own files have them. They qualify "They look the most convenient to me" (line 18).
- *One level, all states:* (E1) of 4.2 (phi <= 1/100, n >= 3) and critic141.md, section 2 (phi <= 1/25.8, even n >= 64; quoted in 2.2). This is the test of Theorem FL with m = 1.
- *States without electric flux:* opus56-free-b.md, section 10. Proposition 10 there: 2 max_j log N_j(D,(2D)^3) - log N(2D) <= 1/300 for one D >= 3 gives a neutral gap, N_j the neutral trace with axis j as time. For M >= 64 also BC/A - 1 <= 1/122, after critic142.md, orientation141.md and critic141.md, whose relevant parts were checked there (section 11).
  These are the case k = 1 of Corollary N with explicit constants, but they need the neutral trace with a long side as time too; Corollary N needs only the short side. A reference belongs after the last sentence of the statement of Corollary N (line 93).
- *Several levels, one cube, no top eigenvalue:* row 2466, (22) and (63) (solution.md, lines 801 and 1692), d R (1+log R)^L < c with d and R from three partition functions; run 2453, Theorem 146 with (438) (line 7253), superseded by Theorem 499; (C1) in followup/polynomial.md, D <= (2H)^{-A}, which replaces (P4) of parts/one-box.md.
  The number of levels is not fixed in advance there. The constants are absolute and not computed. Row 2475 lists (22) and (63) as not used in what it checks; I found no other check of them.

So what Theorem FL and Corollary N add to the record's tests is: any fixed number of levels at aspect 2 (shared with Theorem 479), and one time direction for the states without flux.

*Credit otherwise.* I found nothing claimed as new that is in the sources. Lines 19 and 20 credit the ideas to the record, correctly: run 2456 has the same D, M, gamma, delta_a (CCCVII), the constancy of the rank with the concave integer order (CCCIV.1), the compactness from one fold (CCCIV.2), the one-box statement (CCCVIII) and Corollary N (CCCXV).
The outer-level estimate and the lemma without atoms are in Theorem 144 and Lemma 143 of run 2453, and the title of Corollary C names Theorem 144. The reading of e_{m+1}(w) as a collision probability is also in run 2453 (after (430)); one could say so.

## 6. Attempts to break the theorem (floating point, not proofs)

- **2D Ising** (refF_ising; Kaufman's formula in 80 digits, checked against brute force on five sizes; the 2D analogue has the same proof). Steps (4), (5), (6) for m = 1 (D = 4, M = 6) and m = 2 (D = 27, M = 30) (5 couplings with a = 3, 5, 8 for m = 1; 8 couplings with a = 3, 4 for m = 2): e_r(y(h))/delta_a <= 4.0 for integral and non-integral h up to 4M; max(-log y_1)/delta_a^gamma <= 1.8 (m = 1), 8.2 (m = 2); delta_{2a}/delta_a^2 <= 6.
  At K_c: e_2(w) -> 0.272 and T p(T) -> pi/12 at every scale. Off K_c, whenever e_{m+1}(w) becomes small the pressure decays exponentially from that scale on.
- **4D, exact** (refF_4d): the determinant array of 4.4 with a mass, mu n fixed while n = 3, 5, 8 (arrays that change with n), m = 1, full grid {1,...,6}^3. mu n = 0: e_2(w) = 0.088, 0.080, 0.078, delta_a stays at 0.135. mu n = 2: e_2(w) = 0.020, 0.016, 0.014, delta_a = 0.020, 0.017, 0.016, delta_{2a} about 2*10^-5 (n = 3, 5).
  (Entries T^4 dc below about 10^-5 in the output are rounding noise.) Conclusion (ii) on boxes of shape 1:1:3, 1:2:3, 1:3:3 has the predicted exponential decay (refF_tower).
- **False vacua and coexistence** (refF_sums): e^{sV} Z_1 + Z_2 with s tuned at the scale n, and 40,000 random sums and products of near-critical blocks and exact vacua in 2D, n = 4 to 10. Take the arrays whose e_{m+1}(w_n) is below the value of the minimal gapless array (the 2D analogue of F*/16) at the same n:
  5143, 4631, 3760, 2263 of the second 20,000 for m = 1, 2, 3, 4. In all of them e_{m+1}(w_{2n}) < e_{m+1}(w_n) (largest ratios 0.999, 0.980, 0.951, 0.888). Below half of that value the ratio is at most 0.22 at 2n and 0.006 at 4n. For m = 1, e_2(w_{2n}) <= 1.6 e_2(w_n)^2 once 10^-6 < e_2(w_n) < 10^-2. So no candidate for a counterexample.
  A phase that dominates later cannot hide: log Z/V >= f holds at every size.
- **Towers of low levels** (refF_tower): free compact scalar in 4D with the stiffness chosen freely at each scale. The minimum over the stiffness of e_{m+1}(w) is 0.45, 0.12, 3.4e-3, 1.8e-7.
- **Lemmas (1), (2)** on random lists and nodes, real exponents, 120 digits (refF_steps): all bounds hold; the worst constant in (2) is half of the bound.
- **q = 3 Potts in 2D, exact** (refF_potts; interacting, not free fermions): full traces on n x 2n for n = 3, 4, 5, 6 at 11 couplings, crossing Z(8;6) = Z(6;8) to 3*10^-14. Disordered side, m = 1, K - K_c = -0.4: e_2(w) = 0.140, 0.060, 0.023, 0.0088. Ordered side, m = 3, K - K_c = 0.6: e_4(w) goes from 1.1*10^-4 at n = 3 to 1.6*10^-7 at n = 6,
  while e_2 and e_3 stay near 1/3 and 1/27 (three vacua). At K_c all of them change slowly (e_2 from 0.369 to 0.360). Only the values e_{m+1}(w) were computed here, not steps (4) to (6).
- *Not done:* Potts models with a first-order transition (q >= 5). The direct sums above stand in for coexistence of 3 or more phases.

## 7. Corrections in order of importance

*Mathematics and logic*
1. Ceilings (line 141): replace the paragraph, 4.4. F*/16 gives 0.0765, 1.4e-3, 5.2e-8, 3.9e-19; m+1 vacua do give ceilings for m >= 2.
2. "strictly weaker" (line 133): for m = 1 the test is the fold test (E3) and equivalent to Phi <= 1/100 up to a factor in the size, 4.1.
3. (FL-crux) (line 135): name the couplings beta(a,P) of the construction and ask for arbitrarily large sides P, 4.2.

*Credit and quotation*

4. Add Theorem 479 of run 2453, which with Theorem 142 already gives (ii) for cubes from the same test, 5 (c). I re-derived both; they hold.
5. Theorem 1204 was checked by row 2468 only (after correction), not by row 2475, 5 (a).
6. joint9: an explicit constant exists, eta = 1/640 for even n (scalar140p.md), 5 (b).
7. Mention the explicit tests on the same box for one level ((E1), critic141.md) and for the states without flux (opus56-free-b.md, section 10), and the one-cube tests (22), (63), (C1); soften "the most convenient", 5 (d).

*Wording*

8. eps_m <= d_m in (7); "of bounded shape" after (ii); B_b in [1,infty)^3 in (8), 1.2.
9. Corollary C: clash of the letters a, R, P; spacings "of its sequence"; a countable set of times, 3.2.

## 8. What I did and did not check

*Re-derived by hand:* Theorem FL (0) to (8), Corollary N, Corollary C from its inputs, the paragraph on the crux, the ceilings, the implication from the test of Theorem FL to the hypotheses of Theorem 479; from run 2453 also (105), Lemmas 140, 141, 478 and Theorems 142, 479.

*Only read:* the Lean statements in YangMills/{Existence, Geometry, CorrelationHierarchy, FiniteVolume, VolumeLimit, LatticeFields, WilsonLattice, VacuumReconstruction, ...}.lean, Pack.lean and Slabs.lean; all sources cited in the table; 2.2, 3.7, 4.1 and 4.2; sections 2, 10, 11 of opus56-free-b.md; the statements of the notes in followup/ named in 5 (b) and (d).

*Not checked:* the proof of Theorem VT; the release (nothing compiled, no proof read); that the public theorem describes Yang-Mills; S12 and the contraction Phi(2D) <= 70 Phi(D)^2 (kernel theorem on file); the proofs of the notes in 5 (b) and (d); the other theorems of runs 2453, 2456, 2466, 2467 and of the Astra thread. The searches of the record were by keyword, so "no check found" and "no earlier mention" mean only that.

## 9. Verdict

Theorem FL and Corollary N are correct and completely proved in the text. Corollary C is a correct proof from the inputs it names. The section may stand after the corrections in 7. None of them touches a proof. The two that change what a reader takes away are 1 and 2: the smallness that the test needs is much stronger than the text suggests, and with one level allowed the test is the known fold test. Its real content is m >= 2, and there the conclusion on cubes already follows from Theorem 479 of run 2453.

## 10. Addendum: the present attack.md (version of 20:38, 23 December)

While I was finishing, the author put the corrections of Section 7 into attack.md. I compared its Sections 4.1 to 4.3 with this report. All nine corrections are in, and the changed steps (7), (8) and the proof of Corollary C are right.
Proposition W2 and its proof are right. I recomputed the column F*/16 of 4.2 and the excited sums below that table with a separate program; all agree. The quotation of (496) is right: it bounds log Z - pV, hence the logarithm of the number of active levels, on all boxes comparable with the scale of the running coupling.
I ran guide_fl_sizes.py: it gives the sides stated in the new GUIDE paragraph. I did not check Section 4.4 or the other new parts.

Left to correct, in order of importance. None touches a proof.

(a) 4.3, table, row "row 2466, (22) and (63); (C1)". The formula d R (1+log R)^L < c belongs to (22) and (63) only. (C1) is D <= (2H)^{-A}, and its exponent is "unevaluated and could be very large". Two rows:

> | row 2466, (22) and (63) | on **one** cube, d R (1+log R)^L < c, where d is a defect made of three partition functions and R counts the active levels | c, L absolute, not computed | nobody |
> | followup/polynomial.md, (C1) | on **one** cube, D <= (2H)^{-A}, with D and H of the same kind | A absolute, not computed, perhaps very large | nobody |

(b) 4.4, last sentence of the U(1) test: "Proposition W2 shows that a condition of this kind has to fail for every gapless theory." W2 is one example and does not show this. Proposition G does:

> By Proposition G it fails at every d for every gapless torus array. Proposition W2 shows that the threshold cannot be raised to 0.0300.

(c) "About ten percent of the size" is credited to Proposition W2 in Section 0 (item 1), in row A7 and in 6.1. W2 gives only the factor 3.5 between the thresholds 0.0086 and 0.0300. The ten percent come from the gas model with remembered masses, so they are GUIDE, as 4.2 says.
They compare the best criterion of 4.2 now, S(2d;(3d)^3) with side 3.44, with the best value possible for the criteria listed there, 3.11 (guide_sizes.py, rerun). They are not a bound for "any method" (6.1).

(d) 4.3: "So part (ii) for cubes, and Corollary C, also follow from run 2453 alone." True with the test of Theorem FL. With the test of Corollary N one also needs (2112) to (2115) of run 2456. Write "Corollary C with the test of Theorem FL".

(e) Section 9, row "Finitely many light levels are harmless": "refereed here (4.3)" is true of Theorem FL, Corollary N and Theorems 142 and 479. It is not true of row 2466 and joint9.md, where the table of 4.3 says "nobody", nor of Theorem 144 as it is written there.

(f) Section 11, Report F: "the true ceilings are far lower" should be "there are far lower ceilings". F*/16 is the best datum I found; I did not show that it is the best possible. Corollary C holds given the inputs it names.

(g) 4.3: "by (i) and (ii) it is equivalent to Phi <= 1/100". Write "by (ii) and (7)". (i) bounds p(T)/T, which is at most c(T,T,T) - f; what is needed is the bound for T^4 (c(T,T,T) - f) in (7). (It also follows from (ii) alone, with m = 1 and R_0 = 2, by reading boxes with sides T and 2T along two different axes.)
