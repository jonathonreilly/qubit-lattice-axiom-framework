# Phase C cross-review of answers P and Q

Author: Claude (Opus 5.5), committee member B-opus. Written 2026-12-05.

Status: complete (sections 0-6).

## 0. Provenance

- Read in full: `committee-C/answer-P.md` (139 lines), `committee-C/answer-Q.md`
  (283 lines), and my own Phase B answer `committee/B-opus.md` (648 lines).
- I opened no other file in `committee/` or `committee-C/`.
- Claims were checked against the working clone
  (`~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030/`,
  "the clone" below) and `~/Projects/Physics`. Each check names the file and
  line or row it rests on.
- I edited no repository. I committed, pushed and posted nothing. This file is
  the only file I wrote.
- Labels. CHECKED: I re-read the source, or re-derived the step myself, in
  this session. CITED: the source says it; I did not re-derive it. ARGUED:
  my own reasoning, checked by nobody. "Row N" is row N of `FINISH.md` in the
  clone.
- My agreement with an answer is not an independent check of it. Where my
  Phase B answer and an answer agree, I say so and do not count it as
  evidence.
- The answers are anonymous. I do not guess their authors. Q states which
  rows its own model wrote; I use that only to judge independence.

## 1. Summary

**Answer P** builds on the cubic pressure defect of Theorem CUB.

- Strongest: it states the target exactly. A scalar-sector gap is not the
  Clay gap (its spectator example). The two existence constructions take their
  limits in different orders. The two consumers quantify their witnesses
  differently. A gap needs late-time decay, not decay over a bounded physical
  time. Its identities (pressure derivative, history split, cancellation of
  matched contributions, the constant-kernel warning, the commutator mark $h$)
  are correct; I re-derived each. Its summaries of the record are faithful.
- Wrong or weak: its first calculation tests entry into row 2194's KP class.
  The answer is already known (row 2197; P's own one-link control; row 2189's
  obstruction (20)), and the pilot cannot reach the open question at any
  coupling. Its crossover attack has no mechanism; P calls the needed decay
  "the central conjecture". It starts ultraviolet wrapping work before any
  crossover estimate exists. CUB's quantifiers need a cubic Offset theorem
  that P does not list.
- Take: the target paragraphs; the cancellation rule for every RG row; $h$
  as a falsifier; the spectral remark; the stress-field Lean extension, beside
  the crux.

**Answer Q** builds a one-sided stiffness engine on the 2D template, starting
at weak coupling.

- Strongest: the direction of the inequality; the five-part template with
  correct 4D status; the finding that the sewing identity carries no
  recursion; the reading of row 2090 (the measured decrement was positive, and
  one weak trial ended the line within about 15 hours, before repair rounds
  existed); 3D U(1) as an exit twin; a numerical budget for a lossy frame.
- Wrong or weak: LS is not the first statement on file that uses $d=4$ and
  the bracket (ledger items W2 and W11). Q does not engage the STEP-1
  precedent or check 1831's verdict that weak-scale forms are off the consumer
  path. Closure, the crux of its main route, has no candidate. Its rate
  dichotomy omits row 2079's carry and the any-rate closed-class form. Some
  citations slip (row 1078 for row 992; "two days" for about 15 hours).
- Take: the S1-S5 table; the 2D check and averaged 2D long step first; a
  rule 13 (g) repair round on the one-wall line, with LS as its first lemma
  after a STEP-1 reading; the 3D U(1) twin; the $d^*$ yardstick.

**Overall.** Q's route structure with P's target statement and identities.
Neither answer has the closing idea. Q says so outright; P calls its key step
"the central conjecture".

## 2. Answer P

### 2.1 What P proposes

P keeps SU(2) and the team's consumers. Its lead target is the cubic pressure
defect of Theorem CUB (row 1930),
$\Phi_q(N)=q^4\log Z_N-\log Z_{qN}\le (q-1)/81$, with purity as a second entry.
Its first calculation is a decomposition-free test, a log cross ratio $D_{ef}$,
of whether an exactly blocked density lies in row 2194's effective-action KP
class. Its main attack blocks both tori exactly, cancels matched local free
energies, prices discarded period-detecting histories on the ultraviolet side
(quiet mergers), and expands the interaction between integrated cells at the
crossover. It keeps a second local field, a traceless stress component, from
the start. It insists that limit orders match between constructions.

### 2.2 Where P is wrong or weak

**(P-W1) The first calculation cannot change a decision.**

