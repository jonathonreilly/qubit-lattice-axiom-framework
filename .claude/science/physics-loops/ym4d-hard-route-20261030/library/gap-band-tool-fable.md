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
- **R3, where the sign can come from.** On the trajectory the step in the box size at one cutoff is, by the chain rule and a carry in K, the running of the bare coupling times the action excess A = d D/d beta on one lattice ((MONO-Delta), `gap-phys-seed.md` L351). The running beta_(K+1) - beta_K -> (11/(3 pi^2)) log L is in the Lean release (check 1831 A2, `PurIo.lean` L353-L356). It reads the group and the dimension: zero for 4D U(1), reversed for an infrared-free law. The second factor has a group-blind sign: A >= 0 holds for U(1) by Ginibre's inequality (period u is period 2u plus a ferromagnetic constraint). So a band link need not read the group again. It must give a size. CITED, ARGUED.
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
| U2 entry | the account's ultraviolet stability on the two purity tori | there are l_w in 1024 N, C_w, K_0 with X_K(l_w) <= C_w for K >= K_0 | constructive RG (Balaban; the account) | must be ADAPTED: TERM fails as a port (rows 1825, 1828: no common formula on non-cubic tori); row 1830 works the weak side | by hand, long; not sized here | not at order one (weak box) |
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

**What this chain is, said plainly.** (E-u) is the seed in steps. `gap-direction8-fable.md` L343 and row 858 D1 have it in kind ("each candidate step is as hard as the seed"). The chain above is a specification with exact quantifiers. It is not progress on the crux. Its use is that Section 4 can test tools against one inequality.
