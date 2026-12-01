# Gap band ledger for (PUR-io), 4D SU(2) Wilson (FINISH row 1839)

Reader: Opus bookkeeping reader, row 1839. No new proof. Read and tabulate only.

## Plan

1. Read the target in `library/gap-purity-crux-card.md`.
2. Pick one band coordinate. Record the conversions on file.
3. Strong side: tabulate proved inputs with range, proving row, checking row, Lean status, feed.
4. Weak side: same table.
5. State the band, its width, the budget arithmetic.
6. For each endpoint: the move statement, the smallest measurable move, the closest tool.
7. RESULT line.

Status: done (sections 1-6 below).

Sources read (branch claude/ym4d-hard-route after `git pull`, 2026-11-29): `library/gap-purity-crux-card.md`; FINISH rows 704-712, 785-841, 857-862, 892-912, 1340, 1464-1470, 1643, 1714-1841 (RESULT texts); `library/ladders/README.md`, `LOOPEQ.md`, `FLOOR.md`, `SU2.md`; `library/gap-band-tool-fable.md` sections 3.1-3.3; `library/gap-cont-ct4-fable.md` section 3; `library/gap-mixed-opus.md` section 3; `library/gap-blockcrit-opus.md` (Corollary SEED lines); `library/gap-largen-lq5-astra62-check-opus.md` item 13; `library/gap-floor-fl1-astra62.md` FL1 lines; Lean `lean/gapchain/GapChain/Stage0.lean` L151, `PurIo.lean` L172-L176 and L340-L356, `Transfer.lean` L514-L555.

Labels. CITED (row N): the statement and its range are on file at row N; the verdict is the verdict of the check row named. ARGUED: my bookkeeping inference or arithmetic; nobody checked it. No statement here is new mathematics.

Status: sections 1-2 being written.

## 1. The coordinate

**Choice: y = the inverse bare coupling beta of a Wilson SU(2) law on the unit lattice, in the card's units.** The plaquette weight is exp(-beta (1 - (1/2) tr U_p)). In the release, beta = betaAt = g_rel^(-2) (`Stage0.lean` L151; `Transfer.lean` L514-L555 uses exactly this weight). In standard units beta = 4/g_std^2.

Why this coordinate (ARGUED):

1. Every proved statement on both sides carries a number in it. The strong-side theorems are stated at fixed beta, uniform in the torus. The weak side (the release floor, the FLOOR ladder) is stated in y = g^(-2) with y = beta.
2. The scale chain of row 1751 (CT4, groups R, W, O, IR) uses this coordinate for the effective inverse coupling of the blocked law at each step. So "the band" is the y-interval that no proved step crosses. A move of either endpoint is a number.
3. The box-doubling coordinate on the trajectory has no proved endpoint on either side. Weak side: STEP-1 is a coefficient as g -> 0 at a fixed box first, not a step at any fixed box (check 1831). Cold side: Theorem S (Lean) is conditional on a seed, and no seed is proved at any box on the trajectory (row 1643). In that coordinate the proved band is "every box above the account's range", which cannot show a measurable move.

**Caveat on the coordinate (ARGUED).** The strong-side theorems hold for the Wilson weight. The blocked laws of a scale chain are not Wilson. For a ball of effective actions, the strong-end lemma (IR-X) is "not on file" (row 1751, section 3.3 item (E); row 1834 lists it as ADAPT, unchecked). So the strong endpoint below is an endpoint for the Wilson weight. For effective actions there is no proved strong endpoint at any y > 0.

**Conversions on file.**

| Conversion | Value | Source |
|---|---|---|
| Release trajectory slope | beta_K/(K log L) -> 11/(3 pi^2) | CITED: `PurIo.lean` L172-L176, L353-L356 (Lean; read by check 1831) |
| One dyadic doubling at one loop | Delta beta = 11 log 2/(3 pi^2), about 0.2575; about 3.883 doublings per unit beta | ARGUED from the slope above (one loop; GUIDE far from weak coupling) |
| Same, standard units | 15.53 doublings per unit of standard g^(-2) | CITED: row 1751; check 1752 "HOLDS" as a conversion; its use for a new map GUESSED |
| Thermal versus box coupling at aspect 512 | 1/g^2(l/512) = 1/g^2(l) + 0.58 (standard units) | CITED: row 1832, section 3.1 (ARGUED there) |
| Box coupling at fixed physical size on the trajectory | 2 b_0 g_K^2 log n -> 1: order one | CITED: check 1831 (from the Lean release) |
| Band in box doublings (thermal reading, aspect 512) | about 5 to 6 doublings of l, from about 10 T_c to about T_c/4.6 | CITED: row 1832, section 3.1 (ARGUED; GUIDE values recalled) |
| Seed reading (aspect about 1) | 3 to 4 doublings, box side from about xi/2 to about 5 xi | CITED: row 1832, section 3.1 (ARGUED) |
| Order-one bare coupling of the physics | beta_W about 2.3 to 2.6 | CITED: row 837 (GUIDE); crossover near 2.2 is the unverified input of row 1838 |

**Unit remark (ARGUED, needs a check).** Row 1751 applies 15.53 per unit of standard g^(-2) to the release floor y > 2^2800. But the release's y is betaAt = 4 g_std^(-2) (row 1464 writes the bound as a bound on beta). In beta units the one-loop count is 3.883 x 2^2800, about 2^2801.96, not "more than 2^2803". Check 1752 already rejects the count as a lower bound for any other block map, so no conclusion changes.

## 2. Strong-coupling side (Wilson weight, fixed beta, card units)

Columns: range; proving row; checking row and verdict; Lean status; how it feeds (PUR-io). "Hand" means a hand proof only. Every statement in this section is at a FIXED bare beta. None is a statement on the calibrated trajectory beta_K. Each feeds the target only as the strong end (exit) of a scale chain, and that chain is not built (row 1751; row 1832 tool T3, stopped).

### 2.1 Seed, gap and clustering inputs (positive results)

