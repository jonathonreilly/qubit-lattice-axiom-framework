# Panel answer, FINISH row 2142 (Claude Fable)

Author: Claude Fable 5.2, one session, 2026-12-04. No second reader checked this note.
Sources read: the panel brief; FINISH.md rule 13, the yardstick line and the "Kill kinds" paragraph;
`library/gap-consumer2-astra62.md` ("What happens at the shell"); section 0b of
`library/gap-crux-skeleton-combined.md`; the ranked lists of `library/gap-mechanism-lit-luna.md` and
`library/gap-ineq-search-astra62.md`; `library/gap-consumer-astra62.md` lines 11, 87, 115-117 (the pole);
`ym4d-term/GapChain/CubicSeed.lean` lines 140-170. I did not read the other notes in full.
Scripts and logs: folder `p2142` next to this file.

Notation. b is the Wilson coupling, weight exp(b S), S = sum_p X_p, X_p = tr(U_p)/2, Haar normalised,
so Z_N(0) = 1 on the periodic torus N^4. Phi(b) = cubicDefect b q N = q^4 log Z_N(b) - log Z_{qN}(b).
For beta0 > 0 and delta > 0, the lens is D(beta0, delta) = { b in C : dist(b, [0, beta0]) < delta }.

## Mechanism 1. No Fisher zeros near the real segment, plus the Schwarz lemma (for the cubic seed)

### (a) The mechanism

Every method in the kill list bounds a real quantity by a positive majorant. Each such method needs
the strong-coupling series (or a walk series) to converge absolutely, in a disc around b = 0 or uniformly
in an exterior. This mechanism uses a different fact. The cubic defect Phi(b) is an analytic function of
b wherever the two torus partition functions have no zeros. Phi vanishes at b = 0 to order about N,
because the tori N^4 and (qN)^4 have the same local cumulants. An analytic function that vanishes to
order N at 0, and whose size is at most polynomial in N on a lens, is exponentially small in N at
every interior point of the lens. The lens only has to contain the real segment [0, beta0]. It does not
have to contain a disc of radius beta0. The input is one qualitative statement: Z has no zero in the lens.

**Lemma A (ARGUED; short proof below; not checked by a second reader).** Fix beta0 > 0, delta > 0,
q >= 2. Assume

  (FZ)  Z_N(b) != 0 and Z_{qN}(b) != 0 for all b in D(beta0, delta).

Let psi map D(beta0, delta) conformally to the unit disc with psi(0) = 0, and rho = |psi(beta0)| < 1.
Then

  |Phi(beta0)| <= 96 (qN)^4 (beta0 + delta) (1 - rho)^(-1) (2 rho / (1 + rho))^(N-1).

So for N >= N_1(q, beta0, delta) the hypothesis of `neutralPhysicalSeed_of_cubic`
(CubicSeed.lean line 154: cubicDefect beta q n <= (q - 1)/81) holds at beta0.

Proof. (1) Order of vanishing. The k-th Taylor coefficient of log Z_N at 0 is 1/k! times the sum of
Haar joint cumulants kappa(X_{p_1}, ..., X_{p_k}). A joint cumulant vanishes when the plaquettes split
into two sets with no common link, since those sets are Haar-independent. A link-connected set of
k <= N - 2 plaquettes has extent < N in every direction. It lifts to Z^4 without self-overlap, and its
cumulant is the same on both tori. The number of translates is N^4 on one torus and (qN)^4 on the
other. So q^4 kappa_k(N) = kappa_k(qN) for k <= N - 2, and Phi(b) = O(b^(N-1)).
(2) One-sided bound. Under (FZ), g_N = log Z_N is analytic on the lens, g_N(0) = 0, and
Re g_N(b) = log|Z_N(b)| <= log Z_N(Re b) <= 6 N^4 (beta0 + delta), since |X_p| <= 1.
(3) Borel-Caratheodory on the disc, for g_N o psi^(-1): |g_N| <= 2 A r/(1 - r) on |psi| = r, with
A = 6 N^4 (beta0 + delta). The same holds for qN. So on |psi| = r, |Phi| <= 24 (qN)^4 (beta0 + delta) r/(1-r).
(4) Schwarz lemma for a zero of order N - 1: |Phi| <= M_r (|psi|/r)^(N-1) inside. Take r = (1 + rho)/2. QED.

Remarks.
- (FZ) needs no lower bound on |Z|. Step (2) uses only the trivial upper bound. PROVED-level steps:
  (2), (3), (4) are textbook. Step (1) is the standard cumulant locality; I wrote it but did not have it checked.
