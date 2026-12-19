# FINISH row 2143 panel answer (Claude Opus)

Status: complete (see RESULT at the end). Labels: PROVED (by me here, not checked), CITED (lane row or literature), ARGUED, GUESSED, GUIDE (floating-point or Monte Carlo, never a proof step).

Author: Claude Opus 5.5, FINISH row 2143 (panel rows 2142-2144). Research text only. No repository file edited. No other panel file read.

Sources read in full or in the cited range: the brief; `library/gap-consumer2-astra62.md` (row 2139, whole note); `library/gap-crux-skeleton-combined.md` section 0b; `library/gap-mechanism-lit-luna.md` ranked list; `library/gap-ineq-search-astra62.md` sections H and survivors; `library/gap-flatprice-astra62.md` lines 1-60 (row 2130); `library/gap-sfsheet-repair-astra62.md` lines 60-125 (two-colour graph G); FINISH Kill-kinds paragraph and rows 2120, 2122, 2124, 2126, 2133, 2135; `ym4d-term/GapChain/CubicSeed.lean` lines 120-175.

Novelty searches (lane `library/` and `FINISH.md`, case-insensitive): "two-constant", "harmonic measure", "zero-free", "Fisher zero" (many hits: the complex-analytic continuation route is ON FILE, so I do not propose it); "Renyi" (on file: the Renyi form of the cubic defect is known); "Nishimori" (on file, brainstorm idea O); "Ramanujan" (3 files, none about the transported operator), "Bordenave" (0), "local spectral radius" (0), "quenched Lyapunov" (0), "Alon-Boppana" (0).

## M1 test criterion (written before the run)

Object. On the row-2116 two-colour graph G (selected colours {0,1}) of the 6^4 torus, the transported adjacency A_U has 4x4 blocks M_p with X_p = <x_v, M_p x_w>. So the selected-spin weight is exp((beta/2) x.A_U x). Row 2130's pencil gives the walk test r(beta) s < 1, with s + 5/s = lambda. This is equivalent to lambda < 1/r(beta) + 5 r(beta). The threshold is 5.364 at beta = 1 and 4.475 at beta = 2.

Measured quantity. Draw complementary links i.i.d. Haar (3 samples, seed 2143). Take rho_loc, the median over 8 roots of ||A^{12} d|| / ||A^{11} d||, where d is a unit vector at the root. Record also the Rayleigh lower bound on lambda_max(A_U).

Kill rule (K3 for M1 at beta). M1 dies at beta if rho_loc >= 1/r(beta) + 5 r(beta). Haar is the least coherent law. The Wilson marginal of U has density Z(U)/Z_W >= 1/Z_W, and Z(U) is largest at flat U (row 2130). So Gibbs-typical fields are at least as coherent as Haar-typical fields (ARGUED, not proved). If M1 survives at beta = 1, report beta_H = sup{beta : 1/r + 5r > rho_loc}. This is the largest coupling M1 could ever reach. Sanity checks fixed in advance: the flat field gives lambda_max = 6 and degree 6. The constant-flux field t = pi/3 has Rayleigh quotient 2 + 4 cos t = 4 on its Bloch vector (row 2130, eq. (2)).

## 0. My reading of the wall, in one paragraph

Every lane method that passed 0.7 expands the selected-link O(4) spins conditionally on the complementary links U. Their weight is exp((beta/2) x.A_U x) (row 2116 graph G; rows 2120 and 2130). The expansion converges when r(beta) rho(B_U) < 1, where B_U is the transported nonbacktracking operator. The kills fall into two kinds. First, a bound that is uniform in U fails at the flat or constant-flux fields (rows 2130 and 2133). Second, an average of the walk sum over U on a fixed torus is dominated by rare, globally coherent fields (row 2120: 5^m growth). Neither kind measures what a Gibbs-typical U does to the walk. The mechanisms below use exactly that quantity: the spectrum of A_U for a typical field, which is a question about incoherence. Rare coherent patches are handled as a probability, never as a majorant.

## 1. Mechanism M1: spectral-coherence split with multiscale bookkeeping

### (a) The mechanism in plain words

