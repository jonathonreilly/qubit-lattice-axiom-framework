# Challenge of (PATH), part C

Marks. PROVED: elementary, argument given here. ARGUED: standard physics reasoning (one-loop matching, renormalization group, Laplace method),
not a proof. GUIDE: numbers. GUESS: my opinion. Scripts and data: `work/agents/challenge-c/`. No check by anyone else.

**Short result.**
- (PATH) as written (all D, all u, all beta >= beta_0) is false for SU(2), at ARGUED grade. At beta_23 = 0 the model has an exact sign symmetry that is broken at weak
  coupling and unbroken on the sheet side. As beta grows the path passes closer and closer to that transition. The failure needs huge beta (my estimate: about 10^6).
- For SU(3) it is false at every large beta for a simpler reason, and for SU(2) it is false with two other plaquette weights.
- In the boxes I could test (D = 2 and 4) it is true for SU(2) with the Wilson weight, with large margins.
- The exact statement is not on file. Its end-point version is on file, passed the same kind of tests, and was stopped for lack of a mechanism.

Notation. xi = e^(u/2). The couplings are beta w_mu w_nu with w_0 = w_1 = xi, w_2 = w_3 = 1/xi. That is the classical anisotropic lattice with spacing ratio
a_perp/a_par = xi. So u changes the shape of the box and the cutoff together. P01, P23 = mean of (1/2) tr U_p in the two planes. X(b) = exp(pi b)/(24 sqrt(pi b)) = correlation
length of the 2D O(4) model at coupling b.

Facts used throughout.
- PROVED: Phi is even in u (exchange of the two planes).
- PROVED: d Phi/du = 16 D^4 beta { e^u [P01(D) - P01(2D)] - e^(-u) [P23(D) - P23(2D)] }. (PATH) compares two finite-size effects of the plaquette.
- ARGUED: as D -> infinity, Phi = 32 D^3 (...) exp(-m_par D), m_par = lightest mass per lattice unit along directions 0 and 1. So at large D (PATH) says exactly:
  m_par(beta,u) does not increase with u.
- ARGUED: at a first-order transition u_c with k coexisting states Phi(u_c) -> 15 log k > 0 as D -> infinity, while Phi -> 0 on both sides. At a continuous transition
  m_par(u_c) = 0 and Phi(u_c) does not go to 0 either. So (PATH) contains the statement "no phase transition anywhere on the path".

## Question 1. Is it false?

| regime | sign of d Phi/du, SU(2), Wilson weight | how sure |
|---|---|---|
| D = 2 against 4; beta = 2.2, 3, 5, 10; u = 0.25 ... 8 (40 points) | + | GUIDE; every point at least 58 standard errors |
| D = 4 against 8; beta = 2.4 (box about the correlation length); u = 0.5 ... 4 | + | GUIDE; every point at least 32 standard errors |
| fixed D, fixed u, beta -> infinity | + | ARGUED (Laplace), evaluated for D = 2 ... 32 |
| D near the correlation length, beta -> infinity, small u | + | ARGUED for D m above about 3: exp(-m_par D) + exp(-m_perp D) is least at equal sides, and the common scale falls too. For smaller D m only a guess between two regimes with sign + |
| fixed D and beta, u -> infinity (flat holonomies) | +, slope tends to 6 D^2 | ARGUED (Laplace); GUIDE at D = 2: 25.4 to 27.8 at u = 8, limit 24 |
| D much larger than the correlation length, fixed u, beta -> infinity | +, but for u above 5 the mass falls only by 0.0002 per unit of u | ARGUED (one loop is exact in this limit) |
| same, u = x beta, leading exponent | + for 0 < x < 2 pi | ARGUED |
| same, u between about 4 and 100, beta below a few thousand | undecided: a two-loop constant that nobody has computed can beat the margin 0.0002 | open |
| D = R times the block length, u near u_c = 2 pi (beta - 6) - 2 log(beta/6), beta huge | **turns negative** just above u_c | ARGUED, GUIDE support (1d) |

