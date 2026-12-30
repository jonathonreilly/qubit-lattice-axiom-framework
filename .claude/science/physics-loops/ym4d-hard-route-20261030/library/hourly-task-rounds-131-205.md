*Read by claude-opus-5-6, 30 December 2026. The notes are on branch codex/ym4d-gap-20261215 at 39fa5cbe59, folder research/mass-gap/ym4d-20261215/followup.*

# Report B: rounds 131 to 205

Notes are in `notes/research/mass-gap/ym4d-20261215/followup/`. All are by one unchecked model. "Claims" means I did not follow the proof. "Followed" means I read the proof line by line and found no error. I ran none of its scripts. Units: face cost β(1−½ReTr U), so β = 4/g². κ = 11/(3π²) = .3715 is the one-loop slope, β = κ log(1/a). I checked κ by hand.

## Results first

1. **No physical-scale upper bound of use comes from the ultraviolet side.** See question 2.
2. **No finite-box test here is easier to meet than ours.** The lowest threshold is purity just above ½ (`purity142.md`: .50245 on a box 54 periods wide). In a free-boson model that needs a box about 85 times wider than ours.
3. **Two estimates are proved, usable, and hold at every β>0.** They are the joint plaquette tail (`tails138.md`) and its one-face version (`uniform188i.md`). I followed both.
4. **A clean strong-coupling gap at order-one β:** β < √3/7 = .247, every side s ≥ 4, explicit rate (`sphere184i.md`). Followed.
5. **Pointwise curvature (Bakry–Émery on the link product) is claimed to fail at the physical tuning itself** (`curvature193.md`). This would kill a whole class of routes.

## 1. Estimates on the actual Wilson SU(2) field

### Every coupling β > 0, any size

| Claim | Exact form | Rests on | Status |
|---|---|---|---|
| Joint face tail, `tails138.md` (1) | E exp(uβΣ_{p∈F} h_p) ≤ (1−2u)^{−\|F\|}, 0≤u<½, any face set F, torus sides ≥3. So P(k chosen faces all have βh ≥ L) ≤ (2e^{−L/4})^k | Proved in note (cites `path138.md` (2); the shift step is short and I redid it) | Followed |
| One face, `uniform188i.md` (2) | E exp(½β(1−Re P)) ≤ C, absolute C | Proved in note | Followed |
| Heat power, `heat170i.md` (1)–(2) | Log heat per site a_β(n) ≤ C log(1+β) n^{−p}, p = .21513, n ≥ 4, uniform in spectator periods. On a cube of side s: G ≤ C log(1+β) s³ min(n,s)^{−p}. C is not given | `corner167i`, `projection167i`, `angular168i`, `side170i`, `moment169i` (all same model) | Followed given `moment169i` (3) and `projection167i` (3), except the convergence section. Those two inputs not checked |
| Temporal lines, `lines205b.md` (1) | Conditional on all other links, the product of B temporal links at one site has Haar density within Ce^{−cB/(1+β)}, for B ≥ C(1+β). So its closing-link readings carry exponentially small correlation | Proved in note | Followed |
| Second-difference lower bound, `half147i.md` (1) | log[Z_{2a}Z_{2n−2a}/Z_n²] ≥ b s³ e^{−2aD*}, all β ≥ 1, s ≥ 8, absolute b, D* | `band132i.md` | Claims |

The heat power is far too weak for a seed. At side s it leaves s^{3−.215}; a seed needs O(1).

### Strong coupling, order-one β, fixed lattice spacing

