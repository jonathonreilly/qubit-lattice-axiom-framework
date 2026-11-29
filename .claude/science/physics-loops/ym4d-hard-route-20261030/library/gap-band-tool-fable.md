lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-29T22:13:54Z

# Band engine for 4D SU(2) at order-one coupling: tool design and first component (row 1832)

Row 1832, `gap-band-tool-fable`. Worker: Claude Fable 5.2, high effort, Mac mini, pinned at commit c24e32f27.
Started 2026-11-29T10:13:54Z (date -u). Author only; nothing here is checked by another model.
Research-stage working state. It grants no status.

Labels: PROVED (argument written here in full), CITED (on file or published, with the place), ARGUED (reasoned, not a proof), GUESSED.

## 0. Log of steps

- Step 0 (10:14Z): read GOAL.md, the FINISH.md header and row 1832. Output file opened.
- Step 1 (10:14Z to 10:29Z, date -u): read the crux card, `ladders/README.md` (K7), `ladders/SU2.md`, check 1831 (`gap-step1-check-opus.md`) in full, my row 1818 (`gap-purity-direction-fable2.md`) in full, and the RESULT texts of FINISH rows 1779-1831. Then the on-file search of Section 1.

## 1. On-file search before any design (rule 0a)

I derived five candidate engines in closed reasoning and then searched `library/gap-*.md` (file counts by `grep -l -i`). All five are on file. None is presented as new below.

| Candidate I derived in this pass | On file at | State there |
|---|---|---|
| Thermal form: at aspect 512 the readout is 512^3 (2 f(T) - f(T/2)/8), f = p/T^4, T = 512/l; the step is the trace anomaly; a rate "eps - 3p >= kappa p" suffices because l is free | `gap-measured-vectors-max.md` L432; `gap-direction7-fable.md` L89; `gap-purity-rh-strategy-fable.md` L158-L159; (ANOM) of row 931; 34 files name the trace anomaly | restatement; no engine |
| Lattice Callan-Symanzik: step in l at fixed K = carry in K minus the beta-integral of the action excess 2<S>_u - <S>_(2u); the group and the dimension enter only through beta_(K+1) - beta_K > 0 | (MONO-Delta) `gap-phys-seed.md` L351; route RB; row 708 4.5 (`gap-mid-max.md` L184); my row 1517 Proposition VOL (`gap-r11-tool-design-fable.md` L112-L145) | "on two boxes it is a block step at order-one coupling, a closed line" |
| Level form: the step is positive when every low level e_i(l) = l E_i(l) grows with l; by Hellmann-Feynman this is electric excess >= magnetic excess per level (virial) | (VIR_K), Theorem TR of row 708; rows 1636-1639 ((E1) band); `gap-agy-seed-approaches-neon.md` L71 | open; three ways failed (row 708 4.4) |
| Stochastic localization with link tilts (a frozen fundamental Higgs field; the posterior of a noisy observation of the links; Nishimori line); Poincare constant <= exp(integral of the posterior covariance norm) | route LT of `gap-crux-exercise2-max.md` L338, L525-L545 (LT1, LT2); row 968 (`gap-avgcurv-max.md`); `gap-afield-a-max.md` L183, L337 | supremum form false; typical-tilt form "open, no supplier" |
| Rigorous step-scaling certificate for a torus-ratio coupling (finite computation plus control of lattice artefacts) | 41 files name step scaling; Class I of `gap-phys-seed.md` L18; A5 (STEP) `gap-skeleton-max-b.md` L172-L178 | "each candidate step is as hard as the seed" (row 858 D1) |

`library/open-core.md`: no entry for any of the five (it holds the existence chain). This is the fifth blind band pass by this model family that returns only on-file engines (rows 1386, 1402, 1517, 1706/1818 before it). I stop blind search here and use the remaining effort on the design and on one component that can be built.

More candidates, derived after the table and also found on file (10:29Z to 10:43Z, date -u):