- The test is correct as mathematics. CHECKED: in row 2194 a cell is a link or
  a plaquette, cells are adjacent when they share a vertex, and the adjacency
  degree is at most 128 (`library/gap-effkp-astra62.md` lines 27 and 125). In
  4D seven cells read a link. A mixed difference costs at most
  $4\|K_X\|_\infty$. The bound $28\epsilon e^{-\kappa}/(1-16384e^{-\kappa})$
  follows; it includes one-cell terms, so it is loose but valid.
- The one-link control is correct. CHECKED: the six staples of a link use
  disjoint links; the four cases give $t=2\beta,0,0,-2\beta$;
  $B(t)=2I_1(t)/t$; at $\beta=4/5$, $D_{ef}=2\log B(8/5)=0.609$, above P's
  lower bound $2\log(33/25)=0.555$. The adjoint example gives $8\gamma$.
- The outcome is already known. Row 2197 (Opus check of row 2194, HOLDS)
  shows that for **any** admissible $(\epsilon,\kappa)$ the single-cell
  tolerance is at most about $10^{-137}$, $10^{-1122}$, $10^{-10451}$ at
  $\beta_0=7/10,\,4/5,\,0.816$, and that blocking maps generically produce
  larger higher-character terms (`gap-effkp-check-opus.md` lines 115-121).
  P's own control violates the class after one link integral by more than
  1100 orders of magnitude (allowance about $10^{-1142}$ at the example
  point $\kappa=2632$).
- The pilot kernel's main fact is already on file. Row 2189 (author only)
  proves that, under the exact side-three block of the bare Wilson action on a
  coarse $4^4$ torus, every one-plaquette head leaves a non-plaquette remainder
  of sup norm at least $2^{-207}y$ for every $y\ge2^{250}$
  (`gap-wpar-astra62.md` line 17, equation (20)). P cites row 2189 three times,
  but not for this obstruction.
- P does not state the pilot's bare coupling. At weak bare coupling the
  blocked head lies far outside $|\beta_p|\le4/5$, and row 2189 (20) already
  applies. At bare $|\beta|\le0.816$ the bare measure is already in the KP
  region with $\epsilon=0$ (rows 2186/2187), so blocking answers no open
  question. The open question is the density after blocking from the
  calibrated weak trajectory through the crossover. P says itself that "the
  terminal marginal after many blockings requires its own calculation".
- So the test can only kill a class that the record already judges out of
  reach. It cannot confirm anything. It is worth one short certified note (it
  turns row 2197's "generically" into a proof for one integral). It is not a
  first assignment for a machine.

**(P-W2) The crossover has no mechanism.**

- P's crossover plan is the standard block-and-expand programme: integrate
  cells, keep boundary amplitudes by spin, glue by Haar integration with
  singlet recoupling, sum over paths and junctions. P calls its decisive input
  "the central conjecture". The only hint at a reason is signed singlet
  recoupling at junctions. No inequality is offered that would make inter-cell
  amplitudes decay in the interacting measure at order-one coupling.
- Its group-selective content is diagnostic: the U(1) control, the commutator
  mark $h$, the signed response $\partial_z\Phi_q$. None of these is a gain.
- It does not engage the record's account of what a mechanism needs: a
  group-reading local gain times a dimension-reading carry with a sign (row
  1386, Remark PAIR, author only), or gains from dressed moves only (row 1380,
  a judgement; its lemmas checked by row 1381).
- In practice the two-cell amplitudes must be computed on bare cells at
  order-one coupling, because the blocked law at scale $R$ is what the
  crossover has to produce. The record's lattice-scale attempts at order-one
  coupling failed repeatedly (kill kinds, `FINISH.md` line 74: K3 at
  $\beta=1$ for rows 2108, 2110, 2112, 2120, 2122). Q argues that this is the
  worst place for a first lemma. I agree.

**(P-W3) Ultraviolet bookkeeping comes before the crux.**

- P's analytic effort starts with the quiet merger in the release's
  large-field histories. Check 1939 identifies this work as the account's own
  open item (CA-II Prop. 8.6) plus a priced witness for every cause of
  survival. P lists two causes (small merger, waiting nested component) and
  omits the third that check 1939 names (a second-class return).
- This is a prerequisite of the cubic consumer, not the crux. P says so:
  success "would still leave the finite number of crossover integrations and
  the terminal free energy to pay for".
- The record stopped its dedicated ultraviolet-carry slot until the band side
  has a method (row 1586; decision HOLDS AFTER CORRECTION, check 1596). I
  would apply the same rule here (ARGUED): no ultraviolet wrapping lane until a
  crossover estimate exists that needs it.

**(P-W4) The cubic-first choice has two costs that P understates.**

- Quantifiers. CHECKED: `su2_fixed_observable_gap_of_cubic` fixes the six
  release witnesses first and asks for (CUB-SEED) frequently along that
  sequence (`ym4d-term/GapChain/CubicSeed.lean` lines 213-226; check 1932:
  "frequently-in-j"). The purity consumer chooses the witnesses inside any
  infinite passing set (`lean/gapchain/GapChain/Offset.lean` line 701). P
  states the asymmetry but not its consequence: a cubic bound on an infinite,
  not cofinite, set of cutoffs is not consumable today. A cubic form of the
  Offset theorem must be written first. With P's suggested sides
  $n_0=2L^m$, $q=L^i$ ($L$ odd), $\ell=2qn_0=4L^{i+m}$ is not divisible by
  1024, so the purity Offset theorem does not apply as it stands. Carbon's
  Theorem 5.2 avoids the issue by proving the defect at all large $j$
  (`gap-p4-band-carbon.md` line 273).
- Flux sectors. The untwisted sum holds all eight electric sectors. Row 1930
  (ARGUED) says (CUB-SEED) then needs a positive torelon energy and a larger
  $n_0$. Check 1932 adds that "the seed bounds the whole sum of excited
  weights, so a positive energy alone is not enough". P mentions the cost and
  keeps purity as the fallback, which is right.

**(P-W5) External claims I could not check.** P's statements about the Gross
committee's assessment, the 25 November KITP statement and the 2026-11-04
submission have no note in the lane library (I searched for them). I did not
fetch them. The one I could check, OpenAI's limit order, matches the record
(`library/prior/oai-release-2026-11-11.md` line 32).

### 2.3 Where P is strongest

**(P-S1) The target, stated exactly.**

- Jaffe and Witten ask for local fields for the gauge-invariant polynomials in
  the curvature and its covariant derivatives. P's spectator example (a
  massive theory tensored with a massless one, observed only on the massive
  factor) shows that a gap in one scalar's cyclic subspace is not the Clay
  gap. My Phase B and Q both filed the fixed-observable issue as "not the
  crux". P is right that it changes the deliverable. Its fix is concrete and
  sized: extend the team's two-window covariance (`Stage3b.lean`: word families
  with centre-blind marks, line 27; `separated_periodic_covariance`, line 567)
  to $T_{11}-T_{22}$ and to mixed products, test a 45-degree rotation, and
  check covariance and clustering in one selected vacuum.