**1a. Small boxes (GUIDE).** `mc.c`, `show.py`, `scan_D2.txt`, `scan_D4a.txt`. d Phi/du:

| D, beta \ u | 0.25 | 0.5 | 1 | 1.5 | 2 | 3 | 4 | 5 | 6 | 8 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2, 2.2 | 13.2 | 25.6 | 40.8 | 43.7 | 42.2 | 37.4 | 33.2 | 30.2 | 28.4 | 25.4 |
| 2, 3 | 11.8 | 23.4 | 44.5 | 54.1 | 51.6 | 40.5 | 35.4 | 31.6 | 28.7 | 26.2 |
| 2, 5 | 11.2 | 22.2 | 44.0 | 62.1 | 70.8 | 55.5 | 41.0 | 34.3 | 30.7 | 26.3 |
| 2, 10 | 11.2 | 22.2 | 43.9 | 63.0 | 77.7 | 83.0 | 56.2 | 40.5 | 34.1 | 27.8 |
| 4, 2.4 | | 26.5 | 69.1 | 118.1 | 150.4 | 155.2 | 144.3 | | | |

Errors 0.13 to 0.28 at D = 2, 0.8 to 1.3 at D = 4. For fixed D and beta -> infinity the Gaussian sum (`gauss_small.py`) gives d Phi/du = -(3/2)[16 S_D(u) - S_2D(u)],
S_D = sum over k != 0 of (xi p - q/xi)/(xi p + q/xi), p = khat_0^2 + khat_1^2, q = khat_2^2 + khat_3^2. It is positive for every u > 0 tried; slope at small u: 51 (D = 2),
74 (3), 71 (4), 40.9 (infinity). The log log beta term of the flat directions does not depend on u.

**1b. Very large boxes, beta -> infinity at fixed u (ARGUED).** One-loop background-field matching (`oneloop.py`, `oneloop_sun.py`). Checks passed: the known Lambda ratios
19.82 (SU(2)) and 28.81 (SU(3)); Karsch's 3+1 derivatives 0.11403, -0.06759 and 0.20161, -0.13195 to all digits (`check_karsch.py`).
lambda(u) = lim log[m_par(u)/m_par(0)]; (PATH) needs it to fall:

| u (xi) | SU(2) | SU(3) | SU(5) |
|---|---|---|---|
| 0.81 (1.5) | -0.1691 | -0.1622 | -0.1586 |
| 1.39 (2) | -0.2513 | -0.2321 | -0.2223 |
| 2.20 (3) | -0.3254 | -0.2818 | -0.2594 |
| 3.01 (4.5) | -0.3661 | **-0.2934** | -0.2561 |
| 4.61 (10) | -0.3977 | -0.2629 | -0.1939 |
| 9.21 (100) | -0.4086 | -0.0911 | +0.0715 |
| 13.8 (1000) | -0.4097 | +0.0905 | +0.3466 |

The slope at large u can be checked by hand. Between the lengths 1 and xi the links of directions 2, 3 are two-dimensional principal chiral fields. In bhat = 4/g^2 the mixed
coupling loses (N/2pi) log xi, the (2,3) coupling loses (4 C_F/pi) log xi, the (0,1) coupling loses nothing. The mean over the six planes loses (4N - 2/N)/(6 pi) log xi. With
m ~ exp(-6 pi^2 bhat/(11 N)) in four dimensions and the factor 1/xi for the unit of length:

    d log m_par / d log xi = -1 + pi (8 - 4/N^2)/22 = -0.0004 (N=2), +0.079 (N=3), +0.107 (N=4), +0.142 (N = infinity).

So for SU(N), N >= 3, (PATH) is false at every large beta. SU(2) survives only because 7 pi/22 < 1, that is, because pi < 22/7.

**1c. Leading exponent for u = x beta (ARGUED).** m_par = exp(-beta F(x)). With the one-loop flow for unequal plaquette couplings (`anisoflow.py`, `exponent.py`, `actions.py`), F rises
from 3 pi^2/11 = 2.692 to pi at x = 2 pi, with F' > 0 throughout: 0.0002 at x = 0, 0.012 at 1, 0.08 at 4.

