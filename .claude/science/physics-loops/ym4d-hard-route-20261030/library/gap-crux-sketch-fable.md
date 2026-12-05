# Yang-Mills existence and mass gap: an independent proof skeleton (FINISH row 2043)

Status: complete draft, 2026-12-01. Written in stages; the last line is the
RESULT line. Checked by nobody. It grants no status.
Arithmetic check: `ym4d-crux-sketch-fable/check_sketch.py` (standard library;
parts A and B exact, part C a float guide; all pass).

Author: Claude (Fable 5.2), max reasoning, one pass, 2026-12-01.
Brief: `briefs/items/gap-crux-sketch.brief.txt` (row 2043). Other models write
their own drafts. I did not read any other `library/gap-crux-sketch-*.md`.

Labels used on every claim:

- PROVED (where): a complete proof exists at the named place. If the place is
  this file, the proof is written here in full.
- CITED (source): a statement on file or published, used only at the scope the
  source states. "CITED (row N; check M)" means: I read the RESULT text of
  FINISH row N and the verdict of check row M. I did not re-read the proof.
- KERNEL: CITED, and the source records a Lean kernel check.
- ARGUED: a derivation is given here. Nobody checked it.
- GUESSED: a belief with no derivation.
- GUIDE: a recalled or numerical fact. It steers. It carries no weight.
- OPEN: a leaf nobody has proved.

Nothing recalled and nothing numerical is load-bearing. An obstruction is used
only at the scope its check row gives.

## 0. Verdict and what this file adds

**The problem is not solved here.** No band endpoint moves. No new theorem is
claimed beyond three elementary identities (4.3), one elementary fact about
stalling (4.5) and one remark (Section 10).

What the file is:

1. One tree from the Jaffe-Witten statement down to leaves (Sections 1-6).
   Each leaf is PROVED, CITED, KERNEL or OPEN.
2. My judgement of which leaves are real, which are routine, and which parts
   of the current lane are off the path (Sections 7-9).
3. Five ranked open leaves, stated exactly (Section 9).

How independent it is. I wrote the tree from first principles, then compared it
with the record. Almost every node I reached is already on file, and I cite
the rows. Where my wording differs, the row's exact statement wins. Two runs
of related models are two samples, not a check (rule 12; `gap-skeleton-final.md`
rule 2). The points I did not find on file, under the greps named in
Section 11, are few: the reading of the crux as "more than two-thirds of
asymptotic freedom, as an inequality" (4.5), the split of the sign statement
into a kernel-proved trajectory sign and a group-blind monotonicity (4.8,
route C), the conformal-window twin (4.6), the consequences of "every compact
simple G" for the choice of consumer (Section 5), and the class twist
(Section 10).

**The verdict in one paragraph.** For G = SU(2) and the scalar field tr F^2,
the record holds a kernel-checked existence theorem (the Sussman-Alpoge
release, built on Balaban's method) and kernel-checked consumers that turn one
finite-volume estimate into a mass gap. What is missing for SU(2) is one
estimate at order-one coupling. I state it in three forms (4.5). I judge that
no known tool proves any of the three, and I say why (Section 8). For the full
statement two more leaves are open and not small: every compact simple G
(Section 5) and observables beyond tr F^2 (Section 6).

## 1. The target, exactly

Source: A. Jaffe and E. Witten, "Quantum Yang-Mills theory", the official
problem description of the Clay Mathematics Institute. I read the text on
2026-12-01 from claymath.org (the PDF is not in the repository). Quotations
are CITED from that text, Sections 3-5.

- The boxed problem: "Prove that for any compact simple gauge group G, a
  non-trivial quantum Yang-Mills theory exists on R^4 and has a mass gap
  Delta > 0. Existence includes establishing axiomatic properties at least as
  strong as those cited in [45, 35]." ([45] is Streater-Wightman, [35] is
  Osterwalder-Schrader.)
- The gap: "A quantum field theory has a mass gap Delta if H has no spectrum
  in the interval (0, Delta) for some Delta > 0. The supremum of such Delta is
  the mass m, and we require m < infinity."
- The vacuum: the axioms as they state them include "a vacuum vector ... that
  is unique up to a phase".
- What existence should mean: "one should define a quantum field theory (in
  the above sense) with local quantum field operators in correspondence with
  the gauge-invariant local polynomials in the curvature F and its covariant
  derivatives, such as Tr F_ij F_kl (x). Correlation functions of the quantum
  field operators should agree at short distances with the predictions of
  asymptotic freedom and perturbative renormalization theory". They add that
  the predictions "include among other things the existence of a stress tensor
  and an operator product expansion".

Three consequences for a skeleton (ARGUED):

- (T-a) "m < infinity" asks for spectrum above the vacuum. A theory with H = 0
  off the vacuum does not qualify. This is the lane's NT1 (`GOAL.md`).
- (T-b) The boxed sentence asks for the axioms. The paragraph before it asks
  for more: a field for each gauge-invariant local polynomial, and agreement
  with asymptotic freedom. A proof with one scalar field meets the boxed
  sentence in the narrow reading only. Section 6 keeps the wider reading as a
  separate leaf.
- (T-c) "Any compact simple G" includes groups with trivial centre (G_2, F_4,
  E_8). A proof whose engine is the centre (twists, flux sectors, vortices)
  cannot be the whole proof. Section 5.

**Theorem YM(G) (the target).** There are Schwinger functions on R^4 for a
non-empty set of gauge-invariant local fields of the Yang-Mills theory with
group G, with: (OS) temperedness with a growth bound, Euclidean invariance,
reflection positivity, symmetry, clustering; (NT) the theory is not Gaussian
and its short-distance two-point law is the asymptotically free one; (MG) the
reconstructed Hamiltonian has a unique vacuum and no spectrum in (0, Delta),
and has spectrum above Delta.

## 2. The tree at a glance