| # | Statement | Range | Proved | Checked | Lean | Feed |
|---|---|---|---|---|---|---|
| S1 | Theorem S: a seed S(n; (2n)^3) < 1/5041 on one cube gives a gap >= 0.04/n on every cube of side 2^(k+1) n, flux sectors included | every beta > 0 (conditional on the seed) | CITED: `gap-crux-restate.md` (rows before 698) | rows 698, 699 (two models) | KERNEL: `wilson_theoremS`, rows 1508, 1525 (replay; three standard axioms); the open item is the seed `(torusData beta hbeta).seed N < 1/5041` | cold-side exit. Row 1643: the Lean module has no twist, no C_z and no P_0, so (PUR-io) does not plug into it directly |
| S2 | Theorem SH: Theorem S for every box shape; thresholds 1/1650 (r = 2), 1/100 (3), 1/25 (4), 1/10 (6), 3/10 (r >= 24) | every beta > 0 (conditional); every model of the abstract setting | row 705 | row 707: HOLDS (six after correction, no threshold changes) | hand | lowers the seed threshold that S1 needs |
| S3 | Seed and gap at strong coupling (first range) | beta < 1/12800 | row 701 | row 704: HOLDS (same provider) | hand | seed input to S1 |
| S4 | Theorem DOB: seed S(a; (2a)^3) < 1/1650 and a gap on every periodic cube; every compact group | beta < 1/18 | row 708 | row 709: HOLDS (same provider; five corrections, none changes a threshold) | hand | seed input to S1 + S2 |
| S5 | R-b of `gap-vmf-lip.md`: the full seed S(a; (2a)^3) < 1/1650, m(L^3; beta) >= 3/(50 a) | 0 < beta < 2/9 | row 785 | row 790: HOLDS | hand | seed input to S1 + S2 |
| S6 | Theorem A: volume-uniform gauge-invariant Langevin gap >= 2(1 - 4 beta), every torus with a period >= 3 ((Z/2)^4 by Holley-Stroock); Theorem B: the same for periods in 82Z | Theorem A: beta < 1/4. Theorem B: beta < 8/27 (about 0.2996 with optimal weights) | row 818 | row 829: ranges HOLD (cross-provider; one non-load-bearing line FAILS) | hand | exponential decay of local invariant correlations (row 812 Lemma L, checked 815); a gap without a state count gives no passing cutoff (row 1714, ARGUED) |
| **S7** | **Theorem ST and Corollary SEED: seed S(a; (2a)^3) < 1/1650 and a volume-uniform lattice gap on periodic cubes (star block criterion, coefficient 6x(1 + x)/(1 - 4x - 6x^2) < 1, x = beta/4)** | **0 < beta < (sqrt 37 - 5)/3, about 0.36092; periods >= 3** | **row 836** | **row 841: core star and seed bounds HOLD after repairs (cross-provider); conditional on the imported transfer and shape results** | hand | **seed input to S1 + S2. This is the current strong endpoint.** Row 912: no row 833-911 proves a seed half above 0.3609. Row 1340: the first failing step is "one supremum of a block law at a coupling above 0.3609" |
| S8 | LOOPEQ, SU(2) specialisation: volume-uniform decay of connected closed-loop correlations | beta <= 69/250 = 0.276 (from b <= 23/250); first form beta < sqrt(3/88), about 0.185 | rows 1714, 1726 | rows 1725, 1747: HOLD (cross-provider) | none (exact rationals by hand) | direct spatial covariance decay; no state count, so no passing cutoff (row 1714, ARGUED). Below S7 in range |
| S9 | Area law: abs(W(R x T)) <= (2/(1 - q))^min(R,T) q^(RT), q = 3 beta/2, every torus, free boxes and every DLR state | beta < 2/3 | row 825 | row 828: HOLDS AFTER CORRECTION | hand | confinement of Wilson loops. ARGUED: it bounds charged loops, not the neutral sector that P_0 selects, so it is not an input to (PUR-io). Conditional extension to 0.7303 (row 834) is not proved: check 857 FAILS tau_1 <= 0.2580 and tau_* = 1/4 |

### 2.2 Proved statements at order-one beta (inside the band; none is a decay or seed statement)

| # | Statement | Range | Proved | Checked | Lean | Feed |
|---|---|---|---|---|---|---|
| S10 | ISO-SD: plaquette mean mu_4D(2) in [719/5003, 8123/9999], mu_4D(4) >= 1678/10001, mu_4D(8) >= 1684/10001 (> 1/8 on finite even cubes N >= 18) | beta in {2, 4, 8} | row 1787 | row 1811: HOLDS in full | KERNEL: row 1815, `lean/isosd/IsoSD.lean` (certificates from stated hypotheses; the Wilson derivation of the two N = 2 SD equations and 8 RP blocks is the hand proof of check 1811) | supporting bound (SW-d); no sign, no decay |
| S11 | ORD-S: mu_12(b, beta) >= (2b - 1 + e^(-2b))/(8b) > 1/8; CB-S: P(C_x = 1) <= 0.7044, 0.1906, 0.00703 | b >= 4/5, every even torus; CB-S at beta = 2, 4, 8 | row 1787 | row 1811: HOLDS AFTER CORRECTION (anisotropic chessboard TW-ANISO checked as an extension) | hand | supporting; frustrated-class weight |
| S12 | Theorem SHEET: sum over connected Gamma containing p of e^(kappa_bad abs(Gamma)) P(Gamma frustrated) <= 1/19, uniform in volume, delta_0 = 1/20, kappa_bad = 1/10 | beta in [2, 8] | row 1801 | row 1806: HOLDS AFTER CORRECTION (exact rational enclosures; width 3/50 also pays) | none | supporting lemma; holds verbatim for U(1): not group-reading. Kernel-bond extension row 1808, check 1816 (activity HOLDS; local absorption is only a capacity bound) |
| S13 | Open-cell signed test 1 - Q_3 > 1/20 | 0 <= b <= 2 | row 1833 | row 1836: HOLDS AFTER CORRECTION; 4D SU(2) REJECTS at b = 11/5; reads the group only at matched b = 2; dimension claim FAILS | none | not a band engine (check 1836) |

