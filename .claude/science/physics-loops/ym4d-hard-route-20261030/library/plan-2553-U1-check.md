# Check of argument U1 (row 2556)

Checker: Claude Fable 5.2, maximum effort, fresh session, not the author. Author of U1: Claude Opus 5.6 (row 2554). Author of PLAN: gpt-6.3-astra.

Object: argument U1, "A uniform transfer gap does not imply (A) together with (B)", in section 11 of LANE/library/next-plan-2553-astra63-check.md, lines 235–270 (file CHECK below). PLAN is LANE/library/next-plan-2553-astra63.md, revision 2553.1.

Status of this file: COMPLETE. The verdict per step is in section 10, and the file ends with the line beginning "RESULT:".

**Verdict in brief.**
- *Is U1 true as stated?* Yes for the main statement: **HOLD**. Every step is derived again here (section 4). Its one imported premise is the cited theorem on Ramanujan graphs, whose statements I read in the paper (section 2). No step FAILS.
- *Two corrections, neither changes the statement.* The cited paper gives the graphs for degree k = p + 1 (6, 14, 18, …), not for every k ≥ 3 (CHECK:244). The passage from the tree to the finite graph (CHECK:251) is too short as written; section 4.4 supplies it.
- *The sharper form* (CHECK:256): **HOLD**. *The sketch that the dependence on P is not essential* (CHECK:258): **OPEN**, a sketch and not a proof. *Which of (A), (B) fails* (CHECK:260): a guide, reproduced; **OPEN** as mathematics.
- *Strongest certified version:* section 7. It needs a spin space that grows with the period and a mark chosen by counting. What fails, at proof level, is the pair: (B) as displayed, which contains (A)'s condition.
- *Meaning:* section 8. U1 uses (2) and does not contradict it. It proves nothing about (A) alone, about the margin alone, or about Wilson.
- *Gate G2 and kill kind:* section 9. The clause "stronger than target in a comparator" is met at exact scope for the pair (A) and (B) in this comparison class, and not for (A) alone. There is no kill of any Wilson statement. The decision is the lead's.
- *My own arguments* are in section 12, unchecked; no verdict rests on them.

Notation: PLAN:n and CHECK:n are line numbers in those two files. The symbol * is PLAN's order of limits (mesh first at fixed period, then the period).

Labels: PROVED (complete written proof in this file), CHECKED (by whom), ARGUED, GUESSED, CITED (file and line). Verdicts per step: HOLD (I derived the statement myself at the scope given and found no failing step), FAIL (a wrong statement or step, with the counterexample or the failing line), OPEN (no proof on file and none supplied here).

## 0. Log of what was read and run

Read in full, from the staged copies:
- PLAN (565 lines, SHA-256 8fd7a24a…5432d, the hash that CHECK:5 gives), first the definitions and limits at PLAN:26, 54–113, then §3 and §5.
- CHECK (288 lines, SHA-256 d0dfa2e6…12c9cd): section 11 line by line, sections 1–10 for context only. No verdict of CHECK is used as an input for a U1 step; where U1 leans on PLAN (3)–(8), (2) and (15), I derived them again for the site model (section 4.5 below); (11) and (19)–(21), which only my answer on PLAN §5.8 uses, are derived again in section 12.
- The three guide scripts and logs that U1 names at CHECK:260–262 (tree_guide, graph_guide, tree_split_guide, in LANE/ym4d-plan-2553/check-2554/), as data.
- LANE/FINISH.md rules 12–14 (lines 69–71) and rows 2328, 2329 (lines 2414–2415), 2553–2556 (lines 2661–2664); LANE/library/cmteq-owner-decisions-neon.md in full (the G2 text is line 67, its own example of "stronger than target" is line 63); LANE/library/cmteo-check-complete-cuts.md lines 7–30 and 93–99 (the primary text of the row 2329 verdict L4); LANE/library/test-registry.md (entries T-06 to T-08); LANE/library/cmtev-contract-r8.md lines 36–60 (definitions of "strictly weaker" and "falsifier").
- Primary source of the cited graph theorem: A. Lubotzky, R. Phillips, P. Sarnak, "Ramanujan graphs", Combinatorica 8 (3) (1988) 261–277. I read pages 261–264, 267 and 269 of a public copy of the journal article (17 scanned pages; bibliographic data confirmed against the Crossref record of DOI 10.1007/BF02126799). Details in section 2.

Not read or replayed: the November construction, the proofs inside the cited paper, sections U2 and U3 except where U1 touches them.

## 1. The object, split into separate claims

U1 is CHECK:235–270. I judge these parts separately.

| Part | Lines | Kind in the text | Content |
|---|---|---|---|
| M | CHECK:239–242 | statement | Laws exist with (i) a uniform row transfer gap and (ii) liminf_* q_j ≥ c/(jb+1); "hence" (A) and (B) cannot both hold for the mark. |
| M-law | CHECK:244 | construction | Graph family, kernel p_t = e^{−tL}, periodic column law, positivity, reflection positivity, gap, choice of n(P), covariance bound. |
| M-1 | CHECK:246 | proof step | Formula for f_j and q_j. |
| M-2 | CHECK:248 | proof step | Choice of f by Chebyshev; monotonicity in T. |
| M-3 | CHECK:250–252 | proof step | Tree estimate s_T ≥ (4/9)/B, passage to G_n on the circle. |
| M-4 | CHECK:254 | proof step | (3)–(8), (2), (15) for this law; contradiction. |
| S | CHECK:256 | corollary | "Sharper form": the fraction of radii with S_j ≤ K tends to zero. |
| K | CHECK:258 | sketch | The dependence of the law on P is not essential. |
| R | CHECK:260 | guide | Which of (A), (B) fails. |
| G | CHECK:262 | guides | tree_guide, graph_guide. |
| W | CHECK:264–266 | reading | What U1 would mean and how it could be used. |

## 2. The cited graph theorem, from the primary source

Source: A. Lubotzky, R. Phillips, P. Sarnak, "Ramanujan graphs", Combinatorica 8 (3) (1988) 261–277 (below LPS). U1 cites it from a search summary (CHECK:244, 285). I read the article itself. CITED, with page numbers of the journal:

- LPS p. 261, Definition 1.1 and the lines above it: for a connected k-regular graph X, λ(X) is the largest absolute value of an eigenvalue of the adjacency matrix other than ±k; X is a Ramanujan graph if λ(X) ≤ 2√(k−1).
- LPS p. 262 and §2, p. 264: for unequal primes p, q, both congruent to 1 modulo 4, X^{p,q} is a (p+1)-regular Cayley graph of PSL(2, Z/qZ) if the Legendre symbol (p/q) is 1, and of PGL(2, Z/qZ) if it is −1. Its order is q(q²−1)/2 or q(q²−1).
- LPS p. 267: "it is now clear that the graphs X^{p,q} are connected."
- LPS p. 267, Theorem 3.4: the girth is at least 4 log_p q − log_p 4 if (p/q) = −1, and at least 2 log_p q if (p/q) = 1.
- LPS p. 269, Theorem 4.1: "X^{p,q} is a Ramanujan graph."

What U1 needs is premise **G**: for one integer k ≥ 3 there is a sequence of finite connected k-regular graphs G_i with |V(G_i)| → ∞, girth(G_i) → ∞, and every nonzero eigenvalue of L_i = k − (adjacency matrix) at least λ > 0.

PROVED from the cited statements. Fix p = 5, so k = 6, and let q run over the primes congruent to 1 modulo 4 other than 5 (there are infinitely many: every prime factor of (2q_1⋯q_r)² + 1 is congruent to 1 modulo 4 and differs from all q_i). The orders tend to infinity. The girth is at least 2 log_5 q in both cases, because 4 log_p q − log_p 4 ≥ 2 log_p q for q ≥ 2. The graph is connected, so the eigenvalue k of the adjacency matrix is simple and gives the simple eigenvalue 0 of L. An eigenvalue −k (the bipartite case) gives the eigenvalue 2k of L. Every other eigenvalue μ has |μ| ≤ 2√(k−1), so k − μ ≥ k − 2√(k−1) = (√(k−1) − 1)² > 0. Hence G holds with λ = 6 − 2√5 = 1.5279…

**Verdict: HOLD**, with one correction of scope. U1 writes "Fix k ≥ 3 … The Ramanujan graphs of Lubotzky, Phillips and Sarnak are an example". The paper gives the family only for k = p + 1 with p a prime congruent to 1 modulo 4, that is k = 6, 14, 18, 30, … It gives nothing for k = 3, the degree of two of the guides. U1's statement is existential, so one admissible k is enough and the main statement is not affected. The guides at k = 3 are computations on the infinite tree or on a random cubic graph and do not use the theorem.

U1 needs graphs without loops and double edges. The paper states that X^{p,q} "is regular of degree k = p + 1" (p. 262; also p. 264), and it defines the girth as "the length of the shortest circuit" (p. 262); the bound of Theorem 3.4 exceeds 2 as soon as q > p. In the member that I built every vertex has six distinct neighbours.

I did not check the proofs in LPS. Guide G2 (section 6) builds the member X^{5,13} and finds what the paper states: 2184 vertices, 6-regular, connected, bipartite, girth 8 (the bound is 5.51), largest nontrivial eigenvalue about 4.25 in modulus (the bound is 2√5 = 4.47).

## 3. The setting: PLAN's definitions in the column geometry, and whether the law and the mark meet them

PLAN defines the experiment for links and plaquettes (PLAN:54–108) and transfers it to spin laws at PLAN:460: "Use spins at sites, assign a site to its cell, replace the surface by its sites and take any fixed order of coordinates. The two controls use columns parallel to time, independently at every spatial lattice site. […] Conditional projections, translated boxes, and the sweep use the same definitions with sites and nearest-neighbor bonds." I use exactly this transcription:

- **D1, lattice.** A four-dimensional torus with period P in every coordinate, mesh a, an even number of sites on each circle, time last. A spin sits at each site. A bond is a pair of nearest neighbours.
- **D2, column law.** The spins of one column (one spatial site, all times) form a periodic chain with weight ∏ p_a(σ_t, σ_{t+a}) / Tr p_P. Different columns are independent. Only time-like bonds carry an interaction.
- **D3, mark.** F = f(σ at (x¹, 0)) − f(σ at (x², 0)) for two distinct spatial sites x¹, x² a fixed physical distance apart, inside a fixed cube.
- **D4, surfaces.** X(j) is the set of sites at maximum-coordinate distance exactly jb, rounded to lattice steps, from a centre (x_c, 0) in the fixed cube. f_j = E[F | X(j)], q_j = ‖f_j‖², only for j with the two marked sites strictly inside and the torus surrounding the surface (PLAN:81–85).
- **D5, boxes.** Cells, rectangles, the rule l(n), the leaf boxes, the conflict graph ("join boxes if they intersect or a bond meets both"), a proper colouring with at most d+1 colours, the sweep Q and a spacing b above the propagation bound: PLAN:67–79 unchanged.
- **D6, the scores.** z, U, V, v_{js}, r_{js}, a_j, p_j and (A), (B): PLAN:87–108 unchanged, all averages before the positive part and the division.
- **D7, limits.** The order * is mesh first at fixed period, then the period (PLAN:26). (A) and (B) take liminf_* at fixed N and then liminf in N.

Do the law and the mark of U1 meet these definitions? I checked each point.