| Candidate | On file at | State there |
|---|---|---|
| Scale chain with certified order-one block steps and the carry X | my row 1751, `gap-cont-ct4-fable.md` 3.1-3.5 (groups R, W, O, IR; triple (G-k), (S-k), (L-k); end (E)) | designed; (G-k) hit by the certified second wells (rows 1753, 1783, 1804); (W-par) has no explicit-constant step (ladder FLOOR) |
| Entropy form of the step at one cutoff: f(u) = u^3 x(u) falls in u; that is S <= (4/3) E/T with a margin; that is s(eps)/eps^(3/4) non-decreasing | Proposition COOL and the "cooling aspect" step of `gap-direction8-fable.md` L230, L343; (STEP) of row 1386 4.1; (IR-LOSS), (MON-L) of row 1553 | "the seed in steps; no mechanism" |
| Time refinement with Araki-Lieb-Thirring log-majorization as a signed carry in the temporal cutoff | B6 of `gap-constraints-max.md` L265; `gap-dim-carry-fable.md` L140-L160 | "log-majorization, even with equal determinants, fixes no sign for it"; dead by (VAC-SUB) |
| Two-ended interpolation in beta on one lattice by convexity (log X convex would close the band from the two proved ends) | 274 files name interpolation; Route Z; rows 1004 (LYP) | no convexity theorem for the excitation free energy; see 2.6 below for why the sign is the wrong one |

## 2. What a band engine has to be: six requirements (each is on file; the list is the design input)

Notation, fixed for the rest of the file. T_beta is the release's transfer matrix on the spatial cube of side n; P_0 the neutral projection; Z_0(beta; n, t) = tr(P_0 T_beta^t); lambda_0 its top eigenvalue on the neutral sector; 1 + E(t) = Z_0(t)/lambda_0^t = sum_i r_i^t with r_i = lambda_i/lambda_0 in (0, 1]; X(t) = log(1 + E(t)) >= 0 (the carry X of row 1751); D = -log purity = 2 X(u) - X(2u) at u = n/512; h = log(625/457). On the trajectory beta = beta_K, n = l L^K.

- **R1, tight moves only.** D is a difference of two extensive logarithms. A bound on either with a slack per site gives nothing (`gap-seed-solve-fable.md` L166-L172; row 1751 3.1). So each link must be exact on rank-one thermal operators. The tight moves on file are three: spectral positivity in a period (E(s + t) <= E(s) E(t)); the same in a spatial period (the cube criterion, rows 691, 845); exact-marginal blocking (X3 of row 1751). Every other inequality I tried in this pass (bond moving, Araki-Lieb-Thirring, chord and tangent bounds from convexity in beta, Golden-Thompson) has an extensive slack. ARGUED.
- **R2, on the trajectory, or a certificate on the weight.** K7: on the first-order line of the mixed weight, purity is at most about 1/2. So a statement at order-one bare coupling that gives purity near 1 must read the weight through numbers (row 1818 3.2). A statement on the trajectory at fixed physical size does not meet K7: the K7 weight on its own weak-coupling trajectory is in the same class. CITED, ARGUED.
- **R3, where the sign can come from.** On the trajectory the step in the box size at one cutoff is, by the chain rule and a carry in K, the running of the bare coupling times the action excess A = d D/d beta on one lattice ((MONO-Delta), `gap-phys-seed.md` L351). The running beta_(K+1) - beta_K -> (11/(3 pi^2)) log L is in the Lean release (check 1831 A2, `PurIo.lean` L353-L356). It reads the group and the dimension: zero for 4D U(1), reversed for an infrared-free law. The second factor is group-blind in form, and its sign is open: (MONO-Delta) holds for 2D SU(2), holds at both ends for 4D SU(2), is open in the middle, and is false for the ordered Ising model (`gap-phys-seed.md` L355-L373). So a band link need not read the group again, but it must prove this sign and a size. CITED, ARGUED.
  *Correction of my own first draft and of row 1818.* I first wrote here that A >= 0 holds for U(1) by Ginibre's inequality, because period u is period 2u plus a ferromagnetic constraint. That argument is wrong. The constrained 2u-torus carries every plaquette twice, so it is the u-torus at coupling 2 beta, and Ginibre gives only P_(2u)(beta) <= P_u(2 beta). Row 1818 Section 4 (my text) says the inequality is "true for U(1)" and cites (D-beta) of row 858. That citation is about the twist ratio of two flux sectors (`gap-mine858-opus.md` L61), not about two periods. The two-period sign for U(1) is not on file as proved. The Ising counterexample shows that no Griffiths-type argument alone can prove it.