**1d. The counterexample for SU(2) (ARGUED, with GUIDE support).**
1. *Exact symmetry (PROVED; on file, row 1085, `gap-descent-sign-2.md:92`).* At beta_23 = 0, multiply all links U_mu(., x_perp) of one sheet (mu = 2 or 3, x_perp fixed) by -1. The weight
   does not change. W_p = (1/2) tr U_p changes sign on the two (2,3) plaquettes next to that link, over the whole (0,1) plane. A discrete symmetry on a two-dimensional sheet can be broken.
2. *Sheet side: unbroken.* At beta_01 = infinity the sheets are independent 2D O(4) models, disordered at every coupling (posted theorems). It stays so at large finite beta_01 (ARGUED).
3. *Weak-coupling side: broken.* The classical energy does not see the (2,3) plaquettes, but the fluctuations do. The one-loop energy has two equal minima, W_p = +1 and -1, and a wall between
   them costs about sqrt(B) per unit length (ARGUED). Measured with `z2.c` on Ls^2 x T^2 boxes at couplings (beta_01, beta_mixed, beta_23) = (B, B, 0). Binder ratio of the plane average S of W_p
   (0 = unbroken, 2/3 = broken; Ls in brackets; files `z2_T4_T6.txt`, `z2_hyst_T4.txt`, `z2_hyst_T6.txt`, `z2_more.txt`):

   | T | unbroken: ratio falls with Ls | broken: ratio rises with Ls | transition near |
   |---|---|---|---|
   | 2 | B = 3.8: .351 (16), .223 (32) | B = 4.4: .590 (16), .639 (32), .659 (64) | 3.95 |
   | 4 | B = 5.2: .355 (16), .270 (32), .105 (64) | B = 6: .379 (16), .516 (32), .643 (64) | 5.8 |
   | 6 | B = 5.9: .450 (32), .35 (64) | B = 7: .486 (32), .602 (64) | 6.1 |

   In the broken cases at T = 6 the start was random, so the order formed by itself. The transition coupling settles near 6 as T grows. At T = 4, Ls = 64, B = 5.8 a random start stays at
   |S| = 0.12 to 0.18 for about 2000 sweeps and then jumps to 0.26, where an ordered start stays: weakly first order, or a steep continuous transition. I cannot tell which.
   Raising beta_01 alone also restores the symmetry, as the path needs: at T = 2, beta_mixed = 4.2 the symmetry is broken at beta_01 = 4.2, and at beta_01 = 160 the susceptibility grows only by 2.0
   from Ls = 64 to 128 (4 if broken, 3.4 if critical). At beta_mixed = 4.4 it is broken at beta_01 = 4.4 and 20; my runs at 80 and 320 are not decisive (growth 2.5 to 3.1 per doubling).
4. *The path comes arbitrarily close.* Use blocks of length L_1 = X(beta)/X(B) along directions 0 and 1. The path then has the couplings (B, B, h) with u = 2 pi (beta - B) - 2 log(beta/B) and
   h = beta_23 L_1^2 (B/beta)^3 = B^2/beta. (The cube is the renormalization of four sheet fields; it is on file, `gap-aniso-trajectory.md` 5.3(b).) At fixed B, h -> 0 as beta grows.
   The end point u* that question 2 needs lies beyond u_c by at least log(X(6)^2/6) = 26 at every beta. So the path from 0 to u* always crosses B = 6.