1. *Columns, independence, nearest-neighbour bonds:* yes, by construction (CHECK:244).
2. *Strict positivity at each finite cutoff:* yes (section 4.1). The spin space is finite for each P.
3. *The law changes with P.* PLAN's own controls do the same (intensity 1/P at PLAN:464, 1/P² at PLAN:512; "scale-dependent" at PLAN:528), and the Wilson readings F_{r,ε;P,a} of PLAN:54 depend on P and a. Nothing in D4–D7 forbids it.
4. *The size of the spin space changes with P.* This goes beyond PLAN's controls, which keep two spin values. No definition and no step of (3)–(8) uses the number of spin values (section 4.5). It is allowed, but it is a real restriction on what the comparison class is, and I carry it as an explicit premise (sections 7 and 8).
5. *The mark is a function f of the spin, not the spin itself.* With a spin space that is a vertex set there is no canonical real spin. (A) and (B) are posed for a bounded centred local reading (PLAN:54, 61–65, 99–108); f(σ) with |f| = 1 is one, and F has mean exactly zero because the two columns have the same law. The function f = f_P depends on P and is not explicit: step 2 proves that a suitable sign function exists.
6. *Surfaces.* A marked column lies spatially strictly inside the cube, so it meets X(j) in exactly two sites, at times ±T with T = jb rounded to a lattice time (section 4.2). U1 takes the centre at time zero. If the centre sat at another time t_c of the fixed cube, the two sites would be at t_c ± T; the lower bound (ii) then holds with jb + |t_c| in place of jb, by the same monotonicity as in step 2. Nothing changes in the conclusion.
7. *Limits.* (ii) is a statement for each fixed j after *, and the contradiction in step 4 is taken at fixed N after *, then N → ∞. This is the order of (A) and (B). There is no diagonal limit (section 4.6).

**Verdict: HOLD.** The law and the mark satisfy the definitions that PLAN uses for its comparison laws, with the two declared extensions of points 4 and 5.

## 4. U1 line by line, with my own derivations

Everything in this section is PROVED here by hand unless a line says otherwise. The cited input is premise G of section 2. Exact small cases and guides are in section 6 and are not proof steps.

### 4.0 Notation and three facts about a graph with a gap

G is a finite connected k-regular graph on n vertices, A its adjacency matrix, L = k − A with eigenvalues 0 = μ_0 < μ_1 ≤ … ≤ μ_{n−1}, and λ ≤ μ_1. Put p_t = e^{−tL}, Π = (matrix with all entries 1/n), R_t = p_t − Π.

**Fact 1.** p_t is symmetric, p_s p_t = p_{s+t}, every row sums to 1, and all entries are positive for t > 0. *Proof.* p_t = e^{−tk} Σ_m t^m A^m/m!. All terms are nonnegative, and for every pair (u,v) some power A^m(u,v) is positive because G is connected. L annihilates constants. ∎

**Fact 2.** R_t is positive semidefinite with operator norm at most e^{−λt}. So |R_t(u,v)| ≤ e^{−λt}, 0 ≤ R_t(v,v), Tr R_t ≤ (n−1)e^{−λt}, and |n p_t(u,v) − 1| ≤ n e^{−λt}. *Proof.* R_t = Σ_{i≥1} e^{−μ_i t} φ_i φ_iᵀ for an orthonormal eigenbasis with φ_0 constant. ∎

**Fact 3.** 1 ≤ Tr p_P ≤ 1 + n e^{−λP}, and π_P(v) := p_P(v,v)/Tr p_P ≤ 1/n + e^{−λP}. *Proof.* Tr p_P = 1 + Tr R_P and p_P(v,v) = 1/n + R_P(v,v), with Fact 2. ∎

**The periodic process.** For times 0 ≤ t_1 < … < t_r < P put μ_P(x_{t_1} = v_1, …, x_{t_r} = v_r) = ∏_i p_{t_{i+1}−t_i}(v_i, v_{i+1}) / Tr p_P, with t_{r+1} = t_1 + P and v_{r+1} = v_1. Summing over one v_i merges two factors (Fact 1), and the total mass is Σ_v p_P(v,v)/Tr p_P = 1. So these laws are consistent, and their restriction to the lattice times is the column law D2 for every mesh a. Given the values at two times, the values on the two arcs are independent, and x_0 has law π_P. The **line process** on G is the stationary two-sided walk with jump rate 1 along each edge: x_0 uniform, and (x_t)_{t≥0}, (x_{−t})_{t≥0} independent walks from x_0. Its three-point law is (1/n) p_T(v,y) p_T(v,z).

### 4.1 The law (CHECK:244) — HOLD

- *Strictly positive nearest-neighbour law.* Fact 1: every weight ∏ p_a(σ_t, σ_{t+a}) is positive. HOLD.
- *Reflection positive.* (a) Reflection in a time plane through sites (times 0 and P/2): given the two fixed rows, the two halves are independent, and the mirror map carries the conditional law of one half to that of the other because p_a is symmetric. So E[conj(θG)·G] = E|E[G | rows]|² ≥ 0. (b) Reflection in a time plane between sites: the halves are coupled only through the bonds that cross the two planes; write p_a(u,v) = Σ_s p_{a/2}(u,s) p_{a/2}(s,v) on each of them. With the auxiliary values s fixed the weight is a product of a factor for one half and the mirror factor for the other, so the expectation is a sum of squared moduli. (c) Spatial reflections: columns are independent with one law, so both kinds give E|E[G | plane]|² or |E G|². HOLD.
- *(i), the gap.* The transfer of a row of N_c columns over one time step is p_a^{⊗N_c} = e^{−aH}, H = Σ_c L^{(c)}. The spectrum of H is the set of sums of eigenvalues of L. Its lowest point 0 is simple and the next point is μ_1 ≥ λ, for every a, P and N_c, provided every graph of the family has μ_1 ≥ λ. HOLD, PROVED. It is uniform in P only because premise G gives one λ for all graphs.
- *Choice of n(P).* Take graphs G_{i(P)} of the family with i(P) → ∞ so slowly that n(P) e^{−λP/2} → 0. Then n(P) → ∞ and girth → ∞. HOLD (a choice).
- *Covariance bound.* For |f| ≤ 1 and 0 < t < P, with D = diag(f): E f(x_0)f(x_t) = Tr(D p_t D p_{P−t})/Tr p_P. Insert p = Π + R. The four terms are f̄² (f̄ the plain mean of f), ⟨f, R_{P−t} f⟩/n, ⟨f, R_t f⟩/n and Tr(D R_t D R_{P−t}); their moduli are at most 1, e^{−λ(P−t)}, e^{−λt} and (n−1)e^{−λP} (Hilbert–Schmidt norms, Fact 2). Also E f(x_0) = (f̄ + Tr(D R_P))/Tr p_P with |Tr(D R_P)| ≤ n e^{−λP}. Hence |Cov(f(x_0), f(x_t))| ≤ e^{−λt} + e^{−λ(P−t)} + 4n e^{−λP} + n² e^{−2λP}. This is U1's bound with an explicit constant. HOLD, PROVED. It is not used in steps 1–4; it shows that the two-point function of the mark decays at the rate of the gap.

### 4.2 Step 1 (CHECK:246) — HOLD

The two marked sites lie in different columns, strictly inside the cube spatially. A site (x, t) with |x − x_c|_∞ < jb is at maximum-coordinate distance jb exactly when |t| = T, where T = T_a is jb rounded to a lattice time. So a marked column meets X(j) in the two sites at times ±T. Columns are independent, so E[F | X(j)] = E[f(x¹_0) | x¹_{−T}, x¹_T] − E[f(x²_0) | x²_{−T}, x²_T]. For one column, by the product form of μ_P, the law of x_0 given x_{−T} = y and x_T = z is w(v) = p_T(y,v) p_T(v,z)/p_{2T}(y,z); the factor p_{P−2T}(z,y) cancels. With m(y,z) = Σ_v w(v) f(v): f_j = m(x¹_{−T}, x¹_T) − m(x²_{−T}, x²_T), and since the two columns are independent with the same law and E m = E f(x_0),

q_j = 2 (E m² − (E f(x_0))²).

Exact small case: T1 (section 6) compares this formula with a full enumeration of a periodic chain.

### 4.3 Step 2 (CHECK:248) — HOLD

Let the values f(v) be independent fair signs and write E_f for their average. Fix T with 2T < P and put c(v,v′) = E[w(v) w(v′)], the expectation over (x_{−T}, x_T) under μ_P. Then E m² = Σ_{v,v′} c(v,v′) f(v) f(v′) =: Q_T(f).

1. c ≥ 0, Σ_{v,v′} c(v,v′) = E[(Σ_v w(v))²] = 1, and c(v,v′) ≤ E[w(v)] = π_P(v) because w(v′) ≤ 1.
2. E_f Q_T = Σ_v c(v,v) = E Σ_v w(v)² =: s_T, because E_f f(v)f(v′) = δ_{vv′}.
3. Q_T − E_f Q_T = Σ_{v<v′} 2c(v,v′) f(v)f(v′), and the products f(v)f(v′) over unordered pairs are orthonormal under E_f. So Var_f Q_T = 2 Σ_{v≠v′} c(v,v′)² ≤ 2 max c · Σ c ≤ 2 max_v π_P(v).
4. E_f (E f(x_0))² = Σ_v π_P(v)² ≤ max_v π_P(v).
5. Put δ_P = 1/n + e^{−λP}; max_v π_P(v) ≤ δ_P by Fact 3, and δ_P → 0. Let ε = δ_P^{1/4} and J(P) = min(⌊δ_P^{−1/4}/4⌋, ⌊P/4⌋). By Chebyshev and Markov, the probability over f that |Q_T(f) − s_T| > ε for some integer 1 ≤ T ≤ J(P), or that (E f(x_0))² > ε, is at most J·2δ_P/ε² + δ_P/ε ≤ ½δ_P^{1/4} + δ_P^{3/4}, which is below 1 as soon as δ_P ≤ 1/4, so for all large P. So one sign function f_P has, for all integers 1 ≤ T ≤ J(P),

 |E m_T² − s_T| ≤ δ_P^{1/4} and (E f_P(x_0))² ≤ δ_P^{1/4}.

 The event is two-sided; U1 states the lower half only.
6. *Monotonicity.* For T < T′ < P/2, in the periodic process x_0 is independent of (x_{−T′}, x_{T′}) given (x_{−T}, x_T). So m_{T′}(x_{−T′}, x_{T′}) = E[m_T(x_{−T}, x_T) | x_{−T′}, x_{T′}] and E m_{T′}² ≤ E m_T². This holds for real T, T′; it needs the periodic process and not the lattice. So one f_P serves every spacing b and every mesh: for the lattice time T_a ≤ jb + a and the integer T′ = ⌊jb⌋ + 1, E m_{T_a}² ≥ E m_{T′}² as soon as a ≤ T′ − jb.

Each line agrees with U1's text. Exact small case: T1 checks points 1–4 and 6 for all 1024 sign functions on a ten-vertex graph.

### 4.4 Step 3 (CHECK:250–252) — HOLD

U1 argues on the infinite tree "given x_0" and then says that the bound "passes to G_n on the circle up to o(1)". I prove the bound on the finite graph directly. The inequality and the constants are U1's. The route differs in one place, marked below, and there my statement is slightly stronger (no o(1) from the girth).

**3a, Cauchy–Schwarz.** For any law of (y, x_0, z) with conditional law w_{y,z} of x_0, any map S from pairs (y,z) to subsets of the vertex set, and any real number B ≥ 1:

 E Σ_v w(v)² ≥ P(x_0 ∈ S(y,z), |S(y,z)| ≤ B)² / B.

