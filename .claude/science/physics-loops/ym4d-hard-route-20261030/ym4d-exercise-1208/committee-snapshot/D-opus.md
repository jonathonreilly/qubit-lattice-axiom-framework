# Phase D synthesis: one plan from answers P, Q, R and their blind reviews

Date: 2026-12-05. Status: COMPLETE (sections 0-12).

## 0. Provenance and method

- Inputs, read in full once each: `committee-D/answer-P.md`, `answer-Q.md`,
  `answer-R.md`, `review-by-P.md`, `review-by-Q.md`, `review-by-R.md`.
  A review's letter is its author's own answer.
- I opened no other file in `~/ym4d-lead/committee` or
  `~/ym4d-lead/committee-C`. The reviews link to `committee-C/answer-*.md`
  line numbers; I did not follow those links.
- Record checks: working clone `~/ym4d-lead/clone` at `6f31175a5`
  (2026-12-05 09:18 -0500, the revision the reviewers used). "LANE" below is
  `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.
  "Row N" is row N of `LANE/FINISH.md`.
- I edited no repository. I committed, pushed and posted nothing. This file is
  the only file I wrote outside my private scratch folder, which holds small
  helper scripts for reading `FINISH.md` rows, checking quotes and
  recomputing numbers.
- Labels. CHECKED: I opened the record source in this session and it says
  what is claimed (file and line given). CITED: an answer or review says it
  and I did not open the source. ARGUED: reasoning (mine or a member's),
  checked by nobody. A member's label is kept when I relay its claim.
- Independence. I run on the same model family as several record rows that
  this plan relies on (for example the checks in rows 1691, 2197 and the
  skeleton of row 2048 are by Claude Opus 5.5). My agreement with those rows
  is not independent evidence. The other synthesizer is the independent
  read.
- Names. The three answers use three naming systems for the same forms
  (review-by-Q, R-W9). Section 1 fixes one set. I use only those names.
- The record already holds a combined map of the problem: the frozen skeleton
  `LANE/library/gap-crux-skeleton-combined.md` (row 2048, Claude Opus 5.5,
  author; cross-provider check row 2059 with binding corrections in its
  section 0a; steering items S1-S3 from checks 2074 and 2076 in its section
  0b). None of the three answers cites it (CHECKED by search). I read it in
  full and use it as the base map. Where the committee goes beyond it or
  corrects it, I say so.
- Section 11 lists every record check I ran, with file and line.

## 1. Names used in this plan

| Name here | Meaning | Skeleton | P | Q | R |
|---|---|---|---|---|---|
| purity input | (PUR-io): purity $\ge 457/625$ on every periodic cube of side $\ell L^k$, $1024\mid\ell$, at infinitely many calibrated cutoffs | M1b | second entry | Form 1 | the consumer's input |
| cubic input | (CUB-SEED): $q^4\log Z_N-\log Z_{qN}\le (q-1)/81$, $N=n_0L^{K_j}$, $n_0$ even, $q\ge256$, frequently along the witness sequence $K_j$ fixed first | M1a | first entry | where Form 2 ends | not used |
| lossy form | one lattice estimate at weak bare coupling with a size loss $\lambda<3/2$ (net gain above $2/3$ of the one-loop rate), plus an ultraviolet carry at fixed physical side | form A (IR-LOSSY + UV-RATE) | not weighed | Form 2 (P4 + M4 + M2b) | Form B-approx |
| exact-carry form | a class closed under exact-marginal blocking with mixing uniform over it at any rate, plus entry of the blocked Wilson measures | M2c with a class | not used | not used | Form B-exact |
| direct crossing | the band crossed by a fixed number of scale steps from the last weak side, with no rate | form B (BAND) | main attack | not used | "Form A" |
| engine | a scale-stepping monotone with a net gain per scale | M5 | none | R1 | M-b |
| flux half | the centre-flux (nonsinglet) part of the thermal weights | 0b S2 | inside $\Phi_q$ | the charged exit | M-b |
| neutral half | the zero-flux (glueball) part; phase uniqueness | 0b S2, M4 | inside $\Phi_q$ | the neutral exit | M-a |
| mixed-action line | the first-order line of the fundamental-adjoint SU(2) action; RECALLED from Bhanot and Creutz, not read (FINISH.md line 792) | none | none | none | "K7" |
| coexistence twins | PROVED weights with two coexisting Gibbs states: row 712 Proposition V (same-provider check 716), row 1948 (check 1952), row 1953 (b) (check 1958) | K2 | none | none | none |

I do not use the letters "form A/B", "K7" or "Form B-exact" below. The
skeleton's checklist items K1-K10 are written "checklist K1" and so on, to
keep them apart from the kill kinds K1-K4 of rule 13 (g).

## 2. Summary: the plan on one page

**Shape.** For SU(2) others built the existence layer in Lean: the
Sussman-Alpoge release (with Claude and Codex), built on Balaban's method, and
OpenAI's all-group `JointExistence`. The team owns Lean consumers that turn one
finite-volume lattice input into a mass gap and a unique vacuum for the
fixed-observable continuum limit. One input is missing: an estimate that
crosses the band of order-one coupling uniformly in the cutoff. The Clay
statement adds two large blocks of a known kind: the wide field content (a gap
for one scalar is not the Clay gap: P's spectator example) and every compact
simple group.

**Difficulty.** A missing mechanism, not missing constants. It has two parts,
and neither exists: (a) a closed, annealed, dressed class on which a
non-perturbative running coupling keeps more than $2/3$ of the one-loop rate
from weak coupling through the crossover (the engine; it controls the flux
half); (b) a handle on the neutral half, which no stiffness, twist or
step-scaling quantity sees. Any mechanism must fail for 4D U(1), 5D SU(2), the
proved coexistence twins and the spectator product, and must be centre-free on
the route meant for every group.

**Routes.** Keep the lossy form as the primary form (Q, R, the skeleton; P
dissents, section 9). Run two research lanes of equal rank: the engine lane (a
rule 13 (g) repair round of the one-wall stiffness line, first lemma a long
step at weak coupling) and the neutral lane (the two-torus defect through
plaquette-mean comparisons). One cheap lane gates the engine's budget: a
cross-provider check of the 2D template and an averaged version of its long
step. Two small standing lanes: the wide target (a stress component in the
Lean chain; a limit-order reading) and the interface (Lean statements only
when a brief needs them). 3D SU(2) is a small lane after the template result.

**First steps.** Eight items, all startable now (section 6). Four are checks,
readings, a screen and Lean work. Three are research calculations: the
averaged 2D long step, the finite-slab response kernel (engine) and the first
signed neutral estimate. One is a set of owner decisions.

**Early signs of a wrong route.** One twin rule (a proved twin rejects the
complete implication it violates, nothing more); the carry test with the
threshold of each carry; the flux-half test; the cancellation test; the
equivalence test; the 2D test (reproduce O(3), fail O(2)); and the
lane-specific kill signals of section 7.

**Stop.** Bare-coupling endpoint increments; the effective-action KP class of
row 2194 as a landing pad; the explicit weak endpoint as a goal; statements
uniform over pins or backgrounds; undressed moves; fixed-radius positivity
certificates; twist or step-scaling quantities as seeds by themselves;
bridges and wrappers; sums of individual polymer-map moduli (scope corrected);
Lean receipts of arithmetic; short unchecked probes; a second ultraviolet
derivation; first lemmas at the lattice scale at order-one coupling; wrapping
work on the ultraviolet side until a crossover estimate needs it (P dissents).

**Owner decisions this plan needs** (section 9.1): the narrow or wide reading
of "exists" (O0), with the question whether uniqueness of the limit is
required; the 12-05 strong-side target, which by review-by-Q's reading all
three answers and check 2197 judge not to be an entry class as it stands; the
12-05 weak-endpoint lanes; how rule 13 (c) judges a multi-rung engine line;
one yardstick line per lane; the shares.

**Odds.** No member has the closing idea. Q: "Odds. Low, in my judgment." R:
"I do not expect it on a schedule." P calls its key step "the central
conjecture". The plan puts effort where a proof would have to be and makes
each failure visible early.

## 3. The true shape of the problem

### 3.1 What exists, and who checked it

| Block | Content | Status in the record |
|---|---|---|
| Existence, SU(2), tr $F^2$ | Sussman-Alpoge release (3932084a9b82): subsequential continuum limit of 4D SU(2) Wilson on a least-root calibration with $\beta_K/(K\log L)\to 11/(3\pi^2)$; centred tr $F^2$ moments; a mixture of components with the full OS axioms, O(4) and clustering without a rate. No gap, no uniqueness of the limit. | Kernel replay by the lead (row 1455); meaning read in rows 1449, 1450, 1453 (skeleton E1). |
| Existence, every compact simple G | OpenAI `JointExistence`: component Wightman theories with a unique vacuum per component, OS for the centred stress-trace family, an OPE with a power-bounded remainder, a non-free clause. The infinite-volume limit is a phase mixture; no gap; no perturbative matching. | Reading row 2062 (CHECKED). The working group reports a kernel replay; the lane deferred its own replay. |
| Consumers, SU(2) | Purity consumer (`Offset.lean` L701): the witnesses are chosen inside any infinite passing set, $1024\mid\ell$; gap $(2/\ell)\log(2^{18}/5041)$ and a unique vacuum. Cubic consumer (`CubicSeed.lean` L213-226): the witnesses are fixed first and the seed must hold frequently along them. `ExpClusters` (`Stage0.lean` L228) is the formal end (`Stage2.lean` L588). | Kernel: rows 1679 and 1691; row 1930 with check 1932 (HOLDS WITH CORRECTION). |
| Infrared step at fixed coupling | Theorems D and S: one small seed on one box gives a gap on every larger box. | Checked rows 697-699; Lean `wilson_theoremS`. |
| Conditional bridges | Theorem T (row 1332): a finite bound, an ultraviolet carry and a lossy infrared carry give the seed. Theorem 5.2 of row 2078: P4 + M4 + M2b give the cubic input and the gap; row 2079's input (10) can replace M2b. Exact carry (row 1751): $X=\log\operatorname{tr}(P_0T^u)-u\log\lambda_0$ is preserved by exact-marginal blocking. | Check 1335 HOLDS AFTER CORRECTION; check 2082 HOLDS WITH CORRECTION; row 2079 author only; check 1752: transport HOLDS for the partition-function definition of $X$. |
| The band | Strong endpoint $0.816009490$ for the bare Wilson measure on even tori with periods at least 26. Weak endpoint existential, $y_F>2^{2800}$. "Lemmas proved inside the band: none strictly above 816009490/10^9." | `FINISH.md` line 72 (CHECKED). |

### 3.2 What the Clay statement asks beyond this

- **One scalar is not enough.** P: "Even a perfect mass bound for all
  products of the scalar field can miss another field." Its example: tensor
  a massive theory with an independent massless one and observe only the
  massive factor. Every Schwinger function of the observed field is unchanged;
  the full Hamiltonian has spectrum down to zero. The record agrees (skeleton
  correction C16: "A scalar gap gives no mixed bound") and leaves the reading
  of "exists" to the owner (decision O0).
- **Where the restriction enters.** The finite-volume seeds bound every
  neutral state: Lemma BR in `CubicSeed.lean` uses the whole untwisted thermal
  sum (review-by-R). The restriction to tr $F^2$ enters in the continuum layer
  and in the consumer. So widening is continuum work on the same witnesses:
  more fields, mixed products, one spectral estimate for a generating family,
  a stress tensor fixed by a Ward identity, O(4) for tensor fields.
- **Limit order.** The Sussman-Alpoge release takes the volume first. OpenAI
  takes the mesh limit at fixed volume, then a volume subsequence, and selects
  a phase. P: "Sharing the name “Wilson SU(2)” and the leading beta function
  supplies neither." A gap estimate moves between the two constructions only
  through equal limiting moments in consistent units, or through uniform
  estimates that license the exchange of limits.
- **Every compact simple group.** $G_2$, $F_4$, $E_8$ have trivial centre
  (check 2059, C8). The route meant for every group must be centre-free.
  Review-by-P adds that SU(N), Sp(n) and others do have a centre, so a
  centre-dependent lemma can serve those groups as an aid, never as a
  load-bearing step of the universal route.
- **Uniqueness of the limit.** R lists it as a Clay requirement; review-by-P
  and the skeleton (E4, "not needed for the boxed sentence") do not. Open
  (section 9.1).

### 3.3 The missing input: one OR-node with several sufficient forms

For SU(2) in the narrow reading, one sufficient lattice input is missing. The
forms below are alternative sufficient forms with no converse known (check
2059, C10).

1. **Purity or cubic input directly, sharp.** Review-by-P corrects Q's reading
   of the purity input as "a sharp correlation-length law up to a constant".
   With one excited level of
   multiplicity $D$ at $x=e^{-mt}$ the purity is $(1+Dx^2)/(1+Dx)^2$, which
   falls below $457/625$ for large $D$ (I recomputed: $D=10$, $x=0.1$ gives
   $0.275$). So the input also bounds how many low states a fixed physical box
   holds. And the calibration fixes $L^K$ only up to $e^{o(K)}$ against the
   one-loop formula.
2. **Lossy form.** With the standard $L^{-2}$ carry the size loss must be
   $\lambda<3/2$: a net gain above $(2/3)g_1$ per unit log-scale,
   $g_1=11/(3\pi^2)$; above $1/2$ with an $L^{-4}$ carry; loss $(d+2)/d$ in
   dimension $d$ (Theorem T, check 1335; skeleton 3.8). Q (from Theorem 5.2)
   and R (from row 1010) reach the same number by the same arithmetic, so the
   agreement is not independent (review-by-R). With row 2079's input (10) the
   threshold is not known.
3. **Exact-carry form.** Any rate, but a class problem. The class must contain
   non-plaquette terms of order $y$ (row 1953 (a), check 1958: remainder at
   least $2^{-207}y$ on the coarse $4^4$ torus), must have no fixed temporal
   range (row 1959, check 1960), must exclude the coexistence twins (row 1953
   (b), check 1958), and must keep normalization data. Review-by-P: $X$
   depends on total masses; doubling every unnormalized integral leaves every
   normalized expectation unchanged and raises $X$ by $\log2\approx0.693$,
   above the whole budget $\tfrac12\log(625/457)\approx0.157$.
4. **Direct crossing.** (EB-cub) is "the crux in K-free form" (row 1930). Its
   weak leg has checked trouble: each new input of the weak chain is strictly
   stronger than what it implies (check 2057); the reduction of (WRAP-H) to
   Proposition 8.6 fails (check 1939).
5. **Other forms on file:** SIGN with RIGID, the one-cell estimate, the slab
   flux (skeleton 3.7, ranked below the first two).

**Quantifiers (CHECKED in Lean).** `CubicSeedAlong` is
$0<n_0\wedge 2\mid n_0\wedge 256\le q$ and the bound frequently along the
fixed witness sequence (`CubicSeed.lean` L170-172). A cubic bound at
infinitely many cutoffs off that sequence is not consumable without an
extraction theorem (check 2059, C7; review-by-R, P-W4). The purity consumer
picks its witnesses inside the passing set (`Offset.lean` L701-707).

### 3.4 Anatomy along the calibrated trajectory

| Stretch | What is needed | State |
|---|---|---|
| Start | $H_{1w}(a)\le\beta$ at thickness one | PROVED: row 2078, Theorem 3.1; check 2082 HOLDS |
| Weak ladder | All but a bounded number of the scale steps at every late cutoff. Net gain above $(2/3)g_1\log2\approx0.172$ per doubling. From the full slope $g_1\log2\approx0.258$ this leaves an additive loss below about $0.086$ per doubling, or a loss of order one per long step of ratio $L$ with $\log L$ large. | Open. The truth is perturbative; no proof. |
| Crossover | A fixed fractional gain per step at order-one coupling | Open |
| Exit | Charged part: nonsinglet wall fraction at most $2H$ (check 2076 HOLDS). Neutral part: open (skeleton 0b, S2; check 2091: the composite monotone of row 2083 already contains the all-sector seed). | Half open |

Q's figure of about $2^{2802}$ doublings measures one-loop running from the
release floor. Check 1752 says that floor "is a sufficient condition of the
chosen construction, not an error constant for another block map". So the
figure is not a requirement on a new engine (review-by-P makes the same
point). The structural point stands: the number of weak steps grows with the
cutoff, so any per-step loss must stay below the margin.

The two halves (R; record checks 2076 and 2091; row 720): the flux half has
candidate handles, all open at order-one coupling; the neutral half has none.
For $G_2$ the neutral half is the whole gap.

```
Clay(G) = existence(G) + wide field content(G) + gap(G)
  existence      SU(2), tr F^2: KERNEL (release); every G: CITED (OpenAI components, phase mixture)
  wide content   open, known kind; decision O0 says whether the team claims it
  gap(SU(2))     consumer [KERNEL] o input
    input        <= one band form + the ultraviolet carry that form needs
    band form    <= engine (flux half) + neutral handle (neutral half)      both missing