```
YM(G)
 |-- E  existence of limit Schwinger functions, with RP and symmetry      [SU(2), tr F^2: KERNEL]
 |-- R  O(4) invariance, growth bound, reconstruction (OS -> Wightman)    [SU(2), tr F^2: KERNEL]
 |-- N  non-triviality: non-Gaussian, short-distance law                  [SU(2), tr F^2: KERNEL]
 |-- M  mass gap and unique vacuum
 |    |-- M0  lattice decay at one physical rate -> continuum gap         [KERNEL]
 |    |-- M1  finite-size criterion: one seed -> lattice decay            [KERNEL]
 |    |-- M2  the seed as a thermodynamic integral                        [PROVED, elementary]
 |    |-- M3  two-leaf reduction: seed at all late cutoffs from
 |    |        (UV-RATE) and (IR-LOSSY)                                    [CITED row 1332; ARGUED here]
 |    |-- M4  THE CRUX, three forms:
 |         |-- A  (IR-LOSSY): a lossy seed bound at weak bare coupling     [OPEN]
 |         |-- B  hybrid: (WEAK-STEP-U) + (BAND) + (EXIT)                  [OPEN, OPEN, part CITED]
 |         |-- C  sign + rigidity: (SIGN) + (RIGID)                        [OPEN, OPEN]
 |    |-- M5  (UV-RATE): rate of convergence of the cutoff limit          [OPEN]
 |-- G  every compact simple group                                        [OPEN]
 |-- O  observables beyond tr F^2 (wider reading of the target)           [OPEN]
```