Call a block Q good if the transported adjacency on Q is incoherent: lambda_max(A_U on Q) <= lambda_0 for a fixed lambda_0 < 1/r(beta) + 5 r(beta). On a good block, row 2130's pencil s^2 - lambda s + 5 = 0 gives r(beta) s < 1, so the selected-pair walk contracts. Bad blocks are blocks where the transports are coherent over the whole block. In M1 they are never majorized. They enter only through their Gibbs probability, controlled by a chessboard estimate (CA-II Lemma 8.7, cited in row 2130). The chessboard estimate replaces independence in a Frohlich-Spencer / von Dreifus-Klein multiscale analysis. The walk weights are positive after the norm, so there are no resonances. Where a block is bad, M1 uses the trivial bound |conditional covariance| <= osc F osc H on that block.

Why M1 escapes the ruled-out items:
- Frozen-exterior cap (rows 2120, 2130, 2133). M1 claims no uniformity in U. The constant-flux exterior t = pi/6 has lambda = 2 + 4 cos(pi/6) = 5.46 > 5.364, so M1 calls it bad. That is correct, because it is coherent. The flat exterior has lambda = 6 and is also bad.
- Row 2130's other kill: "coarse flatness has probability >= 1/9". M1's badness is not a cycle-angle condition. A Haar-random field has most of its single four-cycles "flat" in row 2130's sense (Haar mass p(2.28) = 0.88 for angle < 2.28). Its transported spectrum is still incoherent (measured below: lambda about 4.65). Many locally flat cycles do not make a block bad. Only coherence of the whole block does.
- Row 2120 (Haar-integrated trace grows like 5^m). M1 never averages a walk sum over U. It averages indicators of badness.
- Row 2135 (Gibbs-mean single-link damping) and row 2137 (local staple-pair pole). M1 uses no single-link damping and no local expansion. Its gain is a global, spectral cancellation of random transports. This is the Ramanujan effect: random connections on a 6-regular graph push the top of the spectrum from 6 towards 2 sqrt 5.
- Bakry-Emery, one-update tests, Griffiths: none is used.

### (b) The named inequality

(SC_1) Take beta = 1, the lane's family (all-even rectangular four-tori, every period >= 26) and a fixed partition into 6^4 blocks Q. Let Bad_Q be the event that the transported adjacency of the reflection double of Q (the 12^4 torus that reflections of Q generate, which makes the event chessboard-compatible) has lambda_max >= 5. Then the chessboard norm z_mu(Bad) <= 1/(3^4 e), which is about 4.5e-3.

