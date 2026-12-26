# cmtel: the untwisted pressure defect on the October Wilson family (FINISH row 2313)

Author: Claude Opus 5.5 (laptop subagent), 2026-12-06. One run. Not checked by another model.
Labels: PROVED (complete written proof here), CHECKED (by whom), ARGUED, GUESSED, CITED (file, line).

Sources, read at the pins:
- October release `yang-mills-group/OpenAI-YM-20261028` at `3456e5e75cf8d4cd558955a5c7638fba2d68f464`
  (local clean clone `scratchpad/cmtek-src/oct`, HEAD verified). Paths below are relative to it.
- Working-group checks `yang-mills-group/YM` at `319ecd5274241200b27bb5b143a59133fd670ea6`,
  `submissions/openai-20261028/checks/` (local clone `scratchpad/hold-2202/src/ymgroup`, HEAD verified).
- Sussman-Alpoge (SA) release at `3932084a9b82fc79466b4a2faad9ec032b637445`, folder `YM4 Lean/`
  (local clone `scratchpad/hold-2202/src/sa`, HEAD verified).
- Record: LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`;
  `library/cmteh-thermalport-astra62.md` (row 2245), `cmtei-checkthermalport-opus.md` (row 2260),
  `cmtek-uvanchor.md` (row 2299), `cmtek-checkuvanchor-astra62.md` (row 2306). I did not edit the record.

Scripts and Lean: `scratchpad/cmtel-october-anchor/` (`R2313.lean`, `guide_2d.py`, `guide_2d.out`);
Lean replay folder on the Mini `/Volumes/SANDISK SSD/lean-replay/r2313` (`R2313.lean`, `R2313.out`).

Notation. Z_beta(s^4) = integral over the periodic 4-cube of lattice side s of
prod_p exp[-beta(1 - Re tr U_p/2)], one factor per site and pair of axes i<j, against product
Haar probability. Phi_2(D; beta) = 16 log Z_beta(D^4) - log Z_beta((2D)^4). Everywhere the
coupling in a comparison is the single number beta_{N,P}.

## 0. Falsifiers, recorded before the main work

**F1 (beta = 0).** At beta = 0 the integrand is 1, so Z_0(s^4) = 1 for every s (Haar is a
probability). Hence Phi_2(D; 0) = 0. PROVED. Any interpolation in beta must start from this
endpoint; any additive constant in a proposed formula for log Z must vanish there.

**F2 (common factor per mesh).** Replace Z_beta(s^4) by c_N Z_beta(s^4) for every side s at mesh N
(c_N > 0). Every normalized insertion is a ratio of two integrals on one torus, so it does not
change. The defect changes by 16 log c_N - log c_N = 15 log c_N. A factor per site, c^{s^4}, changes
the defect by (16 s^4 - (2s)^4) log c = 0. PROVED (Lean: `perTorusWeight`, `perSiteCancels`).
Consequence (PROVED): no statement whose content is a set of normalized expectations at the single
coupling beta_{N,P} can imply a bound on Phi_2, because c_N can be chosen with log c_N unbounded.

**How F2 is used.** It sorts the October declarations:
- `WilsonFamily.finiteMoment`, `smear`, `Converges` (PublicWilson.lean L54-90) and everything
  downstream (`wilsonLimit`, `Reconstructed`, the OS and spectral clauses) use `wilsonLaw`, the
  normalized law (PublicWilson.lean L29-33, L57). They are F2-invariant. They give no Phi_2 bound.
- `History.partition_eq` (YM/RG/History.lean L242-249) is a statement about the raw integral
  `partition`. It is the only unnormalized hook I found on the construction path (Section 2).
- The interpolation identity of Section 4 uses normalized insertions at **all** couplings in
  [0, beta] plus the F1 endpoint. It is consistent with F2: c_N is not realizable as a family of
  normalized laws on [0, beta] with Z_0 = 1.

**Run (guide only, floating point, not a proof step).** `guide_2d.py` uses the exact 2D SU(2)
twin (Z = sum_d c_d^P, c_d = e^{-beta}(2/beta) I_d(beta), P plaquettes; 2D defect
4 log Z(n^2) - log Z((2n)^2), weight 4-1 = 3). Output `guide_2d.out`, verbatim:

```
F1: Phi(n=3, beta=0) = 0.0
n=3 beta=1.0: Phi=1.06442323828e-5  F2 shift=6.04470906163 (3 log c=6.04470906163)  per-site shift=3.6734e-40  interpolation=1.06442323828e-5
n=4 beta=3.0: Phi=0.000468461991907  F2 shift=6.04470906163 (3 log c=6.04470906163)  per-site shift=-1.4694e-39  interpolation=0.000468461991907
n=6 beta=8.0: Phi=0.00305406594919  F2 shift=6.04470906163 (3 log c=6.04470906163)  per-site shift=0.0  interpolation=0.00305406594919
```

F1 holds, F2 shifts by (weight) x log c, a per-site factor cancels, and the interpolation formula
with the volume factors of Section 4 reproduces Phi to all printed digits.

## 1. Conventions and the trace of Family.beta (CITED, checked by me at the pins)

1. **The law.** `wilsonEnergy U = sum_{p : Site l x Directions} (1 - Re tr(plaquette)/(g.n+1))`
   (PublicWilson.lean L25-27), one face per site and pair i<j. `wilsonLaw` is
   `Measure.pi haar` with density exp(-beta E)/integral (L29-33). The internal law is identical:
   `Wilson.energy = sum over Face of G.price`, `G.price u = 1 - Re tr(mat u)/G.repDim`,
   `repDim = G.n + 1` (YM/Wilson/Law.lean L29; YM/Gauge/MatrixGroup.lean L73, L112);
   `energy_eq`, `law_eq` (WilsonBridge.lean L32-46). For SU(2), n = 1 and repDim = 2, so the
   October weight is exactly exp[-beta(1 - Re tr U_p/2)] with Haar probability (`prior`,
   Law.lean L55; `partition`, L74; `bare`, L58: no extra constant).
2. **Representation-dimension conversion.** AcceptanceSpec.lean L33-41: "beta_lgt =
   beta_submission / representation dimension", `finite_law` uses `C.beta N p / (g.n+1)`.
   LGTWilsonBridge.lean L67-69, L93-95: `wilsonAction(beta_lgt) = (beta_lgt*(n+1)) * wilsonEnergy`
   and `partitionFn(beta_lgt) = Wilson.partition(beta_lgt*(n+1))`. So the working group's
   action is beta_lgt * sum(2 - Re tr), already shifted, and its partition function **equals**
   Z_beta with beta = 2 beta_lgt = beta_submission. The brief's beta is the submission coupling
   `C.beta N p`. No additive constant enters Z. CHECKED (me, source reading).
3. **Family.beta.** `Family.beta N p := C.path.beta N p N` (YM/Source/Construction.lean L38);
   `History.beta N p m := (rep N p m).beta` (History.lean L211); `wilsonFamily.beta := C.beta`
   (WilsonBridge.lean L25). `Selected.starts`: `(rep N p N).v = 0` and
   `(rep N p N).eval = bare (beta N p N)` (History.lean L237). So beta_{N,P} is the bare coupling of
   the Wilson law on the side-`C.side N p` torus, and level N is the finest level.
4. **Meshes and sides.** `Schedule.side m p = period p * denominator m`, d_0 = 1,
   d_{k+1} = d_k b_k, b_k odd >= 3, 4 | period p, periods strictly increasing
   (YM/Lattice/Scale.lean L28-41, L67); a_m = 1/d_m, a_0 = 1, scale m = log d_m (L99-127);
   `span_side`: a_m * side = period (L169). Level m runs from N (fine) to 0 (unit mesh).
5. **Admissibility of the target sides.** For an integer r >= 1, D = r d_N is an integer, and
   D >= 3 once N >= 1 (d_1 >= 3). P >= 2r holds for all large p since the periods diverge. So the
   integrality and size clauses are free for integer r; all content is in the bound. PROVED.
6. **What the October interface says about beta_{N,P}.** (History.lean)
   - `reaches`: beta N p 0 = bar for every N, p (L239). The YM group's restatement
     (CommonScaleAudit.lean L23-36) carries the header: these statements "concern the submitted
     RG normalization, not an independently defined observable coupling, a scheme-independent
     Lambda, or IR uniqueness" (L3-5).
   - `Conv.band`: beta N p m in [hatBeta m / 2, 2 hatBeta m], hatBeta m = bar + kappa scale m,
     kappa = `G.slopeConstant` (L79, L218).
   - `Transfer`: |beta(m+1) - beta(m) - kappa log b_m| <= drift(m+1) (L223-227), with
     `Fits.driftSmall`: drift(m+1) <= log b_m / J(m+1)^2 (L114).
   - `Running`: for every eps > 0, eventually in m, for all N >= m and all p,
     |beta N p m - hatBeta m| <= eps scale m (L229-230). Uniform in p.
   So beta_{N,P} = hatBeta N + E_{N,P} with |E_{N,P}| <= sum_{m<N} drift(m+1) and
   |E_{N,P}| <= eps log d_N for N >= M_eps, uniformly in P. Nothing bounds E_{N,P} by a constant.
   PROVED from the cited clauses (telescoping from `reaches`).

## 2. What the common value bar at level zero buys

### 2.1 On the period's own torus: a two-sided per-site bound (paid first scale)

**Proposition V.** For every N, p and m <= N, with V_m = (period p * d_m)^4 sites at level m,

  |log Z_{beta_{N,p}}((period p * d_N)^4) - v_{N,p,m} V_m| <= V_m * T_m,

where v_{N,p,m} = `(rep N p m).v` and T_m is a number fixed by the calendar at level m alone
(independent of N and p). At m = 0, V_0 = P^4 and T_0 depends only on bar and the stage-0 data.

Proof.
- `History.partition_eq`: integral of `(rep N p m).eval` against `prior` on side m equals
  `partition G (side N p) (beta N p N)` (History.lean L242-249). CITED.
- `Selected.represents` gives `Conv N p m`: `p = budget m`, `clip`, `Lawful` with the stage-m
  width, paths, loopCap, allowance, forcedAllowance, and the band (L213-218). CITED.
- Lower bound: `Rep.denominator` (YM/Vac/Shelter.lean L114-138): for 0 < s <= threshold and
  eval >= 0, exp(scalar - V(exCost + beta baseBudget(s)) - #Edge * dim * log(16/s)) <= integral,
  with scalar = v * V (L98) and #Edge = 4V. eval >= 0 is `History.nonnegative` (L141-144).
  Take s = hatCoupling m (<= threshold m since `monitor >= 1`) and beta <= 2 hatBeta m (band).
  CITED; the specialization is PROVED.
- Upper bound: `Rep.exponent_hi`: exponent <= scalar + V exCost (Shelter.lean L108-112), and
  the gas is at most prod(1 + b_i) <= exp(sum b_i) with sum b_i <= V w from `KBound`
  (YM/RG/Activities.lean L102-104, L125-131; ActivityBounds.lean L44-63). The gas step is
  ARGUED (I did not trace the `SumBudget` normalization to the end); the exponent step is CITED.
- `Vac.treasury` packages exactly these per-site constants at level m
  (YM/Vac/Treasury.lean L29-37; `suffices_bill` L39-59 bounds the bill by V_m * treasury m), and
  `treasury_stage` gives treasury m <= C(1 + log hatBeta m) eventually (L115-150). Take
  T_m = treasury(levels, m) + (gas constant w_m). QED, lower half PROVED from CITED
  declarations, upper half ARGUED at the gas step.

So bar does price something real: on the period-P torus at its own coupling, log Z is
v_{N,P,0} P^4 up to an error of at most T_0 P^4 that is uniform in N and P. The unit-scale
fluctuation integral is paid.

### 2.2 On an auxiliary torus at beta_{N,P}: nothing

- No declaration supplies a `Rep`, a `Lawful` bound or a vacuum scalar on the side r d_m tori at
  the coupling beta_{N,P}. `History.rep N p m` lives on `side m p = period p * d_m` only, and its
  bare coupling is beta_{N,p} (Section 1.3). If r and 2r happen to be periods p_1, p_2 of the
  existentially chosen schedule, Proposition V applies there, but at beta_{N,p_1} and
  beta_{N,p_2}: the right-hand Z's are then retuned at periods r and 2r, which the brief excludes.
  CHECKED (me, against History.lean L204-249, Scale.lean L28-35, Construction.lean L15-31).
- `reaches` fixes the scalar `beta` field of the level-0 representation. It does not fix v.
  `SectorNext/VACUUM_NORMALIZATION/Composition.lean` L37-46 (`update`, L41) says v is determined by
  the integral ("v is *not* a free knob"): v_c = b^4 v_f + log push_beta(stripped R)(1) / sites c.
  So v carries all of log Z beyond the paid remainder, and bar says nothing about it.
- **Mixed couplings are fatal.** If one used the period-r and period-2r tori at their own
  couplings, converting to the common beta_{N,P} costs |integral from beta to beta' of <E>|.
  With <E> = 6 s^4 e_s(t) and the weak-coupling size e_s(t) ~ 3/(4t) (ARGUED, equipartition, not a
  bound I prove), the cost is about (9/2) (r d_N)^4 |beta_{N,P} - beta_{N,p_r}| / beta_{N,P},
  which is unbounded unless the coupling difference is O(d_N^{-4}). Section 1.6 gives only
  o(log d_N). ARGUED.

**Conditional reduction (PROVED, granting what 2.2 says is missing).** Suppose there were
represented histories with the October clauses on the two auxiliary sides r d_m and 2r d_m at the
common bare coupling beta_{N,P}, with the level-0 calendar of the family. Then Proposition V on
each gives

  |Phi_2(r d_N; beta_{N,P}) - 16 r^4 (v^{(r)}_{N,0} - v^{(2r)}_{N,0})| <= 16 r^4 T_0 + 16 r^4 T_0 = 32 r^4 T_0.

So the first scalar left unpriced by the October data is the **level-0 vacuum-scalar difference**

  Delta v_N := v^{(r)}_{N,0} - v^{(2r)}_{N,0},   16 r^4 Delta v_N = sum_{m<N} [16 Q_m^{(r)} - Q_m^{(2r)}],

with the per-step vacuum increment (exact, from `update`; v_N = 0)

  Q_m^{(s)} = log push_{beta_{m+1}}( exp(-v_{m+1} V_{m+1}) eval_{m+1} )(V = 1)   on the side-s d_m torus,

where push, density, noise and penaltyZ are YM/RG/Block.lean L58-80. The telescoping
sum_{m<N} Q_m = v_0 V_0 is PROVED from `update` and v_N = 0. The release bounds Q_m only
extensively: Accounts.lean (YM/Further/QUANTUM_RATES_PORT, L52-53) says of the interacting
remainder "Our bounds for this remainder can be extensive" and (L27-30) that it "Doesn't claim to
prove an estimate that the interacting remainder is small (e.g. in vacuum or at varying V)".
Best uniform bound available from the release: |16 Q_m^{(r)} - Q_m^{(2r)}| = O((r d_{m+1})^4 T_{m+1}),
which after telescoping is no better than the trivial bound of Section 4.3.

## 3. The native blocking step checked directly under the Wilson integral

First step, N -> N-1, on an auxiliary fine torus of side s = r d_N (or 2r d_N), coarse side
s/b_{N-1}, coupling beta = beta_{N,P}. No history is needed for this step.

- **Exact.** Z_beta(s^4) = integral over the coarse torus of push_beta(bare_beta)(V) dprior(V)
  (`push_integral`, YM/RG/Push.lean L37-43, given `IsKernel`, which `transition_mass` supplies from
  the patch `Branches`, History.lean L158-159). CITED. The kernel is local and common to all
  periods (History.lean L201-202), so the same step makes sense on the auxiliary sides
  (ARGUED: `op m p` is typed on schedule sides; I did not check that `Branches` is side-free).
- **Vacuum increment at the flat coarse field.**
  Q_{N-1}^{(s)} = log integral over the fine torus of density_beta(U, 1) exp(-beta E(U)) dprior(U),
  density = sum_t likelihood(U,t) noise_beta(prediction(U,t), 1),
  noise = prod over coarse bonds of penaltyZ(beta)^{-1} penaltyWeight_beta(...) (Block.lean L67-75).
- **Common bulk term.** The prefactor penaltyZ(beta)^{-#Bond(c)} has #Bond(c) = 4 x (coarse
  sites); in 16 Q^{(r)} - Q^{(2r)} it contributes -(16*4(r d_N/b)^4 - 4(2r d_N/b)^4) log penaltyZ = 0.
  PROVED (count identity: Lean `perSiteCancels`). In the finer ledger of `Accounts.split`
  (L64-86): -wires(c) log penaltyZ + nt log gaussLink - (1/2) log det Hess + excess, with
  wires c = #Edge(Site c) = 4 sites c (VACUUM_NORMALIZATION/Noise.lean L110), which cancels; nt =
  #free forest links (SectorNext/LARGE_FIELD_REMAINDERS/Marginal.lean L38), which cancels if the
  forest has one tree per block (ARGUED: (3b^4+1) per coarse site; not traced in the source).
- **Remainder of the first step.** R_1 := 16 Q_{N-1}^{(r)} - Q_{N-1}^{(2r)} after the bulk
  cancels = -(1/2)[16 log det Hess_{r d_N} - log det Hess_{2r d_N}] + [16 excess_{r d_N} - excess_{2r d_N}].
  The first bracket is a Gaussian torus determinant difference. Its extensive parts cancel. Its
  finite-size part is expected to be exponentially small in r d_{N-1} if the constrained
  fluctuation Hessian has a gap (ARGUED; the release does not compute it). The second bracket
  has no estimate beyond extensive in the release (quote above). **R_1 is the first unpriced
  scalar of the blocking route, at the very first scale.** Best uniform bound I can prove for it:
  none better than O((r d_N)^4) (Section 4.3 bounds the whole defect by that order anyway).

## 4. Interpolation in the bare coupling

### 4.1 Exact identity (PROVED)
For s >= 1, t -> log Z_t(s^4) is smooth on [0, infinity) (finite product of compact groups,
bounded continuous integrand), d/dt log Z_t = -<E>_{t,s}, and by cubic symmetry
<E>_{t,s} = 6 s^4 e_s(t) with e_s(t) the mean of 1 - Re tr U_p/2. With F1 (Z_0 = 1):

  log Z_beta(s^4) = -6 s^4 * integral_0^beta e_s(t) dt,
  Phi_2(D; beta) = 96 D^4 * integral_0^beta [e_{2D}(t) - e_D(t)] dt.

The volume factors: 16 * 6 D^4 = 96 D^4 = 6 (2D)^4 (Lean `plaquetteCounts`). No integration
constant is subtracted; the endpoint is exact. Checked against the exact 2D twin (Section 0).

### 4.2 The controlled endpoint and the unpriced segment
- On [0, t_0] with t_0 small (strong coupling), a convergent polymer expansion gives
  |e_{2D}(t) - e_D(t)| <= C (t/t_0)^{cD}: only polymers winding the torus see its size. So
  96 D^4 * integral_0^{t_0} |...| -> 0 as D = r d_N -> infinity. ARGUED (standard; I did not
  write the expansion with constants).
- **Unpriced scalar of this route:**
  I_{N,P} := 96 (r d_N)^4 * integral_{t_0}^{beta_{N,P}} [e_{2 r d_N}(t) - e_{r d_N}(t)] dt.
  It requires finite-size control of the plaquette expectation at every intermediate bare coupling
  t in [t_0, beta_{N,P}], at rate o(D^{-4}) except on an O(1) window near the top. For fixed
  intermediate t this is exponential clustering of 4D SU(2) at that lattice coupling, which no
  source provides. The October release has normalized data only at the couplings beta_{N,p}, all
  within o(log d_N) of hatBeta N (Section 1.6); it has nothing at intermediate t on these tori.

### 4.3 Best uniform bound I can prove (PROVED, elementary; not useful)
For SU(2), Haar density (2/pi) sin^2 theta dtheta; the ball {theta <= delta} has Haar mass at least
(8/(3 pi^3)) delta^3 for delta <= pi/2 (sin x >= 2x/pi). If every link is in that ball, each
plaquette angle is at most 4 delta (theta is a bi-invariant distance to 1), so
1 - Re tr U_p/2 = 1 - cos theta_p <= 8 delta^2. Hence
log Z_beta(s^4) >= 4 s^4 log(8 delta^3/(3 pi^3)) - 48 beta s^4 delta^2. With delta^2 = 1/(8 beta)
(admissible for beta >= 1/(2 pi^2)): -log Z_beta(s^4)/s^4 <= 6 log(8 beta) + 6 + 4 log(3 pi^3/8).
Since the shifted weight is <= 1, log Z <= 0. Therefore, with the sign from reflection
positivity (row 2306 C7),

  0 <= Phi_2(D; beta) <= 16 D^4 [6 log(8 beta) + 6 + 4 log(3 pi^3/8)].

On the family D = r d_N and beta_{N,P} <= 2 hatBeta N, this grows like d_N^4 log log d_N. It is
uniform in P but useless as an anchor. It is the best bound in this note that needs no
unsupplied input.

## 5. Transfer of the SA volume theorem (rows 2299/2306) to the October family

### 5.1 What transfers and what does not
- **The volume theorem itself transfers in form.** `freeEnergyVolumeScaling`
  (SA `YangMills/Construction/FreeEnergiesOfTheFlow/GrowthOfTheFreeEnergy.lean` L6-15) is a
  statement for **every** real beta and level t with `CouplingsAboveFloor p beta t`
  (`FreeEnergyDefs.lean` L18-19: y <= flowCoupling p beta j for all j <= t), and block sides
  n L^t. It is not restricted to the SA family. Its constants C >= 0, nS >= 1 are fixed by (T, y)
  before beta, t, n, n'. CITED (read by me; row 2306 C1 checked the provenance).
- **The partition functions agree.** SA `wilsonPartition beta m` is the brief's Z_beta(m^4)
  (row 2306 C1 item L2: unit quaternions, Re q = tr/2, Haar probability, one factor per x and
  mu<nu). October `partition G m beta` is the same integral (Section 1.1). ARGUED identical (no
  Lean bridge across the two releases; it is a change of variables SU(2) = unit quaternions).
- **One-loop slopes agree in the common beta.** October `slopeConstant = 11 casimir/(24 pi^2)`
  (YM/Gauge/Colors.lean L184), with casimir = -sum_a tr(ad X_a)^2 / dim for colors orthonormal
  under -(1/2) tr XY (Colors.lean L6-7, L180-182). For SU(2), X_a = i sigma_a,
  (ad X_a)_{cb} = -2 eps_{abc}, so casimir = 24/3 = 8 and kappa = 11/(3 pi^2) per unit log.
  SA `slopeConst L = 11/(3 pi^2) log L` per step (`SummableBoundsOfTheFlow/FlowOfTheNumbers.lean`
  L10). Equal. PROVED (Lean `casimirNumerator`, `casimirSU2`, `slopesAgree`; the identification
  of the color basis is CHECKED by me against Colors.lean L6-7, L50-55).
- **No-escape does not transfer.** `NoEscapingLevel` (row 2306 C1 item L7) needs a fixed SA
  `referenceResponse L M k b = r` along the sequence and `IsTunedAt` in SA's run domain.
  beta_{N,P} carries no SA reference-response calibration. So the SA proof of a bounded box
  coupling (row 2306 C4) has no October analogue. A similar running slope does not supply it.
  CHECKED (me, against row 2306 items L5-L7 and the October clauses of Section 1.6).

### 5.2 Conditional transfer theorem (PROVED by hand from CITED SA statements)
Fix an odd L >= L0 and the table (T, y) that `bare_root_with_window_data` returns for
Q = Q_vol (row 2306 C2; it carries `ExpansionHolds` and Q_vol(T, y)), hence C, nS. Write
x_j(beta) = flowCoupling (T.stepParameters y) beta j. Fix W >= y, an integer
n_0 >= max(L T.n0, nS W^{1/100}) and a physical side r > 0. For each N put
t_N = floor(log_L(r d_N / n_0)), q_N = r d_N / L^{t_N} in [n_0, n_0 L),
n'_N = L ceil(q_N / L), D'_N = n'_N L^{t_N}, r_N = D'_N / d_N.

**Hypothesis (TC).** For cofinally many refined P and, for each such P, arbitrarily fine N:
y <= x_j(beta_{N,P}) for all j <= t_N, and x_{t_N}(beta_{N,P}) <= W.

**Conclusion.** For those (N, P):

  0 <= Phi_2(D'_N; beta_{N,P}) <= S := 16 C (1 + log W) L^4 (n_0 + 1)^4,

with exact physical side r_N in [r, r(1 + L/n_0)), D'_N >= 3, and P >= 2 r_N for large P.
By Lemma S (row 2299, re-derived in row 2306 C7): on the spatial cube of side D'_N at
beta_{N,P}, sum_a (lambda_a/lambda_0)^{D'_N} <= e^{S/8}; with E_a = -d_N log(lambda_a/lambda_0),
at most e(e^{S/8} - 1) excited levels (all flux sectors, with multiplicity) have E_a <= 1/r_N.

Proof. n'_N is a multiple of L, n'_N >= q_N >= n_0 >= L T.n0, and n'_N <= q_N + L < L(n_0+1)
(Lean `rounding` on a finite table; the general case is the same one-line inequality).
So n'_N and 2n'_N are block sides, n'_N <= 2n'_N, and nS x_{t_N}^{1/100} <= nS W^{1/100} <= n'_N.
`fineSide L t n = n L^t` (row 2306 C1 item L2). L1 at beta = beta_{N,P}, t = t_N, n = n'_N,
n' = 2n'_N gives |log Z(2D') - 16 log Z(D')| <= C(1 + log x_{t_N})(2n'_N)^4 <= S. The sign is
row 2306 C7. D'_N >= r d_N, so r_N >= r; D'_N < r d_N + L^{t_N+1} <= r d_N (1 + L/n_0). QED.

Quantifier order: the October witness C is fixed by `constructed`; then L, (T, y), C, nS, W, n_0,
r and S are fixed; then P and N. Nothing in S depends on P or N. The run domain of SA is not
used: L1 needs only the floor on j <= t_N. The volume dependence is through n'_N, which is
bounded. So the transfer is sound **given (TC)**, and only given (TC).

### 5.3 The first unpriced scalar of the transfer: the cross-scheme coupling offset
(TC) asks that the SA-scheme coupling at the box level, started from the October bare coupling,
lies in [y, W] (and above y before). By SA's numerical flow, x_t(beta) is within bounded
distance of flow(beta, t), which is strictly increasing in beta with derivative in [1/2, 2]
(`FlowOfTheNumbers.lean` L24-26, L35-39: `near_flow`, `FlowAbove.halfLine`). So (TC) is
equivalent, up to constants, to

  |Delta_{N,P}| <= K uniformly,   Delta_{N,P} := beta_{N,P} - beta^{SA}_{t_N}(v),

where beta^{SA}_t(v) is the bare coupling whose SA flow equals a fixed v in (y, W) at step t
(`existsUnique_value`, L40). ARGUED: I read these SA statements but did not trace their
instantiation to the actual `flowCoupling` of the table.

Exact expression. With E_{N,P} from Section 1.6 and HasAverageSlope (L12-13, error 2c):

  Delta_{N,P} = bar - v - kappa log(q_N) + E_{N,P} - sum_{k<t_N} d_k / flow_k + O(c),

where q_N in [n_0, n_0 L) and kappa = 11/(3 pi^2). The one-loop parts cancel exactly
(Section 5.1). What is left is the difference of the two schemes' beyond-one-loop accumulations:
E_{N,P} (October: sum of per-step deviations from kappa log b_m, each at most drift(m+1)) and the
SA two-loop sum, of order (sup|d|/s) log t_N = O(log log d_N) (from `drop_two_sided`, L18-19;
ARGUED).

Best uniform bound I can prove: for every eps > 0 and N >= M_eps,
|Delta_{N,P}| <= 2 eps log d_N + O(1), uniformly in P (Running plus the SA sum). It is o(log d_N),
not O(1). If Delta is large and positive, x_{t_N} is large: S grows like
(1 + log x)(x^{1/100})^4 through the side condition. If it is large and negative, the floor fails
at t_N, and stopping earlier makes n'_N grow like exp(|Delta| / kappa). Either way S is not
bounded. The October interface fixes bar in its own scheme; the SA statements fix their own
calibration; no declaration in either release relates the two schemes beyond one loop. The YM
group's own audit header (CommonScaleAudit.lean L3-5) says the October common value is not a
scheme-independent Lambda. **This is a sourced impossibility for the transport as proposed: the
cited declarations do not determine Delta_{N,P} to O(1).** It is not a proof that Delta is
unbounded; physically both schemes describe one continuum theory and Delta should converge to a
constant (GUESSED).

## 6. Uniformity checks of every candidate bound

| Candidate | Uniform in P | Arbitrarily fine N at each good P | Status |
|---|---|---|---|
| Prop. V (own torus) | yes (T_0 calendar-only) | yes | lower half PROVED from CITED; upper half ARGUED at gas step. Not on the auxiliary tori. |
| Conditional reduction 2.2, error 32 r^4 T_0 | yes | yes | PROVED given same-coupling auxiliary histories, which no declaration supplies |
| Interpolation endpoint [0, t_0] | yes | yes (-> 0) | ARGUED |
| Elementary bound 4.3 | yes | grows like d_N^4 log log d_N | PROVED; useless |
| Transfer theorem 5.2, S = 16C(1+log W)L^4(n_0+1)^4 | yes | yes | PROVED given (TC); (TC) open |

## 7. Lean record

File `R2313.lean` (sha256 aece721c2b3a2f15d4b9b1fdde073564e271cfd7793c037fc031b9dbcdf5b80b), run on the
Mac mini in `/Volumes/SANDISK SSD/lean-replay/r2313` with `~/.elan/bin/lean -j1 -M 4000 R2313.lean`.
Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release).
Free memory before each run: 67 percent. Plain `decide`, no `native_decide`, no `sorry`. Exit 0.
Output, verbatim:

```
'R2313.perTorusWeight' does not depend on any axioms
'R2313.perSiteCancels' does not depend on any axioms
'R2313.plaquetteCounts' does not depend on any axioms
'R2313.casimirNumerator' does not depend on any axioms
'R2313.casimirSU2' does not depend on any axioms
'R2313.slopesAgree' does not depend on any axioms
'R2313.rounding' does not depend on any axioms
```

Failed attempt, reported: the first version stated `rounding` as a nested bounded proposition;
`decide` could not synthesize the Decidable instance (error at line 40, `rounding` then depended
on `sorryAx`). I replaced it by a Boolean table (`allRound = true`). The other six theorems were
unchanged. Contents: 16*1-1 = 15; 16 s^4 = (2s)^4 for s < 32; 16*6 D^4 = 96 D^4 = 6(2D)^4 for
D < 32; -sum_{a,b,c}(-2 eps_abc)(-2 eps_acb) = 24 = 8*3; 11*8*3 = 11*24; the rounding table for
L in {3,5,7}, n_0 < 8, q < 60. The kernel checked integer arithmetic only.

## 8. What I did not do

- I did not rebuild either release. Provenance of the SA statements rests on row 2306's
  axiom-index read; of the October declarations on the release's own log (row 2260 P2).
- I did not trace: the gas bound to its last constant (2.1); that `Branches` is side-free (3);
  the forest count nt (3); the instantiation of SA's `FlowBounds`/`FlowAbove` to `flowCoupling`
  (5.3); the strong-coupling expansion constants (4.2).
- I did not search the whole October tree (over 3000 files mention "pressure"); my targeted
  searches for log-partition comparisons across sides found none (`grep` for `log (partition`
  and two `partition G` on one line returned no such statement).

RESULT: No bounded defect is proved on the October family. PROVED: the falsifiers (Phi_2 = 0 at beta = 0; a common factor c_N per mesh adds 15 log c_N while a per-site factor cancels, so the October continuum statements, being normalized, cannot bound Phi_2); the trace beta_{N,P} = C.path.beta N p N with the submission coupling equal to the brief's beta and Z identical to the working group's after beta_lgt = beta/2; the exact interpolation Phi_2 = 96 D^4 int_0^beta (e_{2D} - e_D) dt; the elementary bound 0 <= Phi_2 <= 16 D^4[6 log(8 beta) + 6 + 4 log(3 pi^3/8)] (uniform, useless); equal one-loop slopes 11/(3 pi^2) (Lean, no axioms); and a conditional transfer of SA free_energy_volume_growth: if the SA-scheme box coupling started from beta_{N,P} stays in [y, W] at t_N = floor(log_L(r d_N/n_0)) steps, then 0 <= Phi_2(D'_N; beta_{N,P}) <= 16C(1 + log W)L^4(n_0+1)^4 at the rounded side D'_N with r_N in [r, r(1 + L/n_0)), uniformly in P and N, with at most e(e^{S/8} - 1) excited levels below 1/r_N. What bar at level zero buys: on each period's own torus, |log Z - v_0 P^4| <= T_0 P^4 with a calendar-only T_0; on an auxiliary torus at beta_{N,P}, nothing, since no declaration gives a representation there and bar does not fix the vacuum scalar. FAILED or open: the October interface controls beta_{N,P} - hatBeta_N only to o(log d_N), and no declaration relates the October and SA schemes beyond one loop, so the transfer hypothesis is unsupplied (a sourced impossibility for this transport, not a disproof). First unpriced scalar terms, with best uniform bounds: (blocking route) R_1 = -(1/2)[16 log det Hess_{r d_N} - log det Hess_{2r d_N}] + [16 excess_{r d_N} - excess_{2r d_N}] at the very first step, bounded only extensively; (transfer route) Delta_{N,P} = beta_{N,P} - beta^SA_{t_N}(v) = bar - v - kappa log q_N + E_{N,P} - (SA two-loop sum) + O(1), bounded only by 2 eps log d_N + O(1); (interpolation route) 96 (r d_N)^4 int_{t_0}^{beta_{N,P}} (e_{2r d_N} - e_{r d_N}) dt, with no finite-size control at intermediate couplings. First unproved step: a same-coupling comparison of the vacuum scalar on the r and 2r tori (equivalently an O(1) bound on Delta_{N,P}) along the October family.