*Proof.* If S ≠ ∅, Σ_v w(v)² ≥ Σ_{v∈S} w(v)² ≥ w(S)²/|S|. Let X = w_{y,z}(S(y,z)) on the event 1 ≤ |S(y,z)| ≤ B and X = 0 otherwise. Then Σ_v w(v)² ≥ X²/B, E X² ≥ (E X)², and E X = P(x_0 ∈ S, |S| ≤ B). ∎ (T1 tests this with random set maps.)

**3b, walks and girth.** Let g be the girth and R an integer with 2R + 1 ≤ g. *Claim:* a closed walk of length less than g reduces to the trivial walk by cancelling backtracks (… u, v, u … → … u …). *Proof.* The reduced walk is closed and non-backtracking. If it had positive length, take two indices i < j with the same vertex and j − i least; the piece between them has distinct vertices, and length at least 3 (length 1 would be a loop, length 2 a backtrack), so it is a cycle shorter than g. ∎ Hence two walks with the same end points and total length less than g have the same reduction.

Run the line process on [−T, T]. Let N_−, N_+ be the numbers of jumps before and after time 0, N = N_− + N_+, y = x_{−T}, z = x_T, and let ρ_−, ρ_+ be the reductions of the two walks from x_0, with c their number of common initial edges. On the event N ≤ R:
- ρ_+ is the unique geodesic from x_0 to z. (A geodesic is reduced and has length at most N_+; with the walk it has total length at most 2R < g, so it equals ρ_+.) The same holds for ρ_− and y.
- The path γ that runs back along ρ_− to the branch vertex and then out along ρ_+ is non-backtracking, joins y to z and has length |ρ_−| + |ρ_+| − 2c ≤ R. By the same argument it is the unique geodesic from y to z.
- Define S(y,z) as the set of vertices at distance at most 1 from the geodesic when d(y,z) ≤ R and the geodesic is unique, and S = ∅ otherwise. Then |S| ≤ (k+1)(d(y,z)+1) ≤ (k+1)(R+1). If c ≤ 1, the vertex x_0 is at distance c ≤ 1 from the branch vertex, which lies on γ; so x_0 ∈ S(y,z).

T2 checks all of this exhaustively on three cubic graphs of girth 6, 7 and 8, and shows by two negative controls that it fails when 2R ≥ g.

**3c, the tree fact.** Lift the two walks to the universal cover, the k-regular tree, from a point õ above x_0. The lift of a rate-1-per-edge walk is the same walk on the tree, the lift of a reduction is the reduction of the lift, and on a tree the reduction of a walk is the geodesic to its end point. So c is the number of common initial edges of the geodesics from õ to the end points ỹ, z̃ of two independent tree walks. The stabiliser of õ in the automorphism group of the tree preserves the law of the walk and acts transitively on the k(k−1) non-backtracking paths of length two from õ. So, given |ỹ| ≥ 2, the first two edges of the geodesic to ỹ are uniform among these paths, and

 P(c ≥ 2) = P(|ỹ| ≥ 2) P(|z̃| ≥ 2) / (k(k−1)) ≤ 1/(k(k−1)) ≤ 1/6 for k ≥ 3.

(T2 checks the equality exactly for k = 3, 4, 6 and small numbers of steps; Lean: `confluence_denominator`.)

**3d, the number of jumps.** N is Poisson with mean 2kT. By Markov's inequality P(N > 12kT) ≤ 1/6.

**3e, the line bound.** Let R = ⌊12kT⌋, B = (k+1)(12kT+1), and assume g ≥ 2R + 1. By 3b–3d, P_line(x_0 ∈ S, |S| ≤ B) ≥ P(N ≤ R, c ≤ 1) ≥ 1 − 1/6 − 1/6 = 2/3. By 3a, for the line process on G,

 s_T^{line} ≥ (4/9)/B.

*Where my route differs from U1's text.* U1 proves this for the tree and writes "the path stays in a ball that is a tree with probability tending to one". The quantity s_T contains the kernels of G_n, not those of the tree, so the passage of s_T itself would need convergence of the kernels. That is not needed: 3a holds on G_n as it stands, and only the probability of the event has to be compared with the tree, which 3b–3c do exactly once g ≥ 2⌊12kT⌋ + 1. U1's line is correct in substance; as written it is too short at this one point (CHECK:251, second sentence).

**3f, the circle.** Under μ_P the pair (x_{−T}, x_T) has density n p_{P−2T}(z,y)/Tr p_P against the line process, and w is the same function. By Facts 2 and 3 the density is at least ρ_P(T) := (1 − n e^{−λ(P−2T)})/(1 + n e^{−λP}) and at most 1 + n e^{−λ(P−2T)}. This is U1's "1 + O(n e^{−λ(P−2T)})". So s_T ≥ ρ_P(T)·(4/9)/B on the circle whenever ρ_P(T) ≥ 0. (Guide G2, part D, shows the density inside this range on a real member of the family.)

**3g, conclusion (ii).** Fix j and b. Let T′ = ⌊jb⌋ + 1 and B′ = (k+1)(12kT′ + 1). For P so large that T′ ≤ J(P) and girth ≥ 2⌊12kT′⌋ + 1, and a ≤ T′ − jb:

 q_j = 2(E m_{T_a}² − (E f_P(x_0))²) ≥ 2(E m_{T′}² − δ_P^{1/4}) ≥ 2(s_{T′} − 2δ_P^{1/4}) ≥ 2ρ_P(T′)(4/9)/B′ − 4δ_P^{1/4}.

As P → ∞ with j fixed, ρ_P(T′) → 1 (because n e^{−λ(P−2T′)} = n e^{−λP/2}·e^{−λ(P/2−2T′)} → 0) and δ_P → 0. Hence

 liminf_* q_j ≥ (8/9)/((k+1)(12k(jb+1)+1)) ≥ c/(jb+1), c = (8/9)/((k+1)(12k+1)),

using T′ ≤ jb + 1 and 12k(x+1)+1 ≤ (12k+1)(x+1) (Lean: `constant_independent_of_j`). The constant depends on k only; it does not depend on j, b or ℓ. For k = 6, c = 0.00174. This is (ii) with U1's own bound (CHECK:252).

### 4.5 Step 4 (CHECK:254) — HOLD

U1 says that PLAN (3)–(8), and with them (2) and (15), hold for this law "with sites in place of links". PLAN proves them for the Wilson law. I derive them again for a site law, because this is the step on which the contradiction rests.

**Setting.** μ is a probability law on the spin configurations of the torus with μ(σ) > 0 for all σ and μ(σ) proportional to a product of functions of the two spins of a bond. For a set D of sites, P_D h = E[h | spins outside D], an orthogonal projection, and V_D(h) = ‖h − P_D h‖². ∂D is the set of sites outside D that share a bond with D.

- **Fact M.** If no bond joins D_1 to D_2 and they are disjoint, the spins in D_1 and in D_2 are independent given all other spins, and the law of the spins in D given the rest depends only on the spins in ∂D. (The weight factorises.)
- **Fact S.** If h depends only on the spins in S, then P_D h depends only on the spins in (S∖D) ∪ ∂D, and P_D h = h if S ∩ D = ∅.
- **Fact C.** If D_1, D_2 are disjoint and no bond joins them, P_{D_1} P_{D_2} = P_{D_2} P_{D_1} = P_{D_1∪D_2}.

**(3).** A bond changes the maximum-coordinate distance from the centre by at most one lattice step, so no bond joins the set I_j of sites strictly inside X(j) to the sites strictly outside. By Fact M, f_j = E[F | X(j)] = P_{I_j} F. The sets I_j increase, so f_{j+1} = P_{I_{j+1}} f_j and ‖f_j − f_{j+1}‖² = q_j − q_{j+1}.

**(4).** Boxes of one colour are pairwise disjoint with no bond between them, so by Fact C the order inside a colour does not matter, and by Fact S a box that misses the current support acts as the identity. One colour moves the support by at most one box and one bond. With b above the propagation bound, every box that acts lies in I_{j+1}; such a projection fixes every function of the spins outside I_{j+1}, in particular f_{j+1}. With h_j = Q f_j: ⟨h_j, f_{j+1}⟩ = ⟨f_j, f_{j+1}⟩ = q_{j+1}, so q_{j+1} ≤ ‖h_j‖·√q_{j+1}, and q_{j+1} ≤ ‖h_j‖² ≤ q_j. Also E h_j = 0.

**(5).** Let x_0 = f_j, x_i = P_i x_{i−1} in sweep order, e_i = ‖x_i − x_{i−1}‖. Then Σ e_i² = q_j − ‖h_j‖². For a box i let ρ_i(k) = ‖(1 − P_i) x_k‖, k ≥ i; ρ_i(i) = 0. If P_k commutes with P_i then ρ_i(k) ≤ ρ_i(k−1); otherwise ρ_i(k) ≤ ρ_i(k−1) + e_k. Boxes that do not conflict commute (Fact C). So the final residual of box i is at most the sum of e_k over its at most d later conflicting boxes, V_{B_i}(h_j) ≤ d Σ e_k², and each k is counted for at most d boxes: Σ_B V_B(h_j) ≤ d²(q_j − ‖h_j‖²) ≤ d²(q_j − q_{j+1}).

**(6)–(8).** For a parent D with children A, B ⊂ D: z = h − P_D h, U = P_B z, V = P_A z (because P_B P_D = P_D). In the direct sum over all origins, with v = ‖z‖², S = ‖U‖² + ‖V‖², c = Re⟨U,V⟩: ⟨z, U+V⟩ = S gives S² ≤ v(S + 2c); V_A(h) + V_B(h) = 2v − S. With r = c_+/v this gives (2v − S)/v ≥ (3 − √(1+8r))/2 ≥ (1−r)². (For the last step put t = 1 − r ∈ [0,1]: (3 − 2t²)² − (9 − 8t) = 4t(t−1)²(t+2) ≥ 0.) Adding a child's offset permutes the origins, so the two child costs average to v_{s+1} each: v_s(1 − r_{js})² ≤ 2v_{s+1}. No property of the law is used here.

**(2).** Multiply (8) from the full torus (where P_D h = E h = 0, cost ‖h_j‖²) down to the leaves (cost m^{−4} Σ_B V_B(h_j)). The geometric factors multiply to at most PLAN's Γ. With S_j = Σ_s −log(1 − r_{js}), and if every r_{js} < 1,

 q_{j+1} ≤ ‖h_j‖² ≤ Γ e^{2S_j} Σ_B V_B(h_j) ≤ D_0 e^{2S_j} (q_j − q_{j+1}), D_0 = Γ d².

On a radius with a_j ≤ C and p_j ≤ 1 − η, −log(1−r) ≤ r/η for each level, so S_j ≤ C/η and q_{j+1} ≤ D_0 e^{2C/η}(q_j − q_{j+1}). This is PLAN (2), now for every site law of the setting, and so for the law of U1. T3 (section 6) checks (3)–(8) and (2) in exact arithmetic on three small column laws.

**(15) and the contradiction.** Fix an admissible geometry and constants C < ∞, 0 < η ≤ 1; put κ = log(1 + 1/(D_0 e^{2C/η})) > 0. At a radius that is good for (C, η), q_{j+1} ≤ e^{−κ} q_j; at every radius q_{j+1} ≤ q_j. Let G_N be the number of good radii in N ≤ j < 2N on a given torus. Then q_{2N} ≤ e^{−κ G_N} q_N, and q_N ≤ ‖F‖² ≤ 2. Fix N. By 3g there is P_0(N), and for each P ≥ P_0(N) a mesh a_0, such that q_{2N} ≥ c/(2(2Nb+1)) for all a ≤ a_0. On these tori

 G_N ≤ κ^{−1} log(4(2Nb+1)/c).