| Node | Statement in short | Standing | Where |
|---|---|---|---|
| E, R, N | Wilson SU(2), tr F^2: a subsequence limit with growth, O(4), symmetry, reality, RP, S_2 > 0, positive fourth cumulant, components with the full OS axioms | KERNEL (release of Sussman and Alpoge, with Claude and Codex; replay row 1455; meaning read in rows 1449, 1450, 1453) | Section 3 |
| M0 | `ExpClusters` gives `HasMassGap` and `HasUniqueVacuum` | KERNEL (lane chain, rows 1679, 1681 Part B, 1691 as the ledger records) | 4.1 |
| M1 | (PUR-io) or (CUB-SEED) at infinitely many cutoffs gives `ExpClusters` | KERNEL (`Offset.lean` L701, row 1679; Theorem CUB, row 1930, check 1932) | 4.2 |
| M2 | defect step = coupling integral of a finite-size plaquette shift | PROVED here (elementary; the derivative is the lane's Theorem D (f)) | 4.3 |
| M3 | exponent condition kappa < (3/2) kappa_1 | CITED (Theorem T, row 1332, author only); ARGUED again here | 4.4 |
| M4 | the order-one estimate | OPEN | 4.5-4.8 |
| M5 | (UNIV-K) in rate form | OPEN (rows 924, 925, 1454, 1557) | 4.4 |
| G | port of E, R, N, M to every compact simple G | OPEN | Section 5 |
| O | fields for the other local polynomials; stress tensor | OPEN | Section 6 |

## 3. Nodes E, R, N: existence, the axioms, non-triviality

**What is on file (KERNEL, at the scope of the rows named).** The Lean release
of Ethan Sussman and Levent Alpoge (with Claude and Codex), built on Balaban's
renormalisation group, proves `YangMills.wilson_subsequence` and
`su2_fixed_observable_continuum_limit` with the three standard axioms only
(kernel replay by the lead, row 1455). Their meaning, as read by rows 1449,
1450 and 1453:

- Group SU(2), Wilson action, every large odd blocking factor L.
- A bare coupling g_K chosen as the least root of a calibration (one tr F^2
  reference covariance at a fixed physical distance), with
  g_K^2 log(1/a_K) -> 3 pi^2/11. In the lane's units beta = g^(-2) and
  beta_K/(K log L) -> 11/(3 pi^2) (ledger W2).
- A subsequence K_j and one limit S of the centred tr F^2 moments on separated
  smooth tests, infinite volume first.
- For S: growth bound, O(4) invariance, permutation symmetry, reality,
  reflection positivity, S_2 > 0, a positive fourth cumulant, and a
  decomposition into components with the full Osterwalder-Schrader axioms and
  spatial clustering without a rate. Per component: ker H = C Omega and a
  short-distance two-point law.

So for G = SU(2) and the field tr F^2, nodes E, R and N are KERNEL. I did not
replay the release and I did not read its proofs.

**What the release does not give (CITED rows 1449, 1454, 1464, 1467).**

- No mass gap and no uniqueness of the vacuum of S.
- No rate. The limit is taken by compactness along a subsequence (row 1454).
  The limit theory is not shown to be unique.
- No step at order-one coupling. Every coupling the release controls has
  beta above an existential floor y_F > 2^2800 (rows 1464, 1467).
- One group and one scalar field.

**Leaf E-uniq (OPEN; not needed for the boxed statement).** The limit S does
not depend on the subsequence, on L, or on the calibration distance. It
follows from (UV-RATE) of 4.4 for the functionals that (UV-RATE) covers. I
list it because a unique limit makes "the" Yang-Mills theory an object, and
because the same estimate is needed in 4.4.

## 4. Node M: the mass gap

Notation. a_K = L^(-K) is the spacing at cutoff K. beta_K is the calibrated
coupling. kappa_1 is the one-loop size exponent: L^K = exp(kappa_1 beta_K
(1 + o(1))), so kappa_1 = 3 pi^2/11 for SU(2) (from ledger W2). Z(beta; n) is
the Wilson partition function of the periodic n^4 torus, with weight
exp(-beta (1 - (1/2) tr U_p)) and normalised Haar measure.

### 4.1 M0: from lattice decay to the continuum gap (KERNEL)

Definition (`lean/gapchain/GapChain/Stage0.lean` L228, read today).
`ExpClusters L K nu m`: for every positive span Z of separated tr F^2 tuples,
for infinitely many j there is C with latticeU(nu_j, Z, t) <= C exp(-m t) at
all odd-grid times t. Here latticeU is the reflected truncated autocorrelation
in the infinite-volume lattice state nu_j at cutoff K_j.

In words (ARGUED): at infinitely many cutoffs the lattice transfer operator
has no spectrum in (exp(-m a), 1) on the sector that the tr F^2 tests
generate. C may depend on the cutoff and on Z. Only the rate m is uniform, and
it is a rate in physical units.

Consumer (KERNEL; crux card Section 1; rows 1679, 1681 Part B): `ExpClusters`
at rate m gives `HasMassGap` at rate m and `HasUniqueVacuum` for the centred
limit. I did not read the Stage 2 proof.

So the gap clause of YM(SU(2)) is one lattice statement:

**(LMG)** There is m > 0 such that, for infinitely many K, the infinite-volume
Wilson state at beta_K has transfer gap at least m a_K on the tr F^2 sector.

(LMG) is the target in lattice words. It restates; it is not progress.

### 4.2 M1: finite-size criteria (KERNEL)

Three consumers are on file. Each turns a statement on finite periodic boxes
into `ExpClusters`.

| Consumer | Hypothesis, at infinitely many calibrated cutoffs | Where |
|---|---|---|
| Theorem S, SH | a seed S(n; (2n)^3) below 1/5041 (other thresholds for other shapes) on one cube | rows 698, 699, 705, 707; `wilson_theoremS` KERNEL rows 1508, 1525 |
| (PUR-io) | purity of the neutral thermal state at time side/512 at least 457/625, at one physical side | `Offset.lean` L701, row 1679; card Section 1 |
| (CUB-SEED) | q^4 log Z(N^4) - log Z((qN)^4) <= (q - 1)/81 on two untwisted cubic tori, N = n_0 L^K, q >= 256, n_0 even | Theorem CUB, row 1930; check 1932 HOLDS WITH CORRECTION |

**My choice: (CUB-SEED) is the consumer to aim at** (ARGUED). Reasons:

1. It reads only partition functions of untwisted cubic tori. It uses no
   centre, no twist and no neutral projection. So it is the only one of the
   three that can serve a group with trivial centre (Section 5).
2. It is annealed. No boundary pin and no worst-case end appears.
3. It has no thin direction. The purity at aspect 512 is, for a large box, the
   thermal pressure p/T^4 at T = 512/side times 512^3 (the reading of rows
   1672 and 1832; GUIDE values there). A road in box size at that aspect
   passes the deconfinement temperature, where SU(2) on a slab is critical
   (filter K6 of `gap-skeleton-final.md`, recalled there). On the cubic torus
   no direction is thin, so the road in box size does not approach a
   thermodynamic transition (ARGUED).

Cost on file (row 1930, ARGUED there): the untwisted sum holds all flux
sectors, so (CUB-SEED) also needs a positive torelon energy, and a larger n_0.

All three hypotheses are deep-infrared statements: they need box sides of many
correlation lengths (row 1672 estimates m l of about 12,000 for the purity
form; GUESSED there). A finite-size criterion cannot be met in a box smaller
than the correlation length (ARGUED: in such a box the data of a gapped theory
are close to those of a massless one, and a valid criterion must reject the
massless one).

### 4.3 M2: the cubic defect as a thermodynamic integral (PROVED, elementary)

Let u_n(beta) be the mean of 1 - (1/2) tr U_p over the plaquettes of the n^4
torus, in the Wilson law at beta. For an integer q >= 2 put

    D_q(beta, n) = q^4 log Z(beta; n) - log Z(beta; q n).

**(I0)** D_q(0, n) = 0. Proof: Z(0; n) = 1 for every n.

**(I1)** d/d beta D_q(beta, n) = 6 (q n)^4 [u_(qn)(beta) - u_n(beta)].
Proof: an n^4 torus has 6 n^4 plaquettes, and d/d beta log Z(beta; n) =
- 6 n^4 u_n(beta). Insert this twice.

**(I2)** Put Phi_K(l) = D_q(beta_K, l L^K) for a physical side l. Then

    Phi_K(L l) - Phi_(K+1)(l) = - integral from beta_K to beta_(K+1) of I_q(b, n') db,
    I_q(b, n) = 6 (q n)^4 [u_(qn)(b) - u_n(b)],   n' = l L^(K+1).

Proof: both terms on the left are D_q at the same lattice size n'. Apply (I1).

(I1) is the lane's Theorem D (f) (rows 697, 699; the same derivative is noted
in `gap-crux-exercise4-check-opus.md`). (I2) is the form I use. CITED also:
D_q >= 0 (reflection positivity in each direction; Theorems D and CP, rows
697, 699, 1930).

Reading (ARGUED). I_q is the lattice form of an interaction measure for the
cubic torus. (CUB-SEED) says Phi_K(l) <= (q - 1)/81. Identity (I2) splits the
step of Phi in physical size into two signs:

- the sign of beta_(K+1) - beta_K. This is asymptotic freedom, and it is
  KERNEL in the release (ledger W2).
- the sign of I_q at fixed lattice size. This is a monotonicity in the bare
  coupling. It is on file as (MONO-Delta) (row 720, `gap-phys-seed.md`, Q2'
  and Q4). It is OPEN.

So the selective input (group and dimension) can enter through the trajectory
alone. The missing estimate itself may be blind to the group. I use this in
4.8, route C.

### 4.4 M3: the two-leaf reduction and the exponent condition

This is the lane's Theorem T (row 1332, author only; hypotheses not compared
line by line here). I re-derive its arithmetic because the whole skeleton
rests on it.

**Hypothesis (UV-RATE).** There are an index k_T, a constant C_U and, for
every K >= k_T, a law rho_K of block fields on the lattice of spacing
L^(-k_T), obtained from the Wilson law at cutoff K by exact (probability
kernel) block steps, such that for every admissible physical side l:

- (U1) Phi_K(l) = F_l(rho_K) for one functional F_l that does not depend on K.
  (ARGUED: exact block steps preserve every torus partition function; compare
  the exact carry of row 1751 (X3), check 1752.)