- ARGUED (strip estimate): rho is about tanh(pi beta0 / (4 delta)). At beta0 = 1, delta = 1/5 this gives
  1 - rho about 8e-4 and N_1 of order 10^5 for q = 256. The Lean theorem accepts every even n >= 3, so a
  large N is allowed.
- The lens may shrink with N. A width delta_N >= C beta0 / log N, with C large, is enough (ARGUED from the
  same strip estimate). Zeros that approach the real axis like a power of 1/N (a phase transition)
  defeat the lemma. Zeros that stay away, or approach more slowly than 1/log N, do not.
- (FZ) concerns homogeneous periodic tori only. It has no frozen exterior and no subdomain.

Why it escapes the ruled-out items.
- Exterior-uniform bounds (2120, 2130, 2133; cap 0.931): (FZ) is a statement about periodic tori with one
  complex coupling. No exterior is frozen. No walk or polygon rate appears.
- One-update absolute tests (2108-2112) and Bakry-Emery (812/815, 2114): no update and no curvature.
- Gibbs-mean damping, Theorem C, the shell term (2135, 2138, 2139): Lemma A does not pass through
  clustering or the shell identity. It goes to the cubic seed directly. It does not need term (9).
- The Bessel pole at j_{1,1}/sqrt 24 (2137): by `gap-consumer-astra62.md` lines 11 and 87, the poles sit at
  negative squared field strengths. They limit a radius of convergence. They are not singularities on
  the physical real segment. A lens is the natural domain that keeps the real segment and drops such
  off-axis points. T1 below shows the same picture in 2D: the zeros of 2 I_1(b)/b are at b = +-3.83 i.
- Griffiths/association (2140): no correlation inequality is used.
- Luna's list (2141): not the bootstrap, not surfaces, not a twist ratio, not an LSI, not a 2D
  disintegration. S2 (neutral spectators) does not apply: Phi is the full cubic defect, option (i) of S2.
- Tomboulis 2007: he continued an inequality in beta. Here the continuation is the identity theorem for
  an analytic function. But see the risk below: proving (FZ) may meet the same difficulty.

### (b) The named inequality

**FZ-TORUS(1, 1/5).** For beta0 = 1 and delta = 1/5: for every even N >= 6 and b in D(1, 1/5), Z_N(b) != 0,
for the bare SU(2) Wilson weight on the periodic torus N^4.
By Lemma A this gives cubicDefect 1 q N <= (q - 1)/81 for q = 256 and all even N >= N_1. This is the input
of CubicSeed.lean line 154 at beta = 1, a lemma inside the band. A weaker form with delta_N = C/log N
also suffices.

Status of FZ-TORUS: GUESSED. For |b| <= 7/10 it should follow from rows 2118/2119 if the KP bounds there
hold for complex b with |b| <= 7/10 (not checked by me). Beyond 7/10 it is open.
Honest risk: I have no proof route for (FZ) in the band. The known general routes to zero-freeness
(a convergent expansion around a real point x, using cumulant bounds of the Gibbs state at x) need
strong mixing at x. That is circular at the first step past 7/10 unless the disc around x = 7/10 that
the KP state supplies reaches past 7/10. That one step is a concrete sub-test: the radius r(7/10) of the
zero-free disc around x = 7/10 that the proved KP expansion gives. If r > 0 is explicit, Lemma A gives the
seed on (7/10, 7/10 + r). This would be a first band lemma. I did not compute r.

### (c) Tests

**T1 (run; exact formulas, floating evaluation, large margins; not interval-certified).**
Script `p2142/t1_surfaces.py`, log `p2142/t1.out`. Family: 2D tori with F = 1, 2, 4, 16, 36, 64, 1296 faces
(Z = sum_n lambda_n^F, lambda_n = 2 I_n(b)/b), the cube surface (sum_n n^2 lambda_n^6), and two cubes with a
common face (sum N_abc abc lambda_a^5 lambda_b lambda_c^5). Criterion fixed before the run: the mechanism is
refuted at the 2D level if min |Z/lambda_1^F| < 1/2 on the boundary of the lens D(2, 1/5), or if the
argument winds, for some member.
Result: PASS. On D(2, 1/5): min |Z/lambda_1^F| >= 0.9517 for every member, winding 0, max |lambda_2/lambda_1| = 0.4645.
The same holds on D(2, 1/2) (min 0.886), D(2, 1) (min 0.795) and D(2, 2) (min 0.506, two cubes). Zeros
enter between delta = 2 and delta = 3 (winding 2 to 32 on D(2, 3)). So in 2D the zero-free lens around [0, 2]
has width at least 2, uniformly in the area, while the disc of zero-freeness has radius below 3.84.
Limit of the test: 2D and finite cells cannot refute a 4D statement. T1 checks only that the mechanism is
consistent with the 2D all-coupling gap and with the pole picture.