5. *Consequence.* Take B_1 > 6 > B_2 and D a large fixed multiple of the block length at B = 6. Let beta -> infinity. At B_1 (smaller u) all 2^(D^2 + 1) sign patterns are degenerate, so Phi/D^2 -> 12 log 2.
   At B_2 (larger u) Phi/D^2 is of order exp(-m R), R = box size in blocks. So Phi falls while u grows, by an amount of order D^2. This does not depend on the order of the transition.
   Hence for every beta_0 there are beta >= beta_0, D and u that violate (PATH).
   *Direct check of this step (GUIDE; `z2_phi2.txt`, `phi2.py`).* At T = 2, beta_23 = 0, I integrated the doubling defect F = 4 log Z(12^2 x 2^2) - log Z(24^2 x 2^2) in B by plaquette means. The prediction is
   a step of 15 log 2 = 10.40 (32 sign patterns). Measured rise from B = 2.8: 2.9 (B = 3.1), 6.9 (3.4), 9.2 (3.7), 10.15 (4.0), 10.57 (4.3), 10.61 (4.6), 10.55 (5.0), 10.55 +- 0.31 (5.5). So the defect of the
   blocked model falls by the predicted amount when B falls through the transition, which is the direction of growing u.
6. *What it does not show.* The degeneracy needs h R^2 small. My rough estimate is beta of order 10^6. At h = 0.01 (beta about 3000) the mass of W_p per block already dips and recovers along the path
   (T = 4, GUIDE: 0.29, 0.28, 0.26, 0.16, 0.23, 0.37 at B = 6.4, 5.8, 5.4, 5.0, 4.5, 4.0; u grows from left to right), but the recovery is slower than the growth of the block, so m_par itself still falls there. No simulation of
   the original path will see the failure. In the boxes that Theorem T needs, D of order beta X(beta), Phi is tiny on both sides of u_c
   (at u_c itself it is 15 log 2 if the transition stays first order at small h). The comparison of the two end points, Phi(D; beta, 0) <= Phi(D; beta, u*), is not touched.

## Question 2. Is the use of it right?

Right in one window of u, wrong as "large u". (ARGUED.)

- *Limit u -> infinity at fixed D.* The (0,1) plaquettes become flat but the box keeps two commuting holonomies in each of the D^2 planes. A Laplace count gives Phi = 6 D^2 u + O(1),
  which goes to +infinity. So (PATH) followed to the end of the path is an empty bound. Row 1076 (Remark TOR) and row 2537 say the same in words.
- *Which u.* The factor of the holonomies is 4 D^2 [4 log Theta(D^2/b) - log Theta(4 D^2/b)], b = beta e^u, Theta(s) = sum over n >= 1 of exp(-(n^2 - 1) s/2). It is small only if e^u <= 3 D^2/(2 beta log(16 D^2/eps)).
  The gauge field is weak on the scale of the sheets only if e^u >> X(beta)^2/beta. So u must lie well above u_low = 2 pi beta - 2 log beta - 7.5 and below u_low + 4.0 (beta = 3) or u_low + 4.8 (beta = 10); the width grows like log beta.
- *Which D.* 8 D^2 times the defect of one sheet is below 10^-4 only for r about 33 at beta = 3, 46 at beta = 5, 78 at beta = 10; in general r is about 2 pi beta plus logarithms (the many sheets
  cost the factor D^2). At beta = 3 the window is 9.2 < u < 13.2 before safety factors. So log D = pi beta + (1/2) log beta + O(1). "A little above exp(3.14 beta)" is right in the exponent, and 3.14 < 4.04 fits (A3)
  of Theorem T. Theorem T asks for about 2 10^-4 instead of 1/100; that costs nothing.
- *What is missing besides (PATH).* A proof that at u* the stack of sheets behaves like free sheets, uniformly in a box with D^2 planes. The first-order effect of beta_23 vanishes by the sign symmetry,
  the second-order effect is small for each sheet in the window. The gauge field only binds sheet particles in pairs. So the claim is plausible. But the uniform statement is open on file:
  (S) and its first open line (MIX) (`gap-aniso-trajectory.md:82`, `:201`), and target (17) (`gap-face-stability.md:330`: "NOT proved"). So the chain has a second open input, plus the ultraviolet carry (A1).

## Question 3. Is it blind?

Yes. Every property that a soft proof could use holds in models that violate the statement. (ARGUED.)

