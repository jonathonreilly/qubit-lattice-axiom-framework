# Proof skeleton for Yang-Mills existence and mass gap (independent Opus draft, FINISH row 2044)

Status: DONE 2026-12-01. Author only; checked by no one. Written by Claude (Opus 5.5,
max effort, laptop subagent) as one independent draft among several (owner
request 2026-12-01). I did not read any other library/gap-crux-sketch-*.md file.

Labels: PROVED (with where), CITED (published, with where), ARGUED (an argument
given here or in a row, not checked line by line), GUESSED (a judgement), OPEN.
Nothing recalled or numerical is load-bearing.

Credit. Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their
text, wrote the YM4 outline, the complete account and the `YM4 Lean` release used
below. Tadeusz Balaban's renormalisation-group papers (CMP 89-122) are the base of
both four-dimensional constructions. OpenAI (author line "OpenAI") wrote the Lean
Yang-Mills submission of 2026-10-28 and the two-dimensional O(N) preprints.
Ding, Huang and Yang wrote arXiv:2611.04908. Lane rows are credited by number.

Reading state. I read GOAL.md, the crux card, the band ledger, the obstruction
inventory, the citation pass, library/t0-skeleton.md, the SA index README, the
faithfulness note of row 1450, the OpenAI release record of row 692, the 2D O(N)
reading notes of rows 1009-1010, row 1011's gauge pinned-cell note with its
cross-provider check, Theorems D and S in library/gap-crux-restate.md, the Lean
statement at lean/gapchain/GapChain/Offset.lean L701, and the RESULT lines of
rows 1004-1032, 1378-1380, 1409, 1450-1455, 1542, 1930-1932 and 2017-2045.
I read the official Clay problem text (Jaffe and Witten) from the claymath.org
PDF into a scratch folder outside the repository; it is not committed.

## 0. Verdict in brief

1. **Existence is no longer the open half.** For SU(2), a kernel-checked theorem
   gives a continuum limit of the Wilson action-density hierarchy with the OS
   axioms, full Euclidean invariance and a decomposition into clustering
   components (SA release, replayed in row 1455, read in row 1450). For every
   compact simple G, OpenAI's Lean submission claims a Wightman scaling limit
   with an operator product expansion and an asymptotic-freedom two-point law;
   its working group agrees and says that neither a mass gap nor uniqueness of
   the infinite-volume limit is proved (lane record of row 692). What remains of
   existence is a faithfulness reading against the Clay clauses (Section 3.1).
2. **The mass gap is open for every G. It is the whole problem.**
3. **The architecture is known from two dimensions.** The 2D O(N >= 3) gap has
   two posted, unrefereed proofs (OpenAI, Ding-Huang-Yang). OpenAI's continuum
   paper crosses the order-one band with one theorem at weak bare coupling (a
   coupling-uniform mixing bound from a stiffness iteration whose gain is a
   commutator term), then carries the result across cutoffs with the
   renormalisation group, then uses positivity algebra (rows 1009-1010). The
   lane already owns the positivity algebra (Theorems D and S, Lean consumers).
   The carry is ultraviolet work. The band-crossing theorem has no 4D gauge form.
4. **The real difficulty (my judgement, Section 5):** the 2D band-crossing
   theorem runs on a soft move that is a global symmetry (a slowly varying
   rotation of the spins), so its cost bound is uniform over every boundary
   condition that conditioning produces. Four-dimensional Yang-Mills has no
   continuous global symmetry on gauge-invariant data; for G2, F4 and E8 it has
   no internal global symmetry at all (trivial centre, no outer automorphism).
   Every undressed move has a mass-like cost on
   rough boundary data (row 1011, Proposition B'; row 1016, Theorem BH; row
   1380), and conditioning makes boundary data rough. A proof needs a dressed,
   background-adapted stiffness whose class is closed under conditioning and
   whose per-scale gain is a fixed fraction of the one-loop rate.
5. **A quantitative constraint (first estimate, Section 4):** with the standard
   L^-2 carry, the 4D band step needs a preliminary mixing length below the
   power 3/2 of the true correlation length; in 2D the bound was the power 2.
   So the 4D band step must be sharper than the 2D O(3) one, or the carry must
   be improved to L^-4. This agrees with the window of the lane's Theorem T
   (row 1332, as quoted in row 1542).

## 1. The target, clause by clause

Source: A. Jaffe and E. Witten, "Quantum Yang-Mills theory", the official Clay
problem description, Section 4 ("The Problem") and footnote 2. Read 2026-12-01.
Paraphrased; nothing below is a long quotation.

| Clause | Content (paraphrase) | Kind |
|---|---|---|
| (Y0) | For every compact simple gauge group G. | scope |
| (Y1) | A quantum field theory on R^4 with axiomatic properties at least as strong as Wightman (Streater-Wightman) or Osterwalder-Schrader: a positive-energy unitary Poincare representation, a vacuum unique up to a phase, covariant fields, locality. | structure |
| (Y2) | Local quantum fields in correspondence with the gauge-invariant local polynomials in the curvature F and its covariant derivatives, for example tr F_ij F_kl(x). | ultraviolet |
| (Y3) | Short-distance agreement with asymptotic freedom and perturbative renormalisation theory, including a stress tensor and an operator product expansion with the predicted local singularities. | ultraviolet |
| (Y4) | A mass gap: H has no spectrum in (0, Delta) for some Delta > 0. | infrared |
| (Y5) | Footnote 2: weak existence by compactness alone does not solve the existence part unless other techniques establish properties of the limit (such as the gap and the axioms). | rule |

