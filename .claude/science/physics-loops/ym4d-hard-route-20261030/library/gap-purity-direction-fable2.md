lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-29T18:46:04Z

# Direction pass on (PUR-io) for SU(2): independent twin of row 1814 (FINISH row 1818)

Started 2026-11-29T06:46:04Z (date -u). Pinned commit 3c8f59682. Worker: Claude Fable 5.2, high effort, Mac mini, no subagents.
Research-stage working state. Nothing here grants status.

**Independence.** `library/gap-purity-direction3-astra62.md` (row 1814) and `library/gap-su2-magsign-astra62.md` (row 1817) are NOT read before Section 5 (the ranking) is written. Section 7 compares afterwards.

## Plan

1. Read the target: `library/gap-purity-crux-card.md` (statement of (PUR-io), filters of its section 3).
2. Read `library/ladders/SU2.md`, `FLOOR.md`, `CONT.md`.
3. Read the RESULT texts of FINISH rows 1779-1817 with their checks (not the two barred files).
4. Write what is established and what is dead (Sections 2 to 4 here).
5. Rank at most three attacks (Section 5). For the top one: exact first lemma with quantifiers and constants, (Q1)-(Q4), U(1) twin, cheapest kill test (Section 6).
6. Compare with row 1814 (Section 7).
7. RESULT line.

Sections are appended as each step finishes.

## 1. Sources read (step 1; written at the time stamp below)

- `library/gap-purity-crux-card.md` in full (target, gate, campaign filter, twin test, pre-filter (Q1)-(Q4)).
- `library/ladders/SU2.md`, `FLOOR.md`, `CONT.md`, `CARRY.md`, `README.md` in full.
- FINISH rows 1779, 1781, 1783-1813, 1815, 1816, 1819: RESULT texts and check verdicts. Row 1706 (my earlier direction pass) RESULT text.
- NOT read: FINISH rows 1814, 1817, 1820, 1821, 1822 and the two barred files. One leak, stated plainly: the S5 line of `ladders/SU2.md` (which the brief told me to read) says that row 1814 proposes a "neutral magnetic sign F" and that Neon row 1820 refuted F as a discriminator in free Maxwell theory. I saw that one line. I did not use it below.
- `library/prior/gap-2don-proofs-read-opus.md` (row 1007), steps A(1)-A(6), B(1)-B(6), step 8: the two posted proofs of the two-dimensional O(N >= 3) gap (Ding, Huang and Yang; OpenAI) and the note on OpenAI's O(4) stiffness flow. FINISH rows 1378, 1380, 1382, 1384 (the 4D port and the five-dimensional sweep).

## 2. What rows 1779-1819 established (step 2)

Labels are those of the rows and their checks. I add none.

**The direct frame, as it was run.** One block step of the BARE Wilson law at beta in [2, 8], exact-marginal block of side 2 or 4, exterior frozen or integrated.

| Line | Outcome | Rows |
|---|---|---|
| S1 (signed response of one flowed frustrated cell on two box sizes) | three rows; reduced to its own open half (EQUIVALENT, check 1809); dropped | 1784, 1797, 1805 |
| S2 (closure plus decrement of an analytic class under the L_c = 4 block) | refuted for alpha_0 <= 3/20; repaired class: bad-only product FAILS, four-cell budget FAILS at y = 1/2; no bound on y' | 1783, 1810, checks 1786, 1813 |
| S3 / FLOOR (a readout with a two-sided decrement and a finite repeat threshold) | PROVED none for straight maps, whole-face kernels, nonlinear means; QC3 with plaquette fits fails; the star readout has floor 1/2 but its decrement is a Jacobian, the same in U(1) and 5D | 1793, 1796, 1799 |
| S2k (positivity duals for the blocked head coupling) | KILLED for finite-range RP plus sum-rule duals | 1787, check 1811 |
| G-k (exterior-integrated gap of the block law) | OPEN; curvature and Bochner methods fail above beta = 17/9; soft-kernel form EQUIVALENT to a gauge-invariant gap | 1812, check 1819 |
| SW (second wells) | Theorem B, Lemma REG, SHEET, ORD-S, ISO-SD PROVED and checked; two certified wells stay unmarked and unabsorbed | 1794, 1801, 1804, 1808, checks 1800, 1806, 1807, 1816 |

**Two facts about that record (my reading, ARGUED).**

