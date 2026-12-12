# Row 2210: positivity and correlation tool screen for a neutral-sector estimate (4D SU(2) Wilson)

Author: Claude (Opus 5.5) lane, committee bake-off probe. Status: in progress.

## Plan (fixed before work)

1. Read the record on each tool (FINISH rows and library notes), and the definitions of the neutral sector (row 2072, check 2076, combined skeleton section 0b).
2. Prove the centre-embedding fact with a volume statement; check its finite incidence and its witness in Lean.
3. For each tool: implication, hypotheses for 4D SU(2) Wilson, twin, verdict.
4. Short list of usable tools with the added hypothesis each needs.
5. RESULT line.

## Log

- Sources read in full or at the cited lines (lane clone at ~/ym4d-lead/clone, read-only): FINISH rows 712, 716, 812, 815, 1010, 1948, 1950, 1952, 1953, 1958, 2072, 2076, 2091, 2114, 2210, and the RESULT text of rows 688-690, 702, 737, 740, 744, 746, 857, 867, 869, 941, 947, 960, 971, 996, 997, 1011-1017, 1031, 1072, 1073, 1084, 1086, 1091, 1095, 1104, 1124, 1133, 1139, 1188, 1194, 1199, 1201, 1213, 1229, 1241, 1247, 1303, 1304, 1308, 1553, 1556, 1623, 1686, 1710, 1822, 1901, 1944, 1946, 1947, 1949, 1954, 1955, 2016, 2140, 2141, 2157; the kill-kinds paragraph (FINISH.md line 70, rule 13 (g)) and the kill list on line 74; library/gap-exit-astra62.md lines 46-265 (definitions of Phi, H, p_lm; equations (1)-(3)); library/gap-exit-check-astra62.md lines 129-176 (the spectator); library/gap-crux-skeleton-combined.md lines 1-160 (sections 0, 0a, 0b); library/gap-positivity-astra62.md lines 42-192 (scope of the association failure); library/gap-wpar-fable.md section 3.4 (what Theorem GD reads); library/gap-ineq-search-astra62.md test list (lines 22-35); library/prior/gap-o3-continuum-rg-read-opus.md lines 200-240.
- Also read (RESULT text): rows 2142-2146, 2150-2156, 2161, 2163, 2199 (the 2026-12-04/05 panel, dilution, Fisher-zero, bootstrap and twist rows), and check 2158.
- Lean (step 2): file cmte-posscreen-opus/R2210.lean, run on the Mac mini in ~/lean-replay/r2210 with `~/.elan/bin/lean -j1 -M 4000 R2210.lean` (memory free 68 percent before the run). Output verbatim:
  ```
  'faces_are_edge_loops' depends on axioms: [propext]
  'each_edge_in_two_faces' depends on axioms: [propext]
  'twelve_edges_six_faces' does not depend on any axioms
  'q5_norm' does not depend on any axioms
  'witness_reals' depends on axioms: [propext]
  'witness_frustrated' depends on axioms: [propext, Classical.choice, Quot.sound]
  exit 0
  ```
  File SHA-256 ac3b6c39f15e04f02994b51f9c25a2bdcaa1c03eb760f56ba53b3a6cf730db83. Plain `decide`, no native_decide, no sorry. What the kernel checked: (a) the six oriented faces of the 3-cube are loops of cube edges and each of the 12 edges lies in exactly two faces; (b) with integer quaternions, the face holonomies of the witness configuration of Lemma CF have real parts (times 625) equal to -175, 625, -375, 625, 625, -375, so exactly three faces have negative trace and none has zero trace. Nothing else (no measure-theoretic step) is kernel-checked.

---

# Report

Author: Claude Opus 5.5 (laptop subagent, high reasoning). Checked by no one. Same provider as the brief's author (Claude Opus 5.5 max); not an independent check of anything.

Labels. PROVED: a complete written proof here (one author, unchecked). PROVED-checked (row; checker): proof on file, checked by a different provider. PROVED-unchecked (row): on file, one author. CITED: a published or on-file statement used at its scope (file and line or row). RECALLED: from memory, not re-read; carries no weight. ARGUED: reasoning without a full proof. GUESSED: belief. OPEN.

## 1. What a neutral-sector tool must deliver

Notation from row 2072 (library/gap-exit-astra62.md lines 70-77, 160-171). Z(d) is the untwisted Wilson partition function on a 4-torus of side d. The cubic defect is Phi(d;q) = q^4 log Z(d) - log Z(qd). On a slab, p_lm is the fraction of the slab trace in the spin-(l/2, m/2) representation of the two wall rotation groups, and H is the normalized curvature of the wall response. Equation (2) there: the nonsinglet fraction 1 - p_00 is at most 2H (check 2076 item 1: HOLDS).

- (C), the charged half: the stiffness bound H <= h_0 at the exit, which bounds the nonsinglet wall fraction by 2 h_0.
- (N), the neutral half: a bound on the zero-centre-flux, wall-singlet part of the thermal sums (vacuum subtracted), or on the part of Phi it carries, at infinitely many calibrated cutoffs on tori of fixed physical size, uniformly through the order-one band.