- Limit order. The Sussman-Alpoge release is volume-first (`Offset.lean`, "The
  volume-first witness on the prescribed passing set"). OpenAI's
  `jointExistence` takes the mesh limit at fixed volume and then a volume
  subsequence (record note, line 32). P: the same name and the same leading
  beta function supply neither equal limiting moments nor a licence to exchange
  the limits. Neither Q nor my Phase B said this. It binds every plan that
  takes the field algebra from one construction and the gap from the other.
- Witness logic, as in (P-W4): P's statement of it is exact.
- Spectral facts. The release's internal data give inverse-square clustering
  (CHECKED: `sa-ym4-lean-trajectory-check-astra62.md` lines 11 and 82). P's
  example is right: $\int_0^\infty Ee^{-E}e^{-tE}\,dE=(1+t)^{-2}$, so such a
  bound allows spectral weight near zero. The gap needs a bound at arbitrarily
  late times; cutoff-dependent constants are allowed; a time range bounded in
  physical units is not enough. This matches `ExpClusters` (`Stage0.lean`
  line 228, all $n$).

**(P-S2) Exact identities that any free-energy route needs.** All CHECKED by
re-derivation.

- $d\Phi_q/d\beta=6(qN)^4\big(\langle\tfrac12\operatorname{tr}U_p\rangle_N-\langle\tfrac12\operatorname{tr}U_p\rangle_{qN}\big)$,
  $\Phi_q(0)=0$ (a side-$N$ 4-torus has $6N^4$ plaquettes; probability Haar).
  It matches rows 1941/1943.
- $\Phi_q=\Phi_q^{k}-q^4\log(1-p_N)+\log(1-p_{qN})$. Half the budget needs
  $p_N\le1-\exp[-B_q/(2q^4)]=3.66\times10^{-10}$ at $q=256$. Consistent with
  check 1939, section 5.
- Matched nonwrapping contributions cancel against their $q^4$ copies. Only
  period-detecting contributions need decay. A per-site error that does not
  decay in $b$ costs order $b^4$.
- The kernel $k\equiv1$: the coarse density is the constant $Z_N$, it passes
  every interaction test, and the whole defect sits in that constant. This is
  the clearest statement I know of why effective-action tests, alone, say
  nothing about $\Phi_q$.
- $h=1-\tfrac12\operatorname{tr}(PQP^{-1}Q^{-1})=\tfrac12|PQ-QP|^2$ for unit
  quaternions; it is gauge invariant and zero for U(1);
  $\partial_z\Phi_q(0)=(qb)^4(\langle h\rangle_b-\langle h\rangle_{qb})$.
- The conditional-covariance split, with its Haar-noise control: a coarse
  field of independent Haar noise passes every coarse mixing test even for a
  massless fine theory, and then the whole signal is in
  $\mathbb E[\operatorname{Cov}(F,G\mid V)]$.

**(P-S3) Faithful to the record.** CHECKED against the sources: rows 1930 and
1932 (CUB, $\ell=2qn_0$, flux cost), 1935 (the counterterm correction), 1939
(survival causes), 1941/1943 (the plaquette-mean identity), 2189 (weights
$13/25$ and $2/25$, $|A|\ge1/25$, the open (2189.12)), 2192 ($ya\in[1,3]$ with
the remainder set to zero), 2194, 2195 (the narrow class excludes extended
loops) and 2197, `gapRate` and the purity definition in Lean. The fixed-spacing
note in `~/Projects/Physics` exists and does change the continuum question.

**(P-S4) Controls on the whole argument.** 4D compact U(1) on its massless
branch, with the right asymmetry: a failed SU(2) bound is inconclusive; a gap
proof for U(1) from the same hypotheses exposes a false step.

### 2.4 What I would take from P

1. The limit-order and witness paragraphs, verbatim, into the committee's
   target statement.
2. The cancellation principle and the $k\equiv1$ warning, as a rule for every
   effective-action or RG row: state the result for the period-detecting part
   of $\Phi_q$, not for the coarse density.
3. The mark $h$ and the identity for $\partial_z\Phi_q$, as a cheap
   group-selective falsifier inside any mechanism test.
4. The spectral-support remark, in every brief that turns lattice decay into a
   gap.
5. The stress-component extension of `Stage3b`, as a bounded Lean task beside
   the crux, not on it.
6. The $D_{ef}$ test and the one-link control, as a short certified note
   attached to the 2026-12-05 strong-side retarget. Not as a lane.

## 3. Answer Q

### 3.1 What Q proposes

Q reads the crux as one one-sided statement: an upper bound on twist stiffness
(a lower bound on fluctuations) from the bare start down to order one. It takes
either (PUR-io) or the split P4 + M4 + M2b of row 2078's Theorem 5.2. Its
template is the posted 2D O(N) proofs, read as five parts: start, closed class,
long step, short step, exit. Its main route (R1, about 55 percent) builds that
engine at weak coupling first. The first lemma, LS, is a long step split into
an orbital part (cancel the mass-like cost with a frame) and a spin part (the
bracket gain). R2 uses 3D SU(2) to fail fast on frames, closure and exit. R3
checks the 2D long step and redoes it in averaged form. R4 keeps the consumer.
Q discloses that its own model wrote rows 697, 1011, 2033, 2142, 2192 and 2195;
claims that rest only on those rows are not independent support for Q.

### 3.2 Where Q is wrong or weak

**(Q-W1) "LS would be the first theorem on file that uses dimension four and
the bracket together" (section 5) and "Nothing on file uses dimension four"
(section 4.5). Wrong as stated.**

- Ledger item W2: the calibrated trajectory
  $\beta_K/(K\log L)\to11/(3\pi^2)$, kernel-checked in `PurIo.lean`, "reads
  group and dimension" (`library/gap-band-ledger-opus.md`, section 3.1). Q
  cites this limit itself in its section 3.2.
- Ledger item W11, STEP-1: $K_{Ln}-K_n\to+11\log L/(8\pi^2)$ for the log purity
  as $g\to0$ at fixed box; the Maxwell step is zero; 5D is reversed (rows 1826
  and 1827, as the ledger and check 1831 state them; check 1831: row 1827
  HOLDS). This is a one-loop gain, false for U(1) and reversed in 5D, at every
  scale ratio $L$, for $g$ small depending on the box and on $L$.
- Row 1386's Proposition NEG, which Q cites, covers only statements "with
  content in the band at late cutoffs", under a belief-grade premise about 5D.
  W2 and W11 lie outside that scope: W2 lives above the release floor, and W11
  needs $g$ small depending on the box. So NEG cannot support "nothing on file
  uses dimension four".
- What would be new in LS is its uniformity (one $\beta_0$ for all
  $d\le\beta^\gamma$ and all large $n$) and its direction for the gap chain. If
  $\beta_0$ lies below the release floor, LS would be the first uniform
  statement inside the band that reads $d=4$ and the bracket. That is the
  claim Q can make. The use of $d=4$ and of the bracket is not new in itself.

**(Q-W2) LS has an on-file precedent and an on-file verdict that Q does not
engage.**

- The uniform form of STEP-1, STEP-1-U(l), was examined. Check 1831 says it is
  "strictly smaller than (PUR-io) and off its path at weak l, and its all-l
  form is the order-one band itself". Its TERM port failed (rows 1825 and
  1828).