(F1) *Every statement PROVED in rows 1779-1819 holds for the U(1) twin or for 5D SU(2), or reads only an operation (the adjoint action, simple connectivity) and not the law.* The checks say so line by line: check 1819 ("none reads the group or the dimension"), rows 1801, 1808 ("supporting, not group-reading"), check 1811 (U1-SW vs SU2-COMM "FAILS the twin test"), row 1799 (star decrement "also in U(1) and 5D"). The exceptions are Theorem B and Theorem 2L (false for U(1)): they read pi_1(G) = 0, which 5D SU(2) shares. No proved line of the direct frame reads the dimension.

(F2) *The bare Wilson law at beta in [2, 8] is not on the trajectory.* (PUR-io) is a statement at beta_K above 2^2800 on a box of at least 2^70 sites per side. A fact about the Wilson law at beta in [2, 8] enters (PUR-io) only through a transport from beta_K to it. The record has two transports. The first is exact-marginal blocking, which is exact for partition-function ratios (row 1751, check 1752), but its image is not a Wilson law: it needs the full blocked law after every weak step down from beta_K (how many depends on a proved threshold y_a, check 1752; FLOOR: one bare step has threshold 2^(2^41), row 1770; no repeat threshold in the families tried). The second is a carry in K (ladder CARRY), which compares two cutoffs on a box inside the account's range and has no admitted pair with a real displacement yet (checks 1737, 1756). So each order-one result of rows 1779-1819 is a statement about a law that the chain cannot yet reach. This is the (Q2) failure of the pre-filter in a new form: the key step is at an order-one coupling, but of the wrong law.

**Consequence for the frame question.** The direct frame was the right correction to the large-N route. As run, it has two independent open parametric problems (a weak step with explicit constants and a moderate threshold; an order-one step with a spectral gap), and solving both still leaves the dimension unread. I do not rank a fourth S1/S2 row.

## 3. Frame analysis (step 3)

Repo search for this section (rule 0a): `library/open-core.md` has no line on any item below (grep for Bhanot, terminal, rate-free, UNIV-K, every beta: 0 hits). The matches are in the gap files and FINISH rows cited at each item. **Nothing in this section is new as a statement.** What is mine is the reading of rows 1779-1819 against it.

### 3.1 Purity is a ratio, so "order-one coupling" cannot mean a bare law (PROVED on file)

Purity is Z_0(2u)/Z_0(u)^2 with Z_0(t) = tr(P_0 T^t) (crux card section 1). An exact-marginal block map with a site-product normalisation that tiles both tori leaves the ratio unchanged (row 1751, carry X; check 1752 HOLDS; row 1468 Lemma TW). `library/gap-seed-solve-fable.md` L166-L172 adds the converse warning: purity is a function of the unnormalised masses, so no property of the normalised blocked measures (Poincare, log-Sobolev, covariance decay) defines a class that controls it.

Consequence. For (PUR-io) the law "at order-one coupling" is the image of the Wilson law at beta_K after the scales between the cutoff and the physical size are integrated. It is never the Wilson law at beta in [2, 8]. This is (F2) of Section 2.

### 3.2 Test K7 is missing from ladder SU2, and it explains the pattern of rows 1779-1819 (ARGUED)

K7 is on file since row 669 (`library/gap-skeleton-max-b.md` L134) and is called "the sharpest test" in row 708 (`library/gap-mid-max.md` L48): the one-plaquette weight exp(beta_F x + beta_A (4 x^2 - 1)/3), x = (1/2) tr U_p, on its first-order line, which ends near (beta_F, beta_A) = (1.5, 0.9) (Bhanot and Creutz; RECALLED numerics there, GUIDE, no theorem). On that line two phases coexist, so on a large periodic box the neutral thermal sum is at least 1 - o(1) and purity is at most about 1/2 < 457/625.

The K7 law is SU(2), four-dimensional, reflection positive for beta_A >= 0, simply connected, with a finite centre, and it has the same one-loop coefficient on its own weak-coupling trajectory. So:

- (K7-a) A volume-uniform statement about a bare order-one SU(2) law that would give purity near 1, proved from {SU(2), d = 4, reflection positivity, chessboard, pi_1 = 0, the centre} alone, is false. The order-one rung must read the Wilson weight through numbers (a certificate). Structure cannot close it.
- (K7-b) Grep: none of the sixteen files of rows 1779-1813 names K7, Bhanot, a mixed action or beta_A (count 0 in each: rows 1779, 1781, 1783, 1784, 1787, 1793, 1794, 1796, 1797, 1799, 1801, 1804, 1805, 1808, 1810, 1812). The ladder's twin test (`ladders/README.md`) asks only for U(1) and 5D.
- (K7-c) The proved order-one lemmas are consistent with (K7-a). SHEET needs beta >= 2 through numbers (y_20 = 1/53), and the K7 line has beta_F <= 1.5: it breaks there by its numbers, as it must. INT-GAUGE, BLOCH-GAP and FRUST-BG of row 1812 use no number of the weight; I expect them to hold verbatim on the K7 line (GUESSED, not checked), so they cannot be steps towards a gap. The methods that failed above beta = 17/9 (Bakry-Emery, Bochner) are the structural ones.
- (K7-d) (PUR-io) on the K7 trajectory (beta_A fixed, beta_F,K to infinity) is expected to be as true as on the Wilson trajectory (the transition is a lattice artefact; GUESSED, standard universality). So the target is universal and the bare order-one rung is not. A route that passes through bare order-one Wilson laws (continuation in beta on a fixed lattice: Theorem TR of row 708, ladder CONT; or "Wilson at [2, 8] as the terminal law") proves a universal statement through a non-universal accident of the Wilson axis. A route that stays on the trajectory does not meet K7 at all.

Recommendation to the lead (I do not edit the ladder): add K7 to the twin test of `ladders/README.md` for every rung at order-one bare coupling.

### 3.3 What a carry is for: it makes a crude theorem enough (ARGUED; the frame is H1 of `library/gap-skeleton.md` L250-L258)

(PUR-io) at beta_K with a fixed physical l needs a gap of at least about 12,000/(l L^K) in lattice units (row 1672, GUESSED there). That is the asymptotic-freedom rate to a constant factor. So a proof of "the Wilson SU(2) lattice law has a gap at every beta, with some rate" would NOT give (PUR-io). The two-dimensional O(N) theorems of 2026 have exactly that crude shape (row 1007: every beta, constants "may deteriorate"), and the sharp rate there came from separate papers.

The frame H1 of `gap-skeleton.md` removes this demand. Write the fine law as its exact terminal marginal at the account's last scale (coupling at most gamma_H, physical spacing fixed). Then every cutoff gives one element of a family "with a compact fiber, a fixed small coupling and bounds that do not depend on K" (L258). The physical size l is ours to choose (crux card: "one l with 1024 | l"). So on that family a gap with ANY rate is enough: choose l after the rate.

Two consequences for the filters.
- (Q4) changes. In the band there is no loss per scale to hold inside log(625/457) over a number of scales that grows with K. The number of scales between the terminal spacing and l is finite and does not depend on K. The budget is spent once, by the choice of l.
- The carry needed is weaker than ladder CARRY's target. Lemma ONE-K (row 916) moves a seed from one cutoff K_0 to every finer one and needs (UNIV-K) with summable errors eps_K <= C_U l^4 q^K (row 1332, (A1)). H1 needs no comparison between two cutoffs and no rate: only membership of every cutoff's terminal masses in one K-free class. The price is that the seed is then a statement on a class, not one finite inequality.

Limits, stated plainly. H1 is on file with two nodes marked "not routine": C6 (the terminal representation; the account has it for the all-small-field label only, and warns that "A pointwise polymer logarithm cannot replace that history representation without an exact common integral formula", Y 2404-2406 as quoted at `gap-skeleton.md` L254) and C7. The terminal coupling has no moderate value (gamma_H has no value, row 837; FL1: Y_H >= e^236). So the class sits at very weak coupling and its correlation length is astronomically large in terminal units. H1 does not shorten the band. It only makes the band a K-free problem where crude methods are admissible.

### 3.4 Answer to the frame question (ARGUED)

| Option of the brief | Verdict | Reason |
|---|---|---|
| Direct SU(2) attack on the bare Wilson law at beta in [2, 8] | Not the right frame as run. Park S1, S2, S3; keep G-k only in certificate form | (F1): nothing proved reads the dimension. (F2), 3.1: the law is off the trajectory. 3.2: the rung is non-universal and needs numbers |
| A carry in K, in the rate form of ladder CARRY / (UNIV-K) | Not in that form | It asks more than (PUR-io) needs (3.3) and three rungs were vacuous (checks 1737, 1756) |
| The release's own constants (FLOOR) | Not the crux | A moderate threshold shortens the weak part. No tested family has a repeat threshold (rows 1793, 1796, 1799). It reads nothing at order one |
| Something else | The terminal-class frame H1 in mass form (Section 5), with the band as a K-free class statement | It is the only frame in which an order-one result about a law can be consumed by (PUR-io), and in which a crude gap is enough |