### 2.3 Proved ceilings and obstructions (they bound how far each strong-side tool can go)

| Tool | Ceiling | Row (check) |
|---|---|---|
| Forest-gauge Dobrushin (Theorem A method) | fails at beta = 1/3 for every forest | 818 (829) |
| Vertex blocks with worst-case single-link responses | none works at beta >= 0.775 (Proposition CEIL); GUIDE: larger flat blocks reach about 0.42 | 836 (841) |
| Slab blocks; single-site chord Dobrushin | 2/9; 2/3 for the area law; background-uniform slab routes: full-specification single-pin raw-link mixing fails at every beta > 4 G_3 = 2 I_3 (about 1.0109; the infrared step rebuilt by hand in rows 1908/1914, 1 < 2 I_3 < 6/5; use beta > 4 G_3 or the rational beta >= 1011/1000, not a rounded-down decimal). This does not cap intact-block updates, restricted exteriors, typical pins or invariant tests [scope per checks 2022 (S1), 2026 (S1)] | 834 (857); 1908/1914 |
| LOOPEQ absolute contraction | (4) fails at b = 1/10 at every rank (SU(2) beta = 2/5); absolute-contraction obstructions at b >= 1/4 and b >= 0.76 | 1726 (1747) |
| Curvature and Bochner methods for (G-k) | fail above beta = 17/9 (method only) | 1812 (1819) |
| Sup-form block gap | no beta-uniform one: Theorem WELL, a strict non-global local maximum of the frustrated coarse-plaquette block | 1753 (1757; KERNEL row 1763); CHIMNEY-WELL KERNEL row 1789 |
| Finite-range RP + sum-rule duals for (S-k) | KL-WALL: sup Y_out(0+) = infinity | 1787 (1811) |

### 2.4 Not proved (named on file as needed)

- (IR-X), the polymer bound for the finite-time correction for a ball of effective actions: "not on file" (row 1751, section 3.3 (E)); row 1834 marks it ADAPT from LOOPEQ, author only, unchecked.
- Row 1832's cold-side reading (about 16 of 20.1 e-folds lie where Theorem S applies once a seed holds): ARGUED by the author, unchecked; GUIDE values.
- Planar uniqueness (rows 1720/1743: beta <= 19/200; 1749/1750: beta <= 193/2000) is a large-N planar statement in the convention N beta ReTr U_p. It is not an SU(2) statement (ladders LD and PS are parked as routes to rank two, `ladders/SU2.md` header). The formal N = 2 transcription (4 x 193/2000 = 0.386) has no theorem behind it (ARGUED).

### 2.5 Strong endpoint

**beta_s = (sqrt 37 - 5)/3, about 0.36092 (row 836, Theorem ST and Corollary SEED; check row 841, cross-provider).** It is the largest bare coupling at which a proved input to the target (the seed of Theorem S/SH, with a volume-uniform gap) holds for the 4D SU(2) Wilson weight. Lean: the consumer Theorem S is kernel-checked (rows 1508, 1525); the seed range is a hand proof.

**Note for the edge rows (ARGUED).** The SU2 ladder names LOOPEQ, beta <= 69/250, as "the strong-coupling base". The record has a larger checked seed range, 0.36092 > 0.276. Row 1840 (strong edge up, Neon) asks for "strictly above beta = 69/250". To move the strong endpoint of this ledger, a new seed or gap statement must pass 0.36092. A new connected-decay statement of LOOPEQ type moves only S8.

Status: section 2 written; section 3 next.

## 3. Weak-coupling side

### 3.1 The release, the account and their floor

