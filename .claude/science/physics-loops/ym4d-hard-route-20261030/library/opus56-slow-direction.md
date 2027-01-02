# A repeating gain on the slow direction of the plaquette energies (row 2770, end)

*claude-opus-5-6 max, ended 30 December 2026, 19:34 UTC, after two rounds, by the author's own decision. Written by the author, with one referee of the same model; NOT CHECKED by another model; no Lean.*

# attack.md — a repeating gain on the slow direction of the plaquette energies (SU(2) Wilson, d = 4)

Session started 2026-12-30. Labels: PROVED / CITED / ARGUED / GUIDE / GUESS / FAILED.

## Log
- [0] File created. Next: read ./drafts/push/2753.md, 2753-full.md §§68–75, README.md items 120–131, 2764.md, 2766.md.
- [1] Read: BRIEF, 2753.md extract (§§46, 57, 68–76, checkpoint), README items 1–44. Not yet verified: the inputs (200), (247), (256)–(264), (343), (349), (351), §65.3 that §§68–72 rest on. Next: README items 45–131, 2764.md, 2766.md, then a line-by-line check of (365)–(383), (388).
- [2] Read §§1, 36, 47, 49, 50, 65, 66 of 2753-full (inputs of §§68–72). Re-derived by hand: (255) (Green identity on the 4-ball), (257) at order zero, (258), (263), (368), (369), (370), (376), (381), (380) from (381), (382), (383). No gap found in these so far. (365) rests on (200) in the arbitrary-torus form of §65.3 (trace Hölder over layers), still to be re-read.
- [3] Read 2667.md §2.4b (Theorem F: for β→∞ along a set of couplings of logarithmic density one, the joint law of finitely many plaquettes β(1−½Tr U_p) on tori n(β)^4, n(β) ≥ log β, or in infinite volume, tends with all moments to that of 3 free lattice photons). Re-derived Steps 1–5; no gap found so far.
- IDEA (direction N): the brief asks for a loss per doubling larger than light's on the common direction, "at one coupling or uniformly in β". The uniform version is false at every fixed starting scale by Theorem F: at fixed scales the common component IS that of 3 photons in the limit β→∞. Question: how far can the starting scale m_0(β) grow before the statement stops being refutable? (power of β? the correlation length?)
- [4] Checked by re-derivation: (388)–(390) (cross terms, propagation recursion), (374)–(378), (398), (400), (401) with r=1. Together with [2]: §§68–72 and the general-state part of §73 hold as written, given (200)/(365) and (255)–(258), whose key steps I also re-derived. Not checked: the improved r_β = β^{-1+ε} (via (132), (396), (397)).
- [5] Read the statement files of release 20261104 (YangMills/Existence.lean, StressTensor.lean, CorrelationHierarchy.lean, WilsonLattice.lean, LatticeFields.lean, CutoffTrajectory.lean). `ContinuumLimit.trace` contains: r^8 (log 1/r)^2 <θ(-r/2)θ(r/2)>_c -> 3·dim(G)/π^4 as r->0 (θ = centred trace of the Ward stress tensor, selected vacuum). For SU(2): 9/π^4.
- PLAN (direction N, negative for the uniform version):
  T1 (to prove, self-contained): for β >= β_0, all infinite-volume limits of even tori: spectral mass G_β(M)=μ((0,1/M]) of the common reading W (three spatial planes, site-averaged) >= c M^{-8} for 1<=M<=β^c. Hence no loss 2^{-8-δ} per doubling from any start m_0(β) << β^{cδ/(8+δ)}; same for the form (399).
  T2 (relative to CITED release): in the continuum the trace θ loses less than light per doubling at short distance (factor s^{-2} between r and r^s); so a uniform gain can start only at a fixed physical length.
  Remark: gains weaker than 2^{-8} per doubling are passed by three free photons.