- LS at $d\le\beta^\gamma$ is a weak-scale statement of the same kind. By the
  same verdict it is off the consumer path on its own. Its value is as the
  first rung of a ladder whose second rung (CL) has no candidate.
- Before a lane is funded, one reading row should say why LS, on $H_{1w}$ and
  with frames, escapes check 1831's verdict. Otherwise LS should be briefed as
  a method test only.
- In fairness: Q's design avoids row 2192's failure mode. An additive $O(1)$
  loss is affordable against a gain $\kappa\gamma\log\beta$ (Q section 3.3).
  Row 2192 failed because it needed constant precision per dyadic step at fixed
  $y=100$. The brief should state this difference.

**(Q-W3) Closure is the crux of R1, and it has no candidate.**

- Pinned classes fail in 4D. Rough full-face starts grow like
  $b(N_t-1)(N_t-2)/36$ (row 2078, Theorem 2.2; check 2082 HOLDS), and row
  2077 (7) (author only) shows the same at calibrated strength.
- The averaged-class argument, $(\mathbb E c)^2/\mathbb E v\le\mathbb E[c^2/v]$,
  shows only that an averaged bound follows from pinned ones. It does not show
  that an averaged hypothesis reproduces itself after conditioning on the next
  ring. Q labels this GUESSED, which is honest.