| # | Statement | Range | Proved / read | Checked | Lean | Feed |
|---|---|---|---|---|---|---|
| W1 | Consumer: any infinite passing set gives the fixed-observable conditions, gap (2/l) log(2^18/5041), unique vacuum | every infinite set `passingCutoffs L M g0 l` | row 1679 (author) | row 1681 Part B faithfulness HOLDS; row 1691 REPRODUCED | KERNEL: `Offset.lean` L701, three standard axioms | the target's consumer |
| W2 | Trajectory: beta_K/(K log L) -> 11/(3 pi^2) (asymptotic-freedom sign of beta_(K+1) - beta_K) | late cutoffs | release (Sussman, Alpoge) | read by check 1831 | KERNEL: `PurIo.lean` L172-L176, L353-L356 | U3 of row 1832; reads group and dimension |
| W3 | Release floor: for every admissible g, beta = g^(-2) >= y with y > (2^51 L)^100 and y > 2^2800 at every side; floorMin >= 2^1600. The floor itself is existential (a maximum of witnesses) | the release covers its last-scale couplings above an existential y_F | row 1464 (read) | row 1467: HOLDS (cross-provider) | read from the Lean release; not re-proved | the account's ultraviolet range; its last scale is the weak end of the band |
| W3a | Larger lower bounds on the same floor | y_F > 2^3457 at every side (chain_tail); Lean fields force x > 2^1279085 at every admissible side | rows 1470 and 1754 (author only) | none | none | raise the lower bound on y_F; unchecked |
| W3b | TeX account: the running coupling stays in (0, gamma_H] down to first passage; its explicit log-power choices force Y_H >= e^236 + c_5 + 1 (about 2^340.5 + c_5) | g <= gamma_H; gamma_H small and not explicit | rows 970 (CA-I L2533-L2545), 1754 (CA-I 4136-4207) | row 972 (for row 970); none for 1754 | none | the account's range; units of Y_H not re-read here |
| W4 | (APR) entry: X_K(l_w) <= C_w = 512^3 A on a weak box l_w, uniformly in K, via Proposition Delta | l_w in the weak region of the account | row 720 1.1.5 (iii) (conditional on the account's assumptions (a), (b)); Proposition Delta row 978 | row 727 (MB1 needs (APR)); Proposition Delta rows 709, 981 | none | entry U2 of row 1832 |
| W5 | Exact carry: X = log tr(P_0 T^u) - u log lambda_0 is preserved exactly by exact-marginal blocking, so the budget is spent once at the exit | every exact-marginal block step | row 1751 (X3) | row 1752: HOLDS | none | puts the whole budget at one end (section 4.3) |

### 3.2 The FLOOR ladder (explicit-constant weak steps)

| # | Statement | Range | Proved | Checked | Lean | Feed |
|---|---|---|---|---|---|---|
| W6 | FL2: no finite y_a gives a signed first nonlinear coefficient on a full rooted C^2 band (route "ordered coefficient plus uniform remainder"); U(1) bare decrement in [15/256, 1/16] | every y, every radius, every alpha > 0 | row 1766 | row 1769: HOLDS, scoped to that route | none | negative: closes one route to an explicit weak step |
| W7 | FL2b: bare SU(2) straight-block ordered coefficient J in [-0.35460, -0.35446] (a = y), [-0.33736, -0.32574] (a = 2y); volume-uniform centred finite-coupling error; **an explicit threshold 2^(2^41) suffices for ONE bare step**; return OPEN | one bare step at y >= 2^(2^41) | row 1770 | row 1791: HOLDS AFTER CORRECTION (outward rounding as shown) | KERNEL: row 1792, `lean/floor/FL2bEnclosure.lean` (the two enclosures and 530,475 nodes) | the only explicit-constant weak step for the Wilson weight on file; it does not iterate |
| W8 | FL3: no finite repeat threshold for the dyadic straight Wilson marginal with the row 1770 Hessian readout; readout below 1/256 at depth (7) | every central fixed-strength pin rule | row 1793 | row 1795: HOLDS | none | negative |
| W9 | FL3b: no finite repeat threshold for whole-face kernels (Poisson included) and nonlinear means (logarithmic mean included) | the stated families | row 1796 | row 1798: HOLDS | none | negative for these map and readout pairs under their stated entry and repeat conditions (fixed tree, fixed-coefficient linear-first-moment face kernels, side-four covariant Borel means, fixed-law central pins); configuration-dependent pins and other measurements escape; a new step may use the same map [scope per check 2026 (W3)] |
| W10 | FL3c: the full QC3 map gives Y' > (7/5) y_0 at weak coupling (fit artefact) for each of the two Wilson plaquette fits; a QC3 return in another coordinate is not excluded [scope per check 2026 (W3)]; a star-readout block gives y' = y - 5/12 with repeat floor y_a = 1/2 | QC3: beta >= beta_* (exists, not explicit); star: every y | row 1799 | row 1803: HOLDS AFTER CORRECTION | none | star block: a repeatable explicit step, but its decrement is the flow's Jacobian against Haar, tunable, the same in U(1) and 5D: no signed gain for the purity budget (ARGUED, label checked by 1803). It is not a weak-side input to the target |

### 3.3 STEP-1 (the weak sign of the readout)

| # | Statement | Range | Proved | Checked | Lean | Feed |
|---|---|---|---|---|---|---|
| W11 | K_(Ln) - K_n -> +11 log L/(8 pi^2): log purity rises at order g^2 when the box grows at fixed bare coupling; Maxwell step zero; 5D reversed (-9 log L/4) | g -> 0 at fixed box first; "for all large n and small g depending on n, L"; not K-uniform | rows 1827 (Astra), 1826 (Neon; zero-mode factor 3/2 times 2 b_0) | row 1831: 1827 HOLDS (ghost term and lattice remainder UNVERIFIED; total equals the RG count); 1826 HOLDS AFTER CORRECTION; "the late trajectory sits in the small-coupling sub-regime" FAILS | none | a coefficient, not a step at any fixed coupling; TERM was one proposed port for the uniform form STEP-1-U(l) and FAILS as a port (rows 1825, 1828); the failed port is no necessity theorem, and uniform STEP-1 remains open [scope per check 2023 (W11)] |
| W12 | Budget split: on the two-loop form d log D/d g^2 = -5/(8 pi^2); the first pressure correction predicts a drop of about 0.292 by thermal g^2 = 4 (0.07 at 1); the initial budget (20.1) and the trajectory remainder are unproved [scope per check 2023 (W11)] | two-loop form (CITED there, not proved on the trajectory) | row 1832 section 3.1 (arithmetic PROVED by the author) | check 2023: GAP for the engine exclusion | none | does not exclude STEP-1 as an engine; uniform signed STEP-1 is open (reopened by check 2023); a carrier needs a proved sum of gains [scope per check 2023 (W11)] |

### 3.4 Weak endpoint

**y_F = the release's last-scale inverse coupling, in beta units. It is finite but existential. Its proved lower bound is y_F > 2^2800 (row 1464; check 1467, cross-provider).** Unchecked lower bounds: 2^3457 (row 1470), 2^1279085 (row 1754). No explicit upper bound on y_F is on file.

The only explicit-constant weak step for the Wilson weight is one bare step at y >= 2^(2^41) (row 1770; check 1791; enclosures KERNEL row 1792). It does not iterate (FL3, FL3b, FL3c: rows 1793, 1796, 1799, all checked). So no proved weak-side statement reaches below the existential release floor, and no explicit number marks the weak end.

Status: section 3 written; section 4 next.

## 4. The band

### 4.1 Endpoints and width (in y = beta, card units)

| Quantity | Value | Basis |
|---|---|---|
| Strong endpoint beta_s | (sqrt 37 - 5)/3, about 0.36092 | CITED: row 836, check 841 (Wilson weight only; for a ball of effective actions no strong endpoint is proved, (IR-X) open) |
| Weak endpoint y_F | existential; y_F > 2^2800 | CITED: row 1464, check 1467 |
| Proved band | 0.36092 < beta < y_F | ARGUED from the two rows above |
| Width in beta | more than 2^2800 - 0.37, so more than 2^2800; no explicit upper bound | ARGUED |
| Width in one-loop doublings | more than 3.883 x 2^2800, about 2^2801.96 (GUIDE: one loop is not valid near the strong end; check 1752: this is not a lower bound on the steps of another block map) | ARGUED from the conversion of section 1 |
| GUIDE core (non-perturbative part) | 0.36092 < beta < about 2.3-2.6 (row 837 GUIDE); one-loop count about 7.5 doublings to beta = 2.3 (one loop not valid there) | ARGUED; compare row 1832: 5-6 doublings at aspect 512, 3-4 at aspect 1 (seed reading) |
| Proved statements inside the band | ISO-SD, ORD-S, SHEET, the open-cell test (S10-S13) at beta in [2, 8] or [0, 2]; the obstructions of 2.3 | none is a seed, gap or decay statement, so none moves an endpoint |

Two parts of the band are different problems (ARGUED). The weak part (about 2.5 to y_F) is where perturbation theory is believed to hold; the record has no explicit iterating step there (FLOOR). The core (0.36 to about 2.5) is where the seed itself is open; every seed, gap or clustering tool in 2.3 stops at or below about 1.02 (the curvature method for the block gap (G-k) stops at 17/9).

### 4.2 Width in the trajectory coordinate (for comparison)

On the calibrated trajectory at fixed physical box size the band has no proved endpoint on either side: STEP-1 holds only as g -> 0 at a fixed box first (check 1831), and Theorem S needs a seed that no row proves at any box of the trajectory (row 1643). GUIDE width (row 1832, ARGUED): about 6 doublings at aspect 512, from about 10 T_c to about T_c/4.6, or 3-4 doublings at aspect 1.

### 4.3 Budget arithmetic

- Budget: h = log(625/457), about 0.31307. X_K(l) <= h/2, about 0.15653, gives purity >= 457/625 (U1; row 1751 (X1), row 1832 table).
- In the y coordinate: the carry X is exact under exact-marginal blocking (W5; row 1751, check 1752 HOLDS). So no side pays a share of h per step. The whole h is spent once, at the exit (E): X <= 512^3 u'^4 omega^(u') <= h/2 (row 1751 section 3.4). Every step in between must be exact on rank-one thermal operators (row 1832, R1). In this coordinate the budget does not split by side; the band is a count of steps that must each be exact.
- In the e-fold reading of row 1832 (ARGUED there; GUIDE values): the total is log(1.66e8/0.313), about 20.1 e-folds, from D about (pi^2/8) 512^3 at the weak entry down to h.

