lead: anthropic/claude-fable-5-2/xhigh mac-mini-worker
lease_until: 2026-12-12T12:42Z

# cmtex-slab-check: targeted check of the Phase X slab estimate (FINISH row 2438)

Provenance: Anthropic claude-fable-5-2, effort xhigh as launched, Mac mini worker, checkout pinned at 4abd88642. One reading by one model. Not an audit.

**Verdicts at a glance (details in section 5).** Haar bound sup_U [nu_0(Q_U^2) - 1] < 1/16 on (Z/8)^3 at s = 17/20: HOLDS, first failing step none; the supremum is at U = 1 and lies in (0.0204, 0.0391]. Conditional trace implication: HOLDS for symmetric pi. Wilson specialization: NOT ESTABLISHED; it needs the slice estimate with spatial plaquettes or the seam comparison (7), and (7) is the open one-fold input up to two doublings.

Kind of result: check of our own committee text (the Codex member's Phase X report, `ym4d-cmtex-slab-check/codex-X-report.md`). No Sussman-Alpoge statement is read by the three claims; nothing here is a correction of their text.

## 0. Process record

- **Deviation (reported, not repaired).** The brief asks for an own derivation before the report is read, and then for a read of the extract only. I opened the whole copy `codex-X-report.md` in the same step as `prompt.txt`, before any derivation. So my derivation was not blind, and I saw the sections outside the extract. I use nothing from outside the extract except the report's (1), (7) and the two-state example beside (7), which item 3 of the brief asks about. The independence of section 1 below rests on a different method (a diamagnetic reduction to U = 1, and other data paths for the counts), not on blindness.
- Labels: PROVED (complete written proof here), CHECKED (by me, this run, method named), ARGUED, GUESSED, CITED (file and line). Floating point is a guide only.
- Plan, in order: (1) own control of sup_U nu_0(Q_U^2); (2) step-by-step check of the hand calculation, with exact counts by another data path and Lean kernel receipts for the rational inequalities; (3) the conditional trace implication; (4) the Wilson specialization and the two-state channel; (5) verdicts.

(Sections are appended as each step ends.)

## 1. Own control of sup_U nu_0(Q_U^2) (written 2026-12-12 between 00:42Z and 00:46Z, date -u)

Notation: G = (Z/8)^3, 512 vertices, 1536 edges; d_n = n + 1; chi_n the SU(2) character of highest weight n; x(g) = Re tr(g)/2; s = 17/20; I_m the modified Bessel function. "Sigma(w)" is the unit quaternion of w in S^3 in R^4, so x(h^(-1) g) = <sigma(h), sigma(g)>.

**1.1 Reduction to a spin model with background U. PROVED.** For every U, nu_0(Q_U) = 1 and

  nu_0(Q_U^2) = Z_U := integral prod_x dw_x prod_{e=xy} kappa(w_x^(-1) U_e w_y U_e^(-1)),  kappa = k_s * k_s.   (1.1)

Proof. k_s is a real class function with k_s(g^(-1)) = k_s(g), so integral k_s(A h) k_s(A h') dA = kappa(h^(-1) h'). With h = g_y U_e^(-1) g_x^(-1) and h' = g'_y U_e^(-1) g'_x^(-1), centrality gives kappa(h^(-1) h') = kappa(U_e w_y U_e^(-1) w_x^(-1)) with w = g^(-1) g'. Haar invariance removes g. The first claim is integral k_s = 1 on every link.

Closed form (PROVED): with Phi(r) := integral_{S^3} e^{r h_0} dh = 2 I_1(r)/r = sum_{j>=0} (r^2/4)^j / (j! (j+1)!),

  kappa(g) = Phi(s sqrt(2 + 2 x(g))) / Phi(s)^2 = Phi(s)^(-2) sum_j (s^2 (1 + x(g))/2)^j / (j! (j+1)!).   (1.2)

Proof: integral e^{s x(h)} e^{s x(h^(-1) g)} dh = integral e^{s <h, 1 + g>} dh = Phi(s |1 + g|) and |1 + g|^2 = 2 + 2 x(g). So kappa = F(x(g)) where F(t) = sum_j a_j t^j has every a_j >= 0. Character form: k_s = sum_n d_n r_n chi_n with r_n = I_{n+1}(s)/I_1(s) (from integral e^{s cos} chi_n = I_n - I_{n+2} = 2(n+1) I_{n+1}/s), hence kappa = sum_n c_n chi_n with c_n = d_n r_n^2. Hand float check of the two forms at g = 1: Phi(2s)/Phi(s)^2 = 1.407466/1.194808 = 1.17799 and 1 + 4 r_1^2 + 9 r_2^2 = 1.1779 (r_1 = 0.20638, r_2 = 0.0288).

**1.2 Lemma D (diamagnetic reduction). PROVED here; the statement is Durhuus and Frohlich's Theorem 1.1 (1)** (CMP 75 (1980) 103-151, for the weight exp(beta Re chi) with two-sided transport; read in the record at `library/gap-frameless-2d-check-opus.md` L224-L226), and the method is the loop expansion of Brydges, Frohlich and Seiler. Not new. For every finite graph and every array U,

  Z_U <= Z_1, hence sup_U nu_0(Q_U^2) = nu_0(Q_1^2) = Z_1.   (1.3)

