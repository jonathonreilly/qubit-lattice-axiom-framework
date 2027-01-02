Anthropic Claude Fable 5.2 (claude-fable-5-2), run as a subagent of the lead session; reasoning effort is the value set at launch and is not shown to the agent (the lead session reports model claude-opus-5-5, effort high); check of solution-snapshot.md SHA-256 9f9e3d424bff95461ed86d92f9bd1d8935d7c62ac2efdf4e1ebe66d51768e033 (hash re-computed here, 3530 lines); FINISH row 2460 part A; not an audit.

# Check of (29) and (38), solution-snapshot.md lines 500-824

Status of this file: written as the check goes. Verdicts are added as soon as they are reached. The last line is the RESULT line.

Labels. PROVED: the snapshot has a complete written proof at the lines given, and this agent checked each step of it. "PROVED here" or "PROVED here again": this agent also derived the step itself from the stated inputs; this file gives the key points of that derivation, not always a full write-up. CHECKED: by this agent, line by line, against the named source. ARGUED: a sketch, by the party named. GUESSED: no argument. CITED: with file and line. "L" followed by a number means a line of solution-snapshot.md unless a file is named. All checks in this file are by one agent in one run; none is independent of another.

## 0. What was read

- CHECKED (this agent): ~/ym4d-lead/check-2460/BRIEF.txt (41 lines), appendix-A-definitions.md (31 lines), checkpoint-snapshot.md (9 lines), and solution-snapshot.md L1-L824 in full. L825-L3530 were not read, except where this file says so.
- The live folder ~/ym4d-lead/two-slab-2459/ was not read.

- CHECKED (this agent): the pinned Lean source, read as data only, not built. I fetched the 30 files of lean/YM/{RG,Gauge,Lattice,Wilson} at commit c1bb5a5566b2bad9d593980d470439f815895317 from raw.githubusercontent.com into A/scratch/dl-lean/. Each file's git blob hash equals the hash in the commit's tree listing (A/scratch/tree.tsv, A/scratch/wanted.tsv). Files read in full: RG/History.lean, RG/PathActions.lean, RG/Block.lean, RG/Patch.lean, RG/Activities.lean, RG/Masks.lean, Gauge/MatrixGroup.lean, Gauge/Colors.lean, Gauge/Curvature.lean, Wilson/Law.lean, Wilson/Symmetry.lean, Lattice/Scale.lean, Lattice/Site.lean. Read in part: RG/ActivityBounds.lean L1-75, Lattice/Box.lean L1-75, Lattice/Route.lean L1-62, Lattice/Path.lean L120-185, Lattice/Subdivision.lean L14-40, Lattice/Support.lean L36-80.
- No literature is cited inside L500-L824. The citations there are to BRIEF.txt, to the appendix and to the Lean source.
- Standard theorems that L500-L824 use without a citation, with the place of use; in each case I checked that the hypotheses hold there: the orthant formula for two correlated normals (L502-L512); weak compactness of probability measures on a countable product of compact groups (L748); the Stone-Weierstrass theorem on the compact set G^E (L767); the mean ergodic theorem for the group Z^3 of coarse spatial translations, whose proof is sketched at L774; the Cauchy-Schwarz inequality for a positive semidefinite form (L701, L791). Pinsker's inequality is proved in the draft itself (L2842).
- No Lean job was run. Nothing in L500-L824 uses an exact finite computation.
- Two floating-point scripts were run as guides only, one at a time, niced, with one BLAS thread: A/scratch/num/gauss_check.py (log gauss_check.log) for section 2, and A/scratch/num/toy_rows.py (log toy_rows.log) for section 7a. They are not proof steps.
- The context of this run was compacted once, after sections 0-7 were in this file and before sections 7a, 8 and the RESULT line. After the compaction I read L303-L358 and L611-L824 of the snapshot again in full and went through the steps of 3.5-3.9 and 4.2-4.6 a second time. The result was the same. This is the same agent and the same method; it is not an independent check.

## 1. Inputs that (29) and (38) take from outside L500-L824

The lane brief says the scope uses "the setup and construction facts of lines 1-304". That is incomplete. The proofs of (29) and (38) also use L318-L335 ((18), (19)), L339-L354 (the repair lemma), L356 (the mark estimate) and one inequality at L2842 (Pinsker). The list below is the full set of outside inputs on the route that I checked (the "shorter way", L668-L680). For each input I say what was done.