A tool can enter in two shapes.
- Shape (i): Hyp => seed (the full Phi bound, or Theorem CUB's input). A twin for shape (i) is a model where Hyp holds and the seed fails.
- Shape (ii): Hyp and (C) => (N). A twin for shape (ii) must satisfy Hyp AND (C) and fail (N). This is stricter. A model whose charged sector is also gapless (2D O(2), 4D U(1) Coulomb) satisfies Hyp but not (C), so it rejects only shape (i).

The rule of rows 712 and 1950 applies: a proved twin rejects exactly the complete implication it violates. A tool whose hypothesis is false for Wilson SU(2) is not "rejected by a twin"; it is unavailable (K1 for the tool's input in the sense of FINISH rule 13 (g)). I keep the two apart in the verdicts.

## 2. Three small lemmas used in the screen

### Lemma CF (centre frustration of the Z_2 fibre). PROVED here; finite steps kernel-checked (R2210.lean).

Setting. A periodic 4D lattice with all sides even and at least 2. Wilson specification: density proportional to exp(beta * sum_p x(U_p)) against product Haar, x(g) = tr(g)/2, 0 <= beta < infinity. The statements hold for the finite-torus measure and for every DLR state of this specification.

Decomposition. Fix a Borel section s of the covering SU(2) -> SO(3). Put V_e = s(pi(U_e)) and z_e = U_e V_e^(-1) in {+1, -1}. Signs are central, so U_p = z_p V_p with z_p the product of the four z_e on the boundary of p. Haar measure is invariant under U -> -U, so under product Haar z is uniform and independent of pi(U). Hence, given V, the law of z is proportional to exp(sum_p J_p z_p) with J_p = beta x(V_p). This is a Z_2 gauge model whose couplings have both signs.

(a) For a 3-cube c (12 links, 6 faces) define eps_c = prod over the six faces p of c of sgn x(U_p). Each link of c lies in exactly two faces of c (kernel: each_edge_in_two_faces, faces_are_edge_loops). So prod_{p in c} z_p = 1 for every z, and eps_c = prod_{p in c} sgn x(V_p) = prod_{p in c} sgn(z_p x(V_p)) for every z and every choice of section. So eps_c is a function of the SO(3) field pi(U). (It is the Z_2 monopole number of the cube; the name is RECALLED from Mack and Petkova, and Halliday and Schwimmer; nothing here uses it.)

(b) Suppose eps_c = -1 and no face trace on c vanishes. A Z_2 gauge change z_e -> eta_e z_e maps J_p to eta_p J_p with prod_{p in c} eta_p = 1. So prod_{p in c} sgn(eta_p J_p) = -1 for every eta: at least one coupling on c stays strictly negative. Hence no gauge change and no choice of lift makes all conditional couplings nonnegative. The hypothesis of the Griffiths (GKS) and random-cluster inequalities for the conditional Z_2 model fails at such V.

(c) Witness and positive conditional probability. Put q = (-3 + 4i)/5 on two cube edges that share a vertex and a face, and 1 on the other ten edges. The six face traces x are -7/25, 1, -3/5, 1, 1, -3/5 (kernel: witness_reals, witness_frustrated); so eps_c = -1. For unit quaternions, |Re(q1 q2 q3 q4) - Re(q1' q2' q3' q4')| <= sum_i |q_i - q_i'| (telescoping, norms multiplicative). So if every link moves by less than 7/100, every face trace moves by less than 28/100 = 7/25, and no sign changes. The frustrated set F_c therefore contains a product of 12 caps of chordal radius 7/100, of Haar measure h_* >= cap(7/100)^12 > 0, where cap(r) = (phi - sin(phi) cos(phi))/pi, phi = 2 arcsin(r/2), is the normalized Haar measure of a cap on S^3. Each link lies in 6 plaquettes, so at most s = 72 plaquettes touch the 12 links of c. Given all other links, the density of the 12 links against Haar^12 lies in [e^(-2 s beta), e^(2 s beta)]. Hence

    P(F_c | all links outside c) >= delta(beta) := e^(-144 beta) h_* > 0.

(d) Volume statement. The cubes c_y with base point y in (2Z)^4 and one fixed orientation have pairwise disjoint vertex sets (y + e = y' + e' with e, e' in {0,1}^4 forces y = y' since sides are even), hence disjoint link sets; there are |Lambda|/16 of them. Conditioning on the links outside one cube at a time gives

    P(no frustrated cube in Lambda) <= (1 - delta(beta))^(|Lambda|/16).

So at every finite beta the conditional Z_2 model is frustrated with probability tending to one exponentially in the volume, and every DLR state has frustrated cubes at density at least delta(beta)/16 per site.

Scope and what it does not say. delta(beta) is tiny (h_* is of order 10^(-50); e^(-144 beta)); the lemma says nothing about the true monopole density at the calibrated couplings (physics says it is exponentially small in beta: GUESSED). It removes the hypothesis of a ferromagnetic conditional Z_2 model; it does not prove that a particular Griffiths inequality is violated. It is the centre-fibre analogue of Lemma HF of row 1188 (maximal-torus coordinates; author only) and agrees with check 1556 (vi) (no ferromagnetic copy in the Z_2 x SO(3) split).

### Lemma SP (scope of the spectator twin). PROVED here (elementary); its two inputs are on file.

Let sigma be any lattice model on the same tori, independent of the SU(2) links, and trivial under the wall rotations. Then for mu (x) sigma:
1. Z_{mu x sigma}(d) = Z_mu(d) Z_sigma(d), so Phi_{mu x sigma}(d;q) = Phi_mu(d;q) + Phi_sigma(d;q) (Phi is linear in log Z).
2. Every flat-holonomy ratio in (3) of row 2072, hence every p_lm and H, is unchanged; the ground-state fraction inside P_00 is multiplied by sigma's ground-state fraction (check 2076, item 2, PROVED there and passed).
3. Row 2072's neutral binary planes, tuned by (tanh v)^(D^2) = 1/2, give Phi_sigma(D;q) >= (q^4 - q^2) D^2 log(3/2) (check 2076 item 2, CITED).

Consequence. Let a tool assert: for mu in a class K, Hyp(mu) and Ch(mu) <= epsilon imply Phi_mu(D;q) <= delta. If (i) K and Hyp are closed under (x) sigma for the binary-plane sigma (or another sigma with large Phi_sigma), and (ii) Ch reads only SU(2)-wall data, then the tool fails at mu (x) sigma for every mu with Hyp, Ch(mu) <= epsilon and Phi_mu(D;q) > delta - (q^4 - q^2) D^2 log(3/2). This is check 2076's scope statement, made a test.

Converse remark (ARGUED, the key design rule). If instead Ch counts the odd sector of ALL the variables in which the tool's positivity holds (sigma's variables included), then Ch(mu (x) sigma) >= Ch(sigma), and the product is a counterexample only if the tool already fails on sigma alone. The 2D O(N) inequality is of this kind: it bounds even-monomial covariances by the square of the largest spin correlation of the same spins (row 1010's reading of OpenAI's O(4) paper, p. 4-5; unchecked). So the spectator separates two kinds of neutral tools: those whose charged input is wall-representation data (rejected) and those whose charged input is "odd in the positive variables" (not rejected, but then a bridge from that odd sector to the stiffness H is a new, unproved step).

### Lemma U1C (character positivity in U(1)). PROVED here (elementary).

For 4D U(1) Wilson, e^(beta cos t) = sum_n I_n(beta) e^(i n t) with I_n(beta) = sum_k (beta/2)^(2k+|n|)/(k! (k+|n|)!) > 0 for beta > 0. The Haar integral over link angles of prod_p e^(i n_p theta_p) is 1 if every link carries zero total charge and 0 otherwise. So every term of the character expansion of Z, and of the numerator of every expectation of a product of plaquette characters, is nonnegative. Term-by-term positivity therefore holds for U(1), which is gapless in its neutral (photon) sector at weak coupling (Guth 1980; Frohlich and Spencer 1982; CITED-claimed, theorem numbers not verified, see row 1822). So positivity of the character or surface expansion cannot, by itself, give a neutral bound (shape (i) twin: T1 below).

## 3. The twins and what each satisfies

| Twin | Status | Satisfies | Fails | Rejects shape |
|---|---|---|---|---|
| T1. 4D compact U(1), weak coupling | CITED-claimed (Guth 1980; Frohlich-Spencer 1982; row 1822 notes theorem numbers unverified) | RP (Osterwalder-Seiler, any compact group); chessboard; Gaussian domination of the plaquette field (ARGUED, row 1949 section 3.4 lines 278-280); Ginibre in natural variables (RECALLED; row 1199 Lemma A for rotators with phases); character positivity (Lemma U1C); Ward identities with zero bracket | neutral (photon) gap; charged flux sectors also light (GUESSED), so (C) is not established | (i) only |
| T2. 2D O(2), low temperature | CITED-claimed (Frohlich-Spencer 1981) | RP, infrared bound, Ginibre/GKS in cos variables, Simon-Lieb inequality (RECALLED) | spin and even correlations both power-law | (i) only |
| T3. 3D compact U(1) | CITED-claimed (Gopfert-Mack 1982, as the brief states) | RP, Ginibre, character positivity, Ward identities | a mass of order a power of beta (true mass exponentially small) | any tool that gives a polynomial-in-beta mass under hypotheses T3 meets |
| T4. Spectator mu (x) sigma | PROVED-checked at its scope (check 2076 item 2; Lemma SP) | every hypothesis closed under independent products: RP, chessboard, Gaussian domination in the SU(2) couplings, the Z_2 fibre structure, SU(2) Ward identities, and (C) unchanged | Phi raised by >= (q^4 - q^2) D^2 log(3/2) at H = 0 | (i) and (ii), when Ch reads only wall data |
| T5a. TWIN and row 1948's fourth twin | PROVED-checked given cited lemmas (rows 712/716 conditional on van Enter-Shlosman; 1948/1952) | SU(2), gauge and centre symmetry, positive-type one-plaquette weight (hence RP), the Z_2 fibre, matches Wilson log modes to degree d | cubic inequality at every N >= 3, q >= 256; neutral purity < 2/3 (PROVED GIVEN a sketched extension, check 1952) | (i); (ii) only if (C) holds for it, which is NOT on file |
| T5b. Two-Wilson weight, row 1953 (b) | PROVED-checked, NEW (check 1958) | RP one-plaquette weight, exact head slope y, tail, uniform distance <= 2^(-369) from Wilson, Z_2 fibre, positive one-plaquette characters (positive combination of Wilson weights: PROVED, elementary) | two Gibbs states, pressure kink, no strict seed at any a >= 3 | (i); (ii) not established |
| T6. 3D O(4) spin model, beta >= 13 (Theorem SPIN) and Theorem ANISO | PROVED-checked given the FSS infrared bound (rows 1944/1946, 1947/1950) | RP, infrared bound, the staple identities (8), (9), (11); ANISO: finite symmetry only | cubic defect >= (1/8) log(466/441) | (i) |
| T7. 4D Z_2 gauge theory, beta >= 4 (Proposition R) | PROVED-checked (rows 1947/1950) | GKS, RP, centre structure | the cubic seed at every stated size (through the flux sector) | (i) |
| T8. Periodic pull-back and centre-twisted sector | PROVED-unchecked (rows 2156, 2161 Lemma D, 2163) | every fixed finite window of loop equations, Haar identities, reflection Grams and transfer positivity | decay of the plaquette connected correlation (>= e^(-12 beta)/4 at every separation kn) | bounded-template tools, both shapes |

Finding (ARGUED from the table). For shape (ii), the only fully established twin on file is T4, the spectator. T5's neutral failure is proved, but whether T5 meets (C) is not. So a shape-(ii) tool is "rejected" only if its hypotheses are closed under spectator products and its charged input is wall data.

## 4. The screen, tool by tool

Each entry: (1) the complete implication; (2) whether its hypotheses hold for 4D SU(2) Wilson at weak coupling; (3) a twin; (4) the verdict.

### P1. Reflection positivity and chessboard estimates
1. RP gives a positive self-adjoint transfer matrix on every even torus, so thermal sums are traces of powers. The chessboard estimate bounds the probability of a translated event family by the disseminated partition function. To reach (N): bound the chessboard cost per cell of a neutral excitation (an excited wall singlet) at the calibrated cutoffs, then carry it by Theorem S/CUB.
2. RP holds (Osterwalder-Seiler 1978, CITED; the consumers ExpClusters and CUB rest on it, KERNEL rows 1679/1681/1691, 1930/1932). Chessboard holds (Frohlich-Israel-Lieb-Simon, RECALLED; lane port row 171, conditional). The per-cell neutral cost is not on file. The one attempt to pay a chessboard rarity bound in the band (rows 2143 -> 2145 -> 2155) closed: the "coherent block" event is typical, not rare (K3, failed repair).
3. T4 (RP closed under products; (C) unchanged), T5b, T6, T1.
4. Verdict: rejected as a source of (N) by T4 (shape ii) and by T5b, T6 (shape i). Usable as the carrier, with the added hypothesis (RP-N): a disseminated neutral cost per cell that reads the specific Wilson action at the calibrated couplings on fixed physical boxes. (RP-N) is seed-type (R1 at best). This is how the team's chain already uses RP: as consumer, not engine.

### P2. Gaussian domination and infrared bounds
1. Theorem GD: prod_p (y_p/y)^2 Z(y.) <= Z(y), with (GD1) exponential moments, (GD2) mean plaquette >= 1 - 2/beta, (GD3) product-form large-field tails at every coupling. An infrared bound would bound the p != 0 susceptibility by C/(beta E(p)). To reach (N): GD controls the large-field part of neutral sums; the IR bound caps the neutral susceptibility away from p = 0.
2. GD holds: PROVED-checked (row 1949, Fable; check 1954, Astra: HOLDS; even normal period >= 4, or all periods >= 2 with a modified cut). A gauge-invariant SU(2) infrared bound with a mass term: NONE on file. An infrared bound has no mass term; it bounds fluctuations from above and proves order, the opposite direction (RECALLED: Frohlich-Simon-Spencer 1976).
3. T6 (RP + IR bound, seed fails); T1 (GD holds for U(1), ARGUED in row 1949 section 3.4); T4 (GD in the SU(2) couplings is unchanged by the product); the free massless field saturates the IR bound.
4. Verdict: rejected as a mass source (T6 shape i, T4 shape ii). Usable as an auxiliary a-priori bound (large-field tails at every coupling, in either half), with the added hypothesis of a separate decay mechanism. It does not read the group (row 1949 line 517).

### P3. GKS- and Ginibre-type inequalities
1. In variables X with ferromagnetic (positive-definite) couplings: monotonicity in the couplings, and the 2D template "Cov(X-even monomials) <= C (max X-odd correlation)^2" (row 1010's reading of OpenAI's O(4) paper; checked by no one). This gives (N) from (C'), where (C') is decay of X-odd correlations: a neutral mass at least twice the charged one.
2. For SU(2) Wilson the hypothesis fails in every variable set on file:
   - fundamental and adjoint plaquette traces: Ginibre pair inequalities fail for all nonnegative inhomogeneous couplings; Griffiths signs of adjoint character moments fail (rows 1304/1308, PROVED-checked, every finite coupling);
   - character labels: a negative term at order beta^92 (NS0, rows 737/744, PROVED-checked);
   - maximal-torus coordinates: the conditional abelian model is frustrated (Lemma HF, row 1188, author only);
   - the centre Z_2 fibre: frustrated at positive density at every finite beta (Lemma CF here);
   - the O(4)-sheet auxiliary network, conditional ferromagnetic signs, amplitude association (row 1084, check 1086: no line fails);
   - the Z_2 x SO(3) splits (check 1556 (vi));
   - unrestricted Griffiths-II on homogeneous 4-tori: retired K1 (row 2140, author only, no Lean).
   Literature: Ginibre/GKS are abelian or commutative (rows 702 S2, 740, 1623; reading only).
3. T2 satisfies Ginibre and is gapless, but its X-odd input fails too, so it rejects only "Ginibre => gap" without a charged input. T7 satisfies GKS and fails the seed (shape i). T4: by Lemma SP, the template survives only if its charged input is X-odd data rather than wall data.
4. Verdict: unavailable in the natural variables (hypothesis false; K1 for the input; not a twin rejection). Usable with the added hypothesis (GKS-X): a variable set X of functions of the links in which the Wilson weight is ferromagnetic at the calibrated couplings, all neutral observables are X-even, and the X-odd correlations are bounded by the stiffness (C). No candidate X is on file. The last clause is a new bridge, not given by representation theory (check 2076).

### P4. FKG (association)
1. Associated fields give positive correlations of increasing functions. With a Newman-type inequality (RECALLED) the covariance of any two smooth functions is bounded by pair covariances of the field. This reduces (N) to the decay of plaquette-plaquette covariance.
2. Fails: fundamental and adjoint plaquette fields are not associated at every finite homogeneous coupling on tori of sides >= 5 and >= 8 (rows 1304/1308, PROVED-checked; 1213/1247 at small coupling; six-face witness, row 2140). The total positivity of the neutral slab kernel also fails (1304/1308 claim 2).
3. No twin needed.
4. Verdict: unavailable in the natural plaquette order (K1 for the input). Open, per check 1308: other variables or orders (block, flux, gauge-fixed, spin-network labels). Usable only with the added hypothesis (ASSOC-X): association of such a set X at the calibrated couplings, plus the pair-covariance decay, which is itself open.

### P5. Simon-Lieb and Lieb inequalities
1. G(0,x) <= sum over b in the boundary of B of G_B(0,b) G(b,x). If phi_B = sum_b G_B(0,b) < 1, then G decays exponentially with rate -log(phi_B)/diam B. This is a finite-box criterion.
2. No Simon-Lieb inequality for SU(2) neutral correlators is on file (NONE). The proofs known to me use GKS, random currents or random-walk representations (RECALLED), and their positivity fails here (P3, P4). On file: SAW majorants of Simon-Lieb type diverge for beta >= 99/100 (row 2016, Carbon; checks 2017/2018), and the O(4) star range is unverified (row 857).
3. Where the inequality holds, the implication is a theorem, so no twin refutes it. T2 has the inequality and phi_B >= 1 at every size, which is consistent. A correlator bound does not reach the thermal sum without a bridge from decay of a complete set of neutral observables. For mu (x) sigma that bridge fails (Lemma SP).
4. Verdict: usable with three added hypotheses: (SL-ineq), an SL inequality for a complete family of SU(2) neutral correlators; (SL-box), phi_B < 1 at order-one coupling on a box of fixed physical size, uniformly along the trajectory; and the bridge to the thermal sum. The record's Theorem S/CUB is already a finite-box criterion that needs no positivity (rows 698/699, 1930/1932). So SL helps only if phi_B is easier to bound than Phi. Nothing on file says it is.

### P6. The centre embedding into Z_2
1. U = zV. Given V, z is a Z_2 gauge model with couplings beta x(V_p). Z_2 tools (GKS, random-cluster, duality, Peierls) would then control the z-fluctuations, and an SO(3) argument would control V. Twist inequalities (Tomboulis-Yaffe, Kanazawa Theorem 1; row 690) bound Wilson loops by the twist ratio.
2. The Z_2 tools need nonnegative couplings in some gauge. Lemma CF: this fails at positive density at every finite beta, with probability tending to one exponentially in the volume. The twist inequalities hold, but they control the charged half, and they hold for U(1) and U(N) too (row 690). Neutral observables are blind to global centre twists.
3. T5a and T5b have the same Z_2 x SO(3) fibre (any SU(2) class-function weight does). T7 shows the Z_2 factor alone fails the seed (shape i).
4. Verdict: unavailable as a GKS or random-cluster route (Lemma CF; K1 for the input). It is exact bookkeeping for the charged half. As a neutral tool it needs the added hypothesis (CF-ann): an annealed control of the frustrated cubes (the Z_2 monopoles), with their density and clustering bounded at the calibrated couplings. This is open. Their smallness at weak coupling is GUESSED.

### P7. Random-surface and character-expansion positivity
1. exp(beta x(U)) = sum_j c_j(beta) chi_j(U) with c_j > 0. Z is a sum over labelled surfaces of products of c_j times Haar contractions. Termwise positivity would give a positive surface gas; Kotecky-Preiss convergence gives cluster decay. The Cao-Park-Sheffield planar-map representation is absolutely convergent at all beta (row 1710, CITED).
2. Termwise positivity fails: NS0 (rows 737/744, PROVED-checked; the sign mechanism is in Cao-Park-Sheffield, Proposition 6.27). Convergence holds only at strong coupling. On file: (SURF) at beta = 71/100 (row 2157; check 2158 HOLDS, not full KP); full KP for |beta| <= 353/500 (check 2154); Fisher-zero freedom only in the KP region (rows 2152/2154). The (VD) dilution line closed (rows 2146, 2150, 2151). The neutral twist gap of row 2163 at 71/100 lies inside the checked strong endpoint.
3. T1 by Lemma U1C: termwise positivity holds for U(1), and U(1) is gapless. T5b has positive one-plaquette characters. Any group-blind convergence claim reaching the U(1) Coulomb coupling is refuted by T1.
4. Verdict: positivity is rejected twice (NS0 for SU(2); T1 for the implication). The expansion is usable as an exact representation, with the added hypothesis (SURF-band): absolute summability of connected neutral surface weights at the calibrated couplings, with constants that use SU(2) cancellations (to pass T1). It is open past about 0.71 (ceiling about 0.7113 for the forest lever, check 2158).

### P8. Brascamp-Lieb and Helffer-Sjostrand bounds
1. If Ric + Hess S >= kappa > 0 pointwise on the product of 3-spheres, Brascamp-Lieb gives Var f <= kappa^(-1) E|grad f|^2. Helffer-Sjostrand writes covariances through (Hess S + Ric + L)^(-1), with exponential decay of its kernel (RECALLED: Helffer-Sjostrand, Naddaf-Spencer).
2. Fails pointwise above beta_W = 1/8. The sharp quotient is 1 - 8 beta_W (rows 812/815, PROVED-checked; row 2114, K1 for its input). The trace density on four faces is not log-concave (row 996 Proposition 4F; check 997, same provider). Every hypothesis uniform over plaquette coupling fields fails on large tori (Lemma SHEET, rows 996/997).
3. No twin needed. For orientation: the free photon meets Brascamp-Lieb with kappa = 0 and is gapless.
4. Verdict: rejected in the pointwise form (K1, row 2114). The multiscale form (a Hessian bound on the renormalized potential at every scale along the flow; Bauerschmidt-Bodineau, row 689 (b)) is open, and it is the crux in other variables.

### P9. Integrated log-Sobolev and Bakry-Emery criteria on invariant functions
1. (G2), the mean of Hess S(grad f, grad f) >= -theta E|Hess f|^2 - (2 - kappa) E|grad f|^2 for invariant f, uniformly in volume, gives an invariant Langevin gap kappa (row 812 (5)). A volume-uniform invariant LSI would give decay of invariant correlations (RECALLED, Stroock-Zegarlinski type; unchecked for gauge fields).
2. With the Wilson Hessian bound, (G2) on a compact beta interval is EQUIVALENT to a volume-uniform invariant Langevin gap (row 812 (8); check 815 HOLDS): R2. It is proved only for beta <= 1/5 (theta = 49/50, kappa = 1/10). Row 1229, Claim A (ARGUED, unchecked): a curvature bound uniform in volume and coupling would make the continuum limit trivial. The slice-LSI routes are open, and U(1) fails them by a factor above 59 (rows 941, 947).
3. T5a/T5b at the transition point: two Gibbs states exclude a volume-uniform invariant Poincare constant (ARGUED, by tunnelling). T3: a version giving kappa >= c beta^(-k) under hypotheses T3 meets would contradict the exponentially small mass. This needs a comparison of kappa with the transfer mass (ARGUED). For SU(2) itself the lattice-unit gap on the calibrated trajectory is expected to be exponentially small (GUESSED, asymptotic freedom). So a fixed-lattice-unit kappa cannot serve; the needed statement is per physical scale.
4. Verdict: not rejected by a twin, but R2 (equivalent to an invariant gap) and not a reduction. Usable with the added hypothesis (MLSI): a log-Sobolev constant per physical scale along the calibrated trajectory. That is the band crossing itself.

### P10. Ward identities
1. Exact identities from link reparametrizations: Schwinger-Dyson and master loop equations (Chatterjee; Jafarov; Kazakov-Zheng), and the 2D stiffness step whose gain is the bracket term (rows 1009-1011). Loop equations plus RP Gram positivity (a bootstrap) bound finite sets of neutral expectations.
2. They hold exactly at every beta. Pure SU(2) has only central link symmetries (Lemma CEN, row 1011). The response to every continuous symmetry twist is zero (Proposition TWIST-VOID, row 1947; check 1950). A circle of cut maps reaches a centre twist, giving a Ward identity for the charged sector (check 1556 (v)). The bootstrap line closed: K3 for fixed windows (row 2156), failed repair (row 2161), twist-mixture obstruction (row 2163).
3. T1 has the identities with zero bracket and a gapless photon. T8: periodic pull-backs and the centre-twisted sector satisfy every bounded template, including RP and transfer positivity (rows 2156, 2161 Lemma D, 2163; unchecked). T4: sigma carries no SU(2) bracket.
4. Verdict: bounded-template forms are rejected by T8 (both shapes). A form that does not use the bracket quantitatively is rejected by T1 (shape i). Usable with the added hypothesis (WARD-N): a sign-definite bracket contribution acting on the neutral sector, quantitative at order-one coupling on fixed physical boxes, and either a template that sees a full torus section or a twist free-energy bound (row 2161's consequence), plus the bridge to the thermal sum. Today the bracket feeds only the charged half (stiffness), and check 2076 shows the stiffness does not control the neutral half.

### Added tools
- P11. Finite-size mixing criteria (Dobrushin-Shlosman, complete analyticity, Martinelli-Olivieri). These convert a finite-box mixing condition into infinite-volume decay, like Theorem S. Their hypothesis at order-one coupling on fixed physical boxes is seed-type. Proved only at strong coupling: Shen-Zhu-Zhu below 1/12, Leake-Li transfer below 2/9 (row 971, ARGUED there). Twins: T5 (the hypothesis fails at coexistence, which is consistent). Verdict: usable only with a finite-box mixing input (R1/R2).
- P12. Diamagnetic (twisted against untwisted) domination. Neutral bond-energy covariances of a twisted cell are not dominated by the untwisted ones: -1/4 against at most 0.09 (row 1199 Remark C, author only). Verdict: unavailable for the neutral half.
- P13. Zero-free regions (Lee-Yang, Fisher zeros). Proved only in the KP region, |beta| <= 353/500 (check 2154). FZ-TORUS at beta_0 = 1 is GUESSED (row 2152). Lemma A (zero-freedom implies the cubic seed) HOLDS (check 2154), with N astronomically large. Verdict: usable with the added hypothesis (FZ-band), a zero-free lens around [0, beta_cal]. That is open, and its strength relative to the seed is not established.
- P14. Convexity and monotonicity in beta. log Z is convex in beta (trivial). The (C) and (D) survivors of row 2140 hold on 2D tori at stated scopes (author only). These hold for every twin. Verdict: auxiliary only.
- P15. Perron-Frobenius positivity of the transfer kernel. A strictly positive kernel gives a unique ground state on each finite torus (standard), but no uniform bound; U(1) has it too. Total positivity of the neutral slab kernel fails (1304/1308). Verdict: auxiliary only.

## 5. Summary table

| Tool | Hypotheses hold for 4D SU(2) Wilson at weak coupling? | Twin that rejects the implication | Verdict |
|---|---|---|---|
| P1 RP, chessboard | yes (CITED; consumers KERNEL) | T4 (ii); T5b, T6, T1 (i) | rejected as an (N) source; usable as carrier + (RP-N) |
| P2 Gaussian domination, IR bound | GD yes (PROVED-checked, 1949/1954); no massive IR bound | T6, T1 (i); T4 (ii) | rejected as a mass source; usable for a-priori tails |
| P3 GKS, Ginibre | no, in all seven variable sets on file (1304/1308, 737/744, 1188, Lemma CF, 1084/1086, 1556, 2140) | (T2, T7 shape i; T4 if the charged input is wall data) | unavailable (K1 input); usable only + (GKS-X) |
| P4 FKG | no, at every finite coupling (1304/1308) | not needed | unavailable; usable only + (ASSOC-X) |
| P5 Simon-Lieb, Lieb | no inequality on file | none (a theorem where it holds) | usable + (SL-ineq), (SL-box), bridge |
| P6 centre embedding | Z_2 positivity no (Lemma CF); twist inequalities yes but charged-only | T5, T7 (i) | unavailable for GKS/FK; usable + (CF-ann) |
| P7 surfaces, characters | termwise positivity no (NS0); convergence only to about 0.71 | T1 (Lemma U1C), T5b | positivity rejected; representation usable + (SURF-band) |
| P8 Brascamp-Lieb, Helffer-Sjostrand | no above beta_W = 1/8 (812/815; 2114 K1) | not needed | rejected (pointwise); multiscale form = crux |
| P9 integrated LSI, Bakry-Emery | equivalent to the gap (812 (8)); proved to 1/5 | T5 at transition (ARGUED); T3 against polynomial rates | R2; usable + (MLSI) |
| P10 Ward identities | yes, exactly | T8 (bounded templates); T1 (bracket-free forms) | usable + (WARD-N) |
| P11 finite-box mixing | seed-type input | consistent with T5 | usable + finite-box input (R1/R2) |
| P12 diamagnetic | no (1199 Remark C) | not needed | unavailable |
| P13 zero-free regions | only in the KP region (2152/2154) | none on file | usable + (FZ-band) |
| P14, P15 convexity, Perron-Frobenius | yes | all twins satisfy them | auxiliary only |

## 6. What the neutral lane may rely on

Tools that remain usable for a neutral-sector estimate, each with the hypothesis it still needs. None is proved at order-one coupling.

1. **RP and chessboard, as the carrier.** Needs (RP-N): a neutral cost per cell, or per box, that reads the Wilson action itself at the calibrated couplings on boxes of fixed physical size. Seed-type. Without it, T4 and T5b reject the step.
2. **Ward identities with the SU(2) bracket.** Needs (WARD-N): a sign-definite bracket term acting on neutral observables, quantitative at order-one coupling. It must also have a template that sees a full torus section or a twist free-energy bound (row 2161), and a bridge to the thermal sum. Bracket-free forms fail T1. Bounded templates fail T8.
3. **A GKS/Ginibre or FKG structure in new variables.** Needs (GKS-X) or (ASSOC-X): a variable set X in which the Wilson weight is ferromagnetic or associated at the calibrated couplings, with every neutral observable X-even. It also needs a proved bridge from X-odd decay to the stiffness H, because by Lemma SP a charged input built from wall data is rejected by T4. Seven natural variable sets already fail. Lemma CF adds the centre fibre to that list.
4. **Simon-Lieb as a finite-box criterion.** Needs (SL-ineq), (SL-box) and a completeness bridge. It helps only if its box quantity is easier to bound than Phi.
5. **Surface or character representation without positivity.** Needs (SURF-band): convergence with SU(2) cancellations up to the calibrated coupling. Checked today only to about 0.71.
6. **Zero-free regions.** Needs (FZ-band). Open beyond the KP region.
7. **Multiscale LSI or Bakry-Emery.** Needs (MLSI): a constant per physical scale along the trajectory. This is equivalent to the band crossing itself (R2).
8. **Auxiliary only:** Gaussian domination (Theorem GD, PROVED-checked) for large-field tails; convexity in beta; Perron-Frobenius uniqueness at fixed volume.

Rejected outright: pointwise Bakry-Emery, Brascamp-Lieb and Helffer-Sjostrand (K1, row 2114). FKG and GKS/Ginibre in plaquette, character, maximal-torus and centre variables (hypotheses false). Termwise character positivity (NS0; and T1 by Lemma U1C). The conditional Z_2 GKS or random-cluster route (Lemma CF). Gaussian domination or infrared bounds as a mass source (T6, T4). Monotones that read only wall data (T4, check 2076). Bounded loop-equation and RP templates (T8).

Design rule from the spectator (Lemma SP and its converse remark; ARGUED). A positivity tool for (N) escapes T4 only if its charged input counts the odd sector of every variable in which its positivity holds. Otherwise it must use a relation between neutral and charged weights that is specific to the Wilson action. This sharpens section 0b, S2 of the combined skeleton.

## 7. Not done, not checked

- Nothing here is checked by another provider. Lemma CF, Lemma SP and Lemma U1C are one-author proofs. Only the finite facts of Lemma CF are kernel-checked.
- I did not re-read the primary texts of Guth, Frohlich-Spencer, Gopfert-Mack, Ginibre, Simon, Lieb, Newman, Helffer-Sjostrand, Stroock-Zegarlinski or Osterwalder-Seiler. Statements about them are CITED-claimed or RECALLED.
- Whether (C) holds for the coexistence twins T5a and T5b is not on file, and I did not settle it. Until it is, they reject shape (i) tools only.
- Whether Gaussian domination holds for 4D U(1) is ARGUED (row 1949), not proved here.
- Rows 2140, 2156, 2161, 2163, 1188 and 1199 are one-author results used as on file.

RESULT: Screen of fifteen positivity and correlation tools for the neutral half, against eight twins. PROVED here (one author, unchecked): Lemma CF, a monopole-type frustration of the conditional Z_2 model. At every finite beta it has density at least e^(-144 beta) h_*/16 > 0, and P(no frustrated cube) <= (1 - delta)^(|Lambda|/16). So the centre embedding gives no GKS or random-cluster structure. Lean 4.36.0 checked the cube incidence and the witness, with axioms at most propext, Classical.choice and Quot.sound. Also PROVED here: Lemma SP (the spectator rejects exactly the tools whose hypotheses are closed under independent products and whose charged input is wall data) and Lemma U1C (U(1) has termwise character positivity, so positivity alone cannot give a gap). FAILED or unavailable for 4D SU(2) Wilson: pointwise Bakry-Emery, Brascamp-Lieb and Helffer-Sjostrand; FKG and GKS/Ginibre in every variable set on file; termwise character positivity; the conditional Z_2 route; Gaussian domination or infrared bounds as a mass source; wall-data monotones; bounded loop-equation templates. Usable only with an added hypothesis, none proved in the band: RP as carrier + (RP-N); SU(2) Ward identities + (WARD-N); ferromagnetic or associated new variables + (GKS-X)/(ASSOC-X) with an X-odd-to-stiffness bridge; Simon-Lieb + (SL-ineq, SL-box); surface expansion + (SURF-band); zero-free lens (FZ-band); multiscale LSI (MLSI, = R2). First unproved step: for every usable tool, its added hypothesis at the calibrated order-one coupling on boxes of fixed physical size. The most specific is whether a variable set X exists in which the Wilson weight is ferromagnetic and whose odd sector the stiffness controls.