Remarks (ARGUED unless marked).

- (Y2), (Y3) and the OS axioms are ultraviolet statements: they hold or fail at
  every scale where the coupling is small. (Y4) and the uniqueness of the vacuum
  in (Y1) are infrared statements.
- Global form of G. The fields of (Y2) are local and see only the Lie algebra.
  For the local sector it is enough to construct the theory for the simply
  connected group with that Lie algebra; the global form changes flux sectors
  and line operators only. (ARGUED; nothing below rests on it.)
- Symmetry content. The centre of G2, F4 and E8 is trivial and these groups
  have no outer automorphism (CITED, standard Lie theory). So for them pure
  Yang-Mills has no internal global symmetry: no centre one-form symmetry and no
  charge conjugation. A route that gets the gap from centre flux, centre
  vortices, 't Hooft twists or a neutral-sector projection cannot be the
  universal route. It may still serve for groups with a centre. (ARGUED)
- Every compact simple G has a non-abelian Lie algebra, so the bracket term of
  every Ward identity is present for every G, and the one-loop coefficient
  b_0(G) = 11 h(G) / (48 pi^2) is positive (h the dual Coxeter number; CITED,
  textbook perturbation theory). A mechanism that runs on the bracket and on
  the one-loop sign is uniform in G. (ARGUED)

## 2. What is on file, and how strong it is

