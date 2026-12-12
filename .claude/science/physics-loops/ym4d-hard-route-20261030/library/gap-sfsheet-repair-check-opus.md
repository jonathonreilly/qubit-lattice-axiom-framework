# Check of gap-sfsheet-repair-astra62.md (row 2117, Opus)

Status: complete (2026-12-02).

Checker: Claude Opus 5.5 (Anthropic), cross-provider to the author (gpt-6.2-astra). Scripts in
ym4d-sfsheet-repair-check/
(written by me; they do not import the row's scripts).

## Item 1 (colouring, graph G, X/Y sides) -- running notes
- ym4d-sfsheet-repair-check/graph.py, ym4d-sfsheet-repair-check/item1.py: own implementation of Neon's colour formula. On tori (6,6,6,6), (6,8,10,6), (8,6,6,12), (10,10,6,8), both colour pairs:
  every plaquette carries all four colours (colour depends on z mod 2 only, and the 6^4 run visits all 16 base residues and all 6 orientations, so this is the (Z/2)^4 check);
  the colour is the same at both ends of a link; G has every node of degree 6 with 6 distinct neighbours (simple); the two selected links of each plaquette have different selected colours (bipartite);
  neighbour rules (even end: axis i^1; odd end: axis i^2; parallel: translate by +-e_{i^3}) hold for every node; the sigma side rule makes the two selected links of every plaquette traversed in opposite X->Y senses (0 failures), so after reversing the plaquette if needed each character is chi_k(g_v A g_w^{-1} B) with v lower, w upper.
- Item 1 verdict: HOLDS (PROVED by the note's argument; my exhaustive check above confirms it on the sampled tori, and since colours depend on z mod 2 the 6^4 run is the full (Z/2)^4 check).

## Item 2 (conditional bound (1)) -- running notes
- Projector identity: ym4d-sfsheet-repair-check/item4.py, exact integers. For s = 1..4 the operator M = sum_P |eps_P><eps_P| satisfies M eps_Q = (s+1)! eps_Q for every matching Q, and tr M/(s+1)! = Catalan(s) = dim of SU(2) invariants in (C^2)^{(x)2s}. So M/(s+1)! is the orthogonal projector onto the invariants = int g^{(x)2s} dg. Also a structural proof: M commutes with SU(2) and with the S_{2s} action, the invariant space is the irreducible S_{2s}-module (s,s), Schur + trace fix the constant. int |g_11|^2 = E[x0^2+x3^2] on S^3 = 1/2. PROVED.
- I re-derived the bound myself: rows of g_v and the 'd' (row-side) indices of g_w^{-1} = conj(g_w)^T form one network with B_p, eps and transposes; columns form the other with A_p. Both use the same node matching P. A within-block pair dies against the symmetrizer (one S per side commutes through g^{(x)k}, A^{(x)k}, B^{(x)k}). Each loop is a trace of a product of 2x2 unitaries, |.|<=2. (avg_pi 2^L)^2 <= avg_pi 4^L. For fixed pi, relabelling slots at one end of each edge is a bijection of allowed pairings, giving |I_cond| <= prod_v 1/(s_v+1)! * sum_{allowed P} 4^{L(P,id)}. Grouping tuples by walk multiset: at most prod k_p!/prod h_l! tuples per multiset (free action of copy permutations). sum_v s_v = K; (s+1)! >= 2^s; b_k k!/2^k <= (beta/4)^k from r_k <= (beta/2)^k/(k+1)! (termwise (m+1)!/(m+k+1)! <= 1/(k+1)!). Absolute value is taken after the exact projector expansion (only per loop trace, after all Haar contractions of the selected links). Every multiset determines k (traversal counts), so each colouring is counted once. PROVED.
- Exact falsifier tests, ym4d-sfsheet-repair-check/item2.py (exact Fractions; exact integrals by disk gluing: a disk with V_int interior vertices and E_int interior links, all spin k, integrates to (k+1)^{V_int-E_int} chi_k(boundary); for two cubes sharing a face, cube 1 spin a, cube 2 spin b, middle face spin m with a(x)b(x)m containing the singlet once, I = (a+1)^{-4}(b+1)^{-4}). Both colour pairs, two embeddings each:
  fundamental cube: exact 1/16, pairing bound 1/16 (equality, = the note's 4 r_1^6 check);
  doubled cube k=2: exact 1/81, pairing bound 640/46656 = 0.01372 (ratio 0.900), multiset bound 768/46656;
  two cubes (a,b,m) = (1,1,2), (1,2,1), (1,2,3), (2,2,2), (2,2,4), (2,1,3): exact/pairing-bound ratios 0.900, 0.900, 0.800, 0.562, 0.714, 0.800; every case exact <= pairing bound <= multiset bound, and the tuple count per multiset never exceeds prod k_p!/prod h_l!.
  These include degree-3 selected nodes, mixed spins and spins 3, 4.
- Item 2 verdict: HOLDS.

## Item 3 (walk counts) -- running notes
- ym4d-sfsheet-repair-check/item3.py: own non-backtracking transfer counts, exact integers, all directed edges at nodes with base in {0,1}^4 (even translations are symmetries), both colour pairs.
  6^4: per node, out-sums of (B^m)_ff = 0, 4, 170, 1428 for m = 2, 4, 6, 8; sum of D_4 over outgoing = over incoming = 7110. Per edge: adjacent type (B^4,B^6,D_4) = (1, 28, 1177), parallel (0, 29, 1201), D_4(f) = D_4(fbar); 4*28+2*29 = 170, 4*1177+2*1201 = 7110. Exactly two four-cycles per node.
  Unselected link, six plaquette edges: sums 4, 170, 1428 and D_4 sums 7110 (both directions): same as a node.
  Other tori (6,6,6,8), (8,8,8,8), (6,10,8,12): every per-edge and per-link quantity is <= its 6^4 value (e.g. D_4 in {1169,1177} adjacent, 1201 parallel; six-step sums 168 or 170). Consistent with the lift argument, which I find correct (l1 translation <= 6 for a closed 6-word and for the 3+3 middle arcs of a D_4 pair; only 0 or +-6e_i are periods).
  (B^8)_ff sum 1428 vs the bound 7110: the m >= 8 bound is valid and loose.
- Four-cycle images (ym4d-sfsheet-repair-check/item4.py): each of the 2 four-cycles at a node is a flat 2x2 patch in one plane centred at an endpoint of the node, 4 internal links all selected, 8 boundary links all unselected.
- S = 4550823/280000000 < 1/60 (exact).
- Item 3 verdict: HOLDS.

## Item 4 (walks to the physical edge sum) -- HOLDS
- PROVED (re-derived). A link of a support with I(k) != 0 lies in >= 2 distinct plaquettes of the support (a lone nontrivial matrix integrates to zero); each plaquette has 2 selected and 2 unselected links, so E_s <= F and E_u <= F, and F <= K.
- e_0 is always selected (the pair is chosen from e_0's colour), so the planted mass is sum over walks through node e_0 <= S_s <= S. At a selected pop the walks whose image contains e are exactly the walks through node e (<= S); at an unselected pop they are the walks using one of its six plaquettes (one word per walk with a prescribed first directed edge; my counts give the same 4/170/7110 type sums there), so <= 2S. Hence each pop's choice mass is exp(-s_e) * exp(sum w) <= 1; induction over the finitely many links gives total terminal mass <= planted mass. Correct.
- Injection: for admissible M, plant a fixed copy through e_0 and reveal every other copy at the first processed link of its image. Such a walk contains that link and no earlier processed link, so the choice is legal; connectivity of the union (plaquettes plus all sides) ensures termination with all of M found; processed links = E(Gamma); weight = exp(-S E_s - 2S E_u) prod w^h/h! with h_0! replaced by (h_0-1)!. The record determines M, so the map is injective.
- Domination: e^{c(E_s+E_u)} (beta/4)^K <= e^{-S E_s - 2S E_u} x^K follows from E_s, E_u <= K and (beta/4) e^{2c+3S} < x; exact: 11/80 < (3/20)(1 - 4/125 - 3/60) = 1377/10000 with e^t <= 1/(1-t).
- Subtraction: ym4d-sfsheet-repair-check/item4.py confirms each of the two four-cycles at a node is a flat 2x2 patch whose 4 internal links are selected and 8 boundary links unselected, so each empty-continuation record has weight 4x^4 e^{-20S}; its multiset {C} has a degree-one link, so it is not admissible and is not in the image of the injection.
- Final: S - 8x^4 e^{-20S} <= S(1+160x^4) - 8x^4 < 1/60 - 8x^4(2/3) = 419/30000 < 3/200 (exact Fractions; margin 31/30000).

## Item 5 (the 'uniform part', 16 n_1 <= F, 55/54, 9/80) -- NOT USED (superseded)
The final inequality is S - 8x^4 e^{-20S}, built only from (1) and the walk counts. The 1/5000 sector bound and the two doubled tests are diagnostics; nothing from them enters 419/30000. I did not check that section line by line; its correctness does not affect the result. (The note itself warns against adding it to the new estimate.)

## Item 6 (consumers; not covered by the note)
Family certified: every rectangular 4-torus with all four periods even and >= 6, untwisted. ARGUED extension: with fixed plaquette signs eps_p the weights become eps_p^k b_k (chi_k(-U) = (-1)^k chi_k(U)); every bound above is on |I(k)| prod |b_k|, so the same KP bound holds for all centre twists.
(a) CITED + ARGUED: KP with a = 3/200, b = 1/1000 gives the standard Ursell-cluster expansion of log Z with sum_{X ni e} |phi_T(X)| e^{b||X||} <= a, uniform in volume, hence exponential decay (rate about b per link distance, lattice units) of truncated correlations of bounded local gauge-invariant observables at beta = 11/20, uniformly over the family (observable insertion is the usual KP/Osterwalder-Seiler step, not written in the note). This is a FIXED-coupling statement. Lean `ExpClusters L K nu m` (Stage0.lean L228) quantifies over the states nu j at the calibrated couplings betaAt L M (K j) g0 in physical time; fixed-beta KP does not supply it.
(b) Theorem S seed: `wilson_theoremS` (Assembly.lean L42) is at one coupling, seed n = thermal of cube(2n) at time n (TheoremS.lean L534), i.e. the torus (Z/2h)^3 x Z/h with h = n; at h = 18000 both tori are in the family. Neon's step 4 (row 2105, 3.3): non-time-wrapping clusters cancel in 2 log Z(T_h) - log Z(T_2h) (same spatial torus); every remaining cluster crosses >= h time slabs, and I re-derived the >= 4 temporal links per slab (inside a slab the temporal links of a polymer form a graph of minimum degree >= 2 on the bipartite spatial torus, so it contains a cycle of length >= 4); 128 h^4 a 2^{-72} < 1/10084 (exact). With row 2083 eq (1.5) (CITED, checked in row 2091) this gives seed(18000) < 1/5041 at beta = 11/20, so wilson_theoremS yields the dyadic-cube gaps at beta = 11/20. ARGUED (standard KP cluster facts + cited 1.5).
Cubic hypothesis, CubicSeed.lean L154 (`neutralPhysicalSeed_of_cubic`, one coupling): |cubicDefect(beta,q,n)| <= 16 q^4 n^4 a e^{-bn} by the same cancellation (clusters wrapping or failing to lift have >= n links). At q = 256 this is <= (q-1)/81 for every even n >= 63866 (exact certificate at n = 63866 and 70000, monotone for n >= 4000; ym4d-sfsheet-repair-check/item6.py). ARGUED. `CubicSeedAlong` again needs the calibrated couplings, which fixed-beta KP does not give.
Comparison with rows 2016/2017: wide family = two even planar periods >= 10, other two >= 6, every plaquette sign assignment, endpoint 123/250 (1/2 with planar periods >= 14), proved via the row-1912 block criterion, which also carries an effective-action ball (IR-X side). The new family (all periods even >= 6) contains every member of the wide family whose two non-planar periods are even, but not those with an odd non-planar period. On that even subfamily, for the bare Wilson weight at fixed coupling (clustering, Theorem S seed, cubic single-coupling hypothesis; all twists by the remark above), 11/20 = 0.55 supersedes 123/250 and 1/2. It does not move the effective-action (IR-X) endpoint, does not cover odd periods, and does not move the calibrated band, because the Lean chain needs the calibrated couplings.

## Verdicts
1. Two-colour selection: HOLDS (PROVED; exhaustive check).
2. Conditional bound (1): HOLDS (PROVED; projector identity exact for s <= 4 plus Schur argument; 9 exact falsifier supports with degree-3 nodes and spins up to 4, all with exact <= pairing bound <= multiset bound, equality on the fundamental cube).
3. Walk counts: HOLDS (PROVED; 4, 170, 7110 recounted, lift consistent on 3 other tori, S exact).
4. Passage to the edge sum: HOLDS (PROVED; 419/30000 exact).
5. Uniform part: not used, superseded by (1); not checked.
6. Consumers: (a) fixed-beta volume-uniform clustering: ARGUED yes; Lean ExpClusters (calibrated): no. (b) Theorem S seed at h = 18000 and the L154 cubic hypothesis (q = 256, even n >= 63866) at beta = 11/20: ARGUED yes; the Along versions: no.

RESULT: HOLDS -- full Kotecky-Preiss sup_{e0} sum |phi| e^{(a+b)|E|} < 419/30000 < a = 3/200 (b = 1/1000) for the 4D SU(2) Wilson character gas at beta = 11/20 on every rectangular 4-torus with all periods even and >= 6 (and, by sign-blindness, for every fixed plaquette sign assignment); this is a fixed-coupling bare-Wilson strong endpoint 11/20 on that family, which contains the even members of the 123/250 wide family.