- Putting 55 percent of the effort on R1, whose critical step is undefined, is
  heavy. R3.2 (the averaged 2D long step) should gate the R1 budget.

**(Q-W4) The rate dichotomy omits two carries on file.**

- Q's threshold $2/3$ is right for H-M2b. CHECKED: Theorem 5.2's proof sets
  $r=g_1/\kappa_{\rm net}=3/(2+3\eta_0)$ and needs $4(r+\varepsilon)-6<0$
  (`gap-p4-band-carbon.md` line 279). My Phase B reached the same budget, $3/2$,
  from row 1010's transcription. Both are $1+2/d$ at $d=4$, so the agreement is
  not independent.
- Row 2079 (author only) gives a conditional passage from one periodic exit to
  CUB, with input (10) in place of a two-cutoff rate. Check 2082 records that
  (10) "can replace H-M2b". Q does not cite row 2079. So "the split form needs
  a rate above 2/3" is not shown for that carry.
- The record also has an any-rate form: a K-free class closed under
  exact-marginal blocking (row 1942's carrier (W-par-LF); row 1927: a repaired
  TERM "would put K2 on the consumer path with any finite rate"; both author
  only, and row 1927 labels this advice ARGUED). The exact
  carry of row 1751 (check 1752: transport HOLDS) is its transport step. Q's
  "either sharp up to a constant, or sharp within a third" is too narrow. The
  any-rate form moves the difficulty into a class problem, close to Q's own CL.

**(Q-W5) An overstatement about expansions.** Q's summary says expansions
"prove upper bounds on fluctuations around a known measure. This is why no
expansion reaches it." The strong-coupling expansion on file proves disorder:
row 2194 includes lattice clustering at rate $b/24$, and the bare gap holds at
$\beta\le0.816$. The accurate claim is narrower: expansions around the
weak-coupling reference bound fluctuations from above, and an expansion gives
disorder only where its own parameter is small. Q's section 4.1 makes the
narrower claim; the summary should too.

**(Q-W6) Citation and fact slips.** None changes Q's argument.

- "Row 1078 found no volume-free mixing bound for 3D SU(2) outside strong
  coupling": this is row 992 (at `FINISH.md` line 1078; an Opus literature
  reading, checked by no one). Row 1078 checks the 2D face reduction of row
  1077.
- "Within about two days": rows 2078 (ended 2026-12-02 01:48Z), 2083 and 2090
  (ended 13:00Z) ran on one day. The whole stiffness programme, from row 2064
  (launched 12-01 22:29Z), took about 15 hours. Q's point is stronger than it
  says.
- Q cites row 2082 only through rows 2090 and 2091. Row 2082 itself checked
  the start and the sewing identity (HOLDS) and Theorem 5.2 (HOLDS WITH
  CORRECTION), and it noted the row 2079 replacement for H-M2b.
- "$\varepsilon=10^{-22}$ (rows 2194/2195)": that is row 2195's value
  ($\kappa=352$ at $|\beta|\le7/10$). Row 2194 uses $\epsilon=1/2$ with
  $\kappa=368,\,2632,\,24108$.