| # | Input (snapshot lines) | Used where | Status in this check |
|---|---|---|---|
| I0 | A represented ("Selected") SU(2) history with schedule condition S exists (appendix L7-L30; RG/History.lean L195-L231) | all of (29)-(42) | HYPOTHESIS. The draft does not prove it and does not take it from the source (L19: "No existence proof of the history is being invoked here"). I did not check whether the pinned source proves that a `Selected` history exists: I read 30 of its 37,674 files, and only for definitions. S is an extra condition from the appendix (appendix L16); it is not a clause of `Selected` (RG/History.lean L225-L231). I did not test whether S is consistent with the `Fits` clauses of RG/History.lean L88-L109. |
| I1 | Wilson weight exp(-beta sum s(U_p)), s = 1 - Re tr/D, chord^2 = 2 s, 0 <= s <= 2 (L13-L17) | everywhere | CHECKED against Gauge/MatrixGroup.lean L116, L119, L121, L145 and Wilson/Law.lean L29, L55, L58, L74, L82-L87. |
| I2 | Schedule: odd blocks >= 3, periods multiples of four, side P d_m, band beta_{N,p,m} in [b_m/2, 2 b_m], top value beta_{N,p,N} (L19) | (29), (38) | CHECKED against Lattice/Scale.lean L21-L27, L32-L34, L60, L108 and RG/History.lean L70, L202, L209, L228. Note: the top Wilson value is beta_{N,p,N}, which lies in the band and is not required to equal b_N. The brief's sentence "at the coupling of the calendar" is looser than the source. |
| I3 | Finite physical reach R_m of the block maps; tags and noises can be sampled with separate random inputs; two coarse sets with no common coarse site are conditionally independent given the fine field (L23-L33) | L701, L737, L816 | CHECKED against RG/Block.lean L31-L67 and RG/Patch.lean L44-L47, L96-L100, L103-L109, L125-L149, L153-L173. Reads of one coarse bond stay within (J+4) L fine steps of the embedded base point. The frame and predictor use classical choice on the whole cover configuration (Patch.lean L123, L163); they are local only because of the uniqueness clauses `Branches` (Patch.lean L176-L179, required by History.lean L112). The draft says this (L29). R_m finite and R_m d_m = O(J(m+1)+1): PROVED here from History.lean L93 (stepSlow) and Scale.lean L24. |
| I4 | Each step kernel commutes with every lattice translation and signed coordinate map of the coarse lattice, and with gauge maps (L35) | L699-L701, L733-L737, L816-L818 | CHECKED against RG/History.lean L113-L119, Lattice/Path.lean L130-L131, L143-L146, L180-L184, Wilson/Symmetry.lean L90-L101. `pull 1 b` is translation by b, so the clause `symmetric` covers all translations by coarse sites, including odd ones. `gauge` holds for an arbitrary fine gauge t with the coarse field gauged by t restricted to embedded sites. So a_0 at L733 is gauge invariant under all fine gauges. |
| I5 | Given the two fine spatial slices of a site-plane cut, the two halves of the Wilson field are independent and mirror images (L189) | L701, L750 | PROVED here (each plaquette lies in one closed half; plaquettes inside a cut slice depend on cut links only). This is the standard site-reflection positivity of the Wilson action. |
| I6 | (13) and (14): exponential moment of clipped plaquette prices, uniform in P and N (L257-L301) | event E (L626), L676 | READ in full; the three steps were re-derived in outline: the global bound (15) from 0 < g <= 1 and the two-sided bounds on F; the chessboard bound (16) for functions whose fine reads lie strictly inside a cube; Jensen over grid offsets. The array bounds used were CHECKED against RG/PathActions.lean L145-L149, L160-L172, L197-L229, RG/Masks.lean L35-L42, L71-L79, RG/Activities.lean L98-L104, L114-L116, L129, L135 and RG/History.lean L72-L77. Constants were not tracked. I did not find an error. Not an independent re-proof. Added after a second reading of L255-L301: the chessboard needs the block cone to fit inside a cube of side l = l_{m-1} with a core left over. The draft takes log l >= J(m)^2 log 2 from the source (L286). CHECKED: `logCost` (RG/History.lean L106-L109) with `columns_ge` (L51) and the positivity clauses (L47-L50) gives log 2 / log l_{m-1} <= J(m)^{-2}; `adm` (L64) gives J >= 4; `deep` (L94) gives J -> infinity; `stepSlow` (L93) gives the cone O(J(m)+1). So the cone is o(l). The number of cubes per direction is P d_{m-1}, which is even (Lattice/Scale.lean L26). The maximizing-pattern proof of (16) at L293 is the standard chessboard argument and is complete. |
| I7 | (18): F is a sum of local terms with exponential weight in the diameter (L318-L325) | L645, L678 | READ. See the remark after this table: the displayed form of (18) is too weak for its two uses; the form that its proof gives is the one needed. |
| I8 | (19): |log g(U) - log g(U')| <= b^{C_1} k for k changed bonds (L327-L335) | L672-L674 | PROVED here from (18) and RG/Block.lean L48, L63-L67: one changed coarse bond changes one noise factor, whose ratio is at most exp(2 c_p beta) because 0 <= s <= 2. |
| I9 | Repair lemma: marks at threshold t^{-2}; a repair to all chords <= tau that changes only bonds within O(t) of the marks (L339-L354) | L672 only | READ line by line. The cell logic (selection is upward closed; unselected cells and their faces are unchanged; every plaquette lies in a minimal cell) was re-derived. The two geometric fills (the pole and Lipschitz extension of the rim gauge; the radial fill with a taper) were read and seem right, but I did not re-prove them. This is the only place where the topology of SU(2) enters the route to (29) and (38). |
| I10 | Mark estimate: Pr(X subset marks) <= exp(-H^{3/2} |X|) (L356) | L626, L676 | PROVED here from (13): a plaquette with chord > t^{-2} >= c tau has Phi >= c' tau^2, so the exponent gains c' alpha H^2 per plaquette against C l^4 log b. |
| I11 | 2 d_TV^2 <= D (L678, "as proved after (167)") | L678 | CHECKED: the statement is at L2842, with a correct one-line proof (reduce to a two-point space; the binary divergence has second derivative >= 4). It is Pinsker's inequality. |
| I12 | 0 < g <= 1, and g = 1 when there is no flag (L270; appendix L29) | L672 | PROVED here by the induction of L270 (pick a flag; exactly one label holds it in its inventory; (495) bounds the sum by exp(-H^{1/5})). g = 1 without flags: CHECKED, RG/Activities.lean L135-L147 (`gas_one`). |

Remark on I7 (a correction to how (18) is stated; it does not change a verdict). (18) as displayed at L319-L323 gives only u >= b^{-C_0}. L645 and L678 need exp(-u R_*) to be negligible with R_* = L^6 = b^{6 eps} and eps small. With u = b^{-C_0} that is false. Both places appeal to "the proof of (18)" and to "u^{-1} = H^{o(1)}". I checked that the proof at L325 gives this under S: u is a fixed fraction of the smaller of the path width exponent and c'/(2B+1), divided by a bounded multiple of 1 + r_c log(2/tau), and each of these is H^{o(1)}. So the needed statement is: (18) holds with u^{-1} = H^{o(1)} and prefactor b^{C_0}. ARGUED by the author at L325, CHECKED here.

## 2. The Gaussian check (L500-L524). Comparison models only.

Statement (L502-L512). For the lattice Gaussian free field on the four-torus of side n, the sign of the first spatial cosine mode on the two central slices gives d_TV >= (2/pi) arcsin(rho_n), with rho_n = 1/cosh(n omega/2) -> 1/cosh(pi).

- Precise: yes. It is a statement about a scalar free field, not about the gauge law. The draft says so (L502, L524).
- Proof: PROVED here again. The mode is odd under S because n is even. The time operator is -Laplace_t + xi^2 with xi = 2 sin(pi/n). The whole-line Green function e^{-omega|t|}/(2 sinh omega), cosh omega = 1 + xi^2/2, satisfies the difference equation with unit source (direct substitution). Periodizing gives G(0) = coth(n omega/2)/(2 sinh omega) and G(n/2) = 1/(2 sinh omega sinh(n omega/2)). The ratio is 1/cosh(n omega/2). The equal-sign probability 1/2 + arcsin(rho)/pi is the standard orthant formula. After S the sign of the second mode flips.
- Guide (floating point, not a proof step): gauss_check.log gives rho_8 = 0.1002, rho_32 = 0.0871, rho_512 = 0.08627, against 1/cosh(pi) = 0.08627.
- Verdict: HOLDS.

Statement (L514-L524). For three independent "colours" of a free vector potential, the bounded observable exp(-|X|^2) built from the curl X on the two central slices gives d_TV >= c n^{-8}.

- Proof: PROVED here again. c_0 +- c_S = n^{-3} sum_k (1 +- (-1)^{k_1}) (xi_1^2 + xi_2^2) G_xi(n/2), every term is >= 0, and the single modes k = (1,0,0) and k = (0,1,0) give c_0 - c_S >= c n^{-4} and c_0 + c_S >= c n^{-4}. The Gaussian integral is det(1 + 2 Sigma)^{-1/2} per colour, so the product moment is [(1+2v)^2 - 4 c_pair^2]^{-3/2}; its derivative in c_pair^2 is 6 [...]^{-5/2} >= 6/243 because the bracket is at most 9 for v <= 1.
- Guide: gauss_check.log gives v = 0.5 and n^8 (c_0^2 - c_S^2) = 19.2, 8.6, 7.3, 7.1 at n = 8, 16, 32, 48.
- Verdict: HOLDS. Neither statement is about the prescribed gauge law, as the draft says at L524.

## 3. The lower bound (29) and its proof (L526-L711)

### 3.1 Statement of (29) (L528-L534)

"There exist fixed eps, c, C > 0 such that, with L = floor(b_m^eps), at all sufficiently late m, uniformly in the permitted P and N >= m: d_TV(q_{P,N}, S_2 q_{P,N}) >= c exp(-C P d_m / L)."

1. Precision. The quantifiers are clear: eps, c, C fixed first; then all late m; then all permitted P and all N >= m. The measure is the two-slab law of the level-m field of the represented history on the P-cube; S is the half-period shift. The hypothesis is "represented SU(2) histories with S" (input I0). The bound is uniform in the cutoff N and in P. One can take c = 1 and C = (1/4) log(1/c_*) (see 3.9).
2. What it says about the target. At fixed m the right side decays exponentially in P. So (29) is compatible with the target. It only bounds a possible rate by kappa <= C d_m / L. The author says the same at L534. (29) is not a negative answer to anything.

Verdict on the statement: precise. Verdict on (29): HOLDS under I0, with inputs I1-I12 as qualified in section 1. The steps follow.

### 3.2 (30), the pointwise gas comparison (L538-L552), and the remark at L555

- (30) says: outside a negligible event, log g changes by a negligible amount under every change on a polynomial-size region A_0 that keeps the mark set.
- CHECKED: the reduction at L546-L552. Both g(U) and g(U') are expanded with the same mark set by step 4 (L393-L419). Collections with no component touching A_0 are equal term by term and cancel. Every other component must reach a mark, and all marks are at distance >= 3r from A_0, so the anchored form of (24) applies with r on the left. The inclusion and exclusion over touching components leaves positive factors G(M \ J_*), bounded by (22). The anchored counting bound C|A_0|[C(1+1/v)^4]^k follows from (27) by starting the tour at the anchor. The exceptional event depends on the marks only, so one event serves all changes U'.
- NOT re-proved here: the expansion and its bounds (20)-(27) (L358-L480), on which (30) rests. I read them once and found no error. I do not certify them.
- Verdict: no gap found in L546-L552; (30) HOLDS if (20)-(27) and the repair lemma hold. (30) is NOT needed for (29) or (38): L668-L680 replaces it (see 3.7).
- L555 (replace V in (17) by min(|A|,|D|)): a three-sentence sketch. ARGUED by the author. Plausible, not checked. Not used by (29) or (38).

### 3.3 (31), the kinetic form (L557-L570)

- K = c_d I + average over signed channels of P_s^* R^* R P_s. CHECKED against RG/PathActions.lean: the base term is clipped(chord) + |ell|^2/2 when kept (L205-L211), ell is the row sum of transported curvatures (L174-L177), the channel average is over `pull s 0` of the whole action (L228-L229).
- K(0) = I. CHECKED: `metric_zero` (PathActions.lean L148-L149) reads c_d delta_ij + sum_k symbol0(k,i) symbol0(k,j) = delta_ij, and symbol0 (L145-L146) is the zero-frequency symbol of the row map. Signed channels conjugate I to I. It also gives c_d <= 1.
- K >= c_d I: clear. Kernel moments H^{o(1)}: ARGUED from the row budgets (PathActions.lean L162, with sigma and C from RG/History.lean L207) and S. I accept it; I did not track the constants.
- Verdict: HOLDS (the moment bound is under S).

### 3.4 (32), (33), (34) (L572-L608)

- (32): PROVED here again. With M = d^* K d + d_0 d_0^* and M v = d^* f, applying d_0^* gives |h|^2 d_0^* v = 0 away from zero frequency, so d^* K d v = d^* f, and pairing with x gives (32). M >= c_d |h|^2 because c_d <= 1 and d^* d + d_0 d_0^* = |h|^2.
- (33): PROVED here again from the kernel bounds H^{o(1)} (1+|z|)^{-3-j} and from sum f = 0 (phi is odd in the first coordinate, so the lattice sum is exactly zero). The zero sum matters: without it dv would decay like L^2 |z|^{-4} and the error at L650 would be of order H L^2, not small.
- (34): PROVED here again. The 12,12 entry of the projection onto exact two-forms is (|h_1|^2 + |h_2|^2)/|h|^2; rescaling k = (u,w)/L and integrating w gives e^{-|u| s}/(2|u|). D(0) > D(4) > 0 holds because the integrand is positive on an open set.
- Verdict: (32), (33), (34) HOLD.

### 3.5 (36), (37) and the change of variables (L611-L666)

- Psi preserves Haar and is a bijection (L624): PROVED here again (triangular in tree depth; each multiplier depends on strictly earlier variables).
- Tree-gauge size (L628): PROVED here again. In the coordinate-order tree (time first) a non-tree link closes a loop that bounds at most 3 R_* plaquettes, so its chord is O(R_* H / sqrt b) on E.
- (36): PROVED here again to the stated order. Curvature = skew projection, with unit derivative in colour coordinates and norm <= chord: CHECKED, Gauge/Colors.lean L173, Gauge/Curvature.lean L60-L73, L76-L94.
- (37): re-derived to the stated order (not with constants). The quadratic part is beta [c_d chord^2/2 + |ell|^2/2], which is <dx, K dx>/2 up to O(b^{-1/2} poly) per affected plaquette; cubic and quartic atoms times beta are O(H^3 / sqrt b) per anchor on E; loops are O(H^2 / b). These are bounded in absolute value, which is enough because the step theta = b^{-1/8} is much larger than b^{-1/2} poly. The keep test (PathActions.lean L197-L198) reads the whole torus but is automatic beyond radius r_c log(2/tau), so it equals one on both sides.
- L650: the replacement of v_c by v costs H^{1+o(1)} L^3 / R_* -> 0. PROVED here again from (33).
- The differential equation at L660-L666: PROVED here again. From W(Psi U)/W(U) = 1 - theta Y_f + o(theta) and Y_f(Psi U) = Y_f + theta D_f + o(theta) on E, and theta Y_f^2 -> 0, one gets E[J_0 Y_f e^{i q' Y_f}] = i q' D_f E[J_0 e^{i q' Y_f}] + o(1), hence (35).
- Verdict: (36) and (37) HOLD to the accuracy that the proof needs (o(theta)). Constants and the exact polynomial degrees were not tracked; eps is chosen after them, as the draft says at L655.

### 3.6 (35) (L613-L618)

- For a general remote multiplier J_0, (35) uses (30). So it HOLDS if (20)-(27) hold (not re-proved here).
- For J_0 = 1 and for J_0 a packet translated by at least d_m lattice steps, (35) follows from 3.7 without (30). These are the only cases used for (29) and (38).

### 3.7 The shorter way (L668-L680)

Every step was checked.

- 0 <= -log g(U) <= b^C |Y|: PROVED here from I12, I8 and I9 (the repair changes O(t^4 |Y|) bonds and ends with no flag).
- Mean per site negligible: PROVED here from I10 (exp(-H^{3/2}) is smaller than every power of b).
- Packing: at least c V / R_*^4 centres, cubes separated, remote packets outside all cubes. PROVED (greedy count).
- The mark condition factors over the movable sets A_i: PROVED (no plaquette touches two of them).
- Log ratio of the true conditional law to the product reference law is at most b^C |Y| + 2 C V b^C e^{-u R_*} in modulus: PROVED here again. It needs u^{-1} = H^{o(1)} (remark on I7).
- Relative entropy to a product dominates the sum of the marginal entropies: PROVED (standard identity).
- Pigeonhole over centres, Pinsker (I11) and Cauchy-Schwarz give one centre whose mean conditional TV to the reference law is negligible: PROVED here again.
- At that centre the reference law has density proportional to 1{marks} exp(-F_i) against Haar, the map Psi acts inside A_i, keeps the marks on the starting event, and J_0 is a function of the conditioning data. So the computation of 3.5 applies with g absent: CHECKED.
- Translation back to the origin by stationarity of the level-m law: CHECKED (I4).
- Verdict: HOLDS. This route uses the repair lemma (I9) only through the count of changed bonds. It uses no property of the signs of the gas terms.

### 3.8 The packet limits (L684-L699)

- B_a is a bounded function of level-m spatial links based on slice a. CHECKED: a 12-plaquette and the spatial transport paths use only links based on that slice, so B_0 and B_{n_m/2} are functions of the two observed slabs.
- E B_0 -> e^{-D(0)/2}; E[B_0 B_{4L}] -> e^{-D(0)} sinh(D(4))/D(4); E[B_0 S B_{4L}] -> e^{-D(0)}: PROVED here again from (34), (35) and the cosine product formula. The double sphere integral of cosh(D(4) u.v) equals sinh(D(4))/D(4) > 1.
- c_{2L} = E[F_0 F_{4L}] = (1/2)(E[B_0 B_{4L}] - E[B_0 S B_{4L}]) by translation invariance, so c_{2L} >= c_* > 0 for late m, uniformly in P and N. PROVED.

### 3.9 Reflection and propagation (L701-L709)

- c_j = E[F_{-j} F_j] = || E[F_j | cut] ||^2 >= 0 and c_j = <E[F_{j-1}|cut], E[F_{j+1}|cut]> <= sqrt(c_{j-1} c_{j+1}), for L <= j-1 and j+1 <= n_m/4: PROVED here again from I3, I4, I5. The cut is the pair of fine slices at times 0 and n/2. The input cone of F_j lies in the open half because j >= L > R_m d_m and j <= n_m/4.
- Positivity spreads from 2L to the whole interval, and log c_j is convex there. For j >= 2L: log c_j >= log c_{2L} + ((j-2L)/L)(log c_{2L} - log c_L) >= ((j-L)/L) log c_* >= (j/L) log c_*. PROVED (uses c_L <= 1 and c_* < 1).
- F_0 F_{n_m/2} changes sign under the relative half shift, so d_TV >= c_{n_m/4} >= exp(-(P d_m / (4L)) log(1/c_*)). PROVED.
- Verdict: HOLDS.

Summary for section 3. (29) HOLDS under I0. First failing or unproved step: none found inside L500-L711. The proof rests on inputs that I read but did not re-prove in full: (13) (I6) and the repair lemma (I9).

## 4. Result (38), the spatial limit first (L712-L824)

### 4.1 Statement (L714-L723)

Setting (L714). Time period P from the schedule; the same N, the same top Wilson value beta_{N,p,N} and the same step parameters as the P-cube; spatial periods M_1, M_2, M_3 -> infinity through multiples of four; on these rectangular tori the Wilson weight and the same local block maps. sigma_1 is the translation by one physical unit in the first spatial coordinate (d_N fine steps, d_m level-m steps). q^M_{P,N} is the law of the two full slabs.

(38): under the SU(2) hypotheses of (29), for every sufficiently late fixed m, every allowed P and every N >= m, lim_{min M_i -> infinity} d_TV(q^M_{P,N}, (sigma_1)_2 q^M_{P,N}) = 1.

1. Precision.
   - Quantifiers: m late (the threshold does not depend on P or N, because it comes from (35), which is uniform); then P and N fixed; then the limit in M. Clear.
   - Order of limits: exactly "spatial periods first, at fixed m, P and N". Nothing is claimed about a rate in M, about uniformity in N or P, or about any other order. The sentence "a subsequent limsup_N still gives one for every such P" (L723) is a trivial consequence and is correct.
   - Which measure: the law built by the draft's own extension to rectangular tori. The brief, the appendix and the Lean source define the construction on cubes only (RG/History.lean L195-L197: `rep (N p m) : Rep G (levels.S.side m p)`; CHECKED). The draft says this at L714 ("No representation theorem on rectangular tori is presumed"). The represented density is used on the P-cube only.
   - Coupling: the history's own values, frozen while M grows. They are not re-tuned with M.
   - "compatible multiples of four" is not defined; it is harmless (any M_i that is a multiple of four gives a torus on which all levels and the reflections exist).
2. Proof: every step was checked. See 4.2-4.7.
3. Verdict: HOLDS under I0, with the inputs of section 1 as qualified there. I found no gap and no correction is needed. The distance is driven to one for every allowed P and every N >= m.

### 4.2 The seed (39), (40) and the geometry (L725-L744)

- (39): E[D_0 D_{4L}] = E[B_0 B_{4L}] + E[sigma B_0 sigma B_{4L}] - E[B_0 sigma B_{4L}] - E[sigma B_0 B_{4L}] -> 2 e^{-D(0)} (sinh D(4)/D(4) - 1) > 0. PROVED here from 3.7-3.8 and translation invariance. The displacement d_m is much larger than R_* in level-m steps because d_m is exponential in b_m. No involution property is needed, as the draft says.
- (40): E_cube[f f'] = E[D_0 D_{4L}], because the block inputs of the two packets are disjoint once 4L > 2 R_m d_m + 2 (I3). PROVED. f = a_0 - sigma_1 a_0 is a bounded measurable function of finitely many fine links and is gauge invariant under every fine gauge map (I4; RG/History.lean L117-L119). CHECKED.
- Supports: r = ceil(R_m d_N) + 3 and b_0 = ceil((1 + R_m + (L+3)/d_m) d_N) + 3 contain the support of f in time and space. f' lies outside [-r, r] because 4L d_N / d_m > 2r + 1 for late m. b_0 + 4r + 10 < n/2 holds for P >= 4 and late m because R_m -> 0 and L/d_m -> 0. PROVED (arithmetic).
- Verdict: (39) and (40) HOLD. This is the only place where the represented weak-field analysis enters (38). The author says so at L822 and that is accurate.

### 4.3 Infinite spatial limits and the inversion fact (L746-L769)

- Local weak limits eta exist, are invariant under fine translations and site-plane time reflections, and satisfy the finite Gibbs rule. PROVED (the specification is continuous and local). Density bounds on finite sets are uniform in M, so convergence extends from continuous to bounded measurable local functions. PROVED here again (approximate in L^1 of Haar on the finite set). This is needed because the block probabilities are not continuous at branch changes.
- Reflection positivity of eta for functions of one closed half: PROVED (I5 on each torus, then the limit).
- The extension step (L754-L767): PROVED here again in full. The plaquettes that contain a spatial link x_e on slice t are: spatial ones in slice t, the forward temporal one (links u_t at the two ends and X_{t+1,e}), and the backward temporal one, whose price is s(x_e y_e^{-1}) with y_e = u_{t-1}(v)^{-1} X_{t-1,e} u_{t-1}(w). So the conditional density of x is A(x,z) C_E(x,y)/N(z,y), the joint signed marginal is dx A C_E d omega(z,y), and a zero (x,z) marginal gives: for each bounded test in z, a signed y-measure whose C_E-transform vanishes for every x.
- Injectivity of the transform (L767): PROVED here again. C_E(x,y) = e^{-beta|E|} exp(beta <x,y>) with <x,y> = sum_e D^{-1} Re tr(x_e y_e^*), a real inner product on the matrix space (Gauge/MatrixGroup.lean L116). Pairing the vanishing transform with the same measure gives sum_k (beta^k/k!) |tensor moment k|^2 = 0. So all polynomial moments vanish, and Stone-Weierstrass on the compact set G^E gives omega = 0. Uses beta > 0 and that the representation is faithful (the source works with the matrix image itself, MatrixGroup.lean L27-L30, L103).
- Adding the true links by gauge averaging (L769): PROVED here again. A gauge g at a new vertex (v, t-1) fixes y and every known link and sends u_{t-1}(v) to g u_{t-1}(v) (Lattice/Path.lean L130-L131). So the marginal on (known, y, u_{t-1}) is (marginal on (known, y)) times Haar, which is zero; X_{t-1} is then a function of y and u_{t-1}. It needs: no known link at the new vertex, and the multiplier invariant under that gauge.
- Verdict: HOLDS.

### 4.4 (41): spatial averages inherit reflection positivity (L772-L782)

- The projection onto invariants under coarse spatial translations is the L^2 limit of cube averages (mean ergodic theorem for Z^3). Every invariant is a tail variable up to null sets. PROVED (standard; translate local approximants away).
- The invariant L^2 space of a proper strip does not depend on the strip. PROVED here again: if an invariant h is orthogonal to the invariants of a two-slice strip T_0, then h eta has zero marginal on T_0 (because cube averages of a function of T_0 are functions of T_0); 4.3 extends the zero marginal to every proper strip T containing T_0; so Inv_T is inside Inv_{T_0}; the reverse inclusion is trivial; any two adjacent pairs lie in a common proper strip because n >= 4. The restriction to proper strips (one temporal layer left out) is what makes the gauge step available. It is needed: invariants of the full field can see the holonomy around the time circle.
- Theta acts trivially on L^2(I). PROVED here again: h has a version on a strip in each closed half; F = h - Theta h is then a function of one closed half with Theta F = -F, and reflection positivity gives -||h - Theta h||^2 >= 0.
- (41): E_eta[h F Theta F] >= 0 for bounded h >= 0 in I and F on a closed half, by applying reflection positivity to sqrt(h) F. PROVED.
- Verdict: (41) HOLDS. No ergodicity or uniqueness of eta is used.

### 4.5 (42): strictness and the last temporal layer (L784-L807)

- P(f Theta f) is I-measurable and >= 0 by (41). If it vanished on a set of positive probability with indicator h, then E[h f Theta f] = 0 and Cauchy-Schwarz in the form (41) gives: h f eta has zero marginal on the opposite closed half [n/4, 3n/4]. PROVED.
- Full slices are adjoined from both ends until the known strip is [r, n-r]. Allowed because f does not read the inverted links (times >= r or <= -r) and h f is invariant under the gauges used. CHECKED.
- Exterior steps (L795): at step j, from t = r - j, with a_j = b_0 + 2j. Inversion on finite subsets of E(a_{j+1}) needs the spatial plaquette neighbours (in E(a_j) because a_{j+1} - 1 > a_j), u_t on V(a_{j+1}) and X_{t+1} on E(a_{j+1}); all are known from the step before. The gauge step at the new vertices V(a_{j+1}) of slice t-1 touches no known link as long as t-1 > -r. CHECKED for j = 0, ..., 2r-2. At j = 2r-1 the slice -r is already known and only y = (u_{-r}^{-1} . X_{-r}) on E(a_{2r}) is gained. CHECKED.
- SU(2) step (L801): on the connected exterior graph, y and X_{-r} determine u_{-r} up to a site gauge that stabilizes X_{-r}; such a gauge is fixed by one value that commutes with all loop holonomies at one vertex; two loops with disjoint edge sets have non-commuting holonomies almost surely (independent Haar under the product measure, and the finite marginals of eta are absolutely continuous); so the stabilizer is {1, -1}, acting simultaneously. PROVED here again.
- D, the Gibbs conditional mean of f over the finite set A of still unknown bonds, is a function of finitely many boundary links, all known, with u_{-r} entering through exterior vertices only. D is invariant under the simultaneous sign: multiply the whole layer u_{-r} by the central element, inside and outside A; every plaquette contains zero or two links of that layer with opposite orientation, so all prices are unchanged; Haar is invariant; f does not read u_{-r}. PROVED here again.
- Hence 0 = E[h f D] = E[h D^2]; the boundary marginal of h eta dominates a positive multiple of Haar (Gibbs rule on A plus its boundary; h is a tail variable); so D = 0 Haar-almost everywhere. The same set A with its touching plaquettes fits in the P-cube (b_0 + 4r + 10 < n/2, and the time period is the same), the conditional rule is the same, so E_cube[f | exterior of A] = 0, and f' is exterior. This contradicts (40). PROVED.
- Verdict: (42) HOLDS. The treatment of the last layer is correct and necessary: after the exterior steps the layer u_{-r} cannot be freed by a gauge, and it is known only up to the centre.

### 4.6 The distinguishing event (L810-L820)

- The statistic is the average over a cube of coarse translations of (B_0 - sigma_1 B_0) B_{n_m/2}. Its conditional mean given the fine field is the average of translates of f Theta a_0, because the block inputs at times 0 and n/2 are disjoint (I3) and E[B_{n_m/2} | fine] = Theta a_0 (I4; time reflection through the coarse time n_m/4, an integer because P is a multiple of four). The conditional variance is O(1/number of summands). PROVED.
- Limits: P(f Theta a_0) in the first experiment and P(f Theta(sigma a_0)) in the second. Their difference is P(f Theta f) > 0 almost surely by (42). Their sum is zero: P(F Theta H) is symmetric (Theta fixes I) and invariant under sigma_1 (a translation by d_m coarse steps, which is in the averaging group). PROVED here again by expanding (a_0 - sigma a_0) Theta (a_0 + sigma a_0).
- So the event "average > 0" has probability -> 1 in the first experiment and -> 0 in the second as the averaging cube grows. For a fixed cube the event is local, so its probabilities on the tori converge along the subsequence. Every sequence of tori has such a subsequence. So the limit of d_TV is one. PROVED.
- A small point of wording, not a gap: whether the shifted sample shows sigma_1 or its inverse on the observable is a convention. The draft says to match it (L816). Both signs work, because (39) holds for either sign of the shift (L731).
- Verdict: HOLDS.

### 4.7 The author's scope paragraph for (38) (L822)

CHECKED and accurate: after (40) the proof uses only finite-cutoff facts (the Gibbs rule with beta > 0, site reflection positivity, the centre of SU(2), the mean ergodic theorem, locality of the block maps). It gives no bound for a cube of spatial side P.

## 5. Second pass on the two inputs that carry the most weight (addendum to section 1)

After the verdicts above I went back to I6 and I9, because (29) and (38) stand on them and nobody else has checked them.

- I6, (13) at L257-L301. CHECKED step by step by this agent; constants not tracked.
  - Lower bound on F: clipped(a) >= c_l Phi(a) in both branches (a <= tau: c_d a^2/2 >= c_l a^2 because c_l < c_d/16; a > tau: equality). Rows are squares or zero. A non-zero masked atom of degree k has healthy footprint, so each slot has norm <= tau and the atom is at most (coefficient sum) tau^k; times beta <= 2b this is H^{3+o(1)}/sqrt b for cubics. Regular terms sum to at most V b^{-11/10} (allowance = hatCoupling^{11/5}, RG/History.lean L75). Signed channels permute faces.
  - Lower bound on the normalizer: all links within chord 1/b has Haar probability >= exp(-C V log b); there all chords are <= 4/b < tau, g = 1 and F = o(V).
  - Chessboard (16): the functions Y_D read fine links and block inputs strictly inside their cube, so given the fine field they are independent, and the standard reflection argument applies to the Wilson field with planes through level-m lattice sites. The count of cubes per direction, P d_{m-1}, is even. Translated grids are also made of site planes.
  - Jensen over the l^4 offsets, with each plaquette in a core for at least half of the offsets: gives (13) with coefficient b alpha/4.
  - No error found.
- I9, the repair lemma at L339-L354. CHECKED by this agent as far as the logic and the size estimates; the two constructions were followed line by line but not written out again.
  - 2-cells: any element is exp X with |X| <= pi; the column profile exp(i X/(a b')) has every plaquette equal to exp(X/(a b')) and the right boundary holonomy; a boundary gauge matches the given boundary links.
  - 3- and 4-cells: bottom face in a coordinate gauge (links O(1/t) from O(t) plaquettes of size O(1/t^2)), sides with vertical links one, top face in its own gauge; the relative gauge on the rim (a circle or a 2-sphere) has increments O(1/t), its image misses a ball of fixed radius in S^3 because its xi-neighbourhood has volume O(xi^{3-(k-2)}), and a stereographic chart plus a Lipschitz extension fills the top face. This is where SU(2) = S^3 is used (k - 2 <= 2 < 3).
  - The radial fill with a taper keeps plaquettes at O(1/t^2).
  - With K_0^2 >= C_* every repaired plaquette has chord <= tau. Changed bonds lie within 2t of a mark, so their number is O(t^4 |Y|).
  - No error found. For (29) and (38) only the count of changed bonds and "no flag after repair" are used.

## 6. What the scope establishes as a whole

### 6.1 The variant in the brief

The brief's variant (BRIEF.txt L19): "S is the translation by one fixed physical length, and the spatial periods go to infinity before the conclusion is drawn." The conclusion is limsup_N d_TV <= exp(-kappa P) on an unbounded set of P.

Readings, by order of limits (M = spatial periods, N = cutoff, P = time period):

| Reading | Order | Status from this scope |
|---|---|---|
| V1 | M -> infinity first at fixed P and N; then limsup in N; then P | REFUTED by (38), under I0: the inner limit is 1 for every allowed P and every N >= m, so no bound exp(-kappa P) can hold. |
| V2 | limsup in N first at fixed P and M; then M -> infinity | Not addressed by (38). The draft points to (168) (L723). (168) is outside this scope and was not checked here. |
| V3 | M and N to infinity together | Not addressed by (38). Same remark. |
| V4 | M finite and tied to P (for example M = P, the cube, or M bounded by a function of P) | Not addressed. (38) gives no size of M at which the distance becomes large. The author says so (L723, L822). |

Conditions attached to the refutation of V1:

- The construction on rectangular tori is the draft's own (L714): the Wilson law with the P-cube's top value, and the same local block maps with the P-cube's step parameters. The brief and the source do not define it. ARGUED by me: the proof would survive another definition as long as the parameters stay fixed (or converge) while M grows and a seed like (40) holds in one finite box.
- Coupling schedule: the represented history's own values beta_{N,p,j}, with top value beta_{N,p,N} in [b_N/2, 2 b_N] (RG/History.lean L209, L228). For the brief's literal top value b_N the result holds only if I0 is assumed with that top value. L19 of the draft says that results using only the block kernel and the top Wilson law also hold for the literal value; (29) and (38) are not of that kind, because (40) uses the represented density.
- Shift: one physical unit. The same proof works for another fixed whole number of units below about P/2 (ARGUED by me; not written in the draft).
- Group: SU(2). The centre enters at L801-L803 and the repair lemma at L339-L354.

What the refutation means. ARGUED by me, and in agreement with L723 and L822: the failure of V1 is soft. After the seed (40), the proof uses only the finite-cutoff Gibbs rule, site reflection positivity, the centre symmetry and an ergodic average. On a spatially infinite slab the total variation distance detects any shift-sensitive signal between the slabs, however small, because it can be averaged over infinitely many places. So "the full slabs with the spatial periods sent to infinity first" is not a usable weaker form of the target, and its failure says nothing about decay in P. GUESSED: a non-degeneracy like (40) holds far beyond the represented weak-field setting, so the failure of V1 does not really depend on I0.

### 6.2 The main half-period cube statement

- (38) says nothing about it. CHECKED: the proof chooses the averaging cube after P and N are fixed and gives no rate.
- (29) is a lower bound c exp(-C P d_m / L) at each late fixed m. It decays exponentially in P, so it is compatible with the target. It bounds a possible rate by C d_m / L. It is not evidence against the target.
- The Gaussian check (L500-L524) shows that the free comparison models fail the target. That is the brief's own remark (BRIEF.txt L27) made exact. It is not a statement about the gauge law.

### 6.3 Comparison with the author's scope statements

- L534 ((29) "is compatible with the target"): accurate.
- L714 (what is assumed on rectangles): accurate.
- L723 ("a phenomenon of testing on all of a spatially infinite slice"; "no estimate on the required spatial volume"; "Neither argument settles the cubes"): accurate for (38). The sentence about (168) was not checked here.
- L822 (the only weak-field input is (40); not a lower bound on a cube): accurate.
- checkpoint-snapshot.md L5 ("PROVED under represented history + S in SU(2), sufficiently late fixed m. Negative spatial-first variant (38) ..."): accurate as a conditional statement. Two qualifications. First, "PROVED" is under I0; the draft does not show that such a history exists, and I did not check whether the source does (see I0). Second, the proof needs (13) and the repair lemma; as far as the files given to me show, only the author and this check have read them. The clause "Thus cutoff-first or joint spatial-UV limit at fixed p too" refers to (168) and is not covered by this check.
- The lane brief's summary ("the distance tends to one, not zero, when space is sent to infinity") is broader than (38). (38) is the statement at fixed P and N for the draft's extension to rectangles.

### 6.4 What was not checked

- (20)-(27) (L358-L480) beyond one reading; hence (30) (L540-L552), the remark at L555, and (35) for a general remote multiplier are conditional on them. They are not needed for (29) or (38).
- (17) (L309-L314) and (28) (L491-L498): not used by (29) or (38); not checked.
- Everything after L824, including (168).
- Whether a represented SU(2) history with S exists (I0).
- Exact constants in (13), (18), (31), (36), (37). The proofs need only that finitely many fixed polynomial degrees exist before eps is chosen (L655).

## 7. Verdicts in one list

| Result | Lines | Verdict |
|---|---|---|
| Gaussian sign test | L502-L512 | HOLDS (comparison model only) |
| Gaussian curl test, n^{-8} | L514-L524 | HOLDS (comparison model only) |
| (29) | L528-L534, proof to L709 | HOLDS under I0 |
| (30) | L540-L552 | no gap in the reduction; HOLDS if (20)-(27) hold (not re-proved); not needed for (29), (38) |
| anchored (17) | L555 | ARGUED by the author, not checked, not needed |
| (31) | L559-L570 | HOLDS (K(0) = I checked against the source) |
| (32), (33), (34) | L572-L608 | HOLD |
| (35) | L613-L618 | HOLDS for J_0 = 1 and remote packets (via L668-L680); for general J_0 it needs (30) |
| (36), (37) | L628-L647 | HOLD to the accuracy used |
| shorter way | L668-L680 | HOLDS |
| reflection and propagation | L684-L709 | HOLDS |
| (38) | L716-L723, proof to L820 | HOLDS under I0; order of limits exactly: spatial periods first at fixed m, P, N |
| (39), (40) | L727-L737 | HOLD |
| inversion fact | L754-L769 | HOLDS |
| (41) | L774-L782 | HOLDS |
| (42) | L786-L807 | HOLDS |
| distinguishing event | L812-L820 | HOLDS |
| author's scope paragraph | L822 | accurate |

Correction noted (does not change a verdict): (18) must be used with u^{-1} = H^{o(1)}, which its proof at L325 gives; the displayed u >= b^{-C_0} is too weak for L645 and L678.

## 7a. Addenda to section 4 (written after section 7)

- A slightly stronger form than (38) states, PROVED by the same lines (L816-L820): for every subsequential local limit, the two infinite-volume two-slab laws (unshifted and shifted) are mutually singular, because the events "average over the cube > 0" have probability tending to one under the first and to zero under the second. So the answer is the same whether one reads the variant as "the limit of the distances" or as "the distance of the limit laws".
- The proof needs E_cube[f f'] to be non-zero only. The sign in (39) is not used after (40). CHECKED (L807).
- For N = m the level-m law is the bare Wilson law, and the draft uses the bare formula (L544, L626 last sentence, L647 last sentence). The steps then do not use the represented density. ARGUED by me from those three sentences; I did not go through the bare case separately. It is not the case that the target needs (the target takes N to infinity at fixed m).
- Guide only (floating point, a toy model, not the gauge law, not a proof step): A/scratch/num/toy_rows.py enumerates the two-dimensional Ising model on (Z/M) x (Z/4) and computes the total variation distance between the joint law of two rows at time distance 2 and its copy with the second row shifted by one site. For M = 2, 4, 8, 12 the log gives 0.0088, 0.0419, 0.0839, 0.1078 at K = 0.2; 0.0067, 0.0514, 0.1451, 0.1992 at K = 0.3; 0.0003, 0.0015, 0.0066, 0.0149 at K = 0.6. The distance grows with the spatial period at a fixed time period in every case tried. This is the direction that (38) asserts. It says nothing about the limit value, a rate, or the gauge law.

## 8. Answers to the questions of the lane brief, in short

1. Is each statement precise? Yes for (29) (section 3.1) and (38) (section 4.1). Two points of wording: "compatible multiples of four" at L714 is not defined (harmless), and the display (18) is weaker than the form that L645 and L678 use (remark after the table in section 1; the proof of (18) at L325 gives the needed form).
2. Does each proof establish its statement? Yes, as far as this check goes: I found no failing step in L500-L824. Both proofs are conditional on hypothesis I0 and use the inputs I1-I12 of section 1. Of those, I6 ((13), L257-L301) and I9 (the repair lemma, L339-L354) were read and checked for logic and sizes but not re-proved in writing; I7 was checked in the corrected form; the others were derived again or checked against the source.
3. Verdicts: section 7.
4. Is the distance in (38) really driven to one, for every allowed P and N? Yes: for every sufficiently late fixed m (the threshold does not depend on P or N), every allowed P (P >= 4 is enough for the geometric fit, L744) and every N >= m.
5. Is the order of limits exactly as stated? Yes: the spatial periods go to infinity first, at fixed m, P and N. No rate in the spatial periods, no uniformity in N. The sentence about a later limsup in N (L723) is a trivial consequence.
6. What the scope establishes as a whole: section 6. In one sentence: it refutes the variant only in the reading "spatial periods first", for the draft's own extension of the construction to rectangular tori with the P-cube's frozen parameters, and it leaves the half-period cube statement untouched.

RESULT: (29) [L528-L534, proof L538-L709]: HOLDS. (38) [L716-L723, proof L725-L820]: HOLDS. Both hold as stated and both are conditional on the draft's standing hypothesis, a represented SU(2) history with schedule condition S (its existence is not proved in the draft and was not checked here). Supporting results: the Gaussian comparison bounds (L502-L524) HOLD, for the free comparison models only; (31)-(34), (36), (37), the "shorter way" (L668-L680), reflection and propagation (L684-L709), (39)-(42), the inversion fact (L754-L769) and the distinguishing event (L812-L820) HOLD; (35) HOLDS in the two cases that (29) and (38) use (J_0 = 1 and a remote packet), and for a general remote multiplier it rests on (30), whose reduction (L546-L552) has no gap but whose inputs (20)-(27) (L358-L480) I did not re-prove; the anchored (17) at L555 is ARGUED only and is not used. First failing step: none found. First unproved step on the route to (29) and (38): the hypothesis itself; after it, two inputs outside L500-L824 that I read and checked for logic and sizes but did not re-prove in writing, (13) (L257-L301) and the SU(2) repair lemma (L339-L354). One correction, which changes no verdict: (18) is used at L645 and L678 with decay rate u^{-1} = H^{o(1)}; its proof (L325) gives that, its display (L319-L323, u >= b^{-C_0}) does not. In (38) the distance is driven to one for every sufficiently late fixed m, every allowed P and every N >= m, and the order of limits is exactly: spatial periods to infinity first, at fixed m, P and N; there is no rate in the spatial periods and no uniformity in N. What the scope establishes: it refutes one reading of the brief's variant only, namely spatial periods first, then the cutoff, then P, for the draft's own extension to rectangular tori with the P-cube's frozen top coupling beta_{N,p,N} and step parameters (the literal calendar value b_N only if the hypothesis is assumed with that top value); it does not address the cutoff-first or joint limits (the draft defers these to (168), which is outside this scope and was not checked); and it says nothing against the main half-period cube statement, because (38) gives no bound at spatial side P and (29) is a lower bound c exp(-C P d_m / L) that decays exponentially in P and so is compatible with the target. The author's scope statements at L534, L714, L723 and L822 agree with this; the sentence about (168) at L723 and in the checkpoint was not checked.