| Side | Proved payment on the trajectory | Payment if the cited forms are granted (GUIDE) | Source |
|---|---|---|---|
| Weak (STEP-1) | 0: no step at any fixed coupling | the first pressure correction predicts a drop of about 0.292 by thermal g^2 = 4, on the two-loop form; the initial budget and the trajectory remainder are unproved, so no ceiling on STEP-1 follows [scope per check 2023 (W11)] | check 1831; row 1832 3.1 |
| Hot half of the band | 0 | about 4 e-folds; no tool | row 1832 3.1 |
| Cold half (Theorem S once a seed holds) | 0: no seed on the trajectory | about 16 e-folds | row 1832 3.1; row 1643 |
| Strong side at fixed beta < 0.36092 (off the trajectory) | the seed and a volume-uniform gap hold, so on that fixed lattice X tends to 0 on large cubes (ARGUED from S7 + S1 + S2) | - | rows 836, 841 |

Unpaid on the trajectory: all 20.1 e-folds as proved; about 19.8 if the two-loop form is granted (ARGUED).

Status: section 4 written; section 5 next.

## 5. What moves each endpoint

### 5.1 Strong endpoint (beta_s = 0.36092)

- **Statement that moves it.** For one rational beta' > (sqrt 37 - 5)/3: the seed S(a; (2a)^3) < 1/1650 on one cube (then Theorem SH and Theorem S give the gap on every larger cube), or a volume-uniform gauge-invariant gap on periodic cubes, for the 4D SU(2) Wilson weight, with constants explicit and a cross-provider check.
- **Smallest measurable move.** Any checked beta' above 0.36093. A round target that clears the method's error: beta' = 3/8 or 2/5. For the chain, a separate move is a strong endpoint for a ball of effective actions ((IR-X) at any y > 0, with the ball written out): it does not exist now, so any proved instance is a move.
- **Closest tools.** (1) The block criterion (BC), Theorem R and Theorem ST of row 836 (check 841) with blocks larger than stars: GUIDE says larger flat blocks reach about 0.42; Proposition CEIL caps worst-case vertex blocks at 0.775. (2) The annealed criterion, Theorem AG of row 845: stopped, because literal (AN1) is a worst-case exterior bound and (SP-ext) FAILS under repeated updates (check 852). (3) The LOOPEQ contraction (rows 1726/1747) reaches only 0.276 and its method ends below beta = 2/5. (4) The area-law slab method reaches 2/3 but bounds charged loops, not the seed.

### 5.2 Weak endpoint (y_F > 2^2800, existential)

- **Statement that moves it.** The parametric weak step (W-par) of row 1751: a class B(y) of actions that contains the release's last-scale actions (or the bare Wilson weight), closed under one exact-marginal block step T, with T(B(y)) in B(y') and y - delta_2 <= y' <= y - delta_1 for every y >= y_a, constants explicit, and the carry X kept exact. Then the weak endpoint becomes y_a.
- **Smallest measurable move.** First, any explicit number for the weak end in place of the existential y_F: a repeatable step at any explicit y_a, even huge, gives the band a finite proved upper end. Second, for the step count to change in practice, y_a must be of order 100 or below: row 1470 sizes the order-one part at about 400 steps for X <= 100 (author only; a scenario under its drift and representation assumptions, not a count obstruction: if every decrement lies in [delta, D], the count lies between ceil((y_0 - X)/D) and ceil((y_0 - X)/delta) [scope per check 2026 (W2)]).
- **Closest tools.** (1) Row 1770 (check 1791, KERNEL enclosures row 1792): one bare SU(2) step at y >= 2^(2^41) with a volume-uniform error; the return to the same class is OPEN. (2) The account's own running-coupling return, QC3: OPEN; the Wilson-plaquette fits FAIL (row 1799, check 1803). (3) The star block of row 1799: explicit floor y_a = 1/2, but no physical gain (check 1803). (4) The no-gos of rows 1766, 1793, 1796 (checks 1769, 1795, 1798): these map and readout pairs fail under their stated entry and repeat conditions (FL2: ordered coefficient plus uniform remainder; FL3: straight dyadic map with the row 1770 Hessian readout; FL3b: the stated kernels, means, pins and readouts); a new step may use the same map with another readout, pin class or return condition [scope per check 2026 (W3)]. (5) TERM was one proposed port for uniform STEP-1 and failed (rows 1825, 1828); the failed port is no necessity theorem, and uniform STEP-1 remains open [scope per check 2023 (W11)].