- The ledger line "no proved strong endpoint at any y > 0" for effective
  actions is out of date in letter since row 2194 (check 2197 HOLDS). It holds
  in substance: entry needs Wilson purity to $10^{-137}$ or better.
- "Late cutoffs have $\beta_k>2^{2800}$": every calibrated cutoff does, since
  $y_F$ is the release's last-scale inverse coupling (ledger section 3.4).

**(Q-W7) The orbital/spin split is a heuristic.** $11/3=4-1/3$ is a
background-field statement. Nothing shows that a trial-map proof bounds the two
parts separately. The budget arithmetic is CHECKED:
$4p-q/3>(2/3)(11/3)$ gives $12p-q>22/3$; $q<4.67$ at $p=1$; $q<2.27$ at
$p=0.8$; $p>25/36$ at $q=1$. Q labels the split ARGUED; a brief should keep the
label.

### 3.3 Where Q is strongest

**(Q-S1) The direction of the inequality.** The chain needs cheap twists at the
physical scale, that is, an upper bound on stiffness. One-sided tools give such
bounds: trial fields, integration by parts, Cauchy-Schwarz. This explains why
pushing constants on either side of the band does not close it, and it selects
the tools. Neither P nor my Phase B stated it this sharply.

**(Q-S2) The five-part template, with accurate 4D status.** CHECKED: start
$H_{1w}(a)\le\beta$ (row 2078 Theorem 3.1; check 2082 HOLDS); rough-pin growth
(Theorem 2.2); one long-step trial only (row 2090); the charged exit (rows 2072
and 2076); the neutral exit of row 2083 is equivalent to the seed (check 2091).
The 2D figures are those of row 1009's reading (note lines 141-149): long step
$\operatorname{Var}J\ge(\log L)/\pi-C[\log B+(\log L)^2/v]$, short step
$c_{\rm sh}\min(v,1)$, marked "Restated, not checked". The table tells each lane
what it must supply.

**(Q-S3) The sewing identity carries no recursion.** CHECKED: Theorem 3.2 gives
$H_{1w}(da)-H_{1w}(Lda)=\frac{d}{nA}\big(u_d(\mathbf 1)-L\,\mathbb E_P[u_d]\big)$.
The expectation runs over rough cut data $z$, not over the flat start, so
Lemma 6.1 is the step restated (`gap-p4-band-carbon.md` lines 288-291 and 341).
This is a correct equivalence finding. I did not find it stated in the record.
Row 2078 lists the identity as a result (author only), check 2082 finds that it
HOLDS, and the lead's note on row 2082 counts "exact sewing" as an asset of the
one-wall stiffness.

**(Q-S4) The reading of row 2090.** CHECKED in the row's note: on the $4^3$
torus the guide gives $D=0.297,\,0.444,\,0.346,\,0.324$ at
$\beta=1,2,4,8$, with batch errors $0.007,\,0.024,\,0.046,\,0.103$. The first
three exceed $B=(2/3)g_1\log2=0.1717$ by more than three errors. The trial
families had two or three local fields. The inferred residual is $0.649$. The
row says the inequality is "neither proved nor refuted" and that the data "do
not rule out every finite-range field". The line ended under rule 13 (c) on
2026-12-02, before rule 13 (g) existed. It never received a kill kind or a
repair round: the kill-kind list covers rows 2092-2114, and row 2108 lists
2078/2083/2090 among the ended lines. Q's case for reopening the line fits
rule 13 (g).

**(Q-S5) The mass-like cost and the frame requirement,** with a numerical
budget for a lossy frame. This agrees with the record: row 2078 Theorem 2.2,
row 2090's spatial cost, row 1011 (N2), row 1380 Lemma H' (checked by row
1381).

**(Q-S6) Twins.** The spectator product (wall S2; check 2076: a neutral
spectator raises the cubic defect at $H=0$). And 3D U(1) at scales between
$\beta$ and $e^{c\beta}$, where the dimensionless stiffness is small but the
photon is still effectively massless. The second is right (ARGUED by me from
the exponentially small 3D U(1) mass at weak coupling) and new. It corrects my
Phase B, which set 3D aside because 3D U(1) is gapped.

**(Q-S7) Process.** The yardstick in bare coupling is a proxy. A consumable
yardstick is $d^*(\beta)$. First lemmas should not be forced to the lattice
scale at order-one coupling. CHECKED: four of the five consult answers (rows
2084, 2086, 2087, 2088) pushed the strong endpoint, and Neon (row 2085)
proposed the $H_{1w}$ variational test; `FINISH.md` line 2282 records the
owner's judgement that lead-written briefs "over-constrain the models and chase
proxies".