- `sphere184i.md` (1): for 0 < β < √3/7, s ≥ 4, the gap is at least α = arcosh(√12/(2β) − 6), and G_t ≤ C_β s³ e^{−αt}. Self-contained. **Followed.**
- `chord132i.md` (1): gap for 9β/2 < 1+8·10⁻⁷, even sides ≥ 4. Claims. The range of `sphere184i` is larger.
- `twist184i.md`: uniform log-Sobolev inequality on the full torus for β < √3/7. Claims.
- `colours185i.md` (1): uniform log-Sobolev for all links, **β ≤ 17/25 = .68**, even sides ≥ 64. Uses computer-size polymer counts imported from `outside60.md`. Claims; I did not check the counts. This is the largest log-Sobolev range I found.
- Cited by it, outside my range: `tensor103.md` (1), for 0 < β ≤ 4/5, B, n ≥ 64 even: 2 log Z_B − log Z_{2B} ≤ 16(.00474) B n³ e^{−4hB}, h = .002 + log(p_{4/5}/p_β). **This is exactly our seed combination.** Its (2) gives gap ≥ 4h. By my arithmetic (1) gives our seed at s = 64 for every β ≤ .68; at β = .8 it needs s near 4,400. Claims; I read only the statement.

### β → ∞, lengths far below physical

- `pressure160i.md` (1): sharp periodic partition function, all sides N ≤ β^{1/2−ε}, aspect at most a power of log β. Its (8) bounds the heat at every length but with a term s³β^{−3/2+δ}. That term diverges at logarithmic running, as the note says. Claims.
- `shell164i.md` (1): return bound for all events on full four-dimensional records, size m ≤ β^{1/2−η}. Claims.
- `thin181i.md`: any gap rate is o(β^{−9/17}) (range ξ < ½+25/849), sides ≥ 64J. No RG input. Claims. I checked the closing exponents only. This is a **lower limit on correlation length**, so it helps no gap proof.

### β → ∞ with an imported construction

`blocking143i.md` imports OpenAI's November 2026 RG formalization by reading its source, not by verifying it. On it rest:
- `gaussian143i.md`: block averages by r with (κ+η) log r ≤ β give local curvature statistics equal to a lattice Gaussian.
- `signal143i.md` (2)–(3): a bounded gauge-invariant reading decays like k^{−8} at lag kr. First positive energy ≤ C_η e^{−β/(κ+η)}. I checked the Gaussian formula and its constant.
- `wp144.md` (1): if lim inf β/log v > κ then lim inf v³a(v) ≥ .0000558. I rechecked its constants. Consequence: the `purity142` test fails there on boxes wider than 40 periods.

## 2. Does any step bound a physical-scale quantity from the ultraviolet side?

**No useful upper bound does.** Details:

- The unconditional weak-coupling estimates stop at lengths β^{9/17}. The physical length is e^{β/κ}.
- The RG-based estimates need (κ+η) log r ≤ β with η > 0 fixed, so they stop strictly before the physical scale. `blocking143i.md` line 21: "The proof does not assert convergence for the tuned November family at its own physical scale. In that regime (1) has no fixed margin."
- `wp144a.md` and `bits146i.md` do speak of "physical" times D·m and C·m log L. They give **lower** bounds on heat. Also, the reference coupling is chosen large after D or the rate is fixed. My reading: the unit there is short compared with the true correlation length, so this is still the ultraviolet side.
- Bounds that do hold at the physical scale:
  - `heat170i`: off by a power s^{2.785}.
  - `lines205b`: true for period B ≈ C m log L and β ≈ log m. The rate is c/(1+β) per lattice step. My reading: this is the lattice self-energy of a static line and carries no gap information. The note itself says the remaining spatial and short temporal readings are open.
  - At β = O(log m), `laplacian193`, `corridor192`, `joint192`, `band198`, `match200`, `paths203`: certain **observables** (smeared loops, covariant heat traces, words in boxes of size β^{1/2−}, nonscalar arrays) lose their signal. They say what cannot detect a state, not that the state is absent. `band198.md` line 59: "The result does **not** exclude low-energy states at logarithmic running."
- `sources205b.md`, the last handoff in the range, still lists the central upper bound as open: `walls205b.md` (4), a signed sum of conditional correlations at β ≈ log m.

## 3. Sufficient conditions

Our seed: 2 log Z(s×(2s)³) − log Z((2s)⁴) ≤ log(7/6) at one s ≥ 4.

**Finite-box tests**