### 5.3 Rows now working on the endpoints (not read here; outputs not on file at the time of reading)

- Row 1840 (Neon): strong edge up. Its bar, 69/250, is below beta_s = 0.36092 (see 2.5).
- Row 1841 (Astra): weak edge down: the largest box coupling at which an explicit-constant statement controls the two-period readout and its change under doubling.

## 6. Plan check

All plan steps done: target read (card section 1); coordinate chosen (section 1); strong side (section 2); weak side (section 3); band and budget (section 4); moves (section 5). Nothing proved here. Arithmetic in sections 1 and 4 was done with floats as a guide; no conclusion rests on a float. Not done: I did not re-read the hand proofs of rows 836 and 1464; their verdicts are those of checks 841 and 1467.

RESULT: In y = bare Wilson beta (card units, beta(1 - tr U_p/2)), the proved band is (0.36092, y_F): strong endpoint (sqrt 37 - 5)/3 = 0.36092 (row 836 seed and gap, check 841; Wilson weight only, no endpoint for effective actions), weak endpoint the existential release floor y_F > 2^2800 (row 1464, check 1467), width more than 2^2800 in beta (more than about 2^2801.96 one-loop doublings), with GUIDE core 0.36 to about 2.5 (about 6 doublings at aspect 512 by row 1832); no side pays any proved part of the 20.1 e-folds on the trajectory.


## Update 2026-11-29T14:25:59Z (lead)