The band itself (from the terminal coupling to disorder) has no engine in any frame. Section 4 says why I could not supply one.

## 4. What I tried for a band engine, and where each stopped (step 4; closed reasoning, then grep)

Each line is an idea I derived in this pass, the file match found after, and its stop. None is new.

| Idea | On file | Stops at |
|---|---|---|
| A continuous twist with a bracket, as in OpenAI's two-dimensional proof (row 1007 B(2)): Schrodinger-functional abelian boundary holonomy eta, Z(pi)/Z(0) = (1 - x)/(1 + x) with x the weight of the electric-flux sector | Q6 of `gap-phys-seed.md` L202; rows 1011, 1013 (Lemma CEN, Lemma FR, (N1)-(N3)); row 1380 Theorem C1 | The flux half only; P_0 projects that half out, so the consumer does not read it. Link symmetries are central (Lemma CEN), so no symmetric twist has a bracket |
| Corner variables (left and right Haar invariance per link) as an auxiliary gauge field | row 1380 Lemma SP, Theorem C1 | Its classes are site-local; no sum over scales |
| Monotony in beta at a fixed lattice: d/dbeta log purity = 12 n^3 u (P_(2u) - P_u), so purity falls with beta when the plaquette mean is larger on the shorter torus | (D-beta) of row 858; (MONO-Delta) and Proposition MB of `gap-phys-seed.md` L350-L360; Lemma 4.2 of row 708 | A Griffiths-type inequality, open for SU(2), true for U(1). It carries impurity towards weak coupling. With Proposition MB it gives a bound, not smallness |
| The band as a differential inequality: -d/dbeta log(gap_i) <= K(beta) for the thermally relevant levels; any finite K on the band is enough given 3.3 | (VIR_K) and Theorem TR of row 708 | Not proved there (three ways failed, its 4.4). As an operator inequality it asks that the vacuum minimise a second operator with another electric-to-magnetic ratio: false by an extensive amount (one line, mine, unchecked). Group-blind forms d m/d beta >= -Phi(m) allow the gap to close at a finite beta, as they must for U(1). The selective half is (NOCRIT), and K7 shows it is weight-specific |
| A step function of the consumer's own readout at two sizes and one cutoff, D_K(n) = -log purity; at weak coupling D = rho^3 (pi^2/8)(1 - 5 g^2/(8 pi^2) + ...) (RECALLED two-loop pressure), so D falls with the size by the commutator vertex and the 4D logarithm; constant for Maxwell; rising in 5D | Class I of `gap-phys-seed.md` L18 (thermal pressure, Casimir free energy); A5 with crux (STEP) of `gap-skeleton-max-b.md` L172-L178; (AF-step) of `gap-crux-exercise2-max.md` L328; row 858 D1 | The signed first step lies inside the account's range (weak side). The band is "no fixed point of the step function", which with the doubling theorem is the seed. Row 858 D1: "each candidate step is as hard as the seed" |
| Soft exclusion of a massless infrared limit | D5 of row 858 (dichotomy) | No theorem lists the gapless phases |
| Finite-size criteria started from the perturbative regime | Theorem S, Corollary S2 (threshold 2^-10); row 1380 | The threshold is a non-perturbative number; the perturbative regime has gap times side of order g^(2/3) |