```

## 4. Where the essential difficulty lies

### 4.1 A mechanism, not constants

The three members agree, and the record agrees.

- R: "Nobody has such a mechanism." Q: "I now put the essential difficulty
  in a **missing object**, not in a missing estimate inside a window of three
  octaves." P calls the decay of its cell amplitudes "the central
  conjecture".
- Constants do not cross the band (CHECKED). The yardstick says "Lemmas
  proved inside the band: none strictly above 816009490/10^9" (`FINISH.md`
  line 72). The five 12-05 weak-side rows moved no endpoint: row 2189 "no
  explicit weak endpoint"; rows 2190, 2191 and 2192 end in K3; row 2193 stops
  at a first unproved step. Check 2197: entry into the effective-action KP
  class "contains the whole weak-to-strong crossover" (line 2280). Check 1752:
  the release floor "is a sufficient condition of the chosen construction, not
  an error constant for another block map" (line 1839).

### 4.2 The direction of the inequality

- Q's central point (review-by-R calls it Q's strongest): the chain needs
  cheap twists at the physical scale. That is an upper bound on stiffness, a
  lower bound on fluctuations. One-sided tools give such bounds: trial maps,
  integration by parts, Cauchy-Schwarz. Pushing constants on either side does
  not reach it.
- Correction adopted (review-by-R, Q-W5). Q's summary says that expansions
  cannot reach it. That is too wide: the strong-coupling expansion proves
  disorder where its own parameter is small. The accurate claim: expansions
  around the weak-coupling reference bound fluctuations from above; an
  expansion gives disorder only where its own parameter is small.
- Consequence for a cell expansion at the crossover (review-by-Q, P-W2,
  ARGUED). An expansion of the interaction between cells passes a disorder
  bound on. It does not create one. P says the same thing in its own terms:
  the decay of the connected amplitudes is "the central conjecture". Record
  guides at bare coupling (CHECKED): row 2096, "the singlet-bypass bound FAILS
  (0.933 > 0.25)" (check 2099: "all six items HOLD"); row 2103, three
  neutral-sector candidates refuted at $\beta=1$. These rows do not refute
  P's cell version. They show that the first forms of the idea gave no gain.

### 4.3 Why the 2D engines do not port

The template is Q's five parts: start, closed class, long step, short step,
exit. Its source is three reading rows, 1007, 1009 and 1010, each "checked by
no one" (CHECKED); the note of row 1009 says "Restated, not checked". In 2D
all five parts hold because a global rotation is an exact symmetry that acts
on every pin (Q), and because a ferromagnetic inequality lets the spin
channel control the even sector (R).

The 4D facts, with the status the record gives them. R states several of
them wrongly (review-by-Q, R-W1). I checked each line in `FINISH.md`.

| Fact | Row | Status in the record |
|---|---|---|
| Lemma CEN and Corollary CEN2: only central link symmetries | 1011 | FAIL in the cross-provider check written in row 1011 (line 1099: "CEN and CEN2 FAIL at 266 and 279–281"). Lemma CEN+ of row 1016 replaces CEN with scope corrections (line 1104). R cites CEN as standing. Q cites it through the wrong checks and corrects this itself (review-by-Q, section 6, item 2). |
| Lemma TWIST: every gauge twist of pinned data is removable | 1013 | HOLDS in the cross-provider check (line 1101). R calls it unchecked. The same check says the exclusions of candidates C1 and C2 "are not established"; the lead: they are "open again, with no mechanism". |
| Proposition B': no pin-uniform classical-action bound | 1011 | Keeps its finite-volume content (line 1099). Theorem BH of row 1016 (cross-provider check: HOLDS AFTER CORRECTION) shows that the direct port fails also for homogeneous strengths. Still open: "the Schrodinger-functional bound at the trivial pin" (row 1016). R calls the homogeneous case "still OPEN". |
| The broad no-go for exact reformulations | 1016 | "not proved"; the route is "unresolved, not closed" (line 1104) |
| Lemma H' and Theorem C1: a mass in the cost form caps the gain; lab-frame link moves gain nothing in scale | 1380, 1381 | CITED from R: H' HOLDS, C1 HOLDS AFTER CORRECTION; "gain only from dressed moves" is row 1380's judgement. I did not open these rows. |
| Twist ratios and step-scaling couplings hold the flux half at most | 720 | CHECKED (line 804); same-provider check 727; check 730 not opened |
| Pinned rough starts grow like $b(N_t-1)(N_t-2)/36$ | 2078, Theorem 2.2 | CHECKED (line 2160); check 2082: "Proposition 2.1 and Theorem 2.2 HOLD" (line 2164) |
| The matched-pin gain averages to zero over the midpoint law, so "a pointwise positive gain at almost every pin is false at any coupling" | 2067, identity (4) | CHECKED (line 2149); author only; the lead read the identity and judged that it "changes no route". No member cites it. |

The mass-like cost (Q, section 4.3, ARGUED; review-by-R, Q-S5). A
continuous twist of a gauge field is a constant abelian boundary field, not a
symmetry. On rough fields its cost grows like the square of the thickness. At
Gaussian order a momentum shift cancels this cost exactly (row 2078, Theorem
4.1; check 2082: HOLDS WITH CORRECTION, for the Gaussian density coefficient
with a common regulator in the stated order of limits, CHECKED line 2164).
So a trial map must carry the fine fluctuations with a local frame, scale by
scale. Review-by-P adds two limits. On a finite torus a continuous momentum
shift does not preserve the discrete momentum sum, so gauge covariance alone
does not give the cancellation on a finite interacting slab. And the cross
term $2\operatorname{Cov}(J_o,J_s)$ can cancel a gain claimed from separate
orbital and spin bounds; the two-layer variational identity on file writes
the joint residual as one square. Q's budget for the split, $12p-q>22/3$:
arithmetic CHECKED (review-by-R; I recomputed $q<4.667$ at $p=1$, $q<2.267$
at $p=0.8$, $p>25/36$ at $q=1$); the split itself is a background-field
heuristic (review-by-R, Q-W7).

The use of $d=4$. Q: "It would be the first theorem on file that uses
dimension four and the bracket together." Review-by-R (Q-W1, Q-W2) corrects
this, and I checked the rows. STEP-1 (rows 1826 and 1827) gives
$K_{Ln}-K_n\to+11\log L/(8\pi^2)$ at a fixed box as $g\to0$, zero for
Maxwell, reversed in 5D. Check 1831 says that its uniform form "is strictly
smaller than (PUR-io) and off its path at weak l, and its all-l form is the
order-one band itself" (line 2287). Proposition NEG (row 1386) covers only
statements with content in the band at late cutoffs, under a belief-grade
premise about 5D. What Q's long step LS would add is uniformity: one
$\beta_0$ for all $d\le\beta^\gamma$ and all large $n$, on the stiffness that
the cubic chain consumes. On its own LS is off the consumer path by the same
verdict. Its value is as the first rung of a ladder.

### 4.4 Two missing objects

**(a) The engine, for the flux half.** A class of measures, closed under one
scale step, on which a running stiffness keeps more than $2/3$ of the one-loop
rate from weak coupling through the crossover. What the record and the
reviews require of it:

- Not a supremum over pins: pin-uniform bounds are false (Proposition B',
  Theorem BH, row 2078 Theorem 2.2).
- Not a pointwise gain at almost every pin either (row 2067, identity (4)).
  An averaged class must say which averaged quantity gains (ARGUED: this is
  my addition; no member engaged identity (4)).
- Dressed moves with a frame, and the mass-like cost cancelled, not estimated.
- Closure, which nobody has. Q's candidates (GUESSED): an averaged class;
  Balaban's covariant averaging maps used as definitions; the gradient flow.
  Review-by-R (Q-W3): the inequality $(\mathbb E c)^2/\mathbb E v\le\mathbb
  E[c^2/v]$ shows only that an averaged bound follows from pinned ones, not
  that an averaged hypothesis reproduces itself. Review-by-P: in the 2D O(4)
  template the conditional covariance $C_c=vI-H_c-c_0P_a$ must be positive at
  the sampled boundary, and a bound on $\mathbb E H_c$ does not give that;
  and sewing reweights the law of the cut data.
- The sewing identity carries no recursion (Q, section 4.4; review-by-R
  CHECKED it): $H(d)-H(sd)=d\,[u_d(\mathbf 1)-s\,\mathbb E_Pu_d]/n^3$, and
  nothing relates the sign of the average to the curvature at the identity
  wall (review-by-P).

**(b) A handle on the neutral half.** No stiffness, twist or step-scaling
quantity sees the zero-flux sum (row 720). The record reached the same wall by
computation (CHECKED): check 2076 says the slab stiffness bounds only the
nonsinglet wall fraction (at most $2H$), and a neutral spectator raises the
cubic defect at zero stiffness; check 2091 says the composite monotone of row
2083 "already contains the all-sector seed". The 2D proofs reach the even
sector by a ferromagnetic inequality (row 1010's reading, checked by no one).
SU(2) has no such inequality on gauge-invariant data (R). The centre
embedding does not supply one. Given $V$, the signs $z_e$ in $U_e=z_eV_e$
form a $Z_2$ gauge model with plaquette couplings $\tfrac\beta2\operatorname{tr}V_p$
of both signs. On a frustrated cube every choice of signs leaves a negative
coupling, on a set of positive Wilson probability at every finite $\beta$
(review-by-P, exact example with $A=\operatorname{diag}(e^{i\pi/4},e^{-i\pi/4})$;
review-by-Q, the monopole obstruction of Mack-Petkova and Tomboulis,
RECALLED). I checked $\operatorname{tr}A=\sqrt2>0$ and $A^4=-I$, so the
marked face has trace $-2$. So a direct ferromagnetic centre comparison fails
configuration by configuration. An averaged argument must control the
frustrated cubes. For $G_2$ the neutral half is the whole gap (R).

The handles that exist are bookkeeping, with no estimate yet:

- the two-torus defect $\Phi_q$ itself, which is neutral by construction (P);
- its coupling derivative, $d\Phi_q/d\beta=6(qN)^4(\langle\tfrac12\operatorname{tr}U_p\rangle_N-\langle\tfrac12\operatorname{tr}U_p\rangle_{qN})$
  (P; on file as identity (9) of row 1941 and as the form SIGN of the
  skeleton, CITED from review-by-Q), and review-by-P's cut interpolation,
  whose derivative is $s\sum_y\operatorname{Cov}_{s,t}(p_x,p_y)$ across the cut;
- row 2072's exit (11) (check 2076: HOLDS as a sufficient condition, rated R1);
- row 2080's terminal contraction (author only, unchecked, CHECKED that the
  row says it): if $d_q=\Phi_q/q^4\le1/1600$ then $d_q(2D)\le1200d_q^2\le\tfrac34d_q$.
  Its open estimate is the band estimate.

### 4.5 Requirements on any candidate

The skeleton's admissibility checklist (section 3.9, checklist K1-K10) stays
the base. A candidate states in writing how it meets each item before a proof
row runs. The committee adds or sharpens these items:

| # | Requirement | Source |
|---|---|---|
| A1 | Say which half it controls, flux or neutral, before it is called a seed. | R (flux-half test); checks 2076, 2091 |
| A2 | Say where it uses $d=4$ and the bracket: zero gain for 4D U(1), no logarithm in 5D. | R, Q; checklist K7 |
| A3 | Fail at finite temperature: use the size of all four directions. | R |
| A4 | Annealed and dressed: no supremum over pins, no gain from undressed link moves. | checklist K1; R (dressing test); rows 1011, 1016, 1380 |
| A5 | State the gain or loss as a fraction of the one-loop rate, with the threshold of the carry it feeds (section 5.2). | checklist K8; Theorem T |
| A6 | Transcribed to 2D, give the O(3) gap and fail for O(2). | R; adopted by review-by-Q |
| A7 | Not equivalent to the seed or to an open input. | rule 13 (d); checklist K10; check 2091 |
| A8 | Centre: centre-free on the route meant for every group. A centre-dependent step is allowed for SU(2) only when it is labelled and its centre-free replacement is named as open. | checklist K4; review-by-P; disagreement 9.2 |
| A9 | An exit or neutral statement fails for the spectator product, for the proved coexistence twins, and for 3D U(1) at scales between $\beta$ and $e^{c\beta}$. | P, Q, review-by-Q; section 7 |
| A10 | Fail for an asymptotically free theory with an infrared fixed point. | checklist K5; review-by-Q |

## 5. Routes

### 5.1 Target

- SU(2) first (all three members; review-by-Q, section 5.4). Every lane
  states its result so that it makes sense for every compact simple group
  (requirement A8).
- The narrow or wide reading of "exists" is the owner's decision O0 (section
  9.1). Until the owner decides, the plan carries the wide target at small
  cost (lane W). Reason: the obligation is real (P's spectator example;
  skeleton C16), and the first step is cheap (review-by-Q: "take the position
  of Answer P at low cost"; review-by-R: "Run P's `Stage3b` extension as a
  small parallel task").
- Uniqueness of the limit is not a requirement in this plan (review-by-P;
  skeleton E4). R disagrees (section 9.1).

### 5.2 The form of the band input

- **Primary: the lossy form.** Reasons. It has slack: any size loss below
  $3/2$ fits. It concerns one lattice system at weak bare coupling
  (review-by-Q). The skeleton's decision D7 puts it first, and R and Q chose
  it blind. The agreement is weaker than it looks. The rank rests on two
  inputs that nobody checked: the 2D reading rows 1007, 1009 and 1010, and
  the Gaussian screens of rows 2060 and 2064 (review-by-Q, R-S1 and section
  7). Items T1 and E0 test them first.
- **Fallback: the exact-carry form**, any rate, with the class constraints of
  section 3.3 and the normalization rule of review-by-P.
- **The direct crossing stays as a frame, not a lane.** Its weak leg has
  checked trouble (checks 2057, 1939). P dissents and keeps it first (section
  9.2). The plan keeps P's object: the defect $\Phi_q$ is a candidate
  monotone inside the lossy form and the object of the neutral lane.

Each brief states the threshold of the carry it feeds (review-by-R: "State
the rate threshold per carry"):

| Carry | What the band statement must give | Status |
|---|---|---|
| Ultraviolet rate with $L^{-2}$ contraction (H-M2b; Theorem T) | net gain above $2/3$ of the one-loop rate ($\lambda<3/2$) | Theorem T, check 1335: HOLDS AFTER CORRECTION; Theorem 5.2, check 2082: HOLDS WITH CORRECTION |
| Ultraviolet rate with $L^{-4}$ contraction | net gain above $1/2$ | skeleton section 3.8 (CHECKED) |
| Row 2079's input (10) in place of the rate | threshold not known | author only; check 2082: (10) "can replace H-M2b" |
| Exact carry (row 1751) | any rate, uniform over a class closed under exact-marginal blocking | transport HOLDS (check 1752); the class problem is open |

Additive losses (settled in review, section 9.3). Per doubling, the net gain
must stay above $(2/3)g_1\log2\approx0.172$. From the full slope
$g_1\log2\approx0.258$ an additive loss below about $0.086$ per doubling with a
uniform margin fits (review-by-P). A loss of order one per long step of ratio
$L$ fits when $\log L$ is large; Q's long step pays a constant against
$\gamma g_1\log\beta$ (review-by-R, Q-W2). Q's rule "Additive losses of order
one per doubling are fatal on the weak ladder" is right per doubling and too
strict per long step.

### 5.3 The lanes

**Lane T: the 2D template. It gates the engine's budget.**

- T1. A provider that wrote none of rows 1007, 1009 and 1010 checks them line
  by line against the primary 2D texts: the long step (the Hessian identity
  (3.16), the Gaussian augmentation (3.19), the variance identity (3.21), the
  variance bound); the O(3) carry (Section 8, condition (8.3)); the
  even-sector inequality of the O(4) paper. Then one page: the 2D engine as
  one theorem, parts S1 to S5 giving the seed (Q, R3.3).
- T2. The averaged 2D O(4) long step: expectations under the Gibbs measure in
  place of a supremum over pins, with the 2D O(2) model as the control that
  must fail. It first answers review-by-P's two questions: is $C_c$ positive
  at the sampled boundary, and what is the law of the new cut after sewing?
  It also says what the 2D analogue of row 2067's identity (4) does to an
  averaged gain.
- Optional reading: the loop-soup proof of Ding, Huang and Yang as a second,
  non-stiffness mechanism (Q, R3.4), with review-by-P's note on the scope of
  their Theorem 1.1.

**Lane E: the engine, for the flux half.**

- E0. The state of the line, three short items. (a) The lead labels the end
  of the one-wall line (rows 2078, 2083, 2090) with its kill kind. No kill kind
  is on file for it (CHECKED: line 74 lists kinds for rows 2092-2114 only;
  row 2090 says "RULE 13 (c): the one-wall stiffness line (rows 2078, 2083,
  2090) ends without a band lemma"). My reading (ARGUED): K4 with a K3 last
  failure. Row 2090 failed one proof style at $\beta=2$, and "the named
  inequality on n >= 4 is neither proved nor refuted". Check 2091's
  counterexample refutes the isotropic doubling gain on the one-site torus
  only. So the line is eligible for one repair round by a different model
  under rule 13 (g). (b) Cross-provider checks of the Gaussian screens of
  rows 2060 and 2064 (each "Not checked by a second provider"; review-by-Q).
  (c) One reading row: how the long step LS, on $H_{1w}$ with frames, escapes
  check 1831's verdict on STEP-1-U. If it does not, brief LS as a method test
  only (review-by-R, Q-W2).
- E1. The finite-slab response kernel, exact at Gaussian order (Q, step 4;
  review-by-P). One joint quadratic form over the discrete momenta of a
  finite slab, with the wall conditions, zero modes, both heights and the
  spatial aspect stated. Keep the orbital-spin cross term. Truncate the
  response to a range comparable to the thickness and report the net
  fraction against $2/3$. A Monte Carlo fit of the response field (Q, step 3)
  runs after the kernel, as a GUIDE that states the direction it bounds (rule
  12 (h)).
- E2 (wave 2; gated on E0, E1 and T2). The repair round: LS-orb, then
  LS-spin, then LS at weak coupling, $d\le\beta^\gamma$, with the U(1) and 5D
  falsifiers first.
- E3 (wave 2; gated on T2). Closure (CL) as a named open problem. Crux brief:
  the target and the requirements of section 4.5, no opening.

**Lane N: the neutral half, at the same rank as lane E.**

- N1. The first signed neutral estimate, by review-by-P's cut
  interpolation of the identity
  $\Phi_q=6(qN)^4\int_0^\beta(\langle p_x\rangle_{N,s}-\langle p_x\rangle_{qN,s})\,ds$.
  Deliverable: a bound on one signed cut contribution under enlargement, with
  constants uniform over a stated coupling range, then the same on two nested
  collars. For the cubic theorem directly: $q\ge256$, even $n_0$, target
  $(q-1)/81$ along the witnesses; a calculation at $q=2$ needs its own
  composition (review-by-P). With it, a cross-provider check of row 2080's
  item (1).
- N2. A screen of positivity and correlation tools under the record's twin
  rule (section 7.1). For each tool: the complete implication it would serve,
  and the proved twin that rejects that implication, if any. Start with the
  centre embedding and the frustrated cube. Reflection positivity stays in
  use: the team's own chain uses it (review-by-Q, R-W3).
- N3 (wave 2). Row 2072's exit (11) as a target (check 2076: sufficient,
  rated R1), with the spectator product, the coexistence twins and 3D U(1) as
  falsifiers.

**Lane W: the wide target. Small and standing.**

- W1. Lean: extend the word families of `Stage3b.lean` to the
  orientation-weighted plaquette field for $T_{11}-T_{22}$, its time
  reflection and its mixed products with the scalar (P; review-by-P,
  decision 3). The field includes the electric plaquettes:
  $T_{11}-T_{22}=F_{10}^2+F_{13}^2-F_{20}^2-F_{23}^2$ (my hand check;
  review-by-Q's caution is met).
- W2. One reading row: the limit order of the two existence constructions,
  and what would license a transfer between them (equal limiting moments in
  consistent units, or uniform estimates).

**Lane I: the interface. On demand only.**

- A Lean statement of a band hypothesis is written when a brief needs it. A
  Lean form of the checked bridge (Theorem 5.2 with check 2082's corrections)
  is cheap formalization, not a research step (review-by-Q, R-T5). Do not
  re-prove the exponent arithmetic in Lean (review-by-P).
- A cubic extraction theorem (a cubic form of the Offset theorem) is written
  when a lane produces a cubic bound off the fixed witness sequence
  (review-by-R, P-W4).

**Lane 3D: small, after T2.** 3D SU(2) tests frame transport beyond the
range of temporal gauge, closure, and the exit at the scale of the gap:
SU(2) must gap at a scale of order $\beta$, 3D U(1) only at $e^{c\beta}$
(review-by-R, section 5). Every 3D lemma lets the dimension enter only through
the gain per step (Q).

**Free slot.** Each new top model gets the crux card, the target and the
requirements of section 4.5, and no opening. This is the owner's standing
rule for crux briefs (row 1143: "Don't give this instruction just tell it to
solve it ... Let it pick how", CHECKED line 1231).

### 5.4 Proposed work the plan does not run now

- P's first calculation, the $D_{ef}$ pilot, as a lane. Reviews by Q and R
  predict its outcome from check 2197 (miss by more than a thousand orders of
  magnitude; ARGUED). P's own review: "I would bring back my Phase B two-link
  test when someone proposes a particular blocked action for the
  strong-coupling expansion." Keep it on file as a necessary test.
- P's ultraviolet start: the quiet merger and (WRAP-H). Rows 1586 and 1596
  stop the ultraviolet slot "until (A2) or a band engine with a stated loss
  exponent has a method" (CHECKED line 1674). The wrap leaf waits until the
  direct crossing is chosen (review-by-Q; review-by-R). P dissents.
- R's step 1 (the composition on paper) and step 2 (the budget): both on file
  (Theorem T, check 1335; Theorem 5.2, check 2082; review-by-Q, R-W2).
- An effective Balaban floor (Q ranks it lower): it shortens the weak ladder
  and leaves the crossover and the exit untouched.

### 5.5 How to run it

- Count in rounds, not weeks. Record rows of these kinds ran for minutes
  (review-by-Q, R-W6).
- Proposal (Q; the owner decides the wording, section 9.1 (e)): rule 13 (c)
  judges a multi-rung line by its ladder. Is the next rung stated? Is it false
  for the twins? Did the last attempt kill the rung, or only one method?
- The two machines get different questions, and a load-bearing step gets two
  derivations, for example character sums against quaternion integration on
  one kernel and one normalization (P; review-by-P, decision 1). P: "Agreement
  between providers using the same derivation adds no independent evidence."
- One cross-provider check per load-bearing lemma, by a different method
  where possible (R).
- One yardstick line per lane, in a unit the chain consumes (section 9.1).
  For lane E, Q's $d^*(\beta)$: the largest thickness up to which
  $H_{1w}(d)\le\beta-\kappa\log d+C$ with $\kappa>\tfrac23g_1$ is proved;
  today $d^*=1$. For lane N: the largest side ratio with a proved signed cut
  bound. For lane T: the 2D items checked.
- A literature row on every new path before derivations (R).

### 5.6 Shares for wave 1 (ARGUED)

T 25 percent, E 25, N 25, W and I 10, free slot 10, and 5 held for 3D after
T2. The members' own figures differ (section 9.1). The plan follows the two
reviews that changed the first answers: review-by-R gates the engine on T2,
review-by-Q and review-by-P put the neutral half at equal rank.

### 5.7 Synthesizer additions (ARGUED, checked by no one)

1. The KP class of row 2194 is a terminal lemma, not an entry class. By check
   2197 a blocked measure enters it only after the crossover. So it can serve
   at most as the last step of the direct crossing or of the exact carry.
2. A plan to descend from weak coupling and meet a strong-coupling class in
   the middle is the exact-carry form with that class. Its ENTRY leg contains
   the crossover (check 2197). It is not a shortcut.
3. The engine lane must engage row 2067's identity (4) before it defines an
   averaged class (section 4.4).
4. One yardstick line per lane, so that a lane that moves nothing shows it in
   one line.

## 6. First concrete steps

### 6.1 Wave 1: eight items, all startable now

| # | Item | Deliverable | What it moves | Go / no-go |
|---|---|---|---|---|
| 1 | T1: cross-provider check of the 2D readings (rows 1007, 1009, 1010) | verdict per item, with the line; the 2D engine as one theorem on one page | the rank of the lossy form; the template of lane E | Go: the long step and the carry hold. No-go: an unrepairable error in either; then the committee re-ranks the forms. |
| 2 | T2: the averaged 2D O(4) long step, with the O(2) control | a proof, or the first failing step; answers to review-by-P's two questions first | whether an averaged class can close (CL) | Go: an averaged step that holds for O(4) and fails for O(2). No-go: a structural failure; then the averaged class is the wrong object and lane E changes its class (Q). |
| 3 | E0: the state of the one-wall line | the kill kind (lead); cross-provider checks of rows 2060 and 2064; one reading row on LS against check 1831 | whether the repair round runs, and on which statement | Go: screens hold and LS escapes the verdict. Otherwise LS runs as a method test only. |
| 4 | E1: the finite-slab response kernel | an explicit kernel, its truncation constants, the net fraction at Gaussian order | whether a finite-range covariant response can keep more than $2/3$ on a finite slab | No-go: no truncation of range comparable to the thickness meets $2/3$ at Gaussian order (Q's sign). |
| 5 | N1: the first signed neutral estimate; check of row 2080 (1) | one signed cut bound under enlargement, constants uniform over a stated range | the first handle on the neutral half | Kill: the bound needs a supremum over pins, or it also holds for the spectator product or a proved coexistence twin. |
| 6 | N2: the positivity screen | a table: tool, complete implication, proved twin that rejects it | which tools the neutral lane may use | It ends when the table is done. |
| 7 | W1 and W2: the stress field in Lean; the limit-order reading | Lean words for $T_{11}-T_{22}$ with mixed products; one reading note | the first obligation of the wide reading | Stop W1 if the field has zero limiting reflected norm or fails the reflection rule. |
| 8 | The owner's decisions of section 9.1 | decisions in writing | O0, the 12-05 targets, rule 13 (c), the yardsticks | none |

Items 1, 3, 6 and 7 are checks, readings, a screen and Lean work. Items 2, 4
and 5 are research calculations. Item 8 is for the owner.

### 6.2 Wave 2: gated

- After items 3 and 4, and T2: the repair round on the one-wall line (E2),
  first rung LS-orb, with the U(1) and 5D falsifiers first.
- After T2: CL as a named crux brief (E3); the 3D lane.
- After N1: the second neutral round, on two nested collars; then row 2072's
  exit (11) (N3).
- On demand: lane I.

### 6.3 Decision points

- After items 1 and 2. If the 2D long step or the carry fails the check, or
  the averaged step fails for a structural reason, the committee meets on the
  form of the band input. Q: after LS, "two serious attempts by different
  providers produce no class for which the second step can even be stated.
  Then closure is the wall, and the committee should meet again on that one
  question."
- After the first round of E and N: continue a lane only with a proved first
  lemma, or a stated next rung that is false for the twins (section 5.5).
- After a repair of a killed port reopens it: fund it first; it is the
  cheapest path (R).

## 7. How we would know early that a route is wrong

### 7.1 One twin rule

The record has one rule, and the plan keeps it (CHECKED):

- Row 712 (line 796): "a tool is refuted only by a model in its class where
  its hypothesis holds and the seed fails".
- Check 1950 (line 2032): "A counterexample to a list of hypotheses forces
  some premise of a working argument to fail on that model, but not which
  premise or how".
- Skeleton section 3.9: "a proved counterexample rejects exactly the
  implication it violates; a measurement only suggests a comparison".

R's wording, "A lemma that holds verbatim for a twin is dead.", is rejected.
Counterexample (review-by-Q, R-W3): the sign-cluster embedding and the Ising
crossing identity hold verbatim for 2D O(2), which has no gap at low
temperature, and both are lemmas of the O(3) proof. The object of a twin test
is a complete implication, from all its hypotheses to its conclusion. A
recalled or measured twin is a guide.

### 7.2 Twins

| Twin | Kind | What it rejects |
|---|---|---|
| 4D compact U(1), massless branch (Guth; Fröhlich-Spencer; RECALLED by the members) | proved | any complete implication whose hypotheses hold for U(1) and that concludes a gap; requirement A2 |
| The spectator product (P) | proved, elementary | any gap claim read from one field or one observable family |
| Coexistence twins: row 712 Proposition V (check 716, same provider); row 1948 (check 1952: a correct variant of TWIN); row 1953 (b) (check 1958) | proved | neutral and exit statements whose hypotheses hold at a coexistence point |
| 2D O(2) at low temperature | proved (RECALLED) | the 2D transcription of a mechanism (requirement A6) |
| 3D U(1) (Göpfert-Mack; RECALLED): gapped, with a mass exponentially small in $\beta$ | proved | an exit that gaps at a scale of order $\beta$ for U(1) too |
| Controls of P: the blocking kernel $k\equiv1$; a coarse field replaced by Haar noise | exact | interaction tests that pass the trivial kernel; mixing tests that a massless fine theory also passes |
| 5D SU(2) at weak coupling | guide (belief-grade) | suggests a comparison |
| Finite temperature (deconfined) | guide | suggests a comparison |
| The mixed-action first-order line ("RECALLED, Bhanot and Creutz; not read", `FINISH.md` line 792) | guide | suggests a comparison; R's argument about it "needs a check" (R) |
| An asymptotically free theory with an infrared fixed point (checklist K5) | guide | an engine that reads only the sign of the one-loop coefficient |
| $\theta=\pi$ (checklist K6) | guide | an argument that does not use positivity of the measure |

### 7.3 Tests for every lane

- **Carry test** (R): a lattice statement is on the Clay path only if its loss
  is below the threshold of its carry (section 5.2), or it is uniform over a
  class that contains the blocked measures. Check this before any proof.
- **Flux-half test** (R): say which half the statement controls.
- **Equivalence test** (rule 13 (d)): a new input equivalent to the seed is
  not progress. Check 2091 is the example.
- **2D test** (R): transcribed to 2D, reproduce O(3) and fail O(2).
- **Dimension and centre test** (R): name where $d=4$ enters; name any use of
  the centre (requirement A8).
- **Cancellation test** (P): cancel local free energies before estimating
  errors. "A per-site error independent of $b$ costs order $b^4$." A fitted
  extensive free energy loses the quantity of interest.
- **Scope of a kill** (P): "A certified miss rejects this class at the tested
  kernel, scale and cutoff." Write the exact scope into the kill.
- **Monte Carlo as a kill only** (R; rule 12 (h)): a failure with margin kills
  a named inequality; a pass proves nothing; a GUIDE states the direction it
  bounds.

### 7.4 Kill signals per lane

- **T:** an error in the 2D long step that nobody can repair; or a
  structural failure of the averaged step.
- **E:** no truncation meets $2/3$ at Gaussian order on a finite slab; on the
  largest tori the excess does not fall as the range grows (GUIDE); a proof of
  LS-orb needs a bound uniform over pins or backgrounds; a step gives a
  positive gain for U(1) or a logarithm in 5D; an additive loss above the
  margin of section 5.2; after LS, two attempts by different providers give
  no class for which the second step can be stated (Q).
- **N:** a signed cut bound that needs a supremum over pins; or holds for the
  spectator product or a proved coexistence twin; or has constants that grow
  faster than the factor $6(qN)^4$ allows.
- **W:** zero limiting reflected norm, or a failed reflection rule, for the
  stress field.
- **3D:** LS-orb fails beyond $d\sim\sqrt\beta$ for a structural reason. Then
  the frame problem does not depend on sharp constants, and lane E fails with
  it (Q).
- **I:** a row that discharges no named hypothesis of the bridge is not on
  the path (R).

## 8. What a team like ours should not spend effort on

Each item names its evidence and its exact scope. "All three" means P, Q and
R each list it.

| # | Stop | Evidence | Scope |
|---|---|---|---|
| 1 | Increments of the bare-coupling strong endpoint | all three; yardstick: "not further bare-beta increments" (line 72) | the recorded endpoint stays |
| 2 | The effective-action KP class of row 2194 as a landing pad | Q, R, review-by-R; check 2197: entry "contains the whole weak-to-strong crossover"; P would test entry first and defers that test (section 5.4) | it may serve as a terminal lemma (section 5.7) |
| 3 | The explicit weak endpoint as a goal in itself; a lower $y_F$ inside the release's step form | R, Q; rows 2189-2193 moved no endpoint; check 1752; rows 1842, 1847, 2124 (CITED from Q) | weak-side work only where a carry or ENTRY needs it |
| 4 | Statements uniform over pins, tilts, coupling fields or backgrounds | Q, R; Proposition B', Theorem BH, row 2078 Theorem 2.2 | annealed statements are not affected |
| 5 | Gains from undressed link moves | R; Lemma H', Theorem C1 (rows 1380, 1381, CITED) | dressed moves stay open |
| 6 | Fixed-radius loop-positivity certificates for the seed | R; Theorem O, rows 760 and 762 (CITED) | |
| 7 | Twist ratios, flux free energies or step-scaling couplings as seeds by themselves | R; row 720 | they stay as flux-half inputs |
| 8 | Bridges, wrappers and reformulation rows | rule 13 (d); row 1378: 29 results equivalent to earlier work | Q's wider item narrowed: the broad no-go for exact reformulations "not proved" (row 1016); only the tested families failed |
| 9 | Sums of individual polymer-map moduli in the band at $\beta\ge7/10$ | check 2162: "K1 CONFIRMED for individual CPS map moduli" | R's item 8 narrowed: "grouped sums are not refuted" |
| 10 | Lean receipts of arithmetic off the critical path; re-proving exponent arithmetic; more replays of the scalar implication | all three; review-by-P; row 2090's replay ran 31 minutes and nothing depended on it | Lean on load-bearing finite steps and on lanes W and I stays |
| 11 | Short unchecked crux probes | R; row 1378: 108 of 150 attack rows unchecked | |
| 12 | A second derivation of the ultraviolet layer; a full Balaban rebuild | Q, R; others hold existence in Lean | read the release only for the inputs of a carry |
| 13 | First lemmas at the lattice scale at order-one coupling; mechanism tests on one-site tori | Q; row 2090 | one-site boxes stay useful as exact falsifiers: one caught an omitted commutator (review-by-P) |
| 14 | Gap proofs for the bare Wilson action at one fixed coupling in the band | Q; row 2033 (author only, CITED) | a family statement uniform in the coupling, with a 2D-style carry, can have a consumer (review-by-R) |
| 15 | Ultraviolet wrapping work (the quiet merger, (WRAP-H)) before a crossover estimate needs it | review-by-Q, review-by-R; rows 1586 and 1596 | P dissents (section 9.2) |
| 16 | Large N, supersymmetry, holography, heuristic functional methods, hierarchical models, as proof routes | R, Q | |
| 17 | Pointwise Bakry-Émery curvature | Q; rows 812 and 815 (CITED) | the integrated criterion on invariant functions is open (review-by-P) |
| 18 | Local-update and pointwise worst-case methods | Q: their ceilings sit near bare $\beta=1$ (CITED) | |
| 19 | Numerical glueball fits; a gap at fixed lattice spacing; the area law as a gap; compactified or Higgs-deformed theories without a proved uniform limit back to pure SU(2); the fixed-Planck-spacing proposal | P | the area law concerns external charges |
| 20 | Further strategy consults after this committee | Q; row 2089: all five consult answers said "scale down and publish" | |

## 9. Disagreements left open

Members' words are quoted exactly (CHECKED against the six input files by
exact string search). "Review-by-X" is member X writing about the other two.

### 9.1 For the owner or the committee to decide

**(a) Decision O0: the narrow or the wide reading of "exists".**

- P: "Even a perfect mass bound for all products of the scalar field can miss
  another field."
- Q: "The committee should decide once whether that meets the Jaffe-Witten
  wording, or whether a family of local gauge-invariant fields is needed.
  This does not change the crux."
- R: "What remains for Clay beyond the gap: uniqueness of the limit, the full
  local observable algebra in one limit, all G. These are real but are not
  the crux."
- Review-by-R: "Both are right, about different layers."
- Plan default until the owner decides: lane W at small cost.

**(b) Is uniqueness of the limit a requirement?**

- R (quoted in (a)) lists it.
- Review-by-P: "Section 4 asks for existence. One appropriately identified
  subsequential theory suffices."
- The skeleton (E4): "not needed for the boxed sentence".
- Plan default: not a requirement. The owner decides with O0.

**(c) The 12-05 strong-side target.** The yardstick says: "Strong-side target
from 2026-12-05 (owner): KP for effective actions (row 2194), not further
bare-beta increments" (line 72). The three blind answers and check 2197 judge
the class not to be an entry class as it stands (review-by-Q, section 5.4,
item 3). Plan default: the class is a terminal lemma (section 5.7); no lane
works toward it. The owner decides.

**(d) The 12-05 weak-side lanes.** The owner asked for them (row 2189: "we
better be making massive progress on the other side too ... spin that up in
parallel as much as we can"). Rows 2189-2193 moved no endpoint. R: "No
stand-alone weak endpoint lane." Q: "I would stop spending rows to move
them." Plan default: weak-side work only where a carry or ENTRY needs it
(stop item 3). The owner decides.

**(e) How rule 13 (c) judges a multi-rung line.** The rule: "two rounds of a
line without a proved lemma at a named coupling in the band end that line"
(line 70).

- Q: "An engine with five parts cannot show a band lemma in two rounds." "I
  would judge a line by its ladder." On rule 13 (a): "Name a stiffness level
  on the trajectory, or a scale ratio, instead."
- R: "Two rounds without one end the sub-lane (rule 13 (c)), with one repair
  (rule 13 (g))." And: "Fund the sub-lane that first proves an exact lemma at
  a named coupling above 0.816."
- Proposed wording (ARGUED): "a proved lemma at a named coupling, or at a
  named stiffness level on the calibrated trajectory, or at a named scale
  ratio". The owner decides the wording.

**(f) The yardstick.** Rule 13 (f): status is reported only by the yardstick
line. Q proposes $d^*(\beta)$, a unit the chain consumes ("Today $d^* = 1$").
R ties funding to a bare coupling above 0.816 (quoted in (e)). Plan default:
keep the recorded endpoints, and add one line per lane (section 5.5). The
owner decides.

**(g) Shares.**

- Q: "Ranking and share of effort: R1 about 55 percent, R2 about 20, R3 about
  15, R4 and one free slot about 10."
- Review-by-R: "Putting 55 percent of the effort on R1, whose critical step is
  undefined, is heavy. R3.2 (the averaged 2D long step) should gate the R1
  budget."
- Review-by-P: "I would fund Q's finite-slab response calculation and R's
  neutral-sector volume comparison in parallel."
- R: "The odds are GUESSED; I give an order, not numbers."
- Plan default: section 5.6 (ARGUED). The committee decides.

### 9.2 Open, with the test that settles each

**(a) The primary form of the band input.**

- Review-by-Q: "My view after this review is unchanged: the lossy form,
  because it has slack ($3/2$) and concerns one lattice system."
- R: "I would aim at B-approx and keep B-exact as the fallback." (B-approx is
  the lossy form here.)
- P: "I would keep the team’s finite-volume test and change what we try to
  bound." "I prefer the cubic test first because both integrals have ordinary
  periodic boundary conditions."
- Test: T1. If the 2D long step or the carry fails the check, the rank of the
  lossy form falls. E1 and N1 add evidence either way.

**(b) Where the first analytic effort goes.**

- P: "Run one analytic effort on the period-dependent free energy. Start with
  the quiet merger above."
- Review-by-Q: "My view: the engine and the neutral half in parallel, because
  each one alone can end the route. The wrap leaf waits until the cutoff-free
  crossing is chosen."
- Review-by-R: on ultraviolet work now, "Q. Rows 1586/1596: no ultraviolet
  lane until the band side needs it."
- Test: a crossover estimate that needs the wrap leaf. None exists now.

**(c) Can an averaged class close?**

- Q: "The 2D long step looks as if it survives averaging" (labelled GUESSED).
- Review-by-P: positivity of $C_c$ at the sampled boundary, and the reweighted
  cut law (section 4.4).
- Review-by-R (Q-W3): the averaging inequality does not show that an averaged
  hypothesis reproduces itself.
- My addition: row 2067's identity (4) (section 4.4).
- Test: T2.

**(d) Is the long step LS new, and is it on the path?**

- Q: "It would be the first theorem on file that uses dimension four and the
  bracket together."
- Review-by-R: "The use of $d=4$ and of the bracket is not new in itself."
  STEP-1 and check 1831 are the precedent.
- Test: E0's reading row.

**(e) Centre use inside the SU(2) engine.**

- Q: "Hold "no centre" (K4) as a requirement on R1."
- R: "A centre-based mechanism yields an SU(N) theorem only."
- Review-by-P: "I would also allow centre-dependent intermediate results for
  SU(2)." It adds that Sp(n) has a central $-I$.
- Plan default: requirement A8. Test: does the centre-dependent step have a
  named centre-free replacement?

**(f) A Lean conditional now.**

- R: "One Lean theorem whose only open hypotheses are the lattice theorem and
  the carry makes a proxy visible at once".
- Review-by-P: "Re-proving the exponent arithmetic in Lean would spend time on
  the part already understood."
- Review-by-Q: a cheap formalization of the checked bridge, "not a research
  step" (R-T5).
- Plan default: lane I on demand. Test: does a brief need the Lean statement?

**(g) A class of couplings, or the homogeneous family.** R states its lattice
theorem "For the SU(2) Wilson class (every plaquette coupling in [0, b])".
Review-by-Q (R-W4): the chain reads the homogeneous family only; "State the
homogeneous form as the target." Test: an engine that needs the class; then
the class meets checklist K2.

**(h) 3D: when and how much.**

- Q (Phase B): R2 at about 20 percent.
- Review-by-Q: "After R-S5 I would give it a small share, and only after the
  4D weak-coupling step exists."
- Review-by-R: "A small lane after R3.2. The 3D U(1) exit twin makes it
  discriminating."
- R: "Use it only to debug the dressing machinery. Small presence."
- Plan default: small, after T2. Test: T2's result.

**(i) Can an expansion between cells produce disorder at the crossover?**

- P: "Whether these connected amplitudes decrease fast enough in the
  interacting Wilson measure is the central conjecture." "Avoiding the
  absolute-value loss at one junction is a first test of it."
- Review-by-Q (P-W2): "An expansion can pass such a bound on. It cannot create
  it."
- Review-by-R: "Q's is a bet with a template and a 2D precedent. P's is a
  measurement plan. Neither has the closing idea."
- Test: a signed one-junction inequality, written out. No member wrote one.
  It is open to the free slot.

**(j) The scope of Bakry-Émery.** Q: "CITED: closed. The curvature is $1 -
8\beta_W$, negative above $1/8$". Review-by-P: the example rules out a
pointwise bound only; "The integrated criterion on invariant functions
remains open". Plan default: not funded. Test: a lane that proposes the
integrated criterion runs a reading row first.

### 9.3 Settled in review

These items were in dispute between the answers. The reviews settled them,
and I checked the record where it decides. Section 10 lists the resulting
corrections.

1. The twin rule: the record's form, not R's (section 7.1).
2. The composition of a band statement, a carry and the consumer is on file
   (Theorem T, check 1335; Theorem 5.2, check 2082). R's "The composition is
   not written anywhere." is wrong.
3. The check statuses of rows 1011, 1013, 1953, 1959, 2160 and of the $3/2$
   threshold (section 11).
4. The additive-loss margin (section 5.2). Review-by-P: "Conversely, Q's rule
   against *any* additive loss per doubling is too strict."
5. The purity input is more than a correlation length within a constant
   factor (review-by-P; section 3.3).
6. The exact carry needs unnormalized families or equivalent normalization
   data (review-by-P).
7. The $D_{ef}$ pilot is a one-off test, not a lane (section 5.4).
8. The neutral half has its own lane at equal rank (review-by-Q, R-T1;
   review-by-P).
9. 3D discriminates by scale: SU(2) must gap at a scale of order $\beta$,
   3D U(1) only at $e^{c\beta}$ (review-by-R, section 5, adopting Q's twin).
10. The centre: Sp(n) has one, so "SU(N) only" is too narrow (review-by-P).
11. $T_{11}-T_{22}$ from oriented plaquettes includes the electric
    plaquettes, as review-by-Q's caution asks (my hand check).
12. R overstates what the two 2D proofs share: Ding-Huang-Yang's Theorem 1.1
    has a narrower scope (review-by-P; I did not read the paper).
13. "Nothing on file uses dimension four" is wrong as stated (review-by-R,
    Q-W1; section 4.3).

## 10. Corrections adopted

Who found each correction is named. "Own" means the member corrected its own
answer in its review. Items marked CHECKED I confirmed in the record (section
11); the rest are relayed.

**To answer P.**

1. The first calculation cannot change a decision now: check 2197 already
   sizes the entry problem (review-by-Q, P-W4; review-by-R, P-W1; ARGUED).
   P's review accepts a deferral until a blocked action is proposed.
2. Cubic first has two costs (review-by-R, P-W4, CHECKED in Lean). The cubic
   consumer fixes its witnesses first, so a cubic bound on an infinite but not
   cofinite set of cutoffs needs an extraction theorem. With P's sides
   $n_0=2L^m$, $q=L^i$ and $L$ odd, $\ell=4L^{i+m}$ is not divisible by 1024,
   so the purity Offset theorem does not apply as it stands.
3. The ultraviolet start is parked by rows 1586 and 1596 (review-by-Q, P-W5;
   review-by-R, P-W3; CHECKED).
4. No kill rule and no loss accounting (review-by-Q, P-W6).
5. "Committee's 25 November statement" is not in the record (review-by-Q,
   P20). The external claims about the Gross committee and the KITP statement
   are unchecked by anyone in the committee (review-by-R, P-W5) and by me.

**To answer Q.**

1. The summary sentence "for us the whole problem is one statement about the
   Wilson measure" holds for the narrow reading only (own, item 1).
2. Lemma CEN and Corollary CEN2 fail in the cross-provider check; the standing
   statements are CEN+ (row 1016) and Theorem LS (row 1947, check 1950) (own,
   item 2; CEN status CHECKED).
3. The $2/3$ threshold is on file with a cross-provider check (Theorem T,
   check 1335) (own, item 3; CHECKED).
4. The skeleton and rows 2060, 2064 and 2067 hold the first results of the
   engine route (own, item 4).
5. The exit twins add the proved coexistence twins and the infrared-fixed-point
   twin (own, item 5).
6. 3D gets a small share, later (own, item 6).
7. The reformulation stop item is narrowed to the tested families (own, item
   7; CHECKED in row 1016).
8. Two more carries are on file: the exact carry (row 1751) and row 2079's
   input (10) (own, item 8; review-by-R, Q-W4).
9. Expansions: the narrower claim of section 4.2 (review-by-R, Q-W5).
10. "Nothing on file uses dimension four": wrong as stated (review-by-R,
    Q-W1; CHECKED rows 1826, 1827, 1831, 1386).
11. Slips: the 3D citation is row 992, not row 1078; the one-wall line took
    about 15 hours, not two days (review-by-R, Q-W6).
12. Additive losses per doubling: a loss below about $0.086$ with margin fits
    (review-by-P).
13. Purity bounds multiplicities too, and the calibration fixes $L^K$ only up
    to $e^{o(K)}$ (review-by-P).
14. Bakry-Émery: only the pointwise bound is closed (review-by-P).
15. The finite-slab cancellation needs a signed estimate: the discrete
    momentum sum and the orbital-spin cross term (review-by-P).

**To answer R.**

1. Six results reported as unchecked or same-provider have cross-provider
   checks: CEN (fails), TWIST (holds), rows 1953 and 1959 (hold with
   correction), row 2160 (confirmed for individual moduli only), Theorem T
   (holds after correction) (review-by-Q, R-W1; CHECKED).
2. The composition is on file (review-by-Q, R-W2; CHECKED).
3. The twin rule (review-by-Q, R-W3; CHECKED rows 712, 1950).
4. State the lattice theorem for the homogeneous family (review-by-Q, R-W4).
5. The budget is tight: an engine with the 2D O(3) loss fails the 4D budget;
   the Gaussian screens of rows 2060 and 2064 are the present state
   (review-by-Q, R-W5; CHECKED rows 2060, 2064).
6. Most first steps are on file; time is counted in rounds (review-by-Q,
   R-W6).
7. A lane for the wide field content (review-by-Q, R-W7).
8. The mechanism sub-lanes start from the dressed-move rows of 12-01 and
   12-02, and the centre embedding meets frustrated cubes (review-by-Q, R-W8;
   review-by-P; cube trace signs CHECKED by computation).
9. One set of names (review-by-Q, R-W9; section 1).
10. The exact carry needs unnormalized families (review-by-P).
11. The mixing theorem needs a stated observable and boundary condition; the
    2D proofs share less than R says (review-by-P).
12. A centre-based step does not limit a theorem to SU(N) (review-by-P).
13. Stop item 8 is narrowed to individual moduli (review-by-Q, R-W1; CHECKED
    row 2162).
14. R's own review: 3D becomes a small lane that also tests the exit; P's
    stress component enters the interface lane; a limit-order question is
    added; the one-wall line goes first in the repair list; STEP-1 is a
    precedent (review-by-R, section 5).

**To the reviews.**

1. Review-by-R cites obstruction (20) as "row 2189's obstruction (20) (author
   only)". In `FINISH.md` the obstruction is row 1953's result (a), "r_y >=
   2^(-207) y for y >= 2^250 (20)" (line 2035), and check 1958 holds row 1953
   with correction (line 2040). The note `gap-wpar-astra62.md` serves both
   rows (CHECKED).

## 11. Record checks I ran

All in the working clone at `6f31175a5` (unchanged since 09:18 -0500 on
2026-12-05; CHECKED again before this section). Lines are lines of
`LANE/FINISH.md` unless a file is named.

| Source | Line | What it says (exact words where quoted) | Used in |
|---|---|---|---|
| Rules 12, 13 | 69, 70 | rule 12 (g), (h); rule 13 (a)-(g); kill kinds K1-K4 | 5.3, 9.1 |
| Yardstick | 72 | endpoints; "Strong-side target from 2026-12-05 (owner): KP for effective actions (row 2194), not further bare-beta increments"; "Lemmas proved inside the band: none strictly above 816009490/10^9" | 3.1, 4.1, 9.1 |
| Kill kinds | 74 | kinds for rows 2092-2114; none for rows 2078, 2083, 2090 | 5.3 |
| Mixed-action line | 792 | "RECALLED, Bhanot and Creutz; not read" | 1, 7.2 |
| Rows 697-699 | 781-783 | Theorems D and S; checks by Claude Opus 5.5 (698) and gpt-6-astra (699); Lean `wilson_theoremS` (`Assembly.lean` L42) | 3.1 |
| Row 712 | 796 | the twin rule; Proposition V | 7.1, 7.2 |
| Row 720 | 804 | step-scaling couplings and twist ratios hold "the flux half at most" | 4.3 |
| Rows 1007, 1010 | 1095, 1098 | readings, "checked by no one" | 4.3, 5.2 |
| Row 1009's note | `library/prior/gap-o4-pinned-cell-read-opus.md` L59 | "Restated, not checked." | 4.3 |
| Row 1011 | 1099 | cross-provider check: "CEN and CEN2 FAIL at 266 and 279–281"; B' keeps its finite-volume content | 4.3, 10 |
| Row 1013 | 1101 | cross-provider check: TWIST holds; C1/C2 exclusions "not established" | 4.3, 10 |
| Row 1016 | 1104 | BH HOLDS AFTER CORRECTION; CEN+ replaces CEN; broad reformulation no-go "not proved"; Schrödinger-functional bound at the trivial pin open | 4.3, 8 |
| Row 1143 | 1231 | owner: "Don't give this instruction just tell it to solve it ... Let it pick how" | 5.3 |
| Rows 1332, 1335 | 1420, 1423 | Theorem T; HOLDS AFTER CORRECTION | 3.1, 5.2 |
| Row 1378 | 1466 | 150 attack rows; 29 equivalent results; 108 attack rows unchecked | 8 |
| Row 1386 | 1474 | Proposition NEG, under a belief-grade premise about 5D | 4.3 |
| Row 1455 | 1543 | the lead's kernel replay of the release | 3.1 |
| Rows 1464, 1467 | 1552, 1555 | weak endpoint existential, $y_F>2^{2800}$ | 3.1 |
| Rows 1586, 1596 | 1674, 1684 | STOP (A1) "until (A2) or a band engine with a stated loss exponent has a method"; check HOLDS AFTER CORRECTION | 5.4 |
| Rows 1679, 1691 | 1766, 1778 | purity consumer; independent Lean reproduction (Claude Opus 5.5) | 3.1 |
| Rows 1751, 1752 | 1838, 1839 | exact transport HOLDS; "more than 2^2803 weak steps" FAILS; the floor "is a sufficient condition of the chosen construction, not an error constant for another block map" | 3.4, 4.1 |
| Check 1752's note | `library/gap-cont-ct4-fable-check-astra62.md` L12 | "Exact transport HOLDS · PROVED for the partition-function definition of $X$" | 3.3 |
| Rows 1826, 1827, 1831 | 1912, 1913, 2287 | STEP-1 slope $+11\log L/(8\pi^2)$; check 1831's verdict | 4.3 |
| Rows 1930, 1932 | 2012, 2014 | (EB-cub) "the crux in K-free form"; check HOLDS WITH CORRECTION | 3.3 |
| Row 1939 | 2021 | "FAILS as a reduction of (WRAP-H) to Proposition 8.6 alone" | 3.3 |
| Row 1940 | 2022 | twelve candidate first lemmas; "none is new" | context only |
| Rows 1950, 1952 | 2032, 2034 | the premise rule; the fourth twin "a correct VARIANT of TWIN" | 7.1, 7.2 |
| Rows 1953, 1958 | 2035, 2040 | (a) $r_y\ge2^{-207}y$ for $y\ge2^{250}$ (20); (b) coexistence twin at every $y\ge2^{512}$; check HOLDS WITH CORRECTION, "PROVED and NEW" | 3.3, 7.2, 10 |
| Rows 1959, 1960 | 2041, 2042 | no fixed temporal range; check HOLDS WITH CORRECTION | 3.3 |
| Row 2057 | 2139 | each new input of the weak chain "STRICTLY STRONGER than the one it implies" | 3.3 |
| Rows 2060, 2064 | 2142, 2146 | GUIDE screens; the lead: "the pass does NOT show an engine gain"; net fraction in $(35/44,1)$ | 5.3, 10 |
| Rows 2061, 2062 | 2143, 2144 | scale lock proved from the release's cited estimates; OpenAI's infinite-volume limit is a phase MIXTURE, no gap | 3.1 |
| Rows 2065, 2067 | 2147, 2149 | reduction to the signed one-cell estimate (12); identity (4): the matched-pin gain averages to zero | 4.3, 4.4 |
| Rows 2071, 2072 | 2153, 2154 | $(3/4)g_1\log2$ per aligned step on a prefix; nonsinglet wall fraction at most $2H$ | 4.4 |
| Row 2076 | 2158 | exit (11) "HOLDS as a sufficient condition", rated R1 | 4.4 |
| Rows 2078, 2082 | 2160, 2164 | Theorems 2.2, 3.1, 3.2, 4.1, 5.2; check: HOLDS / HOLDS WITH CORRECTION; (10) can replace H-M2b | 3.1, 4.3 |
| Rows 2079, 2080, 2083 | 2161, 2162, 2165 | input (10); terminal contraction $1/1600\to1200d_q^2$; composite monotone; all author only | 4.4, 5.2 |
| Row 2089 | 2171 | all five consult answers "say scale down and publish" | 8 |
| Rows 2090, 2091 | 2172, 2173 | killed at $\beta=2$; "neither proved nor refuted"; rule 13 (c) ends the line; Lean replay stopped after 31 min; the isotropic doubling gain FAILS | 4.3, 5.3 |
| Check 2091's note | `library/gap-p4-1w-carbon-check-astra62.md` L84-107 | the one-site limit $-13/4$ | 5.3 |
| Rows 2096, 2099, 2103 | 2178, 2181, 2185 | "the singlet-bypass bound FAILS (0.933 > 0.25)"; "all six items HOLD"; three neutral candidates refuted at $\beta=1$ | 4.2 |
| Row 2108 | 2190 | "Ended lines excluded (2078/2083/2090, ...)" | 5.3 |
| Rows 2160, 2162 | 2246, 2248 | "K1 CONFIRMED for individual CPS map moduli"; "grouped sums are not refuted" | 8, 10 |
| Rows 2189-2193 | 2275-2278, 2283 | no endpoint moved; rows 2190-2192 K3 | 4.1, 9.1 |
| Rows 2194, 2197 | 2279, 2280 | check HOLDS; "entry contains the whole weak-to-strong crossover" | 4.1, 5.7, 8 |
| Skeleton | `library/gap-crux-skeleton-combined.md`, read in full | C7, C8, C10, C16 (L113-141); E4 (L205); sections 3.7-3.9 (L468-509); decisions D1-D14 | throughout |
| Lean | `ym4d-term/GapChain/CubicSeed.lean` L170-172, L213-226; `lean/gapchain/GapChain/Offset.lean` L701-707; `Stage0.lean` L228; `Stage2.lean` L588, L617-618 | consumer statements and quantifiers | 3.1, 3.3 |
| Obstruction (20) | `library/gap-wpar-astra62.md` L17, L371 | the note is shared by rows 1953 and 2189 | 10 |

Numbers I recomputed (script in my scratch folder): $B(8/5)=1.3560$, so
$D_{ef}=0.6091\ge2\log(33/25)=0.5553$; $g_1=0.37151$; $g_1\log2=0.25751$,
two thirds $0.17167$, one third $0.08584$; $\kappa_1=2.69171$; P's history
threshold $3.665\times10^{-10}$ at $q=256$; $\tfrac12\log(625/457)=0.1565$
against $\log2=0.693$; Q's frame budget ($q<4.667$ at $p=1$, $q<2.267$ at
$p=0.8$, $p>25/36$ at $q=1$); the multiplicity example ($D=10$, $x=0.1$ gives
$0.275<457/625$); the cube ($\operatorname{tr}A=\sqrt2$,
$\operatorname{tr}A^4=-2$); by hand,
$T_{11}-T_{22}=F_{10}^2+F_{13}^2-F_{20}^2-F_{23}^2$; for odd $L$,
$\ell=4L^{i+m}$ has exactly two factors of 2, so 1024 does not divide it.

## 12. What I did not check

- No Lean replay. I read the Lean statements and line numbers only.
- No proof in the record re-derived. I compared claims with the verdict text
  of rows and of three check notes, and recomputed the small numbers of
  section 11.
- Rows cited only through a member or the skeleton: 716, 727, 730, 760, 762,
  812, 815, 992, 1380, 1381, 1842, 1847, 1941, 1947, 1948, 2033 and 2124. They
  are marked CITED where used, or named with the member who cites them.
- External sources, not fetched: Jaffe-Witten, the Gross committee
  assessment, the KITP statement, the release repositories, the arXiv and
  preprint links, and the literature the members recall (Guth,
  Fröhlich-Spencer, Göpfert-Mack, Bhanot-Creutz, Mack-Petkova, Tomboulis,
  Ding-Huang-Yang).
- The links in the reviews that point into `committee-C`: not followed, by
  instruction.
- Independence: I run on the same model family as several record rows this
  plan uses (section 0). My agreement with those rows, or with a member, is
  not an independent check. The other synthesizer is the independent read.
- The shares, the proposed rule 13 (c) wording and the synthesizer additions
  (section 5.7) are my judgement, checked by no one.
