STATUS: FINISHED

# Referee report L on attack-as-refereed-L.md (1,327 lines)

Line numbers are those of the frozen copy. "Holds" means: I re-derived every step in my own notation. It does not mean that I found it plausible.
I read the file four times from the first line to the last. I wrote my list of findings before I looked at any of the reports refA to refK. Afterwards I read refB, refC, refD, refF, refG and refK, and the verdicts, tables, lists of unchecked items and weakest steps of refA, refE, refH, refI and refJ (see "Comparison with the earlier reports").
All my programs and outputs have names that begin with refL_ and lie in this folder. I wrote and changed no other file.

## Verdict

1. I found **no failing step in any proof that the file marks PROVED.** I derived each of these proofs at least twice by hand, the second time without looking at my first notes.
2. The first statement that is **false as written** is in line 766: "with 1/18 only if T is divisible by 3 or 4". It is a side remark, and nothing uses it.
3. Three claims promise more than the file contains: the sharper test in 4.4 (its step (iii) rests on certificates that the author did not read), the theorem of 4.5 (its proof is in another file), and item 2 of Section 0 (a gap "follows" only under the inputs (H1) to (H6)).
   For the first I give the missing proof (Appendix 1). For the second I re-derived the whole proof, with my own programs for every count; it holds with the repair of the file.
4. No argument proves something false for photons. Nothing is circular. The file says itself that no input is verified for SU(2) at large beta. The crux has not moved, and the file says that too.

## (a) The first step that does not hold

**None in a proof.** What I tried is in (c), (d) and in the sections "Where I expected a failure" and "Attempts to break it".

The first *statement* that is false as written:

**Line 766:** "(E3) comes out with 1/18.7 (even T) or 1/21.3 (odd T) ... and with 1/18 only if T is divisible by 3 or 4."

*Reason.* The file's own rules (G1) to (G6) give 1/18 also for T = 5, 7, 10, 11, 13. A fold of at most 1/18 means S(T;(2T)^3) <= 0.028588 (the fold of 0.028588 is 0.0555570 > 1/18 = 0.0555556).
From this start there are explicit routes of pairs (a,b) that reach the tail condition of (G5):

| T | number of pairs | last cap | tail test, must exceed 2 |
|---|---|---|---|
| 5 | 25 | 2.65e-6 | 2.00338 |
| 7 | 32 | 1.47e-5 | 2.00293 |
| 10 | 39 | 1.40e-4 | 2.00062 |
| 11 | 27 | 1.90e-4 | 2.00025 |
| 13 | 27 | 5.50e-4 | 2.00052 |

The routes are printed in refL_e3_routes.out. A second program with 60 digits and outward rounding confirms them (refL_e3_check.py/.out). (My first search used a small grid. It found T = 5 but stopped at 1/18.10 for T = 7, refL_e3.out. For T >= 7 one needs larger pairs.)

*Second, independent reason.* The sharper step at the end of 4.4 works for every n >= 7, not only for n >= 12 (refL_small_n.py/.out: with the same times a(b) the number z at b = 96 is 6.839, 6.851, 6.860, 6.876, 6.875 for n = 7, ..., 11, and 6.815 is enough). So the weaker threshold 0.064 > 1/18 holds for all T >= 7.

Together with T = 3 and 4 (best start caps 0.02928 and 0.02917 in refL_e3.out, both above 0.028588) and T = 6 = 2*3 this gives **1/18 for every T >= 3**. For T = 2 the scalar method stops at the cap 0.02781, that is at 1/18.49. T = 1 is excluded.

*Where the sentence comes from.* Report K wrote "with 1/18 *if* T is divisible by 3 or 4" and added that rounding gives it for every large T. The word "only" is the author's.

*Repair.* Replace the clause by "1/18 for every T >= 3, and 0.064 for every T >= 7", or delete it. No other line depends on it.

(One estimate before line 766 is also wrong, but it carries no mark and the error is on the harmless side: the "10^28/m" of line 365, see (b) 11.)

## (b) Everything else that does not hold or is not justified as written, in order of importance

### Marks and summary lines that promise more than the file contains

1. **Lines 825-841 with line 36 (the sharper test, "PROVED").** The bold statement (line 827) is for every n >= 12. Parts (i) and (ii) are proved in the file. Part (iii) is not: it needs one inequality for *every* b >= 96 and *every* z >= 6.815.
   For this the file refers to "a table checked in Lean" and "six polynomials with positive coefficients" of run 2456, says "I did not read these certificates", and offers a computation for b <= 3000 and samples up to 10^8. By line 5 (PROVED = complete argument in this file) the mark was not earned.
   Line 618 (table of 4.3) goes further: it says that the two certificates are "replaced by a direct computation". That computation covers b <= 3000 and samples only. (Line 841 adds that for large n a shorter argument of run 2456 is enough. It is not printed either, and it does not say from which n on.)
   *Repair:* the statement is true, and it has a short complete proof without any certificate. It is in Appendix 1: a first-order bound without error term settles all b >= 2000 at once, and a finite march settles 96 <= b < 2000 for all z. The author can copy it.
2. **Lines 18, 37, 858 (the strong-coupling end 17/20).** The heading says "PROVED there by hand", and Section 0 lists it among "what the file does contain". The argument is not in this file. It is about 1,400 lines of run 2456 that one referee read in full. By line 5 the mark should be CITED, with one repair.
   *On the substance I found nothing wrong.* I re-derived the chain (1957) to (2017) with the repaired Lemma in place of (1965), and I recomputed all its finite counts and all its scalar estimates with programs of my own that use neither the record's scripts nor its Lean output (refL_hand1 to refL_hand4). Every printed cap is met. Section 0 may keep the claim, with the right mark.