Structural reason for the stop (ARGUED; the pieces are on file). The only proved all-coupling, one-sided engine in a related model is the bracket of a symmetric twist (two-dimensional O(N), row 1007). A gauge theory has no non-abelian symmetric twist: the symmetries that act on links are central (Lemma CEN of row 1011), and higher-form symmetries are abelian. So the bracket lives only in the dynamical field, and a move that uses it is a dressed move, that is a renormalisation step on typical fields ((N1)-(N3) of row 1011; row 1380's judgement). That returns to the band with no engine. I found no way around this in this pass.

## 5. Ranking (step 5; written before reading rows 1814, 1817, 1820-1822)

Plain statement first. **No attack that I can write crosses the band with a first lemma that passes (Q1)-(Q4).** This repeats the verdict of row 1706 after forty more rows. The ranking below is by decision value for the lane, not by a claim that the top item proves (PUR-io).

| Rank | Attack | Kind | What it decides | Label |
|---|---|---|---|---|
| 1 | **TERM: the terminal-class frame in mass form.** Port from the account one exact common formula for the two purity tori at its last scale, with K-free terminal data. Then the band is the class statement (EB): a gap with any rate on a K-free family | frame-setting port (the UV half), then a restated crux | Whether an order-one result about a law can be consumed at all; whether crude ("every beta, some rate") theorems are admissible; whether ladder CARRY's rate is needed (it is not, if TERM ports) | statement exact; holding in the account GUESSED |
| 2 | **STEP-1: the signed entry step of the consumer's own readout.** Two box sizes at one cutoff inside the account's range: D_K(L n) <= D_K(n) - eta g^4 rho^3, uniform in K | selective probe on the trajectory (weak side) | The first proved line where the commutator and the 4D logarithm fix a sign for the purity readout itself; it is the (Q3) line of every later band step | sign RECALLED from the two-loop pressure; K-uniform proof GUESSED hard |
| 3 | **G-k only as a certificate, with K7 as its first test**, consumed by (VIR_K) of Theorem TR on the band | order-one, bare Wilson | Whether the bare order-one rung has any consumer and any chance (3.2) | GUESSED |

Not ranked: S1, S2, S3 (Section 2); a fourth FLOOR readout family; ladder CARRY in rate form; the large-N ladders (parked, rows 1779, 1781); the flux half (Schrodinger-functional or vortex twists), because P_0 removes it from this consumer.

What would change the ranking. (i) If the reading test of Section 6.5 fails at (k1), rank 1 is not a port; then rank 2 moves up and the UV half goes back to ladder CARRY with the weaker goal of 3.3. (ii) Any one-sided inequality between two sizes at one cutoff that holds at all couplings and is strict for SU(2) in 4D would outrank everything here; I have none.

## 6. The top attack: Lemma TERM, exact statement and tests (step 6)

### 6.1 Setting and notation

Fix the admissible odd block factor L, the calibrated M and g_0 of the release, and beta_K = `betaAt L M K g_0`. For l with 1024 | l and a cutoff K put n = l L^K, u = n/512, and for t in {u, 2u} let T(t) be the periodic lattice (Z/n)^3 x (Z/t) and

  Z_0(K, t) = tr(P_0 T_(beta_K)^t),   purity_K = Z_0(K, 2u) / Z_0(K, u)^2

(crux card section 1; `Purity.lean` L25-L29). A *terminal datum* d is what the account holds at its last scale: a coupling g with g_- <= g <= gamma_H, the local polymer activities and the large-field label weights, each defined on finite sets of coarse cells with no reference to the torus. D_H is the set of all data that satisfy the account's terminal bounds, with the account's constants. For a datum d and a coarse periodic lattice T^c let m_d(T^c) be the mass that the account's formula assigns: the sum over labels of the integral over SU(2)^(links of T^c) of the terminal density built from d, wrapping polymers included.

### 6.2 Lemma TERM (to be ported; holding in the account GUESSED; not proved here)

There are an integer k_H >= 0, a number K_0, and the set D_H above, all fixed by (L, M, g_0) before l is chosen, such that for every l with 1024 | l, every K >= K_0 and both t in {u, 2u}:

- **(T1) exact common formula.** Z_0(K, t) = N_K^(|T(t)|) m_(d_K)(T^c(t)), where T^c(t) is the coarse periodic lattice with space side l L^(k_H) and time side t L^(k_H - K), d_K is ONE datum for both t, and N_K > 0 is ONE number for both t.
- **(T2) K-free membership.** d_K lies in D_H.
- **(T3) the neutral projection passes.** The eight spatial centre translations act on T^c(t) as the same eight centre translations of the coarse links, and m_d already holds their average.

Corollary (one line, PROVED given TERM). |T(2u)| = 2 |T(u)|, so N_K cancels and purity_K = m_(d_K)(T^c(2u)) / m_(d_K)(T^c(u))^2. Hence, with

  **(EB)** there is l with 1024 | l such that m_d(T^c(2u)) / m_d(T^c(u))^2 >= 457/625 for every d in D_H,

TERM and (EB) give `passingCutoffs L M g_0 l` containing every K >= K_0, so (PUR-io) holds.

Order of choice: (L, M, g_0); then gamma_H, g_-, k_H, K_0 and the constants in D_H; then l (in (EB)); then K. No numeric constant is new: all are the account's. The only arithmetic is 1024 | l, which makes u and 2u integers and both tori tiled by blocks of side L^(K - k_H).

Remarks.
1. The class is defined on DATA, not on densities within two-sided bounds. A class of density pairs with a per-site slack cannot hold purity: rescale the 2u-masses by c and purity changes by c (`gap-seed-solve-fable.md` L166-L172). This is why (T1) asks for one datum and one formula on both tori. The account's own warning (Y 2404-2406, quoted at `gap-skeleton.md` L254) is about exactly this.
2. On file: H1 with nodes C6 and C7 of `gap-skeleton.md` L250-L258; Lemma TW of row 1468; carry X of row 1751. TERM is C6 in mass form on the two purity tori, without sources. I found no statement of it for the purity tori, and no use of it to drop the rate in (A1). I do not call it new.
3. (EB) may be false for a D_H that is too large (a datum allowed by the bounds but not reached from Wilson could sit in another phase). Then proved properties of reached data (reflection positivity inherited by the masses, exact lattice symmetries) are added to D_H. This is a real risk, not a formality.

### 6.3 Not equivalent to the target; what it is not

TERM is the ultraviolet half and says nothing about the infrared: it holds or fails with the account, whatever the gap. So it is not equivalent to (PUR-io). (EB) is the crux in K-free form; it implies (PUR-io) given TERM and is not weaker. **I do not count the pair as progress on the crux.** What TERM changes is which evidence can be consumed: after it, a theorem "gap with some rate for every datum in D_H" is enough, and before it even a full every-beta gap for bare Wilson is not (3.3).

### 6.4 (Q1)-(Q4) and the twins

- **(Q1) Two laws.** TERM: the fine Wilson law at beta_K and its exact terminal marginal, on two tori (four objects, one datum). (EB): the two tori of one datum.
- **(Q2) Scale of the key step.** TERM: coupling at most gamma_H, small; the small parameter is the account's. This is NOT a step at order-one coupling. By the pre-filter, TERM is therefore not an input to the purity bound; it is the port that the inputs need. (EB): the coupling becomes of order one inside the infrared of the class and nothing replaces the small parameter. OPEN.
- **(Q3) The sign line.** TERM has none: it is an identity plus membership. (EB) has no proof line yet. The first sign line I can write for the readout is rank 2: d D/d log n = -rho^3 (55/(768 pi^2)) g^4 at weak coupling, from the two-loop pressure coefficient -5 g^2/(8 pi^2) (the commutator vertices) times the running 11 g^4/(12 pi^2) (the 4D logarithm). RECALLED, not derived here.
- **(Q4) Loss.** TERM: exact, no loss. (EB): no loss per scale; the budget log(625/457) is spent once by the choice of l; it holds the whole neutral sum, because the masses are the consumer's own traces.
- **U(1) twin.** TERM holds verbatim for any group and dimension in which the same ultraviolet account exists (for weak compact U(1) in 4D the coupling does not run and the terminal datum is the bare one: TERM is trivial). So TERM reads nothing; it is supporting. (EB) is false for weak 4D compact U(1) (massless photon; Guth, Frohlich and Spencer, RECALLED) and for 5D SU(2) at weak coupling (GUIDE), and true for 3D compact U(1) at every coupling (Gopfert and Mack, RECALLED): the pattern (Q3) asks. STEP-1's twin: for Maxwell D is constant in n up to lattice artefacts (the photon pressure does not depend on the coupling); in 5D SU(2) the sign reverses.
- **K7.** (EB) concerns data at coupling at most gamma_H, far from the K7 line; TERM for the K7 trajectory would be the same lemma. The frame is universal (3.2 (K7-d)).

### 6.5 The cheapest test that would kill it

A reading test, one lane of about two hours (a bulk reader, then one Opus pass on the digest), no computation. Read the account's last-scale representation (start from Y 97942-97944, Y 98082-98089, Y 2404-2406 as cited in `gap-skeleton.md` L153, L254, and the Lean release's terminal statements) and answer four questions with line ranges:

- (k1) Is there one exact integral formula for the partition function at the last scale, with one site-product normalisation, valid on every periodic box that the blocks tile, including the sum over large-field labels? (The account warns that a pointwise polymer logarithm is not such a formula.)
- (k2) Are its constants independent of the box, for boxes whose time side is 1/512 of the space side?
- (k3) Do the spatial centre translations commute with the block map (odd L, straight averaged paths), so that P_0 passes to the coarse lattice?
- (k4) Is the last scale at a K-free physical spacing along `betaAt` (first passage at a reference coupling g <= gamma_H)?

TERM dies as a port at the first "no". (k1) is the most likely place. If (k1)-(k4) are "yes", TERM is a citation plus the one-line corollary, and the lane's target becomes (EB).

Cheapest test of rank 2 (if run): by hand, the sign of the order g^2 term of D on a periodic box with the neutral projection at g^2 rho << 1 (lattice perturbation theory at one loop for the free energy difference of the two tori, zero modes included). A positive sign kills STEP-1.

Cheapest test of rank 3: state the proposed G-k certificate, then evaluate its criterion in floats on the K7 line at (beta_F, beta_A) near (1.5, 0.9). It must fail there. If it passes, the criterion does not imply a gap.

## 7. Comparison with row 1814 (read only after Section 6 was on disk)