- **R4, a crude rate is enough, but only for a universal function.** If the limit D_inf(l) = lim_K D_K(l) exists (ladder CARRY, (A1)), then (PUR-io) follows from D_inf(l) < h at one l in 1024 N, so from any decay rate, because l is free (row 1818 3.3 said this after TERM; it holds as well after (A1)). Without a carry in K the same statement is needed uniformly in K. ARGUED.
- **R5, the order-one term.** Extensive control is not enough. On a coexistence line the pressure of each phase can fall as fast as one likes while D >= log 2 - o(1). So one link must count vacua: it must bound X itself, not X/n^3. This is where K7 bites a thermal chain (Section 4). ARGUED; I did not find this placement on file (the K7 statement itself is row 669's).
- **R6, the sign that convexity gives is the wrong one.** At one lattice, log Z_0(beta; n, t) is convex in beta and in t. Suppose log E(beta) were convex in beta on [beta_s, beta_w] at fixed (n, u). At the strong end log E is below -c u (ladder LOOPEQ and Theorem SH), with u = l L^K/512, and at the weak end it is about 19. The chord gives log E(beta_K) <= -c u (beta_w - beta_K)/(beta_w - beta_s) + 19, which tends to minus infinity as K grows at fixed l. The standard picture has E(beta_K) of order one in K. So log E is not convex there; in both proved regimes it is concave (log E = const - u m(beta) with m convex: m = -4 log(beta/4) + ... at strong coupling, m proportional to exp(-beta/b) in the scaling region). Concavity gives upper bounds only from tangents, and a tangent needs the slope at an interior point. So no two-ended interpolation crosses the band. ARGUED (the two regime formulas are RECALLED).

Consequence. A band engine is one of two things. (i) On the trajectory: a tight inequality with a size for the action excess, or its u-form, at box coupling of order one. (ii) At bare order-one coupling: a certificate on the Wilson weight, plus a transport to the trajectory. Every analytic candidate I can state for (i) is on file and stopped (Section 1). (ii) is my row 1751 design, stopped at (W-par) and at the second wells.

## 3. The design: chain BAND-U (carry in the period at one cutoff)

### 3.1 Where the band is, in numbers (ARGUED; GUIDE values RECALLED from lattice thermodynamics, not proof inputs)

At aspect 512 the box of side l is a thermal state at temperature T = 512/l in a volume of 512^3 thermal lengths. So X is 512^3 times f(T) = p/T^4 up to finite-aspect terms, and the consumer needs f below about 1e-9 (on file: `gap-direction7-fable.md` L89). The coupling that matters is the thermal one, g^2(1/T) = g^2(l/512), not the box coupling g^2(l): 1/g^2(l/512) = 1/g^2(l) + 2 b_0 log 512 = 1/g^2(l) + 0.58.

| Region | Temperature | Size l | What X does | Who pays |
|---|---|---|---|---|
| weak | T >= about 10 T_c | l <= about 50/T_c | X = (pi^2/15) 512^3 (1 - (5/(8 pi^2)) g_T^2 + ...) | STEP-1 (coefficient proved, rows 1827, 1831) |
| band, hot half | 10 T_c to T_c | 50/T_c to 512/T_c | X falls from 4e7 to about 1e6 | no tool |
| band, cold half | T_c to about T_c/4.6 | 512/T_c to about 2400/T_c | X falls from 1e6 to h/2 = 0.157 | no tool; the exit is m l of about 12,000 (row 1672) |
| exit | below | above | X <= 512^3 u'^4 omega^(u') | doubling, Theorem S (Lean) once a seed holds |

So the band is about log_2(48), that is 5 to 6 doublings of l, and it contains the deconfinement temperature. The count does not depend on K.

**What the proved weak sign can pay (PROVED as arithmetic from the on-file coefficients; the two-loop form itself is CITED).** The bulk step of row 1827 (6) is (55/(768 pi^2)) rho^3 g^4 log L per factor L, on X_0 = (pi^2/8) rho^3 for D, and g^2 moves by 2 b_0 g^4 log L = (11/(12 pi^2)) g^4 log L. The ratio is

  d log D / d g^2 = -(55/(768 pi^2)) / ((pi^2/8)(11/(12 pi^2))) = -5/(8 pi^2),

which is the two-loop pressure ratio again (check 1831, row "p_2/p_0"). So while the two-loop form holds, from thermal coupling 0 to gamma, D falls by the factor 1 - 5 gamma/(8 pi^2): 6.3 percent at gamma = 1, 25 percent at gamma = 4. The budget is log(1.66e8/0.313) = 20.1 e-folds. The weak sign pays 0.07 e-folds at gamma = 1 and 0.29 at gamma = 4, under 1.5 percent. Hence: **carrying the STEP-1 sign is not what crosses the band.** The other 98 percent is paid inside one factor of about 50 in l, around T_c. A uniform STEP-1 (row 1830) fixes the entry and the sign; it cannot be the engine.

