# Check of the S+ return (FINISH row 2521; order 3c of the row 2514 plan)

Checker: Claude Fable 5.2 (claude-fable-5-2), reasoning effort max, one agent session on the laptop. I am not the author of INPUT. This is the one check of INPUT. A check is not an audit.

- Task text: `LANE/committee-Y/BRIEF-2521.txt` (the plan's text C, the process appendix, the lead's footer).
- INPUT: `LANE/library/plan-2514-S-plus-astra63.md` (row 2520, gpt-6.3-astra at max effort), 887 lines, sha256 `1d528066a9910dc5c38cd2e3f74f00ec95ce5fc55719aec9ed5bfff0720bee67`. This is the hash in the author's `final-check.log`.
- INPUT's files: `LANE/ym4d-plan-2514/S-plus-2520/`.
- BRIEF (the task INPUT answered): `LANE/committee-Y/BRIEF-2520.txt`.
- PLAN: `LANE/library/next-plan-2514-astra63.md` (row 2514). Its check: `LANE/library/next-plan-2514-astra63-check.md` (row 2515).
- Predecessor: `LANE/library/plan-S-astra63.md` (row 2506) and its check `LANE/library/plan-S-astra63-check.md` (row 2507).
- N: the November OpenAI release, `lean/YangMills` and `lean/YM` under `~/ym4d-runs/astra-S-2520/_releases/OpenAI-YM-20261104/` on the Mac mini. I read it from a scratch copy and, for three files, on the Mini. I changed nothing there.
- LANE is `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.
- My files: this file; scratch in `~/ym4d-lead/check-2521/work/`; my Lean file `~/ym4d-runs/check-2521/Check2521.lean` on the Mac mini, with a copy in `~/ym4d-lead/check-2521/work/lean/`.

Status of this file: COMPLETE. The last line begins "RESULT:".

Provenance of the session. The context of my session was compacted once, after sections 0 and 2 to 6 were written and before sections 1 and 7 to 12. After the compaction I compared the quotations and the line citations of this file with the files again. I corrected a number of INPUT line numbers that were wrong by 2 to 12 lines (also in the comments of my Lean file, which I then ran again). No verdict changed.

Labels. PROVED: a complete written proof (I say whose). CHECKED: by whom and how. ARGUED. GUESSED. CITED: file and line. Verdict words per claim: HOLD, FAIL, OPEN.

Notation. `INPUT:n` is line n of INPUT. M is `N/../YM/MS`, G/ is `M/Graphical/`, R0 is the November `lean` root, as in INPUT. `D = 4+2z`. A "page" is the number of loop integrations that are still open (not inside a counterterm).

## 0. Reading log

Read in full, in this order.

1. `BRIEF-2521.txt`.
2. INPUT, all 887 lines. I read it once to learn the claims. I then did my own derivations of sections 3 to 5 from the November definitions. I read INPUT again in full for line-exact grading.
3. `BRIEF-2520.txt`.
4. November sources (list below).
5. The author's files: `Probe.lean`, `Calibration.lean`, `Cut.lean`, `checkpoint.md`, `kernel.zsh`, `probe.log`, `probe2.log`, `probe3.log`, `cal1.log`, `cut1.log`, the three `lead-*-rerun.log` files, `final-check.log`; the first and last lines of `verification.log`.
6. Only after my own derivations: the row 2506 return; the row 2507 check (its sections 5, 8, 11 to 14); the row 2515 check (section 11 and the S+ entries of its register); PLAN (text C and section 3); `FINISH.md` rules 12 to 14 and rows 2507, 2515, 2520, 2521.

November files that I read (the declarations INPUT uses, read in full; the rest of each file skimmed).

- G/: `Diagram`, `Enumeration`, `Ladder`, `Block`, `Lines`, `Sector`, `Panels`, `ManyRoot`, `DeepClusters`, `Registered`, `NextWick`, `Anchoring`, `IntegratePins`, `PricePin`, `Leading`.
- M/: `Dock/Recipes`, `Pearl/Flats`, `Pearl/Broach`, `Hem/Aryl`, `Hem/Glory`, `RayRules`, `RayLimit`, `Shine/` (the declarations Lift, Live, Pick, slip, paid, Ice, dotty), `Rock/Claim`, `Rock/Fell`, `Arc/Terrain`, `Arc/Leaves`, `Arc/Pumps`, `Arc/R1`, `Symbol`, `Arts/Tall`, `Train/MeasureD`, `Landau`, `Properties`, `LandauCost`, `City/Lines`, `Motif/Pulp`, `Motif/Receipt`, `Mach/Land`, `Mach/Pick`, `Mach/Mark`, `Mach/Plate`, `Halo/Air`, `Lifting/Brand`, `Menus/Glyph`, `Rake/Sequence`, `Rake/Cluster`, `Tone/Beat`, `Puff/Euler`, `Puff/Ring`, `Puff/Subsets`, `Puff/State`, `Puff/Live`, `Theater/Horizon` (all 71 lines), `Theater/Scale:1-30`.
- `R0/YM/FVA2/Position/Table:40-64`, `R0/YM/FVA2/Press/Deck:22-58`, `R0/YM/FVA2/Position/Browse:22-36,47-62` (read on the Mini).
- N/: `PerturbativeMatching/GraphCoefficients`, `Geometry:20-75`, `MatrixGauge`.
- R0/: `MSOrdinaryOPE` (all), `MSPositionLabels`, `MSPositionCubic`.

Not read. I name them so that nobody takes them as checked by me: `M/Theater/Bread`, `M/Theater/DataK`, the colour files (`R0/YM/Gauge/Colors`, `M/Wilson/*`), `R0/YM/FVA2/Position/Echo`, `N/FreeFields`, `N/MaxwellReference`, `R0/MSPositionFrame`, `MSPositionScreens`, `MSPositionPrescription`, `MSConversion`, `MSScalarInverse`, `MSFormalSeries`, `MSGradeProjection`, `FormalConversion`, `MSNumericalAdjustment`, `N/PerturbativeMatching/{Calibration, Reference, WardIdentities, Correlations, OperatorProducts}`, `N/StressTensor`, `N/WilsonProof/ReferenceElection`, the Herzog paper that INPUT:64 cites, the Jaffe-Witten text at INPUT:25, and the outside thread. Of the author's files I did not read `verify.py`, `polish.py`, `check-final.zsh`, `inventory.log` (bookkeeping).

I did not build, replay or verify the November release (text C: "Do not verify or replay a base construction").

## 1. Determination

**Verdict.** INPUT holds at its core. BRIEF-2520 asked: is the difference of the continued bare germs in (14) zero, and is the difference in (21) zero as a full germ? Both answers are yes, at every finite order, in the common conventions. I confirmed this by my own derivation from the November definitions (section 3). Nothing in INPUT failed. I found no discrepancy between the two sides and no error that needs a correction.

**The four points that text C names for S+.** Actual analytic continuation: 3.3 (a continuation of a convergent integral on a connected half-plane, one disc for all words and levels). Germ equality: 3.7 and 3.11. Recursive subtraction: 3.5, 3.6, 3.9, 3.10. Exact order and scheme: 2.3.

**Kinds of finding.** No counterexample to the target. No wrong inference. No failed method. Open problems: listed in 8.4.

**Counts.** Register of 47 claims (section 7): 33 HOLD, 0 FAIL, 14 OPEN. Of the 33 HOLD, 19 are at depth A (my own derivation or verification) and 14 at depth B (each step re-derived in place on the author's route). The 14 OPEN rows have no failed step; this check did not verify them.

**What the next proof may use.**

1. Confirmed at depth A. Hypotheses: finite perturbative order; bulk on $\sum p=0$ or one mark on arbitrary words; all test levels; any finite $T$ and $y$; lines, vertices, lifts, colour metric and tensor projection of section 2; marks of 2.4. The statements:
   - (O): the sum of all pages of all histories, with the weights $e^{-2z\ell y}S_{\ell,H}(T)$, equals the ordinary recursively subtracted Wick sum, as a germ in $z$;
   - (14) for the top pages and (21) for the lower pages;
   - (J): `selectCT` is minus the principal part of the page sum;
   - (L), (M): each counterterm is one local homogeneous tensor, the same for every $T$ and $y$;
   - (N): the cut-and-graft identity; only 1PI parts with $\omega\ge0$ carry a counterterm;
   - (P): the value at $z=0$ at any $T$, $y$ from the Laurent coefficients at unit scale.
   - One link inside (O) is at depth B only: the labels, fees and signs through the projection (register row 14). It relies on row 2507 for the signs of the unstopped labelled identity (14a); I did not recompute them.
2. Confirmed at depth B: (W), the position coefficients at pairwise distinct points for any number of marks, with the limits $z\to0$ then $T\to\infty$ and $y_*=(\gamma_E-\log4\pi)/2$; the scalar-channel exterior estimate (Z), (AB) with the saving $\rho^2$; the infrared variants of INPUT section 14. Confirmed as conditional logic: (AD), (AE), (AF).
3. Not established by this check and not to be used as established: the order-zero Maxwell identification, (Y), the calibration of INPUT section 9, (AC), (AG), the Ward transfer, and the whole direct exterior expansion (AH) to (AR) with $L_{2,0}=L_{2,1}=L_{2,2}=0$.
4. Imports that nobody here has certified: the release lemmas behind the marks (`priceR`, `Plot`, `portDeck`); for (AF) the release's `Determined`; for (AD) the free detection statement.
5. Kind of result: identities between coefficients of formal series. An ingredient of (S). No estimate at a named coupling. No movement on (G). No band endpoint moves.

**Last justified comparison (PLAN 3.4).** At depth A: (O). At depth B: (W).

**First unproved step.** Up to (W) I found none, apart from the imports of item 4. After (W) the first claims that this check did not confirm are the order-zero Maxwell identification (INPUT:451-457) and (Y). The first step that INPUT itself leaves without proof is $L_{2,3}=0$ (INPUT:877-883), which is formulated on top of the OPEN rows 40 to 44; then a map between ultraviolet schemes; then the link from the formal reference to the physical theory. Details in 8.4.

**Correction.** None. No usable estimate had to be cut back. One provenance note for the lead is in 6.2 (the lead's rerun of the author's files very probably ran under Lean 4.37.1).

**PLAN triggers.** No K1, K2 or K3. No discrepancy trigger. No repair slot is earned. How S+ counts under rule 13 (c) is not mine to decide; under both readings on record, further S work needs a new decision (section 9).

**My Lean file.** `~/ym4d-runs/check-2521/Check2521.lean` on the Mac mini (copy in `~/ym4d-lead/check-2521/work/lean/`): 42 theorems, Lean 4.36.0, exit 0, plain `decide`, `omega`, `simp only` and proof terms, axioms within `propext`, `Classical.choice`, `Quot.sound` (6 theorems use none). It checks integer bookkeeping, finite array identities and the cut-and-graft bijection on nine graphs. It checks no analytic statement (section 10).

## 2. The comparison at its actual scale, scheme and insertion scope

PLAN's order line for this check is: "Reconstruct the comparison at the actual scale, scheme and insertion scope." This section is that reconstruction. Every statement about N in it is CHECKED by me against the files in section 0. INPUT:27-71 says the same things. I found no difference between INPUT's description and the source.

### 2.1 The November side

- Fields (`M/Landau`, `M/Properties`): $A_\mu$, $c$, $K_\mu$, $c^*$ with dimensions 1, 1, 2, 2, parities 0, 1, 1, 0 and ghost numbers 0, 1, -1, -2. This is INPUT:31.
- Line at log length $s$, $r=e^s$, $P=q^2$ (`G/Lines`, `M/City/Lines`): the full line is `2 * halfD`. Its $AA$ entry is $2r^4e^{-r^2P}(P\delta_{\mu\nu}-q_\mu q_\nu)$ and its $cK$, $Kc$ entries are $2r^4e^{-r^2P}\,iPq_\mu$. This is INPUT:39-43. A line between fields of dimensions $d_i,d_j$ obeys $C_s(q)=e^{(4-d_i-d_j)s}C_0(e^sq)$.
- Bulk vertices (`M/Motif/Receipt`): `χ = single 1 B₁ + single 2 B₂`, cubic and quartic, as in INPUT:33-37.
- Histories (`G/Diagram`, `G/Enumeration`, `G/Ladder`, `M/Dock/Recipes`): `lit`, `close`, `merge`. `ambient n` lists the bulk histories at order n: both orders of every positive split, fee 1/2 on a bulk merge. `insertions h n` lists the one-mark histories: bulk on the left with positive order, the mark side on the right, no fee. Every entry carries a ladder of closes of length up to `rankRoom`. A close uses half the shell and both ordered ends.
- One node (`G/Block`): `integrateRen h V = ⟨X + single 0 W, W⟩`, where `X = integrateShell h V` applies `scaleIntegral ℓ h 0 z` on page ℓ, and `W = selectCT h X`.
- Pole selection (`G/Block`, `M/Pearl/Flats`): `poleBound X` is the least n with `Rent X n`, and 0 if there is none. `Rent X n` quantifies over all page indices, all words and all test levels. With `b = poleBound X`, `selectCT h X` is $-\sum_{i<b}z^{\,i-b}a_i$, where $a_i$ is the i-th Taylor coefficient of $z^b\cdot$`Parade X h 0 0`. This is minus the principal part when `Rent` holds. `Parade F h y s` is $\sum_\ell e^{-2z\ell y}\,S_{\ell,h}(s)F_\ell$. So selection is at $y=0$ and at upper log length 0. The result goes to page 0.
- Scale integral (`G/Sector`): a limit over the lower cut plus an explicit tail. The tail has the terms $j<h+1$ and exists only when the page index is not 0.
- Close (`G/Lines`): `closeForce` sends page i to page i+1 and uses `radialClose (halfD 0) z 0`. At test level m, `radialClose` is the constant `tenorK z y * gage m` times $\int_0^\infty t^{2z+1}\,\mathcal D^{m+1}(\cdots)\,dt$. This is INPUT's (H).
- Several insertions (`G/Panels`, `G/ManyRoot`, `G/DeepClusters`, `G/NextWick`, `G/PricePin`, `M/Puff`): `clusters` is a recursion on the set of marks and the order. `regularPart F t` is the punctured limit $z\to0$ at finite t. `irRemoved` is the limit $t\to+\infty$ of that, on the empty word, at level 0. `fullGraph` is `bouquet` of it, the sum over set partitions.
- The public coefficient (`N/PerturbativeMatching/GraphCoefficients`): `msbarCorrelationForm` uses `gradedBasis = portDeck G`, `vertexPolynomials = OpenAxis.Plot gradedBasis`, positions `Theater.out (x i)`, coordinates in `Theater.Daylight`, and

      msbarLogScale := Real.log 1 + (Real.eulerMascheroniConstant - Real.log (4 * Real.pi)) / 2

### 2.2 The ordinary side

INPUT:49-71 defines it without the November histories. I state it in my words.

- Connected Wick sum of $\exp B$ (bulk) or of the mark times $\exp B$ divided by the vacuum (one mark), on labelled matchings with weight $\epsilon/(p_B!\prod_v r_v!)$.
- Lines are the same shell lines, integrated in log length up to $T$. So $T$ is an upper (long-distance) length on every line. The ultraviolet end is regulated by the dimension only.
- Loop momenta are integrated in dimension $D=4+2z$ by the Gaussian moment rule (A). Each open loop carries $e^{-2zy}\,d^Dq/(2\pi)^D$. Each free index circuit counts $D$. Arrays that belong to a mark stay on the first four axes.
- Subtraction: for every 1PI part $\gamma$ with $\omega=H-d(w_\gamma)\ge0$, $C_\gamma=-K\bar R_\gamma$, where $K$ is the full negative Laurent part and $\bar R_\gamma$ sums the quotient integrals over all sets of vertex-disjoint proper parts with their $C$ inserted. A part through the mark gives a local tensor of the same height. $C$ is computed at $T=y=0$, with open tensor slots, before any trace in the quotient. Loops inside a computed $C$ carry no factor $e^{-2zy}$.

### 2.3 Scale, scheme, order of operations

CHECKED by me (own computation):

1. $e^{-2zy_*}$ with $y_*=(\gamma_E-\log4\pi)/2$ equals $(4\pi e^{-\gamma_E})^{z}$. With $z=-\varepsilon$ this is the usual MS-bar factor $(e^{\gamma_E}/4\pi)^{\varepsilon}$ per loop. `Real.log 1` is 0, so the renormalization scale is 1 in the release's length unit.
2. The factor is on every loop that is still open and on no loop inside a counterterm. By (M) below, the counterterms do not depend on $y$ or $T$. So selecting the poles at $y=0$ and reading the result at $y_*$ is the same as MS-bar at scale 1 with pure-pole counterterms.
3. Order of limits in the public coefficient: all loop and length integrals at finite $T$ and $z\ne0$; then $z\to0$ (`regularPart`); then $T\to\infty$ (`irRemoved`); then the partition sum. INPUT (V) says that the first two limits exist in this order and in the other order on the renormalized sums. INPUT does not commute them on single pole graphs.
4. Index dimension: internal traces are $D$-dimensional; mark arrays and external slots are fixed. Poles are extracted as tensors with open slots at every test level together. INPUT:62 and INPUT:222 state this. Taking a four-dimensional trace before the projection would change finite parts.

### 2.4 Insertion scope and premises

- (14), (O), (21): the bulk kernel on $\sum p=0$ (vacuum included) and one mark at the origin on arbitrary words. Any finite order. Any finite $T$ and $y$. All test levels.
- (W): any finite number of marks at pairwise distinct points of $\mathbb R^4$ (`N/Geometry:57-70`: `separated n` is the set of injective configurations). Nothing is said on the diagonals.
- The marks are `X.optics h v` for `X : Booked B'`. For the public labels, `B' = portDeck G` and `X = OpenAxis.Plot B'`.
- CHECKED by me on the Mini (declarations exist with the cited shape; I did not check their proofs or dependencies):
  - `R0/YM/FVA2/Position/Table:58`: `lemma priceR (x:Film0 G h n): value _ z (invoice G h n x)=seed G x.val z` (`invoice` is defined at line 54).
  - `Table:61-63`: `def Plot (V:Deck G): Booked V`, with the law proved from `invoiceC` (line 59).
  - `R0/YM/FVA2/Press/Deck:50-57`: `def portDeck (G:Gauge): Deck G`, from `born_root` (line 41) and `integrity` (line 46). It takes a `Classical.choice` deck at negative weights.
  - `R0/YM/FVA2/Position/Browse:50-53`: `def seed`.
  - A second lemma named `priceR` exists at `M/Pearl/Group:28` with another statement. INPUT means the one in `Table`.
- These are lemmas of the release, not hypotheses that INPUT adds. Their truth rests on the release build. Nobody in this lane has replayed that build, by rule. INPUT:47 says the same: "I use the supplied source statements as interfaces without certifying their dependencies."
- "Common conventions" means: the same lines, vertices, lifts, colour metric, tensor projection and reference scale on both sides. INPUT makes no claim for another ultraviolet scheme (INPUT:518, INPUT:885). I agree with that limit.

## 3. The load-bearing steps of sections 3 to 5, derived again

Text C: "Derive the load-bearing steps for yourself before consulting earlier verdicts." I did this from the November definitions before I read rows 2507 and 2515. Where my route is the author's route I say "same route". I add no new proof that replaces a proof of INPUT. So PLAN 3.2 ("A new proof supplied by a checker needs its own different-model check before use") does not apply to this section.

### 3.1 (B), INPUT:79-84. HOLD

Take a connected piece with $V$ vertices, $E$ lines, $L=E-V+1$ loops, heights $H_v$ with $\sum_vH_v=4(V-1)+H$, outer word of dimension $d(w)$. Shift all log lengths by $t$. A line gives $e^{(4-d_i-d_j)t}$ and momentum $e^tq$. A vertex of homogeneous degree $H_v-d(w_v)$ gives $e^{(d(w_v)-H_v)t}$. A loop gives $e^{-Dt}$. With $\sum_vd(w_v)=d(w)+\sum_{\rm lines}(d_i+d_j)$ the exponent is

$$4E+d(w)-4(V-1)-H-(4+2z)L=d(w)-H-2zL .$$

The $z$-free part is the theorem `shift_exponent` of my Lean file. A counterterm is a homogeneous polynomial of degree $H_\gamma-d(w_\gamma)$ with no $z$ in its scaling, so it behaves as a vertex of height $H_\gamma$ on page 0. PROVED in INPUT; CHECKED by me (own derivation, same route).

### 3.2 (C), (D), (E), INPUT:86-129. HOLD

This is the step that row 2507 named as the first unsupported step of the predecessor (smoothness of the stripped moment on the closed cube with polynomial derivative bounds). INPUT now writes it out. My check:

- Loop nodes. For a node $e$ with $\ell_e>0$, (B) applied to its subtree gives the factor $u_e^{d_e-H_e-2z\ell_e}$ and the unit-scale function at momenta $u_ep$.
- Tree nodes. A maximal subtree with no close has no loop integral. Each of its lines is $2\rho^4e^{-\rho^2P}\times$(polynomial) with $\rho$ the product of the ratios on the path to that line, and its momenta are forced. So the subtree gives $\prod_eu_e^{4|E(D_e)|}$ times a function that is smooth in the ratios. No ratio is divided. This matters for a mark of large height, where $d_e-H_e$ is very negative and no $z$ regulates a tree.
- After (C) is stripped, the integrand is a polynomial in $(u,Q,p)$ times $\exp(-|Q|^2-|BQ+bp|^2)$, where $B,b$ have polynomial entries in $u$. So $M_0=I+B^\top B\ge I$ for every real $u$, not only on the cube.
- The Gaussian integral in dimension $D$ gives $(4\pi)^{-LD/2}J^{-D/2}e^{-Q_0(p)}$ times a polynomial in $p$, in the entries of $M_0^{-1}$ and in $D$, with $J=\det M_0\ge1$ and $Q_0\ge0$. Hence the stripped function $f(u,z,p)$ is a composition of polynomials, of $1/J$ and $J^{-D/2}$ with $J\ge1$, and of $e^{-Q_0}$ with $Q_0\ge0$ quadratic in $p$. It is smooth on $[-1,2]^E\times\mathbb R^{\dim p}$, entire in $z$, and every derivative is bounded by a power of $1+|p|$. That is (E).
- I checked the recurrences of INPUT:106-120 ($N_r$, $U_r$, $V_r$, the bound for $e^{-Q_0}$). They are crude and correct. Example: from $J\cdot(1/J)=1$, $|\partial^\beta(1/J)|\le J^{-1}\sum_{0<\gamma\le\beta}\binom\beta\gamma|\partial^\gamma J|\,|\partial^{\beta-\gamma}(1/J)|\le2^rA_rU_{r-1}$.

PROVED in INPUT; CHECKED by me (own derivation of the structure, same route for the constants). The corner determinant $1+a^2+b^2$ of INPUT:23 is `det_chord` in my Lean file.

### 3.3 (F), (G) and the actual scale integral, INPUT:131-151. HOLD

- With $\beta_e=-H_e-2z\ell_e$, the remainder term of (F) is $u^{-2z\ell_e}\,O(1)\,du$ near 0. It converges for $\Re z<1/(2\ell_e)$. The jet terms give $f_j/(\beta_e+j)$. The denominator vanishes at $z=(j-H_e)/(2\ell_e)$. Near 0 only $j=H_e$ is resonant. For $|z|<1/(4\ell_{\max})$ the other denominators have modulus at least 1/2. So there is one punctured disc and one pole bound for all words and all levels of a finite history. This uniformity is what `Rent` needs.
- For $\Re z$ very negative, (F) is the plain integral. So (F) is the analytic continuation of the convergent parameter integral. This is a real continuation on a connected half-plane, not a formal rule.
- `scaleIntegral`: at a lower cut $\delta$ the jet terms integrate to $f_j(1-\delta^{\beta+j})/(\beta+j)$. The tail of `G/Sector` adds $f_j\delta^{\beta+j}/(\beta+j)$ for $j\le H_e$. The remainder converges. So the limit over the cut exists for small $z\ne0$ and equals (F). On page 0 there is no tail and the node is a tree, which is integrable. I checked this against `G/Sector`.

PROVED in INPUT; CHECKED by me (own derivation from `G/Sector`).

### 3.4 (H), (I): the close and the interchange, INPUT:153-181. HOLD

- Normalization. On $e^{-at^2}$: $\mathcal DR=R'(t)/t$ for even $R$, so $\mathcal D^{m+1}e^{-at^2}=(-2a)^{m+1}e^{-at^2}$ and $\int_0^\infty t^{2z+1}e^{-at^2}dt=\Gamma(1+z)/(2a^{1+z})$. The prefactor of (H) times these is $(2\pi)^{-D}(\pi/a)^{z-m}$. This is the Gaussian integral over the $2(z-m)$ directions outside test level $m$, with the measure $d^Dq/(2\pi)^D$. I checked the prefactor against `tenorK` and `gage` in the source.
- Second route (mine, and row 2507's): integration by parts $m+1$ times turns $\Omega_{2(z-m)}\int t^{2(z-m)-1}R\,dt$ into the formula with $t^{2z+1}\mathcal D^{m+1}R$. The trace rule (trace at level $m+1$ plus $2(z-m-1)$ times one fresh diagonal, `M/Arts/Tall`) is the $D$-dimensional trace.
- Interchange. The parent's unit shell gives $e^{-|x|^2-t^2}$ times a polynomial. The child, with all its Taylor jets and remainders from (G), is bounded by a power of $1+|x|+|t|+|p|$ by the induction hypothesis (E) to (G) on unrestricted momenta. So every integrand is dominated absolutely. Fubini and differentiation under the integral follow. The radial weight $t^{2z+1}$ is integrable at 0 for $\Re z>-1$. INPUT:171 claims that the sum of the absolute coefficients of $(t^{-1}\partial_t)^k$ grows by a factor of at most $2k+1$ at the next step. That is correct by the product rule, because $|j-2k|+1\le2k+1$ for $0\le j\le k$.
- What this buys: the nested object of the evaluator (integrate the inner loop, continue in $z$, then integrate the outer loop) equals the continuation of the joint parameter integral. No common strip for the radial integral and the bare ultraviolet integral is used. INPUT states this at INPUT:239 and it is correct: the comparison is made on the Gaussian (A), in the left parameter half-plane, and (H) is used only near $z=0$.

PROVED in INPUT; CHECKED by me (normalization by my own computation and by a second route; domination re-derived, same route).

### 3.5 (J): `selectCT` is minus the principal part, INPUT:183-194. HOLD

- By 3.3 every page of a preparation has, on one disc, a pole of bounded order with coefficients that satisfy the `veg` bounds on every linear chart. So `Rent X b` holds for some $b$. I checked in `M/Arc/Terrain` (lemmas `hike`, `ride`) that `veg` is: smooth, and for each derivative order a bound $C((1+|z_i|)(1+\|p\|))^l$ uniform in the index. This is the "bound form of veg" of INPUT:187.
- Then `poleBound` is the least such $b$ and the formula of 2.1 gives $-K\sum_\ell X_\ell$ at $y=T=0$, whatever the least $b$ is.
- New assumption tested: `Rent` quantifies over all words and levels, also off the conservation locus in bulk mode. If `Rent` failed, `poleBound` would be 0 and `selectCT` would be 0 without warning. INPUT proves the sector lemma on the routing extension to all words (INPUT:77, INPUT:187), so the premise is covered.

PROVED in INPUT; CHECKED by me against `G/Block`, `M/Pearl/Flats`, `M/Rock/Fell`, `M/Arc/Terrain`.

### 3.6 Locality: (K), (L), (M), INPUT:196-229. HOLD

- $U(T_2,0)-U(T_1,0)$ is the integral over $s\in[T_1,T_2]$ of the last edge at $s$ acting on the full renormalized children at $s$. On the left parameter half-plane this is the splitting of the range of the last length. It continues. The children are holomorphic by the induction (claim 3), and a bridge or a close at a finite scale keeps holomorphy (3.4). So the pole part of $U(T,0)$ does not depend on $T$.
- From this, (L). Let $T\to-\infty$ and expand the smooth coefficients at $p=0$. Terms with exponent $k+d-H<0$ must vanish, the term with exponent 0 must be constant in $T$, terms with positive exponent go to 0. So each negative Laurent coefficient equals its homogeneous Taylor part of degree $H-d$, and is 0 if $H<d$. I re-derived this.
- (M): I verified $U(T,y;p)=e^{-(d-H)y}U(T+y,0;e^{-y}p)$ by substitution. With homogeneity the pole part is $-C(p)$ for every $y$.
- Consequence used later: a counterterm is one local tensor, the same at every $T$ and $y$, and it carries no length of its own.

PROVED in INPUT; CHECKED by me (own derivation, same route). This is the standard statement that the derivative of a prepared graph in the cutoff is finite; INPUT proves it for this evaluator without a forest theorem.

### 3.7 Top pages and (14), INPUT:231-239. HOLD

- Each stop removes at least one close. So the top page of a history is the sum of its sectors with no stop.
- For distinct lengths there is exactly one sector: the root is the longest edge, and so on in each piece. The region of a sector is $\{s_{\rm child}\le s_{\rm parent}\}$, a product of intervals in the ratios. The sectors tile $(-\infty,T]^E$ up to ties.
- On the left parameter half-plane the sum of sector integrals is the parameter integral of (A). Both sides are meromorphic on a connected set (3.3). They agree as germs at $z=0$.
- The labels and weights of the sectors are those of the labelled-shell identity (14a). Row 2507 checked (14a) with its own derivation. I read the enumeration and fee definitions again (2.1) and they agree with INPUT:247-253.

PROVED in INPUT; CHECKED by me. Hypotheses: finite order; the words and levels of 2.4; any finite $T$, $y$.

### 3.8 Labels through the projection, INPUT:245-255. HOLD, with a stated reliance

- Padding: a bulk tree of order $n$ has $n+2$ legs, a marked one $n+k\le n+h$; each close removes two. So the ladder length `rankRoom` is enough (`bulk_legs`, `marked_legs`, `padding_bulk`, `padding_marked` in my Lean file).
- Inside a stopped node the sum over labelled contributions can be projected term by term, because (J) is linear on the proved domain. A bulk part is tested at zero net momentum also below a mark, because `bridgeTerm` gives the conserved word to the left child.
- Reliance: the Koszul signs, fees and orientations of the unstopped identity were checked by row 2507 (its rows 1 to 17, with kernel-checked sign and rank facts). I did not compute those signs again in full. I checked that INPUT's extension to stopped nodes uses only linearity and the unchanged boundary data.

### 3.9 Cut and graft, (N), INPUT:257-279. HOLD

- Expansion. $R_{\rm child}=X_{\rm child}+c_{\rm child}$ and the parent operation is linear in each child. So $X_\sigma$ is a sum over the sets $A$ of stopped nodes. $A$ is any antichain of nodes other than the root. Two nodes of an antichain lie on the two sides of a splitting deletion, so their edge sets share no vertex.
- A stopped node is context-free: $c_\rho$ depends only on its subtree and its exposed half-edges, and by 3.6 it is the same local tensor at every running length. So it has no length to order against the outside edges.
- The inverse map: given vertex-disjoint proper connected parts $S$, a sector $\tau$ of $\Gamma/S$ and a sector $\rho_\gamma$ of each part, there is exactly one $(\sigma,A)$. The reason is that deleting an outside edge splits $\Gamma$ exactly when it splits $\Gamma/S$, since every part is connected.
- I tested this bijection in three ways. (i) I re-derived it. (ii) GUIDE, not a proof step: an exhaustive Python enumeration on 11 multigraphs, section 11. (iii) Lean kernel, section 10: on nine named multigraphs the coded map is a duplicate-free bijection (`cg_*`, up to 552 objects), a negative control fails as it should (`control_theta`), and the connectivity transport is proved in general (`same_components`), independently of the author's `Cut.lean`.
- With the bijection and multilinearity in the leaves, $\sum_\sigma X_\sigma=\sum_S\mathcal W^{\rm par}_{\Gamma/S}[c(\gamma)]$ as germs, and $c(\Gamma)=-K(\sum_\sigma X_\sigma)$ at $T=y=0$ by linearity of $K$.

PROVED in INPUT (written proof). The finite tests support it; they are not the proof.

### 3.10 Only 1PI parts survive, INPUT:281-285. HOLD

Induction on the number of edges. If $\gamma$ has a separating edge $e$, every proper connected part through $e$ still has $e$ separating and has zero stop. The surviving sets $S$ are pairs of choices on the two sides, a whole side included. The preparation is then (bridge integral) $\times R_U\times R_V$. The bridge integral is $(P\delta-qq)\,P^{-2}\,(1-(1+R^2P)e^{-R^2P})$, regular at finite $R$ and at $q=0$. $R_U$ and $R_V$ are holomorphic by 3.6. So the preparation has no pole and $c(\gamma)=0$. Trees and negative degree give 0 by 3.6. What remains is the recursion of 2.2. CHECKED by me (own derivation, same route).

### 3.11 (O), (21), (P), INPUT:287-310. HOLD

- (O): sum 3.9 over the labelled matchings with the weights of 3.8 and add the root stop where it is eligible. The left side is the evaluator's sum over histories and pages with the weights $e^{-2z\ell y}S_{\ell,H}(T)$. The right side is the ordinary $R$ of 2.2.
- (21) is (O) minus (14) at $T=y=0$. Both differences that BRIEF-2520 asks about are zero as full germs, positive Laurent tail included.
- (P): the constant term of $\sum_\ell e^{(d-H)T}e^{-2z\ell(T+y)}\sum_ja_{\ell,j}(e^Tp)z^j$ is the formula (P). I verified it by expansion. For the empty word and positive height it tends to 0 as $T\to\infty$.
- "Regular total": the sum (O) is holomorphic at $z=0$ by 3.6, and `regularPart` reads its value as a genuine punctured limit.
- The four cases that BRIEF-2520 names ("divergent subgraphs with the mark, overlap, local tensor insertions and the overall subtraction"). A part that contains the mark: it is stopped like any other node, its tensor is local of the mark's height (3.6), and the bijection of 3.9 is a statement about edge sets that does not depend on which vertex is the mark. Overlap: two overlapping parts never lie in one set $S$; each occurs in the sum over $S$, and the left side reaches them through different sectors. The test graphs of sections 10 and 11 contain overlapping parts (theta, $K_4$ minus an edge, $K_4$). Local tensor insertions: 3.6 and the context-free stop of 3.9. Overall subtraction: the root stop, the second equality of (N).

PROVED in INPUT; CHECKED by me. Exact hypotheses: finite perturbative order; bulk on $\sum p=0$, or one mark on arbitrary words; all test levels; any finite $T$, $y$; the lines, vertices, lifts and tensor projection of section 2; the marks of 2.4. Strongest surviving statement: (O) as written, which contains (14) and (21).

## 4. Several insertions, regulator removal and (W), INPUT:312-425

Depth of this part of the check: I read every step, re-derived each one in place on the author's route, and compared the operations with the source. I did not build a second independent derivation, and I did not chase the constants. The verdicts are HOLD at that depth.

### 4.1 (Q) and the cluster recursion, INPUT:316-336. HOLD

- Count of integrations: a connected graph with $p_B$ bulk vertices and $|S|\ge1$ marks has $E-(p_B+|S|)+1$ cycles, and each mark after the first has a free net momentum. The total is $E-p_B$ (`integrations` in my Lean file).
- Source match, CHECKED by me against `G/ManyRoot`, `G/DeepClusters`, `G/NextWick`, `G/Registered`, `M/Rake/Cluster`:
  - `picks s` is the set of nonempty subsets that do not contain the least mark. Each split of the marks into two nonempty sides is listed once.
  - `touchPair` sums all order splits and uses `sepCost s t = rootX t - rootX s`, the anchor difference $x_U-x_S$ in the phase.
  - `wickJoin u U z y F H` is `radialClose` on the shuffle product minus the two terms where both new ends fall in one factor. What is left is one line between the two sides with a free momentum. The two subtractions are not pole projections.
  - `groupedTree` is a forced bridge to a bulk tree of positive order, with the marked side at a lower order.
  - `pinTower` adds runs of closes on top; `runCloses` integrates each new length (`mend` is $\int_{-\infty}^x$).
  - `IntegratePins` carries the source comment "No extra subtraction hidden in this integral".
- So the recursion is the largest-edge recursion of section 3 for a component with two or more marks: close, bulk bridge, or a join of two marked sides. I did not compute again the Koszul sign of the two cross assignments in `wickJoin`; INPUT:334 argues it from section 5.

### 4.2 (R), (S), (T): no new pole at separated points, INPUT:338-363. HOLD

- A terminal mixed node has no mixed child. A close or a bulk split would leave a mixed child. So a terminal node joins two sides with one mark each, and its own unit momentum has the phase coefficient $(x_U-x_S)/r_e$. No ancestor uses that variable, and no phase lies below it. Hence $|\xi|^2\ge\delta^2\sum_{\rm terminal}r_e^{-2}$, which is (S).
- Completing the square with a real linear phase gives the factor $\exp(-\xi^\top M_0^{-1}\xi/4)$, bounded by $\exp(-|\xi|^2/(4C))$ because $M_0\le CI$ on bounded lengths. This is (R).
- Every mixed node has a terminal descendant with a shorter length. So every negative power of a mixed length, and the extra factor $\prod r_e^{-N}$, is absorbed by $\sup_{x\ge0}(1+x)^Ae^{-\delta^2x^2/(4C)}<\infty$. This is (T). The mixed length integrals converge at the short end with no subtraction.
- Physical reading: at separated points the only ultraviolet divergences are inside pure parts (at most one mark). This is the expected statement. INPUT:369 adds, correctly, that it gives no rule on the diagonals.

### 4.3 Nesting, holomorphy and the forest for clusters, INPUT:365-369. HOLD

Same mechanism as 3.4 and 3.6, with the Gaussian $e^{-r^2(|x|^2+t^2)}$ at a fixed positive length and phases of modulus one in fixed axes. The cut-and-graft of 3.9 applies with stops at pure nodes only. Result: at finite $T$ the cluster germs of the evaluator equal the ordinary connected Wick sums with pure MS forests.

### 4.4 The long end, (U), (V), INPUT:371-405. HOLD

- Table of force exponents (INPUT:386-393): close $d-1$, two marked sides $d-2$, bulk on the left $d-1$. These are `long_table` in my Lean file. A pure child has exponent $d-H$ by (K) on a small circle and the maximum principle.
- For a nonempty output, $d\ge1$ and the integral up to $T$ keeps the exponent with one more power of $1+T$. For the empty word the force is bounded by $C(1+s)^ae^{-(1-2\eta E_0)s}$, so the tail beyond $T$ is (V). The limit $T\to\infty$ is locally uniform on a small disc in $z$, with position derivatives on compact separated sets.
- The estimate uses only polynomial bounds in the scaled momentum $P=e^sp$. It uses no decay in the unscaled momentum. It is power counting for dimension-four couplings and fields of dimension at least one. It is not a gap statement and INPUT:375 says so.
- Order of limits: first $z\to0$ at finite $T$, then $T\to\infty$, as in the source. Proved on the renormalized sums only.

### 4.5 Partition sum and (W), INPUT:407-418. HOLD, with conditions

- `bouquet` (CHECKED by me in `M/Puff`): `Cheer` is $\sum_{j\le|S|}\frac1{j!}$ of the $j$-fold convolution over ordered subset splits and order splits. The empty cluster is 0. So it is the moment from the connected marked components; the empty tuple gives 1 at order 0.
- Basis (CHECKED by me in `M/Theater/Horizon`): `Letters B ⟨i,j,k⟩` equals `(Indigo B i j k).val` (lemma `letS`). It does not depend on the common bound. `Daylight h` is the basis made of these letters. So enlarging the common sector pads the coordinates with zeros.
- (W) then says: `graphCorrelation` at order $k$ on separated points equals the order-$k$ coefficient of the normalized Wick moment of the same lifted polynomials, with the prescription of section 2, at $y_*=(\gamma_E-\log4\pi)/2$.
- Conditions: the marks and labels of 2.4; the colour convention as INPUT:418 cites it (not read by me; it fixes a normalization that is the same on both sides); finite order; separated points.

### 4.6 The scale check, INPUT:420-425. HOLD

$-4p_B'-e+4E'-(4+2z)(E'-p_B')=-e-2z(E'-p_B')$ (`scale_check`). So a common dilation by $e^t$ of the positions equals a shift of $y$ by $t$ times $e^{-et}$, and the rescaled value is a polynomial in $t$ at fixed order. This is simultaneous scaling only. INPUT:425 says so.

## 5. Calibration, exterior estimates and the operator product part, INPUT:427-811

This part of INPUT goes beyond what BRIEF-2520 asked first ("If both hold, advance the next necessary equality as far as possible"). I read all of it. I verified some claims step by step. For the others I record exactly what I did and did not do. OPEN below means: argued in INPUT, read by me, no failed step found, not verified to the standard of a written proof by this check. It does not mean that I found a gap.

### 5.1 (X), INPUT:435-451. HOLD

From 2.1, with $u=r^2$, the $AA$ line is $u\,e^{-uP}(P\delta-qq)\,du$. The scalar multiplier is $\int uPe^{-uP}du$ over $[\epsilon^2,R^2]$. Integration by parts gives $\epsilon^2e^{-\epsilon^2P}-R^2e^{-R^2P}+\int e^{-uP}du$, which is (X) in position space. The limit is $\int_0^\infty(4\pi u)^{-2}e^{-|x|^2/4u}du=1/(4\pi^2|x|^2)$. The self-pair power $R^{2-D-j}/(2-D-j)$ is regular at $z=0$. CHECKED by me (own computation).

### 5.2 Order zero against the Maxwell reference, INPUT:451-457. OPEN

INPUT identifies the order-zero cross pairings with `wickMonomial` of `N/FreeFields` through `Echo`, `Bread`, `DataK` and `MaxwellReference`. I did not read those files. The argument (curl of the potential, shell equations, Taylor factorials) is plausible. Not verified.

### 5.3 (Y), the signed first-order triangle, INPUT:459-498. OPEN

Verified by me:

- The two array identities of INPUT:477, on the release's arrays times $\sqrt2$, in the kernel and from my own transcription of `MSPositionCubic:21-31`: `chiral_contraction` (same chirality, symmetric part equals $2\delta_{pr}\delta_{ab}$, hence $\delta_{ij}P/2$ after the factor 1/2 and contraction with $q_aq_b$), `chiral_complete`, `chiral_difference` (the two completeness sums differ by $2\epsilon_{abcd}$), `chiral_orthogonal`, and `orient_eps` (`orientation` is the Levi-Civita symbol).
- The valence statement of INPUT:483 (`valence`).
- By hand: $-\frac12F^0\cdot Q$ and $-2\sum_rF^-_r\cdot Q^-_r$ differ by a total divergence (INPUT:485-487).

Not verified: the complete signed normalization, the factor 6, the contact terms and the exterior, primary and secondary pieces against `MSPositionCubic:49-90`, and the discarded-term argument of INPUT:479-483. So (Y) stays OPEN in this check.

### 5.4 Section 9, the common calibration, INPUT:500-518. OPEN

The claim is that the same menu gives the same formal conversion and the same smooth adjustment on both sides. It rests on about ten November files that I did not read. Given (W), it is natural that identical inputs give identical outputs. But INPUT claims more (the defining conditions `RawValid`, `ConversionValid`, and the existence properties of the numerical adjustment), and I did not check those. INPUT:518 states the limit of the claim correctly: a shared lift and a shared test prescription, no equivalence of schemes.

### 5.5 Section 10: colour, (Z), (AA), (AB), INPUT:520-566. HOLD at step depth

- Colour: an invariant tensor with one adjoint leg is an invariant vector, which is central, which is 0 for a simple nonabelian algebra (`N/Geometry:25-45`: `IsSimple` contains the nonabelian condition; CHECKED by me). So nonzero nonempty outputs have at least two legs and $d\ge2$. Nonconstant marks have height at least 2. The improved exponents are $d-2$, $d-4$, $d-2$ (`long_table_improved`).
- (AA): the open-word form of 4.6 gives $K_{\rho x}(s,y;e^{-s}P)=\rho^{d-e_I}K_x(s+t,y-t;e^{-(s+t)}P)$; with exponent $d-2$ this is $\rho^{2-e_I}e^{(d-2)s}$.
- Crossing blocks: I went through the four cases of INPUT:547-556 (close or bulk split on a crossing child; join with a crossing child; both sides contain shrinking marks, which gives $\rho^{4-e_I}\le\rho^{2-e_I}$; first join of an internal and an exterior side). In the last case the phase $e^{ie^{-s}a\cdot X}$ with $|a|\ge c$ gives $e^{ls}$ per integration by parts in the unit momentum, against a loss $e^{-M's}$ that does not grow with $l$. I checked the level-zero reduction of (H) used there: at $m=z=0$, `gage 0` is $-1$, $\int_0^\infty t\,\mathcal DR\,dt=-R(0)$, and the level-1 trace minus two fresh diagonals is the four-dimensional trace.
- Sum over partitions: no crossing block gives the product of the two moments; each crossing block saves $\rho^2$; an internal block costs $\rho^{-e_J}$ times logarithms. This is (Z).
- (AB) against the source: I read `R0/MSOrdinaryOPE:20-64`. With $p_{0,k}=e^{-et}A_k(a;e^{-t}x)\mathbf 1$, weight one zero, the `truncation` at horizon $h\le1$ is $\sum_jA_j(a;\rho x)A_{k-j}(b;y')$ and the required residual is $c(1+t)^L\rho^{h+1-e}$. So (Z) is the `exterior` field at horizons 0 and 1, not the structure `ExteriorExpansion`, which asks for all horizons. INPUT says exactly this.

Depth: each step re-derived in place; uniformity of the constants in $y$ and in the derivative order accepted as argued.

### 5.6 Section 11, INPUT:568-632

- (AC), order-zero coefficients at all weights: OPEN. It depends on 5.2.
- (AD), (AE): HOLD as conditional statements. From the `exterior` field at horizon $w$, after the subtractions and multiplication by $e^{-(e-w)t}$, what remains is $A_0(p_{w,k}(t,x),b;0,y')+O((1+t)^Be^{-t})$. A left inverse of finitely many free probes gives (AD). (AE) is Lagrange interpolation at the nodes $js$: $\prod_{l\ne j}\frac{0-ls}{js-ls}=\prod_{l\ne j}\frac{-l}{j-l}$; the weights are bounded and the errors go to 0. Conditions: the expansion exists, and the free detection statement of `N/FreeFields:99-110` (CITED by INPUT; not read by me).
- (AF), transfer: HOLD given (W). I checked it against `MSOrdinaryOPE`: `ExteriorExpansion` and `Valid` use the correlation only in `exterior`, at $(e^{-t}x,y)$ and at $(0,y)$. For large $t$, uniformly on the compacts, these are separated configurations. All other fields do not contain the correlation. So `graphCorrelation` and the ordinary moments (with any values on the diagonals) have the same witnesses and the same readers. The existence of a reader is then the imported `Determined`, which INPUT does not prove and which nobody here has checked.
- (AG), conversion: OPEN (`FormalConversion` not read).
- Ward data: OPEN (`WardIdentities`, `StressTensor` not read).

### 5.7 Sections 12 and 13: the direct exterior expansion, INPUT:633-798. OPEN

- What INPUT does: flow equations (AH), (AI) for the grouped insertion; local subtractions (AK) fixed by zero-momentum Taylor coefficients in the long limit; the bound (AJ) and, with spectators, (AL); the exact criterion (AN) for the output to lie in the physical sector; then $L_{2,0}=L_{2,1}=0$ and, by a constant abelian background, $L_{2,2}=0$ (AP).
- This is a construction of a perturbative operator product expansion in a gauge-fixed space, written out in about 160 lines. I read it critically. The pieces I tested pass: the two exponent sums of INPUT:674-678 (`residual_table`); the convergence of (AK) ($d+|\nu|-h-1\le-1$); the classification (AO); the exponent (AQ), negative at $z=0$ (`return_path`); the mechanism of (AP) (a constant commuting background is a pure gauge; the phase $e^{-i\sigma\beta v\cdot(x_i-x_l)}$ is an adjoint rotation under which each film is invariant).
- I did not verify the inductions of (AJ) and (AL), the equivalence claimed for (AN), or the distributional steps of INPUT:786-798 to the standard of a proof. One check at this depth is not enough to let a later proof stand on them.
- So (AH) to (AR) stay OPEN: no failed step, not usable as established.

### 5.8 Section 14, infrared variants, INPUT:800-811. HOLD at step depth

With multipliers $m_e(s)$ equal to 1 below $T$ and 0 above $T+c$, the extra strip integral acts on renormalized children and is holomorphic (as in 3.6), so the poles and the stops are unchanged. On the strip the exponents propagate (`strip_table`), and a band of width $c$ costs a constant. The empty-word strip tends to 0 by the negative force exponent. This is the mechanism of 3.6 and 4.4 again. The claim is only about the long-distance cutoff. INPUT:802 and INPUT:811 say so.

## 6. The author's falsifier, controls and Lean record

### 6.1 The falsifier, INPUT:11 and INPUT:17-23

- INPUT:11 states the criteria and says that they were fixed before the test, as BRIEF-2520 asked. The author's `checkpoint.md` holds only the final state (3 lines), so the files do not show the order. The statement is the author's; I cannot confirm it from the files.
- What was run: one example (a height-six mark, a cubic vertex, three parallel lines). The arithmetic is right. The inner two-line part has word dimension 2 and height 6, so degree 4. In the quotient the loop gives $r^{(4-2)-(4+2z)-4}=r^{-6-2z}$. This is (B) with $d=0$, $H=6$, one open loop: page one. Weighting the collapsed loop again would give $r^{-6-4z}$. I checked these powers by hand.
- What it can show: a wrong page count or a wrong scale power in this one example. What it cannot show: the cancellation of poles, the tensor residue, or any all-order statement. INPUT:11 and INPUT:23 say this in plain words.
- Its Lean part has no power to discriminate. `theta` compares a generated list of the six orders of three names with a list typed by hand. `normalized` and `scaling` are numeral facts ($2\cdot2=2^2$, $2-6+4=0$, $4-2-4-4=-6$). `allFaces` is $(1+a^2)(1+b^2)=1+a^2+b^2+(ab)^2$. None of them contains the evaluator or the ordinary recursion. A wrong matching claim would pass all four. This is a finding about the test, not about the mathematics.
- Verdict on the claim "No falsification of matching here": HOLD. It is true and it is weak.

### 6.2 The author's kernel record, INPUT:813-863

- Reproduction (a reproduction only, not an independent check): I ran the author's three files under Lean 4.36.0 on the Mini. Exit 0 each. The 13 axiom lines are identical to INPUT:833-858. Logs: `work/lean/logs/repro-*.log`.
- The two failed first attempts are in `probe.log` and `probe2.log` with `sorryAx`, as INPUT:819-826 reports.
- What the kernel checked there (FINISH rule 13 (e)): list equality and numerals (`Probe`), two finite identities of integer arrays, one valence implication and exponent sums (`Calibration`), a general lemma on walks under a quotient and one exponent sum (`Cut`). INPUT:817 says the same and claims no more.
- `sameChirality`, `decomposition` and `theta` use `decide +kernel`. The footer of BRIEF-2520 allowed that.
- Note for the lead, on provenance only. `lead-Probe-lead-rerun.log` shows `'S2520.allFaces' depends on axioms: [propext, Classical.choice]`. INPUT:837 and my reproduction under 4.36.0 show `[propext]`. The default `lean` on the Mini is 4.37.1. Under that default I get the lead's four lines exactly (`work/lean/logs/default-toolchain-Probe.log`, with its version line). The lead's logs have no version line. So the lead's rerun very probably ran under 4.37.1, not 4.36.0 (ARGUED from the matching line). It changes nothing in the result. To pin 4.36.0, set `ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0`, as the author's `kernel.zsh` does.

### 6.3 Controls and obstructions

- The author's second control (INPUT:11, INPUT:23): do the face bounds survive the simplest degenerate corner? At the corner the chord matrix is the identity. The proof (E) covers every face, because $M_0\ge I$ for all real ratios (3.2). HOLD.
- INPUT claims no obstruction and no discrepancy. It names a possible obstruction, a nonzero $L_{2,3}$ (INPUT:877-883), and says "No such value has been found". Nothing in INPUT is used against a route. So no adverse test has to be pinned under rule 14.
- My own control: `control_theta` in my Lean file. The cut-and-graft test fails when the stops are left out. So that test can fail.

## 7. Claim register

Depth of my check per row. A: I derived or verified the statement myself, from the November definitions or from the files, before I read earlier verdicts, and then compared it with INPUT. B: I re-derived every step in place on the author's route and compared the operations with the source; I built no second derivation and did not chase constants. C: read, partly tested, not verified. HOLD is given only at depth A or B.

| # | INPUT lines | Claim | Verdict | Depth | Proof or objection; exact hypotheses; strongest surviving statement |
|---|---|---|---|---|---|
| 1 | 11, 17-23 | Falsifier ran, no falsification | HOLD | A | 6.1. True and weak: the Lean part cannot discriminate. |
| 2 | 29-43 | Fields, lines, vertices, levels of the November side | HOLD | A | 2.1, CHECKED against N. |
| 3 | 45-47 | A `Booked` mark: only $A$ slots, rank $k+a\le h$, degree $h-k-a$; the premises for the public labels | HOLD | A | 2.4. The premises are lemmas of the release at the cited lines. Their proofs are not certified by anyone here. |
| 4 | 51-62 | Ordinary labelled Wick weights; Gaussian rule (A) in dimension $D$ | HOLD | A | 2.2. A definition plus standard Wick counting, which I re-derived. |
| 5 | 64-71 | The ordinary recursion: parts, degree $\omega$, $C_\gamma=-K\bar R_\gamma$, vertex-disjoint proper parts | HOLD | A | 2.2. A definition. It has the standard form of recursive minimal subtraction (ARGUED from my own knowledge; I did not fetch the paper that INPUT:64 cites). |
| 6 | 79-84 | (B) | HOLD | A | 3.1; `shift_exponent`. |
| 7 | 86-104 | (C), (D) | HOLD | A | 3.2. |
| 8 | 106-129 | (E): closed-cube bounds | HOLD | A | 3.2. This closes the step that row 2507 named first. |
| 9 | 131-151 | (F), (G); the evaluator's scale integral is (F) | HOLD | A | 3.3. One disc and one pole bound for all words and levels. |
| 10 | 153-181 | (H), (I): close, interchange, Gaussian identification, tree order | HOLD | A | 3.4. |
| 11 | 183-194 | (J): `selectCT` $=-K\sum_\ell X_\ell$ | HOLD | A | 3.5. Needs `Rent` on all words and levels; INPUT proves it. |
| 12 | 196-229 | Section 4, claims 1 to 3; (K), (L), (M) | HOLD | A | 3.6. Counterterms are local, homogeneous, independent of $T$ and $y$. |
| 13 | 231-239 | Top pages; (14) | HOLD | A | 3.7. Finite order; words and levels of 2.4; finite $T$, $y$. |
| 14 | 245-255 | Labels, fees and signs through the projection | HOLD | B | 3.8. Relies on row 2507 for the signs of the unstopped identity. |
| 15 | 257-279 | Cutting the sectors; (N) | HOLD | A | 3.9; guide on 11 graphs; kernel on 9 graphs. |
| 16 | 281-285 | Only 1PI parts with $\omega\ge0$ survive | HOLD | A | 3.10. |
| 17 | 287-302 | (O) and (21) | HOLD | A | 3.11. Strongest statement: (O) as written. |
| 18 | 304-310 | (P); regular total; decay on the empty word | HOLD | A | 3.11. |
| 19 | 316-336 | (Q); the cluster recursion is the ordinary recursion with several marks | HOLD | B | 4.1; `integrations`. Sign of the cross terms not recomputed. |
| 20 | 338-363 | (R), (S), (T) | HOLD | B | 4.2. Separated points, bounded upper length. |
| 21 | 365-369 | Nesting, holomorphy and pure forests for clusters | HOLD | B | 4.3. |
| 22 | 371-405 | (U), (V): long end; order of the two limits | HOLD | B | 4.4; `long_table`. Not a gap statement. |
| 23 | 407-409 | `bouquet` is the moment from connected components | HOLD | B | 4.5. The formula of `bouquet` is CHECKED by me in `M/Puff`; its inputs are the clusters of rows 19 to 22. |
| 24 | 411-418 | (W) | HOLD | B | 4.5. Conditions: marks of 2.4; separated points; colour convention as cited (not read by me). |
| 25 | 420-425 | Scale check | HOLD | B | 4.6; `scale_check`. Simultaneous scaling only. |
| 26 | 435-451 | (X) and the bounds on the potential | HOLD | A | 5.1. |
| 27 | 451-457 | Order zero equals the Maxwell reference at all degrees | OPEN | C | 5.2. Cited files not read. No failed step. |
| 28 | 459-498 | (Y) | OPEN | C | 5.3. Array identities kernel-checked; the signed normalization not re-derived. |
| 29 | 500-509 | Section 9: formal calibration is common | OPEN | C | 5.4. Cited files not read. |
| 30 | 511-516 | Section 9: smooth numerical choice | OPEN | C | 5.4. |
| 31 | 531-533 | Colour: outputs have at least two legs; improved exponents | HOLD | B | 5.5; `long_table_improved`. Simple nonabelian algebra, invariant films. |
| 32 | 522-529, 535-558 | (Z), (AA) | HOLD | B | 5.5. Uniformity of constants accepted as argued. |
| 33 | 560-566 | (AB): scalar channel through horizon one | HOLD | B | 5.5, compared with `MSOrdinaryOPE:20-64`. Not `ExteriorExpansion`. |
| 34 | 570-582 | (AC) | OPEN | C | Depends on row 27. |
| 35 | 584-609 | (AD), (AE) | HOLD | B | 5.6. Conditional: the expansion exists; free detection (cited, not read). |
| 36 | 611-622 | (AF): the same witnesses and readers | HOLD | B | 5.6, compared with `MSOrdinaryOPE`. Conditional on row 24 and on the imported `Determined`. |
| 37 | 624-630 | (AG) | OPEN | C | `FormalConversion` not read. |
| 38 | 632 | Ward data transfer | OPEN | C | Cited files not read. |
| 39 | 637-655 | (AH), (AI) | OPEN | C | 5.7. |
| 40 | 657-691 | (AJ), (AK) | OPEN | C | 5.7; `residual_table`. |
| 41 | 693-716 | (AL), (AM) | OPEN | C | 5.7. |
| 42 | 718-729 | (AN) | OPEN | C | 5.7. |
| 43 | 731-743 | (AO); $L_{2,0}=L_{2,1}=0$ | OPEN | C | 5.7. Rests on row 40. |
| 44 | 745-798 | (AP), (AQ), (AR): $L_{2,2}=0$ | OPEN | C | 5.7; `return_path`. Rests on row 40. |
| 45 | 800-811 | Section 14: infrared variants | HOLD | B | 5.8; `strip_table`. Long-distance cutoff only. |
| 46 | 813-863 | Verification record | HOLD | A | 6.2. Reproduced under 4.36.0; the record claims no more than it checked. |
| 47 | 877-883 | The stated first open obligation, $L_{2,3}=0$ | OPEN | C | It is INPUT's own open problem. Its formulation rests on rows 40 to 44. The parity remark is `parity_order_three`. |

Count: 33 HOLD, 0 FAIL, 14 OPEN.

Of the 14 OPEN rows none has a failed step. They are OPEN because this check did not verify them (cited November files not read, or a compressed construction that one check at this depth cannot certify). By PLAN 3.5, "OPEN with no failed step is neither" K2 nor K3.

INPUT's scope table (INPUT:869-875), row by row. Row 1: confirmed. Row 2: confirmed at depth B. Row 3: (X) confirmed; (Y) and section 9 OPEN here. Row 4: OPEN here, except the part "through weight one at every order", which is register row 33. Row 5: (AF) confirmed as a conditional transfer; (AG) and the Ward series OPEN here.

INPUT's RESULT line, clause by clause. "the differences in (14) and (21) vanish as full germs at every finite order in the common conventions, with regular total": confirmed. "separated position limits": confirmed at depth B. "shared calibration under its stated premises", "the enlarged exterior expansion (AL)": OPEN here. "No surviving discrepancy was found": I found none either. "Two preliminary Lean tests failed and were corrected": confirmed from the logs. "The public all-weight physical OPE comparison transfers conditionally": the logic (AF) is confirmed; the condition is an import. "Equivalence across arbitrary schemes and the physical mass gap remain unproved": correct.

## 8. Predecessor, new proved input, residual, controls

I read rows 2507 and 2515 only after sections 2 to 5 were derived.

### 8.1 What the predecessor left open

Row 2507's check, section 12 (`plan-S-astra63-check.md:528-548`), lists four items:

1. "First unproved step of the chain: the analytic part of (14)": smoothness of the stripped moment on the closed cube with polynomial derivative bounds, then the interchange in `radialClose`. "ARGUED, not PROVED."
2. "First missing equality (as an identity with no argument): (21)".
3. "After (21): the z -> 0 finite part (`regularPart`), the T -> ∞ limit (`irRemoved`), finite field and coupling calibration (`msbarLogScale`, normalization of `portDeck`), the multi-insertion recursion (`closeM`, `touchPair`, `groupedTree`), `bouquet`, and OPE conversion. All OPEN".
4. "Unverified imported premises: the release's `priceR` (invoice value = seed) and the `Booked` structure of `OpenAxis.Plot (portDeck G)`", and the release build.

### 8.2 What INPUT adds, as checked here

- Item 1 is closed: register rows 7 to 10 (depth A). The proof is written in INPUT; this check confirms it.
- Item 2 is closed: rows 11 to 17 (depth A, row 14 at depth B).
- Item 3 is closed in part: `regularPart`, `irRemoved`, the multi-insertion recursion, `bouquet` and `msbarLogScale` are covered by rows 19 to 25 (depth B). Calibration and the operator product part are argued in INPUT and OPEN in this check (rows 27 to 30, 34, 37 to 44).
- Item 4 is unchanged. It is still an import. I confirmed only that the declarations exist with the cited statements (2.4).

New proved input, in the sense of PLAN 3.3: the germ identities (14) and (O), with (21) as their difference, and with them (J), (L), (M), (N), (P). At depth B also (W). Each is an identity between formal series coefficients at a fixed finite order. Each is an ingredient of (S). None is an estimate at a named coupling. None moves on (G). No band endpoint moves ("Distinguish a proved ingredient of (S) from any movement on (G). No band endpoint moves on this plan.").

### 8.3 The residual, compared in both directions

- Old residual: items 1 to 4 above. New residual after INPUT and this check: the OPEN rows of section 7, item 4, equivalence across schemes, and the link from the formal reference to the physical theory. The new residual is the old one with items 1 and 2 and a part of item 3 removed by proof. Nothing was replaced by a weaker premise. So there is no "strict weakening" claim to test, and no implication to prove in either direction: obligations were discharged, not traded.
- INPUT's own new obligation, $L_{2,3}=0$ (INPUT:877-883), is not on the class of the predecessor's residual. It concerns shrinking clusters of two or more invariant films and the output space of the exterior expansion. (21) concerns the bulk and one mark, for all admissible polynomial marks. (21) does not imply $L_{2,3}=0$: (21) holds also for non-invariant marks, for which a weight-two output is not excluded. $L_{2,3}=0$ does not imply (21): it says nothing about poles. INPUT claims neither implication. I state this only so that the new obligation is not read as a weaker form of the old one.
- The obligation $L_{2,3}=0$ exists only if rows 40 to 44 hold, which are OPEN here. Under the imported `Determined`, INPUT:883 says that (AN) gives the cancellation at every order; that also rests on rows 41 and 42.

### 8.4 First unsupported step

- In the chain from the November definitions to (O): none found. The premises are those of 2.4 and are imports.
- From (O) to (W): none found at depth B.
- After (W), in the order of INPUT: the first claim that this check does not confirm is row 27 (order zero against the Maxwell reference, INPUT:451-457), then row 28, (Y). They are unconfirmed because I did not read the cited files, not because a step failed.
- The first step for which INPUT itself has no proof: $L_{2,3}=0$ on the direct route (INPUT:877-883). Then a map between different ultraviolet schemes (INPUT:885). Then the link to the measured theory (INPUT:885: "No such physical error estimate, reconstruction or spectral lower bound follows from the formal graph estimates here"). I agree with that sentence.

### 8.5 What still fails to distinguish controls

- (14) and (O) are identities of renormalized perturbation theory at fixed order. Their proof uses only: admissible local vertices (homogeneous of degree $H_v-d(w_v)$), the shell lines, and the dimensions of the fields. It uses neither gauge invariance nor the colour algebra. So the same proof gives (14) and (O) for any admissible vertex polynomials in place of $B$ and for any colour algebra. The abelian case is included: there $B=0$, the field is free, and there is no gap. As far as I can see the same holds for (W), because (R) to (V) are power counting at separated points; I did not re-derive (W) for general vertices. Section 10 of INPUT is the first place that uses a simple nonabelian algebra. So no statement confirmed here separates a theory with a gap from one without. This is as BRIEF-2520 set it ("G2 — this is the short-distance Yang–Mills identification, with no claim to control low energies").
- The long-end estimate (V) is power counting on separated points at fixed order. It holds whether or not the exact theory has a gap.
- The author's Lean falsifier does not separate a right matching from a wrong one (6.1). My cut-and-graft test does separate the map with stops from the map without stops (`control_theta`, 6.3 and 10.2). That control is on one graph.

## 9. PLAN rules and triggers

I checked the text and scope of each rule that could apply. I use none of them against a route.

- PLAN 3.2, "One check per return before use". This file is that check for row 2520. "A new proof supplied by a checker needs its own different-model check before use": I supply no new proof. Section 3 confirms INPUT's proofs. My Lean file contains finite tests and two general lemmas that no claim of INPUT depends on.
- PLAN 3.3, "What moves": see 8.2. A proved ingredient of (S). No movement on (G). No band endpoint.
- PLAN 3.4, "An S+ proof is used exactly through its last justified comparison." Determination: the last comparison justified at depth A is (O) (with (14), (21), (P)) at the scope of 2.4. The last comparison justified at depth B is (W). (AD), (AE) and (AF) are confirmed as conditional logic on top of (W). Everything else after (W) is not justified by this check.
- PLAN 3.4, "A genuine scheme-independent discrepancy triggers review of that identification". No discrepancy was found by INPUT or by me. The trigger does not apply.
- PLAN 3.5, stops. K1 "requires an actual counterexample at the stated quantifiers": none. K2 "a failed proof step with room for correction": none. K3 "a failed method": none. "OPEN with no failed step is neither." No kill label applies to row 2520.
- PLAN 3.5 and FINISH rule 13 (c): "two rounds of a line without a proved lemma at a named coupling in the band end that line". Facts for whoever applies it:
  - PLAN 3.5 says: "Count ... row 2506 and S+ as two on that comparison if counted as one line."
  - S+ continues row 2506 on the same comparison. The lead's footer of BRIEF-2520 says so ("rows 2506 and 2507 are the S return and its check that this text continues"), and the G1' line of text S+ starts from row 2507 ("row 2507 confirms labelled shells (14a). The missing comparison starts with their continuation (14)").
  - The lemmas proved by S+ are at fixed finite perturbative order. None is "at a named coupling in the band".
  - Row 2515's check, section 11, proposed this sentence (ARGUED there): "S+ continues the comparison of row 2506 and is recorded as its round two. Rule 13 governs crux rows, which name one inequality at a named coupling or scale; S+ names an identification equality, so rule 13 (c) does not end the S line, and any S work after S+ needs a new decision under rule 4. If the lead or the owner instead treats the S comparison as a crux line, S+ is its last ordinary round whatever it returns, and that use of rule 13 (c) is a test that needs its rule 14 (b) check before it stops the line."
  - FINISH row 2520 records that this is "not yet settled".
  - Under either reading the next step is the same: further S work needs a new decision. Which reading holds is for the lead and the owner. If rule 13 (c) is used to stop the line, that use is a test under rule 14 (a) ("kill verdicts K1-K4") and needs its rule 14 (b) check first. I make no such use here.
- PLAN 3.6, repair. No K2 or K3 arises from row 2520, so it earns no repair slot. The same item says: "No ordinary encore for K1 or an open remainder." The OPEN rows of section 7 are an open remainder. They get no automatic further round under this plan.
- PLAN 3.7, tests. No adverse verdict is issued by this check. Nothing has to be entered in the test registry on account of it.
- PLAN 3.7, review list ("a checked physical-scale or in-band discriminator with a consumer, a checked path, an obstruction changing the choice, a row 2340 trigger ..., exhaustion, or the reset"). The S+ result is not a discriminator at a physical scale or in the band, not a path through the crux, and not an obstruction. Whether "exhaustion" applies depends on the state of orders R and T. That is the lead's bookkeeping, not mine. The item ends: "If none of the scientific triggers fires, take stock and retain the unanswered obligations."
- PLAN 3.4 also says: "Only a checked path through the crux can release the hold on base verification". S+ is not a path through the crux. The hold stays.

## 10. My Lean record

### 10.1 File, toolchain, run

- File: `~/ym4d-runs/check-2521/Check2521.lean` on the Mac mini; identical copy `~/ym4d-lead/check-2521/work/lean/Check2521.lean`. 473 lines. sha256 `a3f5fc60face5ffb9f3f518784a20b33e340d324d278daa3bba5444e259361d5`.
- Core Lean only, no imports. 42 theorems, each followed by `#print axioms`. No `sorry`. No `native_decide`. No `decide +kernel`. Tactics: `omega`, `simp only`, proof terms, plain `decide`. `omega` and `simp only` build proof terms that the kernel checks. The `Classical.choice` and `Quot.sound` lines come from them and from core library lemmas.
- Run: `run.zsh` in the same folder: preflight on `memory_pressure` (80 percent free at the final run, 79 percent at the run before it, 64 percent at all earlier runs), `ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0`, `~/.elan/bin/lean -j1 -M 4000 Check2521.lean`. The export is needed because the default `lean` on the Mini is 4.37.1.
- Result: exit 0, 28.8 s. Log `work/lean/logs/final2.log`, verbatim:

```text
Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
'Check2521.shift_exponent' depends on axioms: [propext, Quot.sound]
'Check2521.bulk_legs' depends on axioms: [propext, Quot.sound]
'Check2521.marked_legs' depends on axioms: [propext, Quot.sound]
'Check2521.padding_bulk' depends on axioms: [propext, Quot.sound]
'Check2521.padding_marked' depends on axioms: [propext, Quot.sound]
'Check2521.integrations' depends on axioms: [propext, Quot.sound]
'Check2521.long_table' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2521.long_table_improved' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2521.residual_table' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2521.scale_check' depends on axioms: [propext, Quot.sound]
'Check2521.strip_table' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2521.return_path' depends on axioms: [propext, Quot.sound]
'Check2521.valence' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2521.parity_order_three' depends on axioms: [propext, Quot.sound]
'Check2521.chiral_contraction' depends on axioms: [propext]
'Check2521.chiral_complete' depends on axioms: [propext]
'Check2521.chiral_difference' depends on axioms: [propext]
'Check2521.chiral_orthogonal' depends on axioms: [propext]
'Check2521.orient_eps' depends on axioms: [propext]
'Check2521.det_chord' depends on axioms: [propext, Quot.sound]
'Check2521.ins_perm' does not depend on any axioms
'Check2521.isort_perm' does not depend on any axioms
'Check2521.strictInc_pairwise' depends on axioms: [propext]
'Check2521.strictInc_nodup' depends on axioms: [propext]
'Check2521.cutGraft_perm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2521.cg_theta' depends on axioms: [propext]
'Check2521.cg_dumbbell' depends on axioms: [propext]
'Check2521.cg_doubleLoop' depends on axioms: [propext]
'Check2521.cg_triangleDouble' depends on axioms: [propext]
'Check2521.cg_twoBubbles' depends on axioms: [propext]
'Check2521.cg_sunsetTadpole' depends on axioms: [propext]
'Check2521.cg_thetaSubdivided' depends on axioms: [propext]
'Check2521.count_sectors' depends on axioms: [propext]
'Check2521.cg_bubbleBridge' depends on axioms: [propext]
'Check2521.cg_k4minus' depends on axioms: [propext]
'Check2521.control_theta' depends on axioms: [propext]
'Check2521.cg_bubbleBridge_perm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2521.cg_k4minus_perm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2521.Reach.trans' does not depend on any axioms
'Check2521.project' does not depend on any axioms
'Check2521.lift' does not depend on any axioms
'Check2521.same_components' does not depend on any axioms
real 28.83
user 25.45
sys 0.77
exit=0
```

`final.log` is the run before this one (sha256 `4a675cff3c36ca61f626761db87c74b57bfd229549ccd807793ba2d25f080500`, 79 percent free, 25.7 s, exit 0). Between the two runs I changed only comments: several line numbers of INPUT in them were wrong by a few lines. No statement and no proof changed. The 42 axiom lines of the two logs are identical.

Axiom summary: 6 theorems with no axioms; 18 with `[propext]`; 10 with `[propext, Quot.sound]`; 8 with `[propext, Classical.choice, Quot.sound]`. Nothing outside the three standard axioms.

### 10.2 Exactly which statements the kernel checked (FINISH rule 13 (e))

A. Integer bookkeeping, by `omega`.

| Theorem | Statement | Used for |
|---|---|---|
| `shift_exponent` | if `sumH = 4(V-1)+H`, `sumWord = dw+sumLine`, `L = E-V+1` then `(sumWord-sumH)+(4E-sumLine)-4L = dw-H` | $z$-free part of (B) |
| `bulk_legs`, `marked_legs` | `(n+2V)-2(V-1) = n+2`; `((n-a)+2VB)+(k+a)-2VB = n+k` | leg counts, INPUT:247 |
| `padding_bulk`, `padding_marked` | `2L ≤ n+2 → L ≤ 2n+2`; `k ≤ h → 2L ≤ n+k → L ≤ 2n+h` | ladder length is enough |
| `integrations` | `(E-(pB+S)+1)+(S-1) = E-pB` | count in (Q) |
| `long_table` | the three rows of INPUT:390-392 | (U) |
| `long_table_improved` | the rows with saving two: `d-2`, `d-4`, `d-2` | INPUT:533 |
| `residual_table` | both sums of INPUT:674-678 equal `d-h-1` | (AJ) |
| `scale_check` | `-4p-e+4E-4(E-p) = -e` | $z$-free part of INPUT:421-423 |
| `strip_table` | `-i-j+(d+i+j-H) = d-H` and the bridge row | INPUT:811 |
| `return_path` | for naturals `j, j', b` with `b ≤ 2`: `b-4-j-j' < 0` | (AQ) at $z=0$ |
| `valence` | `f+l+r=3, f+a+b=3, l+a=2, r+b=2, l<2, r<2` force all five to be 1 | INPUT:483 |
| `parity_order_three` | `3+K = 2+2L → K % 2 = 1` | parity remark, INPUT:883 |

B. Finite identities, by plain `decide`, for the integer arrays $\chi^\pm_p=e_0\wedge e_{p+1}\pm e_{q+1}\wedge e_{r+1}$ with $(p,q,r)$ a cyclic permutation of $(0,1,2)$ (my transcription of `MSPositionCubic:21-31`, times $\sqrt2$).

| Theorem | Statement |
|---|---|
| `chiral_contraction` | for all `s, p, r, a, b`: $\sum_c\chi^s_p(a,c)\chi^s_r(b,c)+\sum_c\chi^s_p(b,c)\chi^s_r(a,c)$ is 2 if `p = r ∧ a = b`, else 0 |
| `chiral_complete` | $\sum_p\chi^+_p(a,b)\chi^+_p(c,d)+\sum_p\chi^-_p(a,b)\chi^-_p(c,d)=2(\delta_{ac}\delta_{bd}-\delta_{ad}\delta_{bc})$ |
| `chiral_difference` | the same with a minus sign equals $2\epsilon_{abcd}$ (`eps4`, defined from the order of the indices) |
| `chiral_orthogonal` | $\sum_{a,b}\chi^s_p(a,b)\chi^t_r(a,b)$ is 4 if `s = t ∧ p = r`, else 0 |
| `orient_eps` | the release's `orientation i j k` equals the Levi-Civita symbol on three indices |

C. `det_chord`: over the integers, `(1+a*a)*(1+b*b) - (a*b)*(a*b) = 1+a*a+b*b`.

D. Cut and graft, section 3.9. The file defines, for a multigraph given as a list of edges: the recursive deletion sectors (coded as parent maps); the left objects (a sector with an antichain of stopped non-root nodes) and their image code (parent map with stopped roots reset, plus the map "edge to its stopped root"); the right objects (a set of pairwise vertex-disjoint, proper, connected, nonempty edge subsets; a sector of the quotient graph on the outside edges; one sector of each subset), enumerated on their own and coded the same way.

| Theorem | Statement |
|---|---|
| `cg_theta`, `cg_dumbbell`, `cg_doubleLoop`, `cg_triangleDouble`, `cg_twoBubbles`, `cg_sunsetTadpole`, `cg_thetaSubdivided` | sorted list of left images = sorted list of right codes, both strictly increasing; and without sorting: both lists duplicate-free and each contained in the other; both lengths equal 18, 16, 18, 96, 96, 96, 96 |
| `cg_bubbleBridge`, `cg_k4minus` | the sorted test and both lengths: 420 and 552 |
| `count_sectors` | the numbers of sectors are 6, 5, 6, 24, 24, 24, 24, 76, 108 |
| `control_theta` | on the theta graph, the images with no stops are not the right codes (the test can fail) |
| `ins_perm`, `isort_perm`, `strictInc_pairwise`, `strictInc_nodup`, `cutGraft_perm` | general: if the sorted test is true then the left list is a permutation of the right list and both have no duplicates |
| `cg_bubbleBridge_perm`, `cg_k4minus_perm` | that conclusion for the two largest graphs |

The graphs: theta `[(0,1),(0,1),(0,1)]`; dumbbell `[(0,0),(0,1),(1,1)]`; double edge with a self-loop `[(0,1),(0,1),(0,0)]`; triangle with a doubled edge `[(0,1),(1,2),(0,2),(0,1)]`; two bubbles in a chain `[(0,1),(0,1),(1,2),(1,2)]`; sunset with a tadpole `[(0,1),(0,1),(0,1),(1,1)]`; theta with a subdivided edge `[(0,1),(0,1),(0,2),(2,1)]`; two bubbles joined by a bridge `[(0,1),(0,1),(1,2),(2,3),(2,3)]`; $K_4$ minus an edge `[(0,1),(1,2),(2,3),(3,0),(0,2)]`. They include overlapping parts, self-loops, bridges and disjoint parts.

What this does not check: that my coding is INPUT's map. That is my reading (3.9). It is supported by the agreement of all counts with a separate Python implementation (section 11). It is a finite test. It is not a proof of (N) for all graphs.

E. General lemmas, by induction (`Reach` is the reflexive transitive closure of a relation): `Reach.trans`; `project` (a connection upstairs gives a connection in the quotient); `lift` (a connection in the quotient lifts when the fibres are connected and every quotient edge comes from an edge upstairs); `same_components` (the two are equivalent). This is the statement behind INPUT:269, proved again in my own formulation. It is independent of the author's `Cut.lean`.

### 10.3 Reproduction of the author's files

`work/lean/logs/repro-Probe.log`, `repro-Calibration.log`, `repro-Cut.log`: Lean 4.36.0, exit 0 each, 13 axiom lines identical to INPUT:833-858. Under the default 4.37.1 `allFaces` prints `[propext, Classical.choice]` (`default-toolchain-Probe.log`, exit 0, 80 percent free; see 6.2).

## 11. My guide and my own failed attempts

### 11.1 Guide (not a proof step)

`work/guide/cutgraft.py` (144 lines, sha256 `3b49afccebe0e4d77ec26acbce7cc5866400679a694bafe6f624d4191886fc4e`). Plain Python, exact integer and set operations, no floating point. For each graph it lists the left objects and the right objects of 3.9 separately, applies the map, and tests "injective", "into" and "onto". Final run: `nice`, `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`, 0.09 s, 22 MB, exit 0. Log `work/guide/cutgraft.log`, verbatim:

```text
theta (3 parallel edges)             E=3 sectors=    6 left=    18 right=    18 injective=True into=True onto=True
triangle + doubled edge              E=4 sectors=   24 left=    96 right=    96 injective=True into=True onto=True
double edge + self-loop              E=3 sectors=    6 left=    18 right=    18 injective=True into=True onto=True
dumbbell (two self-loops, bridge)    E=3 sectors=    5 left=    16 right=    16 injective=True into=True onto=True
two bubbles in a chain               E=4 sectors=   24 left=    96 right=    96 injective=True into=True onto=True
bubble chain with bridge             E=5 sectors=   76 left=   420 right=   420 injective=True into=True onto=True
K4 minus an edge                     E=5 sectors=  108 left=   552 right=   552 injective=True into=True onto=True
theta with a subdivided edge         E=4 sectors=   24 left=    96 right=    96 injective=True into=True onto=True
four parallel edges                  E=4 sectors=   24 left=    96 right=    96 injective=True into=True onto=True
K4                                   E=6 sectors=  648 left=  3960 right=  3960 injective=True into=True onto=True
sunset with tadpole                  E=4 sectors=   24 left=    96 right=    96 injective=True into=True onto=True
ALL AGREE
exit=0
```

All counts for the nine graphs of section 10 equal the kernel-checked counts. The guide covers two more graphs: four parallel edges and $K_4$.

### 11.2 My failed attempts, reported plainly

1. Guide, first run: `MISMATCH FOUND` on "bubble chain with bridge" (left 420, right 420, injective True, into False, onto False). Cause: my bug. I listed the parts of $S$ in two different orders on the two sides. I sorted them on both sides. The rerun gave ALL AGREE. It was not a failure of INPUT.
2. Lean `run1`: exit 1. My first proof of `det_chord` left an unsolved goal and its axiom line showed `sorryAx`. I corrected the proof. No other theorem was affected.
3. Lean `run4`: exit 1. I had added the unsorted test to all nine graphs. From `cg_bubbleBridge` on, the kernel reported "excessive memory consumption detected" at the 4000 MB limit for every later declaration, and the last theorem then failed to elaborate because the lemma it uses had not been admitted. I kept the unsorted test for the seven smaller graphs and proved in general (`cutGraft_perm`) that the sorted test gives a duplicate-free permutation.
4. Lean `trialk4`: the kernel check of $K_4$ (3960 objects) did not finish within my own limit of 550 s. I stopped it. $K_4$ is covered by the guide only.
5. `run2`, `run3`: exit 0, but some finite checks still used `decide +kernel`. The appendix asks for plain `decide`. Two trial files showed that plain `decide` works with raised recursion and heartbeat limits. The final file uses plain `decide` everywhere.

All logs are in `work/lean/logs/`. The final file is the one of 10.1.

## 12. Not done

- I did not replay or build the November release.
- I did not read the files listed as "Not read" in section 0. Rows 27 to 30, 34, 37 and 38 are OPEN for that reason, and the colour convention in row 24 is taken as cited.
- I did not verify sections 12 and 13 of INPUT to the standard of a proof (rows 39 to 44, 47).
- I did not recompute the Koszul signs, fees and orientations of the labelled identity; row 14 relies on row 2507 for the unstopped case. I did not recompute the sign of the cross terms of `wickJoin` (row 19).
- I did not chase the constants of the estimates in sections 6, 7, 10 and 14 of INPUT (depth B).
- I did not fetch the paper cited at INPUT:64 or the text cited at INPUT:25. I make no statement about them.
- No floating-point computation was used anywhere. No analytic statement is kernel-checked.
- I edited no repository, committed nothing, pushed nothing, posted nothing.

RESULT: CHECKED by Claude Fable 5.2 (one check, not the author): INPUT's (14) and (O), hence (21), HOLD as identities of full germs at every finite order in the common conventions (bulk on conservation, one mark on arbitrary words, all test levels, any finite T and y), together with (J), (L), (M), (N) and (P), by my own derivation from the November definitions; (W), the scalar-channel estimate (Z)/(AB) and the infrared variants HOLD at step-by-step depth; register 33 HOLD, 0 FAIL, 14 OPEN. Nothing in INPUT failed and no correction is needed; what failed were three attempts of my own (a guide bug, one Lean proof, one kernel memory overrun), all corrected and reported, and a kernel run on K4 that I stopped. My Lean file (42 theorems, Lean 4.36.0, exit 0, standard axioms only) kernel-checks bookkeeping, array identities and the cut-and-graft bijection on nine graphs, and proves nothing analytic. First unproved step: none up to (W) apart from the imported release lemmas (priceR, Plot, portDeck); then the order-zero Maxwell identification and (Y), which this check did not verify; then INPUT's own open L_{2,3} = 0, the map between ultraviolet schemes, and the link from the formal reference to the physical theory. S+ is an ingredient of (S) only: no estimate at a named coupling, no movement on (G), no band endpoint moves.
