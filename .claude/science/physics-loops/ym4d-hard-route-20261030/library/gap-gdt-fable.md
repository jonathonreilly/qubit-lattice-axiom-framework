lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-12-01T05:09:28Z

# gap-gdt-fable — queue row 1955: the integrated curvature bound (GD-T) after k block steps

Worker file, written section by section. Pinned commit 8c9848ec7, branch claude/ym4d-hard-route.
Started 2026-11-30T17:09:28Z (clock read with `date -u`). Not committed, not pushed (worker has no push rights).

Labels: PROVED (full argument in this file, or in a file cited by line and re-read in this run),
CITED (published source, named), ARGUED (argument with a named gap), GUESSED.

Status: see the last section on file; the file grows section by section.

## 1. Check of Theorem GD (row 1949), done before building on it

Read in full: `library/gap-wpar-fable.md` (row 1949), `library/gap-weak-step2-fable.md` (row 1859),
`GOAL.md`, FINISH.md header and row 1955.

**Check of Theorem GD, `library/gap-wpar-fable.md` L140-L238: HOLDS (read line by line by the same
model in a new session; this is not an independent check).** Steps re-derived:

- Step 1. (2 pi/y)^2 N(0, 1/y) * N(0, s) at K gives (1 + y s)^(-2) exp(-(y/2)|K|^2/(1 + y s)). Correct.
- Step 2. With N_mu >= 4 the layers t, t+1, t', t'+1 are four different layers, so the end sites of the
  crossing links are distinct and are not start sites of crossing links. The gauge map sets the
  crossing links to 1. A plaquette not in P_1 or P_2 has two crossing links and
  q_p = |alpha_p - beta_p|^2/2. The reflection maps t+1 to t and t' to t'+1. Correct.
- Step 3. I(c) is real and positive. |exp(-i sum <k, c>)| = 1, so the Schwarz bound does not depend
  on c. The two factors are Zhat(S_1 s.) and Zhat(S_2 s.) with w_0(q) = exp(-y q) on X. Correct.
- Step 4. Zhat <= prod (1 + y s_p)^(-2) gives a maximiser. The count
  n(S_1 s*) + n(S_2 s*) = 2 (n(s*) - n(s* on X)) is right. Correct.
- (GD1) to (GD4): correct as consequences.

One limit of the statement, used below: Theorem GD needs every period even and at least 4.

## 2. First consideration of the attack (written before the attack; revised in section 3)

- 2026-11-30T17:25Z (date -u at the append): this section holds the first analysis. Each item is
  ARGUED unless a later section proves it. It records which roads were weighed, so that a later
  session does not weigh them again.

**What (GD-T) is.** For W = one plaquette it says that the block-averaged plaquette at scale L^k has
cost of order 1/y_k with an exponential tail. With y in the place of y_k and W arbitrary it is the
large-field half of ultraviolet stability at every scale of the weak zone. I found no way to refute
it: the cheap ways to make a coarse large field (a coherent coarse field, a small polar radius
r_c, a thin centre vortex) all cost a multiple of y or of y_k in the exponent.

**Why no soft tool reaches all scales (the precision count).** Take W = all coarse plaquettes. Then
(GD-T) is a bound c_0 per coarse cell on log(Z_tilted/Z), that is c_0 L^(-4k) per fine site. A
coherent coarse field with flux of order 1 per coarse plaquette costs y/2 per coarse cell, that is
y L^(-4k)/2 per fine plaquette (marginality in D = 4, Lemma T). Every tool on file bounds the
free energy with a slack of order 1 per fine plaquette (the constant 2 against 3/4 in (GD1)). So
each of them stops where L^(4k) is of order y (Theorem FS, Remark OPT). To pass that scale a proof
must know the fluctuation integral in a background to an accuracy of order 1 per coarse cell. No
correlation inequality can supply this with the right sign: asymptotic freedom says that the
fluctuation integral grows with the background (the coupling falls), so "the fluctuation integral
is largest at zero background" is false at one loop.

**Roads weighed and where each stops.**

| Road | What it gives | Where it stops |
|---|---|---|
| (GD1) + deterministic domination (Theorem FS) | product-form exponential moments | L^(4k) of order y |
| Chessboard on the fine Wilson law, cells of side about 2 L^k | reduces every W to the periodic pattern W = all | the periodic pattern is the coherent field; same limit |
| Convexity of log W(R, T) in T from reflection positivity (Seiler's argument) with (GD2) | E[q(R x T loop)] <= 2 R T/y, first moment only | R T of order y; no exponential tail (a Fourier lower bound allows a mixture with Haar) |
| Exact shift identity E[exp(-y (S(U e^a) - S(U)))] = 1 (Haar invariance, fixed or triangular a) | sub-Gaussian bounds on the smeared equation-of-motion field | the Hessian term <F, [a, a]> has no deterministic bound of coarse size; its mean is the one-loop running |
| Gaussian domination in one direction with sources fixed in the temporal frame (operator bound for the electric field along a time line) | exponential tails for 1 x T loops with rate y d/T | proved only for the ground state (time extent to infinity); Polyakov loops block the torus proof; no common frame across spatial links |
| Induction over scales with a diagonal hypothesis | loses L^4 per step | the hypothesis must hold curvature in a common frame; that is the effective action |

**Decision.** The all-scale statement needs the renormalization group with explicit constants. It
is not a one-lemma statement. Sections 3 onward do three things: (a) fix the statement so that it
is well posed, (b) prove the strongest product-form statement for the block variable V^(k) itself
that the tools reach, and the one new common-frame bound (time direction), (c) state the next
necessary statement as one inequality.