| model | shares with SU(2), Wilson | (PATH) |
|---|---|---|
| SU(3), SU(4), Wilson | reflection positivity in all planes, positive characters, non-abelian, asymptotic freedom, d = 4, gap believed, no bulk transition, true end-point inequality (ratio of rates 11/(3 pi) for every N) | **false at every large beta** (1b); lowest exponent 1.773 at x = 1.05 against 1.794 at x = 0 for SU(3) |
| SU(2), heat-kernel weight, same couplings | the group, all symmetries, all positivity | **false**: just above u = log beta the exponent drops from 2.69 to 1.35, because the (2,3) weight dies like exp(-3 e^u/(2 beta)) |
| SU(2), adjoint trace in the (2,3) planes | same | **false**: exponent dips to 2.28 |
| SU(2) in five dimensions | the group, reflection positivity | **false for all beta >= beta_0**: massless at u = 0, gapped sheets at the end |
| compact U(1) | reflection positivity, characters | false for 1.01 < beta < 1.12 (massless in 4D, massive sheets); holds above, where both ends are massless |
| finite groups | reflection positivity, characters | false in the window between the two freezing couplings; holds above |
| SU(2) times a decoupled massless field | everything local | (PATH) holds, but Phi is not small at u*: (PATH) alone gives no gap |

beta >= beta_0 removes only U(1) and the finite groups. It does not remove the difficulty: whatever beta is, the path runs through every effective coupling B from beta down to order one.
Larger beta makes it worse, because h = B^2/beta is then smaller at the dangerous point. Note the row for SU(3): the end-point inequality is true there although (PATH) is false.
So the end-point inequality is not true because of monotonicity, and the path is the wrong reason for it.

## Question 4. Was it tried?

The exact statement (Phi, all three couplings moving together, sign at every u) is not in the record as far as I found (searches of `FINISH.md` and `library/` for sheets, anisotropic paths, monotone, Phi, defect). The pieces are:

- **End-point version, stopped.** `library/opus56-exercise-2537.md:86`: "(SHEET) Phi_4(D;b) <= 8 D^2 Delta(D;b), SU(2), D >= 2, all b." `:105`-`:108`: "I found no mechanism for (SHEET) ... does not end at the sheets, because the flat
  holonomies remain (Remark TOR, row 1076) ... **Stopped.** First unproved step: any argument for the sign that uses the group." `:114`: "Do not spend a run on (SHEET) without a group-specific mechanism."
  `FINISH.md:2645` (row 2537): "passes the reachable tests (GUIDE), false for U(1) in a coupling window (ARGUED), no mechanism; stopped." `FINISH.md:2646` (row 2538): "(SHEET) OPEN; PROVED by the checker for 0 <= b <= 1/(10*256^2)".
  At the sizes where (PATH) is useful it implies (SHEET) up to small corrections, so it is the harder statement.
- **Same path, classical.** `library/gap-bridge-exercise-opus.md:108`: couplings "(xi^2 beta, beta, beta/xi^2) ... tree level only" (first in rows 1053, 1061, 1066).
- **Monotone gap in the first coupling, (MON-L).** `gap-bridge-exercise-opus.md:380` (route BR-2: "the gap does not drop when beta_L is lowered"), `:397` "**wounded**". Counterexample on small boxes: row 1085, `gap-descent-sign-2.md:197`
  ("COUNTEREXAMPLE at GUIDE grade ... at beta_T = 0", also for beta_T up to 0.15), confirmed in rows 1087, 1088. `gap-br2-direction-fable.md:93`: "a bound uniform over boxes dies at guide grade above beta about 3.4 (row 1090)". `gap-mech-k2-solve-fable.md:139`-`141`:
  "**(MON-L) carries the four-dimensional difficulty.** ... It has no mechanism". My reading: that counterexample is the small-box shadow of the broken sign symmetry of 1d.
- **Continuity along an anisotropic path (BR-3).** `gap-bridge-exercise-opus.md:398`: "**blocked-stronger**". `:396`: coordinatewise monotone comparison "**dead**".
- **Transition on the way (E-2).** `:201`: "No transition separates R_eps from the window ... every path bridge from R_eps would fail at that surface ... none is expected ... BELIEF". `gap-bridge-vectors-max.md:101`: "A GUIDE run could look for it; none was made".
  `gap-aniso-trajectory.md:219`: "For SU(2) in the 2 + 2 split it is believed (Orland posits a crossover) and not proved." The transition of 1d, at beta_23 = 0, is new against these lines and speaks against the belief at the edge of the region.