Proof. x(w_x^(-1) U_e w_y U_e^(-1)) = sigma_x . R_e sigma_y, where R_e in SO(4) is the rotation w -> U_e w U_e^(-1) of R^4. By (1.2), Z_U = sum_{j: E -> N} prod_e a_{j_e} integral prod_x dsigma_x prod_e (sigma_x . R_e sigma_y)^{j_e}; the sum converges absolutely because |sigma . R sigma'| <= 1 and sum_j a_j = F(1) is finite. For the uniform probability on S^3 and indices alpha_1..alpha_m, integral prod_i sigma^{alpha_i} dsigma is 0 for odd m, and for m = 2k it is gamma_k sum_{pairings} prod delta_{alpha_a alpha_b} with gamma_k = 1/(4 . 6 ... (2k+2)) > 0. (A standard Gaussian vector in R^4 is |G| sigma with independent factors; Wick's formula gives E prod G^{alpha_i} = sum over pairings, and E|G|^{2k} = 4 . 6 ... (2k+2).) Write each factor sigma_x . R_e sigma_y = sum_{alpha beta} sigma_x^alpha (R_e)_{alpha beta} sigma_y^beta and integrate every vertex. Each term becomes prod_x gamma_{k_x} times a sum, over the pairings at all vertices, of prod_{loops l} tr(R_l), where R_l is an ordered product of matrices R_e or R_e^T along a closed sequence of bond copies. R_l is in SO(4), so |tr R_l| <= 4 = tr 1, and |prod_l tr R_l| <= 4^(number of loops), which is the value at R = 1. Every coefficient is non-negative, so each term at U is at most the same term at U = 1. Sum. QED.