On the complement, r(1) s(5) = 0.2402 x 3.618 = 0.869 < 1 (PROVED arithmetic, row 2130's pencil CITED). Through the multiscale analysis, (SC_1) gives exponential decay of E_U[Cov(F, H | U)] for neutral local F, H at beta = 1. Together with M3 (the U-part of the covariance), this is clustering at beta = 1. Clustering controls the shell term (9) of row 2139 and the remainder.

Proof obligations, all open and not proved here:
- (O1) A block version of "r s(lambda_Q) <= theta < 1 implies contraction". This needs the pencil with a block boundary. ARGUED by a Schur test with the Perron vector of the block.
- (O2) Multiscale bookkeeping with chessboard in place of independence. ARGUED (standard form).
- (O3) The U-part of the covariance: M3.
- (O4) The rarity bound z_mu(Bad) itself. This is the heart. The chessboard norm is at most the Haar mass of globally coherent fields, per site, times e^{f_0 - f_W}. Here f_0 is the flat O(4) free energy per site and f_W the Wilson one (row 2130's bound 1 <= Z(U) <= Z_0). The Finner/Holder upper bound on f_0 (log(2 I_1(6)/6) = 3.02 per site at beta = 1) is far too weak. A useful upper bound on f_0 - f_W is the missing number.

### (c) Smallest refutation test, criterion fixed before the run, and the result

Criterion as registered above ("M1 test criterion"): kill at beta if the median Haar local ratio rho_loc (k = 11) is >= 1/r(beta) + 5 r(beta). I also ran the same quantity on Wilson-typical U (heat bath). These runs are GUIDE only (floating point and Monte Carlo; the Rayleigh quotient is a lower bound on lambda_max). Scripts and outputs are in `p2143/`: `transported_spectrum.py` (`run6.out`, `haar8.out`, `converge6.out`) and `gibbs_spectrum.py` (`gibbs6.out`, `gibbs8.out`).

Sanity checks, both passed. The flat field gives degree 6 and lambda_max = 5.96 after 60 iterations (expected 6). The constant-flux field t = pi/3 gives Rayleigh quotient 4.000000 with residual 1e-15 on its Bloch vector. Row 2130 eq. (2) predicts 2 + 4 cos t = 4. Every M_p is orthogonal to 7e-16. The Gibbs plaquette means are 0.24 (beta = 1), 0.36 (1.5), 0.50 (2.0) and 0.635 (2.4). These agree with the standard SU(2) values.

| field (6^4 unless stated) | lambda_max Rayleigh lower bound | median local ratio k=11 | threshold 1/r+5r | verdict |
|---|---:|---:|---:|---|
| Haar, 3 samples (3000 iterations: 4.6484) | 4.62 - 4.65 | 4.37 - 4.40 | 5.364 at beta=1 | passes at 1 |
| Haar, 8^4, 2 samples | 4.634, 4.640 | - | - | no volume growth seen |
| Gibbs beta = 0.8 | 4.64 - 4.67 | 4.37 - 4.42 | 6.106 | passes |
| Gibbs beta = 1.0 | 4.64 - 4.65 | 4.39 - 4.42 | 5.364 | passes, margin 0.7 |
| Gibbs beta = 1.0, 8^4 | 4.639, 4.643 | 4.38, 4.40 | 5.364 | passes |
| Gibbs beta = 1.5 | 4.65 - 4.68 | 4.36 - 4.43 | 4.626 | fails (just) |
| Gibbs beta = 2.0 | 4.80 - 4.81 | 4.46 - 4.55 | 4.474 | fails |
| Gibbs beta = 2.4 | 5.17 - 5.22 | 4.76 - 4.83 | 4.494 | fails |

Caveats. The local ratios at k = 11 are still rising (flat field: 5.53 at k = 11 against its limit 6), so they understate the local growth. The Rayleigh lambda_max is the more reliable number; the 3000-iteration run converged to 4.648. On a 6^4 torus the walk at k = 11 already wraps, so local and global numbers nearly coincide. Rare coherent blocks (Lifshitz tails) were not resolved at these volumes.

Result. M1 survives its registered necessary test at beta = 1 with a wide margin: r(1) s(4.65) = 0.71. At beta = 1 the typical Gibbs field is as incoherent as a Haar field. Gibbs coherence becomes visible only from beta about 2. The pencil converts lambda = 4.648 into a largest passing coupling of 1.469. So the walk form of M1 can reach at most about beta = 1.45 to 1.47 (GUIDE). At beta = 1.5 and at beta = 2 the typical Gibbs field already fails the test, so M1 in this form dies there (GUIDE kill, kind K3 for the style).

### (d) A cap that holds for every field (PROVED)

For every complementary field U on every allowed torus, rho(B_U) >= sqrt 5. Proof: each block M_p is orthogonal, so tr(A_U^2) = sum over nodes and their 6 neighbours of tr(M M^T) = 24 |V|. The 4|V| eigenvalues of A_U therefore have mean square 6, so one eigenvalue has lambda^2 <= 6 < 20. For that lambda, the roots of s^2 - lambda s + 5 = 0 are nonreal with |s| = sqrt 5. By the pencil of rows 2120/2130 (CITED) they are eigenvalues of B_U.

Hence r(beta) rho(B_U) >= r(beta) sqrt 5 >= 1 for every U once beta >= beta_R, where r(beta_R) = 1/sqrt 5. The exact rational series with a tail bound gives r(2.08) < 1/sqrt 5 < r(2.09), so 2.08 < beta_R < 2.09 (PROVED in exact rationals: `p2143/beta_R.py`, output `beta_R.out`). The pencil step is CITED: rows 2120/2130 and the Ihara-Bass formula for orthogonal connections (R_wv = R_vw^T). This is the **Ramanujan wall**. No exterior, Gibbs average or selection with degree 6 lets a test of the form r(beta) rho(B_U) < 1 pass beta_R. The band's upper end, about 2, lies just below this wall. That is the reason M2 below matters. The wall is a cap on this family of tests, not a statement about Yang-Mills.

## 2. Mechanism M2: a decoherent selection (axial colouring)

### (a) The mechanism in plain words

Part of the coherence in the two-colour graph is built in. Each K_{2,2} four-cycle has an identity word on one side (row 2130: "the word at their common endpoint is the identity"). So around it B_U is flat in SU(2)_L for every U. This lifts the Haar-typical top eigenvalue from the Ramanujan value 2 sqrt 5 = 4.472 to 4.648, and it costs M1 the range 1.47 to 2.09.

M2 selects all links of one axis (axis 0) instead. Each (0,j) plaquette then has its two axis-0 links selected and opposite, with transports x -> U_j x U_j'^* by single complementary links on both sides. G becomes a stack of Z^3 lattices, again 6-regular. No cycle has an identity word on either side. The (j,k) plaquettes with j, k != 0 become a direct interaction among complementary links: a 3D Wilson theory on each slice, coupled through Z(U).

Escapes: the same as M1. In addition, the frozen-flat cap of M2 is 3D O(4) on Z^3 per slice, not O(4) on G. The literature value is about beta_c = 0.94 (CITED from memory, GUIDE). It is not relevant to M2, which claims no uniformity in U.

### (b) The named inequality

(SC_2) Take beta = 6/5, the same family and 6^4 blocks, with Bad_Q := {lambda_max(A_U^{axial} on the reflection double of Q) >= 4.75}. Then z_mu(Bad) <= 1/(3^4 e). On good blocks r(6/5) s(4.75) = 0.2835 x 3.17 = 0.90 < 1 (arithmetic; threshold 1/r + 5r = 4.945 at 6/5).

This feeds clustering at 6/5 through the same multiscale bookkeeping. The U-part is now a 3D gauge field plus the Z(U) coupling. Its control is an added obligation (O3'), not covered by M3 as written.

### (c) Test and result (same registered criterion; `axial_spectrum.py`, `gibbs_axial.py`; outputs `axial6.out`, `gibbs_axial6.out`; GUIDE)

| field | lambda_max lower bound | median local ratio k=11 | threshold |
|---|---:|---:|---:|
| Haar, 3 samples | 4.448, 4.457, 4.474 (= 2 sqrt 5 = 4.472 within error) | 4.20 - 4.25 | - |
| Gibbs beta = 1.0 | 4.48 - 4.53 | 4.27 - 4.29 | 5.364 |
| Gibbs beta = 1.2 (`gibbs_axial6_b12.out`) | 4.55 - 4.57 | 4.31 - 4.33 | 4.945 (passes; r s = 0.79 - 0.80) |
| Gibbs beta = 1.5 | 4.59 - 4.65 | 4.35 - 4.42 | 4.626 (borderline) |
| Gibbs beta = 2.0 | 4.78 - 4.87 | 4.55 - 4.56 | 4.474 (fails) |

Result. At Haar level M2 removes the built-in coherence completely: the spectrum edge sits at the Ramanujan value. So M2's reach would be the wall, 2.08 < beta_R < 2.09. Under the Gibbs law M2 gains margin at beta <= 1.25. At beta = 1 the measured lambda (4.48 to 4.53) leaves the walk test passing up to 1.70 to 1.89 if lambda did not grow with beta. It does grow, so the self-consistent limit is near 1.5. But it is borderline at 1.5 and fails at 2: the Gibbs field's own coherence (lambda about 4.8) is what remains. M2 survives its test at 6/5 (measured: lambda 4.55 to 4.57 against 4.945, a margin of 0.38; the M1 colour selection would give about 4.65 there) and dies at 2 (GUIDE).

Conclusion from M1 and M2 together (ARGUED from GUIDE numbers): the obstruction in (1.5, 2] is no longer the lattice structure of G. It is the physical coherence of the Gibbs field at plaquette mean about 0.5. A walk test with per-step weight r(beta) cannot absorb it, because at beta = 2 the margin to the wall is only r(2) sqrt 5 = 0.968.

## 3. Mechanism M3: the complementary marginal is a strongly coupled gauge field

### (a) The mechanism in plain words

The covariance splits as Cov(F, H) = E_U[Cov(F, H | U)] + Cov_U(E[F|U], E[H|U]). M1 handles the first term. The second term is a covariance under the U-marginal, whose density against Haar is Z(U)/Z_W (row 2130). On good blocks, log Z(U) has a convergent closed-walk expansion. Its terms are Wilson networks of U with coefficients r(beta)^length.

The shortest U-dependent term comes from the K_{2,2} four-cycles. Each edge carries the first Gegenbauer harmonic 4 r(beta) (x . M y), and E[x_a x_b] = delta_ab / 4. The x -> x H_z right multiplication has trace 4 (tr H_z / 2) on R^4. So the term is 4 r(beta)^4 (tr H_z / 2) (ARGUED, leading order; the arithmetic is by hand here). Thus the U-field is a gauge theory on the complementary sublattice. Its minimal loops are the physical 2x2 perimeters H_z, with effective coupling beta_eff = 4 r(beta)^4: 0.0133 at beta = 1, 0.056 at 1.5, 0.141 at 2. That is deep strong coupling. For comparison, the lane's full KP holds for a plaquette activity r_1(7/10) = 0.1715 (CITED, rows 2116-2119).

The mechanism has two uses:
- (i) It closes the second term by an ordinary strong-coupling cluster expansion of the effective U-theory on good blocks.
- (ii) It gives the rarity of coherent blocks (obligation O4) self-consistently. Under a strongly coupled U-measure, coherence of a whole block is a volume-order large deviation.

Escapes: no exterior uniformity and no single-link damping. It is not the Nishimori identity, which is on file (brainstorm idea O). It uses no tower property, only the expansion of log Z(U).

### (b) The named inequality

(EC_1) At beta = 1, on the lane's family, restrict to the event that every block is good in the sense of (SC_1). There the effective U-gas (connected closed-walk clusters of log Z(U)) satisfies the KP inequality. The activity of a connected cluster of total walk length n >= 4 is at most 4 (r(1) s)^n <= 4 (0.869)^n. The shortest clusters, the K_{2,2} cycles, have activity 4 r(1)^4 = 0.0133 (ARGUED). The second term Cov_U(E[F|U], E[H|U]) then decays exponentially. Together with (SC_1), this gives clustering at beta = 1.

### (c) Test and result

The smallest refutation test is a necessary condition. If Gibbs means of the 2x2 complementary holonomy are much larger than the strong-coupling scale, the effective theory is not strongly coupled. The criterion, fixed before the run: kill if the Gibbs mean of tr(H_z)/2 at beta is >= r_1(7/10) = 0.1715 (the lane's KP activity) at beta <= 2.

Result (`loops2x2.py`, `loops2x2.out`; GUIDE, 2 configurations per beta, statistical error about 0.006 per configuration): W(2x2) = 0.006 and 0.008 at beta = 1, -0.003 and 0.012 at 1.5, -0.001 and 0.007 at 2.0. All are far below 0.1715 and consistent with the r^4 scale. M3 survives. The test is weak: it checks only the shortest loop, and it cannot see the entropy of long effective loops. That entropy is the real content of (EC_1).

## 4. What is new, what is not, and the next decisive step

- New (as far as the searches above show): spectral coherence of A_U as the good/bad criterion; the Gibbs-typical value lambda about 4.65 (versus the worst case 6) and its flat dependence on beta up to 1.5; the Ramanujan wall beta_R in (2.08, 2.09) for the whole r rho(B_U) test family; the axial selection that removes built-in coherence; and the effective coupling 4 r^4 of the complementary marginal.
- Not new: chessboard estimates (CA-II Lemma 8.7, row 2130), the pencil (rows 2120, 2130), multiscale analysis as a method (Frohlich-Spencer).
- Nothing here moves the yardstick. Strong endpoint 7/10, weak endpoint existential, no proved lemma inside the band. Every beta > 7/10 statement above is GUIDE or ARGUED.
- The decisive open number is obligation O4: an upper bound on the chessboard norm of block coherence at beta = 1, which needs f_0 - f_W per site. A cheap next check: Monte Carlo the distribution of lambda_max on 6^4 blocks at beta = 1 and read off its upper tail (is P(lambda >= 5) below 4.5e-3 per block?). That is a guide for O4, not a proof.

RESULT: M1 spectral-coherence split (good = lambda_max(A_U on block) below 1/r+5r, bad blocks paid by chessboard probability in a multiscale analysis) passes its registered necessary test at beta = 1 (GUIDE: Haar and Gibbs typical lambda_max about 4.65 on 6^4 and 8^4 versus threshold 5.364; r(1)s = 0.71) and dies in walk form at beta = 1.5 and 2 (Gibbs lambda 4.66-4.68 and 4.80 versus 4.626 and 4.474; largest passing beta about 1.47); M2 axial (decoherent) selection reaches the Ramanujan edge at Haar level (lambda = 2 sqrt 5) and passes at beta = 6/5 but fails at 2 under Gibbs (lambda 4.78-4.87); M3 the complementary marginal is a strongly coupled gauge field with effective coupling 4 r(beta)^4 (0.013 at 1, 0.141 at 2), and its necessary test passes (Gibbs W(2x2) below 0.012 versus kill level 0.1715); PROVED here: rho(B_U) >= sqrt 5 for every field, so every test of the form r(beta) rho(B_U) < 1 is capped at beta_R with 2.08 < beta_R < 2.09; no yardstick change; open core: the chessboard rarity of coherent blocks (O4).