So limsup_* G_N/N ≤ log(4(2Nb+1)/c)/(κN), which tends to 0 as N → ∞. The lower density that (B) asks to be at least θ′ > 0 is therefore 0, for every C, η and every admissible ℓ, b, colouring and order of coordinates. (B), as displayed at PLAN:106–107, contains the condition a_j ≤ C, so it is the joint statement: it fails for all constants, and (A) and (B) cannot both hold. ∎

### 4.6 Order of the limits — HOLD

- The law and the mark depend on P only. The mesh enters through the rounding of jb, which step 2, point 6 removes.
- (ii) is proved for each fixed j with a first, then P. The convergence in P is not uniform in j, and none is needed: (A) and (B) take liminf_* at fixed N, where only the finitely many radii N ≤ j ≤ 2N occur, and N → ∞ comes last.
- The choice of f_P comes before ℓ, b, C, η are chosen: it is good for all integer times up to J(P) → ∞.
- U1 writes "(15) would give q_{2N} ≤ M²e^{−κθ′N/2} on the tails for all large N. Step 3 gives a lower bound of order 1/N." That is the same comparison, at the same place in the order of limits.

## 5. The separate claims of U1 that are not the main proof

### 5.1 The sharper form (CHECK:256) — HOLD

Text: "Put S_j = Σ_s −log(1−r_{js}). By (5) and (8), log(q_j/q_{j+1}) ≥ log(1 + e^{−2S_j}/D_0). Over N ≤ j < 2N the left sides add up to at most log(const·N). So for every K the fraction of radii with S_j ≤ K tends to zero."

PROVED here. The chain of section 4.5 gives q_{j+1} ≤ D_0 e^{2S_j}(q_j − q_{j+1}) whenever S_j < ∞, so q_j/q_{j+1} ≥ 1 + e^{−2S_j}/D_0 if q_{j+1} > 0. If some r_{js} = 1 then S_j = ∞ and the inequality reads q_j ≥ q_{j+1}, which is (3). The sum of log(q_j/q_{j+1}) over N ≤ j < 2N is log(q_N/q_{2N}) ≤ log(4(2Nb+1)/c), eventually in * at fixed N, by q_N ≤ 2 and step 3g. Hence, eventually in *,

 #{N ≤ j < 2N : S_j ≤ K} ≤ log(4(2Nb+1)/c) / log(1 + e^{−2K}/D_0),

and limsup_N limsup_* (1/N) #{N ≤ j < 2N : S_j ≤ K} = 0 for every K.

Three precisions. The derivation also uses (4) and the finite geometric constant Γ, not only (5) and (8). It needs q_{2N} > 0, which (ii) gives eventually in *. The limit is in the order of (A) and (B). The sharper form implies step 4, because a joint good radius has S_j ≤ C/η.

### 5.2 "The dependence of the law on P is not essential" (CHECK:258) — OPEN

The text calls itself a "sketch, not written out". It is not a proof and I do not certify it. I found no step that fails. What it would have to prove, stated exactly:

1. The claim that can be true is this: there is a sequence of column laws that depend on P only through a cutoff index I(P), such that the joint law of any fixed finite set of chains on any fixed time window converges, as P → ∞, to that of one fixed stationary product process with generator gap at least λ; and for the mark Σ_i 2^{−i}(f_i(x^{i,1}_0) − f_i(x^{i,2}_0)), liminf_* q_j decays more slowly than every exponential in j.
2. The law still depends on P, through the cutoff, and the spin space is still unbounded. So the heading says more than the sketch can give. Without the cutoff the law is one fixed law, but then the spin space is an infinite product and no longer finite.
3. Missing lines: the choice of the sign functions f_i for fixed graphs (the error of step 2 is then a fixed number of order n_i^{−1/4}, not a null sequence, and has to be compared with the size of s_T on the window of times that chain i serves); a growth condition on the sizes that makes the number i(T) of the first chain serving the time T small compared with T, since the lower bound is 4^{−i(T)} c/(T+1); the passage to the circle for all chains below the cutoff at once.

Section 12, N1 gives my own outline of how these lines can be supplied. It is unchecked and no verdict rests on it. The main statement does not use the sketch.

### 5.3 "Which half fails is known only from a guide" (CHECK:260) — a guide; OPEN as mathematics

Text: in `tree_split_guide.py` (k = 3, sweep omitted, a small Monte Carlo sample) the ratios v_{s+1}/v_s at the time splits stay between 0.27 and 0.47 for T = 8, 16, 32; the lower bound that (8) gives for S_j grows as 0.45, 0.78, 1.18; "That points to (A), by accumulation with a margin."

- *The numbers.* CHECKED by me: I ran the author's script again, unchanged, in my folder. The output is identical to the author's log (timing lines apart). The logged ratios lie between 0.269 and 0.470 and the three sums are 0.446, 0.781 and 1.183. The remark reports them correctly.
- *The rule of inference.* PROVED: 2c ≤ S and S = 2v_s − 2v_{s+1} in (6) give r_{js} ≤ 1 − v_{s+1}/v_s, and (8) gives −log(1 − r_{js}) ≥ ½ log(v_s/(2v_{s+1})). So if v_{s+1}/v_s ≥ η_0 > 0 at every level of every radius on the tails, then p_j ≤ 1 − η_0 everywhere and a_j ≥ η_0 S_j; with the sharper form, a_j ≤ C then holds only on a fraction of radii that tends to zero, and (A) fails. Also PROVED: a split in a spatial direction has agreement exactly zero for a column law, because h_j is a sum of two functions of single columns, U and V then pick disjoint sets of columns, and the residuals of different columns are orthogonal. So only time splits count, as the guide assumes.
- *What the guide does not cover.* It uses k = 3, which the cited theorem does not provide. It works on the infinite tree with the signs averaged out, not with one fixed sign function on a graph. It omits the sweep, so it tests f_j and not h_j = Q f_j. It treats one column and time windows that contain one end of the support, at 4 positions of the window with 150 sampled paths each, and only levels below the support length 2T, down to 52 to 58 cells. It reaches T ≤ 32 only. It is not PLAN's translated average over all origins of a four-dimensional hierarchy. A uniform lower bound on v_{s+1}/v_s at every level and every radius is not proved by anyone.
- *Verdict.* As a description of a guide the remark is accurate, and it is labelled as a guide in the text. As mathematics the question "which of (A), (B) fails in this law" is OPEN. Nothing in the main statement depends on it. Label for the direction "(A) fails by accumulation": GUESSED. My own heuristic in section 12, N4 points the same way and is also unchecked.

### 5.4 The other guides (CHECK:262) — reproduced

CHECKED by me: `tree_guide.py` and `graph_guide.py`, run again unchanged, give output identical to the logs on file. The numbers in the text match the logs (q√T near 0.23 for k = 3; the pairs 0.196/0.196, 0.108/0.112, 0.041/0.039, 0.011/0.012). My own guide G1 computes s_T on the tree by two different formulas and agrees with the author's values to five digits (section 6). These are guides. No proof step uses them, in U1 or here.

The sentence "From T = 4 on, this graph falls below the tree value because its cycles are too short" is ARGUED in the text and agrees with what I see on a real member of the cited family (guide G2: the 2184-vertex graph X^{5,13} is below the tree value at every tested time, by more than 15 percent from T = 0.3 on). It is the expected behaviour: section 12, N2 shows that for a fixed finite graph q_j decays exponentially.

### 5.5 The covariance bound (CHECK:244, last sentence) — HOLD

PROVED in section 4.1 with an explicit constant: |Cov(f(x_0), f(x_t))| ≤ e^{−λt} + e^{−λ(P−t)} + 4n e^{−λP} + n² e^{−2λP} for every |f| ≤ 1.

### 5.6 The reading and the proposed use (CHECK:264–266) — HOLD, with three precisions

- "It confirms the risk named at PLAN:561." HOLD in this sense: PLAN:561 says that information "detectable from arbitrarily distant enclosing surfaces might be absent in all the limiting separated two-point experiments", and that this "could make the signed shell test unnecessarily demanding even in a gapped theory". U1 exhibits exactly this in a comparison class: q_j ≥ c/(jb+1) while every two-point function of a single-site observable decays at the rate λ. Precision 1: it shows that the risk is real in a comparison class, not that it occurs on the matched Wilson law. Precision 2: the mechanism is neither a phase label nor tail information in the strict sense. The lower bound tends to zero, and the guides suggest that q_j itself tends to zero like (jb)^{−1/2}. The information on the surface about the mark fades, but only at a power rate.
- "It refutes nothing in PLAN, which claims sufficiency only (PLAN:115)." HOLD. PLAN:115 reads "This is a sufficient route. No necessity or strict weakening of the last packet is asserted." U1 uses (2); it does not contradict it.
- "It does not say that (A) or (B) fails for Wilson." HOLD.
- "If it is right, a proof of (A) and (B) has to use something about the Wilson law beyond positivity, shielding, reflection positivity and a transfer gap." HOLD for a proof of (A) and (B) *together*. Precision 3: U1 does not show this for a proof of (A) alone (section 8).
- "Rows 2328 and 2329 are the precedent … So U1, even when confirmed, would not be a kill of (A)." HOLD; see section 9 for the exact texts.

## 6. Attempts to break U1 by other routes

None of the attempts below broke a step or the statement. An exact finite example is a test of my derivation, not a proof step, and a floating-point run is a guide. All scripts and logs are in ./check-2556/ (hashes in section 11).

### 6.1 Exact small cases (rational arithmetic, all outcomes enumerated)

**T1, steps 1 and 2** (`t1_identities_exact.py`, 4 s). Petersen graph (10 vertices, 3-regular), kernel ((3I+A)/6)², periodic chains of 12 and 8 sites. For every T: the law of (x_{−T}, x_T) sums to 1; w is a probability vector; the marginal of x_0 is π; the coefficients c(v,v′) are nonnegative, add up to 1 and are at most π(v). Over **all 1024 sign functions**: the mean of E m² equals s_T exactly; the variance equals 2Σ_{v≠v′} c(v,v′)² and is below 2 max π (for the 12-site chain about 0.018 against 0.200); the mean of (E f)² equals Σπ². The inequality of 3a holds for 40 random set-valued maps and 5 values of B. E m² is nonincreasing in T. On a 6-site chain the formula of step 1 equals a brute-force sum over all 10⁶ configurations, for T = 1 and T = 2. Result: ALL CHECKS PASS. A wrong coefficient bound, a wrong variance formula or a wrong conditional law would have shown here.

**T2, step 3** (`t2_tree_girth_exact.py`, 0.4 s). (a) On the k-regular tree, by exact enumeration of walks: P(common first part of the two geodesics ≥ 2) = P(|ỹ| ≥ 2)P(|z̃| ≥ 2)/(k(k−1)), for k = 3, 4, 6 and all pairs of step numbers up to 6 (k = 3); the largest values are 0.129, 0.066 and 0.030, below 1/6, 1/12 and 1/30. (b) On three cubic graphs with 2R < girth (Heawood, girth 6, R = 2; McGee, girth 7, R = 3; Tutte–Coxeter, girth 8, R = 3), for all pairs of walks from a vertex with at most R steps in total (476, 3408 and 4260 pairs): the geodesics are unique and equal the reduced walks; d(y,z) = |ρ_−| + |ρ_+| − 2c; c ≤ 1 implies x_0 ∈ S; |S| ≤ (k+1)(d+1). (c) Negative controls with 2R ≥ girth (Heawood with R = 3, Tutte–Coxeter with R = 4): uniqueness or the length formula fails, as it must. Result: ALL CHECKS PASS. The condition girth ≥ 2R + 1 of 3b is sharp.