| Input | Content | Status | Where |
|---|---|---|---|
| SA release, SU(2) | Continuum limit of the Wilson action-density hierarchy on a tuned asymptotically free trajectory (g_K^2 K log b -> 3 pi^2/11): OS axioms E0' (factorial growth), E1 (R^4 semidirect O(4)), E2 (reflection positivity), E3, E4 per component of a canonical decomposition; non-Gaussian; internal clustering at rate abs(v)^-2 and ker H_xi = C Omega_xi per component. | CITED; kernel replay PASS (row 1455, axioms propext, Classical.choice, Quot.sound); faithfulness HOLDS AFTER CORRECTION (row 1450, cross-provider) | release commit 3932084a9b82; library/sa-ym4-lean-faithful-astra62.md |
| OpenAI submission, every simple G | jointExistence: for every g with g.IsSimple, a Wilson family with running coupling; along a subsequence of volumes a hierarchy with a Wightman theory per selected phase, an operator product expansion at separated points to every order, and a non-free two-point law r^-8 log^-2(1/r) times 3 dim(g)/pi^4. No gap, no uniqueness of the infinite-volume limit. | CITED, claimed; the yang-mills-group working group's assessment agrees with existence; kernel replay reported by the group, not by us; the definition files (PublicWilson.lean, PublicTheory.lean) are NOT read by the lane | yang-mills-group/OpenAI-YM-20261028 commit 3456e5e75; library/prior/oai-release-2026-11-11.md (row 692, reading record, not a check) |
| Lean gap consumer, SU(2) | An infinite set of calibrated cutoffs whose cubes of side ell L^K pass the neutral purity test at time ell L^K/512 gives, for the release's witnesses, a gap (2/ell) log(2^18/5041) and a unique vacuum. | PROVED (Lean kernel, three standard axioms) | Offset.lean L701; rows 1679, 1681, 1691 |
| Second Lean entry (CUB) | A cubic pressure defect q^4 log Z(N^4) - log Z((qN)^4) <= (q-1)/81 (q >= 256, N = n_0 L^K) at infinitely many calibrated cutoffs gives the same conclusion. | PROVED (Lean kernel, author); check HOLDS WITH CORRECTION | rows 1930, 1932 |
| Theorem S, Theorem D | Seed S(n; (2n)^3) < 1/5041 gives a gap on every larger cube; Phi(n) <= 1.9 x 10^-4 gives the seed; Phi(n; beta) = 96 n^4 int_0^beta (abar_2n - abar_n) ds. Valid for every group with positive transfer operators. | PROVED; Theorem S checked by two models (rows 698, 699); Lean `wilson_theoremS` (rows 1508, 1525) | library/gap-crux-restate.md 3.1, 3.4 |
| Strong coupling, fixed beta | Seed and volume-uniform gap for the bare Wilson weight and for terminal effective-action exits up to 123/250 (wide family), 1/2 (two planar periods >= 14); an effective-action ball up to 11/25. | PROVED; checked cross-provider; Lean certificates replayed | rows 2016-2017; 1912, 1916; band ledger |
| Release floor | The release controls couplings only above an existential y_F > 2^2800 (card units). | CITED, read; check HOLDS | rows 1464, 1467 |
| 2D O(N >= 3) gap | Exponential decay at every beta (OpenAI 2026-10-06; Ding-Huang-Yang arXiv:2611.04908); massive continuum limit of 2D O(3) with a uniform physical gap (OpenAI 2026-10-04); sharp O(4) mass bounds. | CITED, posted, unrefereed; read by the lane, unchecked (rows 1006, 1007, 1009, 1010, 1379); GUIDE and template only | openai/math at 4eaee8754825; library/prior/gap-o4-pinned-cell-read-opus.md, gap-o3-continuum-rg-read-opus.md |
| Gauge pinned-cell pieces | Pinned class closed under conditioning; exact Hessian (Proposition A); Ward identity with bracket term (Proposition W); 4D shell sum (1/(8 pi^2)) log. | PROVED (row 1011); cross-provider check: A, W HOLD | library/gap-pinned-cell-gauge-max.md; library/gap-pinned-cell-gauge-check-astra.md |
| Gauge pinned-cell obstruction | No bound of the pinned stiffness by the classical curl energy uniformly over all pins: variable strengths (Proposition B'), homogeneous strengths (Theorem BH). Lemma CEN ("only central link symmetries") FAILS. | B' HOLDS (cross-provider); BH HOLDS AFTER CORRECTION (row 1020, same provider; noted in the cross-provider check); CEN FAILS | same files; row 1016 |

What the table says, in plain words (ARGUED). The ultraviolet half of the
problem is done in the sense that two formal constructions exist. Neither gives
any infrared information: both take the volume limit by compactness along a
subsequence, and both stop being quantitative where the coupling stops being
small. All infrared tools on file act either at fixed strong coupling or as
algebra that turns a finite-volume seed into a gap.

## 3. The tree

Notation. "A <= B, C" means A follows from B and C. Each leaf carries PROVED
(with where), CITED (with where and who read it) or OPEN. Node names are local
to this file.

### 3.0 Root

**Y(G).** For the compact simple group G, clauses (Y1)-(Y5) of Section 1 hold.

Y(G) <= E(G) (existence with the axioms and the field content),
        M(G) (mass gap for one constructed theory),
        I(G) (the gapped theory is the constructed one, with one vacuum).

### 3.1 Branch E: existence

| Node | Statement | Status |
|---|---|---|
| E1.a | Wilson lattice measures for G in a faithful unitary representation; gauge invariance; DLR and periodic states. | CITED (standard; SA L238-L294 for SU(2)) |
| E1.b | Reflection positivity at site and link mirrors; positive trace-class transfer operators on periodic boxes. | CITED (Osterwalder-Seiler 1978 for compact G, recalled; SA for SU(2); lane property (TM) in library/gap-crux-restate.md) |
| E1.c | Diagonal-mirror positivity (needed on the SA route to O(4)). | SU(2): CITED (SA AM1, L2749). Other G: OPEN on that route. ARGUED first step: exp(beta Re tr(U V^*)) is a positive-definite kernel on G x G for every compact matrix group (Re tr(U V^*) is a real inner product of matrix entries; Schur product theorem). Not needed if E2.b is used. |
| E2.a | SU(2): continuum limit of the action-density hierarchy with E0'-E4 per component, non-Gaussian. | CITED; kernel replay PASS (row 1455); faithfulness HOLDS AFTER CORRECTION (row 1450) |
| E2.b | Every simple G: Wightman scaling limit of the Wilson theory per selected phase, OPE at separated points, non-free AF two-point law. | CITED, claimed by OpenAI; the working group's assessment agrees; not replayed or checked here (row 692 record) |
| **E2.c** | **Faithfulness of E2.b against (Y0)-(Y2), (Y5):** (i) does `GaugeGroup`/`IsSimple` range over every compact simple Lie group, the exceptional ones included, or over a matrix family? (ii) does `WightmanTheory.Axioms` contain vacuum uniqueness, locality and the spectrum condition? (iii) which local fields does the hierarchy carry: one scalar trace field, or fields for all gauge-invariant local polynomials? | **OPEN** (a reading row; the definition files PublicWilson.lean and PublicTheory.lean are not read by the lane) |
| E3 | Osterwalder-Schrader reconstruction of a Wightman theory with one vacuum per component or phase. | CITED (OS II; OpenAI `reconstruction`; SA reconstruction module built in row 1455; the lane's own rebuild O11 per GOAL.md) |
| E4 | (Y2): renormalised composite fields for a generating set of gauge-invariant local polynomials, with operator mixing, jointly satisfying the axioms. | OPEN unless E2.c (iii) shows they are in E2.b. Ultraviolet work (GUESSED: within the source technology of Balaban and of SA; long). |
| E5.a | Two-point law of tr F^2 at short distance with the asymptotic-freedom normalisation. | CITED (OpenAI `nonfree`; SA 0(c)(4) with abs(eps) <= 1/2) |
| E5.b | Operator product expansion with the predicted singularities. | CITED as claimed (OpenAI `ope`; the 2026-11-04 submission adds perturbative matching, not read by me); faithfulness inside E2.c |
| E5.c | A local, conserved, symmetric stress tensor with the trace anomaly. | OPEN (context only: an openai/math preprint builds an improved stress tensor under its own framework assumptions; row 1989's screen, item 15) |
| E6 | (Y5): the limit is not only a compactness limit. | ARGUED: the axioms are proved for the limit in E2.a and E2.b, which meets the footnote's exception; I(G) below removes the subsequence and the phase mixture. |

### 3.2 Branch M: the mass gap

**Architecture (A).** It is the architecture of OpenAI's 2D O(3) continuum paper
as row 1010 read it, transcribed to four dimensions. The lane already has it in
conditional form: Theorem T (row 1332; check 1335 HOLDS AFTER CORRECTION) gives
the physical seed from an ultraviolet carry in rate form, the account's flow
bound, and an infrared carry with a seed size at most C exp(c beta), c below
about 4.0 per unit of beta at one loop (GUIDE, against 2.7 for asymptotic
freedom). The new parts here are the form of M1 (mixing at every coupling, as
in the 2D proofs) and its translation into a gain rate for a stiffness
iteration (P4, Section 4). M(G) <= M1, M1.c, M2, M3, M4.

| Node | Statement | Status |
|---|---|---|
| **M1** | **Band step at weak bare coupling.** There are beta_0, C, p and r < 1 + (c - v)/4 (c from M2.b; r < 3/2 when c = 2) such that for every beta >= beta_0, every coupling s in [0, beta], every periodic Wilson state for G at s on every torus, and all local gauge-invariant F, G at distance d: abs(Cov(F, G)) <= C (1 + abs(supp F) + abs(supp G) + d)^p norm(F) norm(G) exp(-d / X(beta)), with X(beta) = C exp(r alpha_1 beta). Here alpha_1 is the one-loop exponent: alpha_1 = 12 pi^2/(11 N^2) for SU(N) with beta = 2N/g^2 (3 pi^2/11 for SU(2) in card units, the release slope of PurIo.lean L172-L176). The same with plaquette strengths anywhere in [0, s] (for M1.c). | **OPEN. The crux.** Routes in 3.3. |
| M1.c | Torus comparison: abs(abar_2n(s) - abar_n(s)) <= C n^p exp(-c' n / X(beta)) for all s <= beta (c' > 0 a constant, not the carry exponent c). | OPEN in 4D. 2D: CITED (OpenAI O(4) (3.69), by cutting the bonds of a free square in both tori; row 1009). The 4D proof cuts plaquettes, so it needs M1 with weakened plaquettes. |
| M3 | Positivity algebra: Phi(n; beta) = 96 n^4 int_0^beta (abar_2n - abar_n) ds (Theorem D (f)); s <= exp(Phi) - 1 (Theorem D (b)); a seed below 1/5041 gives a uniform gap on all larger cubes (Theorem S, Corollary S3'). Group-free. | PROVED (library/gap-crux-restate.md 3.1, 3.4; Theorem S checked in rows 698, 699; Lean rows 1508, 1525) |
| M2.a | Shooting: for each depth N a bare coupling beta_N whose N renormalisation steps stay weakly coupled and end at a prescribed terminal coupling H (H large, chosen last). | OPEN as a 4D statement (2D: OpenAI O(3) Proposition 6.2). GUESSED available from Balaban's flow; the SA calibration and OpenAI's running clause fix only the slope or a least root. |
| **M2.b** | **Difference contraction:** the effective actions at the terminal scale from depths N >= K differ by delta_K = L^(-(c - v) K) per unit terminal volume, large-field regions included; c = 2 from dimension-six irrelevant terms. | **OPEN** (row 1010: no such statement in the lane or, as recalled, in Balaban's papers; 2D: OpenAI O(3) Theorem 5.1). Ultraviolet. |
| **M2.c** | **Partition-function comparison:** abs(log Z_1 - log Z_2) <= C_H V delta_K on a terminal torus of volume V, with chessboard estimates at block seams for rough regions and a refilling lemma. | **OPEN.** 4D obstruction to naive refilling: boundary data can wind (pi_3(G) = Z for compact simple G, CITED standard), so a small-curvature fill may not exist (row 1010). ARGUED repair: refill inside the same topological class with near-minimal action and pay with the original action, which obeys the same lattice lower bound where a lattice charge is defined (Luscher's admissibility, recalled, not load-bearing); regions without a charge go to the chessboard part. |
| M2.d | Exponent condition: the carry preserves the seed on a box of physical side up to L^((c - v) K/4), so M1 is needed with r < 1 + (c - v)/4. | PROVED as arithmetic from M2.b, M2.c (Section 4); the same window as Theorem T (row 1332, check 1335) |
| M4 | Consumer: a seed on one physical box at all cutoffs of the trajectory gives the continuum gap and one vacuum for the constructed theory. | SU(2): PROVED in Lean for the SA release (Offset.lean L701; CUB, rows 1930/1932). Other G: OPEN (port of the witness transport to E2.b, or a rerun of existence on the trajectory of M2.a). |
| M4.a | Trajectory compatibility: the trajectory of M2.a and the trajectory of the existence theorem define one theory. | OPEN (a ultraviolet comparison of two tunings with the same slope) |

What M1 is, in words (ARGUED). M1 is a statement about lattice gauge theory at
fixed couplings only: no continuum limit and no renormalisation group. It asks
for decay at every coupling, with a length that is at most the power r of the
true correlation length. Because Theorem D (f) integrates over all couplings
s <= beta, M1 contains the fixed-coupling gap in the lane's band (0.49, 2.5). It
is the four-dimensional form of the statement OpenAI proved for 2D O(N) (their
Proposition 2.1 and Theorem 3.1, rows 1009-1010).

**I(G).** Exponential clustering of the lattice states along the trajectory at
one physical rate gives one vacuum in the limit; the Lean consumer proves this
for the SA release (M4). Other G: OPEN, with M4.

### 3.3 Routes to M1

**Route P (primary): a dressed stiffness iteration.** Transcription of the 2D
engine (rows 1009, 1011). Fix a move family on boundary data (a change of the
background, not a symmetry rotation). For a cell c with boundary data omega and
interior Wilson weights of strength in [0, b], the stiffness is
H_c(omega; m) = d^2/de^2 F_c(omega_e) at e = 0, with F_c = -log Z_c.

| Node | Statement | Status |
|---|---|---|
| P1 | Class: a class of (cell, boundary data, strengths) closed under conditioning on the 3-skeleton of a tiling, exactly or up to events whose weight the step pays. | OPEN (the all-pins class of row 1011 is closed, but see P3) |
| P2 | Normalisation: a non-negative form N_c(omega; m), equal to the classical curl energy on smooth data, additive over the cells of a tiling for restricted moves (the role of the Dirichlet form in 2D). | OPEN (design) |
| P3 | Start: H_c <= b N_c on the class at the lattice scale. | OPEN. Excluded at checked scope: all pins with the classical curl energy and fixed-colour moves (Proposition B', variable strengths, cross-provider HOLDS; Theorem BH, homogeneous strengths, row 1016, check 1020). Even at the trivial pin the start is not "drop the covariance" (Proposition SEAG). |
| **P4** | **Gain:** if H <= h N on the class at side R, then H <= (h - kappa log L + C) N at side L R, with kappa > kappa_1/(1 + (c - v)/4) (kappa > (2/3) kappa_1 when c = 2; kappa > kappa_1/2 when c = 4). kappa_1 = 1/alpha_1 is the one-loop rate (11/(3 pi^2), about 0.3715, per unit of log-scale in SU(2) card units). | **OPEN. The heart of the crux.** Ingredients that exist: Proposition A (exact Hessian), Proposition W (Ward identity with bracket term), the 4D shell sum (1/(8 pi^2)) log (row 1011, checked cross-provider for A, W). |
| P5 | Exit: H <= h_exit N on the class at side R* gives mixing at length C R* for all local gauge-invariant observables. | OPEN. Planned input: a strong-coupling expansion of the blocked theory (effective-action exits up to 11/25 and 123/250, rows 1912/1916 and 2016/2017); the link "small stiffness implies the blocked action is in that ball" is the open part. |
| P6 | Uniformity in strengths in [0, b] for P1-P5. | OPEN (needed by M1.c and Theorem D (f)) |

Why route P is primary (ARGUED): it is the only mechanism known to cross an
asymptotically free band; its non-abelian input is a bracket, present for every
G with or without centre; its consumers are on file. Why it is open (row 1011;
row 1380 with its cross-provider check 1381: Lemma H' HOLDS, the closure of
candidate C1 HOLDS AFTER CORRECTION; my Section 5): every undressed move has a mass-like cost on
rough boundary data, so a gain can only come from dressed moves, which are
renormalisation steps inside the band.

Smallest leaves of route P (each OPEN; each can be attacked alone):

- **P-a (start at the trivial pin, Schrodinger-functional form).** For a cube
  with homogeneous strength b and trivial boundary data: H_c(1; a theta) <= b
  times the curl energy of the classical harmonic extension of a theta. Row 1011
  (4.4) shows it is not a one-line bound. A proof needs the exact cancellation of
  Proposition SEAG's direct term by the current variance, which Proposition W
  gives only for moves that vanish on the boundary.
- **P-b (one-loop rate test).** Fix a candidate dressed move family (for
  example, a change of the block-averaged boundary data along a constant abelian
  background, the Schrodinger-functional direction) and a test current Y built
  from the bracket term of Proposition W. In the Gaussian approximation around
  the classical background, compute the lower bound Cov(X, Y)^2/Var(Y) on the
  current variance as a function of the cell side, and its logarithmic
  coefficient relative to the normalisation N (2D analogue: OpenAI O(4) (3.50)).
  That coefficient is the gain fraction of the design. The design survives only
  if it exceeds (2/3) kappa_1 (or kappa_1/2 with an L^-4 carry). The full
  one-loop coefficient, 2 b_0 in coupling units, is the upper limit. In the
  background-field picture the factor 11/3 in b_0 splits as 4 (spin,
  paramagnetic) minus 1/3 (orbital, diamagnetic) (Nielsen-Hughes decomposition,
  recalled, not load-bearing). So a test current that sees only the spin
  coupling may already reach the threshold (GUESSED). This is a finite Gaussian computation
  and it decides each design before any hard work. GUIDE for calibration: in 2D
  the O(4) engine captures the full one-loop rate and the O(3) engine half of it
  (row 1009).
- **P-c (dressed normalisation).** An N with P2 for moves defined as changes of
  block-averaged boundary data (Balaban's averaging), with colour frames carried
  by the background. GUESSED shape: a curl term plus a mass-like term weighted by
  the roughness of the boundary data at the block scale (for example the deficits
  1 - t_P of the block plaquettes of the averaged data), so the class has two
  parameters (h, m). On typical data at weak coupling the weight is of order
  g(R)^2 and the mass term is negligible; on the rough data of B' and BH it is of
  order one, which is exactly where those examples are mass-like, so they do not
  violate such a bound. The mass term growing to dominate at the exit is the
  signature of disorder, not an obstruction. Caution (ARGUED): roughness weights
  read at the lattice scale instead of the block scale make the mass term
  dominate already at sides of order 1/g, far below the correlation length; the
  weights must be read on block-averaged data.
- **P-d (positive control).** On thin boxes the 2D class embeds in the gauge
  class (row 1011, Lemma EMB, cross-provider HOLDS). A 4D gain lemma should
  reduce there to the 2D gain, or say why not.

**Route B (the lane's band and scale chain).** M1 <= weak transport (W-par) with
explicit constants down to an effective coupling of order 2-5, a crossover
statement (CORE), and entry into an effective-action exit (IR-X). Status: the
strong exits are PROVED to 1/2 and 11/25; (W-par) OPEN with many checked
no-gos for fixed-range classes (rows 1953-1969, scopes in check 1960); (CORE)
OPEN and, by row 1964, not separate from the crux. My assessment (GUESSED):
this route needs both an explicit weak floor of order one and a crossover tool;
neither exists, and neither is needed in architecture (A) as such.

**Route Z (zeros).** M1 at one coupling window <= Theorem ZB (gap at least
kappa_0 times a harmonic measure) and (ZF_B-x), zero-freeness of free-wall box
partition functions in a complex neighbourhood of the band (rows 677-696).
(ZF_B-x) OPEN; no tool for zero-free regions of non-abelian gauge partition
functions is on file. Lemmas LYP, LYP2 (rows 1004, 1008) refute only one
Lee-Yang form.

**Route T (thin twisted torus or centre-stabilised small circle).** A
semiclassical gap at small size and continuity (AC') in the size. (AC') OPEN;
in the literature continuity is a conjecture, and published evidence shows
transitions on several such paths (row 1005, reading). Centre-based, so not
universal in G (Section 1).

**Route Q (certified computation).** A finite certificate for a seed at one
coupling. Not a route to M1 at weak coupling (the box grows with beta).
Useful as a component: certified one-loop tests (P-b), certified exits (P5).

**Route R (positive random-surface representation).** Ding-Huang-Yang's 2D
proof gets its selectivity from an extra loop-soup intensity N - 2, not from a
commutator (row 1379 (b)). A gauge analogue needs a positive random-surface
representation of non-abelian lattice gauge theory. None is known to me; the
character and spin-foam expansions carry signs. GUESSED long shot.

### 3.4 How the tree reaches the full statement

- Existence with the axioms, Euclidean invariance and reconstruction: E2.a
  (SU(2), replayed) and E2.b (every G, claimed), with E3. Open: E2.c, then E4 and
  E5.c if E2.c shows the field content is short.
- The mass gap: M1 (crux) and M2.b, M2.c (ultraviolet) are open; M3 is proved;
  M4 is proved for SU(2) and open for other G.
- Every compact simple G: M3 is group-free. Route P runs on the bracket and on
  b_0(G) > 0, so it is uniform in G if it works at all. M2 is a per-group port of
  ultraviolet estimates that OpenAI's submission claims for every G. The SU(2)
  case does not extend by itself: no reduction from G to SU(2) is known, and
  centre-based devices fail for G2, F4 and E8. A proof should be written for
  general G from the start, with SU(2) as the first instance.

## 4. First estimate: what the band step must deliver in four dimensions

This section is arithmetic on stated inputs. The arithmetic is PROVED here; the
inputs M1, M1.c, M2.b, M2.c are OPEN. It re-derives, in the language of the 2D
proofs, the window of the lane's Theorem T (row 1332; check 1335), whose GUIDE
form is "c below about 4.0 per unit of beta at one loop".

**Inputs.** Dimension d = 4, blocking factor L. A tuned trajectory with
exp(alpha_1 beta_K) = L^(K + o(K)) (the one-loop slope; CITED for SU(2) as the
release's beta_K/(K log L) -> 11/(3 pi^2), PurIo.lean L172-L176). The terminal
lattice spacing a_H of M2.a is fixed in physical units. M2.b holds with
delta_K = L^(-(c - v) K). M1 holds with X(beta) = C exp(r alpha_1 beta).

**Step 1 (seed at the reference depth K).** X_K := X(beta_K) = L^(r K + o(K))
lattice units. Take a torus of side n_K = A X_K log X_K. By M1.c and Theorem D (f),
Phi(n_K; beta_K) <= 96 n_K^4 beta_K C n_K^p exp(-c' n_K/X_K), which is below
1.9 x 10^-4 once A is large (a fixed function of p, c', C and the factor beta_K,
which is polynomial in log X_K). By Theorem D (b) and Theorem S the seed holds.
The physical side is ell_K = n_K L^(-K) = L^((r - 1) K + o(K)).

**Step 2 (carry to every finer depth N >= K).** Exact block maps keep torus
partition functions, so the seed functional at depth N equals the seed
functional of the blocked theory at the terminal scale. By M2.c, the seed
functionals at depths N and K differ by at most
C_H (ell_K/a_H)^4 delta_K = C L^((4(r - 1) - (c - v)) K + o(K)).

**Step 3 (condition).** This tends to 0 as K grows if and only if

  4 (r - 1) < c - v,   that is,   r < 1 + (c - v)/4.

Then fix K_0 large. The seed holds on the physical box ell_(K_0) at every depth
N >= K_0, and Theorem S gives a physical gap of order 1/ell_(K_0), uniform in N.

**Values.**

| Case | Carry exponent c | Bound on r |
|---|---|---|
| 4D, generic (dimension-six irrelevant terms) | 2 | r < 3/2 |
| 4D, no dimension-six difference between depths (for example, bare actions at different depths that are exact blocked images up to dimension eight) | 4 | r < 2 |
| 2D O(N), OpenAI's carry (row 1010) | 2 | r < 2; OpenAI's O(3) has r = 2 - eta/(2 pi), O(4) has r = 1 |

So in d dimensions the band step may lose at most a factor 1 + c/d in the
exponent. In four dimensions the generic margin is 3/2, smaller than the margin
2 of the solved two-dimensional case.

**Translation into a stiffness gain (for route P).** An iteration that starts
at h = beta at the lattice scale, lowers the class bound by kappa per unit of
log-scale (net of errors) and exits at h_exit reaches the exit at
log R* = (beta - h_exit)/kappa + o(beta). P5 then gives
X(beta) = exp(beta/kappa + O(1)) = exp((kappa_1/kappa) alpha_1 beta + O(1)) with
kappa_1 = 1/alpha_1. So r = kappa_1/kappa, and the window reads

  kappa > kappa_1 / (1 + (c - v)/4):   kappa > (2/3) kappa_1 (c = 2),   kappa > kappa_1/2 (c = 4).

For SU(2) in card units, kappa_1 = 11/(3 pi^2), about 0.3715 per unit of
log-scale; (2/3) kappa_1 = 22/(9 pi^2), about 0.248; kappa_1/2 = 11/(6 pi^2),
about 0.186. For SU(N) with beta = 2N/g^2, kappa_1 = 11 N^2/(12 pi^2). (Numerical
values are guides; the inequalities are what is used.) Calibration from 2D (row
1009, reading, unchecked): the O(4) engine gains the full one-loop rate, the O(3)
engine half of it.

**Reading (ARGUED).** A 4D engine with the gain fraction of the 2D O(3) engine
would not be enough with the standard carry. Either the 4D engine must capture
more than two thirds of the one-loop rate, or the carry must be improved to
L^-4, or a strict saving of the O(3) kind (row 1009, Lemma 2.3) must close the
gap between the fraction obtained and the fraction needed. These are three
separate levers, and P-b (Section 3.3) measures the first one at Gaussian order.

**Twin reading (GUIDE, not a filter).** For 4D compact U(1), kappa_1 = 0: no
running, so no finite r. In five dimensions the shell sum grows like the cutoff
and has no logarithm (row 1011, 3.4), so a gain of this form does not exist. So
the arithmetic of route P is selective by itself; a proof still has to show it.

## 5. The real difficulty (my judgement)

**Where the gap lives.** The gap is invisible at every scale where some
parameter is small. Balaban's renormalisation group and both formal
constructions control the theory only while the running coupling is small; the
strong-coupling tools act only where it is large. Between them lies a band of
scales where the coupling is of order one. In four dimensions the running is
logarithmic, so this band is crossed slowly but in a finite number of doublings.

**How two dimensions crossed it.** OpenAI's 2D proofs do not attack the band
at a fixed order-one coupling. They prove, at every bare coupling at once, a
mixing bound whose length is within a fixed power of the true correlation
length, by an induction over scales on a monotone quantity, the stiffness. The
induction has three ingredients (row 1009): (a) a soft move whose cost is bounded
uniformly over all boundary conditions, so that the class of cells is closed
under conditioning; (b) a Ward identity whose bracket term gives a positive gain
at each scale, zero for the abelian model; (c) a scale-free frequency sum that
turns the gain into a logarithm per scale.

**What four dimensions lacks.** (b) and (c) exist for 4D lattice gauge theory
(row 1011: Proposition W; the shell sum (1/(8 pi^2)) log). (a) does not. In 2D the
soft move is a slowly varying global rotation, a symmetry, and every boundary
condition is admissible because the rotation acts on it uniformly. Yang-Mills
has no continuous global symmetry on gauge-invariant data; gauge
transformations act trivially on it; the centre is finite; for G2, F4 and E8
there is nothing. Every undressed move has a mass-like cost on rough data
(Propositions B', BH; Lemma H' and Theorem C1 of row 1380, checked in 1381), and
conditioning on cell boundaries makes the data rough. So the move must be
dressed: it must follow the field, as a change of the background does. A
dressed move is a renormalisation step inside the band (row 1380's phrase), and
its cost must still be controlled uniformly over the boundary data that the
induction produces.

**The real difficulty, in one statement.** Find a dressed stiffness, a class of
cells closed under conditioning (exactly or with paid exceptions), a start
bound, and a bracket-driven gain per scale larger than two thirds of the one-loop
rate (Section 4). Everything else in the proof is either done or is ultraviolet
work of a known kind.

**Why every route meets the same wall (ARGUED).** Route B needs a crossover at
fixed order-one coupling; Route Z needs zero-freeness across the band; Route T
needs continuity across the band in the size; Route Q cannot reach weak
coupling; Route R needs a positive representation. In each case the missing
piece is a statement that holds uniformly across the band and sees both the
bracket and the four-dimensional scale-free sum. Fixed-coupling and local facts
cannot be it: the sweep of row 1382 (author only, unchecked) found every local
selective fact it examined true verbatim for SU(2) in five dimensions.

**What is not the difficulty.** Existence (Section 3.1, modulo E2.c); the
positivity algebra and the Lean consumers (M3, M4 for SU(2)); the strong exits;
the ultraviolet carry. M2.b and M2.c are hard Balaban-type estimates, but they
live at small coupling, and their one new feature, a contraction of the
difference between two depths, is of a familiar kind.

## 6. Where I think the current approach is mis-aimed (ARGUED)

1. **(PUR-io) is equivalent in difficulty to M1 and sits deeper in the infrared
   than needed.** By the crux card's own GUESS (row 1672), the purity test at
   aspect 512 needs a box of about 10^4 correlation lengths. By a free-particle
   count (my GUIDE, not a proof), Theorem S's seed needs m n of about 12 on a
   torus of side 2n, about 24 correlation lengths. Architecture (A) produces a
   Phi-seed directly, and the Lean entry CUB (rows 1930/1932) takes a pressure
   defect. Aim the consumer at Phi; keep purity only as an alternative entry.
2. **Fixed-coupling endpoints are the wrong progress measure.** In architecture
   (A) the band is crossed inside one coupling-uniform statement started at weak
   coupling. Theorem D (f) does need decay at every intermediate coupling, but a
   uniform monotone gives that for free. Moving the strong endpoint from 0.36 to
   0.5 does not shorten the path to M1. Better measures: the gain fraction of a
   dressed design (P-b), the carry exponent c (M2.b), and the closure clause P1.
3. **The weak side aims at an explicit floor; the template needs a difference
   contraction.** The FLOOR ladder seeks explicit iterating steps for the bare
   Wilson weight. Architecture (A) chooses the terminal coupling H last and large;
   it needs no explicit floor, only M2.b uniformly in depth. The release's
   existential floor y_F > 2^2800 is then harmless.
4. **Centre devices cannot be the universal mechanism.** The neutral projection,
   twists, Pfaffian seeds and vortex free energies have no content for G2, F4,
   E8. Work for general G from the start, with SU(2) as the first case.
5. **Route P was closed at a wider scope than its checked obstructions.** Rows
   1011-1032 and 1380 closed undressed moves on the all-pins class (B', BH, H',
   C1). Lemma CEN, which read as "no twist exists", FAILS in the cross-provider
   check. I found no checked obstruction to dressed, background-adapted moves on
   block-conditioned classes. Under rule 12 (g) that route stays open, and a P-b
   design row is cheap and decisive.
6. **Use the solved case as a positive control.** Every proposed 4D gain lemma
   should be tested on the thin-box sheets of Lemma EMB, where it must reduce to a
   statement the 2D papers prove, and against the 5D shell sum, where it must
   fail. Negative twins alone (U(1), 5D) say what a proof cannot be; the 2D
   theorems say what one looks like.

## 7. Open leaves, smallest and most independent first

| Rank | Leaf | Kind | Why this rank |
|---|---|---|---|
| 1 | P-b: Gaussian-order gain of the Cauchy-Schwarz variance bound for a dressed move design, against (2/3) kappa_1 | finite computation | decides each design before hard work; independent of everything else |
| 2 | P-a: Schrodinger-functional start bound at the trivial pin | lattice inequality | small, exact, independent; needed by every route-P design |
| 3 | P-c with P1: a dressed normalisation additive over tilings and a class closed under block conditioning | design plus lemma | the missing ingredient (a) of Section 5 |
| 4 | **P4: the gain step on that class, kappa > (2/3) kappa_1** | **theorem** | **the crux proper** |
| 5 | M2.b: difference contraction L^-(2 - v) between depths in 4D, large fields included | ultraviolet estimate | independent of the crux; Balaban-type |
| 6 | M2.c: volume-linear partition-function comparison with chessboard and topologically aware refilling | ultraviolet estimate | independent of the crux |
| 7 | M1.c: 4D torus comparison of plaquette means by cutting plaquettes, from mixing with weakened plaquettes | lattice lemma | independent; 2D analogue exists |
| 8 | P5: small stiffness puts the blocked action in a strong-coupling exit ball | lattice lemma | uses rows 1912, 2016 |
| 9 | E2.c: faithfulness of the all-G existence statement (group range, Wightman axioms, field content, OPE) | reading | decides how much of (Y0)-(Y3) is done |
| 10 | E4, E5.c: composite fields and a stress tensor, if E2.c finds them missing | ultraviolet construction | needed for (Y2), (Y3) |
| 11 | M4, M4.a: the consumer and the trajectory for G other than SU(2) | port | after M1 and M2 |

## 7b. What is restatement and what is new (brief rule)

- M1 is a lattice-level, quantitative form of the gap problem. It is not
  progress by itself; it says what suffices, with the carry.
- The window of Section 4 is the lane's Theorem T (row 1332, check 1335) in
  another form. New here: its reading as a gain fraction (kappa > (2/3) kappa_1)
  and the comparison with the two 2D engines (full rate for O(4), half for O(3)).
- P4 is strictly stronger than M1 and has no method yet; by the rule of check
  1677 it is not progress either. It is offered as the target of a method, not
  as a reduction.
- What I claim as new (ARGUED, unchecked): the diagnosis that of the three
  ingredients of the 2D engine only (a), the uniform soft move, is missing in 4D;
  the requirement list P1-P6 with its threshold; the universality constraint from
  G2, F4 and E8; the observation that the template needs a difference contraction
  and no explicit weak floor; and the leaf P-b as a cheap test that decides a
  dressed design before any hard work.

## 8. What this draft did not do

- No new theorem is proved here beyond the arithmetic of Section 4 and the
  remark on positive-definite crossing kernels (E1.c, ARGUED). Nothing here was
  checked by another model.
- No Lean was written or run and no numerical job was run. No code or data was
  needed, so nothing is under ym4d-crux-sketch-opus/.
- I did not read the OpenAI or SA Lean sources, the 2D papers, or Balaban's
  papers. Every statement about them rests on the lane's reading rows named in
  Section 2; those readings are unchecked unless a check is named.
- I did not re-read Theorem T's proof (row 1332) or rows 1033-1377 and 1383-1983
  beyond the RESULT lines cited. Some of those rows mention a stiffness; I did
  not find one that defines a dressed stiffness with a closure clause and a
  gain clause, but my search was by keyword.
- The free-particle count in Section 6 item 1 and all numerical constants are
  guides.

RESULT: Independent Opus skeleton (row 2044; author only, unchecked). Existence: CITED for SU(2) (SA release, replay row 1455) and claimed for every compact simple G (OpenAI Lean submission, row 692); leaf E2.c checks field content and group range against the Clay clauses. The gap is the whole open problem. Architecture from the 2D O(N) proofs, already conditional in the lane's Theorem T: band step M1 at weak bare coupling (the crux), ultraviolet carry M2 (open), positivity algebra M3 and the SU(2) Lean consumers M4 (PROVED). First estimate (arithmetic, PROVED): in 4D the band step may lose at most the power 3/2 of the correlation length (2 in 2D), so a stiffness iteration must gain more than two thirds of the one-loop rate per scale. Crux: a dressed, background-adapted stiffness on a conditioning-closed class (P4); smallest decisive leaf: a Gaussian gain test (P-b). No endpoint moved.