### 3.2 The chain, link by link

Order of choice: (L, M, g_0) of the release; then l_w and C_w (entry); then theta (engine); then J; then l = 2^J l_w; then K.

| Link | Input | Exact output | Field | Exists? | Cost; trusted base | K7 at order one |
|---|---|---|---|---|---|---|
| U0 consumer | an infinite set of K with purity_K(l) >= 457/625 | fixed-observable conditions, gap (2/l) log(2^18/5041), unique vacuum | Lean release (Sussman, Alpoge; Balaban's method) | CITED: `Offset.lean` L701, rows 1679, 1681, 1691 | done; Lean kernel, three axioms | not at order one |
| U1 readout | X_K(l) := log tr(P_0 T^u) - u log lambda_0 at beta_K, n = l L^K, u = n/512 | X_K(l) <= h/2 implies purity_K(l) >= 457/625 | spectral positivity | CITED: (F1), row 1751 (X1) | one line by hand; Lean statement owed (LN4) | holds on K7 (it is exact); not an engine |
| U2 entry | (APR): D_sym(u) <= A on the symmetric torus of side u = l_w L^K/512, uniformly in K; with l_w = 1024 L^m this side is 2 L^(K+m), a torus of the account | X_K(l_w) <= C_w := 512^3 A for K >= K_0 | reflection positivity (Proposition Delta) on top of the account | CITED as an implication: Proposition Delta, g(a; b^3) <= (b/a)^3 Delta(a^4) (row 978, `gap-ladder-max.md` L197, checked rows 709, 981), gives the full-trace X <= 512^3 Delta(u^4), and the neutral trace is below the full trace (P_0 is a projection that commutes with T and the vacuum is neutral). (APR) itself is a conditional from the account (row 720 1.1.5 (iii), checked row 727, with its assumptions (a), (b)) | hand proofs on file; (APR) not re-read here | not at order one (weak box) |
| U3 running | the release's trajectory | beta_K/(K log L) -> 11/(3 pi^2); so beta_(K+1) - beta_K has the asymptotic-freedom sign | perturbative RG inside the account | CITED: `PurIo.lean` L353-L356 (statement read by check 1831) | done; Lean | not at order one; reads group and dimension |
| U4 engine **(E-u)** | U2 | there is theta in (0, 1) with X_K(2^(j+1) l_w) <= max(theta X_K(2^j l_w), h/2) for all K >= K_0, all j >= 0 | none yet | must be INVENTED | unknown | see Section 4: (E-u) is false on the K7 line, so it passes the K7 test as a target; each candidate tool for it must be tested separately |
| U5 exit | U2, U4 | with J = ceil(log(2 C_w/h)/log(1/theta)) and l = 2^J l_w: X_K(l) <= h/2 for all K >= K_0 | arithmetic | PROVED below (3.3) | by hand; Lean `import Init` possible | - |

Two alternatives for U4 that use more of what is on file. They are the same statement in other variables; I list them because each names a different tool.

| Form | Statement | Extra links it needs | Tool it asks for |
|---|---|---|---|
| (E-beta) | on the lattice n = l L^(K+1), for beta in [beta_K, beta_(K+1)]: d X/d beta >= kappa X, with kappa (beta_(K+1) - beta_K) >= log(1/theta) | the carry in K, ladder CARRY (A1): abs(X_(K+1)(l) - X_K(l)) summable in K | a Griffiths-type inequality with a size for SU(2) ((MONO-Delta) with a rate) |
| (E-seed) | one inequality at aspect 1: E <= 2^(-10) on one box of side s xi at each late cutoff (Theorem S, Corollary S2) | Theorem S (Lean), a carry in K or K-uniformity | a certified non-perturbative number (a rigorous evaluator), or the scale chain of row 1751 |

### 3.3 Exit arithmetic (PROVED; elementary)

**Lemma U5.** Let a_0, a_1, ... be non-negative reals with a_0 <= C and a_(j+1) <= max(theta a_j, c) for some theta in (0, 1) and 0 < c <= C. Then a_J <= c for every J >= log(C/c)/log(1/theta).

Proof. By induction a_j <= max(theta^j C, c): the step gives a_(j+1) <= max(theta max(theta^j C, c), c) = max(theta^(j+1) C, c), since theta c < c. For J as stated theta^J C <= c. QED

With a_j = X_K(2^j l_w), C = C_w, c = h/2: U2 and (E-u) give X_K(2^J l_w) <= h/2 for all K >= K_0, and 2^J l_w is a multiple of 1024. With U1 and U0 this is (PUR-io) with every late cutoff passing. Size of J (GUIDE): C_w is about (pi^2/15) 512^3 = 8.8e7 if l_w is in the weak region, so J = 30/log_2(1/theta). The physical band has about 6 doublings, so the true theta, averaged, is about 2^(-5) per doubling; any theta < 1 fixed before K suffices.

**What this chain is, said plainly.** (E-u) is the seed in steps. `gap-direction8-fable.md` L343 and row 858 D1 have it in kind ("each candidate step is as hard as the seed"). And the chain itself is on file: it is Corollary CU of row 978 (`gap-ladder-max.md` 5.2 and 5.7: "(APR) and (HC-phys) give (PHYS-SEED)"), read at aspect 512 and with the carry in the box size in place of the carry in the period at a fixed box. Row 978 also has a proved carry lemma for one named tool (Lemma IHC: vacuum hypercontractivity at rate alpha gives X(2s + 2m) <= (1 - tanh(alpha m)) X(2s)), and its engine hypothesis (HC-phys) is open ("contains the uniform gap"). So the chain above is a specification with exact quantifiers, found again. It is not progress on the crux. Its use here is that Section 4 can test tools against one inequality.

## 4. Tools for the engine link U4, the K7 test, where the chain dies, the cheapest kill tests

### 4.1 The target (E-u) under the three twins (ARGUED)

- 4D compact U(1) at weak coupling on a constant-coupling "trajectory": the continuum step is zero (rows 1826, 1827: Maxwell zero), so X_K(2l) = X_K(l) up to lattice terms. (E-u) fails with every theta < 1. Correct.
- 5D SU(2): the step has the other sign (row 1827 (7)). (E-u) fails. Correct.
- K7, the mixed weight on its first-order line, read at one bare coupling in the box size: by Lemma PER (row 1529; purity <= (1 + q^2)/(1 + q)^2 with q the second neutral eigenvalue ratio to the power u) coexistence gives X >= log 2 - o(1) > h/2 at every size. (E-u) would force X <= h/2 after J steps. So (E-u) is false there. Correct: (E-u) is not a statement that holds on the K7 line.
- So (E-u) passes the twin tests as a target. A tool for it passes K7 only if its own hypotheses fail on the K7 line, or if it lives at weak bare coupling on the trajectory.

### 4.2 Candidate tools (every one is on file; none is new)

| Tool | Form it serves | Input, output | Field | Status | K7 reading | Where it dies | Cheapest kill test |
|---|---|---|---|---|---|---|---|
| T1. A two-period correlation inequality with a size: on one lattice, d X/d beta >= kappa X | (E-beta), with ladder CARRY (A1) | input: Wilson law at beta in [beta_K, beta_(K+1)], n = l L^(K+1); output: the step with theta = exp(-kappa Delta beta) | correlation inequalities (Griffiths, Ginibre) | must be INVENTED. The sign alone is (MONO-Delta), open in the middle; false for the ordered Ising model; no Ginibre proof even for U(1) (Section 2, R3) | used at weak bare coupling only, so K7 is not met; but then it needs (A1) | at the sign: the hypotheses must exclude an ordered (deconfined) phase, which Griffiths-type arguments cannot see | GUIDE run: D(n; beta) for 4D Z_2 gauge theory on small tori. If it falls with beta at large beta (as the Ising run of `gap-phys-seed.md` L373 suggests), every proof of T1 must read "no order", and positivity of the weight is not enough |
| T2. Lattice virial identity per level (Hellmann-Feynman with a dilation generator): electric excess minus magnetic excess = a remainder with a sign | (E-beta) | level velocities d eps_i/d beta | spectral theory | on file, stopped: (VIR_K), Theorem TR (row 708, three ways failed); row 1517 Proposition VOL; rows 1636-1639 | at bare order one it must fail on K7 (K is infinite there) | no generator with a selective form bound on cold states (row 1517) | none cheap |
| T3. Certified scale chain: exact-marginal blocking plus (W-par) plus order-one certificates | (E-seed) | input: Wilson at beta_K; output: a blocked law in a strong-coupling ball | computer-assisted RG | on file, stopped: row 1751; second wells (rows 1753, 1783, 1804; two unmarked, check 1816); no repeat threshold (rows 1793-1799) | certificates read the weight; passes in principle | (W-par): no explicit-constant weak step; (G-k): no gap for the block law | done: the second-well search fired (row 1753) |
| T4. Stochastic localization with link tilts, typical-tilt form, for the second plug-in ExpClusters | neither; serves ExpClusters | input: covariance bounds of typical posteriors; output: Poincare constant <= exp(integral) | probability (Eldan; Chen and Eldan; Bauerschmidt, Bodineau and Dagallier) | on file: route LT (`gap-crux-exercise2-max.md` L525-L545), row 968. Supremum form false; typical form has no supplier | generic in the weight; conditional | circular at the first step: a covariance norm bound at small tilt needs summable clustering of the untilted law (LT finding 1). New here (ARGUED, one line): the total-variance identity Var(f) = E Var_T(f) + integral of E abs(Cov_s(f, U))^2 ds forces the integrated covariance norm to be at least log(Var(f)/E Var_T(f)), about 2 log(xi) for a smoothed flux at the scale xi; so the hypothesis must hold with the asymptotic-freedom constant, not with a crude one | none cheap |
| T5. A symmetric twist with a bracket, by making the replica swap inner (Sp(2) with a unit 5-vector) | (E-u) directly | twist ratio = purity | the 2D O(N) proofs (OpenAI; Ding, Huang and Yang; row 1007) | on file, stopped: my row 1529, Lemma INN and statement (HT) | - | (HT) | - |
| T6. Vacuum hypercontractivity at a physical rate, (HC-phys): norm(P^m h)_2 <= norm(h)_(1 + exp(-2 alpha m)) on the kernels p_s(u, .), alpha >= M_H a | the carry in the period at a fixed box (row 978) | input: (TH); output: X(2s + 2m) <= (1 - tanh(alpha m)) X(2s) (Lemma IHC, PROVED there) | log-Sobolev theory (Nelson; Gross), bridge inequalities (Theorem BR) | on file, stopped: (HC-phys) is OPEN and "contains the uniform gap"; its supplier (LSI-br) did not close (row 968); the square-root test (row 978 5.7) rules out every proof through a four-dimensional inequality in the link metric | tight (exact for one Gaussian mode up to a factor 2); generic in the weight; on K7 it must fail (no gap) | at the supplier: a log-Sobolev constant at the scale of the correlation length, uniform in the cutoff | row 978 5.6 (b): pressure data against the rate; proposed there, not run |

### 4.3 Where the chain dies

At U4. No tool in 4.2 (T1 to T6) supplies (E-u) or one of its forms. The reason is one sentence: by R1 the link must be tight, by R3 it must contain a derivative in the coupling or a comparison of two cutoffs, and the only tight statements with a derivative in the coupling are level velocities (T2), which need the spectrum that the link is meant to control.

Second place: (APR), the input of U2. It is an ultraviolet statement on the account's own symmetric tori, on file as a conditional (row 727). The step from (APR) to the purity tori is proved (Proposition Delta). An earlier draft of this section said the entry "must be adapted" because TERM fails as a port on non-cubic tori (rows 1825, 1828); that was wrong for the entry: a bound needs no common formula, and reflection positivity moves it from the cube of side u to the purity torus.

### 4.4 What the design decides (ARGUED)

1. The band is about six doublings around the deconfinement temperature of the thermal reading (3.1). The proved weak sign pays under 1.5 percent of the budget in logarithm. So no refinement of STEP-1 is a band engine, and a "signed estimate carried across the band" in the literal sense (a small gain per step, summed) does not exist: the gain is concentrated.
2. The engine is therefore a statement about the cold side of a transition: below a physical temperature T_0 the neutral thermal sum in the box of side 512/T is small. In level terms: a bound log N_l(E) <= E/T_0 + C on the number of neutral levels of the box below energy E, at box sizes l above 512/T_0, uniform in the cutoff (a Hagedorn-type bound). This is (E-seed) in entropy form; it is equivalent in strength to the seed, not weaker. I record it because it names the object a tool must count: levels of the box Hamiltonian, not expectations of local observables.
3. Tools that read only local observables at order-one bare coupling (ISO-SD, ORD-S, SHEET, the certificates of rung S2) cannot be links of U4 by R1 and R5: they control extensive quantities or activities with a slack per site. They can only feed a scale chain (T3), which is stopped elsewhere.

Two notes on the links, found while writing Section 4 (10:55Z):
- U2 is on file: (APR) of Proposition MB (`gap-phys-seed.md` L357-L366) with Proposition Delta and Corollary CU of row 978 (`gap-ladder-max.md` L197-L201), where it is called (TH) with Theta = (2 ell/L_0)^3 A. Also, since X(2u) <= X(u), one has X(u) <= D <= 2 X(u) (PROVED, one line: D = 2X(u) - X(2u)).
- Proposition MB shows what the sign alone buys: (MONO-Delta) with (APR) and a base defect gives a bound on D at all sizes, "not smallness". So even a proof of the sign of T1 leaves the size open.

## 5. The first component: what was built and what was not

**Not built: any component of the engine link U4.** I state this plainly. Every candidate first component that I could specify in this pass is one of: (a) on file already (Sections 1 and 4.2); (b) equivalent to the seed ((E-u), (E-beta), (E-seed), the Hagedorn form of 4.4); (c) a socket whose consumer is stopped upstream (the hand lemma (IR-X) of row 1751 for the scale chain T3). Building (c) would close rung CT4d of ladder CONT and move nothing on the band. I did not spend the session on it.

**Built in this file (all elementary; none is a band engine):**

1. *Specification (exact; on file in kind as Corollary CU of row 978).* The chain BAND-U with its order of choice (3.2), the engine inequality (E-u) with quantifiers, and its two other forms (E-beta), (E-seed).
2. *Lemma U5 (PROVED, 3.3).* The exit arithmetic: entry bound C_w and contraction theta give the passing size l = 2^J l_w, J = ceil(log(2 C_w/h)/log(1/theta)), for every late cutoff.
3. *First small instance, computed exactly: the budget split (PROVED as arithmetic, 3.1).* d log D/d g^2 = -5/(8 pi^2) on the two-loop form, from (55/(768 pi^2))/((pi^2/8)(11/(12 pi^2))). Exact rational part: 55 * 8 * 12/(768 * 11) = 5/8. Enclosures with 9.8696 < pi^2 < 9.8697: 5/(8 pi^2) in (0.06332, 0.06333); budget log(1.66e8/0.313) in (20.08, 20.10); share paid up to thermal coupling gamma = 4: -log(1 - 4 * 0.06333) = 0.2921 at most, that is under 1.46 percent of the budget. The instance is the weak end of (E-u): there theta = 1 - (5/(8 pi^2)) (11/(12 pi^2)) g^4 log 2 + ..., that is 1 - 0.00408 g^4 per doubling.
4. *Correction (PROVED, Section 2 R3).* The two-period sign is not a consequence of Ginibre's inequality for U(1): the constraint doubles the coupling. Row 1818's "true for U(1)" has no source.
5. *Two design constraints (ARGUED).* R5: one link must bound X itself; K7 enters a thermal chain there, through Lemma PER, and not at the extensive link. R6: log E is concave in beta in both proved regimes, so chords give lower bounds only and no two-ended interpolation in the coupling crosses the band.
6. *A necessary size for route LT (ARGUED, 4.2 T4).* For the localization process of any law nu and any f in L^2: integral over [0, T] of esssup norm(Cov(nu_s)) ds >= log(Var_nu(f)/E Var_(nu_T)(f)). Proof: d/ds E Var_(nu_s)(f) = -E abs(Cov_(nu_s)(f, U))^2 >= -esssup norm(Cov(nu_s)) E Var_(nu_s)(f), then Gronwall. (The identity is the one behind LT2 of `gap-crux-exercise2-max.md` L531; the lower-bound reading is what I add.)

**Why I stop here and do not manufacture a component.** The brief allows "its exact specification and a first small instance computed exactly". Items 1 to 3 are that, for the chain, and I report them as such. They do not move (PUR-io). A larger build would have to be one of (a) to (c) above.

## 6. What the lead can do with this (ARGUED)

1. Stop queueing blind band-engine design passes for this model family. Five passes (rows 1386, 1402, 1517, 1706/1818, this row) returned only on-file engines. The record is saturated for closed reasoning. A new engine, if it exists, will come from outside the lane's vocabulary: a paper, or a different provider with a different prior.
2. Keep row 1830 (uniform STEP-1) for the sign, with the budget split of 3.1 in its brief: it cannot be the engine. The entry bound does not need it: U2 follows from (APR) on the account's cubes by Proposition Delta (3.2).
3. If one more design row is wanted, give it the object of 4.4 item 2 and one literature task: rigorous results on lattice gauge theory at non-zero temperature (Borgs and Seiler; Tomboulis and Yaffe; RECALLED names, not read here) read for one thing only, a TIGHT inequality between the neutral thermal sum and centre or Polyakov-loop data. The twin test for it: 4D U(1), 5D, K7, and the frozen finite subgroups (WALL H, `gap-brainstorm-max.md` L258), where the thermal sum is small for a reason that is not confinement.
4. T1's kill test is cheap and exact for a finite group: on a fixed small torus the partition function of 4D Z_2 gauge theory is a polynomial in exp(-2 beta). If D falls with beta at large beta there (expected: wrapping excitations get heavier), then every proof of the two-period sign must read the absence of a frozen phase. That is one GUIDE row, not a proof row.

## 7. Ladder update (for the lead; I edit no ladder)

- `ladders/SU2.md`, new line **BAND-U** (this row): chain U0 to U5 with the engine inequality (E-u): X_K(2^(j+1) l_w) <= max(theta X_K(2^j l_w), h/2), theta < 1 fixed before K. Status: specification written; Lemma U5 PROVED; engine U4 has NO tool (six candidates T1 to T6, all on file, each stopped); entry U2 follows from (APR) on the account's cubes by Proposition Delta (row 978). The chain is Corollary CU of row 978 at aspect 512. Not progress on the crux.
- `ladders/SU2.md`, STEP-1 line: add "budget split (row 1832, 3.1): on the two-loop form the weak sign pays at most 1.5 percent of the log budget up to thermal coupling 4; the band is about six doublings around T_c of the thermal reading; STEP-1 is entry and sign, not engine".
- `ladders/README.md`, twin test: add for every rung that claims a sign in the coupling at one lattice (two periods): the Ising counterexample to (MONO-Delta) (`gap-phys-seed.md` L373) and the frozen finite subgroups (WALL H). Ginibre does not give the two-period sign for U(1) (Section 2, R3).
- `ladders/CARRY.md`: note that BAND-U in the form (E-u) needs no carry in K, only K-uniform constants; (E-beta) needs (A1). No new rung.
- `ladders/CONT.md`: CT4d (IR-X) unchanged (open); it is a socket for T3 only.
- `ladders/LEAN.md`, LN4: a Lean statement of U1 plus Lemma U5 (hypotheses: entry and (E-u) as Props on `purity`) would make the band plug-in exact. Not written here; it needs the mathlib build of `lean/gapchain`.

## 8. Labels and credits

- PROVED here: Lemma U5; X(u) <= D <= 2 X(u); the budget-split arithmetic; the failure of the Ginibre argument for the two-period sign (the constraint doubles the coupling).
- ARGUED: R1 to R6; the thermal map of 3.1 (GUIDE values RECALLED); the twin readings of 4.1; the T4 lower bound (three-line proof written in Section 5 item 6, not checked); 4.4; Section 6.
- CITED: rows 669, 708, 858, 916, 968, 1007, 1332, 1517, 1529, 1672, 1751, 1818, 1825-1831 and the files named at each use; `Offset.lean` L701, `PurIo.lean` L353-L356 (statements as read by rows 1679, 1831; I did not rebuild them).
- GUESSED: that (E-u) is true; that U2 can be adapted from the account.
- Not done: no numeric job (none was needed; memory pressure was not read); no Lean; no web; the Sussman-Alpoge repository was not re-read (only through the on-file rows); no check of any other row.

Credits. Tadeusz Balaban (the renormalisation group behind the account). Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text (the release, its trajectory and Lean consumer). gpt-6.2-astra (row 1827), Gemini 4 Neon (row 1826) and Claude Opus 5.5 (check 1831) for the STEP-1 coefficient and its two-loop numbers. The authors of rows 669, 708, 858, 968, 1007 and of `gap-phys-seed.md` and `gap-crux-exercise2-max.md` for (MONO-Delta), Proposition MB, K7, Theorem TR and route LT. OpenAI, and Ding, Huang and Yang (the two-dimensional O(N) proofs, through row 1007). Ginibre; Chen and Eldan; Bauerschmidt, Bodineau and Dagallier (methods named, RECALLED).