- (U2) |F_l(rho_(K+1)) - F_l(rho_K)| <= C_U (l L^(k_T))^4 L^(-2 (K - k_T)).

(U2) is (UNIV-K) in rate form (rows 924, 925, 1386, 1454, 1557). It is OPEN.
It is a statement about the weak-coupling flow only: the two cutoffs are
compared at a scale where the coupling is still above the floor. The factor
(l L^(k_T))^4 is the number of sites; it is the trivial price of a comparison
that knows nothing about the infrared.

**Hypothesis (IR-LOSSY).** There are kappa < (3/2) kappa_1 and delta > 0 such
that, for infinitely many K, D_q(beta_K, N) <= delta/2 for some admissible
N <= exp(kappa beta_K).

**Proposition 2L (ARGUED).** (UV-RATE) and (IR-LOSSY) give one physical side
l_* and K_ref with Phi_K(l_*) <= delta for every K >= K_ref. With
delta = (q - 1)/81 this is (CUB-SEED) at every late cutoff.

Derivation. Take K_ref from (IR-LOSSY), large, with its N. Put l_* = N
L^(-K_ref). Sum (U2) over K >= K_ref:

    Phi_K(l_*) <= delta/2 + C' N^4 L^(-6 (K_ref - k_T)).

For every eps > 0 and K_ref large, N <= L^(K_ref (kappa/kappa_1 + eps)). The
exponent of L per unit of K_ref is 4 (kappa/kappa_1 + eps) - 6. It is negative
for small eps exactly when kappa/kappa_1 < 3/2. Then the second term is below
delta/2 for K_ref large.

In dimension d the same count gives kappa/kappa_1 < (d + 2)/d
(`ym4d-crux-sketch-fable/check_sketch.py`, part A, exact).

Four remarks.

1. **The infinite family is not the difficulty** (ARGUED). Once C_U and k_T
   are fixed, (IR-LOSSY) is needed at one K_ref beyond a threshold. That is a
   single statement about one finite lattice system. It is far too large to
   compute, since beta there exceeds 2^2800, but the logic is finite.
2. **The infrared input may be lossy.** The seed may appear at a size up to
   exp(kappa beta) with kappa up to 3/2 of the true exponent.
3. **"Two-thirds of asymptotic freedom."** Suppose a scale-step inequality for
   a defect-like quantity holds at every coupling and captures a fraction f of
   the one-loop gain. Then the seed size is at most exp((kappa_1/f) beta), and
   f > 2/3 is enough (ARGUED at the level of this count; no such inequality is
   on file). GUIDE, recalled: the one-loop coefficient is 11/3 = 4 - 1/3 in
   units of C_2/(16 pi^2), a paramagnetic part minus a diamagnetic part. An
   inequality that keeps the paramagnetic part and loses up to 11/9 units
   still passes.
4. **The solved twin has this shape** (CITED rows 1007, 1009, 1010; readings
   of unrefereed preprints of OpenAI, and of Ding, Huang and Yang,
   arXiv:2611.04908; unchecked). In the two-dimensional O(3) continuum paper
   the order-one band is crossed once, by a lossy mixing bound X(beta) =
   C exp((4 pi - eta) beta) at one reference cutoff. The renormalisation
   group only carries the box to finer cutoffs, "linked by the exponent
   condition (8.3)" (row 1010). My inference, not read in the source: the
   count above gives the threshold 2 kappa_1 at d = 2, which is 4 pi for
   O(3), and 4 pi - eta sits just below it.

### 4.5 M4: the crux, in three forms

Each form, with the nodes above, gives the gap clause for SU(2). No form is
proved. The forms are not equivalent to each other as stated; each is
sufficient.

**Form A (one exact, lossy estimate).** (IR-LOSSY) of 4.4, with (UV-RATE).
This is the shape of the two-dimensional proofs. It asks for an inequality
that holds at every weak bare coupling, and it never uses the weak-coupling
expansion for the infrared step.

**Form B (hybrid).** Three leaves, all for the cubic defect Phi_K:

- (WEAK-STEP-U): a signed step, uniform in the cutoff, while the box coupling
  is below a fixed gamma. On file as the sufficient condition (6) of row 2032
  (check 2034), reduced in row 2035 (unchecked) to one named input, the
  interacting susceptibility comparison, and to (WRAP-H) (rows 1934-1936,
  which need the account's open CA-II Proposition 8.6).
- (BAND): there is J, the same for every late cutoff, such that a level
  Phi <= D_0 at the last weak side l_gamma gives Phi <= (q - 1)/81 at the
  side L^J l_gamma. This is the crux in K-free form, (EB-cub) of row 1930.
- (EXIT): no separate leaf. Row 1957 with check 1964 shows that entry into
  the effective-action ball of rows 1912 and 1916 carries no information by
  itself. The exit is part of (BAND).

Form B does not need (UV-RATE), and it gives the sharp exponent. It needs the
weak step to be uniform in K, which is the same kind of statement.

**Form C (a sign and a non-degeneracy).**

- (SIGN): I_q(b, n) >= 0 for every K >= K_0, every b in [beta_K, beta_(K+1)]
  and n = l L^(K+1), for every physical side l >= l_w. This is (MONO-Delta)
  of row 720 on the window of the trajectory only.
- (RIGID): no uniformly recurrent critical element in the limit set of the
  trajectory. This is (LIOU) of rows 1017, 1019 and 1024.

What (SIGN) gives, by (I2) (PROVED given (SIGN)): Phi_K(L l) <= Phi_(K+1)(l),
so Phi_K(L^j l_w) <= Phi_(K+j)(l_w) for every j. With a bound on Phi_K(l_w)
that is uniform in K (named (SV1) in row 1058; I did not read its result),
the defect is bounded at every larger physical side, uniformly in the cutoff.
That is the content of (BDD-Delta) (ARGUED; the exact definition is in
`gap-dichotomy.md` and was not compared line by line).

What (RIGID) then means (ARGUED, with one caveat). By Theorem CR (row 1017;
check 1019, same provider; row 1024 notes that the cross-provider check of
the theorems under it was never run) the seed holds exactly when (BDD-Delta)
holds and no recurrent critical element exists, and no rate is needed. Under
(SIGN) a stalled element has the integral of I_q equal to zero over every
step. So it is a limit object whose interaction measure vanishes at every
scale: a scale-invariant theory with a defect in a fixed window. The caveat:
this uses that Phi_(K+1)(l) - Phi_K(l) tends to zero along the limit, a
cutoff-continuity that Theorem CR does not assume.

So form C says what is missing in the fewest words: **the cubic defect is a
Lyapunov function of the flow, and the flow has no fixed point between the
ultraviolet and the gap.** It is the cleanest statement. It is not a likely
route: row 1017 proves that rigidity fails in every soft form at the level
of the scalar torus data, and I have no mechanism for it.

One exact fact about stalling (PROVED here, elementary). For fixed n and q,
D_q(., n) is real analytic on the real line, because Z(.; n) and Z(.; qn) are
entire and positive on the real line. So if I_q(b, n) = 0 for all b in an
interval, then D_q(., n) is constant, and by (I0) it is zero. At a finite
cutoff the defect cannot stall exactly. (RIGID) asks for the uniform,
quantitative version. Analytic continuation in beta does not supply it
(ARGUED: a two-constants bound moves smallness of the derivative only over a
distance of the order of the width of the zero-free strip, and the plateau of
a nearly conformal regime is consistent with that).

### 4.6 What any engine for the crux must be

Each requirement names the row that forces it, at that row's checked scope.

| # | Requirement | Basis |
|---|---|---|
| R1 | Annealed: prefer statements with no supremum over boundary pins or over ends. This is a judgement, not a theorem that every worst-case criterion fails. | The uniform forms tried so far failed, each at its own scope. Row 1011, Propositions B and B' (kept by the astra check of 2026-11-16): the pin supremum of the stiffness is invariant under site-wise colour rotation of the twist. Check 1983 as narrowed by check 2025 (L1): excluded are the layer bound 3 - beta sigma(R) and edge criteria with c <= 3, at every beta > 1 on large tori. Row 2028 (unchecked), scope fixed by row 2033: hypothesis (a) of Theorem G-BN fails at beta >= 2^23 in the round metric, with worst ends, at N = 1. |
| R2 | Exact at order-one coupling, or sign-only. | Ledger Section 4: no proved step on either side enters the band; the release floor is existential. |
| R3 | It reads the Wilson weight, not only locality, positivity, reflection positivity and gauge symmetry. | Rows 1953 and 1958: a two-Wilson weight with the same structure has two coexisting Gibbs states at every large head slope. Rows 1948 and 1952: a TWIN-variant family fails the cubic entry at its transition. |
| R4 | It need not read the group. The trajectory does (4.3). | Ledger W2 (KERNEL). ARGUED. |
| R5 | It fails for a massless sector with the same trajectory sign. | GUIDE, recalled: SU(N) with many massless flavours is asymptotically free and believed conformal in the infrared. The fermion determinant changes the measure, so a pure-gauge proof need not cover it. A proof whose every step survives the determinant is wrong. I did not find this twin in the FINISH rows. |
| R6 | It uses positivity of the measure in the band. | GUIDE, recalled: the two-dimensional O(3) model at theta = pi has the same perturbation theory and is believed massless. So perturbative data and symmetry cannot decide. |
| R7 | It may be lossy: a fraction above 2/3 of the one-loop gain (form A), or no rate (form C). | 4.4, 4.5. |

Twins on file that test a candidate (guides, not gates, per checks 2022 and
2026): weak four-dimensional compact U(1), five-dimensional SU(2), the spin
model of rows 1944 and 1946, the narrow-well TWIN.

### 4.7 Why the solved two-dimensional twin does not transfer (my reading)

CITED rows 1007, 1009, 1010, 1011, 1016; the argument below is ARGUED.

The two-dimensional engine of the OpenAI preprints is a pinned-cell stiffness
iteration. It needs a twist that is (i) a symmetry of the model when it is
constant, (ii) continuous, (iii) non-central, so that two twists have a
bracket. A local rotation of O(N) spins has all three. The Ward identity for
the twist has a bracket term. The bracket lowers the class bound at every
coupling, for the supremum over all pins.

In a gauge theory a symmetry that acts on gauge-invariant observables and has
a gradient cost when twisted locally is a one-form symmetry. One-form
symmetries are abelian. The lattice form is Lemma CEN+ of row 1016: every
trace-preserving family of single-link maps is a gauge transformation times a
closed Z_2 field (its check was queued there; I did not see a verdict). Row
1011 says it in one line: compact U(1) has the twist with zero gain, SU(2)
has the bracket with no twist.

The non-abelian structure of a gauge theory sits in the redundancy, not in a
symmetry. A local gauge rotation costs nothing in the bulk. It costs only
against pins, and on rough pins that cost is of first order and not small.
I re-derived this for the temporal Wilson-line field of a slab (the relative
end gauge of row 2005): its stiffness is the covariant Laplacian of the pinned
slice, and a constant non-central rotation is not free unless the pin is
reducible (ARGUED; the same wall as Proposition B of row 1011).

The loop-soup engine of Ding, Huang and Yang needs an energy that is quadratic
in the spins and copies that can be exchanged (row 1007, A(5)). The Wilson
weight is quadratic only layer by layer, in an SO(4) connection, and the
holonomy signs destroy the positive representation.

Consequence: an engine of the two-dimensional kind needs dressed moves (row
1380), which is a renormalisation step at order-one coupling, which is (BAND).
The two-dimensional proofs show that the band can be crossed without a small
parameter. They do not show how to do it for a gauge field.

### 4.8 Routes, and the leaves each one leaves open

| Route | Leaves | Provable in kind? |
|---|---|---|
| A, exact and lossy | (UV-RATE); (IR-LOSSY) | (UV-RATE): yes, it is a weak-coupling statement. (IR-LOSSY): no candidate with a first lemma. |
| B, hybrid | (WEAK-STEP-U); (BAND) | (WEAK-STEP-U): yes, given the account's open Proposition 8.6. (BAND): no. |
| C, sign and rigidity | (SIGN); (RIGID) | (SIGN): in the weak zone it is a one-loop statement; in the band no. (RIGID): no. |

Every route has exactly one leaf that nobody knows how to attack, and it is
the same fact in three variables. I do not claim otherwise.

What I would do, in order (a judgement):

1. Prove (UV-RATE). It is the only open leaf on a gap route that is a
   weak-coupling theorem. It also gives a unique limit (leaf E-uniq). Without
   it, even a complete infrared theorem at each fixed coupling does not reach
   the continuum along route A.
2. Close (WEAK-STEP-U) for the cubic defect. Rows 2032 and 2035 have it down
   to one named input and (WRAP-H).
3. Spend no proof row on the band until a candidate passes R1-R7 on paper
   with its first estimate written out. This is the lane's own rule of
   2026-11-22 and of the crux card; I agree with it.
4. Look for the candidate among annealed, exact statements about the cubic
   defect, where the selective sign is already supplied by the trajectory.
   Concretely, the smallest open statement I can write is (SIGN) at one step:
   for one fixed physical side l in the band and all late K, the mean
   plaquette on the torus of side q n is at least the mean plaquette on the
   torus of side n, at every coupling between beta_K and beta_(K+1). It is a
   comparison of one local expectation on two periodic boxes. A Monte Carlo
   run can refute it and cannot prove it.

## 5. Node G: every compact simple group

The record is about SU(2). The target is every compact simple G. Nothing in
this section is proved. It says what changes and what does not.

**5.1 What carries over, and what does not (ARGUED unless marked).**

- (G-a) The lattice model. For a faithful unitary representation rho of
  dimension d_rho, take the weight exp(-beta (1 - Re chi_rho(U_p)/d_rho)).
  It is a positive-type class function for beta >= 0, because products of
  characters decompose with non-negative multiplicities. So link reflection
  positivity and a positive transfer operator hold as for SU(2) (ARGUED: the
  standard argument; the lane's Lean has it for SU(2) only).
- (G-b) The trajectory. With tr_rho(T^a T^b) = T_rho delta^(ab), the naive
  continuum limit gives beta = d_rho/(T_rho g^2). With the one-loop
  coefficient b_0 = 11 C_2(G)/(48 pi^2) (GUIDE, textbook value, recalled), the
  slope is beta_K/(K log L) -> 11 C_2(G) d_rho/(24 pi^2 T_rho). For SU(2) this
  is 11/(3 pi^2), the release's value; for SU(N) it is 11 N^2/(12 pi^2)
  (script part B, exact arithmetic on the recalled inputs). The sign is the
  same for every simple G.
- (G-c) The consumers. Theorem S, the chessboard steps and Theorem CUB use a
  positive transfer operator and the torus structure only. Theorem DOB of row
  708 is already stated for every compact group (ledger S4). The Lean chain is
  written for SU(2).
- (G-d) The centre. G_2, F_4 and E_8 have trivial centre. For them there are
  no twists, no flux sectors and no neutral projection. A consumer or an
  engine that reads the centre has no meaning there. (CUB-SEED) and
  `ExpClusters` are centre-blind, and so are forms A and C of the crux.
- (G-e) The mechanism. GUIDE, recalled: for G_2 the Wilson loop is believed to
  obey a perimeter law (gluons screen every charge), and a gap is still
  expected. So the gap that the target asks for is not the confinement of
  flux. A proof of the gap through vortex condensation or an area law is at
  best a proof for the groups with a centre.
- (G-f) The bare strong zone. GUIDE, recalled Monte Carlo: for SU(N) with N of
  5 or more the Wilson action has a first-order bulk transition at order-one
  beta. At such a point two Gibbs states coexist. Then a strong-coupling
  theorem at bare beta is not connected to the trajectory. Only statements at
  trajectory couplings, and for blocked actions, can be general.

**5.2 Leaves.**

- **G1 (OPEN).** Nodes E, R, N for every compact simple G: the release ported
  from SU(2). First unit of work: a list of the SU(2)-specific steps of the
  release and of the account. Classes I expect (GUESSED, from the rows I
  read): quaternion formulas for averages and kernels (the contour mean and
  the von Mises-Fisher kernel of row 1468); Bessel-function character
  coefficients in the transfer operator; zero-mode counts of flat connections
  (row 1030 counts 6 and 12 for SU(2)). I did not check for which groups
  Balaban's papers and the account state their theorems.
- **G2 (OPEN, routine in kind).** The consumer chain M0-M1 for general G, in
  the centre-blind form.
- **G3 (OPEN).** The crux for general G. By R4 the same group-blind estimate
  would serve every G, with the slope of (G-b).

I know no reduction of one group to another (GUESSED: none exists at the
level of the gap).

## 6. Node O: observables beyond tr F^2

The release gives the scalar tr F^2 hierarchy (rows 1449, 1450). I did not
check whether its class contains the tensor components. The text of Jaffe and
Witten asks for more (Section 1, T-b). Leaves, all OPEN:

- **O1.** Fields for the other gauge-invariant local polynomials of dimension
  four, Tr F_ij F_kl, with their renormalisation and mixing.
- **O2.** A stress tensor: a symmetric conserved tensor field whose integrals
  generate the translations. A lattice has no exact translation Ward
  identity, so this needs a renormalised lattice definition and a proof that
  the limit is conserved. I judge it the hardest part of node O (GUESSED).
- **O3.** Polynomials with covariant derivatives and higher dimension, and an
  operator product expansion with the asymptotically free coefficients.
- **O4 (ARGUED, not a new estimate).** The gap for the wider algebra. The
  finite-size criteria of 4.2 are statements about the full transfer operator
  of the periodic box, flux sectors included (Theorem S, ledger S1). So the
  lattice gap they give is a gap on the whole gauge-invariant lattice space.
  Each new field then inherits the gap once it exists as a limit of local
  lattice observables. `ExpClusters` as formalised quantifies over tr F^2
  tests only, so the Lean statement would need the wider test class.
- **O5 (KERNEL for tr F^2).** "m < infinity": the release gives S_2 > 0 and a
  short-distance two-point law per component, so H is not zero off the vacuum.

In the narrow reading of the boxed sentence, node O is closed by one scalar
field. In the reading of the paragraph before it, O1-O3 are part of the
problem. The owner decides which reading the lane claims.

## 7. What I judge wrong or off the path in the current approach

These are judgements. Each names the row that I rely on.

1. **The bare strong endpoint is not on the path.** The fixed-coupling Wilson
   edge moved from 0.36 to 123/250 (rows 836 to 2017). No consumer reads bare
   beta below the release floor, and check 2017 says so ("fixed-coupling exits
   in bare Wilson units, not calibrated trajectory admission"). By (G-f) the
   bare strong zone may not even be connected to the trajectory for other
   groups. Only the effective-action exit matters, and row 1957 with check
   1964 shows that its entry is the crux again. I would stop bare-edge rows.
2. **The two ends cannot meet by certificates.** The weak end is existential
   and above 2^2800 (rows 1464, 1467). No finite certificate spans from there
   to order one. A certificate becomes useful only after an inequality that is
   exact in the band exists. I would run explicit-constant weak rows only where
   they serve (WEAK-STEP-U).
3. **The thin box.** The purity target at aspect 512 routes the box-size
   coordinate through the deconfinement temperature (4.2). The cubic consumer
   of row 1930 removes this. I would state every new band row for the cubic
   defect.
4. **Worst-case hypotheses.** Each uniform-over-ends or uniform-over-pins form
   has failed at its scope (R1). The slab tools of rows 2005, 2033 and 2039
   are kernel-general, and that is the right property for an exit. But a
   contraction criterion holds only when the kernel already mixes; it has no
   source of gain in the band (ARGUED; row 2033 itself records that (H-typ)
   has the content of the crux). I would keep them as exit tools and not
   expect an engine from them.
5. **The carry is under-weighted.** (UV-RATE) is a weak-coupling theorem in
   Balaban's regime. It is provable in kind, it is needed by route A, and it
   upgrades the existence theorem from a subsequence to a limit. I would rank
   it with the crux.
6. **What is right.** I found no error in the architecture consumer, carry,
   band. The rule that an equivalent statement is not progress, the rule that
   twins are guides, and the rule of a guide run before a proof attack are
   the right rules.

## 8. The real difficulty

One estimate at order-one coupling, with these properties together:

- It is about a regime with no small parameter. Between the scale where the
  release ends and the correlation length the coupling is of order one, and
  both expansions fail there.
- Every exact tool on file is blind there. Reflection positivity, chessboard
  bounds, Gaussian domination, the transfer operator, convexity and the
  doubling identities hold for compact U(1), for five dimensions, and for
  weights with a first-order transition (R3). They cannot decide.
- The tool that decided in two dimensions does not exist for a gauge field.
  It needs a continuous, non-central symmetry to twist. The symmetries of a
  gauge theory that act on observables are one-form symmetries, and they are
  abelian. The non-abelian structure is in the redundancy (4.7).
- The fact to be proved is not structural. A lattice weight with the same
  locality, positivity and symmetry can have a transition. So the proof must
  read the weight, or the trajectory, in a quantitative way, at order-one
  coupling. In continuum words: the flow from the asymptotically free fixed
  point has no other fixed point before the gap. No known inequality sees
  that, and perturbation theory at any finite order cannot (R5, R6).

This is one difficulty, not several. The infinite family of cutoffs is not
part of it (4.4, remark 1). Sharp constants are not part of it (4.4, remarks
2 and 3). The centre is not part of it (Section 5). Existence for SU(2) and
tr F^2 is not part of it (Section 3).

A second difficulty is of a different kind: size. The existence side is one
kernel-checked theorem for one group and one field, with existential
constants. Nodes G and O, and leaf (UV-RATE), are large pieces of work of a
known kind.

## 9. Open leaves, ranked

Rank is by what a proof would move, then by whether a proof is possible in
kind today.

| # | Leaf | Exact statement | Gives | Kind | First unit of work |
|---|---|---|---|---|---|
| 1 | (BAND), equivalently (IR-LOSSY) or (SIGN)+(RIGID) | 4.5 | the gap clause for SU(2), with leaf 2 or 3 | no method known | none until a candidate passes R1-R7; then a guide run of (SIGN) at one step (4.8, item 4) |
| 2 | (UV-RATE) = (UNIV-K) in rate form | 4.4 (U1), (U2): an integrated comparison of the two endpoint laws at one terminal scale, error C_U (sites) L^(-2 (K - k_T)) | route A; a unique limit; cutoff-continuity for form C | weak-coupling theorem; open statements of the account behind it (rows 924, 925, 1557) | the per-cell one-family bound of row 1557 and the named remainder of check 1422 |
| 3 | (WEAK-STEP-U) | 4.5, form B; row 2032 (6) at every calibrated cutoff | route B up to the band; (SIGN) in the weak zone | weak-coupling theorem; needs (WRAP-H), hence CA-II Proposition 8.6 | row 2035's susceptibility comparison; guide row 2041 |
| 4 | G1 | nodes E, R, N for every compact simple G | the clause "any compact simple G" on the existence side | port of a kernel-checked proof | the list of SU(2)-specific steps |
| 5 | O1-O3 | fields for the other local polynomials; a stress tensor | the wider reading of "exists" | constructive field theory of composite operators | decide the reading; then the tensor components of tr F F |
| 6 | (SIGN) alone | 4.5, form C | (BDD-Delta), by (I2) | one-loop in the weak zone; open in the band | the one-step comparison of 4.8, item 4 |
| 7 | G2 | the consumer chain for general G, centre-blind | node M for every G, given the crux | routine in kind | restate Theorem CUB for a general positive-type weight |

Leaves 2, 3, 4, 5 and 7 are independent of leaf 1 and of each other, except
that leaf 3 and leaf 2 read the same open statements of the account. Leaf 6
is a part of leaf 1.

## 10. A side object: class twists (not a reduction)

I did not find this object on file (Section 11). It does not move the crux.
I record it because it is a continuous, gauge-invariant family that ends at
the centre twist, and the lane has looked for such a family.

Definition. For theta in [0, pi] let sigma_theta be the invariant probability
measure on the conjugacy class of SU(2) with class angle theta. For a class
function f put T_theta f = f * sigma_theta, that is
(T_theta f)(U) = integral over g of f(U g h g^(-1)) with h of class angle
theta.

Facts (PROVED, standard; each is one line from Schur orthogonality).

- If f = sum_j c_j chi_j then T_theta f = sum_j c_j phi_j(theta) chi_j, with
  phi_j(theta) = sin((2j+1) theta)/((2j+1) sin theta).
- T_0 is the identity. T_pi is the centre flip f(U) -> f(-U), since
  phi_j(pi) = (-1)^(2j). So theta -> T_theta joins "no twist" to "centre
  twist" through gauge-invariant weights.
- For the Wilson weight exp(beta cos alpha) at class angle alpha:
  (T_theta f)(alpha) = exp(beta cos alpha cos theta) sinh(x)/x with
  x = beta sin alpha sin theta.
- For small theta, phi_j(theta) = 1 - (2/3) j (j+1) theta^2 + O(theta^4): a
  small class twist is a short heat flow on the group.

Script part C checks the three formulas numerically (floats; a guide for
typing errors, not a proof step).

Remark (ARGUED; not checked). Take an even periodic torus and the plaquettes
P of a centre stack; they all cross one reflection hyperplane. Put class
twists with angles theta_p on them. Then

    Z[theta]/Z = sum over labels (j_p) of W((j_p)) times the product of phi_(j_p)(theta_p),

where W is a probability measure on the labels: W((j_p)) is Z^(-1) times the
integral with the weight of each p in P replaced by c_(j_p) chi_(j_p)(U_p).
W >= 0 by reflection positivity, because each replaced weight is still a
positive combination of terms F times the reflection of F. At theta = pi on
the whole stack this is the known statement that the twist ratio is the mean
parity of the electric flux through the stack. For general theta it says that
the class-twist response is a positive-definite function on a product of
copies of the class hypergroup of SU(2); in particular |Z[theta]| <= Z.

Why it is not an engine (ARGUED). Class twists at different plaquettes have
independent colour axes. Many small class twists compose to heat smoothing,
never to the centre element. So a centre twist cannot be spread into small
class twists, and the family gives no thick-vortex inequality. A use for it
would need a relation between the parity of the flux and its Casimir under
W, and I have none.

## 11. What I read, what I did not, and the greps behind "not on file"

Read in full: the brief; `GOAL.md`; `library/gap-purity-crux-card.md`;
`library/gap-band-ledger-opus.md` with its updates; rule 12 of `FINISH.md`;
`library/gap-skeleton-final.md` Sections 0-9;
`library/prior/gap-2don-proofs-read-opus.md` to its Step 6 header;
`lean/gapchain/GapChain/Stage0.lean` L140-L290; the Jaffe-Witten text,
Sections 3-6.

Read as RESULT text only (not the notes, not the proofs): FINISH rows 924,
925, 1007-1012, 1017-1032, 1058, 1332, 1378-1380, 1440-1470, 1643, 1672, 1679,
1681, 1751, 1832, 1930, 1932, and 1984-2043.

Not read: `library/t0-skeleton.md`, `gap-crux-skeleton-max.md`,
`gap-univk-skeleton.md`, `gap-citation-pass-opus.md` and the `gap-obscheck-*`
files (I used the scopes as the ledger and the card quote them); the Lean
release; every proof. No Lean was run. No Monte Carlo was run.

Literature. I fetched one document, the Clay problem description. Every other
statement about published work is either CITED from a lane row that read the
source, or marked GUIDE and recalled. No recalled statement is load-bearing.

Greps of `FINISH.md` and `library/` behind the words "not on file" (counts of
FINISH lines and of library files): "orbital measure" 0 and 0; "hypergroup" 0
and 0; "class twist" 0 and 2; "two-thirds" or "2/3 of" 0 and 4; "conformal
window" 0 and 10; "LaSalle" 0 and 0. A count of zero shows only that the
words are absent. The lane holds about 1,800 files and I read few of them; a
related statement under another name is likely for most of my points, and I
found several during the pass ((MONO-Delta), Theorem T, Theorem CR, the
operator-Jensen idea B9 of row 1032, the thin twisted torus of row 676).

Credits. Balaban for the renormalisation group that the existence theorem
rests on. Ethan Sussman and Levent Alpoge, with Claude and Codex, for the
account and the Lean release. OpenAI, and Ding, Huang and Yang, for the
two-dimensional proofs as read by rows 1007, 1009 and 1010. The lane's rows
are cited by number where used.

Judgements, in one place (Sections 7 and 8): aim every band row at the cubic
defect; rank (UV-RATE) with the crux; stop bare strong-edge rows; expect no
engine from worst-case or contraction criteria. The real difficulty is one
annealed, exact, non-structural estimate at order-one coupling. The
two-dimensional engine has no gauge analogue, because the symmetries of a gauge
theory that can be twisted are abelian one-form symmetries.

RESULT: NOT SOLVED; no band endpoint moved. Independent skeleton written. For SU(2) and tr F^2 everything is kernel-checked on file except one leaf with no known method, the order-one band, given in three sufficient forms: (IR-LOSSY) with (UV-RATE), (WEAK-STEP-U) with (BAND), (SIGN) with (RIGID). Open besides: (UV-RATE) and (WEAK-STEP-U), provable in kind; every compact simple G; observables beyond tr F^2. Proved here: identities (I0)-(I2) and the no-exact-stall fact only.