3. **Line 15 (Section 0, item 2).** "In the theory constructed in October, a gap follows as soon as the shear part ... lies below a fixed constant at **one** distance, or the pressure at **one** temperature." The body (lines 517 to 519) makes this conditional on six inputs (H1) to (H6). The calculus of null energy, (H2), is hand work without any counterpart in Lean.
   The pressure version is for SU(2) only and needs (H6), "partly from unrefereed statements of Sussman and Alpöge" (line 519). The summary names the null energy, but neither SU(2) nor (H6), and it says "follows".
   *Repair:* "follows, if the inputs (H1) to (H6) of 3.7 are right; the second form is for SU(2)".
4. **Line 859, last sentence.** "Also 2 log Z(16;32^3) - log Z(32;32^3) <= 1/100." This is (2008) of run 2456 (transfer.md, lines 35293 to 35297), and it is right. But the file does not prove it, and the pairs printed in 4.4 do not give it: the best of them for this purpose, (13,20), leads to S(16;32^3) <= 5.55e-3 and to the fold 0.0111. The record uses another route, which ends (13,20), (16,25), (16,32) (line 35363 there).
   From 0.00813 the pairs (2,3), (2,4), (3,5), (4,6), (5,8), (6,10), (8,12), (10,16), (13,20), (16,25), (16,32) give S(16;32^3) <= 4.81e-3 and the fold <= 0.0096 (refL_fold32b.py/.out). *Repair:* print this route.

### Overclaims and omissions in words

5. **Line 31 (table of Section 0).** "a small value at one distance is enough." Corollary 2 needs S(t_0) <= c t_0^{-8a} with a = L/(L-4) > 1. Smallness of t^8 S(t) at one distance is *not* shown to be enough: a power is lost, unless t^8 S is bounded at all shorter distances. The body says so (line 189), the summary does not. The neighbouring row (3.6) does say "by a power".
6. **Line 17 (Section 0, item 3).** "It is enough that on one box of time n and side 2n ..." omits the condition n >= N_m. N_m comes from a compactness argument and is not known. The body says so (line 761).
7. **Line 13.** "This is weaker than Phi(D) <= 1/100 at the same largest box." The body (lines 845 to 847) proves it only for D divisible by 3. It is true for every D >= 2, by one more line: take d = floor(2D/3); then 2d >= D and 3d <= 2D, so F(2d;(3d)^3) <= (54 d^4/D^4) F(D^4) <= (32/3) F(D^4), as before.
8. **Lines 724-725 (Corollary C).** "the test of Theorem FL (or of Corollary N) holds ... for some n >= N_m." With the test of Corollary N it must be n >= N', and m = k|H|. Trivial; the proof is not touched.
9. **Line 607.** "The thresholds in 4.4 are within a factor of 3 to 4 of the bold values." For (E3) with 0.064 the factor is 2.6. For the shapes that are not in the table of 4.2 the factors to the ceilings printed in 4.4 are 4.0 (d,3d), 4.1 (3d,4d) and 6.1 (d,4d) (refL_points.out).
10. **Line 880.** "the routes to a gap need a value below about 0.00814 with the rate 1/6." This is the limit of the routes of run 2456 (Report G: 0.0081386 and 0.008142), not of the method. From 0.0082 a route with 31 pairs still gives the rate 0.1672 > 1/6 (refL_seed0082.py/.out, 50 digits, rounded up). So the last step of 4.5 has 1 percent of room for the rate 1/6, and 6 percent if any rate will do (0.0086).
11. **Line 365.** "the inequality starts to hold only at a distance of about 10^28/m." It should say "at least". The count 2*10^27 uses only the two lowest energy bands in the constant K_5 of Lemma 6 (K_5 >= 972; my recount of this part gives 1.5*10^27). With all bands, and k >= 9 derivatives as in the proof, K_5 >= 5*10^12 and log(1/eps_5) >= 4*10^56, so the distance is at least 10^57/m
    (refL_eps.py/.out; with k chosen for each band K_5 is still at least 3*10^12). "Less than exp(-2*10^27)" is therefore true, and the conclusion of the file (a statement of principle) stands. For the same reason exp(C K) in line 1325 would not give "something that can be written down", unless K_5 is improved as well.
12. **Line 862.** "149,742 classes" are 149,742 even subgraphs with 4 to 10 links (81 + 702 + 10,449 + 138,510; recounted in two ways). They are parity classes, not classes under symmetry. A reader will take them for the latter.

### Misprints and small numbers

13. Line 843 (GUIDE). "0.0163" for b/a = 5/3 must be 0.0161 (0.0266 * 3/5 = 0.01596 = log 1.01609). The other numbers are slightly too low as ends of the method. For very large boxes the step is a flow, dz/dlog b = z - 3 r G_r(-z/r) (notation of Appendix 1), with the smallest fixed point z* = 6.804687 at b/a = 1.7611, so the fold in the statement can go up to 0.0644, not 0.0641: a start with 0.0643 works at n = 300, 3000 and 30000, a start with 0.0644 fails there (refL_limit3.c/.out).
    For b/a = 4/3, 3/2, 5/3, 3, 4 the ends are 0.0061, 0.0146, 0.0267, 0.294, 0.669 (refL_limit2.py/.out). Nothing depends on this.
14. Line 840: "6.7994" must be 6.7997 (3 r G at r = 7/4, z = 6.815 is 6.799688, refL_limit.out). The conclusion is not touched.

## (c) Table of the PROVED statements

I derived rows 1 to 12, 14 to 26 and 28 to 30 twice by hand, the second time without looking at my first notes, with the same verdicts. A third pass went through the steps listed in the next section.