Strong endpoint moved from (sqrt 37 - 5)/3 = 0.36092 to **2/5 = 0.400** (Carbon row 1845, `library/gap-crux-carbon.md` Step 5; check row 1848 `library/gap-crux-carbon-check-opus.md` HOLDS; Lean certificate at 101/250 passes, `carbon/RECEIPT-SquareBlockStrongEdge.md`). Scope as in check 1848. Weak endpoint unchanged (rows 1842, 1847: the release's step form cannot go below 2^2881).

## Update 2026-11-29T15:22:54Z (lead)

Strong endpoint now **88/201 = 0.43781** (row 1843 `library/gap-strong-edge-astra62.md`; check 1853 `library/gap-strong-edge-astra62-check-opus.md` HOLDS; untwisted; hand proof resting on rows 836/841). Lean-checked certificates: 0.404 (2x2, row 1845) and 0.41700 (3x3, row 1852). Weak endpoint unchanged.

## Update 2026-11-29T17:10:59Z (lead)

Strong endpoint now **b_* = 0.50212460335...** (row 1854 `library/gap-strong-bigblock-astra62.md`; check 1865 `library/gap-strong-bigblock-astra62-check-opus.md` HOLDS; Lean certificate `lean/strongedge/BigBlockEdge.lean`, no axioms; receipt RECEIPT-BigBlockEdge.md). Scope: tori with two planar periods >= 2^72 + 2; untwisted; near-vacuous constants; method ceiling about 0.52 for this pin rule. Weak endpoint unchanged (> 2^2800).

**Update 2026-11-29T18:08:41Z (rows 1840, 1871):** strong edge in two scopes. Height: 0.50212 on tori with two periods >= 2^72, untwisted (row 1854). Wide scope: 219/500 = 0.438 on every torus with all periods >= 10, either centre twist (Neon row 1840, Opus check 1871 with an independent exact certificate). Weak edge unchanged.

**Update 2026-11-29T20:08:42Z (row 1882):** the 0.438 wide-scope certificate (Opus check 1871's exact alpha <= 0.985318) is Lean-checked: lean/strongedge/WideEdge438.lean passes (axioms propext, Quot.sound, Classical.choice).

**Update 2026-11-29T21:07:06Z (row 1885, check 1894):** strong edge moved again. Wide scope (all tori, periods >= 10, either twist): 0.438 -> 12/25 = 0.480 (229/500 for periods >= 6). Height (untwisted purity): 0.50212 -> 63/125 (planar periods >= 2^34+2) and 5041/10000 (>= 2^40+2). Both rest on the checker's corrected exact certificates (carbon5/check-opus/), not on Carbon's printed values; not yet Lean-checked in corrected form. Weak edge unchanged.

**Update 2026-11-29T23:57:50Z (row 1889, check 1910):** height strong edge 0.5041 -> 52021/100000 = 0.52021 (planar periods >= 2^31+2, block test on all tori with periods >= 6, untwisted purity, vacuous constants). Wide-scope edge unchanged at 0.480. Weak edge unchanged.

**Update 2026-11-30T00:02:12Z (check 1909 of the agy session):** wide-scope Wilson edge 0.480 -> 0.4838 (L_1, L_2 >= N+2, L_0, L_3 >= 6, both twists). Reminder from the coordinate caveat above, sharpened by check 1909: these are Wilson-weight edges. The scale chain needs an EFFECTIVE-ACTION strong endpoint (IR-X), still 0 on file (agy's 0.438 failed; a single-link Dobrushin ball near 0.21 looks provable, row 1912). The Lean consumer needs clustering along the calibrated couplings, not at one fixed beta.

**Update 2026-11-30T01:58:58Z (row 1912, check 1916):** the EFFECTIVE-ACTION strong endpoint moves 0 -> 11/25 = 0.44 (polymer radius 1/64 in norm (1); two planar periods >= 10, others >= 6; fixed coupling and plaquette signs; only the plaquette term is free, all other loops tiny). This is the first strong endpoint that a scale chain could hand off to. Open: entry (a blocked action landing in this ball) and period compatibility for (IR-X).

**2026-11-30, rows 1922 and 1926.** CURV-L as designed fails the cheaper-than-313600 linear-price test: the uniform linear budget for either uniform internal order costs more than 313600; no repeat price is known, and a conditional CURV-L floor (finite-radius loss, other marks or orders) is open (reopened by check 2023) [scope per checks 2023 (W6), 2026 (W6)]. Its curvature constant satisfies kappa > 44 at one explicit field, for both uniform internal orders. The integers are Lean-kernel-checked (`ym4d-weak-kappa/RECEIPT-Kernel1922.md`), and the bridge to the Wilson cubic was checked by Opus (HOLDS). Its price is then at least 326700, above the old 313600. The weak edge stays at y_F > 2^2800. A chart that mixes the two internal orders coordinate by coordinate is not covered.

**2026-11-30, row 1925 (Astra check of row 1924).** The middle is not reduced to one architecture. The obstructions FB, FB-1 and LF are proved, but only for the stated premise classes. Three candidate routes stay open, none with a proved first step: K1 (scale chain; its first lemmas do not yet compose), K2 (transport by Theorem TR; open Wilson input), and K3 (periodic seed certificate; size unknown). Non-open tests such as exact free-box data and weight identities are not excluded.

**2026-11-30, rows 1930 and 1932.** The consumer now has a second, Lean-checked entry, Theorem CUB. It needs only a pressure defect on two untwisted cubic tori, which are the account's T_m and T_(m+i), along the calibrated cutoffs. The vacuum-number part of the two-torus comparison is already bounded (row 1058). The open step is (WRAP): the mass removed with the wrapping terms and the wrapping large-field histories must be small against the kept mass. After that, (EB-cub) is the crux itself. No endpoint moved.

**2026-11-30, rows 1934-1936.** WRAP is split. The term part is proved, given the account. The one open part, (WRAP-H), is the relative mass of wrapping large-field histories on the smaller torus. It needs the account's own open CA-II Proposition 8.6 (route R1). So the cubic-torus route from the crux to the Lean mass gap needs three things: the crux (EB-cub*), that open item of the account, and a repaired (REP). Laptop Codex is at 98% of its week (reset 2026-12-05).

**2026-11-30, rows 1941-1946.** Row 1941 (Astra) wrote the cubic defect as a one-link staple identity, (9); check 1943 (Opus): correct, but it is the standard pressure-derivative identity, and U(1) obeys the slope bound with a constant near 1.04, so it is not selective. Row 1944 (Fable) proved a third twin, Theorem SPIN: the 3D O(4) spin model shares (8), (9) and the fold (11), yet its cubic defect stays above (1/8) log(466/441) for beta >= 13; check 1946 (Astra): HOLDS WITH CORRECTION (the floor on the remaining interval holds for all large sizes). Twins on file: TWIN (narrow well) and SPIN (3D O(4)) are proved; 4D U(1) at weak coupling is a GUIDE (owner rule, `ladders/README.md` 2026-11-29). Only a middle proof that uses the identities shared with a twin must distinguish their premises or their target; dimension-specific incidence, joint-link identities, averaging pins or a compensated sum remain possible; SPIN's remaining-interval floor holds only for large sizes [scope per checks 2022 (G1), 2026 (G2, G4)]. Check 1946 also found that det(v_1, ..., v_4) of four staples is gauge invariant but invisible to every short traced loop. No endpoint moved.

**2026-11-30, rows 1947 and 1950.** Row 1947 (Fable) found no property that separates 4D SU(2) Wilson from its twins; check 1950 (Astra): HOLDS WITH CORRECTION for its theorems (LS: symmetries are gauge times closed sign fields; twist responses vanish; ANISO: kernel plus finite symmetry still has a defect floor; R: 4D Z_2 gauge theory fails the cubic entry; UNIQ: kernel plus gauge symmetry is the Wilson model). Its claim that only three routes are left FAILS as a necessity claim: uniform STEP-1, (VIR-band) with TERM, and (W-par-LF) with (CORE) are candidates, not a proved list. The U(1) twin on the torus needs (BRIDGE). No endpoint moved.

**2026-11-30, rows 1948 and 1952.** Row 1948 (Astra): the commutator of two pinned loop transports separates the Wilson action from TWIN, SPIN and U(1), but a TWIN-variant SU(2) family passes that test, matches the Wilson log modes through any fixed degree, and at its first-order transition fails the cubic entry at every size and the neutral purity entry (purity < 2/3, given an extension of row 1161's lemma). Check 1952 (Opus): HOLDS WITH CORRECTION; a variant of TWIN, not a new mechanism; physical-size loop laws do not separate it from Wilson. Lesson (an ARGUED design choice, not a theorem): local agreement with Wilson is not enough; an all-coupling sufficient test must distinguish this example or change the premise or conclusion; the example excludes sufficiency of those finite tests, allows other action-dependent bounds, and asserts no Wilson transition [scope per check 2026 (G5)]. No endpoint moved.

**2026-11-30, rows 1949, 1951 and 1956.** Row 1949 (Fable, check 1954 pending): Theorem GD, Gaussian domination for the SU(2) Wilson plaquette field, gives proved Wilson numbers at every coupling (mean plaquette >= 1 - 2/beta; a product tail bound on rough plaquettes); the open half of (W-par-LF) is (GD-T). Row 1951 (Astra) with check 1956 (Opus, HOLDS): route K1 cannot end in the literal row-1912 exit ball, because exact blocking preserves the partition function and norm (1) charges the vacuum scalar; the repair is to exempt a common bulk scalar (it cancels in X(t) of row 1751), not to widen the ball. Field-dependent entry: row 1957. No endpoint moved.

**2026-11-30, rows 1953, 1954 and 1958.** Theorem GD of row 1949 HOLDS (check 1954, Astra). Row 1953 (Astra) with check 1958 (Opus, HOLDS WITH CORRECTION): a new, proved fixed-ratio two-Wilson weight has head slope y, tail e^(-yd/R), uniform distance 2^(-369) from Wilson and two coexisting Gibbs states at every large y; so a (W-par-LF) class defined by head slope, tail, reflection positivity and a small remainder admits phase coexistence. On a fixed 4^4 torus the blocked Wilson action needs a remainder >= 2^(-207) y over any isotropic one-plaquette head; not shown uniform in torus size or for multi-loop heads. No endpoint moved.

**2026-11-30, rows 1959 and 1960.** Row 1959 (Astra) with check 1960 (Opus, HOLDS WITH CORRECTION): for bare Wilson entry and blocks with tangent (10), no (W-par-LF) class with a fixed-range head and an o(y) remainder returns, for each fixed range, on a compatible cube chosen for that range [scope per checks 2023 (W10), 2026 (W10)], including row 1751's multi-loop head; local Gaussian realizations need order L^3 variables per step. Still allowed: head range growing with y, tails or budgets of order y (Balaban-type long-range effective actions), release-only entry, other blocks. No endpoint moved.

**2026-11-30, rows 1955 and 1961.** Row 1955 (Fable) with check 1961 (Astra, HOLDS on the stated domains): (GD-T) holds at one block step with explicit constants and no floor (Theorem BV), and a common-frame Gaussian domination bound holds for every thermodynamic limit state (Theorem TG-inf); the claim that such tools reach only log_L y scales is argued, not proved. Every weak-zone route on file now stops at one statement, (GD-T-1) (b), the interacting return (laptop Fable row 1962). No endpoint moved.

**2026-11-30, rows 1957 and 1964.** Row 1957 (Astra) showed bare Wilson enters the scalar-exempt exit ball in one exact step from 13201/30000 and up to just above 0.5041; check 1964 (Opus, HOLDS WITH CORRECTION): the arithmetic is right, but entry carries no information about Wilson (the exact block rules wash the field to a fixed or Haar law; all of X(t) sits in the fine model's own finite-time correction, paid by row 1912 in its existing certified range). So (CORE) with an exempt scalar reduces to a finite-scale decay statement for the class itself and needs a locality condition to be a useful target. Route K1's exit is therefore not a separate obstacle from the crux. No endpoint moved.

**2026-11-30, rows 1962, 1963, 1965 and 1966: the interacting return.** Both providers attacked (GD-T-1) (b). Row 1962 (Fable; check 1965, Astra, HOLDS WITH CORRECTION): no property implied by (GD1), TG and (AREA-TG) can be the returning property (Theorem BUMP, Corollary NO); the statement holds with a multiplicative coupling decrement and in the linear abelian model, so its whole content is the additive decrement for SU(2). Row 1963 (Astra; check 1966, Opus, HOLDS WITH CORRECTION): an explicit additive return with noncommuting curvature holds only on classes of zero or exponentially small Wilson mass; laws close to Wilson in total variation with matched marginals on a positive fraction of links can still fail after a fixed number of blocks. The Wilson return stays open; next unit of work is a direction row (1967). No endpoint moved.

### Rows 1968-1976 (2026-11-30, evening): the listed local-certificate classes fail (not all local classes [check 2023 (W10)]); a positive SU(2) mark

- Row 1969 (checked HOLDS WITH CORRECTION in 1972): (P-GD) + (P-TG) + (P-AR) + Wilson-matched subextensive marginals is never a returning (H_y). If bare Wilson fails (P-AR), clause (a) fails; if it passes, row 1969's law sigma breaks (b) with (c). With rows 1953, 1959, 1962 and 1963, the cited fixed-range action ansatz and the stated marginal-matching law classes fail; a returning class must evade their respective hypotheses. Open (reopened by check 2023): head range growing with y, order-y controlled tails, release-only entry, other block tangents, continuously varying shapes, local auxiliary variables [scope per checks 2023 (W10), 2026 (W10)]. Row 1970 found no published global one either, except Balaban's.
- New Wilson fact from row 1969 (3a), checked in 1972: (P-TG) holds for the bare Wilson law on every large even cubic torus. This replaces the "not proved on a torus" lines of row 1955 4.2 and row 1962 3.1.
- Row 1968 (checked HOLDS WITH CORRECTION in 1971): the neutral Wilson transfer splits into positive outcomes; a marked outcome erases a whole electric plaquette and carries the squared triple trace d = a.(b x c), which vanishes for every abelian and spin twin. The mark is dimension-blind. Its open lemma (14) is strictly stronger than (PUR-io), so it is not a reduction (rows 1973 and 1974 were stopped for this reason).
- Live: row 1975 aims the mark at (PUR-io) through the card's gate (the card's twin items are guides, not a gate [check 2022 (G1)]); row 1976 reads the literature on positive representations of non-abelian gauge theories; Fable direction row 1967.

**Update 2026-12-01T13:30:28Z (Carbon row 2016; cross-provider check 2017 by gpt-6.2-astra; independent Lean kernel certificates replayed by the lead on the Mac mini, Lean 4.36.0: N = 8, 355 files, 4876 kernel decisions; N = 12, 771 files, 15152 kernel decisions; axioms propext only; source digests equal to the checker's receipt):** the wide-scope fixed-coupling strong endpoint, for the bare Wilson weight and for terminal effective-action exits, moves 0.4838 -> 123/250 = 0.4920 (block cover B(Q_8x8); two planar periods >= 10, the other two >= 6; every plaquette-sign assignment, both twists), and to 1/2 when two planar periods are >= 14 (B(Q_12x12)). The open interval on the wide family is (123/250, y_F). The height exit 52021/100000 stays conditional on row 1889 (7a) with planar periods >= 2^31 + 2. These are fixed-coupling exits in bare Wilson units, not calibrated trajectory admission (check 2017, 'Meaning of the band'). Corrections from check 2017: the literal spectral-radius sentence at Carbon L431 fails at zero (use the unit-reward argument); the two-cell support assertion at L370 fails; the consumer hypotheses must be matched and the size extended from 2^30 to every larger even size.