- [6] README items 122–131, 2766 §§6–6i read. Gaussian domination there is for fixed spatial slices of a tube (2766 (30)), not an infrared bound for the 4D curvature; not usable for a bound on the slow part.
- [7] 2753 §§24, 25, 27, 28 read. (113) already covers normalized plaquette actions (so also the common scalar reading): pair covariance = 3 free photons with relative error d/β^{1/8}, for d up to β^{1/8}. (125) goes to β^{1/6-ε} but only for signed readings.
- [8] Release: `FixedFields.PhaseBound` says all phases agree at short distance up to r^{1-δ}, so the anomaly asymptotics hold in the lattice mixture too, not only in the selected vacuum. Tokens are polynomials on a fixed stencil whose jets through order d match the free label (`Source.SectionData`, `Sound.projects`). Wilson's own site-averaged plaquette energy has the right jet in degree 4, so it is an admissible section; whether the proof is generic in the section is still to be checked.
- IDEA: two-sided version of (394): if the scalar pair covariance equals the photon one up to β^{1/6-ε'} for every ε'>0, then a gain "after m_0 = β^{(1-ε)/6}, uniformly in β" (the named next step) is false on the actual field.
- [9] KEY SIMPLIFICATION (own, to be written out as Theorem 1): in the tree frame at a site, X_p = β^{1/2} Im U_p satisfies dX = r, E[(d*X)_l G] = β^{-1/2}E[D_l G] - E[r_l G] with |r| = O(R β^{-1/2}) in every L^s (R = window), and averages of X over R-squares are O(1/R) in L^2 because -log W(w,t) <= w t (-log W(1,1)) (reflection positivity: concave in w and in t, zero at 0). Hodge decomposition of the test form then gives, for ALL β >= β_0 and every limit of even tori: every moment of the X_p in a window β^{1/6}/4 equals the Gaussian (3 free photons) value up to C β^{-1/6}. No free-energy input, no exceptional couplings. Consequence: |Cov(B_p,B_q) - (3/2)Π(p,q)^2| <= C β^{-1/6}.
- [10] 2753 (131), (132), (396) give the two-sided form of (394) for the site averages up to β^{(1-ε')/6}, every ε' > 0 (only the upper bound is stated there). To be checked: (131), (132), (396).
- [11] Checked by re-derivation, no gap found: §28.1 (126)-(127); §28.2 (128)-(129) (colour cancellation: [b]x b = 0); §28.3 (130)-(131), every term, with R = β^α, α < 1/3; §28.4 (132), all four costs; (396) = PH1 plateau bound at radius s and at radius t + Cauchy–Schwarz (PH1, Lemmas 2-4 read as far as (10), rest taken from the record). §22 and §23 read, their steps followed but (92)-(97) not re-derived in full.
  Extra step needed for a TWO-SIDED version (not in 2753): the invariant part w_L of the terminal product T_L must be o(d^{-8}). It is: P_0 T_L = P_0 T_{KL} + sum of log K terms P_0 E_l, Var(P_0 T_{KL}) <= C (KL)^{-8}, ||E_l||^2 <= C l^{-2}/β <= C d^{-8} (d^6/β).
- [12] GUIDE check of the free constant (work/freephoton2.py, plain Python, L = 96): n^4 π² Π_{12,12}(n e_4) = 0.6798, 1.7612, 1.8085, 1.5296, 1.1940, 1.0925, 1.0373, 1.0210 at n = 1, 2, 3, 4, 6, 8, 12, 16. Consistent with Π ≈ 1/(π² n^4). (work/freephoton.py failed: no numpy.) Two web searches (standard): Gaussian limits are published for lattice Yang–Mills–HIGGS (arXiv 2401.10507, 2603.24555), and for the free energy at weak coupling (1602.01222); I did not find Theorem 1 below in print. That is not a claim of novelty.
- [13] Writing phase. Sections A–G below.
- [14] Sections A (Theorem 1, full proof), B, C (no uniform gain below β^{1/60}) written; Monte Carlo guide check of the constants 3/4 and 3/2: consistent. Next: D (Theorem 2, the named next step from m_0 = β^{(1-ε)/6}), E (release), F (dichotomy), G (hostile reading).
- [15] D (Theorem 4, Corollary 5), E (Theorem 6), F (Proposition 7) written. Numbering differs from the plan: plan T2 = Theorem 4, plan T3 = Theorem 6. work/check_step3.py: formula (3) and the field equation checked against finite differences on random links, 1200 cases (490 with the link on the tree path, 90 of them also on the boundary, both signs of ι): largest error 1.5e-10; the six-face sum in (5) scales like the square of the link size. Next: one fresh referee on A–D, then corrections, hostile reading, RESULT.
- [16] While the referee reads A–D, the remaining inputs of Theorem 4 re-derived. (88) for even periods: (89)–(91) (generating word, compression harmless up to the degree used), (92)–(94) (Gaussian feature map; Cauchy coefficients with |z_i|² = 2k_iβ/w), (95) for even P (Tr|B_n|^P = ±Tr B_n^P and (94) for the P strips), (96) (real part of ⟨h+g,(H+S)(h−g)⟩ = ⟨h,Hh⟩−⟨g,Hg⟩+2Re⟨g,Sh⟩; exponents check), (97), conclusion. No gap found; the odd-period argument was read only. PH1 Lemmas 2–5 now followed to the end ((11), (12), PL3); (396) follows from (12) used with radius s at one end and t at the other, and needs no parity. So every input of Theorem 4 has been re-derived by me at least once.
- [17] Corrected in F: Proposition 7 now says which form of the gain each part refutes.
- [18] The formulas of 2753 §§68–73 that were still open in [4] checked by re-derivation, no gap found: (371); (372) (four-corner phase argument: 1−|E e^{itU}| ≥ E|e^{itΔU}−1|²/32); (373); (385); (386), (387) (two-space equation for [P²,V_s], (379) with r = 1, s = M/2); the choice of constants in (384) (3/4−1/8−1/16 ≥ 1/2); (391) (regrouping X by walls); (392). So every displayed step of §§68–73 has now been re-derived by me, given their earlier inputs ((200) for arbitrary states, (247), (255)–(258), (343), (349), (351), §§36.3, 50.1, 64.2, 65.3), of which (255)–(258) were re-derived and the others read, not re-derived in full. Nothing in §§68–73 fails; what fails is the target named after them (Corollary 5).
- [19] Added Proposition 2' and Corollary 5': each SINGLE doubling costs light's factor 2^{-8}(1+o(1)) (Laplace continuity theorem), so the refutation does not need a long run of doublings.
- [20] GUIDE: work/check_free_mass.py computes G(M) for three free lattice photons a second way, from the two-photon phase space on the wall. M⁸G(M)/(c_*/8!) = 1.1208, 1.0287, 1.0074, 1.0007 at M = 1, 2, 4, 8. So c_* = 9/(2π⁴) and the limit in (14') are right.
- [21] Referee report received (used once). No error in Theorem 1, Proposition 2, Corollary 3. Repairs asked for in sections B and D applied; details in section G. Section G and the RESULT line are now final.
- [22] Final pass over C–G: scope sentences tightened, conditions named where a statement needs 2753 or the release. Files made in this session: attack.md, work/ (scripts, Monte Carlo output, for_referee.md, referee_scratch/). I changed no other file. Some files in the folder were updated by another process while I worked, not by me: drafts/push/hourly-state.md (10:32), drafts/push/README.md (10:52), _hourly/ (11:02).
- [23] Because of those updates I searched _hourly/, hourly-state.md, README items 93–110 and record/library for overlap. Found README item 110 / row 2759, which I had missed: free comparisons for averaged fields up to powers below 2/5, and for other neutral readings. By word search no statement on the common direction of the plaquette energies, and no conflict with the results here. 2667 §2.4b already has the dichotomy for fixed distances and for an unspecified window R(β). The text now says what is new and what is not. _hourly/corner268.md quotes a better rate for the mean, E B_p = 3/4+O(β^{-0.55}) (its CC248 (2), unchecked), consistent with (A1).
- **SECOND PASS (started 12:22, same day).**
- [24] Before choosing a line I searched the record for prior art on every idea I had. Found, and therefore NOT claimed below: (a) the reading in which the coupling runs at first order: README item 30 / row 2631, B(L,β) = β − (11/(3π²))log L + const + o(1) for 8 ≤ L ≤ β^α, constant for light; my plan to prove the same for the response of a box to a weak boundary field is dropped as a duplicate; (b) the common direction at ALMOST EVERY coupling: 2753 §36, (198)–(203): absolutely summable, Σ_L L⁴ sup_{|x|≥L}|cov| ≤ Cχ(β), in every translation-invariant state; so the "one place left" of (393) is empty at almost every β, by the row's own earlier section, which the brief does not mention; (c) row 2737 (carbon-gapless-worlds.md), Theorem 5 and Proposition 2: a finite scalar moment (the gain of the brief in summed form) is ONE HALF of a two-part test for the gap, the other half is that the scalar does NOT decouple at low mass, and neither half can be dropped; its World I has a photon and passes the first half; (d) the budget of the trace (row 2456, quoted in opus56-stiffness.md §7): the gap is equivalent to the trace using up its budget, a LOWER bound on the common direction; (e) NOCRIT-HF, a bounded coupling derivative of log m_L (gap-brainstorm-max.md).
- [25] Row 2753 has no theorem that a repeated gain on the common direction gives a gap (read again: §§73–76). So the question of this pass is: at which couplings can the direction be slow at all, and which estimate on it would end in the gap?
- [26] Read for this pass: 2753 §§36–38, 41, 73–76; 2737 Theorems 3, 5, Proposition 2; opus56-stiffness §§1, 4, 5, 7; row 708 (Theorem TR, Corollary TR1, (VIR_K), CRIT); 2667 §1.1 and §2.4a (Theorem E, Proposition P); opus56-free-e.md §4.5 and stopped-lines-review-a §§1.1, 1.3 (Φ(D) ≤ 1/100 for β ≤ 17/20 and every D ≥ 22). Re-derived: 2753 (200), (201), (202)–(203), no gap found. Not checked: the proofs of 2631, 2737, 708, 2456.
- [27] First result of the pass: Lemma 8.1, Theorem 8, Corollary 8.2 (at which couplings the direction can be slow), Proposition 9 (why the gain would not exclude light even if true). work/pass2/check_thin_set.py: the key inequality (21) on 20,000 random laws, smallest quotient 1.52 against the bound 0.405; at a mean-field critical point the exponent 1/3 is attained.
- [28] While rewriting the opposite question (now Statement 15) in terms of the two-point function I found the inequality of Proposition 11: the speed in β of the weight of the vacuum, and of the weight of an electric-flux sector, is at most (s/2) times the square root of the correlation of the common direction over half the box. Read forwards it is a criterion for the gap. Read backwards it is a LOWER bound for the common direction, in boxes of every size: Theorem 12, and it bounds from below where a uniform gain can begin (Corollaries 13, 14). Searched drafts, record and _hourly for it (arccos, arctan, Fisher, Hellmann, plateau, variance of the action, action excess): the speed of the levels is on file many times (rows 708, 1200, 1511), its link to the two-point function of the action is not.
- [29] Checks (GUIDE): check_angle.py, check_angle2.py: both forms of (23) on 531 and 394 random positive kernels, largest quotient 1.000000; the Hilbert–Schmidt step for P_s on 394 kernels, largest quotient 0.973; light's constant 61.7 (57.2 without the constant modes). light_slab.c: light's exact value in the small lattice boxes. slab.c, run_slab.sh, slab.out: the actual field, table in H.4.
- [30] The gap named by my own hostile reading, periodic boxes against infinite time: closed up to one alternative (H.4b). Read a long box s×ℓ×(2s)² along its short axis for the lower bound and along its long axis for the energies; if the short box has settled, the two readings agree up to ℓ^{-8}. check_infinite_time.py: the comparison (25) on 1500 random kernels, largest quotient 0.07 against 8. check_two_readings.c: both readings solved exactly in the 2D Ising model, quotient ≤ 0.87. light_long.c: light's value in the long box. Corrected on the way: light's constant in H.4 is 61.7, not 57.2, when the spatially constant modes are counted as the lattice sum does.
- [31] Referee report on section H received (the one referee of this pass). No failing step in the main line; repairs applied (list in section G). Its remark on Corollary 13 changed the reading of the result: the gain with a start below a power of β is in conflict with weak coupling, and my sentence "a uniform gain excludes the gap" is withdrawn. Main statement now: Corollary 14. After the report: alternative (A) of Theorem 16 restated with shorter boxes, using (G1) of opus56-free-e.md §4.4; check_settling.c tests that step exactly in the 2D Ising model. Monte Carlo finished, table in H.4. work/pass2/for_referee2.md is the text the referee saw. I changed no file outside attack.md, work/ and STOP.

---

# Text

Notation used throughout. SU(2) = unit quaternions; U = Re U + Im U, Re U = ½Tr U; |·| is the Euclidean norm on quaternions, so |1−U|² = 2(1−Re U). S_p = 1−Re U_p, B_p = βS_p, weight exp(−βΣ_p S_p) times normalized Haar measure, d = 4. d, d* are the lattice exterior derivative and its adjoint on real cochains of Z^4, −Δ = dd*+d*d acts on every component as the scalar lattice Laplacian, G = (−Δ)^{-1}, Π = dGd* = orthogonal projection of ℓ²(plaquettes) on the exact 2-cochains; Π(p,p) = 1/2 (the exact 2-cochains have rank 3 of 6 at every nonzero momentum, and the six planes are equivalent). "Three photons" = three independent copies of the Gaussian field with covariance Π. C = absolute constant that may change from line to line, C_k depends only on k.

**What the record already had, and what is added here.**
 - README item 6 with 2667 Theorem F: as β → ∞ the joint law of finitely many plaquettes tends to that of free photons (without a rate; along a set of couplings of density one, or for all β if the free energy has a limit). The conclusion drawn there: an inequality between local quantities with constants uniform in β is "either false or blind to the gap". 2667 §2.4b also extends this to windows of some unspecified size R(β) → ∞ and says that nothing is known about how fast R(β) may grow.
 - 2753 (113): the covariance of normalized plaquette actions is free, two-sided, up to distances below β^{1/8}; (125): up to β^{1/6-ε} for signed readings only.
 - 2754 §§47–48 and 2759 (README items 101, 110: "the doubling ratio cannot show a gap at these distances"): the same kind of comparison for other neutral readings, made of three magnetic fields; 2759 §§15.3, 23.4 and later claims free joint moments of AVERAGED fields up to every power below 2/5. Author only; I read these statements at the end of the session and did not check them. By a word search they do not treat the common direction of the plaquette energies.
 So a Gaussian comparison is not new in kind. Added here: (i) a short self-contained proof with a rate, for every β ≥ 1, every even torus and every limit state (Theorem 1); (ii) a two-sided estimate for the plaquette energies between β^{1/8} and β^{1/6-ε}, where only an upper bound was available (Theorem 4); (iii) the consequence for the question of the brief, with explicit windows in place of the unspecified R(β): the wanted gain on the common direction is not just unproved, it is false uniformly in β from any start o(β^{1/60}), from β^{(1-ε)/6} (given 2753), and for θ from any start below the physical scale (given the release) (Corollaries 3, 5, 5', Theorem 6).

 Second pass (section H): the comparison with the record is at the head of that section and in log [24], [26], [28]. Added there: a lower bound for the common direction at the scale where a box turns from cold to hot, for boxes of every size and with no large-β assumption (Theorem 12; Theorem 16 for infinite time); hence a gain that is uniform in β could begin only at the correlation length, up to a power of its logarithm (Corollary 14).

## A. Theorem 1: up to a power of β the plaquette energies ARE those of three photons, at every β

**Theorem 1. PROVED** (from the standard inputs I1–I3 below; nothing from row 2753 is used).
Let β ≥ 1, R = ⌊β^{1/6}⌋, n_0(β) = max(64R, log β, 4). Take a torus with all four periods even and ≥ n_0(β), or any limit of such tori (periods to infinity, or L³×∞ with L ≥ n_0(β)). Then

 (A1) |Cov(B_p,B_q) − (3/2)Π(p,q)²| ≤ C β^{-1/6} and |E B_p − 3/4| ≤ C β^{-1/6}

for all plaquettes p,q whose base points differ by at most β^{1/6}/8 in every coordinate. More generally, let X_p = β^{1/2} Im P_p ∈ R³, P_p the holonomy of p carried to a fixed site 0 along the comb paths of step 3. For R³-valued 2-cochains f_1,…,f_k supported on |x|_∞ ≤ R/2 and Z_f = Σ_p f_p·X_p,

 (A2) |E[Z_{f_1}…Z_{f_k}] − Σ_{pairings} Π (Πf_i,f_j)| ≤ C_k β^{-1/6} Π_i ‖f_i‖_1.

No free energy, no exceptional couplings, no choice of the limit state.

Inputs (CITED, standard).
 I1. Reflection positivity of Wilson's measure on even tori in site planes and in bond planes, and the chessboard estimate that follows from it (Osterwalder–Seiler 1978; Fröhlich–Israel–Lieb–Simon 1978, Thm 4.1; Seiler, LNP 159; Biskup, arXiv math-ph/0610025, Thm 5.8, any even number of blocks). The chessboard estimate is used once, for one plaquette; reflection positivity again in step 2 and section B. (A second source for (1) below is 2753 (88) with w = t = 1.)
 I2. |∂^j G(x)| ≤ C_j (1+|x|)^{-2-j} for lattice differences of order j (Lawler–Limic, Random Walk, §4.3).
 I3. The ordered product of the six suitably conjugated face holonomies of a 3-cube is 1 (non-abelian Bianchi identity).

If R < 4, that is β < 4096, then β is bounded and (A1), (A2) hold with a large constant by (1). Let R ≥ 4.

**Step 1 (moments of one plaquette).** Claim: E e^{B_p/2} ≤ C. Hence for every s

 (1) ‖B_p‖_s ≤ C_s, ‖1−U_p‖_s ≤ C_s β^{-1/2}, ‖X_p‖_s ≤ C_s.

Let p lie in the plane (1,2). Chessboard with site planes in the axes 1, 2 and bond planes in the axes 3, 4 gives E e^{B_p/2} ≤ (Z'/Z)^{1/V}, V = number of sites, Z the partition function, Z' the one in which the coefficient of the (1,2)-plaquettes is β/2.
 Upper bound of Z'. Drop every plaquette except those in the planes (1,ν), ν = 2,3,4, with base coordinate x_1 ∈ {0,…,n_1−2}. Integrate the links U_ν(y), ν ≠ 1, in the order y_1 = n_1−1, n_1−2, …, 1. When U_ν(y) is integrated it occurs in one remaining plaquette only, the one with base y−e_1, and by invariance of Haar measure the integral is z(b) = ∫e^{−b(1−Re U)}dU ≤ C b^{-3/2}, b the coefficient. So log Z' ≤ V(1−1/n_1)(−(9/2)log β + C).
 Lower bound of Z. The links U_1(x) with x_1 ≤ n_1−2 form disjoint paths, so they can be gauged to 1. Restrict each of the other 3V+V/n_1 links to |U−1| ≤ β^{-1/2}, a set of Haar measure ≥ cβ^{-3/2}. There |1−U_p| ≤ 4β^{-1/2}, βS_p ≤ 8. So log Z ≥ −(9/2)V log β − (3/2)(V/n_1)log β − CV.
 Together log(Z'/Z)/V ≤ C + 6(log β)/n_1 ≤ C. For a p in another plane take one of its own axes as axis 1. Since |Im U|² = (1−Re U)(1+Re U), |X_p|² = B_p(2−S_p) ≤ 2B_p. ∎

**Step 2 (rectangles).** Claim: for the boundary C of a w×t rectangle in a coordinate plane, 1 ≤ w,t ≤ n/4 (n the least period),

 (2) E|1−U_C|² ≤ C wt/β.

Fix the plane and let a(w,t) = E Re U_C; by translation invariance it depends on w,t only (w along one fixed axis of the plane, t along the other; if the periods differ a also depends on the plane, but the argument stays in one plane). Let a rectangle of height t_1+t_2 be cut by a site plane, t_1 above and t_2 below. Then U_C = V·(θV')^{-1}, V the holonomy of the path up, across, down on the upper side and θV' the reflected path of height t_2; Re(V(θV')^{-1}) = Σ_{i=0}^3 V_i θV'_i in quaternion components. Reflection positivity and Cauchy–Schwarz give a(w,t_1+t_2)² ≤ a(w,2t_1)a(w,2t_2). With a bond plane (crossing links gauged to 1; they are a disjoint set of links) the same argument gives a(w,t_1+t_2+1)² ≤ a(w,2t_1+1)a(w,2t_2+1). Taking t_2 = t_1+1 in both,

 a(w,m)² ≤ a(w,m−1)a(w,m+1), m ≥ 1, a(w,0) = 1, and likewise in w.

By (1) a(1,1) ≥ 1−C/β, which is positive when β is large (bounded β: (2) is trivial). Hence, first in w at height 1, a(w+1,1)/a(w,1) ≥ a(w,1)/a(w−1,1) ≥ … ≥ a(1,1), all terms staying positive, so a(w,1) ≥ a(1,1)^w; then in t, a(w,t) ≥ a(w,1)^t ≥ a(1,1)^{wt} ≥ 1−Cwt/β. Since |1−U|² = 2(1−Re U), (2) follows. ∎
(Remark: this step also excludes a random constant background field, which moments of single plaquettes do not see.)

**Step 3 (frame, field equation, Bianchi).** Work in Q = {|x|_∞ ≤ 8R} around a site 0, embedded in the torus. τ_x = comb path from 0 to x: first along axis 1, then 2, 3, 4. T = the tree of all these paths, g_x = U(τ_x). For p with base point x put P_p = g_x U_p g_x^{-1}, X_p = β^{1/2} Im P_p.
 *Closed paths.* For a link (x,x+e_μ) in Q the closed path τ_x·(x,x+e_μ)·τ_{x+e_μ}^{-1} bounds at most three strips of width one, with |x_ν|, ν > μ, plaquettes. Its holonomy h satisfies |1−h| ≤ Σ|1−U_p| over these ≤ 24R plaquettes. A closed path from 0 made of comb paths and at most m further links is a product of at most m such loops. So by (1), for bounded m, ‖1−h‖_s ≤ C_s R β^{-1/2}.
 *Derivations.* Give every link e of Q the orientation ℓ = (y→y') for which τ_y does not contain e (for e ∈ T, y is the end nearer to 0; for e ∉ T choose). Let D_ℓ^a, a = 1,2,3, be the vector field that moves U_ℓ to g_y^{-1}e^{s e_a}g_y U_ℓ and no other link. Since g_y does not contain U_ℓ this is a left translation by an element independent of U_ℓ, so ∫ D_ℓ^a F dU = 0 for all smooth F.
 *Action on P_p.* If ℓ ∈ τ_x then g_x → e^{s e_a}g_x. If ∂p passes ℓ in the direction y→y' (incidence ι(ℓ,p) = +1) or backwards (ι = −1), U_p contains the varied factor once. The product rule gives

 (3) D_ℓ^a P_p = 1[ℓ∈τ_x] (e_a P_p − P_p e_a) + ι(ℓ,p) (h e_a h^{-1}) P_p,

 h = h_{ℓ,p} the holonomy of the closed path τ_x, then along ∂p to y, then back along τ_y. (For ι = −1: U_ℓ^{-1} → U_ℓ^{-1}g_y^{-1}e^{−s e_a}g_y, and the path along ∂p ends with ℓ backwards at y.)
 *Field equation.* The commutator in (3) has real part 0 and Re(uv) = −u·v for imaginary u, v. So D_ℓ^a S_p = ι(ℓ,p)(h e_a h^{-1})·Im P_p and

 βD_ℓ^a S = β^{1/2}[(d*X)_ℓ^a + r_ℓ^a], (d*X)_ℓ = Σ_p ι(ℓ,p)X_p, r_ℓ^a = Σ_{p∋ℓ} ι(ℓ,p)(h e_a h^{-1} − e_a)·X_p.

 Integration by parts, E[D_ℓ^a F] = βE[F D_ℓ^a S], gives for every polynomial F in the X's

 (4) E[(d*X)_ℓ^a F] = β^{-1/2}E[D_ℓ^a F] − E[r_ℓ^a F], ‖r_ℓ‖_s ≤ C_s R β^{-1/2}.

 *Bianchi.* Carry I3 for a 3-cube c to 0 along the comb paths: the ordered product of six factors k_i P_{p_i}^{±1} k_i^{-1} is 1, k_i holonomies of closed paths as above. For unit quaternions |Π(1+δ_i) − 1 − Σδ_i| ≤ Σ_{i<j}|δ_i||δ_j|. Taking imaginary parts and multiplying by β^{1/2},

 (5) (dX)_c = r_c, |r_c| ≤ Σ_i 2|1−k_i||X_{p_i}| + β^{1/2}Σ_{i<j}|1−U_{p_i}||1−U_{p_j}|, ‖r_c‖_s ≤ C_s R β^{-1/2}.

 *Derivative of X.* From (3), with ρ^{ab} = (Im[(h e_a h^{-1})P_p])_b − δ_{ab}, |ρ| ≤ 2|1−h|+|1−P_p|,

 (6) β^{-1/2}D_ℓ^a X_p^b = ι(ℓ,p)(δ_{ab} + ρ_{ℓ,p}^{ab}) + 1[ℓ∈τ_x]·2β^{-1/2}(e_a×X_p)_b, ‖ρ‖_s ≤ C_s R β^{-1/2}. ∎

**Step 4 (sums over rectangles).** Claim: for a rectangle D ⊂ Q of w×t plaquettes in a coordinate plane, w,t ≤ 8R,

 (7) ‖Σ_{p∈D} X_p‖_2 ≤ C(R + R^4β^{-1/2}).

Let z be the lowest corner of D. U_{∂D} is an ordered product over p ∈ D of U(π_p)U_pU(π_p)^{-1}, π_p an L-shaped path in D from z to the base point of p. Carried to 0, H = g_zU_{∂D}g_z^{-1} = Π_p k_pP_pk_p^{-1}, k_p the holonomy of τ_z·π_p·τ_{x_p}^{-1}. This is a product of at most 16R of the loops of step 3, so ‖1−k_p‖_4 ≤ C R²β^{-1/2}. By the product estimate above, |Im H − ΣIm P_p| ≤ Σ_p 2|1−k_p||1−P_p| + Σ_{p≠p'}|1−P_p||1−P_{p'}|, with L² norm ≤ C R²·R²β^{-1} + C R^4β^{-1}. By (2), ‖β^{1/2}Im H‖_2 ≤ β^{1/2}‖1−U_{∂D}‖_2 ≤ C R. ∎

**Step 5 (test functions).** Let f be a real 2-cochain with support in |x|_∞ ≤ R/2 and let ψ be a cutoff, ψ = 1 on |x|_∞ ≤ R, ψ = 0 for |x|_∞ ≥ 2R, |∂^jψ| ≤ C_jR^{-j}. Put u = ψ·(Gf) (componentwise), α = d*u (on links), γ = du (on cubes), κ = −Δu − f. Then

 (8) f = dα + d*γ − κ,
 (9) ‖α‖_1 + ‖γ‖_1 ≤ C R‖f‖_1, ‖α‖_∞ ≤ C‖f‖_1,
 (10) κ is supported on R−1 ≤ |x|_∞ ≤ 2R+1 and |∂^jκ| ≤ C_jR^{-4-j}‖f‖_1,
 (11) (dα,f') = (Πf,f') for f' supported in |x|_∞ ≤ R/2.

(8) is −Δ = dd*+d*d. For (9): differences of ψ·Gf are at most CΣ_y(1+|x−y|)^{-3}|f(y)| by I2, because |x−y|_∞ ≤ 4R where ∂ψ ≠ 0. (10): κ = [−Δ,ψ]Gf since ψ = 1 near supp f, and its support has distance ≥ R/4 from supp f, where |∂^jGf| ≤ C_jR^{-2-j}‖f‖_1; each term of the commutator carries at least one difference of ψ and in total two differences. (11): on the support of d*f' we have u = Gf in the neighbourhood that d* uses, so (dα,f') = (d*Gf,d*f') = (dd*Gf,f') = (Πf,f').
 *The cutoff term is small.* For each component (μ,ν) and each plane in the directions μ, ν sum by parts in both directions: Σκ_{μν}X_{μν} = Σ_{i,j}(∂_μ∂_νκ_{μν})(i,j)·Σ_{p∈D_{ij}}X_p with D_{ij} rectangles as in step 4. There are ≤ C R^4 terms, so by (10) with j = 2 and (7)

 (12) ‖Z_κ‖_2 ≤ C R^4·R^{-6}‖f‖_1·(R+R^4β^{-1/2}) = C‖f‖_1 (R^{-1} + R²β^{-1/2}).

**Step 6 (recursion).** Let F = Z_{f_2}…Z_{f_k}; by (1), ‖F‖_2 ≤ C_kΠ_{i≥2}‖f_i‖_1. By (8), Z_{f_1} = Σ_ℓ α_ℓ·(d*X)_ℓ + Σ_c γ_c·(dX)_c − Z_κ. Insert (4), (5), (6):

 E[Z_{f_1}F] = Σ_{i≥2}(dα,f_i)·E[Π_{j≠1,i}Z_{f_j}] + error,

because the leading term of (6) gives Σ_{ℓ,a}α_ℓ^aΣ_pι(ℓ,p)f_{i,p}^a = (dα,f_i) = (Πf_1,f_i). The error is at most the sum of
 (i) (‖α‖_1+‖γ‖_1)·max‖r‖_2·‖F‖_2 ≤ C_k R·Rβ^{-1/2} Π‖f_i‖_1;
 (ii) from ρ: ‖α‖_∞Σ_{p}Σ_{ℓ∈∂p}|f_{i,p}|·C_kRβ^{-1/2}·Π_{j≠1,i}‖f_j‖_1 ≤ C_kRβ^{-1/2}Π‖f_i‖_1;
 (iii) from the tree term: ‖α‖_∞Σ_p|f_{i,p}|·|τ_{x_p}|·2β^{-1/2}·C_k·… ≤ C_kRβ^{-1/2}Π‖f_i‖_1;
 (iv) ‖Z_κ‖_2‖F‖_2 ≤ C_k(R^{-1}+R²β^{-1/2})Π‖f_i‖_1.
With R = ⌊β^{1/6}⌋ everything is ≤ C_kβ^{-1/6}Π‖f_i‖_1. Since |(Πf,f')| ≤ ‖f‖_1‖f'‖_1, induction on k (k = 0: 1; k = 1: F = 1) proves (A2). ∎

**Step 7 (energies).** B_p = ½|X_p|² + B_p²/(2β), from |X_p|² = B_p(2−S_p). Put 0 at the base point of p. By (A2) with four factors δ_pe_a, δ_pe_a, δ_qe_b, δ_qe_b, Cov(|X_p|²,|X_q|²) = Σ_{a,b}2δ_{ab}Π(p,q)² + O(β^{-1/6}) = 6Π(p,q)² + O(β^{-1/6}), and the correction B²/(2β) costs O(1/β) by (1). So Cov(B_p,B_q) = (3/2)Π(p,q)²+O(β^{-1/6}); E B_p = (3/2)Π(p,p)+O(β^{-1/6}) = 3/4+O(β^{-1/6}). All bounds are uniform in the torus and pass to limits. ∎

**GUIDE (Monte Carlo, not used in any proof).** work/mc_check.c, heat bath, 8^4, 40000 sweeps per coupling, output in work/mc_check.out. "cov t" is Σ over the three spatial planes of Cov(B_a(0),B_a(t e_4)); "free" is (3/2)ΣΠ² computed on the same 8^4 lattice.

| β | E B (free 0.75) | Var B (free 0.37482) | cov t=1 (free 0.02128) | cov t=2 (free 0.00055) |
|---|---|---|---|---|
| 4 | 0.80126 | 0.40323(11) | 0.02725(29) | 0.00060(26) |
| 8 | 0.77151 | 0.38626(12) | 0.02387(26) | 0.00065(23) |
| 16 | 0.76000 | 0.38007(7) | 0.02245(17) | 0.00064(17) |
| 32 | 0.75485 | 0.37744(8) | 0.02208(18) | 0.00059(19) |
| 64 | 0.75232 | 0.37611(8) | 0.02150(18) | 0.00046(18) |

The constants 3/4 and 3/2 of (A1) are the right ones; the deviations of E B and Var B fall like 1/β, so the true error is much smaller than the proved β^{-1/6}. At t ≥ 2 the statistics do not resolve anything.

## B. What Theorem 1 says about the spectrum of the common reading

Reading: W = B_12+B_13+B_23 at one site of the time-zero wall (time = axis 4). Let ω be a limit state as in Theorem 1 with infinite time extent (infinite volume, or L³×∞ with L ≥ n_0(β)). Reflection in the wall fixes W, and reflection positivity in site and bond planes gives a positive transfer contraction, so for integers t ≥ 0

 (13) C(t) = ω(W_0W_t) − ω(W)² = v + ∫_{(0,∞]} e^{-tE} μ(dE), v ≥ 0, μ ≥ 0.

v is the invariant plateau (zero if the state is ergodic; it is kept apart on purpose). Put G(M) = μ((0,1/M]): the mass of the reading at energies below 1/M.

**Free values.** Π_{ab}(x) = (I∧I)_{ab}/(π²|x|⁴)+O(|x|^{-5}), I = 1−2x̂x̂ᵗ, from G(x) = 1/(4π²|x|²)+ρ(x), ρ = O(|x|^{-4}) (Lawler–Limic §4.3): by I2 the fourth differences of ρ are O(|x|^{-6}), so by interpolation (step |x|^{1/2}) its second differences are O(|x|^{-5}); see also 2753 (116). For x = t e_4 and spatial planes a, b this is δ_{ab}/(π²t⁴). So for three photons C(t) = c_*t^{-8}(1+O(1/t)), c_* = 9/(2π⁴). At a general point the sum over spatial a,b of (3/2)Π_{ab}² is (3/2)(1+2cos²2θ)/(π⁴|x|⁸), θ the angle with the time axis: positive and of order |x|^{-8} everywhere.

**Proposition 2. PROVED** (from Theorem 1). Let T = β^{1/60}. There are absolute β_0, M_0, 0 < c_1 < C_1 with, for β ≥ β_0 and all states above,

 (14) c_1M^{-8} ≤ G(M) ≤ C_1M^{-8} for M_0 ≤ M ≤ T/80, and G(M) ≤ C_1M^{-8} for 1 ≤ M ≤ T.

Proof. By (A1), summed over nine pairs of planes, C(t) = c_*t^{-8}(1+O(1/t)+O(t⁸β^{-1/6})), and t⁸β^{-1/6} ≤ β^{-1/30} for t ≤ T. All terms in (13) are ≥ 0 and C is nonincreasing, so v ≤ C(T). Upper bound: G(M) ≤ e∫e^{-ME}dμ ≤ eC(M) (integer M; else round). Lower bound, with K = 40 and Φ = C−v:
 Φ(KM) ≤ G(M) + e^{-(K-1)}Φ(M) ⟹ G(M) ≥ C(KM) − C(T) − e^{-39}C(M).
In units of c_*M^{-8} the three terms are 40^{-8}(1−o(1)) = 1.5·10^{-13}, at most (M/T)⁸(1+o(1)) ≤ 80^{-8}(1+o(1)) = 40^{-8}/256, and e^{-39} = 1.2·10^{-17}. So G(M) ≥ ½·40^{-8}c_*M^{-8} for M ≥ M_0, β ≥ β_0. ∎

**Proposition 2' (every single doubling). PROVED** (from Theorem 1). For every η > 0 there are β_0, M_0, κ > 0 such that for β ≥ β_0, all states above and all M_0 ≤ M ≤ κT

 (14') |M⁸G(M) − c_*/8!| ≤ η, hence |2⁸G(2M)/G(M) − 1| ≤ C η.

So in this range each doubling costs the common reading exactly light's factor 2^{-8}, up to a factor that tends to 1.

Proof. If not, there are β_i → ∞, states ω_i and M_i → ∞ with M_i/T_i → 0 violating the first inequality. Let ν_i be M_i⁸ times the image of μ_i on (0,∞) under E ↦ M_iE. For s > 0 its Laplace transform is M_i⁸Φ_i(sM_i) (for sM_i integer; in general it lies between the values at the two neighbouring integers). It tends to c_*s^{-8}, because C_i(t) = c_*t^{-8}(1+O(1/t)+O(β_i^{-1/30})) for t ≤ T_i and M_i⁸v_i ≤ M_i⁸C_i(T_i) → 0. c_*s^{-8} is the transform of c_*u⁷du/7!. By the continuity theorem for Laplace transforms of measures on [0,∞) (Feller II, XIII.1, Thm 2a) ν_i((0,1]) → c_*∫_0^1u⁷du/7! = c_*/8!, the limit having no atom at 0 or 1. But ν_i((0,1]) = M_i⁸G_i(M_i). Contradiction. The second inequality uses (14') at M and 2M. ∎

**The same in the form (399) of 2753 (energy-weighted, per spatial momentum).** Let μ(dE,dp) be the joint spectral measure of W on energy and spatial momentum, = μ_p(dE)dp (2753 (398); only the notation is used). Take g ≥ 0 smooth on R³, supported in the unit ball, ∫g² = 1, and A_M = M^{-3/2}Σ_y g(y/M)W_y on the wall. With M³-many sites, (A1) gives for s in a fixed compact set of [1,∞) and M_0(s) ≤ M, sM ≤ T

 C_{A_M}(sM) = M^{-5}[J(s)+O(1/M)+O(M⁸β^{-1/6})], J(s) = ∫∫g(u)g(w)(3/2)(1+2cos²2θ)π^{-4}(s²+|u−w|²)^{-4} du dw ≍ s^{-8}.

The argument for (14), with a larger constant K, gives for M_0 ≤ M ≤ c_2T

 (15) ∫|ĝ_M(p)|² ∫_{0<E≤1/M} E μ_p(dE) dp ≥ c_3M^{-6}, ĝ_M the transform of M^{-3/2}g(·/M), ∫|ĝ_M|²dp = 1+O(1/M),

because (i) μ_{A_M}((0,1/M]) ≥ C_{A_M}(KM) − C_{A_M}(T) − e^{-(K-1)}C_{A_M}(M) ≥ 2cM^{-5} for a fixed large K and M ≤ c_2T, using C_{A_M}(sM) ≤ CM^{-5}[s^{-8}+M⁸β^{-1/6}] for all 1 ≤ s ≤ T/M to bound the plateau; (ii) μ_{A_M}((0,1/(K'M)]) ≤ eC_{A_M}(K'M) ≤ CK'^{-8}M^{-5}+o(M^{-5}) ≤ cM^{-5} for a fixed large K'; and E ≥ 1/(K'M) on the difference (1/(K'M),1/M], whose mass is therefore ≥ cM^{-5}. Conversely for 1 ≤ m ≤ M ≤ c_2T

 (16) ∫|ĝ_M(p)|² ∫_{0<E≤1/m} E μ_p(dE) dp ≤ (e/m)C_{A_M}(m) ≤ C m^{-1}[Σ_z (m²+|z|²)^{-4} + M³β^{-1/6}] ≤ C m^{-6}.

**PROVED** as stated. Light therefore loses 2^{-8} per doubling in G and 2^{-6} in the form (399), and up to T the actual field has the same powers.

## C. No uniform gain on this direction below a power of β

**Corollary 3. PROVED** (from Theorem 1). Fix δ > 0, K_0 ≥ 1. Suppose that for couplings β_i → ∞ there are states ω_i as in section B and starting scales m_i ≥ 1 such that one of the following holds for all j ≥ 0:
 (g0) Φ_i(2^jm_i) ≤ K_0 2^{-(8+δ)j}Φ_i(m_i), Φ = C−v the time correlation without its plateau (integer scales);
 (g1) G_i(2^jm_i) ≤ K_0 2^{-(8+δ)j}G_i(m_i);
 (g2) for almost every p, ∫_{0<E≤1/(2^jm_i)}Eμ_p(dE) ≤ K_0 2^{-(6+δ)j}∫_{0<E≤1/m_i}Eμ_p(dE).
Then m_i ≥ c β_i^{1/60} with c = c(δ,K_0) > 0.
At one coupling: if (g0), (g1) or (g2) starts at m ≤ β^{1/120} and β ≥ β_0, then δ ≤ C(1+log K_0)/log β.

Proof. If m_i > T_i/160 there is nothing to prove. Else choose j with M = 2^jm_i ∈ (T_i/160,T_i/80]. By (14), c_1M^{-8} ≤ K_0(m_i/M)^{8+δ}C_1m_i^{-8}, i.e. (M/m_i)^δ ≤ K_0C_1/c_1. So m_i ≥ (T_i/160)(c_1/(K_0C_1))^{1/δ}. For (g0) use C(t)−C(T) ≤ Φ(t) ≤ C(t) and the two-sided form of C in the proof of Proposition 2 instead of (14). For (g2) multiply by |ĝ_M(p)|², integrate, and use (15) at M and (16) at m = m_i: (M/m_i)^δ ≤ CK_0, with M of order T_i. The last sentence is the same inequality read for δ. ∎

The same holds with sup over p on both sides of (g2): the lower bound at M is (15), the upper bound at m_i is 2753 (399) with μ^W ≤ 3Σ_aμ^{B_a} (CITED; periodic limits, dyadic 2 ≤ m ≤ m_0; for 1 ≤ m < 2 use (398)).

So a loss larger than light's by a fixed factor per doubling cannot hold uniformly in β from any fixed scale, nor from any scale below a power of β, in infinite volume or in any box L³×∞ with L ≥ n_0(β). This is a statement about the actual field, not about a model law. Given the two-sided pair estimate 2753 (113), whose relative error is d/β^{1/8}, the same proofs give Propositions 2, 2' and Corollary 3 with β^{1/60} replaced by any power of β below 1/8.

## D. The named next step of 2753, from its own starting scale m_0 ≍ β^{(1-ε)/6}

Corollary 3 stops at β^{1/60}. 2753 starts at m_0 = largest power of two ≤ √R, R = ⌊β^{(1-ε)/3}⌋. To reach beyond it I use four statements of 2753 for infinite-volume limits of (even) periodic tori. I re-derived each of them (log [11], [16]); they are not mine:
 (131) for 0 < α < 1/3, R = ⌊β^α⌋, λ = R^{3/2}β^{-1/2}, 1 ≤ r ≤ √R and an averaged reading Z = fX of radius O(r) with Σ|f| ≤ C, max|f| ≤ Cr^{-4}, V = (f,Πf): |E Z^q − (q−1)V E Z^{q-2}| ≤ C(R^{-1}z_q^{q-1}+λr^{-4}z_q^{q-2}), z_q = ‖Z‖_q ≤ Cr^{-2}, q = 2,4,8;
 (132) for a local normalized reading H and dyadic L ≤ c√R there are variables T_L and E_l (l ≤ L dyadic), of radius ≤ C'L and ≤ C'l about the root, with E[HF] = E[(T_L+Σ_{l≤L}E_l)F] for every centered F measurable outside radius C'L, ‖T_L‖_2 ≤ CL^{-4}, ‖E_l‖_2 ≤ Cl^{-1}β^{-1/2}; T_L is made of dot products of two K_L-averages of X; for the site average V_a of the plane a (mean of the four B_a around a site) all terms may be taken even in the four coordinates (2753 §73.1). My addition to the quotation, read off from the construction in §28.4 (the two radii grow together through the dyadic scales, T_l ⇝ T_{2l}+E_{2l}): the variables E_l, l ≤ L, are the same for every terminal radius ≥ L;
 (396) for coordinate-even U, V of radii s, t about 0 and d ≥ 8max(s,t), |x|_∞ = d: |E[U°τ_xV°]| ≤ Cd^{-2}st‖U‖_2‖V‖_2, U° = U − P_0U, P_0 = E[·|translation-invariant events];
 §28.5: Cov(T_L,T'_L) for two roots at distance d, L ≍ d, equals the covariance of the two readings for three photons up to C d^{-8}(d²/R+λ+d³β^{-1/2}). (2753 writes this for the shear and the diagonal difference. The argument uses (131) with r = d, polarization, the comparison of the two local frames at cost d/√β, and the harmonicity of Π off the source to remove the two averages. None of this uses the sign of H, so it applies to V_a; for V_a the replacement (132) itself is stated in 2753 §73.1.)
(399) is the upper bound that goes with them.

**Theorem 4. PROVED given these four statements.** Fix 0 < ε' < 1 and T = β^{(1-ε')/6}. In every infinite-volume limit of even periodic tori, for all planes a, c and d_0 ≤ d = |x|_∞ ≤ T,

 (17) |E[V_a°(0)V_c°(x)] − F_{ac}(x)| ≤ C_{ε'} d^{-8}β^{-κ}, κ = ε'/7,

F_{ac} = the covariance of the two site averages for three photons.

Proof. Take α = (1−ε'/2)/3 in (131), (132). Then √R/T ≍ β^{ε'/12}, d²/R ≤ Cβ^{-ε'/6}, λ ≤ Cβ^{-ε'/4}, d³β^{-1/2} ≤ β^{-ε'/2} for d ≤ T. Let L be the largest dyadic number ≤ d/C_*, C_* large.
 *Replacement.* The supports of the two replacements are disjoint, so (132) can be used at both ends one after the other. An invariant function is an L²-limit of local functions translated arbitrarily far away, so F may also be invariant; hence P_0(T_L+ΣE_l) − E(T_L+ΣE_l) = P_0V_a − E V_a, and the replacement also holds after subtracting the invariant parts:
 E[V_a°τ_xV_c°] = E[T_L°T'_L°] + Σ_l(E[E_l°T'_L°]+E[T_L°E'_l°]) + Σ_{l,l'}E[E_l°E'_{l'}°].
 *Error pairs.* By (396) they are at most
 Cd^{-2}[Σ_{l≤L} l·L·l^{-1}β^{-1/2}·L^{-4} + Σ_{l,l'} l l'·l^{-1}l'^{-1}β^{-1}] ≤ Cd^{-2}[L^{-3}β^{-1/2}log L + β^{-1}log²L] ≤ Cd^{-8}[d³β^{-1/2}log β + d⁶β^{-1}log²β] ≤ Cd^{-8}β^{-ε'/2}log²β.
 *Terminal pair.* E[T_L°T'_L°] = Cov(T_L,T'_L) − Cov(P_0T_L,P_0T'_L). The first term is F_{ac}(x)+O(d^{-8}(d²/R+λ+d³β^{-1/2})) by §28.5. For the second let K be the largest power of two with KL ≤ c√R; K ≥ cβ^{ε'/12}. (132) at L and at KL, tested with invariant functions, gives P_0T_L = P_0T_{KL}+Σ_{L<l≤KL}P_0E_l + constant, so
 ‖P_0T_L − E T_L‖_2 ≤ C(KL)^{-4} + CΣ_{l>L}l^{-1}β^{-1/2} ≤ CL^{-4}(K^{-4}+L³β^{-1/2}) ≤ Cd^{-4}(β^{-ε'/3}+β^{-ε'/2}).
 (P_0 is a contraction, and subtracting the mean removes the constant.) By Cauchy–Schwarz the second term is O(d^{-8}β^{-2ε'/3}).
 The largest of the errors is d²/R ≤ Cβ^{-ε'/6}; κ = ε'/7 absorbs the logarithms. ∎
(2753 has a two-sided estimate, (113), for d ≤ β^{1/8}, and for larger d only the upper bound (394). (17) is new for β^{1/8} ≲ d ≤ β^{(1-ε')/6}, the range that contains m_0 for small ε. For a two-sided estimate there the invariant part of T_L alone, which is not the plateau of V_a, has to be shown to be small; this is the step with K.)

**Corollary 5. PROVED given the same statements.** States: infinite-volume limits of even periodic tori. Let W^V = V_12+V_13+V_23 at one site of the wall. For every ε' > 0 there are c, C > 0, β_0, M_0 with, for β ≥ β_0:
 cM^{-8} ≤ G_{W^V}(M) ≤ CM^{-8} and (15), (16) with W^V, for M_0 ≤ M ≤ cβ^{(1-ε')/6}, 1 ≤ m ≤ M; the same for each single V_a with a spatial plane, and for the raw energy B_a of a spatial plane.
Consequently, for every ε, δ ∈ (0,1) and K_0 the following is FALSE: "for all large β, all j ≥ 0 and m = 2^jm_0(β), m_0(β) ≍ β^{(1-ε)/6}, ∫_{0<E≤1/m}Eμ_p(dE) ≤ K_0 2^{-(6+δ)j}∫_{0<E≤1/m_0}Eμ_p(dE)", for almost every p or for the suprema over p, for the site-averaged common reading W^V or for a single energy.

Proof. The plateau is already removed in (17), so with Φ(t) = E[W°W_t°] = ∫_{(0,∞]}e^{-tE}dμ (no atom at E = 0: P_0 is the projection on zero energy, PH1 Lemma 3; or (396) with d = t → ∞), G(M) ≥ Φ(KM) − e^{-(K-1)}Φ(M), K = 40, and the free value c_*t^{-8} is reproduced with relative error O(1/t+β^{-κ}). The proofs of (14)–(16) apply with M⁸β^{-1/6} replaced by β^{-κ}: every pair used has d ≥ m, and Σ_z over d^{-8}β^{-κ} costs Cm^{-5}β^{-κ}; for m < d_0 the boundedly many pairs at distance < d_0 are bounded by second moments. For a raw B_a with a = (i,j) spatial, V_a = the average of B_a over the shifts by −e_i, −e_j; on the wall it multiplies the spectral measure at momentum p by cos²(p_i/2)cos²(p_j/2) ≤ 1, so μ^{B_a} ≥ μ^{V_a}; this gives the lower bounds, and (394), (399) are the upper bounds. For the last statement take ε' = ε/2. Then T/m_0 ≥ cβ^{ε/12}, and at M = 2^jm_0 of order T the inequality would give cM^{-6} ≤ CK_0(m_0/M)^{6+δ}m_0^{-6}, i.e. β^{εδ/12} ≤ CK_0, which fails for large β. ∎

**Corollary 5' (already the first step after m_0). PROVED given the same statements.** For every ε' > 0 and η > 0, for β ≥ β_0 and M_0 ≤ M ≤ κβ^{(1-ε')/6}: |2⁸G(2M)/G(M) − 1| ≤ η for W^V, for each V_a with a spatial, and for the raw readings B_a and W = B_12+B_13+B_23. In particular this holds at M = m_0(β) and at every fixed number of doublings after it.
Proof. For W^V, V_a repeat the proof of (14') with (17); the limits of M⁸G(M) are the positive constants c_*/8! and c_*/(3·8!). For the raw readings use the carrier E ≥ κ_1|p|_∞ of the joint spectral measure (PH1 (4), re-derived, log [16]): on E ≤ 1/M the averages V_a = m_a(p)B_a on the wall have |m_a(p)−1| ≤ C|p| ≤ C/M, so the spectral projections to E ≤ 1/M of B_a and V_a, and of W and W^V, differ by at most (C/M)Σ_a‖P_{(0,1/M]}B_a‖, and ‖P_{(0,1/M]}V_a‖ ≥ (1−C/M)‖P_{(0,1/M]}B_a‖. ∎

So the target "a gain for the common scalar component of (399) on going from E ≤ 1/m to E ≤ 1/(2m) after m_0, uniformly at ordinary bare coupling", read as the brief reads it (a loss larger than light's by a fixed factor, with constants that do not depend on β), is false on the actual field, given the four statements quoted at the start of this section: it fails over many doublings in the form (399), and for the low-energy mass G it fails at the first one. In the weaker reading (any fixed factor q < 1 per doubling, enough to exclude the scalars of 2753 §75) it is not refuted here, but three photons satisfy it with q = 2^{-6}(1+o(1)), so it cannot lead to a gap by itself. (At every p: for light the density of W at total energy E and momentum p is proportional to (E²−p²)²/128+p⁴/240 on E ≥ |p|, from k²q²+(k·q)² averaged over the two-photon phase space, so ∫_{0<E≤1/m}Eμ_p(dE) = m^{-6}q(|p|m) with q(y) proportional to (1−y²)³/768+y⁴(1−y²)/480, which is decreasing on [0,1].)

## E. The same statement up to the physical scale, relative to the release

Used from `_releases/OpenAI-YM-20261104/lean/YangMills` (CITED; I read the statements, not the proofs, and ran nothing). G = SU(2), spacing a_N, coupling β_N.
 R1 `Wilson.WilsonData.running`, `WilsonRegularity.localSupport`, `.invariant`, `.continuous`: β_N/log(1/a_N) → 11/(3π²); every token is read on the lattice by a gauge-invariant continuous function of the links in one fixed finite stencil, the same at every spacing and volume. `AdjointOn.covers`: every field of the limit comes from a token.
 R2 `FixedPointReturns.fixedPeriod`: at fixed physical period P the lattice correlations of tokens converge as N → ∞, uniformly on compact sets of separated points. `ContinuumLimit.pointwise`: then P → ∞ along a sequence, to `correlation none` (the mixture of phases), uniformly on compact sets.
 R3 `Hierarchy.TraceTest.shortDistance`: for θ = the centred trace of the stress tensor, in the selected phase, r⁸(log 1/r)²⟨θ(−r/2)θ(r/2)⟩ → 3·dim G/π⁴ = 9/π⁴ as r → 0 (time axis).
 R4 `FixedFields.PhaseBound`: r^{Σ degrees}·|corr_s − corr_t| ≤ 2r^{1−δ'} for small r and any two of the phases and the mixture.

**Theorem 6. PROVED given R1–R4.** Let O_N be the lattice reading of a token of θ and C_{N,P}(t) = ⟨O_N(0)O_N(te_4)⟩ − ⟨O_N⟩² on the torus of physical period P. Suppose there are δ > 0, K_0 and starts m(N) such that for all large N, all P and all integers m(N) ≤ t ≤ t' ≤ P/(4a_N)

 (g3) |C_{N,P}(t')| ≤ K_0 (t/t')^{8+δ}|C_{N,P}(t)|.

Then liminf_N m(N)a_N > 0: the gain can begin only at a fixed physical length, that is at m ≥ c·exp((3π²/11−o(1))β) lattice units.

Proof. Otherwise m(N)a_N → 0 on a subsequence. Fix 0 < r < r' < P/4 and take t, t' nearest to r/a_N, r'/a_N. By R2 (two-point and one-point functions) (g3) passes to N → ∞ and then to P → ∞: |C(r')| ≤ K_0(r/r')^{8+δ}|C(r)| for all 0 < r < r', C the connected function in the mixture. By R3, R4 and since one-point functions are constants, C(r) = (9/π⁴+o(1)) r^{-8}(log 1/r)^{-2} as r → 0. Fix r' with C(r') ≠ 0 and let r → 0: the right side is O(r^δ) → 0. Contradiction. For the last clause use R1. ∎

Moreover, for 0 < s < 1, C(r^s)/C(r) = s^{-2}(r/r^s)⁸(1+o(1)): between r and the longer distance r^s the actual scalar loses LESS than light, by the factor s^{-2}. **PROVED given R3, R4.** This is asymptotic freedom; at short physical distances the deviation of θ from light has the wrong sign for a gain.

*Is θ the common plaquette direction?* **ARGUED.** θ is a scalar of degree 4 (`StressWardLaws.tensor`: the trace is invariant under O(4)), and the gauge-invariant scalars of degree 4 with the right parity are spanned by 1 and Σ_a|F_a|², a over the six planes, which is the common direction. The tokens are polynomials on a fixed stencil whose jets through order 4 match the label (`YM/Source/Local.lean`, `SectionData`, `Sound`). The site average of Σ_a(1−(½Tr U_a)²) meets those conditions, and the construction uses only the conditions, so the token of θ may be taken as c_0(N)+c_1(N)·(this reading); c_0 and c_1 drop out of (g3). I have not run this through Lean. For Wilson's own Σ_a(1−½Tr U_a), which is not a polynomial in Lie-algebra parts, the identification is by universality only. In perturbation theory (ARGUED) Cov(W_0,W_t) ≈ c_*t^{-8}(β/β(t))², β(t) = β−(11/(3π²))log t, a relative excess over light of 0.515/β per doubling.

## F. What this means for the question

**Proposition 7 (dichotomy; the quantitative form, for this direction, of the remark in 2667 §2.4b). PROVED** from the above, with the labels of its parts. A gain that repeats from scale to scale after m(β), up to one bounded prefactor, is the statement 𝓛(γ,K_0,m(·)): "for all large β, in every periodic limit state, G(2^jm) ≤ K_0 2^{-γj}G(m) for all m ≥ m(β) and all j ≥ 0", G the low-energy mass of the common reading.
 (a) γ ≤ 8: three free photons satisfy the same inequality from every start m ≥ 1, with K_0 = C_1/c_1. So it cannot imply a gap.
 (b) γ > 8: 𝓛(γ,K_0,m(·)) is false for the actual field, for every K_0,
  (b1) for W, if liminf m(β)β^{-1/60} = 0 — PROVED (Theorem 1, Corollary 3);
  (b2) for W^V, V_a, B_a (a spatial), if m(β) ≤ β^{(1-ε)/6} for some ε > 0 and all large β — PROVED given (131), (132), (396), §28.5 of 2753 (Corollary 5);
  (b3) for the reading of θ, with the time correlation in place of G as in (g3), if liminf m(β_N)a_N = 0 — PROVED given R1–R4 (Theorem 6).
The same with 6 for 8 in the energy-weighted form (399), for (a), (b1), (b2).
 Proof of (a): for the free field G is positive, nonincreasing and between c_1M^{-8} and C_1M^{-8} for M ≥ M_0 (the proof of (14) with β = ∞), hence for all M ≥ 1 after changing constants. For (b1), (b2) use the inequality at m = m(β) only. ∎
 (b1) and (b2) already refute the weaker statement in which only the start m = m(β) is compared with later scales. (b3) uses the inequality between any two scales after m(β); from the single start m(β) alone it does not follow, because the limit in R2 says nothing about distances that shrink to 0 in physical units.

Consequences, in words.
 1. "Uniformly in β" is the wrong half of the question. Every argument for a gain with γ > 8 whose hypotheses hold for all β ≥ 4 with the same constants, and whose starting scale is o(β^{1/60}), contains an error, because its conclusion is false. This applies to anything built on (381), (388), (393), the one-link law with Poincaré constant 4/3 (2764), or the domination of 2766, unless it uses that β is NOT large, or starts at the physical scale.
 2. For the author's next step: whatever is done with the signed sum in (369), the outcome cannot be a loss larger than light's by a fixed factor from m_0 on, uniformly in β. On [m_0, β^{(1-ε')/6}] the covariance of the common reading equals its free value up to a factor 1+o(1) (Theorem 4). Beyond that range Theorem 6 says only that a uniform gain cannot start below the physical scale; it gives no two-sided bound at the couplings in between.
 3. The version at one coupling (β = 4) is NOT refuted, and nothing here is explicit enough to say anything at β = 4. It is implied by the gap at that coupling. ARGUED: it can begin only where the field stops being close to photons. GUIDE: with a√σ = 0.2673(15), 0.186(3), 0.1207(3) at β = 2.4, 2.5, 2.635 (Teper, https://arxiv.org/pdf/hep-th/9812187) and two-loop scaling, 1/(a m) at β = 4 is of the order of 100 lattice units (one-loop factor e^{-2.69·1.365}, two-loop factor 1.19, m(0++) ≈ 3.8√σ: about 70). So one should expect a gain at β = 4 only at scales of order 10², not after a few doublings from 1; at t = 1 the measured covariance at β = 4 is 28% ABOVE light's (table in section A).
 4. Better target (first pass; the running of a boundary reading named at the end of this item is on file up to a power of β, README item 30; the second pass gives a sharper answer in H.4 and H.5). If the start must be the physical scale (Theorem 6), use the scale as the variable that brings the coupling to order one: an estimate in a box of side comparable to the correlation length (2667 §1.1), or an inequality that relates (β,2M) to (β−(11/(3π²))log 2, M) with an error summable over the doublings, followed by an estimate at strong or intermediate coupling. The second is where light differs from the actual field at first order in 1/β: light has a coupling that does not run.

## H. Second pass: where the common direction is as slow as light, and what it can be used for

**In short.** (1) H.4, the main result: for every even s there is a coupling at which the box s×(2s)³ is just turning from cold to hot, and there the common direction still falls no faster than light over the distance s/2, up to a constant and (log s)² (Theorem 12). So a loss larger than light's by a fixed factor per doubling, uniform in β, can begin only at the correlation length, up to a power of its logarithm (Corollary 14). H.4b: the same with infinite time and the vacuum part removed, with one alternative left, a second phase that comes close (Theorem 16, Corollary 17). (2) H.3: a gain at one coupling only, β = 4, would be compatible with a photon. (3) H.5: an estimate on this direction at EVERY coupling between 0.85 and 4 would give the gap at β = 4, and then no gain over light is needed: light's rate with any constant is enough. (4) H.1, H.2: the couplings at which the direction is slow in the sense of (393) form a set of dimension ≤ 1/3.

*What the record already had (log [24]).* At almost every β the common direction is absolutely summable (2753 §36, (198)). A finite scalar moment is one half of a two-part test for the gap, and World I, which has a photon, passes that half (2737, Theorem 5, Proposition 2, Theorem 3). The speed of the levels in β as the crux of a transport of the gap from strong coupling, and "a gap can be lost only at a first critical coupling": row 708 (Theorem TR, Corollary TR1, (VIR_K), Theorem CRIT), rows 1200 and 1511. By a word search (arccos, Fisher, Hellmann, plateau, variance of the action) I found no statement there that bounds the speed of the levels by the two-point function of the action, or bounds that function from below. New here: Proposition 11, Theorem 12, Corollaries 13, 14; Theorem 16, Corollary 17; Theorem 8, (22), Corollary 8.2; the exact form of Proposition 9 for the actual field.

**Setting.** For the unit cell c = x+[0,1]⁴ put s_c = ¼Σ_{p⊂c}S_p. Every plaquette lies in 4 cells, so Σ_c s_c = S = Σ_pS_p: s is the common direction, and S = −∂_β log(weight). 0 ≤ s_c ≤ 12. p(β) = lim L^{-4} log Z_L is convex and nonincreasing, −p'(β) ≤ 6 (E_β S_p is nonincreasing in β and equals 1 at β = 0). μ = dp' is the Stieltjes measure of p' on (0,∞); its total mass is ≤ 6. For a finite set Λ of cells S_Λ = Σ_{c∈Λ}s_c; Λ_ℓ = a cube of ℓ⁴ cells.

### H.1 In a box of any size the common direction is largest at momentum zero

**Lemma 8.1. PROVED.** On a torus Λ with all periods ≥ 2, for every β > 0 and every momentum k of the torus,
 (18) 0 ≤ F_Λ(k) := |Λ|^{-1}E|Σ_c e^{ik·c}(s_c−E s_c)|² ≤ F_Λ(0) = |Λ|^{-1}Var(S) =: χ_Λ(β), and ∫_{β_1}^{β_2}χ_Λ dβ = e_Λ(β_1)−e_Λ(β_2) ≤ 6, e_Λ = E s_c.
*Proof.* Take one axis as time, n = its period, q a transverse momentum. The one-step kernel is T(U,U') = ∫dV e^{-βs(U,V,U')} with s = the sum of s_c over the cells of the step (a spatial face has weight ½ in each of the two steps that touch it, a time face weight 1). T is symmetric, trace class and T ≥ 0 (positivity of the Wilson transfer matrix; CITED Osterwalder–Seiler, Lüscher). Let D_q have the kernel ∫dV e^{-βs}Σ_{c in the step}e^{iq·c}s_c. Reflection of the step exchanges U and U' and fixes each s_c, so D_q* = D_{-q}. For steps at distance 1 ≤ t ≤ n−1, with T = Σλ_i|i⟩⟨i|,
 E[conj(s_q(0)) s_q(t)] = Tr(D_q*T^{t-1}D_qT^{n-t-1})/Tr T^n = Σ_{i,j}λ_i^{n-t-1}λ_j^{t-1}|⟨j|D_q|i⟩|²/Σλ_i^n ≥ 0.
 If q ≠ 0 the mean of s_q is 0. If q = 0 keep the terms i = j with λ_i > 0 and use Jensen for the weights λ_i^n/Σλ_j^n: the right side is ≥ (Σλ_i^{n-1}⟨i|D_0|i⟩/Σλ_i^n)² = (E s_0(0))². So all covariances c_q(t), t ≠ 0, are ≥ 0, and c_q(0) ≥ 0. Hence Σ_te^{iωt}c_q(t) ≤ Σ_tc_q(t): F_Λ(ω,q) ≤ F_Λ(0,q). Do this in the four axes one after the other. The last claim is ∂_βe_Λ = −χ_Λ and 0 ≤ e_Λ ≤ 6. ∎
 *In numbers, near β = 4, for boxes of every size:* outside a subset of [4,5] of length at most 1/10 (it may depend on the box) the common direction satisfies F_Λ(k) ≤ 60 at ALL momenta k. (2753 (199), (201) and §38.3 have the same with unspecified constants.)

### H.2 The couplings at which the direction is slow form a thin set

**(19) PROVED (= 2753 (200); short proof).** For every translation-invariant Gibbs state ω at β and finitely many h_x > −β: ω(e^{-Σh_xs_x}) ≤ exp Σ_x[p(β+h_x)−p(β)].
*Proof.* Let F = e^{-Σh_xs_x}, L = 2^m. Reflection positivity in the lattice hyperplanes gives the chessboard estimate for functions of unit cells (CITED: Fröhlich, Israel, Lieb, Simon), and s_x is invariant under the reflections of its cell; so on the torus L⁴ the expectation of a product of k disjoint translates of F is ≤ b_L^k, b_L = exp Σ_x[p_L(β+h_x)−p_L(β)]. For D = 2^j larger than the support and ε > 0, expanding the product, E_L Π_{v∈DZ⁴}(1+ετ_vF) ≤ (1+εb_L)^{(L/D)⁴}. Conversely the torus weight and the weight in a box of side L with any outside links differ by O(L³) bounded terms, so averaging the outside over ω and using Jensen, E_L Π_v(1+ετ_vF) ≥ e^{-CβL³}exp((L/D)⁴ω(log(1+εF))). Let L → ∞: ω(log(1+εF)) ≤ log(1+εb), b = lim b_L. Divide by ε → 0. ∎

**Theorem 8. PROVED.** For 0 < a ≤ 4 and r > 0 let N(r,a) be the set of β > 0 such that some translation-invariant Gibbs state at β has limsup_{ℓ→∞}ℓ^{-4-a}Var(S_{Λ_ℓ}) ≥ r. With s = (4−a)/(4+a) its Hausdorff measure satisfies
 (20) H^s(N(r,a)) ≤ 150·(2/r)^{4/(4+a)}.
So the set N(a) = ∪_rN(r,a) of couplings at which the common energy of blocks fluctuates like ℓ^{4+a} along some sequence of blocks has dimension at most (4−a)/(4+a). In particular:
 (i) *the 1/k² of 2753 (393)* (a = 2): the couplings at which the common direction carries it with a nonzero strength (covariance density ≥ r_0/|k|² near k = 0) have dimension at most 1/3;
 (ii) *two phases with different mean energy* (a = 4): at most countably many couplings;
 (iii) *boxes of every size:* on the torus of side L the couplings β ≥ r^{-1/2}L^{-2-a/2} with χ_L(β) ≥ rL^a lie in at most 15 r^{-1/2}L^{2-a/2} intervals of length 10 r^{-1/2}L^{-2-a/2} (for a = 2: about L intervals of length about L^{-3}).
*Proof.* Let ω be translation invariant at β, m = ω(s_c), X = S_Λ−|Λ|m, σ² = Var X > β^{-2}. Jensen in (19) for one cell gives −hm ≤ p(β+h)−p(β) for all h, so p'(β−) ≤ −m ≤ p'(β+). For 0 < h < β, (19) with h_x = ±h on Λ gives
 log ω(e^{-hX}) ≤ |Λ|∫_0^h(p'(β+u)+m)du ≤ |Λ|h μ([β−h,β+h]), and the same for e^{+hX}.
 As cosh y ≥ 1+y²/2, log(1+h²σ²/2) ≤ |Λ|h μ([β−h,β+h]). Take h = 1/σ:
 (21) μ([β−1/σ, β+1/σ]) ≥ log(3/2)·σ/|Λ|.
 Let β ∈ N(r,a). There are ℓ → ∞ with σ² ≥ (r/2)ℓ^{4+a}, so h = 1/σ → 0 and, since ℓ⁴ ≤ (2σ²/r)^{4/(4+a)}, (21) gives μ([β−h,β+h]) ≥ λh^s with λ = log(3/2)(r/2)^{4/(4+a)}. So every point of N(r,a) is the centre of arbitrarily short intervals with this property. By the 5r-covering lemma choose disjoint ones I_i of half length h_i ≤ δ with N(r,a) ⊂ ∪5I_i. Then Σ(10h_i)^s ≤ 10^sλ^{-1}Σμ(I_i) ≤ 10·6/λ; δ → 0 gives (20). (i): if the covariance density of s is ≥ r_0/|k|² near k = 0, then Var(S_{Λ_ℓ}) ≥ c r_0ℓ⁶ (Fejér kernel). (ii): s = 0 and H⁰ counts points; a state that mixes two phases with different means has Var(S_{Λ_ℓ}) ≥ rℓ⁸. (iii): on the torus the exact identity E e^{-h(S-ES)} = exp(L⁴[p_L(β+h)−p_L(β)+he_L]) replaces (19), with −p_L' = e_L of total variation ≤ 6 and σ² = L⁴χ_L ≥ rL^{4+a}. ∎
 *Checks (GUIDE, work/pass2/check_thin_set.py).* (21) on 20,000 random laws: smallest quotient 1.52 against the bound 0.405. At the critical point of the mean-field magnet, where S has variance ~ ℓ⁶: the increment divided by h^{1/3} tends to 1.975, so the exponent 1/3 cannot be improved at a single coupling.
 *Compared with 2753.* (198) gives more at regular couplings, and "Lebesgue almost every" for the size of the good set. Theorem 8 says how small the bad set is. For 2 < a ≤ 4 and β ≥ 1, (393) says more than (20): only mixtures of phases with different mean energy are left, at countably many β.

**Corollary 8.2 (loss per doubling). PROVED given the carrier E ≥ κ_1|p|_∞ of the joint spectral measure** (PH1 (4); 2753 §21; re-derived, log [16]). Let ν be the energy–momentum measure of the cell reading s (invariant part removed), E[s_0°s°_{(n,x)}] = ∫e^{-(n-1)u+ip·x}ν(du,dp), n ≥ 1. In every translation-invariant Gibbs state (they are all reflection positive: record/library/am1-port.md §8, CITED), at every β > 0, for 0 < v ≤ κ_1 (so that ℓ ≥ 1; κ_1 = 0.561 in PH1),
 (22) ν(v/2 < u ≤ v) ≤ C v⁸ Var(S_{Λ_ℓ}), ℓ = ⌊κ_1/v⌋.
Hence for β ∉ N(a), 0 < a < 4: the low-energy mass G(M) = ν(0 < u ≤ 1/M) is o(M^{-(4-a)}).
*Proof.* For a set P of momenta let f_P(ω) be the density (with respect to dω/2π) in the time frequency of the four-dimensional spectral measure ρ restricted to p ∈ P: f_P(ω) = c_P(0)+∫_{p∈P}g(ω,u)ν(du,dp), g(ω,u) = 2Σ_{n≥1}cos(nω)e^{-(n-1)u}, which is decreasing in |ω| ∈ [0,π], with g(v/2,u)−g(v,u) ≥ c/v for v/2 < u ≤ v ≤ 1. So ν(v/2 < u ≤ v, p ∈ P) ≤ (v/c)f_P(v/2) ≤ Cρ({|ω| ≤ v}×P). For u ≤ v the carrier gives |p|_∞ ≤ v/κ_1. So the left side of (22) is ≤ Cρ(|k|_∞ ≤ v/κ_1), and |Σ_{x∈Λ_ℓ}e^{ik·x}|² ≥ cℓ⁸ for |k|_∞ ≤ 1/ℓ. Sum over v = 2^{-j}/M. ∎

**What is proved about this direction of the actual field.** (No line reaches light's 2^{-8} at a fixed coupling, and by H.6, 1 the soft arguments cannot.)

| where | fall of G(M) | factor per doubling, on average | source |
|---|---|---|---|
| every β ≥ 1 | O(M^{-2}) | 2^{-2} | 2753 (393) with (22) |
| every β outside a set of dimension ≤ (4−a)/(4+a), 0 < a < 4 | o(M^{-(4-a)}) | 2^{-(4-a)} | Theorem 8, Corollary 8.2 |
| almost every β | O(M^{-4}), summable over the scales | 2^{-4} | 2753 (198), (203) |
| for comparison, the five DIFFERENCES of the six energies, every β ≥ 1 | O(M^{-4}) | 2^{-4} | 2753 (393) (bounded there) with (22) |
| β → ∞, M below a power of β | c_*M^{-8}/8!·(1+o(1)), a two-sided statement | exactly 2^{-8} | Proposition 2', Corollary 5' |
| light | c_*M^{-8}/8!·(1+o(1)) | 2^{-8} | (14) |
| a gap | 0 for M > 1/m | faster than every power | |

### H.3 The gain asked for would not exclude light, even if it were true at β = 4

**Proposition 9. PROVED.** Let β ≥ 1 and let ω be a translation-invariant, cubic invariant, reflection positive Gibbs state of the actual field, B_a(x) = βS_{a,x} its six plaquette energies. For every κ > 0 there is a law ω' with the same symmetries and reflection positivity, and six local readings B'_a(x), such that
 (a) Σ_aB'_a(x) = Σ_aB_a(x) as random fields: every statement about the common direction, of whatever strength, holds for ω' exactly when it holds for the actual field;
 (b) (393) holds for the B'_a with the same r_β and the same lower constant c, and C_ε replaced by C_ε+Cκ²;
 (c) the spectral measure of every B'_a reaches down to energy zero, where it contains κ² times that of light.
*Proof.* ω' = ω times one free lattice photon F (covariance Π), independent of the links. Let n_a(x) be the mean of ½(F_p²−½) over the four faces p of plane a in the cell x+[0,1]⁴, a* the plane complementary to a, and B'_a = B_a+κ(n_a−n_{a*}). Since a ↦ a* permutes the six planes, Σ_a(n_a−n_{a*}) = 0: (a). The covariance matrix density of n_a−n_{a*} is ≥ 0 and bounded, because Cov(½F_p²,½F_q²) = ½Π(p,q)² ≤ C(1+|p−q|)^{-8} is summable, and by independence it adds to that of B: (b). On the time axis n_12−n_34 has covariance ~ 1/(π⁴t⁸) > 0, so its spectral measure charges every interval (0,δ); each of the three pairs {a, a*} is an image of {12, 34} under the cubic group of the time slice, so this holds for all six readings. By independence it adds to that of B_a: (c). ∎
 (By the rule of the brief one more law does not count as a result. It is given as the reason why the target cannot be enough: it keeps the ACTUAL common direction, so nothing proved about that direction alone, not even exponential decay, can give the gap.)

**Why this is what one must expect (ARGUED; the continuum form is on file, 2737 Theorem 3, 2747 §7).** S is conjugate to β, and −∂_βE[O] = Σ_xCov(s_x,O). A photon whose charge moves with β, as in U(1), is seen by S at light's own rate. A photon with a universal charge, the only kind that dimensional transmutation allows in SU(2) at large β, does not depend on β, so S decouples from it. In World I the scalar falls like r^{-12} against r^{-8} for light: it "loses more than light" at every large scale, and there is a photon. So the wanted gain separates SU(2) from U(1), not a gapped SU(2) from an SU(2) with emergent light. The brief's sentence "a massless signal in these readings has one place left" holds for a scalar that shows as 1/k². Light is bounded in k (it is k⁴log k) in all six readings, so (393) does not restrict it, and it would show in the five differences.
 *Also (PROVED, trivial):* a fixed extra factor per doubling gives only a faster power, G(M) ≤ CM^{-8-δ}. A gap needs the loss per doubling itself to grow, as in g(2t) ≤ C g(t)².

### H.4 Where a box turns from cold to hot, the common direction falls no faster than light

**Setting.** s even, box s×(2s)³ with the short axis as time (Lemma 8.1 with n = s, q = 0): transfer matrix T ≥ 0 on the spatial torus (2s)³, eigenvalues λ_0 > λ_1 ≥ … ≥ 0, D = −∂_βT. S(t) = the sum of the (2s)³ cell energies s_c of time step t, B(t) = βS(t), and
 c_s(β) = Cov(B(0),B(s/2)),
the correlation of the common direction over half the box. Light: s²c_s is bounded (s^{-8} for each of the ~s³·s³ pairs), and → 61.7 for three photons (GUIDE, mode sum: 57.2 from the modes with nonzero spatial momentum, 4.5 from the constant ones). So "loses more than light by a fixed factor per doubling" means s²c_s ≤ K(m/s)^δ with some δ > 0 from a start m on. (This follows, for example, from the pointwise form Cov(B_x,B_y) ≤ K'|x−y|^{-8}(m/|x−y|)^δ for |x−y| ≥ m in these boxes: sum over the two layers.)
Two numbers say whether the box is cold.
 - N_s = Z(s×(2s)³)/λ_0^s = Σ(λ_i/λ_0)^s ≥ 1. 1/N_s is the weight of the vacuum. Angle θ_s = arccos N_s^{-1/2} ∈ [0,π/2).
 - P_s = Tr(Π_-T^s)/Tr T^s = ½(1−Z^{tw}/Z), the weight of the states with odd electric flux along one fixed long axis j. Π_- = ½(1−C_j), C_j the centre transformation, Z^{tw} the partition function with a centre twist in the plane (time, j). Angle α_s = arcsin P_s^{1/2} ∈ [0,π/4].

**Proposition 11. PROVED.** For every β > 0
 (23) |dθ_s/d log β| ≤ (s/2)·c_s(β)^{1/2} and |dα_s/d log β| ≤ (s/2)·c_s(β)^{1/2}.
The same holds for every spatial torus, every compact group and every action that is linear in β with T ≥ 0. The factor 1/2 is optimal.
*Proof.* C_j commutes with T_β for every β, hence with D. Take an orthonormal eigenbasis |i⟩ of T and C_j, p_i = λ_i^s/Z, d_i = ⟨i|D|i⟩/λ_i for λ_i > 0. λ_0 is simple because the kernel of T is positive, so ∂_βλ_0 = −λ_0d_0. Also ∂_βTr(ΠT^s) = −sTr(ΠDT^{s-1}) for Π = 1, Π_-. With E_p, Var_p, Cov_p for the weights p_i this reads
 ∂_β log N_s = −s(E_pd−d_0), ∂_βP_s = −s Cov_p(1_odd, d).
 First, |Cov_p(1_odd,d)| ≤ (P_s(1−P_s))^{1/2}(Var_pd)^{1/2}. Second, p_0 = 1/N_s and p_0(E_pd−d_0) = Σ_{i≥1}p_i(d_i−E_pd), so by Cauchy–Schwarz p_0²(E_pd−d_0)² ≤ (1−p_0)(Var_pd−p_0(E_pd−d_0)²), that is (E_pd−d_0)² ≤ (N_s−1)Var_pd. Since dα = dP/(2(P(1−P))^{1/2}) and dθ = d log N/(2(N−1)^{1/2}), both |∂_βα_s| and |∂_βθ_s| are ≤ (s/2)(Var_pd)^{1/2}. Third, as in the proof of Lemma 8.1, for 1 ≤ t ≤ s−1
 E[S(0)S(t)] = Σ_{i,j}λ_i^{s-t-1}λ_j^{t-1}|⟨j|D|i⟩|²/Z ≥ Σ_ip_id_i², E S(0) = Σ_ip_id_i,
 so Var_pd ≤ Cov(S(0),S(t)). Put t = s/2 and multiply by β. If only two levels have weight and D is diagonal, all steps are equalities. ∎
 *In words:* the box has a probability law p on its levels. The variance of the speeds of the levels in β is the speed of that law in β, and it is also the part of the common direction that does not decay across the box. *Check (GUIDE, work/pass2/check_angle.py, check_angle2.py):* 531 and 394 random positive kernels, largest quotient left/right 1.000000.

**Theorem 12. PROVED.** There are absolute constants c, C such that for every even s ≥ 2:
 (a) θ_s ≤ 0.1 and α_s ≤ 0.01 for β ≤ cs^{-3}; θ_s ≥ 0.97 at β = Cs³; α_s ≥ 0.094 at β = Cs⁴;
 (b) ∫s·c_s(β)^{1/2}d log β ≥ 1.7, integral over the couplings with 0.1 ≤ θ_s(β) ≤ 0.97;
 (c) there is a coupling with 0.1 ≤ θ_s ≤ 0.97 and s²c_s ≥ c/(log 2s)², and also one with 0.1 ≤ θ_s ≤ 0.2756 (that is 1.01 ≤ N_s ≤ 1.08).
 So on its way from cold to hot the box needs, at some coupling, the common direction at light's rate s^{-2} over the distance s/2, up to a constant and (log 2s)². (For large s the first part of (c) holds with s²c_s ≥ 0.08/(log s)², where light has 61.7. In the simulation below the actual value lies above light's.)
*Proof.* (b), (c) from (a): let β_1 be the first coupling with θ_s = 0.97 and β_0 the last one before it with θ_s = 0.1. Integrate (23) over [β_0,β_1] ⊂ [cs^{-3},Cs³]; log(β_1/β_0) ≤ 6 log s+C. The same with 0.2756.
 (a), small β. T(U,U) ≤ 1, and λ_0 ≥ ⟨1,T1⟩ ≥ e^{-6β(2s)³} by Jensen, since a cell energy has Haar mean 6. So N_s ≤ Tr T/λ_0 ≤ e^{48βs³}, and P_s ≤ N_s−1.
 (a), large β. Q_j(t) = ½Tr of the holonomy of a closed straight line in the direction j at time t; |Q_j| ≤ 1. In the box s×(2s)³ and in (2s)³×∞:
 – E Q_j² = ¼(1+Eχ_1) ≥ ¼, because the adjoint character of the line is Σ_{a,b}f_{ab}·Rf_{ab}, R the reflection in the site planes x_j = 0, s, and reflection positivity gives Eχ_1 ≥ 0;
 – |Q_j(0)−Q_j(t)| ≤ Σ(2S_p)^{1/2} over the 2st plaquettes in between, so E(Q_j(0)−Q_j(t))² ≤ 8s²t² max E S_p. These plaquettes contain the direction j, whose period is 2s. For β ≥ 1, Step 1 of Theorem 1 with j as its axis 1 gives log E e^{B_p/2} ≤ C+6(log β)/(2s), whatever the other periods are (even or infinite). By Jensen E B_p ≤ 2C+6(log β)/s, hence E(Q_j(0)−Q_j(t))² ≤ C_βs²t²/β with C_β = C_2(1+(log β)/s). At β = Cs³ and β = Cs⁴ this C_β is ≤ C_2'(1+log C) for every s ≥ 2, so for C large C_β/C is as small as we like for all s at once.
 θ_s: Q_jΩ, j = 1, 2, 3, are odd under C_j and even under the other two centre transformations, so they lie in three different sectors orthogonal to Ω. By Rayleigh–Ritz each sector has an eigenvalue ≥ λ_0E[Q_j(0)Q_j(1)]/E[Q_j²] ≥ λ_0(1−2C_βs²/β), E in (2s)³×∞. So N_s ≥ 1+3(1−2C_βs³/β) ≥ 3.25 at β = Cs³, θ_s ≥ 0.97.
 α_s: Q_j anticommutes with C_j. With h = s/2, Z·E[Q_j(0)Q_j(h)] = Tr(Q_jT^hQ_jT^h) = 2Tr(Π_-T^h·Q_jΠ_+T^hQ_j) ≤ 2(Tr Π_-T^s)^{1/2}(Tr Π_+T^s)^{1/2}, so sin 2α_s ≥ E[Q_j(0)Q_j(h)] ≥ ¼−C_βs⁴/(8β) ≥ 3/16 at β = Cs⁴, and α_s ≥ ½arcsin(3/16) > 0.094. ∎

**Corollary 13 (starts below a power of β). PROVED, given (SC) for (i) and (OB) for (ii)** (inputs of Statement 15 below). Let β_0 > 0, δ > 0, K ≥ 1, 0 ≤ κ < 1/4 and m(β) ≤ K(1+β)^κ. Suppose that in the boxes s×(2s)³ the common direction loses more than light by a fixed factor per doubling, uniformly in β ≥ β_0:
 (24) s²c_s(β) ≤ K(m(β)/s)^δ for all β ≥ β_0 and all even s ≥ m(β).
Then liminf_{s→∞}N_s(β_0) ≥ 3.1 and liminf_{s→∞}P_s(β_0) ≥ 0.008: at β_0 the boxes of every large size are as hot as at weak coupling. (This part needs neither (SC) nor (OB).) Hence (24) is false
 (i) for every β_0 ≤ 17/20;
 (ii) for every β_0 at which one box is cold (N_s ≤ 1.08 for one s ≥ 4), or P_s → 0 ('t Hooft's form of confinement).
*Proof.* For β_0 ≤ β ≤ Cs⁴ one has m(β) ≤ C's^{4κ} ≤ s when s is large, so (s/2)c_s^{1/2} ≤ C's^{-(1-4κ)δ/2}. By (23) θ_s and α_s change between β_0 and Cs⁴ by at most C's^{-(1-4κ)δ/2}·log(Cs⁴/β_0) → 0. Use (a) at Cs³ and Cs⁴. (i): (24) for β_0 implies (24) for 17/20, but there N_s ≤ e^{Q_s} ≤ e^{1/100} for s ≥ 22 by (SC) (N_s ≤ e^{Q_s}, because Q_s = 2log N_s−log Σ_i(λ_i/λ_0)^{2s} on the same torus (2s)³, and that sum is between 1 and N_s). (ii): N_s ≤ 1.08 gives Q_s ≤ 2log 1.08 < log(7/6), hence by (OB) N ≤ e^{1/100} for the sides 2^k·256s. ∎
 *How to read it.* This is a conflict of (24) with weak coupling more than with cold boxes. For κ = 0 the referee of this pass gave a reason that needs no cold box: at fixed s and β → ∞ the box contains free photons, for which s²c_s does not fall as s grows (ARGUED; for cubes the limit is 2667 §2.4b). For 0 < κ < 1/4 one expects the same at β ≥ s^{1/κ}. So a gain with such a start is false in any case, and the corollary must not be read as "a gain would destroy confinement", as an earlier version of this text did. The statement that owes nothing to weak coupling is the next one.

**Corollary 14 (from where on a uniform gain is possible at all). PROVED, the gap given (OB).** If (24) holds for all β > 0 with some function m(β) ≥ 1, no matter how fast it grows, then for every even s there is a coupling with 1.01 ≤ N_s ≤ 1.08 and m(β) ≥ c(K,δ)·s·(log 2s)^{-2/δ}. For s ≥ 4 there is a gap ≥ c/s at that coupling, while the box still has 1% of its weight outside the vacuum. So the gain could begin only at the scale at which the boxes turn cold, which is at least a fixed fraction of the correlation length, up to a power of its logarithm. *Proof.* Theorem 12 (c) and (24); N_s ≤ 1.08 as in (ii). ∎
 This closes, for periodic boxes, what the first pass left open between β^{1/6} and the physical scale (G, weak point 3), without the release and for Wilson's own plaquette energies.

*Scope.* c_s contains everything that is correlated over the distance s/2 in the periodic box, also what is constant in time (2753 §76 notes that its estimates do not bound that part). Light is measured in the same way. For infinite time and the response without its vacuum part (23) gives nothing by itself: algebraically the levels can move although D has no off-diagonal elements. That case is H.4b; it needs a long box and an exchange of axes, and it leaves one alternative.
*Nothing here uses that the group is SU(2)* (for U(1) take Q = the real part of the holonomy). That is the point: β moves the scale and S is conjugate to β, so for every size s there is a coupling, where the box of side s turns cold, at which S is not faster than light.

*GUIDE (Monte Carlo; work/pass2/slab.c, slab.out, light_slab.c, make_guide.py).* Heat bath in the boxes s×(2s)³ and (2s)⁴, 30 000 to 200 000 sweeps per point. Q_s = 2log Z(s×(2s)³)−log Z((2s)⁴), so log N_s ≤ Q_s ≤ 2log N_s; Q_s' = ⟨S⟩ in (2s)⁴ minus twice ⟨S⟩ in s×(2s)³; Q_s is its integral from the last coupling at which Q_s' is zero within 2σ. "light" = the exact value of s²c_s for three free photons in the same lattice box (382.5, 1432.5, 284.6 for s = 2, 3, 4; for s = 3 the distance is 1). The window 1.01 ≤ N_s ≤ 1.08 of Theorem 12 (c) lies where Q_s is between about 0.01 and 0.15.

| s | β | Q_s' | Q_s | s²c_s | s²c_s / light |
|---|---|---|---|---|---|
| 2 | 1.2 | 0.24(0.10) | 0.02(0.03) | 139(1) | 0.4 |
| 2 | 1.5 | 0.86(0.10) | 0.18(0.03) | 249(1) | 0.7 |
| 2 | 1.8 | 8.81(0.18) | 1.23(0.04) | 589(3) | 1.5 |
| 2 | 2 | 37.09(0.22) | 5.69(0.05) | 978(6) | 2.6 |
| 2 | 2.4 | 6.06(0.10) | 16.00(0.06) | 675(3) | 1.8 |
| 2 | 4 | 1.10(0.05) | 19.83(0.08) | 461(3) | 1.2 |
| 3 | 1.9 | 0.11(0.62) | ≈ 0 | 2197(25) | 1.5 |
| 3 | 2 | 1.57(0.64) | 0.08(0.04) | 2813(32) | 2.0 |
| 3 | 2.1 | 7.72(0.86) | 0.55(0.07) | 3909(58) | 2.7 |
| 3 | 2.2 | 41.39(1.01) | 2.80(0.09) | 5093(64) | 3.6 |
| 3 | 2.4 | 15.32(0.61) | 10.56(0.10) | 3014(38) | 2.1 |
| 3 | 4 | 1.33(0.22) | 16.09(0.23) | 1716(22) | 1.2 |
| 4 | 2.1 | -3.01(1.58) | ≈ 0 | 3570(224) | 12.5 |
| 4 | 2.2 | 2.32(1.65) | ≈ 0 | 5236(184) | 18.4 |
| 4 | 2.25 | 11.17(1.65) | 0.34(0.06) | 5834(267) | 20.5 |
| 4 | 2.275 | 24.40(1.98) | 0.78(0.07) | 7334(283) | 25.8 |
| 4 | 2.35 | 50.06(1.46) | 3.84(0.09) | 5251(227) | 18.5 |
| 4 | 2.5 | 11.99(0.97) | 8.60(0.13) | 2328(134) | 8.2 |
| 4 | 4 | 0.81(0.41) | 12.64(0.39) | 520(125) | 1.8 |

The common direction rises above light where the box turns from cold to hot, more so for larger s: at most 2.6, 3.6, 26 times light for s = 2, 3, 4; at β = 4 it is back at 1.2, 1.2, 1.8(0.4) times light. The bound |Q_s'| ≤ 2s((e^{Q_s}−1)Cov(S(0),S(s/2)))^{1/2} that follows from the variance step of Proposition 11 holds at all 34 points at which it could be tested. The boxes are small; this illustrates Theorem 12 and proves nothing.

### H.4b The same with infinite time and the vacuum part removed

**Setting.** s, t, ℓ are even, 2s ≤ t < ℓ. In the box s×t×(2s)² axis 1 has the length s and axis 0 the length t. N_{s,t}(β) = Z(s×t×(2s)²)/μ_t^s, where μ_n is the top eigenvalue of the transfer matrix on the spatial torus n×(2s)²; so N_{s,2s} = N_s. U = s×(2s)² is the spatial torus of the axes 1, 2, 3. With infinite time along axis 0 let λ_0 = μ_s > λ_1 ≥ … be the eigenvalues of its transfer matrix, r_i = λ_i/λ_0, S(n;U) = Σ_{i≥1}r_i^n. o_j(τ) = the sum of the (2s)² cell energies in time step τ and layer j of axis 1. The response of the common direction across the box is
 R_s(β) = β²Σ_{τ∈Z}Cov_∞(o_0(0),o_{s/2}(τ)), in the vacuum of U.
The vacuum part is removed. (The term τ = 0, both readings in the same time step, is included; the others are sums over states of positive energy.) Light: s³R_s is bounded, → 31.6 (GUIDE, mode sum).

**Theorem 16. PROVED.** There are absolute constants c > 0 and s_0 such that for all even s ≥ s_0, t ≥ 2s and ℓ ≥ 60 t log ℓ there is a coupling β with 1.01 ≤ N_{s,ℓ}(β) ≤ 1.08 at which
 (A) a box that is shorter by a factor of order log ℓ is hotter: N_{s,t} > 1.08 or N_{s,2t} > 1.08; or
 (B) s³R_s ≥ c·(s/ℓ)·(log ℓ)^{-2}.
 With t = 2s one can take ℓ of order s log s, and (B) says: light's rate s^{-3}, up to a constant and (log s)³.
*Proof.* 1. *Along axis 1.* Proposition 11 holds for the torus ℓ×(2s)²: with cos²θ = 1/N_{s,ℓ} and c = β²Cov(S_1(0),S_1(s/2)), S_1(j) = Σ_{τ mod ℓ}o_j(τ), covariance in the box s×ℓ×(2s)², one has |dθ/d log β| ≤ (s/2)c^{1/2}. As in Theorem 12 (a), N_{s,ℓ} ≤ e^{24βs²ℓ} ≤ 1.01 for β ≤ c/(s²ℓ), and the lines Q_2, Q_3 of length 2s give N_{s,ℓ} ≥ 1+2(1−2C_βs³/β) ≥ 2.5 at β = Cs³ (Step 1 of Theorem 1 with their own axis as axis 1 does not see the length ℓ). θ has to grow from 0.1 to 0.2756 within a length ≤ C log ℓ of log β. So some β ≤ Cs³ with 1.01 ≤ N_{s,ℓ} ≤ 1.08 has c ≥ c_1/(s log ℓ)².
 2. *If (A) fails, U settles within the time t.* Let e(n) = log μ_n. The box s×t×(2s)², read along both axes, gives s e(t)+log N_{s,t} = t e(s)+log(1+S(t;U)). e(n)/n does not increase with n, because (Σ_iν_i^n)^{1/n} does not; let ē be its limit. Then e(s) ≥ sē. By the comparison of two side lengths (G1) in opus56-free-e.md §4.4 (three lines; re-derived), e(t)−tē ≤ t^{-1}log(1+S(t;2t×(2s)²)), and S(t;2t×(2s)²) ≤ (N_{s,2t}−1)^{t/s} since t ≥ s. So
 log(1+S(t;U)) ≤ s(e(t)−tē)+log N_{s,t} ≤ (s/t)log(1+(N_{s,2t}−1)^{t/s})+log N_{s,t} ≤ ½·0.08²+log 1.08 < 0.081, S(t;U) < ½.
 Hence W := S(ℓ/2−1;U) ≤ S(t;U)^{(ℓ/2-1)/t} ≤ 2^{1−30 log ℓ} ≤ 2ℓ^{-20}.
 3. *Along axis 0.* By translation c = ℓβ²Σ_{τ mod ℓ}Cov(o_0(0),o_{s/2}(τ)). Let b = 48s², so 0 ≤ o_j ≤ b (12 per cell). Claim: if W ≤ ½ then
 (25) |Σ_{τ mod ℓ}Cov(o_0(0),o_{s/2}(τ)) − Σ_{τ∈Z}Cov_∞(o_0(0),o_{s/2}(τ))| ≤ 8ℓb²W.
 The kernels of T with one insertion o_j, or with both in the same step, lie pointwise between 0 and bT, b²T; so the operators have norm ≤ bλ_0, b²λ_0. For |τ| ≤ ℓ/2 split off the vacuum in the trace on the longer of the two arcs: the finite expectation of o_0(0)o_{s/2}(τ) is (E_∞[o_0(0)o_{s/2}(τ)]+x)/(1+y) with |x| ≤ b²W, 0 ≤ y ≤ W; the same for one insertion, with b. So each covariance changes by at most 6b²W. The terms |τ| ≥ ℓ/2 of the infinite sum are at most 2b²r_1^{ℓ/2-1}/(1−r_1) ≤ 2ℓb²W, because r_1^{ℓ/2-1} ≤ ½ gives 1−r_1 ≥ 1/ℓ.
 With β ≤ Cs³ the error in c is ≤ β²·8ℓ²b²W ≤ Cℓ^{-8}, less than half of c_1/(s log ℓ)² for s ≥ s_0. So ℓR_s ≥ ½c_1/(s log ℓ)². ∎
 *Checks (GUIDE).* check_infinite_time.py: (25) on 1500 random positive kernels, largest quotient 0.07 against the proved 8. check_two_readings.c: steps 1 and 3 in the two-dimensional Ising model, where both transfer matrices can be solved exactly (tori 4×8, 4×12, 6×12, 29 couplings each): the left side of (23) from the short axis is at most 0.87 times the right side from the long axis. check_settling.c: step 2 in the same model, exact, largest quotient 0.995.

**Corollary 17 (uniform gain at infinite time). PROVED.** Let K, δ > 0 and suppose that with some function m(β) ≥ 1, no matter how fast it grows,
 (26) s³R_s(β) ≤ K(m(β)/s)^δ for all β > 0 and all even s ≥ m(β).
Then for every integer A ≥ 2 and all even s ≥ s_0(A) there are ℓ ≤ CAs log s and a coupling at which the box s×ℓ×(2s)² is just turning cold, 1.01 ≤ N_{s,ℓ} ≤ 1.08, and
 either m(β) ≥ c(A,K,δ)·s·(log s)^{-3/δ}, or one of the shorter boxes, of length As or 2As, is hotter: N_{s,As} > 1.08 or N_{s,2As} > 1.08.
*Proof.* Theorem 16 with t = As and the least even ℓ ≥ 60t log ℓ. ∎
 *What (A) means (ARGUED).* For a gas of particles or of closed strings N_{s,t}−1 grows in proportion to t, so the longer box is the hotter one. (A) says that the box is excited by something that fills it in all four directions, with weight e^{-const·t}: a second phase whose free energy comes close. No argument of this kind can remove it: a law whose second phase comes close without becoming the vacuum has cold long boxes and a small R_s at every coupling. For the actual field I know of no proof that this does not happen (GUIDE: published simulations show no such transition for this action).

### H.5 The estimate on this direction that would end in the gap

**Statement 15. PROVED given two results of the record. A criterion, so it does not count as a result**; in substance on file (row 708, Theorem TR and Corollary TR1), here with the two-point function of the common direction in the hypothesis. Inputs, with Q_s = 2log Z(s×(2s)³)−log Z((2s)⁴) and Φ(D) = 16log Z(D⁴)−log Z((2D)⁴): (OB) Q_s ≤ log(7/6) for one s ≥ 4 gives Φ(256s) ≤ 1/100 (re-derived in 2667 §1.1), and Φ(D) ≤ 1/100, hence N_D−1 ≤ 0.0101, gives a gap ≥ 0.06/D on every spatial torus with sides ≥ 2D (Proposition G, opus56-free-e.md §4.4); (SC) Φ(D) ≤ 1/100 for β ≤ 17/20 and every D ≥ 22 (row 2456; checked in stopped-lines-review-a.md §1.3).
 *Let β_1 > 17/20 and K = sup{s²Cov(S(0),S(s/2)) in s×(2s)³ : s ≥ 22 even, 17/20 ≤ β ≤ β_1, N_s(β) ≤ 1.08} < ∞. Then there is a gap at every β ≤ β_1, at least c·256^{-(β_1-0.85)K^{1/2}/0.35}.*
*Proof.* Φ(D) is a sum of nonnegative doublings of one axis at a time, the last of which is Q_D. So Φ(D) ≤ 1/100 gives N_D ≤ e^{Q_D} ≤ e^{1/100}, θ_D ≤ 0.1003. By (23), |dθ_D/dβ| ≤ ½K^{1/2} as long as N_D ≤ 1.08, i.e. θ_D ≤ 0.2756. So N_D ≤ 1.08 on the next 0.35/K^{1/2} in β, hence Q_D ≤ 2log 1.08 < log(7/6) there, and (OB) gives Φ(256D) ≤ 1/100. Repeat with 256D, starting from D = 22 at 17/20. ∎
 So light's own rate, with any constant, at EVERY coupling from 0.85 to 4 would give the gap at β = 4. (A gain (24) at every coupling of this interval, with a start that is bounded there, is a special case. So the extra factor is not needed; what is needed is the whole interval.) Known are the rate O(s²) for c_s instead of O(s^{-2}) at most couplings (Lemma 8.1; four powers short), and at almost every β in infinite volume the exponent 4 instead of 8 (H.2). For three free photons with inverse coupling β, Q_s'(β) = 9/(2β) in every box; for the actual field at fixed s and β → ∞ it is (1+o(1))·3/(2β), for photons with a universal coupling 0 (2667, Theorem E, sum of the six responses).
 The hypothesis cannot be had from arguments that hold for all neighbouring actions, because some of them have a critical coupling (SU(2) with an adjoint term has a first-order line with an end point: GUIDE, published simulations; the record's K7), and at a critical coupling it fails.

### H.6 What was tried in this pass and failed

 1. **FAILED:** the exponent 4 → 8 at almost every coupling, by convexity. The convexity argument stops at 4, because the variance of a block is never below order ℓ⁴. ARGUED: no soft argument can go beyond 8, because in U(1) above its transition S keeps a nonzero share of light on whole intervals of β.
 2. **FAILED in full, done up to one alternative (H.4b):** Theorem 12 for infinite time with the vacuum part removed. The lower bound in (23) comes from diagonal elements of D. By an exchange of axes they are correlations in space for the other time direction, but in a box with two nearly degenerate vacua they are constant in every direction, and I found no way to exclude such a box.
 3. **FAILED:** a bound for the scalar summed over all scales from the bounded finite-volume free energy, with scale in place of coupling. The finite-size second derivative has no sign for two-point functions. The record has the three-point version (budget of the trace, row 2456); there the gap is equivalent to the budget being used up, a lower bound on the trace.
 4. **Dropped as a duplicate:** the response of a box to a weak boundary field, whose coupling runs at first order (README item 30).
 5. **Not attempted:** a larger strong-coupling range than β ≤ 0.85. It says nothing about β = 4.

## G. Hostile reading

### Second pass (section H)

**First step that does not follow, for the question as posed.** From "a gain uniform in β can begin only where the boxes turn cold" to anything about ONE coupling. At β = 4 alone nothing is proved in either direction. Theorem 12 gives for every size s SOME coupling in the window where the box turns from cold to hot, and does not say which. Proposition 9 says that a gain at β = 4 alone would be compatible with a photon; it does not say that the gain is false there.

**Second step that does not follow.** From periodic boxes to infinite time without an alternative. c_s contains what is constant in time in the periodic box; the next step named by 2753 asks for the response without that constant. For it Theorem 16 and Corollary 17 leave alternative (A), and I cannot exclude it for the actual field.

**Third step that does not follow.** From "not faster than light at some coupling per size" to the target of H.5, "never slower than light at any coupling". Theorem 12 is a lower bound for the common direction. The gap needs an upper bound, and for that this pass has nothing at a fixed coupling beyond 2753 (393).

**Report of the referee of this pass** (one fresh subagent; it saw statements and proofs without my comments; scripts in work/pass2/referee_scratch).
 - Verdict: no failing step in the main line (Lemma 8.1, Proposition 11, Theorem 12, Corollaries 13, 14, Theorem 16, Corollary 17). It re-derived every displayed inequality with its constants, and tested (23) exactly in Z_2 gauge theory (largest quotients 0.954 and 0.713; its program also printed one value 2.42, at s = 6, β = 0.05, where N_s−1 = 10^{-15}: that was rounding, with 60 digits the value is 0.135, work/pass2/check_referee_value.py) and (18) in two models.
 - First displayed inequality wrong as written: (22), for κ_1 < v ≤ 1, where the block has side 0. Repaired: v ≤ κ_1.
 - First argument that did not close: "for small s enlarge C" in Theorem 12 (a) was circular at s = 2. Repaired with C_β.
 - Words larger than the formulas, corrected: "positive energies only" (R_s contains the term τ = 0), "light's share" (it is light's rate up to a constant, which is small), "longer than for light"; the citations of (OB) and (SC); the hypotheses κ ≥ 0, s ≥ 4 and reflection positivity of the states.
 - Its most important remark: with a bounded start, (24) is false for a simple reason, weak coupling at fixed s, so my first version of Corollary 13 ("a uniform gain excludes cold boxes and confinement") was misleading. The text now says this, and the main statement is Corollary 14, where m(β) is arbitrary.
 - NOT seen by the referee: step 2 of Theorem 16 and its alternative (A) in the present form (a shorter box is hotter; before, "U needs a long time to settle"), Corollary 17 in the present form (arbitrary m(β)), and the sentence on C_β. I wrote them after the report. Step 2 was tested exactly in the two-dimensional Ising model (check_settling.c, largest quotient 0.995).

**What a referee should press on now.**
 1. The constant. Theorem 12 (c) gives 0.08/(log s)² where light has 61.7. It fixes the exponent, not the size. So it refutes a gain by a fixed factor per doubling over many doublings, not a direction that is, say, 1000 times weaker than light at every scale.
 2. Is (24) a fair form of the wanted gain? It uses the boxes s×(2s)³ with time s, and light measured in the same boxes. The estimates of 2753 are stated for all rectangular periods ≥ 4 (§76), so a gain "for boxes of every size" includes them.
 3. Theorem 12 uses only general facts: T ≥ 0, a simple top eigenvalue, reflection positivity in one spatial axis, E S_p ≤ C/β. So it is no information about SU(2). It is information about β.
 4. The logarithm in Theorem 12 (c) comes from the trivial bounds cs^{-3} ≤ β ≤ Cs³ for the window. ARGUED: with asymptotic freedom the window has length O(1) in β, and the common direction there exceeds light by a factor of order β²; the table in H.4 is consistent with an excess (GUIDE).
 5. Theorem 8 is soft: it holds for every action with reflection positivity in site planes, and reaches at most half of light's exponent.
 6. Statement 15 is a criterion and rests on (SC), (OB), which I did not prove; I read their statements and the reports on them.
 7. Proposition 9 is one more law. It is used only to explain why the one-coupling target cannot be sufficient.

### Hostile reading of the first pass (sections A to F)

**First step that does not follow, for the question as posed.** The step from Corollaries 3, 5, 5' and Theorem 6 to "no estimate of the kind in question can hold for the actual field". What is refuted is the alternative "uniformly in β", with a start that is o(β^{1/60}) (proved here), or at most β^{(1-ε)/6} (given four statements of 2753), or below the physical scale (given the release, for its reading of θ, and for a gain between any two later scales). At one coupling, β = 4 for example, nothing is refuted: a repeating gain there may well be true, and it is implied by the gap at that coupling.

**How far from order-one couplings the theorem is.** The statements are about β → ∞. With the constants as proved, the range M_0 ≤ M ≤ β^{1/60}/80 in (14) is empty unless β ≥ (80M_0)^{60} ≥ 10^{114}. I made no attempt to optimise this. It suffices to refute a claim made for all large β with fixed constants, and it says nothing numerical about any coupling used in practice.

**Report of the outside referee** (one fresh subagent, which saw sections A–D without the log and without my opinion; scripts in work/referee_scratch).
 - Theorem 1, Proposition 2 with (15), (16), Corollary 3: correct as stated. It re-derived steps 1–7, tested (3), (5), (6), (8), (11) and the field equation numerically, and tested (A2) by its own Monte Carlo.
 - Theorem 4, Corollary 5: correct given the statements of 2753, after small repairs. It did not check the proofs of those statements.
 - First inference it found not covered by its citation: the free asymptotics needed second differences of the remainder of G. First equation wrong as written: "P_0(T_L+ΣE_l) = P_0V_a" holds only up to a constant. Also: no-atom remark for Φ, class of states in Corollary 5, m < d_0 in (16), sup version for W, the role of (113), and the missing words "given the four statements". All of these are repaired in the text above; none changes a statement about the field.
 - NOT seen by the referee: Propositions 2' and 7, Corollary 5', Theorem 6, section F. They were written or changed after the text was handed over, or left out to keep the report on the main result.

**Weak points that remain, in order.**
 1. Theorem 4 and everything from m_0 = β^{(1-ε)/6} on need (131), (132), (396) and §28.5 of 2753. I re-derived them (log [11], [16]), but no third person has. That the E_l are the same for all terminal radii is read off from the construction, not quoted.
 2. Theorem 6 takes the release's statements at face value, and concerns the lattice reading of θ. That this is the common direction of the plaquette energies is ARGUED. It also needs the gain between any two scales after the start, not only from the start.
 3. (Partly closed by the second pass: Theorem 12 and Corollary 14, periodic boxes, a lower bound at the physical scale for some coupling per size.) Between β^{1/6} and the physical scale there is no two-sided bound here. That the common direction loses less than light there is ARGUED (perturbation theory), and for θ at short physical distance PROVED given the release.
 4. "Gain" is taken in three forms: low-energy mass G, time correlation without plateau, energy-weighted mass at fixed p. Another functional of the common direction would need its own line, from Theorem 1 or 4 and its value for light.

RESULT: PARTIAL (new statements on the common direction of the plaquette energies of the actual SU(2) Wilson field: (I) second pass, Theorem 12 with Corollary 14: for every even s there is a coupling at which the box s×(2s)³ is just turning from cold to hot and the common direction still falls no faster than light over the distance s/2, up to a constant and (log s)², so a loss larger than light's by a fixed factor per doubling, uniform in β, can begin only at the correlation length, up to a power of its logarithm; the same at infinite time with the vacuum part removed, unless a shorter box is hotter than a longer one, as when a second phase comes close (Theorem 16, Corollary 17); (II) the couplings at which this direction can carry the 1/k² left open in (393) form a set of dimension ≤ 1/3 (Theorem 8); (III) first pass, infinite time: the uniform gain is false for every start o(β^{1/60}), and given four statements of 2753 also from the author's own start β^{(1-ε)/6} (Corollaries 3, 5, 5'); at one coupling such as β = 4 the question stays OPEN, and a gain there alone would be compatible with a photon (Proposition 9)) — next step: drop the gain and try to prove that the common direction is never slower than light by more than a fixed factor at EVERY coupling between 0.85 and 4, in the form sup s²Cov(S(0),S(s/2)) < ∞ of Statement 15, because that is the estimate on this direction that ends in the gap at β = 4.

## The author's note on stopping

STOP (30 December 2026, end of the second pass; details in attack.md)

Why I stop: the gain asked for is not proved, and I judge that more work here will not get further. What was proved says that the target has to be changed.

1. "Uniformly in beta". For every box size there is a coupling at which the box is just turning from cold to hot, and there the common direction still falls no faster than light across the box, up to a constant and a squared logarithm (Theorem 12). So a loss larger than light's by a fixed factor per doubling, uniform in beta, can begin only at the correlation length, up to a power of its logarithm (Corollary 14). From the starting scale named in row 2753 it is false, given four statements of that row that I re-derived (first pass, Corollaries 5, 5'); from any start below beta^(1/60) it is false without them (Corollary 3). At infinite time with the vacuum part removed one alternative is left open: a second phase that comes close (Theorem 16, Corollary 17).

2. "At one coupling, beta = 4". Open; nothing here decides it. It would also not be enough: the actual field together with an independent photon has the same common direction (Proposition 9).

3. What would give the gap at beta = 4 is a different estimate on the same direction: s^2 Cov(S(0),S(s/2)) bounded in the size s at EVERY coupling between 0.85 and 4 (Statement 15; a criterion, in substance already on file). It says that there is no critical coupling in that range. It fails for neighbouring actions that have one, so a proof must use something that Wilson's action has and they do not. I have no such method.

Review: one fresh referee read the second pass and found no failing step in the main line. It found one wrong inequality, one circular choice of a constant and several sentences that claimed too much; all are repaired. Written after its report, so read only by me: step 2 and alternative (A) of Theorem 16, Corollary 17 in its present form, and the constant C_beta in Theorem 12. Section G of attack.md lists this and the weak points.