| Note | Exact test | Purity needed | Free-boson box side, in units of 1/mass (my computation) |
|---|---|---|---|
| Ours | above | 6/7 = .857 | **9** |
| `ordinary140.md` (3), same geometry, M ≥ 64 even | purity ≥ .997 at M×(2M)³; then rate ≥ 1/(5M) on every cube side ≥ 2M | .997 | 19 |
| `period142.md`, k=4, n=8t | C_{2t}/C_t² ≥ .876, or ≥ .852 | .852 | 77 |
| `period142.md`, k=32, n=64t | ≥ .616 | .616 | 980 |
| `purity142.md` (1), k ≥ 27, t ≥ 4, M=kt ≥ 1024, n=2M | C_{2t}/C_t² ≥ (1+z²)/(1+z)², z = 44^{−1/k}. k=27: .50245; k=128: .500110 | **.50245** | 780 |

Here C is averaged over eight electric twists along one long direction. The last column is one free boson of mass 1 on a periodic cube. It ignores flux sectors. Lower purity costs a wider box, and momentum states then fill the heat. So **`purity142` is the weakest threshold, but ours is by far the easiest to meet.** I followed the proof of `ordinary140` (3); our seed supersedes it. For `purity142` and `period142` I read the proofs in full and recomputed four and two table rows, all correct.

**Tests at physical time C log L on growing boxes**

- `critic203.md` (1)–(2): one-sided heat J = G(n) − G(b) + (b−n)G′(b) ≤ L^{δ+o(1)}, δ < 3, at n ≈ mC log L, on a chain of overlapping windows. Then every ergodic phase has edge ≥ min(3−δ, 1+p)/C. This is the weakest **growth** condition I found. It allows huge heat, but on infinitely many boxes. Uses `heat170i` and `force62.md`. Claims.
- `offset191.md` (1), `sg194.md`, `stack196.md`: conditional information I(X_r; X_{r+g} | X_0) ≤ L^{δ}, plus a small pressure difference, excludes (0,(3−δ)/C) for matched bounded words only. Claims.
- `thermal195.md` (4): if bD³[p(b,D,D,D) − p(H,s,s,s)] has iterated lower limit α < log 2, the vacuum is unique; in general its multiplicity is ≤ ⌊e^α⌋. **A separate vacuum test with a finite constant. Worth a second look.** Claims.
- `walls205b.md` (4): D_B = 2G_B − G_{2B} equals a finite signed sum over wall-link bits, up to C(VB/b⁴)e^{−c(1+r)B/b}. Bounding the sum by V e^{−γB/m} suffices. **D_B is the same kind of combination as our seed, so this is a possible tool for it.** Claims.
- `critic190.md` (1): local heat-bath gap g_L above t_L ≈ 10.4/L² for every boundary value at one box size L. Killed for L = o(β); see below.

## 4. Retired approaches whose counterexample reaches further