Read now: FINISH rows 1814, 1817, 1820, 1821, 1822 and `library/gap-purity-direction3-astra62.md` L1-L104 (ranking, G-k section, first lemma (3), its (Q1)-(Q4), the compact twin, (4)-(5)). `library/gap-su2-magsign-astra62.md` (row 1817) does not exist at this commit; rows 1821 and 1822 have no result. So the comparison is with row 1814 and with the RESULT text of Neon row 1820 (unchecked).

**Where the two passes agree (independently).**

| Point | Row 1814 | This pass |
|---|---|---|
| S1 | drop as a proof target; keep its two-period accounting | not ranked (Section 2) |
| G-k | "asks a narrower question about a different law"; "supplies no neutral state count or carry"; kept as a diagnostic, rank 2 | the bare block law is off the trajectory (F2, 3.1); kept only in certificate form, rank 3 |
| What the physical task still needs | "the reached order-one law on the same cutoffs, control of its coarse marginal, and the total weight of the neutral excitations" | the exact terminal marginal with one common formula on both tori, in mass form (Lemma TERM) |
| Normalised measures do not hold purity | the positive-kernel example; the neutral spectator | 3.1, citing `gap-seed-solve-fable.md` L166-L172 |
| A band engine | none: (Q3) "Its sign in (3) remains open"; D_E "open. We have no evidence that bounding them is easier" | none (Section 4) |

**Where they differ.**

- Row 1814's top attack stays on the fine neutral Wilson law at beta_K and reads ONE observable at the physical scale: the magnetic sign F, with the bridge-odds lemma (3) and the rejection test C = E_u[F_0 F_(u/2)] <= 127/4096. It is on the trajectory, so (F2) does not apply to it, and it would be universal under K7. That is its merit against the direct bare frame.
- By its own identity (5), D = D_E + log(1 + C): lemma (3) pays the single term log(1 + C) <= log(33/32) and leaves D_E, the purity defect of the compressed operator P_+ A P_+, which carries the whole neutral sum. So under (Q4) it does not hold the sum. It is a necessary-condition probe with a cheap rejection, not a route.
- Neon row 1820 (unchecked) reports that free massless 4D Maxwell passes the rejection test and all three clauses of (3). If check 1821 confirms this and row 1822 carries it to compact U(1), row 1814's own rule discards the read. My pass predicts this kind of outcome from 3.3: a one-observable correlation at a fixed fraction of the period, with thresholds that do not scale with rho^3 = 512^3, cannot see the difference between a thermal sum of order 10^8 and one below 1/3. (ARGUED; I did not check row 1820.)
- My top item names no observable. It is the port TERM plus two changes to the filters (K7 in the twin test; the budget of (Q4) spent once on a K-free class). Row 1814 does not use K7, does not use the terminal-law frame H1, and keeps "constants before K" bookkeeping at the fine cutoff.
- Row 1814 ranks no carry. I rank the carry first, but in the rate-free mass form, not as ladder CARRY has it.