**T3, step 4** (`t3_chain_exact.py`, 22 minutes). Three single-column laws on a time circle with all configurations enumerated: a weighted triangle with a mark of three different values (3 states, 10 sites, 59049 configurations); the complete graph K_4 with a sign mark (4 states, 8 sites); a two-state chain with boxes of two sites and three colours (18 sites, 262144 configurations). Two nested surfaces, leaf boxes, a proper colouring, the sweep Q in colour order, and a hierarchy of end-interval splits with all cyclic origins. Checked exactly: (3) (the surface conditional expectation equals the projection on the inside, nesting, Pythagoras); the sum of the squared increments of the sweep equals q_1 − ‖h‖²; (4); (5); the identities of (6) at every origin; (7); (8), including that both child averages equal v_{s+1}; v_0 = ‖h‖²; the product chain; and (2). Result: ALL CHECKS PASS on all three. Limits of this test: the equalities are sharp tests of the algebra. The inequalities (5) and (2) hold here with wide margins (for example the ratio in (5) is 0.0039, 0.0092 and 0.0006 of the allowed value), so this test would not detect a constant that is wrong by a moderate factor. The geometry is one-dimensional and the lengths are small; the algebra of section 4.5 does not depend on the dimension.

### 6.2 A second derivation of the bound of step 3

On a vertex-transitive graph, s_T for the line process has the form s_T = Σ_{y,z} p_T(o,y)² p_T(o,z)² / p_{2T}(y,z) with a fixed vertex o (re-root the sum at x_0). For any set Ω of pairs, Cauchy–Schwarz gives s_T ≥ (Σ_Ω p_T(o,y)p_T(o,z))² / Σ_Ω p_{2T}(y,z). With Ω = {(y,z) : o ∈ S(y,z)} the numerator is P(x_0 ∈ S)² ≥ (2/3)², and the denominator is, after re-rooting at y, the expectation of |S(o,z)| over z, at most B. This gives s_T ≥ (4/9)/B again, with the counting done over pairs seen from x_0 and not through the conditional law. The graphs of the cited family are Cayley graphs, so this form applies to them. Guide G1 confirms numerically that the two forms of s_T agree. This is a rearrangement of the same inequality, so it confirms the bookkeeping, not the idea.

### 6.3 Guides (floating point; they prove nothing)

**G1** (`g1_tree_guide.py`, 1 s). s_T on the k-regular tree by the direct formula and by the re-rooted formula of 6.2: they agree to 10⁻¹⁴ relative. q = 2s_T equals the author's `tree_guide` values to five digits (k = 3: 0.39368, 0.23831, 0.14462, 0.09057, 0.05941 at T = 1, 2, 4, 8, 16). q√T lies between 0.23 and 0.39. All values are far above the proved lower bound, which is not sharp: the guide suggests T^{−1/2}, the proof gives T^{−1}.

**G2** (`g2_lps_guide.py`, 54 s). The member X^{5,13} of the cited family, built from the six integer solutions of a_0² + a_1² + a_2² + a_3² = 5 with a_0 = 1 as matrices over Z/13 with i = 5 (Lean: `lps_parameters`, `five_nonresidue_mod_13`, `generator_count`). Found: 2184 vertices, 6-regular, connected, bipartite, girth 8, diameter 7, largest nontrivial eigenvalue about 4.2495 in modulus (power iteration; the bound is 2√5 = 4.4721). s_T on this graph against the tree: 0.579/0.581 (T = 0.1), 0.370/0.387 (0.2), 0.245/0.290 (0.3), 0.100/0.202 (0.5), 0.007/0.128 (1.0). So this small graph drops below the tree quickly, as a fixed finite graph must (section 12, N2). The girth condition of 3e is not met on this graph even at T = 0.1 (it would need girth 15), so this is no test of 3e; the inequality s_T ≥ (4/9)/B still holds numerically at these times. For one fixed sign function, E m² is within 0.01 of s_T at all five times. The density of the periodic pair against the line pair stays inside the range of 3f for P = 6, 8, 12. The covariance of f(x_0) and f(x_t) is below e^{−λt} at t = 0.5, 1, 2, 4.

**Author's guides.** `tree_guide.py`, `graph_guide.py` and `tree_split_guide.py`, with hashes equal to CHECK:226–228, run again unchanged in my folder: exit 0, output identical to the logs on file apart from the timing lines.

### 6.4 The opposite argument

I tried to prove the opposite of (ii) from the gap. For a fixed graph one gets (section 12, N2) |m(y,z) − f̄| ≤ (8/3)√n e^{−λT} when √n e^{−λT} ≤ 1/4, so q_j ≤ (128/9) n e^{−2λ jb}: exponential decay, with the size of the spin space as a prefactor. U1 escapes this only because n(P) tends to infinity before j does, which is the order of limits *. So the opposite argument does not contradict (ii); it shows that the growth of the spin space with the period is necessary for (ii), and it agrees with what G2 and the author's graph guide show on fixed graphs. I also looked for a contradiction with PLAN's own controls: in the two-state law of fixed intensity (PLAN:514–524) PLAN proves (A) through a bound on the density of two private histories across a guard, of relative size e^{−2μg}. For the law of U1 the same density is n p_g(u,v), which the gap controls only up to n e^{−λg}. This is useless for n = n(P) → ∞. No contradiction arises.

### 6.5 Kernel-checked arithmetic

The written proof uses only elementary integer facts. They are in `Check2556.lean` (Lean 4.36.0, no sorry, no native_decide), with the axiom report in section 11: 6 ≤ k(k−1) for k ≥ 3; (6−1−1)·3 = 2·6 and (2·2)·9 = 4·(3·3) (the event has probability at least 2/3 and its square is 4/9); (D+1) + k(D+1) = (k+1)(D+1); 12k(x+1) + 1 ≤ (12k+1)(x+1); 4(k−1) < k² for k ≥ 3 (the gap k − 2√(k−1) is positive); 2R + 1 ≤ g implies 2R < g; 2(n+1) ≤ 3n for n ≥ 2; the parameters of X^{5,13}; and the polynomial identity (3−2t²)² − (9−8t) = 4t(t−1)²(t+2) on 41 integer points (the identity itself is proved by expansion in section 4.5). A negative file with two false statements is refuted by `decide`, as intended. The analytic steps are hand proofs; the kernel checked none of them.

## 7. The strongest version that I can certify, with all its premises

**Premises.**