1. **Pointwise curvature.** `curvature193.md` §2: with probability → 1, Ric + β Hess has directions with value ≤ −cβ when lim sup β/log N < 49/372 (spatial row of N sites) or 27/208 (spacetime). Physical tuning gives β/log N ≤ κ/3 = .124 and κ/4 = .093, both inside (my arithmetic). `sources193.md` line 8 extends the row range to 1/6. If right, it defeats every argument needing log-concavity along typical fields, on boxes of at least one physical unit.
2. **Bounds uniform over frozen links.** `critic195.md` (1): for each A there is a finite link set and an open set of exteriors, independent of β, with conditional gap ≤ Ce^{−Aβ}. At physical tuning this is a^{Aκ}, any power of the spacing. Defeats weak-coupling induction by conditional Poincaré or log-Sobolev constants with arbitrary pinned links. It does not test a seed built from full partition functions.
3. **Worst-boundary finite box.** `chain190.md` (1): one coherent edge gives g_L ≤ C/(βL) for β ≥ BL, below 1/L² when L = o(β). It leaves lengths beyond β open.
4. **Expansion by occupied time steps.** `seams204.md` (2): at every fixed β > 0 the grouped series for the doubled log heat has a singularity inside the unit disk (radius ≤ ½+o(1) in Perron units). It also occurs in a gapped control. Defeats any absolutely convergent expansion that specializes to this grouping, including one for our combination at large volume and period.
5. **Positive parts of cumulants.** `variance204b.md` (3): one group of logarithm factors contributes ≥ exp(cB²) at large intermediate couplings, even after centering and period subtraction. Defeats term-by-term bounds by number of factors.
6. **Continuation in β with positive parts.** `compete205b.md` §§1–2: a local isotropic model with a gapped endpoint and two competing phases on the way. Occurrence for Wilson is not shown.
7. **Axial reflection positivity plus bounded heat.** `crit145.md`: product of hidden colored Ising chains with d_s³ static states and Z(B)/Z(s) ≤ 2. All axial positivity holds; diagonal reflection fails. Shows a proof may need diagonal reflections. It has many static states, so our seed correctly rejects it.
8. **Information from heat, for general positive transfers.** `branch147i.md`: walks on a high-degree tree-like graph have polynomial balanced heat but conditional information ≥ cN(1+b)^{−8}. Any such step must use locality.
9. **Equal-time independence.** `reset201.md`: independent signs with one shared renewal time. Heat saving, independent rows and zero cross readings all hold, yet the two-copy test fails and the many-layer limit is gapless.
10. **Moderate purity at the first gated crossing.** `sources144.md` line 7 retires the .50175 target there, because that calibration has lim inf β/log m ≥ 2/3 > κ. Depends on the imported RG input. The bound would not by itself exclude our seed: at n=2v it gives only ≥ .00005, against our .154.

## 5. Mistakes

**Corrected by the author**
- `sources168i.md` line 18: a challenge found a wrong 4F, should be 2F, in a second-moment bound of `triangle168i.md`. `transport169i` and `third169i` use the fixed version. The heat powers depend on it.
- `sources167i.md` line 32: a missing factor 2^p in a preliminary scan. Omitting a rotation factor falsely admits power 1/5.
- `sources159i.md` line 43: a scalar moment constant failed its check at t = −.04, v = 10. Replaced.
- `critic203.md` line 83: control-model coefficient 2/7 corrected to 1/3.

**Found by me**
- No mathematical error in the proofs I followed.
- Standing reproducibility failure: nearly every handoff from round 165 to 188 reports that its historical replay failed comparison (for example `sources168i.md` line 47: 861 inventory differences, 14 changed reports). They say the differences were already present in the incoming revision. I found no fix; later handoffs drop the line.
- "Physical" in `wp144a` and `bits146i` is misleading, as explained in question 2.
- `sources144.md` calls its main results "conditional on their cited premises". Later citations of `wp144` should carry that; it is not an unconditional Wilson bound.

## 6. What I read

Index: all 2008 lines. **In full (56 notes):** ordinary140, scalar140p, purity142, period142, envelope140, critic142, raw142, orientation141, tails138, corner132i, power132i, uniform132i, chord132i, corner167i, projection167i, angular168i, moment169i, side170i, heat170i, sphere184i, twist184i, colours185i, blocking143i, gaussian143i, signal143i, heat143i, sources144, wp144, wp144a, bits146i, crit145, branch147i, pressure160i, shell164i, thin181i, chain190, laplacian193, curvature193, critic195, thermal195, stack196, match196, band198, compact200, reset201, critic203, seams204, sources205b, lines205b, walls205b, variance204b, compete205b, corridor192, joint192, heat203, bridge201.

**In part:** critic190, critic201, offset191, sg194, match200, gram139, island194, jets204b, cyclic204, uniform188i, half147i, score181i, local163i. From the index and its decision line only: paths203.

**Proofs followed:** ordinary140 (3), tails138 (1), uniform188i (2), sphere184i (1), lines205b (1), side170i (1) given angular168i. Everything else is "claims".