**T2 (run; Monte Carlo screen on the 4^4 torus; never a proof step).** Script `p2142/t2_mc.py`.
c(y) = E_x[exp(i y (S - <S>))] equals Z(x + i y)/Z(x) up to a phase. Criterion fixed before the run:
FLAG at (x, y) if |c| < 3 stderr while the Gaussian value exp(-y^2 Var(S)/2) > 6 stderr. A FLAG is a
candidate zero in the lens. Results: see the end of this note.

**T3 (not run; the decisive exact test).** Exact Z on the torus 2^4 (or 2^3 x 4) as a function of
complex b, by the character expansion truncated with a certified tail, then the argument principle on
D(2, 1/5). Criterion: a zero in the lens on the smallest tori is a warning; a zero whose distance to the
real axis falls with the size faster than 1/log N refutes FZ. Cost: above my 20 minute budget.

## Mechanism 2. A complex wall: zero-freeness with insertions gives clustering (for the shell term)

### (a) The mechanism

This is the same analytic principle, aimed at clustering and at term (9) of row 2139. Take row 2139's
decoupling, but with a thick shell W of w layers around the support of F, and multiply the shell
plaquettes by a complex t. At t = 0 the interior and the exterior are independent, each with its real
Gibbs law at beta. The function t -> Cov_t(F, H) vanishes at t = 0 to order at least w - 1 (a joint
cumulant at t = 0 needs a link-connected chain of shell plaquettes across W; ARGUED as in Lemma A,
step 1). Row 2139 differentiates once in t and then needs a bound on the one-step term (9) for all t.
Here no derivative is taken. The order of vanishing does the work.

**Lemma B (ARGUED; not checked).** Let 0 < F, H < 1 be local gauge-invariant observables. Assume that
for all t in the lens D(1, delta) the five integrals Z_t[w], w in {1, F, 1 - F, FH, 1 - FH}, are nonzero
(Z_t[w] is the integral of w against the weight with shell factor t). Then E_t[F] = Z_t[F]/Z_t[1] is
analytic on the lens and omits the values 0 and 1; the same holds for E_t[FH]. Their values at t = 0 are
real Gibbs expectations in (0, 1). By Schottky's theorem they are bounded on a smaller lens by a constant
that depends only on delta and on a lower bound for the t = 0 values, not on the volume. Then the Schwarz
lemma gives |Cov_1(F, H)| <= C(delta) rho_1^(w-1), rho_1 < 1.

The bound is annealed: the exterior is integrated with its Gibbs law, never frozen. The complex
coupling sits only on a wall of thickness w. The global variant (all plaquettes scaled by z, F and H at
distance d, order of vanishing about d) is the same lemma with FZ-TORUS replaced by its version with
insertions.

Why it escapes: the same list as Mechanism 1. In addition it replaces the shell term (9), where rows
2138/2139 stop, by an order-of-vanishing argument; no bound on Cov_t(G, g_v) is needed. It is not survivor H:
H is a real contraction on one-square tubes; this uses no tube and no contraction.

### (b) The named inequality

**FZ-WALL(1, w).** At beta = 1 on even tori with periods >= 6: for the slab wall W of w consecutive time
layers (all plaquettes with a link in the layers) and every t with dist(t, [0, 1]) < delta(w),
E_{beta=1, wall off}[ exp(t S_W) ] != 0, with delta(w) >= C/log w, uniformly in the spatial size.
With insertions F, H of the two sides this gives, by Lemma B, the neutral clustering bound
|Cov(F, H)| <= C rho^(w-1) across a slab of thickness w. This is the clustering input of the consumer
(rows 2138/2139) at beta = 1. Status: GUESSED.

### (c) Test

**T4 (not run).** On the one-square tube of row 2140 (survivor H), the wall statement is a transfer
matrix statement and is exactly computable: scale w consecutive cells by t, compute the zeros in t of the
annealed partition function for tube lengths 8 to 64 at beta = 1 and 2. Criterion: refuted on the tube
if a zero lies within 1/(2 log w) of [0, 1] for w in {2, 4, 8}. A pass on a tube says nothing about
uniformity in the cross-section; only the failure direction is informative. T2 is the 4D screen for the
global variant.

## A route to (FZ) that I rate GUESSED, with its kill risk