- **2 + 2 one-loop constants.** Not on file: `gap-aniso-trajectory.md:128` "I know no published 2 + 2 coefficients". So the numbers of 1b are new to the record.

So: new in form, old in content. The record gives the same verdict that I reach for its weaker version.

## Question 5. Is there a method?

I know none, and I can say what one must do. (ARGUED.)

- It must tell SU(2) from SU(3), and the Wilson weight from the heat-kernel weight. At fixed u and large beta the sign for SU(2) is the sign of 7 pi/22 - 1. No inequality of the lane sees such a number.
- It must control a cancellation. At large D the (0,1) term and the (2,3) term of d log m_par/du are each about 0.45 beta with opposite signs. Their sum is between 0.0002 and 0.25. So each must be known to relative accuracy 1/beta.
- It must work at effective couplings of order one, near the transition of 1d.

*Best first lemma I can name (not small-field):* P01(D; beta_01, beta_mixed, beta_23) >= P01(2D; same), that is, Phi does not decrease in beta_01 alone. It is natural: freezing the gauge field should only help
finite-size effects. Why it does not work: (a) it is the Phi form of (MON-L), which has no mechanism on file and fails on small boxes at small beta_23; (b) it fails for finite groups and at any first-order transition, so it
too needs the group; (c) even if proved it does not give (PATH), because of the cancellation above: one also needs the (2,3) term, which has the wrong sign at small u (table 1a at beta = 2.4, u = 0.5: +55.0 and -28.5).
Closest on file: Lemma KIN with (FLUX-EXC) (`gap-bridge-vectors-max.md` 6.1), which is called open and a renaming there.

*Lemmas that would be worth more:* the uniform sheet statement (S)/(MIX) of question 2, which is needed by every version and has a real input (the posted 2D gap); or a proof that the sign symmetry is broken at beta_23 = 0 and weak
coupling (reflection positivity and a Peierls argument on one sheet), which would turn 1d into a refutation.

*Repairs.* Other paths (larger mixed coupling, for SU(3) at least; larger beta_23 near B = 6) avoid 1b or 1d. Restricting D to the useful boxes avoids most of 1d. Each repair adds a choice that has to be justified, and only the end-point comparison is
ever used. That is (SHEET) again.

## Question 6. Verdict

No long run on (PATH). (GUESS, on the evidence above.)

- *Strongest argument for:* it passes every SU(2) test that I could run (D = 2, 4), by tens of standard errors, and its rate fits the only architecture on file that has a budget (3.14 < 4.04). It would replace a four-dimensional
  statement by the posted two-dimensional gap.
- *Strongest argument against:* the sign is not structural. It is false for SU(3) and for SU(2) with other weights, it holds for SU(2) at large beta by four parts in ten thousand, and it fails for SU(2) too at the sign transition.
  A statement like this has no soft proof, and a hard proof would have to control order-one coupling, which is the original problem.
- If someone still wants work here: state only the end-point inequality, credit row 2537, and put the effort into the uniform sheet statement. Do not repeat small-box tests; they cannot see any of the failures.

**Most serious weakness:** the path from weak coupling to the sheets has to cross the breaking transition of an exact symmetry of the beta_23 = 0 theory, and the coupling that could smooth it, B^2/beta, goes to zero in the only limit that matters.

**Weak points of my own argument.** 1b and 1c are one-loop. In 1d the breaking for T -> infinity is seen only at T = 2, 4, 6 and argued beyond; the order of the transition is not settled; the value 6 may shift by some tenths between the lattice (B, B, 0) and the true path,
and the two runs at beta_mixed = 4.4 that should have shown the restored symmetry at large beta_01 did not settle it; the threshold 10^6 is a rough estimate. The rows for the heat kernel, adjoint, five-dimensional and finite-group models in question 3 are arguments, not simulations.
