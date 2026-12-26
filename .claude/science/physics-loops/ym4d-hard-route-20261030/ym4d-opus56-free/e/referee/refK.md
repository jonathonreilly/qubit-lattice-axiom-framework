# Referee report K

STATUS: FINISHED

Text refereed: work/referee/sec4-as-refereed-K.md. Scope: Section 4.4 (Proposition G), its numbers, Section 4.5 (Lemma, counterexample, statement of the Theorem),
Proposition W2 with the F*/16 column of 4.2. Line numbers below are those of that file unless another file is named.

## 0. Verdicts

| Item | Verdict |
|---|---|
| 1. Proposition G: statement, (G1) to (G6), the version without the top eigenvalue, the comparison with Phi | HOLDS. No failing step in the proofs. Two sentences next to it need correction (1.3) |
| 2. The six lines (threshold, rate) and the 20 printed caps | HOLDS. All six lines proved in exact integer arithmetic, on my routes and on the author's. No printed cap is wrong |
| 3. Lemma of 4.5, its proof, the counterexample to (1965), agreement of the Theorem with (2008), (2013), (2016) | HOLDS |
| 4. Proposition W2, the lattice version, column F*/16, the line S(a;(ra)^3) | HOLDS. One rounding ("r = 3.88") |

No step inside a proof fails. In the order of the text the first sentence that is not right as it stands is in lines 224 to 225, "Run 2456 has a shorter argument that covers them all": too strong for (E3), see 1.3 (b).
The first sentence that does not follow from what it cites is a remark in line 284, which no proof uses:

> "Proposition W2 shows that a condition of this kind has to fail for every gapless theory."

W2 is one gapless example. That the condition fails for every gapless torus array is the contrapositive of Proposition G.

## 1. Section 4.4, Proposition G

### 1.1 The steps, re-derived