**(Q-S8) Numbers and provenance.** CHECKED: $0.2575$ per doubling;
$2.69\cdot2^{2800}$ e-folds; about 270 e-folds from $y=100$; about
$2^{2802}$ doublings (ledger: $3.883\cdot2^{2800}$); Bakry-Emery curvature
$1-8\beta_W$ (rows 812/815); hierarchical lattices group-blind
(`gap-brainstorm-max.md` line 407); Carbon's K4 (centre-free);
four lines stopped by the neutral sector (row 2100). Q labels each claim.

### 3.4 What I would take from Q

1. The S1-S5 table, as the reporting standard for every mechanism lane.
2. R3.1 and R3.2 first: a cross-provider check of the 2D long step, and the
   same step redone with Gibbs averages in place of the supremum over pins.
   They are cheap and decide whether averaged classes can close. They also
   test my own Phase B's Lane T.
3. A repair round for the one-wall line under rule 13 (g), with Q's changes:
   covariant response fields whose range is comparable with the slab
   thickness, and a first lemma at weak coupling with a long step.
4. LS as the first lemma of that repair, split into LS-orb and LS-spin, after
   a reading of rows 1825-1831 (STEP-1) that says what LS adds.
5. The frame budget $12p-q>22/3$ as a design target, labelled ARGUED.
6. 3D U(1) at intermediate scales, as the exit twin.
7. The $d^*$ yardstick, with the rate threshold set by the chosen carry:
   $2/3$ for H-M2b, unknown for row 2079's (10), any rate for a closed class.

## 4. Where P and Q disagree, and my call

| Question | P | Q | My call, and the evidence |
|---|---|---|---|
| Effective-action KP as a landing pad | test entry first ($D_{ef}$) | stop | Stop. Row 2197 (any admissible class needs Wilson purity to $10^{-137}$ at best); P's own one-link control; row 2189 (20). |
| Where the first lemma sits | two-cell amplitudes at the crossover, order-one coupling | weak coupling, long step $d\le\beta^\gamma$ | Q. It has a small parameter, the U(1) and 5D twins apply cleanly, and additive losses are affordable. Engage STEP-1 first (Q-W2). |
| Mechanism | "the central conjecture"; signed singlet recoupling hinted | one-sided stiffness engine; closure missing | Q's is a bet with a template and a 2D precedent. P's is a measurement plan. Neither has the closing idea. |
| Fixed observable | keep a second field from the first calculation | "does not change the crux" | Both are right, about different layers. The finite-volume seeds bound every neutral state (Lemma BR in `CubicSeed.lean` uses the whole untwisted thermal sum). The scalar restriction enters in the continuum layer and the consumer. Run P's `Stage3b` extension as a small parallel task. |
| Consumer | CUB first, purity second | (PUR-io), or Form 2, which ends in CUB | Both reach CUB. Neither cites row 2079 or the any-rate closed-class form. State the rate threshold per carry. |
| Ultraviolet work now | quiet mergers, one analytic effort | M2b by reading only | Q. Rows 1586/1596: no ultraviolet lane until the band side needs it. |
| 3D SU(2) | not discussed | R2, about 20 percent | A small lane after R3.2. The 3D U(1) exit twin makes it discriminating. |

One further disagreement touches my own answer. Q (section 8) says gap proofs
for the bare Wilson action at a fixed coupling in the band have no consumer,
citing row 2033 (author only, Q's own model). Row 2033's reason is that the
trajectory hands the strong side last-scale kernels, so only a kernel-general
tool has a consumer. That holds for the release-kernel architecture. It does
not hold for a 2D-style carry, where a statement about the bare action at one
reference cutoff, uniform over couplings up to $b$ with a stated loss, is
carried to finer cutoffs by an ultraviolet comparison (row 1010's reading of
OpenAI's O(3) paper, checked by no one; my Phase B Form B-approx). Q's
statement is right for a single fixed coupling. Which carry the team adopts
decides whether a bare-action family statement has a consumer (ARGUED).

**Overall.** I would take Q's route structure (engine, template, twins,
reading of the one-wall line) and P's target statement and identities (field
content, limit order, witness logic, cancellation principle, spectral
support). I would drop P's first calculation as a lane and gate Q's R1 budget
on R3.2.

## 5. What this review changes in my own Phase B answer

- **3D.** Q's exit twin corrects my Phase B, which said that "the bracket test
  does not discriminate in 3D". It discriminates at the scale of the gap: SU(2)
  must gap at scale of order $\beta$, U(1) only at $e^{c\beta}$. I would raise
  my 3D test bed from "small presence" (debugging the dressing only) to a small
  lane that also tests the exit.