Continuation in x. Clustering with tree-type bounds on all cumulants of S at a real x gives a
zero-free disc around x of a radius r(x) > 0 (the cumulant series of log E_x exp(u S) converges for
|u| < r(x)). Lemmas A and B then give the seed and clustering at real points up to x + r(x). The step
repeats only if the new clustering comes with cumulant bounds that do not degrade to zero in finitely
many steps. Lemma B returns a rate rho^(d), far weaker than the input rate, and returns two-point decay,
not tree bounds. So I expect this bootstrap to stall after finitely many steps. This is the same kind
of failure as Tomboulis 2007. I record it so that nobody runs it as a full route. Only its first step
(the disc around 7/10 from rows 2118/2119) is worth one row.

Literature note (CITED from memory, NOT re-read, do not rely on the numbers): numerical Fisher zeros of
4D SU(2) on 4^4 and larger tori were reported by Denbleyker, Du, Liu, Meurice and Zou (2010), with the
lowest zero near Re b about 2.2 and an imaginary part of order 0.1 to 0.2 that does not pinch the real
axis. If that reading is right, FZ-TORUS is numerically plausible for beta0 <= 2 with a small delta.
A luna reading row should confirm it. Zero-freeness implying decay of correlations is a known principle
for bounded-degree spin systems (Dobrushin-Shlosman complete analyticity; Regts, "Absence of zeros
implies strong spatial mixing"; both from memory). Lemma A, zero-freeness on two tori giving the cubic
defect with no observable, I did not find in the lane (I searched only the notes named above).

## T2 results (4^4 torus, heat bath, 24000 sweeps, first 3000 dropped, 20 bins; logs `p2142/t2_b*.out`)

| x = Re b | <X_p> | Var(S) | y with a clear signal (|c| >= 3 stderr) | |c| against the Gaussian value | FLAG |
|---|---|---|---|---|---|
| 1.0 | 0.2432 | 364.5 | 0.02 to 0.10 | 0.1598 against 0.1616 at y = 0.10 | none |
| 1.5 | 0.3625 | 376.3 | 0.02 to 0.15 | 0.1554 against 0.1523 at y = 0.10 | none |
| 2.0 | 0.5014 | 493.8 | 0.02 to 0.10 | 0.0847 against 0.0847 at y = 0.10 | none |

Reading. No candidate zero with |Im b| <= 0.10 at Re b in {1, 3/2, 2} on 4^4; |Z(x + i y)/Z(x)| follows the
Gaussian value within the errors. For y >= 0.15 the signal is below the noise (no information), except
x = 3/2, y = 0.15. The test did not refute FZ-TORUS. It does not support delta = 1/5: the screen sees only
delta <= 1/10 on this volume, the period 4 is below the lane's periods (>= 6), and a Monte Carlo
estimate proves nothing. The plaquette means agree with the standard SU(2) values, which checks the sampler.

## Claim ledger

- PROVED: nothing new at the lane's standard (no second check, no Lean).
- ARGUED: Lemma A (FZ on two tori gives the cubic seed bound); Lemma B (zero-freeness with insertions
  gives clustering across a wall); the 1/log N slack; the strip estimate of rho.
- CITED (from memory, not re-read): Borel-Caratheodory, Schwarz, Schottky; the Fisher-zero numerics;
  Dobrushin-Shlosman and Regts.
- GUESSED: FZ-TORUS(1, 1/5), FZ-WALL(1, w), and any route to prove them in the band.
- Tests: T1 PASS (2D families, lens width up to 2). T2 no FLAG (4^4, |Im b| <= 0.10). T3, T4 not run.
- Kill rule proposed for a follow-up row: (i) a second reader finds an error in Lemma A, step (1) or (3);
  or (ii) T3 shows zeros approaching [0, 2] faster than 1/log N; or (iii) the zero-free disc around
  x = 7/10 from rows 2118/2119 has no explicit positive radius. Any one ends the line.

RESULT: two mechanisms, one analytic principle (no Fisher zeros in a lens around the real coupling segment, then Borel-Caratheodory and the Schwarz lemma on the order of vanishing at b = 0). M1: FZ-TORUS(beta0 = 1, delta = 1/5) on cubic tori gives cubicDefect 1 q N <= (q-1)/81 for large even N (Lemma A, ARGUED; feeds CubicSeed.lean line 154 directly, bypasses the shell term and S2). M2: FZ-WALL (complex coupling on a slab of w layers, annealed exterior) gives neutral clustering C rho^(w-1) (Lemma B, ARGUED). Both hypotheses are GUESSED in the band; no band lemma is proved; yardstick unchanged. Tests: T1 exact 2D/cell families PASS (no zero within 2 of [0, 2]; zeros appear by width 3); T2 Monte Carlo screen on 4^4 at b = 1, 3/2, 2: no FLAG for |Im b| <= 0.10, no information beyond; T3 (exact 2^4 zeros) and T4 (tube wall zeros) not run.