(G1) Holds. Z(a,h) is read with time a (slice (h,c,c')) and with time h (slice (a,c,c')). Z(a,b) is read with time b (slice (a,c,c')) and with time a (slice (b,c,c')).
Z(b,h) is read with time b (slice (h,c,c')) and with time h (slice (b,c,c')). So the array must have the trace form for each of the axes involved, and a, b, h, c, c' must all be allowed sides. The three displays combine to
b log(1+x) - a log(1+S(b;(h,c,c'))) <= h log(1+y), with the e terms cancelling exactly.
S(b;.) <= x because the ratios are at most 1. S(b;.) <= x^{b/a} because sum z_j^p <= (sum z_j)^p for z_j >= 0, p = b/a >= 1. Both are for the same slice (h,c,c'), as needed.

(G2) Holds. The derivative is as printed. x < 1 comes from the first inequality of (G1). The condition h log(1+y) < (b-a) log 2 is automatic once an X in (0,1) with the stated property exists, because the function is strictly increasing on [0,1] with the value (b-a) log 2 at 1.
The least X is at least y because b log(1+X) >= h log(1+y) >= b log(1+y).

(G3) Holds. (G1) puts no condition on c, c', so sides shorter than b, or shorter than a, do no harm. A side L_i <= b is not changed. A side L_i > b goes from b to h' = min(L_i,h) with b < h' <= h, and (G1) is valid for every integer h' >= b, so h' need not be a multiple of d.
The cap for h covers h' by the monotonicity in h. An omitted change keeps the old cap, which is not larger than the next one.

(G4) Holds. Only b/a and h/b enter, so the factor d cancels. Integer pairs are enough: a_k d and b_k d are integers, and intermediate clipped sides are covered by (G3). For the lines with time d the condition "all sides >= 2" excludes d = 1, as it must.

(G5) Holds. log(1+x) >= x - x^2/2 and (a/b) log(1+x^{b/a}) <= x^{b/a} give the display. All three trial values 2.1y, 2.1^2 y, 2.1^3 y are at most X, so one test covers them. The test gives X/2 + X^s < 0.04762, hence X < 0.0953 and y < 0.0103,
so (2.1^3 y)^2 = 85.77 y^2 < 0.89 y. The caps decrease to 0 and the test stays true because b/a does not change.

(G6) Holds for every box with sides >= b_0 d, of any aspect ratio. Every stage with b_k d >= max L_i has B clipped to itself. The loss along the doublings is 3 log(2.1)/a (1 + 1/2 + 1/4 + ...) = 6 log(2.1)/a.
Remark: all later stages cover B too, so the rate is even the limit of (-log y_k)/a_k. For all six of the author's routes the least value is that limit.

Missing hypothesis: none. One wording: in (G1) "Let 0 < a < b <= h be integers" should read "Let 2 <= a < b <= h be integers", since a is also a side.

Side 2: I checked the convention (each positively based plaquette once) by brute force for Z_2 on the 2 x 2 x 3 torus. Tr T^2 on the slice 2 x 3, Tr T^3 on the slice 2 x 2 and the sum over closed surfaces agree (refK_side2.out).

Test of (G1) on solvable symmetric arrays (free fermions, 1 to 16 copies, massless and massive, sides 2 to 11): 4000 random boxes, no failure. The gapless lattice array of 4.1 has S above every threshold at every d tested, as Proposition G demands (refK_arrays.out).

### 1.2 The text after the proof

* "A version without the top eigenvalue" holds. The value at s = 0.0086 is 0.0120476 (printed 0.01204, cut off, not rounded). It is above 1/84 = 0.0119048; I checked the comparison exactly. It needs no lower bound on u except sides >= 2, so u >= 1 is right.
* "It is weaker than the brief's inequality" holds. The sum is 0.0006532 (printed bound 0.0006533), times 32/3 is 0.006967, and S <= 0.006992 <= 0.0070. The series is legitimate because log Z/V tends to f along cubes.
  I re-derived Phi(2x) <= 70 Phi(x)^2 from the last fold and (G1) with (a,b,h) = (x,2x,4x): my bound is 65.3 Phi(x)^2 for Phi(x) <= 1/100. The converse part holds: S is continuous in beta, 0 at beta = 0, and free-b section 9 gives liminf S >= 7 at large beta on every fixed box.
  Small addition: Phi(D) <= 1/100 also implies the version without the top eigenvalue, since (3/2) 0.00697 = 0.01045 < 1/84.
* Free photons: S(2d;(3d)^3) = 0.307 without zero modes, ten times 0.03. Right.
* On file 1/120 (u >= 2) and 1/84.8 (large u): as in free-b, table and section 9.

### 1.3 Corrections

(a) Line 284. Replace
"Proposition W2 shows that a condition of this kind has to fail for every gapless theory."
by
"By Proposition G the condition fails at every scale in every gapless torus array. Proposition W2 shows that the constant cannot be raised to 0.0300."

(b) Lines 224 to 225: "Run 2456 has a shorter argument that covers them all". This is too strong for (E3) as long as one uses the table. (E3) with 1/18 gives only S(T;(2T)^3) <= 0.0286, and the table asks for 0.0275 (T even) or 0.024 (T odd).
In terms of (E3) these are 0.0535 = 1/18.7 and 0.0469 = 1/21.3. The method does reach 1/18 on finer grids: starts (3,6) and (4,8) work from 0.0286 (exact check, refK_e3.out), and by rounding the pairs of such a route also for every large T. It does not reach 0.064 (S = 0.0331): when the grid does not matter, the best start cap I find at ratio 2 is 0.0300, which is 0.058 for (E3) (GUIDE, refK_continuum.out).
Suggested text: "a shorter argument that covers (E0), (E1), (E2) and (E4) with the constants on file, and (E3) with 1/18 if T is divisible by 3 or 4 (with 1/18.7 for the other even T, 1/21.3 for the other odd T)".

(c) Section 4.5 says "Hence, by 4.4 with d = 1", but no line of the table starts from 0.00813 with the rate 1/6: the first line needs 0.0081, the second gives 0.041. The parenthesis in 4.5 says so, and nothing is wrong. It would be cleaner to add the line
"2d, 3d | S <= 0.00813 | 0.171 | 0.0300". I checked it exactly on the printed route.

(d) Only the first route is printed, so for the other five lines the "complete proof" is in a script. Short routes with 12 to 15 pairs prove all six printed lines (section 2) and can be printed.

## 2. The numbers of 4.4

Written before I opened growth_certificate.py: refK_growth_dp.c (dynamic programming over all integer pairs a < b <= N, floating point, a guide) and refK_growth_exact.py (integers only; each side step is verified as (1+y)^h (1+v)^a <= (1+X)^b with v^a >= X^b, each time step as Y^a >= X^t, the rate with a rational upper bound of e^r).

| Box | S <= | printed rate | author's route, exact | my best route, exact | largest start cap my search finds (sides <= 120) |
|---|---|---|---|---|---|
| 2d, 3d | 0.0081 | 0.177 | 0.17708 | 0.1817 | 0.00863 |
| 2d, 3d | 0.0086 | 0.041 | 0.04143 | 0.0604 | 0.00863 |
| d, 2d | 0.024 | 0.059 | 0.05967 | 0.0854 | 0.02413 |
| 2d, 4d | 0.0275 | 0.044 | 0.04462 | 0.0640 | 0.02767 |
| d, 3d | 0.092 | 0.073 | 0.07395 | 0.1026 | 0.0929 |
| d, 4d | 0.165 | 0.063 | 0.06353 | 0.0873 | 0.1663 |

All six lines are right. The thresholds are close to the end of what this method gives on these grids. For boxes so large that the grid does not matter my search gives 0.0092, 0.0300, 0.096, 0.173 at the ratios 3/2, 2, 3, 4 (GUIDE, refK_continuum.out).
Ceilings of the last column of the table: 0.0300, 0.0300, 0.0890, 0.0890, 0.371 are right, and 1 is right for d, 4d (F*/16 gives 1.14 there, two vacua give 1).

The 20 printed caps of the first route are right, as exact upper caps rounded up to three digits (refK_check_author_routes.out). "The minimum is 0.1771" is 0.17708, rounded.

The author's program: I read it. The margin 1e-25 is far above the rounding error of 40 digits, every used inequality is asserted, and the first few doublings are done as ordinary steps until the tail test holds. No fault found.

Short routes that prove the printed lines (exact check, with caps, in refK_short_exact.out):

    0.0081: (2,3)(2,4)(3,5)(4,6)(5,8)(6,10)(8,12)(11,16)(14,21)(19,27)(26,36)(36,48)(52,66)(79,95)(130,146)
    0.0086: (2,3)(2,4)(3,5)(4,6)(5,8)(7,11)(10,15)(14,21)(19,29)(27,40)(40,57)(64,87)(99,147)
    0.024 : (1,2)(2,3)(2,4)(3,5)(4,6)(5,8)(7,11)(10,15)(14,21)(20,30)(31,44)(52,70)(90,126)
    0.0275: (2,4)(3,5)(4,6)(5,8)(7,11)(10,15)(14,21)(19,29)(27,40)(41,58)(66,89)(104,150)
    0.092 : (1,3)(2,3)(2,4)(3,5)(4,6)(5,8)(7,11)(10,15)(14,21)(20,29)(30,42)(49,65)(84,113)
    0.165 : (1,4)(2,4)(3,5)(4,6)(5,8)(7,11)(10,15)(13,20)(18,27)(26,38)(39,55)(63,83)(104,137)

## 3. Section 4.5

### 3.1 The Lemma holds

I re-derived the proof. For fixed links of layer i the rest is <F_j, K F_k> with F_j = h_j times the gauge averaged kernel of b_ij. K is positive for weights that differ from edge to edge, because the product kernel commutes with simultaneous gauge transformations by centrality and the gauge average is a projection.
Each temporal link belongs to one bond only, so the three averages are independent. Schwarz for K, then Schwarz for the density h_i, gives the display. The copied weights are those of an honest configuration because the weights do not change under inversion.
A copy in one axis keeps transverse positions, so uniformity in the axes already treated is kept.

The probabilities: I solved the copying process exactly with fractions (49 states). The six pairs (layer, bond next to it) have probability 1/6 each and no other end state occurs. After the first step the three pairs of the text have 1/3 each, and the split 2/3, 1/3 is right (refK_absorb.out).
The 216 outcomes are the pairs (x,sigma): each plaquette occurs in 8 of them, once for each sigma.

Brute force (refK_lemma.c): Z_2 on the 3 x 3 x 3 torus with 81 independent weights 1 + t_p s_p, as a spin sum over 27 cubes and 8 twists; uniform partition functions from the exact polynomial of the 2^29 closed surfaces. 120,000 weight configurations in eight families (random, 0/1, sparse, near uniform, closed surfaces, layered): no violation of the Lemma.
An adversarial minimisation (30 starts, 6000 steps each) finds none either. The printed (1965) is violated in 6,105 of the 120,000.

### 3.2 The counterexample holds

With the indexing of the record (plaquette based at v goes to v - e_i - e_j) the six faces of the cube go to six different sites, each with one active type. A single active type gives three separate 3 x 3 layers, (1 + t^9)^3. So the right side is (1+t^9)^{18/27}. The left side is 1 + t^6. My brute force reproduces both sides for t = 0.1, ..., 1.0.
SU(2): five merges and a spanning tree give 2/2^5 = 1/16 for the cube, and a 3 x 3 torus layer gives (a/2)^9. The weight is nonnegative for 0 < a <= 1/2; the text should say so.
The sentence "The proof says that a reflection copies a whole layer in a certain numbering. It does not." is right: the copy moves h_j together with b_ij, and in that numbering b_ij belongs to layer k.

### 3.3 The Theorem agrees with its source

(2008): S(2;3^3) < 0.00813, S(16;32^3) <= 1/200 and the fold bound 1/100 at 17/20. (2013): the same for 0 <= beta <= 17/20. (2016): every spatial torus with integer sides >= 3, simple top, norm e^{-1/6}. The weight exp(beta tr U_p/2) is the same. The text claims nothing beyond this.
I also checked exactly that 0.00813 leads to the rate 0.171 > 1/6 on the printed route, and that the record's route to (16,32) ends at 0.0048863 <= 1/200. The count 149,742 (81 + 702 + 10449 + 138510) is right, from my own weight enumeration. The line references are right.

### 3.4 "Every use of (1965) survives with the same constants"

Right for the uses I found in transfer.md. (1966) and (1967): the exponents add up to 54 * 8|X|/216 = 2|X|. (1975): use Hoelder over the eight signs sigma; for each sigma the plaquettes split into 27 disjoint triples and the bound does not depend on the splitting.
(1991): replace U_1 by the mean of the eight polynomials U_1^sigma. This step needs the inequality between geometric and arithmetic mean in addition to the reason given in the text. Report G has the same argument (I read it after reaching this verdict).

## 4. Proposition W2 and the column F*/16

The proof is right. The numbers |k_i + 1/2| take each value for two integers k_i, so the energies come in groups of 8, times two species. The remaining product is a Fock trace with one mode for each k in N_0^3, positive energies, simple top, lowest energy pi sqrt(3)/D on a cube. Symmetry and the growth condition carry over from F*, because log top = -E_0/16.
The lattice version is right: prod_j (2x - 2cos(pi(j+1/2)/T)) = 2 T_T(x) (Chebyshev), so the factor is 2cosh(TE) with 2cosh E_k = 2 + sum over the three other axes. Both forms agree numerically on four boxes. Its excitation energies 2E_k tend to w_k for the same sides, and S(2d;(3d)^3) = 0.03066, 0.03016, 0.03003 at d = 4, 8, 16.

My values (refK_w2.out) against the printed ones:

| Quantity | F*/16, mine | printed | F*, mine | printed |
|---|---|---|---|---|
| 16F(D^4) - F((2D)^4) | 0.433217 | 0.433 | 6.93147 | 6.931 |
| 2F(D,(2D)^3) - F((2D)^4), (E1) and (E3) | 0.166057 | 0.166 | 2.65691 | 2.657 |
| S(M;(2M)^3) | 0.088975 | 0.0890 | 2.91101 | 2.911 |
| (3/2)F(2u,(3u)^3) - F((3u)^4) | 0.039907 | 0.0399 | 0.63851 | 0.639 |
| S(2d;(3d)^3) | 0.029991 | 0.0300 | 0.60447 | 0.604 |
| S(b;b^3) | 0.004427 | 0.0044 | 0.07324 | 0.0732 |

Line of values at r = 1, 1.2, 4/3, 1.5, 2, 2.5, 3: 0.004427, 0.011286, 0.018254, 0.029991, 0.088975, 0.194851, 0.371343. All printed values are right.
"It stays below the two-vacua value 1 up to r = 3.88": the crossing is at r = 3.8779, and at r = 3.88 the value is 1.0023. Write 3.87.
If "at or above the value in bold" is meant literally, 0.433, 0.166, 0.0399 and 0.0044 are rounded down and should be rounded up (0.434, 0.167, 0.0400, 0.0045). This changes nothing.

## 5. What I did, read, and did not check

Re-derived by hand: (G1) to (G6); 1/84; the comparison with Phi, with the doubling constant; the Lemma and its proof; both counterexamples; the uses (1967), (1975), (1991) of the reflection inequality; W2 and the lattice identity.
Recomputed with own programs: everything in sections 2 to 4, the count 149,742, the free photon value, the side-2 convention.
Only read: lines 34126 to 35563 of transfer.md where the text cites them; free-b section 9; the rows 2170 to 2188 of FINISH.md (the statement about 0.816 agrees with the log); growth_certificate.py; refG.md (after my verdict on item 3).
Not checked: the proof of the Theorem in run 2456 beyond the uses of (1965), and its Lean files; the numbers marked GUIDE in 4.2 and 4.5 (sizes in units of 1/sqrt(sigma), S(2;4^3) of about 0.001, the guess beta of about 0.9 to 0.95); Proposition W, Theorem FL, Corollaries N and C; whether the thresholds are optimal for the method (my searches are floating point, over integer pairs up to 120 to 260 and over a geometric grid).
I did not read attack.md or the reports refA to refF and refH to refJ.

Files: refK_growth_dp.c, refK_growth_exact.py, refK_growth_exact_mine.out, refK_check_author_routes.py/.out, refK_author_certificate.out, refK_best_exact.py/.out, refK_short_routes.c/.out, refK_short_exact.py/.out, refK_thr.sh/.out, refK_thr2.sh/.out, refK_continuum.c/.out, refK_e3.py/.out, refK_misc.py/.out, refK_arrays.py/.out, refK_side2.py/.out,
refK_lemma.c/.out, refK_lemma_climb.c/.out, refK_absorb.py/.out, refK_count.c/.py/.out, refK_w2.py/.out.