- **P1 (CITED; the proofs in the paper are not checked by me).** Premise G of section 2: for k = 6 (more generally k = p + 1, p a prime congruent to 1 modulo 4) there are finite connected k-regular graphs G_i with orders and girths tending to infinity and with every nonzero eigenvalue of L = k − A at least λ = k − 2√(k−1). Source: Lubotzky, Phillips, Sarnak, Combinatorica 8 (1988), Theorems 3.4 and 4.1 and p. 267.
- **P2 (setting).** PLAN's column geometry of §5.9 in the transcription D1–D7 of section 3, with any admissible choice of ℓ, b, d, colouring and order of coordinates, that is, any choice for which the propagation bound of PLAN §5.2 holds.
- **P3 (two extensions of PLAN's class of controls, both necessary for this construction).** The spin space is the vertex set of G_{i(P)}; its size n(P) tends to infinity with the period, with n(P) e^{−λP/2} → 0. The mark is f_P applied to the spin, where the sign function f_P depends on P and is obtained by a counting argument, not by a formula.

Everything else is PROVED in section 4.

**Statement.** Let μ_P be the law D2 with p_t = e^{−tL} on G_{i(P)}. Then:

(a) μ_P is strictly positive and nearest-neighbour; columns are independent; it is invariant under lattice translations and reflections; it is reflection positive for site and bond reflections in every coordinate.

(b) The transfer of a row over one time step is e^{−aH}, where H ≥ 0 has the simple lowest eigenvalue 0 and no other spectrum below λ, for every mesh, period and number of columns.

(c) For every function g of one spin with |g| ≤ 1 and 0 < t < P: |Cov(g(x_0), g(x_t))| ≤ e^{−λt} + e^{−λ(P−t)} + 4n e^{−λP} + n² e^{−2λP}. Spins in different columns are independent.

(d) For all large P there are sign functions f_P such that the mark F = f_P(σ at (x¹,0)) − f_P(σ at (x²,0)) satisfies, for every b > 0 and every integer j ≥ 1 with the marked sites strictly inside X(j),

 liminf_* q_j ≥ (8/9) / ((k+1)(12k(jb+1)+1)) ≥ c/(jb+1), c = (8/9)/((k+1)(12k+1)) (0.00174 for k = 6).

 One f_P serves all b and ℓ. Also E F = 0 and ‖F‖² → 2.

(e) For every admissible geometry, with D_0 = Γd², every K < ∞ and every N for which the surfaces with N ≤ j ≤ 2N enclose the marked sites: eventually in *,

 #{N ≤ j < 2N : S_j ≤ K} ≤ log(4(2Nb+1)/c) / log(1 + e^{−2K}/D_0).

 In particular, for all C < ∞ and 0 < η ≤ 1, limsup_N limsup_* (1/N) #{N ≤ j < 2N : a_j ≤ C, p_j ≤ 1 − η} = 0.

(f) Hence (B) of PLAN, which contains the condition a_j ≤ C, fails for this mark for every choice of constants, and (A) and (B) cannot both hold.

**Not certified.** Which of the two conditions (a_j ≤ C, p_j ≤ 1 − η) fails. Any upper bound on q_j, so (T) for this law. Any statement for a spin space that does not grow with the period. The sketch of CHECK:258. Anything about the Wilson law.

## 8. What a verified U1 would and would not mean

"Verified U1" means the statement of section 7. Every consequence below is PROVED in this file from section 7 unless it carries another label.

### 8.1 For implication (2)

- U1 does not contradict (2). It uses (2): the contradiction in step 4 needs (2) to be true for the comparison law. I derived (2) for site laws (section 4.5) and tested it exactly (T3).
- It does not show that a constant in (2) is wrong or that (2) loses something that a better inequality would keep. What fails in the U1 law is the *conclusion* that (2) leads to, exponential decay of q_j. So the same holds for any other route whose conclusion is exponential decay of q_j, whatever its intermediate inequality.
- What it adds: on the comparison class of section 7 the chain "(A) and (B)" ⟹ "q_j decays exponentially" ⟹ "the reflected two-point function of the mark decays exponentially" holds ((2), (15), and the step at PLAN:375, which is conditional expectation on the exterior and Cauchy–Schwarz and uses only shielding). The second arrow cannot be reversed there: the U1 law has two-point decay at the rate λ, and even a uniform transfer gap, with q_j ≥ c/(jb+1). So the hypothesis of (2), a positive density of joint good radii, is not a consequence of positivity, shielding, reflection positivity and a gap.
- It would not mean that (2) is false, that the route is closed, or that the good radii are rare on the Wilson law.

### 8.2 For (A) alone

- Nothing is proved about (A) alone, in the U1 law or anywhere. The proof bounds the number of radii on which both conditions hold. If a_j ≤ C held on a positive density of radii in the U1 law, then by (e) the margin p_j ≤ 1 − η would have to fail on almost all of those radii, for every η.
- The guide of CHECK:260 points the other way (the margin holds at the tested splits and the sum grows). That is GUESSED. With it, (A) would fail in a gapped law. Without a proof, U1 is not a counterexample to "(A) follows from a gap".
- So run A's target is not touched at proof level. A proof of (A) alone from generic inputs is not excluded by U1. U1 is not a kill of (A) (section 9).

### 8.3 For (B) alone

- (B) as displayed at PLAN:104–108 counts the radii with a_j ≤ C and p_j ≤ 1 − η. That count has density zero in the U1 law for all constants. So (B) as displayed fails there. PROVED.
- For the margin by itself, that is p_j ≤ 1 − η on a positive density of all radii (the "retention bound on all radii" of PLAN:109), nothing is proved. The guide suggests that it holds in the U1 law. So U1 would not mean that near-perfect agreement occurs in a gapped law.
- For orientation, a fact about PLAN's own controls (CITED, PLAN:462–464, 508–512): in each of them where (A) or (B) fails, the transfer gap is zero or tends to zero with the period (a constant sign; intensities 1/P and 1/P²). The U1 law is a control with a gap that is uniform in the period, and what fails in it, at proof level, is the pair.

### 8.4 For the local version of PLAN §5.8 with (T)

- (ii) does not contradict (T). The lower bound c/(jb+1) tends to zero, and (T) asks only that inf_J liminf_* q_J = 0. Whether (T) holds in the U1 law is not decided: no upper bound on q_j is proved. The guides suggest q_j of order (jb)^{−1/2}, so (T) would hold there. GUESSED.
- (19)–(21) are not touched; they hold for site laws (my derivation, section 12, N3).
- A consequence that U1's text does not draw (my own deduction, section 12, N3, unchecked, three lines from (21) and (ii)): **in the U1 law, joint local success on a positive lower density of radii and (T) cannot both hold.** Reason: together they give an exponential bound for liminf_* q_{2N} (PLAN:453), which contradicts (ii). So the local version is exposed to U1 in the same way as the full version: generic gapped inputs cannot give local success and (T) together. If (T) holds in the U1 law, as the guides suggest, then local success fails there, and the failure sits at levels at or below the support scale, which are the levels that PLAN (9) does not pay.
- It would not mean that (T) fails for Wilson, or that the local version is a worse route than the full one.

### 8.5 For the matched Wilson family

- Nothing about whether (A), (B), the local sum and maximum, or (T) are true for Wilson. The U1 law is outside the Wilson class: the columns do not interact, there is no gauge symmetry, the single-site space grows with the period, and the mark is chosen by counting. PLAN §3(5) (PLAN:214): "A comparison theory can break an inference using only its common hypotheses. It cannot refute a Wilson-only assertion merely by sharing a symmetry."
- What it gives for Wilson work is a test of proofs. A proof of (A) and (B) together, or of exponential decay of q_j, whose hypotheses all hold for the U1 law, is wrong somewhere. The hypotheses that the U1 law satisfies are: strict positivity at finite cutoff; the nearest-neighbour Markov property, so shielding by surfaces; reflection positivity in every coordinate; lattice translation and reflection invariance; a uniform gap of the row transfer; uniform exponential decay of the two-point functions of single-site observables; a bounded centred local mark with norm bounded below; and with them PLAN (3)–(11).
- So a proof of both inequalities for Wilson has to use an input that the U1 law lacks. This is the last sentence of CHECK:264, and it HOLDS at this scope. It says nothing about which input, and nothing about how hard that is.

## 9. The last clause of gate G2, and the kill kind

The decision stays with the lead. This section gives the texts and what U1, at the scope of section 7, does and does not satisfy. Labels: the texts are CITED with file and line; the mathematical facts used are PROVED in sections 4, 5 and 8; my reading of the clause in 9.2 and the classification in 9.3 are ARGUED.

### 9.1 Texts (CITED)

- G2, LANE/library/cmteq-owner-decisions-neon.md:67: "Reject current-model briefs targeting known restatements of the low block or physical-separation covariance (`(3.7)`/`L_low`, `(BI)`/`(BI-chi)`, `H4`/cylinder tail) or inequalities sandwiched between trace bounds / stronger than target in a comparator."
- Its scope words, same file, line 65: "The middle gate (current-model proof briefs only; checks and new-model crux runs exempt)". The registry repeats them (LANE/library/test-registry.md:27, T-07: "checks/new-model crux runs exempt").
- The clause's own instance, same file, line 63: row 2335 chased H4, which was "strictly stronger than target in my verified two-state check" (u ≤ 1/515 against u ≤ 1/64).
- The precedent, LANE/FINISH.md:2414–2415 and the primary text LANE/library/cmteo-check-complete-cuts.md:95–97. Row 2328 first recorded "(C) fails in a gapped comparison theory, so K1 for (C) as stated". The check of row 2329 returned "L4 FAILS (K1 for Wilson (C) is not established: Wilson (C) is undecided on the running trajectory at every named radius)". Its text: "The scalar is a fair test of an inference that uses only a gap, or only small normalized excited trace and general positive-kernel structure. […] Thus (C) is strictly stronger in this comparator class. A derivation using a Wilson-specific premise is outside the refuted class." and "**K1** applies to the universal comparator assertion or to a method's explicit input that (C) holds for every such gapped field. **K3** applies to the proof style that requires deriving unrestricted (C) from just those generic inputs. There is **no established kill of Wilson (C)**". The lead's note: "K1 applies only to the generic assertion that every gapped field satisfies (C). For Wilson (C) the kill is K3: the proof style that derives unrestricted (C) from a gap or small trace alone fails. Wilson (C) itself is undecided." And: "(C) goes to the crux text's "must avoid" list with the checked scope".
- "Strictly weaker", LANE/library/cmtev-contract-r8.md:50: "On a stated class and under stated background assumptions, N is strictly weaker than O when O implies N there and the converse fails there. The failure of the converse needs evidence, for example a case of the class in which N holds and O fails."
- Kill kinds, LANE/FINISH.md:70, rule 13(g): "K1, the target inequality (or the method's own input) is false, shown by a counterexample to it; K2, a proof step is wrong and a corrected step might still work; K3, one proof style fails (a sufficient condition or a necessary test for that style fails) while the target stays open; K4, rule (c) ended the line." PLAN §3(4) (PLAN:213): "K1 refutes the assertion in its own class. K2 breaks a proof. K3 excludes a method only in its proved scope. K4 spends a budget."

### 9.2 Is the clause "stronger than target in a comparator" met at its exact scope?

I read the clause as its instance and the precedent use it: an inequality X that a brief targets as the means to a target Y is stronger than target in a comparator when, on a stated comparison class, X implies Y and a member of the class has Y without X. Here Y is what the packet is to deliver, in the comparator's terms: exponential decay of the reflected two-point function of the bounded mark (PLAN (15)–(16)).

- **X = "(A) and (B)" together.** This is the same as (B) as displayed, which contains (A). It is also the same as "S_j ≤ K on a positive lower density of radii for some K": a joint good radius has S_j ≤ C/η, and S_j ≤ K gives a_j ≤ K and p_j ≤ 1 − e^{−K}. Class: the laws of section 7. X implies Y there (section 8.1). The U1 law has Y, and even a uniform transfer gap, without X (section 7 (c), (f)). **The clause is met for this X, at proof level, conditional on the cited premise P1 only.** In the words of the precedent, the pair is strictly stronger in this comparator class, and a derivation that uses a Wilson-specific premise is outside the refuted class.
- **X = (A) alone: not met.** First, there is no proof that (A) fails in the comparator; there is a guide, and by the process rule of this run a floating-point computation is a guide, never a proof step. Second, (A) alone is not "stronger than target" in the sense above, because (A) alone does not imply Y on PLAN's own comparison class: in the second control of PLAN §5.10, (A) holds and the mark keeps a component that does not decay (PLAN:524–526). So for (A) alone the comparison with the target is open in both directions.
- **X = the margin alone, (2), (T), or the local sum and maximum: not met.** U1 proves nothing against any of them separately.

Scope words of the gate. The clause rejects "current-model briefs", and "checks and new-model crux runs" are exempt. Whether rows 2555 and later are current-model briefs or new-model crux runs is a classification in the lead's record, and I do not make it. On the wording of the briefs: text A (PLAN:160–168) targets (A) and adds "A direct joint success with (B) is welcome"; text B (PLAN:178–186) targets the margin on A's radii, so B's success is the joint statement. Therefore: the target of A, taken alone, does not meet the clause. The joint target of A and B does, on the class of section 7.

Three differences from the precedent that the lead may weigh. (1) There, (C) was one inequality and the row's own target. Here the proved failure is of a conjunction, and the proof does not say which conjunct fails. (2) There, the comparator was a fixed scalar field. Here it is a family of column laws without spatial coupling whose spin space grows with the period: the kind of law PLAN uses for its own controls ("scale-dependent one-dimensional spin laws repeated independently over space", PLAN:528), with the further premise P3. (3) PLAN already calls its route sufficient only (PLAN:115), names this risk (PLAN:561), and tells the author of A "Do not use a comparison law to refute a claim confined to Wilson" (PLAN:168).

### 9.3 Kill kind under FINISH rule 13(g) and PLAN §3

**None for any statement about Wilson, and none for any claim of PLAN.** In detail:

- **K1.** U1 is a counterexample to one assertion only, the universal comparator assertion: "every law of the class of section 7 with a uniform transfer gap satisfies (A) and (B) for every bounded centred local mark". No text on file asserts it; PLAN:115 and PLAN:561 disclaim it. For Wilson (A), Wilson (B) and their conjunction there is no K1. This is the reading that the check of row 2329 and the lead's note fixed for (C).
- **K2.** None. No proof step of PLAN is shown wrong. U1 relies on PLAN (3)–(8).
- **K3.** The proved scope is one proof style: deriving (A) and (B) together, or exponential decay of q_j, from only the hypotheses that the U1 law satisfies (the list in section 8.5). If the lead acts on U1, this is its kind and its scope, as a "must avoid" for authors of A and B and as a test for the checks Ac and Bc. It ends no line now: no submitted proof uses this style, so no repair question arises.
- **K4.** Not applicable.

The quantifier statement that rule 12(g) asks for ("what exactly is excluded").

*Excluded:* any derivation, valid for all strictly positive, reflection positive, translation invariant nearest-neighbour column laws (with a finite spin space that may depend on the period) that have a uniform row transfer gap, and for all bounded centred local marks, of any of these: (A) and (B) for some constants; a positive lower density of radii with S_j ≤ K; exponential decay of liminf_* q_j, or any upper bound for it below c/(jb+1).

*Not excluded:* any statement about the Wilson law; a proof of (A) alone or of the margin alone from generic inputs; a proof that uses a hypothesis that fails in the U1 law; a derivation restricted to marks other than the sign functions that step 2 selects (the proof covers most sign functions of the spin and no other kind of mark); any law whose single-site space stays bounded as the period grows.

If the lead acts on U1, a text at the checked scope would read: "Do not derive (A) and (B) together, or exponential decay of q_j, from strict positivity, shielding, reflection positivity and a transfer gap alone: these inputs hold in the column laws of row 2556, where the pair fails. Test any such inference on that law. Nothing is known there about (A) alone, and nothing follows for Wilson." This is a proposal of wording, not a decision.

One fact of process for the lead. This check is by a model other than the author, as rule 14(b) and PLAN §3(1) ask ("a model other than its author"; "the one other-model check"). Author and checker are from the same provider. Rule 12(g), in its older wording, says that "a route is closed only by an obstruction whose truth and exact scope a different provider has checked". On my reading U1 closes no route, so the difference does not bite here; I record it so that it is not overlooked.

## 10. Verdicts, with locations

| # | Item | Location | Verdict | Basis |
|---|---|---|---|---|
| 1 | Statement (i): uniform gap of the row transfer | CHECK:240 | HOLD | PROVED, 4.1; uniform in P by premise P1 |
| 2 | Statement (ii): liminf_* q_j ≥ c/(jb+1) | CHECK:241 | HOLD | PROVED, 4.2–4.4, given P1 |
| 3 | "Hence no choice of ℓ, b, C, η, θ, θ′ satisfies both (A) and (B) for this mark" | CHECK:242 | HOLD | PROVED, 4.5 |
| 4 | The graph family and the cited theorem | CHECK:244 | HOLD, with a correction of scope | the paper gives k = p + 1, not every k ≥ 3; statements read in the primary source (section 2); its proofs not checked |
| 5 | Strict positivity and reflection positivity | CHECK:244 | HOLD | PROVED, 4.0, 4.1 |
| 6 | Gap of the tensor product | CHECK:244 | HOLD | PROVED, 4.1 |
| 7 | n(P) → ∞ with n e^{−λP/2} → 0 | CHECK:244 | HOLD | a choice |
| 8 | Covariance bound | CHECK:244 | HOLD | PROVED, 4.1, with the explicit term 4n e^{−λP} + n² e^{−2λP} |
| 9 | Law and mark meet PLAN's definitions of columns, surfaces and limits | CHECK:239, 244, 246 | HOLD, with two declared extensions | section 3; premise P3 |
| 10 | Step 1, the prediction | CHECK:246 | HOLD | PROVED, 4.2; test T1 |
| 11 | Step 2, concentration over f and monotonicity in T | CHECK:248 | HOLD | PROVED, 4.3, with explicit ε and J(P); test T1 |
| 12 | Step 3, the tree estimate | CHECK:250 | HOLD | PROVED, 4.4 (3a–3e); test T2 |
| 13 | Step 3, passage to G_n on the circle | CHECK:251 | HOLD in substance; the written line is too short | supplied in 3b, 3c, 3f; no o(1) from the girth is needed once girth ≥ 2⌊12kT⌋ + 1 |
| 14 | Step 3, the final bound | CHECK:252 | HOLD | PROVED, 3g |
| 15 | Step 4, the contradiction | CHECK:254 | HOLD | PROVED, 4.5, with (3)–(8), (2), (15) derived again for site laws; test T3 |
| 16 | Order of the limits | the whole proof | HOLD | 4.6 |
| 17 | The sharper form | CHECK:256 | HOLD | PROVED, 5.1 |
| 18 | "The dependence of the law on P is not essential" | CHECK:258 | OPEN | a sketch, not a proof; no failing step found; 5.2 |
| 19 | Which half fails | CHECK:260 | guide, reproduced; OPEN as mathematics | 5.3 |
| 20 | The other guides | CHECK:262 | reproduced | 5.4; guides only |
| 21 | The reading of U1 | CHECK:264 | HOLD, with three precisions | 5.6 |
| 22 | The proposed use and the precedent | CHECK:266 | HOLD | section 9 |

**FAIL: none.**

**Is U1 true as stated?** Yes for the main statement (rows 1–16), with "Fix k ≥ 3" read as "fix k = p + 1 as in the cited theorem" and with the cited theorem as its one imported premise. The sharper form is true as well. The sketch and the remark on which half fails are not proofs and stay open.

**First failing line:** none found.
**First missing line in the proof of the main statement:** CHECK:251, the passage from the tree to G_n ("For fixed T this passes to G_n on the circle up to o(1) … so the path stays in a ball that is a tree with probability tending to one"). It is supplied in section 4.4 (3b, 3c, 3f).
**First statement of U1 that is not proved:** CHECK:258, the sketch. The next is CHECK:260.
**First unproved step beyond U1:** whether (A) alone fails in the U1 law, that is, a lower bound on v_{s+1}/v_s that is uniform over the time splits below the support scale, for h_j with the sweep, on the graphs of the family.

## 11. Receipts

**Environment.** The work ran on the Mini itself, alone, with no ssh and no subagents. Nothing was committed, pushed or posted, and no repository file was edited. Python 3.9.6, standard library only (integers, fractions, floats; no numerical library is installed or used), run as `python3 -I` under `nice -n 15` with OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1. Lean: `ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000`; the binary reports "Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit …, Release)". Before each Lean job `pgrep -x lean` showed no lean process and `memory_pressure` showed 66 to 68 percent free memory.

**Peak memory of the largest script.** CHECKED by a second run of T3 under `/usr/bin/time -l` (`t3_rerun.log`, `t3_rerun.time.txt`): maximum resident set size 431,144,960 bytes (about 0.43 GB), 1375 s, exit 0, ALL CHECKS PASS, and the output is identical to the first run apart from the timing fields (`t3_rerun.diff.txt` is empty). The first run was not measured. All other scripts are far smaller.

**Lean.** `Check2556.lean`: exit code 0, twelve theorems, no sorry, no native_decide (the two words occur once, in the header comment). The proofs use `decide`, `omega` and short rewriting steps; all give terms that the kernel checks. Output of `#print axioms`, verbatim:

```
'Check2556.confluence_denominator' depends on axioms: [propext, Quot.sound]
'Check2556.event_arithmetic' does not depend on any axioms
'Check2556.neighbourhood_size' depends on axioms: [propext]
'Check2556.constant_independent_of_j' depends on axioms: [propext, Quot.sound]
'Check2556.gap_positive' depends on axioms: [propext, Quot.sound]
'Check2556.girth_condition' depends on axioms: [propext, Quot.sound]
'Check2556.windows' depends on axioms: [propext, Quot.sound]
'Check2556.lps_parameters' does not depend on any axioms
'Check2556.five_nonresidue_mod_13' does not depend on any axioms
'Check2556.five_residue_mod_29' does not depend on any axioms
'Check2556.generator_count' does not depend on any axioms
'Check2556.margin_polynomial_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The run was repeated at the end (`lean2.log`); the report is identical. What the kernel checked is integer arithmetic only (list in section 6.5). `five_residue_mod_29` is not used by the proof. `Negative2556.lean`: exit code 1, as intended; `decide` reports that both false statements are false ("x² ≡ 4 has no solution modulo 13" and "(6−1−1)·3 = 2·7").

**Files, all under ./check-2556/, with SHA-256.**

```
bcf8ea95507913fe45b2eb2b36aee36d8ece2cb44a2562e150bc17a7231953d3  Check2556.lean
ab76086491217d9a861f5b497e231bd9f0a2b2557a5fb14a03ccd915df05b95a  Negative2556.lean
8ed24fc6ae6058d4fd3f7576098539fec8a9c886757710df54a22dacf3a1ec1f  t1_identities_exact.py
3905b693a0a0c729aa3cccc69ba941bb59c2dc096d7dc00dbca26ac88614819c  t2_tree_girth_exact.py
5c3701be296d3727d5af8d442168b749b17170956aa490b3f1d8b080ee8e146d  t3_chain_exact.py
688a28301a9d45873d8db72080193442fa108a0b65569a68fa35bd16e0b8c40c  g1_tree_guide.py
451bba967415ff93017c27dcff850bfe28c22ac9a30319cfc5a0c18f11ad50d1  g2_lps_guide.py
79d0613293f56866db7ed36e6223b1fb0784a3bd70f89dfd85c9503c09fb2e48  tools/pdf_dump.swift
8a5db7d39faa0e8343e01ab842f0a7654c49ce17d48f95a8a82a0f2ccfbfe095  t1_identities_exact.log
a3b80746f6c17da41bded6308dfa6ff0578dcf18740ea3aed0a1be638030d292  t2_tree_girth_exact.log
23e167fcfa08878bb1a124a1b327fd018d0600368fd0c6a1788121ddadc1a03d  t3_chain_exact.log
bfb2e84f2b61951837c1b8835fde5f34cc44e3b9e379932ffe3a8083b44f5404  g1_tree_guide.log
9617b7e891fd0fb2bdc099d28dd459a1edbe5f6a370a3d84ed8a1523bb33a55c  g2_lps_guide.log
a2e286d164d3a5dd0f09c33f1739d9152e54b2f7036c500bff91d37a6f2740c6  lean1.log
fa45b9cc7a84daccddd867374eff39a04c30cfafa1183f512e236cd68801a1aa  lean_neg.log
073b84bd275370a55aff11c71a16aea203f8637e39776c5ac3f8f33aabdbd384  fetch-lps/LPS.pdf
```

Also there: `author-guides/` (copies of the author's three guide scripts, with hashes equal to CHECK:226–228, my rerun logs and the comparisons with the logs on file), `lps-out/` (pages 1–9 of the fetched paper as images, and its unreliable text layer), `lean2.log`, `lean_neg2.log`, `t3_rerun.log`.

**Results of the runs.** T1: ALL CHECKS PASS (4 s). T2: ALL CHECKS PASS (0.4 s). T3: ALL CHECKS PASS (three instances; 90 s, 68 s, 1191 s). G1: GUIDE PASS (1 s). G2: GUIDE PASS (54 s). Author's three guides: exit 0, output identical to the logs on file. Source hashes: PLAN equals the hash at CHECK:5.

**Network.** Read-only, HTTPS, for the one cited paper. Fetched into the fresh folder `fetch-lps/` and treated as data: a public copy of the journal article (17 scanned pages, from a university course page), and the Crossref record of DOI 10.1007/BF02126799, which confirms authors, title, journal, volume, issue, year and pages. Two other requests returned no content (a record page answered 403; the publisher's page returned a script challenge). No text tool for PDF is installed, so I rendered the pages to images with a short script of my own (`tools/pdf_dump.swift`) and read the images. The text layer of the scan is garbled; I used it only to locate pages.

**Slips of process, reported as they happened.**
1. One process-listing command of mine printed a path of a home folder into the tool output of this session. It was not copied into any file. After that I used only `pgrep -x lean | wc -l`. A search of my folder for home paths finds none.
2. I wrote three small temporary files (the three logged guide outputs, about 2.7 kB together) to the system's temporary folder, outside this folder, against the instruction. I deleted them at once and redid the comparison inside `author-guides/`. The harness itself keeps the output of background jobs in a temporary folder of its own; that is not under my control.

**Failures on the way.** The first draft of the third T3 instance broke PLAN's propagation premise (the sweep would have reached past the second surface); I changed the geometry before any run and report the instance that ran. The first two attempts to reach the paper failed as described. No test failed.

## 12. Arguments of my own — UNCHECKED

Nobody has checked this section. No verdict in sections 2–10 rests on it. Section 8.4 quotes N3 and says so. Sections 5.2, 5.3, 5.4 and 6.4 point here for context only.

### N1. One way to write out the sketch of CHECK:258 — ARGUED

Take k and the graphs of premise P1, with n_i vertices and girth g_i, and put T_i = ⌊(g_i − 1)/(24k)⌋, so that g_i ≥ 2⌊12kT⌋ + 1 for all T ≤ T_i. Pass to a subsequence with T_i ≥ 4^i.

1. *A fixed sign function for each graph.* On the line process of G_i the law of x_0 is uniform. Step 2 of section 4.3, with max π = 1/n_i, gives a sign function f_i with |E m_T² − s_T| ≤ n_i^{−1/4} for all integers T ≤ ⌊n_i^{1/4}/4⌋ and with (mean of f_i)² ≤ n_i^{−1/4}. A k-regular graph of girth g has at least (k−1)^{⌊(g−1)/2⌋} vertices, so n_i ≥ (k−1)^{12kT_i}. For k = 6 and T_i ≥ 1 this is far above (9B(T_i))⁴ and above (4T_i)⁴, where B(T) = (k+1)(12kT+1). Hence 2n_i^{−1/4} ≤ (2/9)/B(T) for all T ≤ T_i, and all integers T ≤ T_i are covered.
2. *The circle.* For this fixed f_i and P → ∞: E_P m_T² ≥ ρ_P(T) E_line m_T² by 3f, and (E_P f_i)² tends to the squared mean of f_i. With 3e, the single-chain quantity satisfies liminf_* q_j^{(i)} ≥ 2((4/9)/B(T′) − 2n_i^{−1/4}) ≥ (4/9)/B(T′) for T′ = ⌊jb⌋ + 1 ≤ T_i.
3. *The product.* Let the spin of a column be (x^{(1)}, …, x^{(I(P))}) with independent chains on G_1, …, G_{I(P)}, where I(P) is the largest i with n_i ≤ e^{λP/4}; I(P) → ∞. Let F = Σ_{i ≤ I(P)} 2^{−i}(f_i(x^{(i),1}_0) − f_i(x^{(i),2}_0)), so |F| ≤ 2. The law is a product of strictly positive, reflection positive nearest-neighbour laws, so it has these properties. Its row transfer has the generator Σ_i L_i on the columns, with gap min_i μ_1(G_i) ≥ λ. By independence the prediction is f_j = Σ_i 2^{−i} f_j^{(i)}, and the terms are centred and independent, so q_j = Σ_i 4^{−i} q_j^{(i)} ≥ 4^{−i} q_j^{(i)} for every i ≤ I(P).
4. *The bound.* For T′ ≥ 1 choose i = max(1, ⌈log_4 T′⌉). Then T_i ≥ T′ and 4^{−i} ≥ 1/(4T′). So liminf_* q_j ≥ (1/9)/(T′(k+1)(12kT′+1)) ≥ c_2/(jb+1)² with c_2 = (1/9)/((k+1)(12k+1)).
5. *The limit law.* For every fixed set of chains and every fixed time window, the law under period P converges to the stationary product process, because the density of 3f tends to 1 for each fixed chain. The mark converges uniformly.

If this is right, section 7 (a)–(f) hold for this family with c/(jb+1) replaced by c_2/(jb+1)², the law depends on P only through the cutoff I(P), and it converges locally to one fixed law with gap λ. The spin space still grows with P. Without the cutoff one would have one fixed law on an infinite product space; then "strictly positive at finite cutoff" has no direct meaning, and I did not pursue it.

### N2. A fixed finite graph gives exponential decay of q_j — ARGUED

Let G be connected, k-regular, on n vertices, with gap λ, and |f| ≤ 1 with mean f̄. With p_T = Π + R_T and D = diag(f):

 m(y,z) − f̄ = [ ((R_T f)(y) + (R_T f)(z))/n + (R_T D R_T)(y,z) − f̄ R_{2T}(y,z) ] / (1/n + R_{2T}(y,z)).

By Fact 2, |(R_T f)(y)| ≤ e^{−λT}√n, |(R_T D R_T)(y,z)| ≤ e^{−2λT} and |R_{2T}(y,z)| ≤ e^{−2λT}. With x = √n e^{−λT} < 1 this gives |m(y,z) − f̄| ≤ (2x + 2x²)/(1 − x²) = 2x/(1 − x), so |m − f̄| ≤ (8/3)√n e^{−λT} when x ≤ 1/4. The bound is pointwise in (y,z), so it holds under the line law and under every periodic law, and

 q_j = 2 Var(m) ≤ (128/9) n e^{−2λT}.

Consequences. For a spin space of fixed size, (ii) is impossible. For (ii) at the time T the spin space needs at least about c e^{2λT}/(T+1) points. So the growth of the spin space with the period (premise P3) cannot be removed from this kind of construction. This does not say that (A) and (B) hold for a fixed finite spin space: exponential decay of q_j is necessary for them, not sufficient.

### N3. Site versions of (11) and (19)–(21), and the local version in the U1 law — ARGUED

Setting of section 4.5. Let I be the set of sites strictly inside X(k), k > j + 1.

- *(11).* Every projection that acts in the sweep has its box inside I_{j+1} ⊂ I, and P_I P_B = P_I for B ⊂ I. So P_I h_j = P_I f_j = f_k by (3). For D ⊃ I, V_D(h_j) = ‖h_j‖² − ‖P_D h_j‖² ≥ ‖h_j‖² − ‖P_I h_j‖² = H − q_k. If all sides of the level-s rectangle are at least twice the side R_k of a cell cube that contains I, at least b_s/2⁴ origins contain that cube. So W_s ≥ 2^{−4}(H − q_k).
- *(19).* Start the product of (8) at the common length n_* and end at the leaves with (5): W_* ≤ Γ d² e^{2S_loc}(q_j − q_{j+1}), where S_loc sums −log(1 − r_{js}) over the retained levels. On a radius with local success, e^{2S_loc} ≤ e^{2C/η}; write D_* = D_0 e^{2C/η} as PLAN does. With (11) for k = 3N and H ≥ q_{j+1}: q_{j+1} − q_{3N} ≤ 2⁴ D_*(q_j − q_{j+1}).
- *(20), (21).* The differences q_j − q_{3N} are nonnegative and nonincreasing in j, and contract by the factor 1/(1 + 1/(2⁴D_*)) on each successful radius. With at least θ′N/2 successful radii in N ≤ j < 2N: q_{2N} − q_{3N} ≤ M² e^{−λ_loc N}, λ_loc = (θ′/2) log(1 + 1/(2⁴D_*)). (PLAN writes λ for this rate; I write λ_loc, because λ is the gap of the graph here.) Summing over n = N, N+1, … with 2(n+1) ≤ 3n gives limsup_*(q_{2N} − q_J) ≤ M² e^{−λ_loc N}/(1 − e^{−λ_loc}) for every fixed J ≥ 2N.

*Consequence in the U1 law.* Suppose joint local success held on a positive lower density of radii. Here M² can be taken as 4. Fix N so large that 4e^{−λ_loc N}/(1 − e^{−λ_loc}) ≤ c/(2(2Nb+1)). Then for every J ≥ 2N,

 liminf_* q_J ≥ liminf_* q_{2N} − limsup_*(q_{2N} − q_J) ≥ c/(2Nb+1) − c/(2(2Nb+1)) > 0,

a bound that does not depend on J. So inf_J liminf_* q_J > 0 and (T) fails. Hence in the U1 law local success on a positive lower density and (T) exclude each other.

### N4. Which half fails: a heuristic — GUESSED

Take one column and f_j without the sweep. A box whose time interval has half-length τ much smaller than T, around the surface time T, contains x_T and neither x_0 nor x_{−T}. Given the spins at the two ends of the interval, x_T sits near the geodesic between them, with a position that fluctuates by about √τ steps. The weight w_{y,z} is spread over about √T vertices near the middle of the geodesic from y to z. For random signs the mean square of m(y,z) − m(y,z′) is Σ_v (w_{y,z}(v) − w_{y,z′}(v))², which for a shift of z by δ steps is about (δ²/T)·s_T. So the conditional variance of f_j in such a box is about (τ/T) times its norm: below the support scale the normalised cost W_s is proportional to the time length. Then each time split halves W_s and gives v_{s+1}/v_s near 1/4. By (6), r ≤ 3/4; by (8), (1 − r)² ≤ 1/2, so r ≥ 1 − 1/√2 = 0.29. Above the support scale W_s stays near H and v_{s+1}/v_s is near 1/2. There are about log_2(jb/ℓ) time splits below the support scale. This predicts p_j ≤ 3/4 and a_j growing like log j, that is, failure of (A) by accumulation with a margin, and it predicts that the lower bound for S_j grows by ½ log 2 = 0.35 per doubling of T. The author's guide shows ratios between 0.27 and 0.47 and increments 0.34 and 0.40, and its log shows W roughly proportional to the length of the window (for T = 32: 0.126, 0.066, 0.039, 0.019, 0.010 and 0.0065 of H at 1024, 544, 296, 166, 96 and 58 cells). The heuristic ignores the sweep, the overlap of the children, the average over all origins, the transition at the support scale, and the difference between the tree and the graphs.

### N5. Where a generic derivation from a gap breaks, and what the U1 law lacks — ARGUED

- *Mixing in sup norm.* In time t the walk makes at most 2kt jumps with probability at least 1/2, and a ball of radius r has at most k^{r+1} vertices. So the walk is at total-variation distance at least 1/4 from uniform until t ≥ (log_k(n/4) − 1)/(2k). The relaxation time 1/λ in L² is bounded, and the mixing time in sup norm tends to infinity with the period. After *, every surface at fixed jb lies inside this window. This is the mechanism of U1 in one sentence: the gap controls two-point functions, and the surface reads the full spin.
- *The guard.* PLAN proves (A) for its two-state law of fixed intensity through the density of two private histories across a guard, of relative size e^{−2μg} (PLAN:516–524). For the U1 law that density is n p_g(u,v), and the gap bounds |n p_g − 1| only by n e^{−λg}. A hypothesis that bounds such a density, or the ratio of four guard kernels in PLAN (24), uniformly in the period fails in the U1 law, so a proof that uses it is not excluded. PLAN:554 says that no such uniform bound is being proposed.
- *Other things the U1 law lacks:* a single-site space that stays bounded (N2), any coupling between columns, a gauge constraint. I do not rank these and I propose no route.

## 13. Not verified

- The proofs in the paper of Lubotzky, Phillips and Sarnak. I read the statements on the pages named in section 2 and built one member of the family as a guide.
- The November construction and everything that depends on it; no replay was asked.
- Whether (A), (B), the local sum and maximum, or (T) hold for the matched Wilson family.
- PLAN (2) for the Wilson law itself: row 2554 checked it; I derived the site version only, which is what U1 uses.
- Which of the two conditions fails in the U1 law; any upper bound on q_j in the U1 law.
- The sketch of CHECK:258 as written, and the arguments U2 and U3, which are outside this check. U1 does not lean on either.
- Section 12, by anyone.
- The kernel checked integer arithmetic only. The exact scripts check finite examples. Neither proves an analytic step.
- No novelty, priority or credit question was examined.

RESULT: PROVED here, by my own derivation of every step and conditional only on the cited theorem of Lubotzky, Phillips and Sarnak (statements read in the paper, proofs not checked; degree k = p + 1, not every k ≥ 3): the main statement of U1 HOLDS as stated. There are strictly positive, reflection positive, nearest-neighbour column laws with a finite spin space that grows with the period and a row transfer gap of at least λ, uniform in mesh, period and volume, and sign marks with liminf_* q_j ≥ c/(jb+1); hence the joint count in (B) has density zero for all constants, and (A) and (B) cannot both hold. The sharper form HOLDS too. FAILED: nothing; one line of the proof (CHECK:251, from the tree to the finite graph) is too short and is supplied here. OPEN: the sketch that the dependence on P is not essential (CHECK:258), and which of (A), (B) fails (CHECK:260, a guide only). U1 uses (2) and contradicts nothing in PLAN; it proves nothing about (A) alone, the margin alone, (T) or the Wilson law. The last clause of G2 is met at exact scope for the pair (A) and (B) in this comparison class and not for (A) alone; there is no kill of any Wilson statement (K1 only for the generic comparator assertion, K3 only for deriving both inequalities from generic gapped inputs); the decision stays with the lead. First unproved step: whether (A) alone fails in the U1 law, that is, a uniform lower bound on v_{s+1}/v_s at the time splits below the support scale.