| # | Statement, lines | Verdict | How I checked it |
|---|---|---|---|
| 1 | Lemma P, 84-91, and the 1/59 version, 93 | holds | by hand: P <= p_0; P <= 1 - 2x(1-x). Numbers recomputed: 0.010930, 0.005496, 0.00827; for 1/59: x(1-x) <= 0.008403, a <= 0.00855. The three rows of the table below it recomputed (1/13.6, 184, 66980, wD >= 12.2, u >= 25) |
| 2 | Remark on clustering, 134-137 | holds | the joint spectral measure is quasi-invariant; for k != 0 the map g -> n.gk is not constant, so null sets of n.k have measure 0 for almost every g; strong continuity gives it for g = 1; Riemann-Lebesgue |
| 3 | Lemma 1, 215-242 | holds | (i) exponents: 1-2e+2 gamma j >= 1 and 1-2e-2 gamma k >= 0 with gamma = 1/(8m). (ii) ad_H^j(Lambda) = i^j sum int w^(j) F*F; the bound on H^m u does not depend on the cutoff M. (iii) weak limit in every graph norm |
| 4 | (D1), (D2), (D3), 244-253 | holds | b - tau b^2 <= 1/(4 tau); Cauchy-Schwarz for the form of Lambda; Lemma 1 twice |
| 5 | Lemma 2, 255-267 | holds | with G = H + P_i and H - P_i: sum_k <B_k>^2 <= 4b<G>; adding the two gives 4bE for the gradient; diamonds at grid distance 3 stay spacelike after small shifts; tail of the spherical mean by Cauchy-Schwarz |
| 6 | Lemma 3, 269-278 | holds | the three two-constants steps with explicit potentials; kappa = c eta/(B^2 log(2+B)); 1/128 + e^{-5} < 1/64; separation theorem for the closed absolutely convex hull |
| 7 | Lemma 4, 280-301 | holds | error budget 1/16 + 1/64 + 1/32 + 1/64 = 1/8; tau = d^2/(256 M) gives (sqrt(tau)/2)(sqrt(M)/d) = 1/32; supports 5/16 plus time width 1/64 stay inside the unit diamond; the limit of p uses (S) and (G) for all fields |
| 8 | Lemma 5, 303-308 | holds | scaling of the L^1 norm of the inverse transform of g(w/D)/(iw)^k |
| 9 | Lemma 6, 310-319 | holds | N'(1) = 1; 1/4 lost by smearing, so 3/4 - (any epsilon) >= 1/2; the unit bands converge for k > L + 2; Lemma 4 with K = max(1, 2K_L) |
| 10 | Lemma 7, 323-334 | holds | S_n delta_n = 2^{n-2}; 1 + R(E_{n+1} + 2^{l+1} delta_n) = 3/2 + 2^{-n-2} + 2^{l-n-1} <= 3 * 2^l; the choice of kappa_L closes the induction x_n <= 2^L a 4^{-5n} |
| 11 | Theorem VT, 165-173 and 336-339 | holds | (Q2) and density of the A Omega give P_j psi = 0, then clustering |
| 12 | Corollaries 1 to 6, 176-211 | hold | every constant of Corollary 2 recomputed (b^{4-L}, c = (eps/e)^2 b^{-8}, c_0, c_0'); 4: strict inequality is open; 5: Markov; 6: the sum over dyadic shells converges because 2L > 8 |
| 13 | Table of hypotheses for Yang-Mills, 347-356 | read only | every quoted Lean file and line exists and states what is said. Proofs not read, nothing compiled |
| 14 | Theorem TP, 427-443 | holds given (C) and (AW.1) | the counting of good indices with the running minimum of h, the window J = (1+theta/3) I, the choice of sigma; f is nonincreasing |
| 15 | Lemma B, 445-449 | holds | power norms in each direction; log of the top eigenvalue >= phi (P'/a)^3 |
| 16 | The same without phi, 451-455 | holds | the last identity recomputed: x - (t/L)[...] = (1-t/L)(Bx - t Lam(B))/(B-t). 310,628 random tests |
| 17 | Proposition W, 555-578; W2, 580-584; the lattice version, 585-586 | hold | Poisson summation redone; theta_4^4 - 1 as a Mellin transform, value (2/3) log 2 also by quadrature 0.4620981204; product formula by Chebyshev polynomials |
| 18 | Values 4.2, 592-600, and "Consequence", 605 | hold | all bold numbers recomputed (refL_data.out): 0.4332, 0.1661, 0.0890, 0.0399, 0.0300, 0.0044 and the row 0.0044 ... 0.3713; F*/16 crosses 1 at r = 3.878 |
| 19 | Theorem FL, 645-701, steps (0) to (8) | holds | see the notes below and the next section |
| 20 | Corollary N, 703-722 | holds | the map Theta: abs(Theta(u)-Theta(u'))^2 <= 2 abs(u-u')^2; R <= 1 with trace q; Tr PR <= sum of the first q invariant levels. 10,852 random tests of the inequality, smallest relative slack 0.48 |
| 21 | Corollary C, 724-741 | holds, given the construction | outer levels by Cauchy-Schwarz with the four-point function; inner levels by weak compactness; no atom at E > 0 by boosts |
| 22 | Lines 745-751 and the ceilings, 755-756 | hold | e_2(w) = (1-e^{-phi})/2; the ceilings recomputed: 0.0765, 1.36e-3, 5.18e-8, 3.91e-19; 0.0817, 0.0213, 0.0112, 0.0033 |
| 23 | Proposition G, 771-820, with **all eight lines** of its table | holds | (G1) to (G6) re-derived; all routes recomputed with 50 digits: every cap is at most the printed one, tail tests 2.0835, 2.0809, 2.000384, 2.000337, 2.003524, 2.000258, 2.000161, 2.043450, rates 0.1770, 0.1711, 0.0414, 0.0600, 0.0457, 0.0786, 0.0709, 0.0385. The line 3d, 4d (never refereed before) included |
| 24 | Version without the top eigenvalue, 822-823 | holds | s < 1 first, then monotone; value 0.0120476 at s = 0.0086, and 1/84 = 0.0119048 |
| 25 | Sharper step: (i) 831-834, (ii) 835-836 (never refereed before) | hold | (i): the function p^{z-1} of the variable p^{r-1} is concave for z < r and convex for z > r; chord between l and c. 9,357,540 random tests. (ii): two lines |
| 25' | Sharper step: (iii) and the bold statement, 827, 837-841 | holds after the addition in Appendix 1 | own proof for all b and z; finite part by program |
| 26 | Weaker than the brief's inequality, 845-847 | holds for 3 dividing D, and for all D >= 2 with one more line | series 0.00065319; 32/3; 0.0069944 |
| 27 | 4.5: the Lemma with exponent 1/216, 868-875 | holds | the probabilities 1/3, 1/3, 1/3 and 1/6 re-derived from the process; exact test with Z_2 |
| 27' | 4.5: every use of the false (1965) and of (1991) | repaired as claimed | I went through all uses in transfer.md: (1966), (1973), (1974), (1975), (1989), (1991). For each sigma every plaquette occurs for exactly one x, so 54 j becomes 2 abs(X) |
| 27'' | 4.5: the rest of the theorem of run 2456 | holds | I re-derived the whole chain (1957) to (2017), including (1430), by hand with the repaired Lemma, and recomputed all finite counts and all scalar estimates with my own programs refL_hand1 to refL_hand4. No Lean output and no script of the record was used. See the notes below |
| 28 | Slab area law, 1079-1081 | holds | conditional Ising chain with couplings at most beta l^2, one factor tanh for each unit of area. U(1) satisfies it too, and the text says so |
| 29 | Theorem ST, 1179-1245 | holds | N = max(18, ceil(2m)+1); kernels in L^1 because abs(x)^{-3} is integrable in four dimensions near 0; induction constants recomputed |
| 30 | (EB) for the free scalar, 1247-1258 | holds | Schur bound on the shell abs(k-k') < 2s; number formula for the norm of H psi |

*Notes on Theorem FL (row 19).* (1): (l+1) e_{l+1} >= e_l times the tail. (2): Newton interpolation; the derivatives of z^{h-r} up to order D-1 are bounded because h - r >= D. (4): the sum over j > m of y_j^h is at most the sum of the y_j^r, because y_j <= 1; this covers also the case in which the tail sum exceeds 1.
(5): (1+H)^D d <= C d^{1/2} by the choice of gamma. (7): c of a cube of side a_j minus f telescopes. (8): F_b(1/2,1,1,1) = phi/2; bounds from below by convexity; dominated convergence with (C/j)^{2t}, t > 1/2; the order nu(t) of the zero is concave and integer-valued, hence constant, against nu(2t) >= 2 nu(t).
I looked for a hidden use of simplicity of the top eigenvalue and of even sides: there is none (b = 2n is even by definition, and the grids contain 1/2 for this reason).

*Notes on Proposition G (row 23).* I looked for trouble with sides equal to 2 and with b/a close to 1. (G1) uses only times a, b, h >= 2. (G2) needs h log(1+y) < (b-a) log 2; my program tests this at every turn of every route, and it holds with room. In (G5) the remark in brackets (X < 0.1 and X^s < 0.05) is correct.

*Notes on 4.5 (row 27'').* Steps that I derived again and that carry weight: the two-node bound (1430) (the Haar projector on 2s factors is 1/(s+1)! times the sum of the operators |eps_M><eps_M| over all pairings M; then Cauchy-Schwarz over the two symmetrizers); (1960) to (1964); (1966) with the sum of j over all (x,sigma) equal to 8 abs(X);
the layer bounds (1968) to (1971); (1973) to (1978); the forest expansion (1979) to (1981) with its weight 24^{-k}; the Ihara-Bass identity (1984); the cyclic trace expansion (1985) to (1988) and (1982); (1989) to (1991) with the mean over the eight sigma and Jensen;
the sixth and second norms (1993); (1994) to (1997); the Schwarz step over the edge variables (2003); the case analysis for cycles of length 4, 6, 8, 10 in (2006) and (2007); the signed determinants (2009) to (2011); (2012); the monotonicity in beta (2013) to (2015); (2016) and (2017). No step fails.
The closest calls are (1982), 0.00331611 against 0.003317, and the last sum, S < 0.0081212 against 0.00813.

## Where I expected a failure, and what I found there

Section 3.
- *Lines 225-231.* The powers of w could have the wrong sign near the ends. In front of the norm of y^(m) the power is 1 + gamma(2j-1) > 1, in front of the norm of y it is at least 1 - 1/8 - 1/4 > 0. The radius lam w^gamma is smaller than the distance to the end because w^gamma is Lipschitz.
- *Lines 232-242.* The constant could depend on the cutoff M. It depends on tau, m and the F_l only, and "first eta, then eta'" is the right order. The weak limit is tested on vectors of bounded energy, which are a core of every power of H.
- *Lines 260-265.* B_k is a derivative of A_k and could fail to commute with A_l. The shifts are below 1/16 in abs(t)+abs(x), so the unit diamonds of two grid points at distance 3 stay spacelike: 3 - 1/8 - 2 - 1/8 > 0. A_k keeps the domain of G because B_k is bounded. The error of each integral is at most b s^2/2, so b s^2 is safe.
- *Lines 273-277.* The disc of radius B/2 = 4(X+1) contains X, and its Green function at (X,y) is at least log 3.99 > 1. The harmonic measure of the vertical segment at i eta is at least 2 eta log 2/(C B). And 1/128 + e^{-5} = 0.01455 < 1/64 = 0.01563.
- *Line 290.* The vectors depend on six parameters (s, y, n), but only through one point in a shell of R^4. So N <= C(1+KX)^4 is right.
- *Lines 296-298.* The limit of p along a ray is needed for every ray and for the special vector v. It exists for the dense set of the A Omega and passes to v because D is bounded. This uses (G) for every field of the family, see (f) 2.
- *Lines 312-319.* The constant of Lemma 6 must not depend on the theory. This works because Lemma 4 is universal and the rescaled theory satisfies the same setting; 1 + Rsu <= (1+s)(1+Ru). F is Hermitian because rho is real and p_j is Hermitian.
- *Lines 326-334.* Four products of norms in the first term; the tail with k = 2L+20 is at most a constant times a^2 2^{-20n}. The induction closes.
- *Lines 336-339.* c < e is strict, and k > d + 3 gives both S^{3-k} -> 0 and convergence of the sum over the shells.
- *Lines 184-187.* L > d is needed for t -> 0 and L > 4 for R -> infinity; both are assumed. t_0 >= 1 is used, and it is dropped only where t^8 S is bounded below t_0.
- *Lines 433-442.* D, c_D, sigma and eta depend on theta and C only; I >= max(1, j_D) comes from t >= t_*. The factor 8 comes from J <= (1+theta/3) I + 1.

Section 4.
- *Lines 660-663.* The exponent h is real, but only h - r >= D > j is used for the derivatives of z^{h-r}.
- *Lines 666-672.* For h that is not an integer the trace formula is used at the time ah, which is an integer. The interpolation is applied to G only, which has at most D terms; the full sum has infinitely many. The hypothesis is used at h <= r + D - 1 < M.
- *Lines 694-696.* On a finite array nothing is analytic in the sides. Analyticity is used for the limit only, where Z_*(t;B) is a sum of powers x_j^t for all real t > 1/2.
- *Lines 697-699.* If k(B) is infinite on one side, the argument still works, because it is made for each finite q.
- *Lines 711-718.* Multiplicities, complex characters and fewer than q positive levels are covered.
- *Lines 734-736.* The powers of T add up to P: P - 2t' - 2s + s/2 + t' + s + t' + s/2.
- *Lines 739-741.* The two planes k^0 = E and its boost meet in k^1 = E tanh(theta/2), a different value for each rapidity theta, so at most countably many theta give a nonzero overlap. Correct.
- *Lines 786-802.* The top eigenvalue is never assumed to be simple; x < 1 is proved first. The clipping needs monotonicity of X in h, which holds.
- *Lines 831-834.* D_b >= 0 is needed to choose u; it is the monotonicity of power norms. The chord argument needs all other p_i <= l, which follows from p_0 >= c.
- *Lines 835-838.* (ii) holds for a side that equals b. Sides that have stopped are not touched, and for them the cap does not grow, because (1+eps) f_{r(1+eps)} >= f_r.
- *Lines 868-875.* One reflection does not copy a whole layer in a fixed numbering; the new proof never uses that. The process ends with probability one, because from every state at most three suitable choices end it.

Section 10.
- *Lines 1187-1201.* The shells start at E and not at E', so the first distance is delta; 2^j E - E' >= 2^j delta. N > 2m is needed and holds.
- *Lines 1217-1238.* The order "c first, then L" is right: the condition on c does not contain L.
- *Lines 1250-1258.* M = 0 is allowed: the bounds abs(B), abs(D) <= c sqrt(w w') need no mass.

## The four tests of the brief

1. *Weakly coupled U(1), photon, Banks-Zaks.* Theorems VT and TP, Proposition G, Theorem FL and its corollaries are implications. Their hypotheses fail for these theories at every scale: t^8 S -> 2/pi^4 for Maxwell and 6/pi^4 = 0.0616 for three gluons, t^3 f = pi^2/45, S(2d;(3d)^3) = 0.307 for photons without zero modes, e_{m+1}(w) = 0.428, 0.112, 3.0e-3, 2.0e-7
   for m = 1, 2, 4, 8 (refL_photon.out). A Banks-Zaks theory has a scale-invariant torus datum in the infrared, so the same holds. Section 4.5 is at fixed strong coupling, where U(1) also confines, so it proves nothing false. The slab area law holds for U(1), and the file says so. **Passed**: nothing false is proved. But for the same reason nothing here distinguishes SU(2), and the file says so itself (lines 22-23, 371 and 540).
2. *Uniform constants.* eps_L depends on L and the cutoff functions only; N_m, eta_m on m only; the numbers of Proposition G on nothing. **Passed.** (4.5 is at fixed lattice spacing and claims nothing else.)
3. *Circularity.* None found. The clustering in (S) is a hypothesis on the vacuum vector, not a gap.
4. *Equivalent restatements.* VT is equivalent to the gap in one sector (Corollary 3), the test with m = 1 is equivalent to Phi <= 1/100 up to the size of the box, and the file says both. Strictly weaker and proved are only: the explicit thresholds of 4.4 at the same box (a constant factor), and m > 1 in Theorem FL (degenerate vacua). By the brief's rule the second one counts as a proved,
   strictly weaker sufficient condition. Neither moves the crux, and the file says that too (line 20).

## Attempts to break it with models

- *Degenerate vacua.* Z = k e^{fV} is a torus array. It violates the hypotheses of G for k >= 2 (S = k-1) and satisfies FL with m = k, as it must.
- *Free fermion data.* F*/16 satisfies all facts used in G and FL and is gapless. Its values lie above every threshold (factor 2.6 to 6), so no contradiction.
- *Free scalar and photon.* e_{m+1}, S and the fold are scale invariant and above the thresholds.
- *Random two-dimensional torus arrays.* 7,819 nearest-neighbour models with q = 2 or 3 states per site, random site weights and random nonnegative, positive semidefinite link weights, sides up to 8 (q = 2) or 5 (q = 3), strong and weak coupling, nearly degenerate cases: about 11.7 million tests of (G1), of the statement "without phi" (row 16), of (i), (ii), of monotonicity and convexity, no violation (refL_arrays.out).
  The smallest relative slack, -4e-8, is rounding. (The first run showed 14 "violations". They were underflow and are gone after rescaling.)
- *Random kernels with symmetry* for Corollary N.
- *Exact Z_2 gauge theory on the 3^3 torus* (all 2^29 closed surfaces) for the Lemma 1/216, with random weights and hill climbing towards a violation: 4,000 random sets, 0 violations of the Lemma, 443 of the false (1965); smallest relative margin 0.0065 at nearly uniform weights, 0.185 after hill climbing.
- *SU(2) on the 3^3 torus at beta = 0.85* by simulation, against every intermediate bound of 4.5 that I could measure: all hold with room.
- *Hidden hypotheses.* I looked for: trace class (needed and present in 4.1 to 4.4, not needed in Section 3), simplicity of the top eigenvalue (proved, not assumed, in G and FL; assumed only in Corollary N, where it follows from the positive kernel), unbounded operators (all commutators in Section 3 are taken on DD or between spectral projections), positivity in all four directions (needed for the exchange of sides; true for
  the Wilson weight), sides equal to 1 (excluded) and 2 (allowed with single counting), odd sides (no reflection in the odd direction is used in 4.3 and 4.4, only the trace formula).

## (d) Numerical checks

| File | What | Result |
|---|---|---|
| refL_routes.py/.out | all routes of Proposition G, 50 digits, rounding up | all caps confirmed, all tail tests > 2, all rates confirmed |
| refL_e3.py/.out, refL_dp.c, refL_e3_routes.py/.out | (E3) with 1/18: best start caps for T = 1 to 7; routes for T = 5, 7, 10, 11, 13 | see (a) |
| refL_e3_check.py/.out | the same five routes, 60 digits, outward rounding | all pass; tail tests 2.003382, 2.002938, 2.000624, 2.000258, 2.000526; last caps 2.6427e-6, 1.4673e-5, 1.3980e-4, 1.8926e-4, 5.4945e-4 |
| refL_dprate.c/.out | best rates by dynamic programming (sides up to 250) | 0.1882, 0.0622, 0.0866, 0.0658, 0.1037, 0.0886, 0.0548 for the shapes of the table with 0.0081, 0.0086, 0.024, 0.0275, 0.092, 0.165, 0.0045; so the "longer routes" rates in line 819 are reachable. For the box 2d, 3d by start value: 0.00813: 0.1821, 0.0082: 0.1672, 0.00825: 0.1562, 0.0083: 0.1448, 0.0084: 0.1204 |
| refL_seed0082.py/.out | a route with 31 pairs from 0.0082, 50 digits, rounding up | last cap 3.49e-17 at (200,218), tail test 2.01527, rate 0.16722 > 1/6 |
| refL_fold_proof.c/.out | the complete proof of step (iii) (Appendix 1) | sup T = 6.80455 < 6.81 for b >= 2000; 381,388 march steps for 96 <= b < 2000, no failure, smallest margin * b 0.007524 (b = 102); entries at even b in [24,96]: min z = 6.81639 (b = 33) >= 6.815 |
| refL_flow.c/.out | step (iii) directly, all b <= 3000, samples to 10^8, z up to 372 | same minimum 0.007524. The flow with the times a(b) works for every n >= 7; it does not for n = 4, 5, 6 (z at 96 is 5.824, 6.497, 6.782) and n = 3 (cap lost) |
| refL_small_n.py/.out | the same for small n, 50 digits | z at b = 96: 6.8387, 6.8511, 6.8599, 6.8756, 6.8753 for n = 7 to 11 (6.815 needed) |
| refL_limit.py/.out, refL_limit2.py/.out, refL_limit3.c/.out | limit b -> infinity | 6.799688 at r = 7/4, z = 6.815; best shape b/a = 1.76108, z* = 6.804687, fold 0.06440; ends for the other shapes as in (b) 13 |
| refL_eps.py/.out | size of eps_5 | log(1/eps_5) >= 1.49e27 with the two lowest bands (K_5 = 972), >= 4.5e56 with all bands (K_5 = 5.3e12) |
| refL_points.py/.out | single values quoted in this report | see there |
| refL_data.py/.out | data F*, F*/16 | all numbers of 4.2 and 4.3 confirmed |
| refL_photon.py/.out | photon in a box | S(2;3^3) = 0.3074, S(1;2^3) = 1.677, e_{m+1} as above |
| refL_fold32.py/.out, refL_fold32b.py/.out | the fold at 32 from S(2;3^3) <= 0.00813 | 0.01106 with the printed pairs, 0.009587 with the route in (b) 4 |
| refL_arrays.c/.out | random two-dimensional torus arrays | about 11.7 million tests, 0 violations |
| refL_corN.py/.out | key inequality of Corollary N | 2,499 kernels, 10,852 tests, 0 violations |
| refL_lemma216.c/.out | Lemma 1/216 and (1965) with Z_2 | Lemma: 0 violations; (1965): 443 of 4,000; the counterexample of line 864 reproduced (t = 0.7: 1.117649 against 1.026725) |
| refL_su2box.c/.out | SU(2), 3^3, beta = 0.85, heat bath | E K_L = 0.02518, Var K_L = 0.002539(1), Var/(1+E)^2 = 0.002416; the bounds of run 2456 are 0.0228 (lower) and 0.003317 (upper) for these parts |
| refL_code.c/.out | number of even subgraphs of the 3^3 torus | 81, 702, 10449, 138510, 1804734 with 4, 6, 8, 10, 12 links |
| refL_hand1.c/.out | 4.5: layer sums, patterns on the 3 x 3 torus | (1970) 0.140099 (< 0.141) and 0.033561 (< 0.034); (1977) tails 0.001094, 0.001875, 0.001875, 0.000897, total 0.129883 (< 0.130) |
| refL_hand2.c/.out | 4.5: Bessel caps, traces of the walk operator, signed determinants, classes, final sum | all caps met; norm of K_E <= 6.711e-4 (< 6.9e-4); (2009) 6.23e-8 (< 67e-9); classes 81, 702, 10449, 138510; sum F^2 = 1.4284e-7 (< 144e-9); (2012) S < 0.0081210 |
| refL_hand3.c/.out | 4.5: closed surfaces with small area, pairs of pentagons | T_z(0) = 1.169419 at 0.415 (cap 1.188), 1.008540 at 0.26 (1.012), 1.106467 at 0.388, 1.004501 at 0.234; a pentagon has at most 2 partners at area 1 |
| refL_hand4.py/.out | 4.5: 116 scalar estimates of (1967) to (2015) | all met; closest (1982) 0.00331611 < 0.003317 and the last one, S 0.0081212 < 0.00813 |
| refL_refs.py/.out | line references of table 3.7 | all tags sit at the quoted lines or inside the quoted range |

Double precision was used in the .c files and is harmless there: the smallest margin in the march is 3.8e-6, the rounding error below 1e-12.

Author's scripts that I ran without changes: growth_certificate, guide_sizes, guide_sizes_shapes, guide_fl_sizes, finite_rank_ceilings, ceilings_one_sixteenth, horizon_bz, numbers_check. They print what the text says.

## (e) What I could not check

- The proofs in the Lean releases of October and November. I compared statements only. I compiled nothing.
- Theorem (C) and (AW.1) of run 2467 (inputs of Theorem TP), beyond their statements. The same for (AU.2), for the topology on the sectors used in Corollary C, and for (BN.4).
- The null-energy part of run 2456 and the inputs (H1) to (H6). The other rows of table 3.7 beyond the exact location of the statements.
- Phi(2D) <= 70 Phi(D)^2 is taken as cited (Lean kernel, according to the record).
- In 4.5 the monotonicity in beta of all constants, (2013) to (2015), was checked by hand and on a grid, not by a machine proof.
- The simulations of Section 5, the literature claims of Section 8, the credits in Section 9 beyond the line references, and the ARGUED drift 3v/(2 beta) of 2.1.

## (f) The three weakest places

1. **Rows 10, 11 and 20 of table 3.7, and with them item 2 of Section 0.** They rest on the calculus of null energy (H2), on the long hand expansion (1256), and for the pressure on (H6). All this is hand work in another file, spread over more than twenty thousand lines ((1241) is at line 21829 of transfer.md, (2411) at line 42934), without any counterpart in Lean. I checked the location and the wording of the statements only.
   If something in this paper is wrong, I would look here first. Nothing that the file marks PROVED depends on it.
2. **The step from the abstract theorems to Yang-Mills (3.5, 3.6, Corollary C).** Theorem VT needs (G) and (N) for *every* field of the family on one common domain, with constants that do not depend on the sector; Lemma 4 uses this for the limit of p along every ray. Theorem TP needs (C) and (AW.1) of run 2467. All this was read as statements and not compiled, neither by the author nor by me.
   And the thresholds are so small (exp(-10^27) at the very best, exp(-10^56) with all bands) that no numerical experiment could reveal a mistake.
3. **The long numerical chains with small margins.** Section 4.5 has about 120 caps and ends at 0.0081212 against 0.00813 (1 percent of room to 0.0082 if the rate is to be 1/6, 6 percent to 0.0086 for any rate). In Proposition G the tail tests come down to 2.00016 against 2. The sharper step has the margin 0.0075/b.
   I recomputed all of them and they are right. But any later change of a constant upstream breaks them, and for 4.5 the reader has to go to another file.

## Comparison with the earlier reports

I read the eleven reports refA to refK only after my own list was complete.
- Section 11 of the file describes them fairly. The corrections that they ask for and that concern the present text have been made.
- None of them found a failing step in a proof of this file, except the definition of f in 3.6 (Report D, repaired) and the false (1965) of run 2456 (Report G, repaired). I agree with both repairs.
- For 4.5 my numbers agree with those of Report G wherever both exist: (1982) 0.00331611, the final 0.0081212, the sum 1.4284e-7, the values T_z(0), the B_k and d_k of (2010) and (2011), (1995) 0.00021865, (1997) 0.00031085.
- For Proposition G my caps agree with the printed ones, which Report K confirmed in integers. The line 3d, 4d and the sharper step, which no earlier referee has seen, hold (the latter with Appendix 1).
- New in this report: the false clause in line 766 and 1/18 for every T >= 3; the complete proof of step (iii) and its validity for every n >= 7; a second full derivation of 4.5 with independent counts; 1/6 as the rate from 0.0082; the end of the sharper method at 0.0644; the size of eps_5 with all energy bands; and, as far as I can see, the points (b) 1 to 12.

## Appendix 1. A complete proof of step (iii) of the sharper test (repair for (b) 1)

*Notation.* a = a(b) = floor((8b+11)/14), r = b/a, eps = 1/b. The cap is x = e^u with u = -z/r, that is z = -(b/a) log x. L(w) = log(1+e^w) and phi(u) = f_r(e^u) = L(u) - L(ru)/r. X = x/(1+x), q = x^r, Q = q/(1+q), l = log(1+x). k = phi'(u) = X - Q, M = l + |u| Q, G = G_r(u) = M/k.
The hypothesis at b is: D_b(a;B) <= f_r(x) for the box B whose sides are clipped at b.

*Step 1 (one turn; no error term).* By (i) and (ii), a turn b -> b+1 at time a leads from the cap e^u to a cap e^{u_1} with phi(u_1) = (1+eps) f_{r(1+eps)}(e^u). Hence

  phi(u_1) - phi(u) = eps L(u) + (1/r)[L(ru) - L(ru(1+eps))] <= eps (L(u) + |u| L'(ru)) = eps M(u),

because L is convex. For u <= -3 and 1.7 <= r <= 1.76 the function k increases: k' = X(1-X) - rQ(1-Q), and the quotient of the second term by the first is r x^{r-1} (1+x)^2/(1+x^r)^2 <= 1.76 * e^{-2.1} * 1.11 < 1/4.
So phi is convex there, phi(u + eps G(u)) >= phi(u) + eps M(u) >= phi(u_1), and therefore u_1 <= u + eps G(u), as long as u + eps G(u) <= -3.

*Step 2 (G increases for u <= -3, 1.7 <= r <= 1.76).* M' = k + |u| r Q(1-Q), and

  M'k - Mk' = X(x-l)/(1+x) + Q^2 - 2XQ + l r Q(1-Q) + |u| Q X (r - 1 - rQ + X) >= XQ (4r - 5 - 4rQ) > 0,

using x >= l >= X, |u| >= 3, r >= 1.7 and Q <= e^{-5.1}.

*Step 3 (three turns, then the new time).* Let u_3 belong to the cap after the three turns. If G(u + 2.7 eps) <= 1.35, then the arguments of the three turns are at most u, u + 1.35 eps, u + 2.7 eps, so by step 2: u_3 - u <= 3 eps G(u + 2.7 eps).
Passing to the time a(b+1) by (i) raises the cap to the power a(b+1)/a(b); in z the new time drops out, and z' = -r(1+eps) u_3. (Here a(b) <= a(b+1) <= b is needed, and holds.) The wanted inequality z' >= 6.81 + (1+eps)(z - 6.81) is the same as r(1+eps)(u_3 - u) <= 6.81 eps. So it follows from

  T(eps,r,z) := 3 r (1+eps) G_r(-z/r + 2.7 eps) <= 6.81.

By step 2, T decreases in z and increases in eps.

*Step 4 (b >= 2000, all z >= 6.815).* r lies in [14/(8+11 eps), 14/(8-2 eps)], which is contained in [1.74879, 1.75022]. The maximum of T(1/2000, r, 6.815) over this interval is 6.80455 < 6.81, and G <= 1.2953 there. So the inequality holds for all b >= 2000 and all z >= 6.815.
By hand, at r = 7/4: x = 0.020385, q = 0.0010998, M = 0.024457, k = 0.018880, G = 1.2954, T = 6.8044; and |dT/dr| <= 0.14 on the interval, which adds at most 0.0002.

*Step 5 (96 <= b < 2000, all z >= 6.815).* The exact z' is a nondecreasing function of z. So if the inequality holds at z_i with a margin m > 0, it holds on [z_i, z_i + m/(1+eps)]. March in this way from z = 6.815 to a point z_end where T(eps,r,z_end) <= 6.8099; beyond it step 3 applies (r is in [1.7252, 1.7546] and G <= 1.3171). One always gets there with z_end <= 6.9782.
The march has 381,388 steps for all these b together, none fails, and the smallest value of b times the margin is 0.007524, at b = 102 and z = 6.815.

*Step 6 (the entries).* The hypothesis 2 log Z(n) - log Z(2n) <= 0.064 on (2n)^3 says D_{2n}(n;(2n)^3) <= 0.032 < f_2(0.0331) = 0.0320165. So the cap at (n;2n) is 0.0331 and z = -2 log 0.0331 = 6.816444 at b = 2n. Passing from the time n to a(2n) keeps z (n <= a(2n) <= 2n). If 2n >= 96, step 4 or 5 applies at once.
For even entries b in [24,96) direct computation gives z >= 6.81639 for all later sizes up to b = 96 (the minimum is at b = 33). For n = 7, ..., 11 the computation gives z >= 6.8387 at b = 96. So the statement holds for **all n >= 7**, with the same N = max(96,2n).

*Step 7 (the end).* From z_{b+1} - 6.81 >= (1+1/b)(z_b - 6.81) one gets z_b - 6.81 >= (b/N)(z_N - 6.81) >= b/(200N) for all b >= N. Take b at least as large as the longest side of B. Then the clipped box is B itself, and S(a(b);B) <= e^{-z_b a(b)/b} <= e^{-a(b)/(200N)} < 1.
So the top eigenvalue is simple, and every other one is at most e^{-1/(200N)} times it. (A side that has reached its final length is left alone. Then the cap does not grow in that turn, because f_r increases with r.) QED

Programs: refL_fold_proof.c/.out (steps 4, 5 and 6; double precision, smallest margin used 3.8e-6) and refL_small_n.py/.out (n = 7 to 13, 50 digits).