- **Fixed observable.** P's case moves the stress-component extension into my
  Lane I (the Lean conditional) as a named clause.
- **Limit order.** P's point adds a question to my Lane I2 reading: which
  construction's limit order does the carry use, and what licenses the
  exchange of limits.
- **The one-wall line.** My repair-round step listed rows 720, 1011, 1013 and
  1380. Q's reading of row 2090 puts the one-wall line (2078, 2083, 2090) first
  in that list.
- **STEP-1.** Rows 1826-1831 are a precedent for my M-b sub-lane too. I did
  not cite them.
- **The 3/2 budget.** Q derives it from H-M2b; I took it from row 1010. It is
  the same arithmetic, $1+2/d$ at $d=4$. Consistent, not independent.
- **Effective-action tolerances.** My $10^{-137}$ (at $7/10$) and P's
  $10^{-1122}$ (at $4/5$) are both row 2197's figures. No change.
- **What I keep.** My M-a sub-lane (a zero-flux handle, screened against the
  mixed-action twin K7) has no counterpart in either answer. Q's
  direction-of-inequality framing sharpens it: a correlation inequality for
  M-a must also be one-sided in the right direction.

## 6. Checks I ran, and what I did not check

**Re-derived in this session** (by hand; Bessel values by series and by
quadrature in a short Python run):

- P: the $D_{ef}$ bound and its counting; the one-link control
  ($D_{ef}=0.609$); the adjoint value $8\gamma$; $h=\tfrac12|PQ-QP|^2$;
  $\partial_z\Phi_q$; $d\Phi_q/d\beta$; the history split and its threshold
  $3.66\times10^{-10}$; $|A|\ge1/25$ for the 2189 kernel; the spectral example
  $(1+t)^{-2}$; $\ell=2qn_0=4L^{i+m}$ and its failure of $1024\mid\ell$.
- Q: $r<3/2$ from $4(r-1)<2$; the frame budget; $0.2575$, $0.1717$,
  $2.69\cdot2^{2800}$, $270$; the direction of the Cauchy-Schwarz step; the
  error margins in row 2090's table.

**Read in the record** (clone at `6f31175a5`, the revision P names):

- Lean: `ym4d-term/GapChain/CubicSeed.lean` (whole); `Offset.lean` lines
  660-760; `Stage0.lean` lines 220-246; `Stage3b.lean` lines 20-34 and 560-575;
  `PurIo.lean` line 25; `RECEIPT-CubicSeed.md` (head).
- `FINISH.md`: rule 13 (line 70); the kill kinds (line 74); line 2282; rows
  697-699 (results), 812 and 815 (in part), 992, 1009, 1077, 1078, 1386, 1586 and 1596 (results), 1751, 1752, 1827,
  1831, 1842, 1847, 1927, 1930, 1932, 1935, 1939, 1941-1943, 2005, 2033, 2064,
  2067, 2071, 2072, 2076-2079, 2082-2088, 2090, 2091, 2100, 2108 (part), 2124, 2189,
  2192, 2194, 2195, 2197.
- Library notes, at the lines cited above: `gap-effkp-astra62.md`,
  `gap-effkp-check-opus.md`, `gap-effkp-fable.md`, `gap-wpar-astra62.md`,
  `gap-weak-construct-fable.md`, `gap-wraph-fable-check-astra62.md` (section 5),
  `gap-band-ledger-opus.md` (section 3), `gap-h1w-var-astra62.md`,
  `gap-p4-band-carbon.md`, `gap-p4-1w-carbon.md`,
  `prior/gap-o4-pinned-cell-read-opus.md`,
  `sa-ym4-lean-trajectory-check-astra62.md`, `gap-obscheck-strong-astra62.md`,
  `prior/oai-release-2026-11-11.md`, `gap-brainstorm-max.md` line 407,
  `gap-part-draft.md` line 163.
- `~/Projects/Physics`: the fixed-Planck-spacing note P cites (head only).

**Not checked by me.**

- Sources outside the record: the Jaffe-Witten text, the Gross committee
  page, the KITP statement, the November submission, the release on GitHub,
  the 2D papers.
- Proofs I relied on as stated: row 2189's obstruction (20) (author only);
  Carbon's theorems beyond their statements and check 2082; rows 1011, 1380
  and 1381 (from my Phase B reading).
- Q's periodicity of $Z(\theta)$ (section 4.6), its 3D ladder, and its ramp
  cost formula; the variational inequality (V) in Neon's note.
- P's claim that U(1)'s "Haar integrations and local cancellations work too";
  P's stress-tensor plan beyond the Lean names it cites.
- No Lean replay was run. Nothing here moves a band endpoint.