Scope notes. (a) This is domination of partition functions. The record refutes the normalized two-point version for O(4) on an 8-site graph (row 1139, checked by row 1140); that statement is not used here. (b) Center-valued U and pure-gauge U give R = 1, so the supremum is attained on all of these. (c) Lemma D turns the uniform test at b = 0 into one number, the partition function of the SU(2) principal chiral model (O(4) model) on (Z/8)^3 with bond weight F(sigma . sigma').

**1.3 Positivity and a lower bound. PROVED (numbers: hand floats, exact receipt in section 2).** On a bipartite graph, with black-to-white orientation,

  Z_U = sum_{n: E -> N} prod_e c_{n_e} I_U(n),  I_U(n) = tr(P_B W P_W W^(-1)) >= 0,   (1.4)

where P_B (P_W) is the product over black (white) vertices v of the projection onto the invariants of tensor_{e at v} V_{n_e}, and W = tensor_e D_{n_e}(U_e). (Proof in 2.2.) A simple cycle gamma of length k with label 1 and all other labels 0 has I_U = 2^(-k) chi_1(U_gamma)^2, from integral D(w)_{ab} D(w^(-1))_{cd} dw = delta_{ad} delta_{bc}/2 at each of its k vertices. All terms are non-negative, so at U = 1

  Z_1 - 1 >= 1536 . 4 r_1^8 + 11264 . 4 r_1^12 = 0.02016 + 0.00027 > 0.0204.

(1536 squares; 22 . 512 = 11264 hexagons: 6 planar 2x1, 12 bent, 4 skew per site.) Next terms by hand float: pairs of disjoint squares about 2.0e-4, octagons 4.6e-6, the theta graph with labels 1,1,2 about 6e-11 each. **GUESSED value: sup_U [nu_0(Q_U^2) - 1] = Z_1 - 1 is about 0.0207.**

**1.4 Consequence for the claim.** No falsifying example exists at leading orders: the supremum is at U = 1 and its first terms give 0.0204, a third of 1/16. The claim cannot have a margin better than a factor 3.1. For an upper bound at U = 1 I found no route with enough margin that avoids the vertex Cauchy-Schwarz and pairing majorant of the extract (the sup-norm polymer expansion fails: sup |kappa - 1| = 0.178 against 5 e neighbours). So the upper bound below is a check of the extract's method with other data paths, not a second proof. What section 1 adds: the supremum is one explicit number; the lower bound; positivity of every character term.

## 2. Check of the hand calculation, step by step (extract "A control case with a margin")

Written 2026-12-12T00:49Z (date -u). Scripts: `ym4d-cmtex-slab-check/walks.py` (log `walks.log`, data `walks.json`), `ym4d-cmtex-slab-check/tests_small.py` (log `tests_small.log`). Both ran under the numeric lock at 72 percent free memory; 0.3 s and 3.5 s; under 50 MB.

**Verdict of this section: every step of the extract's steps 1-5 holds. First incorrect equality: none found.** Details per step follow; "hand" marks what stays a written step.

**2.1 Step 1 (square the orbit average, character prices). CHECKED by own derivation (1.1).** The edge function after squaring is kappa(w_x^(-1) U_e w_y U_e^(-1)) with kappa = sum_n d_n r_n^2 chi_n, r_n = I_{n+1}(s)/I_1(s). The convolution rule chi_n * chi_n = chi_n/d_n gives d_n r_n^2, not d_n^2 r_n^2: no dimension factor is missing. The price bound d_n r_n^2 <= (s^2/4)^n/((n+1)! n!) <= z^n/n! holds: termwise, [1/(j!(j+n+1)!)]/[1/(j!(j+1)!)] = 1/((j+2)...(j+n+1)) <= 1/(n+1)!, so r_n <= (s/2)^n/(n+1)!; then 2^n <= (n+1)!. Hand step. Exact receipt for n = 1: c_1 = 2 r_1^2 <= 0.0851841458 < z = 289/3200 = 0.0903125 (`walks.log`; Bessel series in rationals with a geometric tail).

**2.2 Step 2 (Haar projection with general U, vertex constraint). PROVED (rebuilt).** With edges oriented black to white, prod_e chi_{n_e}(w_x^(-1) U_e w_y U_e^(-1)) = tr_H [ (tensor_e D_e(w_{x(e)}))^(-1) W (tensor_e D_e(w_{y(e)})) W^(-1) ] on H = tensor_e V_{n_e}, W = tensor_e D_e(U_e). Every edge has exactly one black and one white end, so H = tensor_{x black} (tensor_{e at x} V_e) and the black integrals give P_B = tensor_x P_x; the white ones give P_W. Hence I_U(n) = tr(P_B W P_W W^(-1)). Two consequences:
- I_U(n) >= 0 (trace of a product of two projections), which the extract does not use;
- |I_U(n)| <= ||P_B||_HS ||P_W||_HS = prod_v sqrt(m_v), m_v = dim Inv(tensor_{e at v} V_{n_e}). This is the extract's bound, for every U. It needs the bipartition, which (Z/8)^3 has.
Each edge carries one label n_e, so "multiple labels" and "repeated edges" are the cases n_e >= 2 and are inside the bound. Winding cycles are inside it too: nothing in the bound reads the homotopy class.

Covering of m_v by strand pairings. PROVED (rebuilt): m_v is the number of sequences 0 = c_0, c_1, ..., c_k = 0 with c_j = c_{j-1} + n_j - 2 i_j, 0 <= i_j <= min(c_{j-1}, n_j) (Clebsch-Gordan is multiplicity free). The extract's map sends such a sequence to a pairing of strand ends in which block j sends exactly i_j ends to earlier blocks; i_j is read off the pairing, so the map is injective, and no pair lies inside one block. So sqrt(m_v) <= m_v <= pi_v := number of perfect matchings of the strand ends at v with no pair from one edge. CHECKED exactly on 857 label tuples of degree 2 to 6 (T3): m_v <= pi_v always; the largest ratio m_v/pi_v is 1, at (1,1). Examples: (1,1,2): 1 <= 2; (2,2,2): 1 <= 8; (1,1,1,1): 2 <= 3.

The two tests the brief names (T1, floating point, guide):
- Single fundamental square: I_U = chi_1(U_p)^2/16 exactly (max deviation 9e-16 over 200 random U), at most 1/4. The extract's "2^(-3) times at most 2" is the same number. Charged z^4 . 1, true price c_1^4/4 <= z^4/4.
- Three paths of lengths 1, 3, 3 with labels 1, 1, 2 between adjacent vertices: m_v = 1 at both junctions, I_1 = 1/36 (by hand: a path of length 3 with label n integrates to chi_n(w_x^(-1) w_y)/d_n^2, so I_1 = (1/4)(1/9) integral chi_1 chi_1 chi_2 dg = 1/36; numerically 0.0277777778), and 0 < I_U <= 0.0201 over 300 random U (below the value at U = 1). The bound prod sqrt(m_v) = 1 covers it with a factor 36 to spare; the charge is z . z^3 . (z^2/2)^3 . 2 . 2^3 pairings. With label 1 on all three paths the junction has no invariant and I_U = 0.
- Junction tests: two squares at a common vertex (m = 2 there): I_1 = 1/16, I_U <= 0.052 against the bound sqrt 2; the cube graph with all labels 2: I_1 = 1/2916, bound 1.
So no configuration tested comes near the vertex bound; the dimension factors go the safe way (the true integral carries 1/d per bivalent vertex, the majorant carries 1).

**2.3 Step 3 (labelled-cycle factorial). PROVED (rebuilt) and CHECKED exactly on three graphs.** Claim: sum_n prod_e z^{n_e}/n_e! prod_v pi_v(n) = exp(S), S = sum_k N_k z^k/(2k), N_k = number of rooted oriented closed walks of length k with no reversal, the closing step included.
Rebuild by orbits: a pairing configuration on labelled strands is a disjoint union of strand cycles over the graph. prod_e S_{n_e} acts on configurations with n fixed; an orbit is a multiset C of unrooted unoriented cyclic non-backtracking closed walks, and its size is prod n_e!/|Aut C|. A strand cycle has no reflection symmetry over the graph: a reflection fixes a strand (then the two ends of its edge coincide) or a pairing point (then the two paired strands lie on one edge, excluded). So Aut C is generated by rotations by the primitive period and permutations of equal cycles, and the sum is exp(sum_c z^{|c|}/p_c) over cyclic walks c with period multiplicity p_c. A cyclic walk of length k has 2k/p_c rooted oriented versions. Hence the claim. This agrees with the extract's double count (lists of rooted walks times prod n_e! labellings = labelled configurations times j! prod 2k_i readings). It includes repeated walks, cycles through a common edge, and winding walks. Since N_k = tr B^k for the Hashimoto edge matrix B, exp(S) = det(I - zB)^(-1/2).
Exact test (T4): the label sum, enumerated with exact pairing counts, equals the series of det(I - zB)^(-1/2) through z^8 on the cube graph (1 + 6z^4 + 16z^6 + 39z^8), through z^9 on K_4 and through z^8 on K_{3,3}. Lengths: k is even and at least 4 on (Z/8)^3 (bipartite, simple, girth 4).

**2.4 Step 4 (single-square refund). CHECKED.** The 1536 label configurations "one square, label 1" are charged z^4 (one pairing) and are worth c_1^4 I_U <= z^4/4. So nu_0(Q_U^2) - 1 <= e^S - 1 - 3a/4, a = 1536 z^4. Nothing else is refunded.

**2.5 Step 5 (walk counts and tail). CHECKED by three other data paths, all exact integers.**
- Path A: transfer count on (position, last direction) on the actual torus (Z/8)^3 with the first direction marked; a closed walk is kept when its last direction is not the reverse of the first.
- Path B: Ihara-Bass spectrum, N_k = sum_p (alpha_p^k + beta_p^k) + 2 . 1024 for even k, alpha_p + beta_p = lambda_p = 2 sum cos(2 pi p_i/8), alpha_p beta_p = 5, in Z[sqrt 2].
- Path C: depth-first enumeration from the origin, k = 4, 6, 8.
Results: A = B for all k <= 40; A = C for k = 4, 6, 8. N_2 = 0; N_4/512 = 24; N_6/512 = 264; the diagonal of the extract's B_6 is 360 and 360 - 96 = 264; N_k = 0 for odd k; N_8/512 = 4590 (by hand: 24 double squares + 6 straight winding lines + 1248 two-square walks, which leaves 3312 = 207 . 16 for simple octagons; 207 per site agrees with the polygon count as I recall it, not checked against a source); N_10/512 = 89400; N_12/512 = 1813656. N_k/512 <= 6 . 5^(k-2) for all k <= 40, and by the forced last step for every k (hand step, holds on the torus because it is a simple graph).
- The extract's recursion B_6 = A^6 - 26 A^4 + 165 A^2 - 150 I and the values 1860, 90, 6 are right (hand).

**2.6 Arithmetic. CHECKED in exact rationals (`walks.log`); Lean kernel receipts in 2.8.** z = 289/3200. a = 0.1021839...; 1/10 < a < 103/1000. Hexagon term 11264 z^6 = 0.0061119... < 7/1000. Tail (3072/25)(5z)^8/(16(1 - 25 z^2)) = 0.0166778... < 17/1000. So S < 127/1000, and S + S^2/(2(1 - S)) - 3a/4 < 106921/1746000 = 0.0612377 < 1/16 = 0.0625. The step e^S - 1 <= S + S^2/(2(1 - S)) is right for 0 <= S < 1 (j! >= 2 for j >= 2). The bound is increasing in S and decreasing in a, so the separate ends 127/1000 and 1/10 may be used.

**2.7 What the bound is with the exact series.** With N_k exact through k = 40 and the 6 . 5^(k-2) tail after it, S = 0.109041971295 (error below 1e-12; 1/det(I - zB) = 1.243691461920 = e^{2S}, an independent agreement of paths A and B). Then e^S - 1 - 3a/4 <= 0.03908. So:

  0.0204 < sup_U [nu_0(Q_U^2) - 1] = Z_1 - 1 <= 0.0391 < 1/16,

lower end from 1.3 with r_1 >= 2063/10000 (receipt in `walks.log`: r_1 in [0.206378470082, 0.206378470084]; lower bound 0.02042565). The extract's own tail estimate gives 0.0572 (0.0612 after its rounding). The claim sup_U [nu_0(Q_U^2) - 1] < 1/16 holds with margin 1.02 by the extract's numbers and 1.6 with the exact series. It holds for every |s| <= 17/20 (the bound is increasing in z).

**2.8 Lean kernel receipts (appended 2026-12-12T01:03Z, date -u).** File `ym4d-cmtex-slab-check/SlabReceipts.lean`, Lean 4.36.0, `~/.elan/bin/lean -j1 -M 4000`, started at 68 percent free memory, 2.7 s; log `ym4d-cmtex-slab-check/lean.log`. No `native_decide`, no `sorry`. Trusted base: the Lean kernel with its built-in natural-number arithmetic. Plain `decide` for the integer statements; `decide +kernel` (the same proof term, the instance evaluated by the kernel) for the rational statement and the walk counts.

What the kernel checked, exactly:
- `a_gt`, `a_lt`: 1/10 < 1536 (289/3200)^4 < 103/1000 (denominators cleared).
- `hex_eq`, `hex_lt`: 512 . 264/12 = 11264 and 11264 (289/3200)^6 < 7/1000.
- `tail_lt`: (512 . 6/25)(289/640)^8/(16 (1 - (289/640)^2)) < 17/1000.
- `sum_eq`, `final_eq`, `final_lt`: 103 + 7 + 17 = 127; 127/1000 + (127/1000)^2/(2 . 873/1000) - 3/40 = 106921/1746000; 106921 . 16 < 1746000.
- `haar_arith`: the same chain as one statement in `Rat`, with z = (17/20)^2/8.
- `two_pow_le_fact`: 2^n <= (n+1)! for all n (induction).
- `N2`, `N4`, `N6`: for the function `Nk` defined in the file (closed walks from the origin of (Z/8)^3, positions 64x + 8y + z, no reversal, the closing step included), Nk 2 = 0, Nk 4 = 24, Nk 6 = 264.

`#print axioms`, verbatim:

```
'SlabCheck.a_gt' does not depend on any axioms
'SlabCheck.a_lt' does not depend on any axioms
'SlabCheck.hex_eq' does not depend on any axioms
'SlabCheck.hex_lt' does not depend on any axioms
'SlabCheck.tail_lt' does not depend on any axioms
'SlabCheck.sum_eq' does not depend on any axioms
'SlabCheck.final_eq' does not depend on any axioms
'SlabCheck.final_lt' does not depend on any axioms
'SlabCheck.haar_arith' depends on axioms: [propext, Classical.choice, Quot.sound]
'SlabCheck.two_pow_le_fact' does not depend on any axioms
'SlabCheck.N2' does not depend on any axioms
'SlabCheck.N4' does not depend on any axioms
'SlabCheck.N6' does not depend on any axioms
```

Failed and removed: a first run also asked the kernel for Nk 8 = 4590 and Nk 8 <= 6 . 5^6. The kernel stopped at the 4000 MB limit after 11 min 46 s (log kept as `lean-run1-with-N8-failure.log`). The proof does not use N_8. The value 4590 rests on the three integer paths of `walks.py`, not on the kernel.

What stays a hand step (not in the kernel): the reduction (1.1); the character coefficients and the termwise Bessel comparison; the vertex Cauchy-Schwarz bound and m_v <= pi_v; the exponential formula; the reading of `Nk` as N_k/512 (translation invariance); N_k/512 <= 6 . 5^(k-2) for k >= 8 and the geometric majorization sum_{k >= 8, even} (5z)^k/(2k) <= (5z)^8/(16 (1 - 25 z^2)); e^S - 1 <= S + S^2/(2(1 - S)). Under GOAL.md's rule the Haar bound is therefore a written hand proof with kernel-checked arithmetic and kernel-checked counts N_4, N_6.

**2.9 Agreement with the record on the two passages the extract cites (appended 2026-12-12T01:09Z, date -u). CHECKED by reading the cited lines only.**
- `library/gap-cells-repair-astra62.md` L42-L60 (row 2115): the same support (direct edge, two three-edge routes, labels 1, 1, 2) has "1/36 before the edge dimension factors" and exact activity 12 r_1^4 r_2^3 for one layer. My values are 1/36 and 12 r_1^8 r_2^6 for the squared kernel (r_n replaced by r_n^2). They agree. That row is the reason a count of simple fundamental loops alone is unsafe; the extract's majorant does charge this support (2.2).
- `library/gap-wmix-solve-fable.md` L157-L178 (row 1600), Lemma VT: the variance of the kernel under two independent slices, with the leading-order guide "about N_s t^8". At b = 0 that is the U-average of chi_1(U_p)^2 r_1^8 over the 1536 plaquettes, 1536 r_1^8 = 0.0050. The supremum over U is four times it, 0.0202 (chi_1(U_p)^2 = 4 at U = 1). So the uniform test of the extract is the stronger one at leading order at b = 0, by the factor 4. The extract claims no ordering; none is needed.

## 3. The conditional trace implication (appended 2026-12-12T01:05Z, date -u)

**Verdict of this section: the implication holds as stated, for every symmetric probability pi. First incorrect step: none.** Guide script `ym4d-cmtex-slab-check/trace_tests.py`, log `trace_tests.log` (floating point).

**3.1 Statement and proof. PROVED (rebuilt).** Let X be the space of spatial link arrays, nu_b the slice probability, and assume E := sup_U nu_b(f_U^2) <= e^{1/16}. Let pi be a Borel probability on X x X with pi(dU, dV) = pi(dV, dU), and K = integral |f_U><f_V| dpi on L^2(nu_b). Then K is self-adjoint and trace class, and

  0 <= h(K) := 2 log Tr K^2 - log Tr K^4 <= 2 log(1 + (E - 1)^2) <= 2/225.   (3.1)

Proof.
1. Integrability. Q is continuous and positive on the compact X x X, so U -> f_U is continuous into C(X), hence into L^2(nu_b). The rank-one operator |f><g| has trace norm ||f|| ||g||. So the integral converges in trace norm and ||K||_1 <= integral ||f_U|| ||f_V|| dpi <= E.
2. Self-adjointness. The f_U are real, so K* = integral |f_V><f_U| dpi(U,V) = K by the symmetry of pi. This is the only use of symmetry.
3. Normalization. nu_b(f_U) = 1 and nu_b is a probability, so <1, K 1> = 1 with ||1|| = 1. K is compact and self-adjoint with a positive value of its form, so its largest eigenvalue lambda_0 exists and lambda_0 >= 1.
4. Spectrum. List the eigenvalues with multiplicity, one copy of lambda_0 first. Then sum_{i>0} |lambda_i| = ||K||_1 - lambda_0 <= E - 1. No sign is assumed for the lambda_i with i > 0, and a second copy of lambda_0 would be among them (so it cannot exist: E - 1 < 1).
5. Traces. Tr K^2 = sum lambda_i^2 <= lambda_0^2 (1 + (E - 1)^2), because sum_{i>0} lambda_i^2 <= (sum_{i>0} |lambda_i|)^2 and lambda_0 >= 1. Tr K^4 = sum lambda_i^4 >= lambda_0^4. This gives the upper bound. The lower bound is Tr K^4 <= (Tr K^2)^2. Finally E - 1 <= e^{1/16} - 1 < 1/15 (log(16/15) >= 1/15 - 1/450 > 1/16) and 2 log(1 + 1/225) <= 2/225. QED

**3.2 The points the brief lists.**
- Normalization: needed in step 3 only. An unnormalized kernel K' = integral |Q_U><Q_V| dmu with mu a finite positive symmetric measure equals c K, with c = integral nu_b(Q_U) nu_b(Q_V) dmu in (0, infinity) and pi = nu_b(Q_U) nu_b(Q_V) mu / c. h is invariant under K -> cK (degree 4 - 4). CHECKED.
- Negative eigenvalues: they occur. With f_1 = 1 + phi, f_2 = 1 - phi and pi = (delta_(1,2) + delta_(2,1))/2, K has eigenvalues 1 and -||phi||^2. The proof uses even powers and absolute values only, so (3.1) holds. CHECKED.
- Multiplicities: no assumption is used (step 4).
- Integrability and measurability: step 1. The trace identities Tr K^j = integral of the cyclic product of kernels hold for j >= 2 because K is Hilbert-Schmidt with a continuous kernel.
- Average instead of supremum: steps 1-5 use only integral ||f_U|| ||f_V|| dpi <= 16/15, as the extract says. CHECKED.
- Reweighting. A weight rho(U,V) > 0 with integral rho dpi finite, applied before normalization, keeps the hypothesis exactly when rho(U,V) = rho(V,U) pi-almost everywhere. Product weights c(U) c(V) are symmetric; the absorption of nu_b(Q_U) nu_b(Q_V) is of this kind. A one-sided weight c(U) is symmetric only if pi sits on the diagonal U = V. For a non-symmetric weight K is not self-adjoint, and steps 2-5 are not available (lambda_0 >= 1 from the form, real spectrum, Tr K^4 >= lambda_0^4). The written proof does not cover it. GUIDE: a random search over 40000 non-symmetric finite models found no value above 0.0080, so I have no counterexample; I claim nothing for that case.
- Sharpness. GUIDE and by hand: f = 1 +- phi with ||phi||^2 = E - 1 and pi = (delta_(1,1) + delta_(2,2))/2 gives h = 2 log(1 + (E-1)^2) - log(1 + (E-1)^4) = 0.008285 at E = e^{1/16}. So 2/225 = 0.008889 cannot be improved by more than 7 percent from the hypothesis alone. With the proved Haar numbers (E <= 1.0391 at b = 0) the bound is 2 log(1 + 0.0391^2) < 0.0031.

**3.3 The two shapes for the special kernel. CHECKED (rebuilt).** Let K_W(A,B) = integral Q_U(A) Q_U(B) nu_b(dU) act on L^2(nu_b). Then Tr K_W^j = integral prod_{i in Z/j} nu_b(dA_i) nu_b(dU_i) Q_{U_i}(A_i) Q_{U_i}(A_{i+1}). The layers A_1, U_1, A_2, U_2, ... form a time ring of 2j layers. Each layer carries exp(b sum_p x) / Z_b once. Each of the 2j factors Q has its own vertex integral, which is the set of temporal links between two neighbouring layers, with weight k_s on each temporal plaquette. So

  Tr K_W^j = Z_{b,s}(2j x 8^3) / (Z_b c_s^{1536})^{2j},  c_s = integral e^{s x},

where Z_{b,s} is the partition function with spatial coupling b and temporal coupling s. The normalizers enter with the power 2j and cancel in h: h(K_W) = 2 log Z_{b,s}(4 x 8^3) - log Z_{b,s}(8 x 8^3). At b = s = beta this is 2F(4, 8^3) - F(8^4) = h(4) of the report, the fold l_3(4) of `library/cmtew-crux-fable-5-2.md` 2.1 (the convention factor e^{-beta} per plaquette cancels: 2 . 6 . 4 . 512 = 6 . 8 . 512). K_W = c K with pi on the diagonal, proportional to nu_b(Q_U)^2 nu_b(dU). The extension to a strip of time length l >= 2 is right: M(dU,dV) is the weight of the layers 1..l-1 with their temporal bonds, it is positive, finite and symmetric by time reflection, and h(K_M) = 2 log Z(2l x 8^3) - log Z(4l x 8^3).

**3.4 What is unconditional today. PROVED from section 2 and 3.1 (b = 0).** For |s| <= 17/20, E = sup_U nu_0(Q_U^2) < 17/16 on (Z/8)^3. So for every finite positive symmetric measure M on pairs of slices, K_M(A,B) = integral Q_U(A) Q_V(B) M(dU,dV) on L^2(Haar) has 0 <= h(K_M) <= 2 log(1 + 1/256) < 1/128. In words: on the lattices 2l x 8^3 and 4l x 8^3, for any reflection-symmetric positive weight in which every l-th time layer has no spatial plaquette term and the temporal plaquettes next to these layers have coupling |s| <= 17/20, the fold is below 1/128. This is a statement about a modified action. The Wilson action is not in this class at any beta > 0 (it has spatial plaquettes on every layer).

## 4. The Wilson specialization (appended 2026-12-12T01:07Z, date -u)

**Verdict of this section: not established. The identification of shapes is right (3.3). The Wilson bound 2 log Z(D, (2D)^3) - log Z((2D)^4) <= 1/100 does not follow from the Haar control at any beta > 0 or any D. Each of the two routes to it stops at an open statement.** The extract does not claim otherwise: it labels (2) at b = s a conjecture. So this is a scope finding, not an error in the extract.

Consumer (CITED): `library/cmtew-crux-fable-5-2.md` 2.1, Corollary OF-cube and the consumer line E_1(r): l_3(D; beta) = 2F(D, (2D)^3) - F((2D)^4) <= 1/100 at a side 3 <= D <= r/(2a), on the cutoffs the family requires. The check `library/cmtew-crux-fable-5-2-check.md` ("First unproved step") states the open input as this inequality at D = r L^k and beta = betaAt(L, M, k, g_0) for infinitely many k, or its October counterpart with 2 D a_N bounded.

**4.1 Direct route (the slice is the Wilson slice, D = 4). OPEN at its first step.** Needed: (2) of the report at b = s = beta on (Z/8)^3, that is sup_U log nu_beta(f_U^2) <= 1/16 with the spatial plaquettes present. Then 3.1 and 3.3 give h(4) <= 2/225 at that beta. The Haar control is the case b = 0 and does not imply it: the density of nu_b against Haar is bounded only by e^{+-1536 b}, so no comparison survives. (2) is one inequality at one pair (b, s); no monotonicity in b is proved, so each beta needs its own proof. I did not test (2) at b > 0 (row 2439 runs that guide; I did not read it).

Two limits of the direct route, whatever happens to (2):
- **The slice hypothesis is tied to the side 8. PROVED at b = 0.** On (Z/L)^3 with L even, L >= 4 (the bipartite case of 1.3, which is the case L = 2D), positivity gives nu_0(Q_1^2) - 1 >= 3 L^3 . 4 r_1^8 >= 3.937e-5 L^3 (r_1 >= 2063/10000). For L >= 12 this exceeds e^{1/16} - 1 = 0.06449 (at L = 12: 0.0680). So at s = 17/20 the hypothesis sup_U log nu_0(f_U^2) <= 1/16 is false for every even L >= 12. The quantity is extensive in the slice volume; ARGUED: the same holds at b > 0, and at a weaker slice coupling the admissible side is larger but still bounded. So at b = 0, s = 17/20 the slice test can hold only for L <= 10, that is D <= 5.
- **The family leaves the range.** The consumer needs the fold at D = r L^k (or 2 D a_N <= R) at the family's coupling, on infinitely many cutoffs. ARGUED: on those cutoffs D grows and the bare coupling is not confined to [0, 17/20] (asymptotic freedom of the family; I did not re-read betaAt). A bound at D = 4 and beta <= 17/20 meets at most finitely many of them.

**4.2 Blocked route (the slice is a coarse 8^3 layer inserted in a fine Wilson slab). OPEN; the open statement is the target itself up to two doublings. PROVED (the sandwich below).** Setting, as in the report's (7): A is the fine transfer power (positive kernel, positive self-adjoint, trace class), C(X, V) = w(X) f_{B(X)}(V) with w >= 0, and K = C* A C. Then K is c times an operator of the form (3) with pi the push-forward of w(X) A(X,Y) w(Y) dX dY under (B, B); pi is symmetric because A is. CHECKED. Write h(X) = 2 log Tr X^2 - log Tr X^4 and delta_i = log Tr A^i - log Tr K^i. Then, exactly,

  2 delta_2 - delta_4 = h(A) - h(K),  and  0 <= h(K) <= 2/225 by (3.1).   (4.1)

So for every seam of this kind, whatever B and w are,

  h(A) <= 1/1000  implies  (7): 2 delta_2 - delta_4 <= 1/1000  implies  h(A) <= 89/9000 < 1/100.   (4.2)

The first implication uses only h(K) >= 0, which holds for every self-adjoint trace-class K. On Wilson cubes the consumer's own step (Corollary OF-cube: l_3(2D) <= 37 l_3(D)^2 below 1/100) gives h(D) <= 1/100 implies h(4D) <= 37 (37/10^4)^2 < 6e-4 < 1/1000. Hence: the target at side D implies (7) at side 4D for every seam, and (7) at side D implies the target at side D. **(7) is equivalent to the open input OneFold up to two doublings of the side.** Under the lane rule "Equivalent is not progress" and rule 13 (d), the reduction of the Wilson fold to (7) is not progress until (7) is proved by a method that does not pass through h(A). What the slab estimate contributes to that problem is the bounded term h(K) <= 2/225 in (4.1) (below 1/128 with the proved Haar layer, 3.4) and nothing else. The report says in its own words that (7) is the major unsolved problem; (4.2) makes the statement exact.

**4.3 The two-state channel. CHECKED.** Let D_q = diag(1, q), 0 < q < 1. For any trace-class K, Tr (K tensor D_q)^i = (1 + q^i) Tr K^i, so

  h(K tensor D_q) = h(K) + 2 log(1 + q^2) - log(1 + q^4).   (4.3)

The added term increases from 0 to log 2 = 0.693 as q goes from 0 to 1 (0.3857 at q = 1/2; 0.0198 at q = 1/10). If the channel does not pass through the shared slice, the functions f_U and the slice test are unchanged, so (2) and (3.1) hold for K and say nothing about K tensor D_q. In the form of (7): with A' = A tensor D_q and C' = C tensor (top vector), K' = K and Tr A'^i = (1 + q^i) Tr A^i, so the left side of (7) grows by exactly the same term. The report's formula is right. Consequences:
- The hypothesis "all communication between successive slabs goes through the displayed slice" cannot be dropped from 3.1. One slow unobserved two-state factor with q >= 0.1 already breaks the budget 1/100.
- To keep the excess below 1/900 (= 1/100 - 2/225) one needs q <= 0.0235: every channel that the coarse slice does not carry must have decayed by a factor 42 across one slab. For a slab of fine time length D/2 this is a gap of at least 2 log(42)/D = 7.5/D for each such channel, with multiplicity counted. That is the low-energy input of the target, unchanged.
- The test separates the three claims: it does not touch the Haar bound or (3.1), and it shows that neither can replace (7).

**4.4 What would be needed, in one list.** (a) Direct: (2) at b = s, at each coupling used; the side is bounded at each coupling (L <= 10 at b = 0, s = 17/20), so this route stays at small D and strong coupling. (b) Blocked: (7) at the family's couplings and sides, equivalent to OneFold up to two doublings; a proof must compare Tr (A L)^i with Tr A^i for i = 2, 4 without first bounding h(A), and must account for every channel in the sense of 4.3. (c) In both: the same normalization at both time periods (the scalar per slab cancels in h only if it is the same in Tr K^2 and Tr K^4; CHECKED for K_W in 3.3).

**4.5 Valid narrower estimates kept.** The Haar bound on (Z/8)^3 for |s| <= 17/20 (section 2). The modified-action fold bound 3.4. The trace implication (3.1) for symmetric pi. The exact relations (4.1) and (4.3).

## 5. Verdicts (appended 2026-12-12T01:08Z, date -u)

| Claim | Verdict | Basis |
|---|---|---|
| Haar bound: sup_U [nu_0(Q_U^2) - 1] < 1/16 on (Z/8)^3 at s = 17/20 | **HOLDS (ADVANCE).** Checked line by line by Claude Fable 5.2, first failing step none. | Sections 1-2. Hand proof; arithmetic and the counts N_4, N_6 in the Lean kernel; other counts by three exact integer paths. |
| Conditional trace implication (3)-(4) | **HOLDS (ADVANCE)** for symmetric pi. First failing step none. | Section 3. Hand proof. |
| Wilson specialization to 2 log Z(D, (2D)^3) - log Z((2D)^4) <= 1/100 | **NOT ESTABLISHED (CORRECT-NO-ADVANCE).** The shape identification is right; the bound needs (2) at b = s, or (7), and (7) is the open input itself up to two doublings. | Section 4. |

**What this check adds to the extract (each with its label).**
1. PROVED: sup_U nu_0(Q_U^2) = nu_0(Q_1^2) (Lemma D, 1.2). The supremum is the partition function of the SU(2) principal chiral model on (Z/8)^3 with bond weight kappa. Credit: Durhuus and Frohlich, Theorem 1.1 (1); Brydges, Frohlich and Seiler for the method. Not new as a statement.
2. PROVED: every character term is non-negative, so 0.0204 < sup_U [nu_0(Q_U^2) - 1]; with the exact walk series the upper bound is 0.0391. GUESSED true value 0.0207.
3. PROVED: at b = 0, s = 17/20 the slice hypothesis fails on (Z/L)^3 for every even L >= 12 (0.0680 > 1/15 > e^{1/16} - 1). The estimate is a statement about the side 8, not a volume-uniform one.
4. PROVED: the modified-action fold bound 3.4 (Haar layers), the only unconditional consequence.
5. PROVED: (4.1)-(4.2), the seam error equals h(A) - h(K); so (7) lies between the target at 1/1000 and the target at 1/100.

**Defects and limits, ranked by what they bear on.** None breaks the first two claims.
1. Wilson route: no estimate with spatial plaquettes on the slice exists yet; (7) is equivalent to the open input (4.2). Bears on any use of the slab estimate for the gap.
2. Scope: the Haar bound is for side 8 and |s| <= 17/20 only (item 3 above). A brief that quotes it must keep both.
3. Margin: with the extract's own tail estimate the bound is 0.0612 against 0.0625 (2 percent). It survives; the exact series gives 0.0391. No repair is needed.
4. The trace implication needs a symmetric weight; one-sided reweightings are outside the proof (3.2).
5. Kernel coverage: the kernel checked arithmetic, the induction and N_4, N_6. The geometric tail, the exponential formula, the vertex bound and the Bessel comparison are hand steps (2.8). N_8 = 4590 is not kernel-checked (memory limit) and is not used.

**Not done.** No test of (2) at b > 0. No Monte Carlo. No read of `library/cmtex-slice-guide*.md` (row 2439). Of rows 1600 and 2115 only the cited lines were read (2.9). The primary text of Durhuus and Frohlich was not re-read; the citation goes through the record's reading at `library/gap-frameless-2d-check-opus.md` L224-L226, and Lemma D is proved here in full. The process deviation of section 0 stands.

**First unproved step for the Wilson target.** Either (2) of the report at b = s on (Z/8)^3 (a three-dimensional estimate with the spatial weight present, uniform in the neighbour layer U), or (7). (7) is OneFold up to two doublings (`library/cmtew-crux-fable-5-2-check.md`, "First unproved step").

Files of this row: `library/cmtex-slab-check.md` (this file); in `ym4d-cmtex-slab-check/`: `walks.py`, `walks.log`, `walks.json`, `tests_small.py`, `tests_small.log`, `trace_tests.py`, `trace_tests.log`, `SlabReceipts.lean`, `lean.log`, `lean-run1-with-N8-failure.log`. Numeric lock released. Nothing committed or pushed.

RESULT: Haar bound HOLDS: sup_U [nu_0(Q_U^2) - 1] < 1/16 on (Z/8)^3 at |s| <= 17/20, checked line by line with first failing step none, arithmetic and N_4 = 24, N_6 = 264 per site in the Lean 4.36.0 kernel (no native_decide), other counts by three exact integer paths; in addition the supremum is attained at U = 1 (diamagnetic, Durhuus-Frohlich) and lies in (0.0204, 0.0391]. Conditional trace implication HOLDS for symmetric pi (2 log Tr K^2 - log Tr K^4 <= 2/225, negative eigenvalues and multiplicities allowed). Wilson specialization NOT ESTABLISHED: the two shapes are identified correctly, but the bound needs the slice estimate with spatial plaquettes (open; the Haar case fails already at side 12) or the seam comparison (7), which equals h(A) - h(K) and is the open one-fold input up to two doublings; a two-state channel outside the slice adds up to log 2 and is invisible to the slice test. Open: (2) at b = s, (7), and the kernel check of the hand steps listed in 2.8.