**Joint reading (ARGUED).** Two independent passes, by different providers, both leave the direct bare order-one frame and both end without a band engine. They disagree on what to do meanwhile: a physical-scale one-observable probe (row 1814) or the frame port (this pass). These do not compete for the same lane. If S5 survives checks 1821-1822, it can run as a probe beside the reading test of 6.5. If S5 is discarded, the lane has no ranked probe on the trajectory except STEP-1.

## 8. Ladder update (for the lead; I edit no ladder)

- `ladders/SU2.md`: S1, S2, S3 stay parked (agrees with row 1814 on S1). G-k: add "certificate form only; first test K7 (the mixed weight on its first-order line must fail the criterion)".
- `ladders/README.md`: add K7 (`gap-mid-max.md` L48) to the twin test for every rung at order-one bare coupling. Sixteen files of rows 1779-1813 have no K7 line (3.2).
- `ladders/CARRY.md`: new rung proposed, **CA-T** = Lemma TERM of 6.2 (rate-free, mass form, on the two purity tori), with the reading test (k1)-(k4) of 6.5 as its first row. It does not need CA2-CA4.
- New ladder entry proposed, **EB**: the band as a K-free class statement (6.2), open, no engine; a theorem "gap with some rate for every datum" is admissible there.
- Probe: STEP-1 (rank 2), hand test of the sign first.

## 9. What is established, what is not

- PROVED in this file: only the one-line corollary of 6.2 (given TERM) and the arithmetic 55/(768 pi^2) = (pi^2/8)(5/(8 pi^2))(11/(12 pi^2)).
- ARGUED: (F1), (F2), 3.2 (K7-a)-(K7-d), 3.3, 3.4, the structural reason in Section 4, the ranking.
- GUESSED: that TERM is a port of the account; that (EB) is true for the account's D_H; that the row 1812 structural lemmas hold on the K7 line; the feasibility of STEP-1.
- RECALLED, not re-derived: the two-loop pressure coefficient, the K7 numerics, Guth, Frohlich and Spencer, Gopfert and Mack.
- Not done: the reading test of 6.5; any numeric job (none was needed; memory pressure was not read); a check of rows 1814 or 1820; a read of `gap-purity-direction3-astra62.md` beyond L104.
- OPEN: the band engine; TERM; (EB); STEP-1; (PUR-io).

Credits. Tadeusz Balaban (the renormalisation group that the account ports). Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text (the account and the Lean release; the terminal representation and its warning Y 2404-2406). OpenAI, and Ding, Huang and Yang (the two-dimensional O(N) proofs, read through row 1007). Bhanot and Creutz (K7). Rows 669, 708, 837, 858, 916, 1007, 1011, 1332, 1380, 1468, 1751 of this lane and their authors as named there; gpt-6.2-astra row 1814 and Gemini 4 Neon row 1820 for the twin.

Ended 2026-11-29T07:17:00Z (date -u). Author only; checked by no one.

RESULT: Row 1818, direction twin, ARGUED (nothing proved beyond a one-line corollary). Frame verdict: the direct attack on the bare Wilson law at beta in [2, 8] is not the right frame as run: nothing it proved reads the dimension, the bare order-one law is off the trajectory because purity is a ratio that exact blocking leaves unchanged, and test K7 (the mixed fundamental-adjoint weight, on file since row 669, absent from all sixteen files of rows 1779-1813) shows that the bare order-one rung is non-universal and can only be closed by a certificate on the weight. A carry in K in the rate form of ladder CARRY asks more than (PUR-io) needs; the release's constants are not the crux. Ranked: (1) Lemma TERM, the terminal-class frame H1 of gap-skeleton.md in mass form: one exact common formula for the two purity tori at the account's last scale with K-free data, after which a gap with ANY rate on that class (EB) suffices because l is free, with a four-question reading test (k1)-(k4) as its cheapest kill; TERM is group-blind and is a port, not progress on the crux. (2) STEP-1, the signed entry step of the consumer's own readout at two sizes and one cutoff (sign recalled from the two-loop pressure; false for Maxwell, reversed in 5D). (3) G-k only as a certificate with K7 as first test. Compared with row 1814: both passes drop S1, both find that G-k is about a different law, both end without a band engine; row 1814's one-observable magnetic sign pays only log(1 + C) of its own identity (5) and Neon row 1820 (unchecked) reports that free Maxwell passes it. OPEN: a band engine (none found; every idea derived here is on file, Section 4), TERM, (EB), STEP-1, (PUR-io).
