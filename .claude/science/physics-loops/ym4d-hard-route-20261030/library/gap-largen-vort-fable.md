lead: anthropic/claude-fable-5-2 laptop subagent
Started Sat Nov 28 18:58:45 UTC 2026. Author only, checked by no one.

# FINISH row 1734: rungs (VORT) and (RESP-Q) of ladder THM-T

## 0. Plan (written first; steps are filled in as they are done)

1. Read library/ladders/README.md, library/ladders/THM-T.md, library/gap-largen-t1c-fable.md (section 3.3), library/gap-purity-crux-card.md. Fix the convention.
2. (VORT): state it exactly. Try a proof at the reachable coupling range with explicit constants, or a refutation. Test the one-plaquette twin first.
3. (RESP-Q): state it exactly. Prove, reduce to one lemma, or refute.
4. Say at each step what reads SU(N) and not U(N) or U(1). Relate (VORT) to centre-vortex suppression in SU(2).
5. Ladder update. RESULT line.

Sources read in full: the brief; library/ladders/README.md; library/ladders/THM-T.md; row 1730 (library/gap-largen-t1c-fable.md); library/gap-purity-crux-card.md. Read in part: row 1724 (library/gap-largen-t1-fable.md), sections 2, 4, 6, 11. Nothing else. No web. Scripts (guides only): /private/tmp/claude-501/largen-vort/guide.py (exact rationals for the twin recursion; floats for the rest, marked) and twin3.py (floats). Labels: PROVED, CITED, ARGUED, GUESSED, OPEN. Rows 1722, 1724, 1730 are the work of one author and are not checked; I use their statements as written.

## 1. Verdict first

| Item | Statement | Status |
|---|---|---|
| Audit A1 | (VORT) as written in row 1730 ("C depending on beta only") is empty: C = exp(c_v beta) makes it true. The content is: C and c_v absolute | PROVED (3.1) |
| Audit A2 | (VORT) uniform in all boundary conditions is FALSE. One free link next to a boundary link that carries a centre element: P(n_p != 0) -> 1 as beta -> infinity | PROVED (3.2) |
| Audit A3 | For SU(2), n_p = 0 almost surely. The first form of (VORT) is empty at N = 2; the centre vortex of SU(2) is the sharper form (an eigenvalue near -1) | PROVED (3.2) |
| Audit A4 | (VORT) fails on the strong side as N -> infinity (the winding spreads like (log N)^(1/2)); at N = 3 the Haar value is already small, P(n != 0) = 0.0249 (float guide) | ARGUED (3.2) |
| Lemma V1 | Twist identity. For every Z_N-valued k on free links, every region and exterior: E[exp(Gamma_k)] = 1, so P(Gamma_k >= g) <= e^(-g). Gamma_k is the Wilson gain when the thin vortex sheet dk is removed | PROVED (3.3) |
| Theorem V2 | Periodic torus, even side, every N >= 2, every beta > 0, every j: E[exp(G_j(U_p))] <= 1 for one plaquette. No constant, no dependence on N | PROVED from V1 and the chessboard estimate (CITED from memory, to be rebuilt) (3.4) |
| Corollary V2a | Thin vortices: P(U_p = z^j V, Re tr V >= 1/2, \|N Im tr V\| <= \|j\|) <= exp(-1.48 beta \|j\|), all N >= 3, all j != 0 | PROVED given V2 (3.5) |
| Corollary V2b | Tilt tail: P(N Im tr U_p >= N tan(pi/N) + s) <= exp(-N sin(2 pi/N) beta s). The same for the six-plaquette sum at one link, for every boundary condition (from V1, no citation) | PROVED (3.5) |
| Corollary V2c | SU(2): P((1/2) Tr U_p <= -t) <= exp(-8 beta t), all beta > 0. The same line holds for U(1) and U(N) with every twist angle | PROVED given V2 (3.5) |
| Theorem V4 | Fixed N: P(n_p != 0) <= (1 + 4 sqrt(3) N)^(8 N^2) exp(-4 beta). Eigenvalue within gamma of -1: <= (1 + 8 sqrt(3N))^(8 N^2) exp(-N beta (1 - gamma^2/2)). Not uniform in N | PROVED given the chessboard estimate (3.6) |
| Lemma V6 | Uniform in N: P(Re tr U_p < 1/2) <= exp(-N^2 beta/8) for beta >= 215 | PROVED given the chessboard estimate (3.6) |
| (VORT), uniform in N | NOT PROVED. Reduced to one lemma (CORE): given a winding, the core z^(-n_p) U_p has real part >= 1/2 and tilt at most \|n_p\| | reduction PROVED (3.7); (CORE) OPEN |
| Proposition Q1 | The true response satisfies the winding row with a source: rho(Theta_p Y) = (2 pi/N) rho(n_p Y). The homogeneous row of (RESP-Q) is false for it by exactly the vortex response | PROVED (4.1) |
| Proposition Q2 | In the product-weight class of Theorem R the truncated row is void: every near-kernel element that is bounded on powers of plaquettes can be repaired at cost J^3 a^(-4(J-1)). There (RESP-Q) is the rowless statement | PROVED as logic (4.2) |
| (RESP-Q*) | Intrinsic form: class of responses with a plaquette spectral measure on an arc; row = first moment of that measure. Twin, N = infinity: the odd kernel has dimension one, lies in the class, and the row is not zero on it | form: author's proposal; twin: kernel count PROVED, the rest exact-rational guide (4.3) |
| (RESP-Q) | NOT PROVED, NOT REFUTED in 4D. As stated on the weighted class: void (Q2). Reduced to (RESP-Q*) plus one lemma (VORT-R), the relative bound for the vortex response | 4.4 |

Short form. The twist by a centre element is an exact change of variables. It gives, with no constant and for every N, an exponential bound for every thin vortex and a tail bound for the tilt N Im tr U_p above the level pi. It cannot see the tilt below the level pi, and that is what a bound for P(n_p != 0) uniform in N still needs. The winding row of (RESP-Q) is true only with the vortex response as a source, and it has content only on a class that knows the plaquette spectrum.

## 2. Convention

Lattice Z^4 or the periodic torus (Z/L)^4. Links carry U_e in SU(N). Wilson weight exp(S), S = N beta sum_p Re Tr U_p = N^2 beta sum_p Re tr U_p, tr = (1/N) Tr, sum over unoriented plaquettes. This is the 't Hooft scaling: beta is fixed when N grows. Standard Wilson coupling: beta_W = N^2 beta (weight exp((beta_W/N) Re Tr U_p)); for SU(2), beta_W = 4 beta. Gross-Witten: beta = 2/lambda, one-plaquette transition at beta = 1.

z = exp(2 pi i/N). For an integer j: alpha_j = 2 pi j/N. For U in SU(N) with eigenangles theta_i in (-pi, pi]:

  C(U) = Re Tr U = sum cos theta_i,   S(U) = Im Tr U = sum sin theta_i (the tilt, N Im tr U),   n(U) = (1/2 pi) sum theta_i (an integer, row 1730 Lemma C5).

**Gain.** G_j(U) = N beta [ Re Tr(z^(-j) U) - Re Tr U ] = N beta [ sin(alpha_j) S(U) - (1 - cos alpha_j) C(U) ]. With V = z^(-j) U (the core):

  G_j(U) = N beta [ (1 - cos alpha_j) C(V) + sin(alpha_j) S(V) ].          (G)

Proof: Re Tr U = Re(z^j Tr V) = cos(alpha) C(V) - sin(alpha) S(V). QED. G_j(U^-1) = G_(-j)(U). For V = 1: G_j = 2 N^2 beta sin^2(pi j/N); for j = 1 this is 13.5 beta (N = 3), 16 beta (N = 4), and it rises to 2 pi^2 beta.

## 3. Rung (VORT)

### 3.1 Audit of the statement. PROVED

Row 1730 writes: "There are c_v > 0 and C, depending on beta only, such that ... P(n_p != 0) <= C exp(-c_v beta)". With C a function of beta this holds with C = exp(c_v beta). The statement that the ladder needs is:

**(VORT), corrected.** There are absolute constants beta_0, C, c_v > 0 such that for all beta >= beta_0, all N >= 3, and all plaquettes p in the stated class of regions and boundary conditions: P(n_p != 0) <= C exp(-c_v beta).

The class of boundary conditions cannot be "all" (3.2). The lower bound side: a thin vortex on one link costs about 6 times 2 pi^2 beta, so no bound better than exp(-c beta) holds (ARGUED).

### 3.2 Three forms that are false or empty

**A2. All boundary conditions: false. PROVED.** N >= 3. Let the region be one link e. Fix all other links to 1, except one link f of one plaquette p at e, with U_f = z (a centre element). Then U_p = z U_e (or its conjugate form, by orientation), and the five other plaquettes at e are U_e. The law of U_e is Z^-1 exp(N beta Re Tr((5 + z) U_e)) dU_e. Write 5 + z = r e^(i psi); 0 < psi < pi/N. On SU(N) the function Re Tr(e^(i psi) U) has its only maximum at U = 1 when |psi| < pi/N (sketch: the candidates are the critical points; among centre elements z^m the value is N cos(psi + 2 pi m/N), largest at m = 0; ARGUED for the non-central critical points). So U_e -> 1 in probability as beta -> infinity, U_p -> z, and n_p = 1 with probability that tends to 1.
The exterior here holds a thin vortex. Pinning does not exclude it: tr(z V) differs from tr V by at most 2 pi/N, below every pinning scale eps when N > 2 pi/eps. For a plaquette inside a larger region, with an exterior vortex sheet that enters the region: ARGUED, the sheet goes through the region thin when its cross-section is below N plaquettes (3.8), and then P(n_p != 0) is a power of the region size, not exp(-c beta).
So (VORT) needs a class: the periodic torus (3.4 to 3.7), or exteriors with no forced flux. Lemma V1 below is the part that holds for all exteriors.

**A3. SU(2). PROVED.** For U in SU(2) the eigenangles are theta and -theta, or pi and pi. So n(U) = 0 except at U = -1, a null set. Also Im tr U = 0 and the relation (Q) of row 1730 reads 0 = 0. The SU(2) centre vortex is U_p near -1: both eigenvalues near -1 with n = 0. It is the event of the sharper form of (VORT), not of the first form.
For N >= 3 the centre elements z^j, 0 < |j| < N/2, have all eigenangles 2 pi j/N and n = j. So for N >= 3 the event n_p != 0 holds the thin centre vortices. It also holds other events (3.7).

**A4. Strong side, N -> infinity. ARGUED.** For Haar measure on U(N), sum theta_i = 2 Im log det(1 + U), and Im log of the characteristic polynomial is Gaussian in the limit with variance (1/2) log N (CITED from memory, UNVERIFIED: Keating and Snaith, about 2000). SU(N) is U(N) conditioned on sum theta_i in 2 pi Z. So the variance of n is about (log N)/(2 pi^2) and P(n = 0) -> 0. The same is expected for every beta where the density of plaquette eigenvalues at -1 is positive (in the one-plaquette twin: beta < 1). The effect is slow. Float guide, Haar SU(3): P(n != 0) = 0.0249. Twin SU(3) (twin3.py, floats): 2.5e-3 at beta = 0.5, 6.2e-5 at beta = 1, 4.6e-9 at beta = 2, 1.9e-18 at beta = 4.
So the corrected (VORT) is meant on the side where the plaquette spectrum has a gap at -1.

### 3.3 Lemma V1 (twist identity). PROVED

Let F be a finite set of links. Let the law of (U_e), e in F, given all other links, be Z^-1 exp(S) prod dU_e (Wilson conditional law; any exterior). Let k: F -> Z_N, k = 0 outside F, and (dk)_p the oriented sum of k around p. Put

  Gamma_k(U) = sum_p N^2 beta [ Re tr( z^(-(dk)_p) U_p ) - Re tr U_p ] = sum_p G_((dk)_p)(U_p).

Then E[ exp(Gamma_k) | exterior ] = 1 and P( Gamma_k >= g | exterior ) <= e^(-g) for every g.

Proof. The map T: U_e -> z^(-k_e) U_e keeps the Haar measure of each link, and U_p o T = z^(-(dk)_p) U_p. So S o T - S = Gamma_k and the integral of exp(S + Gamma_k) = the integral of exp(S o T) = Z. Markov. QED.

Remarks.
1. With F = {e} this is (Z-lin) of row 1724 with F = 1. V1 is its form for a whole sheet.
2. Gamma_k is the gain when the thin vortex sheet with flux dk is removed. V1 is a Peierls bound for thin sheets that are coboundaries inside the free region, for every exterior and every N. It has no entropy factor because it bounds one sheet.
3. One link, every exterior (PROVED): P( sum_{p at e} G_j(U_p) >= g ) <= e^(-g). Since C <= N: P( sum_{p at e} S(U_p) >= 6 N tan(pi j/N) + s ) <= exp(-N beta sin(2 pi j/N) s), 0 < j < N/2. This is the tail form of Lemma Z of row 1722 (which bounds the mean by 6 tan(pi/N) per unit of N).
4. What reads the group. For U(N), and for U(1), T may use every phase e^(-i phi k_e), phi real. Then the same proof gives a Gaussian tail: P( sum_p S(U_p) >= s ) <= exp(-beta s^2/12) (optimise phi; the leading order at small phi). For SU(N) the smallest phase is 2 pi/N. So the bound starts at the level 6 N tan(pi/N), about 6 pi. The method is the same for all groups. The group enters only as the set of allowed phases.

### 3.4 Theorem V2 (one plaquette, torus). PROVED given the chessboard estimate

Periodic torus (Z/L)^4, L even, N >= 2, beta > 0, Wilson law. For every plaquette p and every integer j:

  E[ exp( G_j(U_p) ) ] <= 1,   so   P( G_j(U_p) >= g ) <= e^(-g).

Proof. Let p lie in the 12-plane. Use reflections in the planes x_1 = integer and x_2 = integer (through sites) and x_3, x_4 = half-integer (through the middle of links). The tiles are the boxes [a, a+1] x [b, b+1] x (c - 1/2, c + 1/2) x (d - 1/2, d + 1/2); each holds one 12-plaquette.
(i) Reflection positivity. Site planes: given the links in the plane, the two sides are independent and mirror images, because each plaquette is on one side or in the plane; so E[F theta F] = E[ E[F | plane]^2 ] >= 0 for real F of the closed half-space (PROVED). Link planes: CITED from memory, UNVERIFIED (Osterwalder and Seiler, 1978); sketch: fix the gauge so that the crossing links are 1; each crossing plaquette is Re Tr(A theta(A)^*), a sum of products f theta(f) with real f; expand the exponential.
(ii) Chessboard estimate (CITED from memory, UNVERIFIED: Froehlich, Israel, Lieb, Simon, 1978): for f >= 0 a function of one tile, E[f] <= ( E[ prod over tiles of the reflected copies of f ] )^(1/L^4).
(iii) The copies. A reflection in x_1 or x_2 reverses the orientation of the plaquette; a reflection in x_3 or x_4 does not. f = exp(G_j) is a class function with G_j(U^-1) = G_(-j)(U). So the product over the tiles is exp( sum_q G_(j s(q))(U_q) ), q over all 12-plaquettes, s(q) = (-1)^(x_1 + x_2).
(iv) Put k on the 2-links only: k(x, e_2) = j (-1)^(x_2) if x_1 is odd, 0 if x_1 is even. L is even, so k is well defined on the torus. For the 12-plaquette q at x, (dk)_q = k(x + e_1, e_2) - k(x, e_2) = j (-1)^(x_1 + x_2) = j s(q) (both parities of x_1 checked). On every other plaquette dk = 0: the 1-, 3- and 4-links carry 0 and k does not depend on x_3, x_4. So the product in (iii) is exp(Gamma_k), and E[exp(Gamma_k)] = 1 by V1. QED.

Notes. The pattern is a checkerboard of vortices and antivortices with total flux zero, so no condition "N divides L" is needed. Both citations are standard but I did not open them; this row has no web. The theorem must be rebuilt in the repository before it is used (the lane rule). V1 and Remark 3 do not need them.

### 3.5 Corollaries of V2. PROVED given V2

**V2a (thin vortices).** Let N >= 3, 0 < |j| < N/2, w in (0, 1], t >= 0. By (G), if U_p = z^j V with Re tr V >= w and |S(V)| <= t, then G_j(U_p) >= N beta |sin alpha_j| ( N tan(|alpha_j|/2) w - t ). So

  P( U_p = z^j V, Re tr V >= w, |N Im tr V| <= t ) <= exp( - N beta |sin alpha_j| ( N tan(|alpha_j|/2) w - t ) ).

With w = 1/2 and t = |j| the exponent is at least 1.48 beta |j|. Proof of the number: for |alpha| <= 2 pi/3, by concavity N |sin alpha_j| >= (3 sqrt(3)/2)|j| and N tan(|alpha_j|/2) >= pi |j|, so the exponent is at least (3 sqrt(3)/2)(pi/2 - 1) j^2 beta = 1.483 j^2 beta. For |alpha| > 2 pi/3: N |sin alpha_j| >= N sin(pi/N) >= 3 sqrt(3)/2 and N tan(|alpha|/2)/2 - |j| >= (sqrt(3)/2 - 1/2) N, so the exponent is at least 0.95 N beta >= 1.9 |j| beta. QED.
At V = 1: P(U_p near z^j) is at most about exp(-2 N^2 sin^2(pi j/N) beta), that is exp(-13.5 beta) at N = 3 and exp(-2 pi^2 beta) for large N. This is the weight of the Z_N gauge theory of row 1730 section 3.3, now as a bound.

**V2b (tilt).** Since C <= N: P( S(U_p) >= N tan(pi j/N) + s ) <= exp( - N beta sin(2 pi j/N) s ), 0 < j < N/2, s >= 0, and the same for -S. With j = 1: the level is N tan(pi/N) (5.20, 4, 3.63, ..., pi) and the rate is N sin(2 pi/N) beta >= 2.59 beta. For N = 3 the level is above the largest value of S, so j = 1 says nothing there. Exponential moments: E exp(t S(U_p)) <= e^(t a)(1 + t/(c - t)) for 0 <= t < c, a = N tan(pi/N), c = N sin(2 pi/N) beta.
This is the first proved form of the guess of row 1724 section 11.3 ("pinning of N sum_p Im x_p at scale one") and of row 1730 section 3.3 ("the tilt has exponential moments of order one"). It is one-sided in size: it holds above the level pi. It gives nothing below pi.

**V2c (SU(2)).** N = 2, j = 1: G_1(U) = -4 beta Tr U. So E exp(-4 beta Tr U_p) <= 1 and

  P( (1/2) Tr U_p <= -t ) <= exp(-8 beta t) = exp(-2 beta_W t),   0 <= t <= 1, all beta > 0.

This is thin centre-vortex suppression for SU(2), with no constant.

### 3.6 Fixed N, and one bound uniform in N. PROVED given the chessboard estimate

**Lemma B (Haar ball).** For r > 0: mu_N( ||U - 1||_HS <= r ) >= (1 + 2 sqrt(N)/r)^(-2 N^2).
Proof. Take a maximal r-separated set in SU(N) for the Hilbert-Schmidt distance; M points. The balls of radius r/2 around them are disjoint in the space of complex N x N matrices (real dimension 2 N^2) and lie in the ball of radius sqrt(N) + r/2. So M <= (1 + 2 sqrt(N)/r)^(2 N^2). The closed r-balls cover SU(N) and have equal Haar measure. QED.

**Lemma E (energy against entropy).** Let A be an event for one plaquette with N - Re Tr U >= u_A on A. On the torus of 3.4, for every r > 0:

  P( U_p in A ) <= exp( - N beta (u_A - 48 r^2) ) mu_N(B_r)^(-4).

Proof. Chessboard as in 3.4 (indicator of A; the copies are A or its image under U -> U^-1, with the same u_A). Numerator: at most exp(N^2 beta |P| - N beta u_A L^4). Denominator: restrict every link to B_r; then ||U_q - 1|| <= 4 r and N - Re Tr U_q = (1/2)||U_q - 1||^2 <= 8 r^2 for each of the 6 L^4 plaquettes; there are 4 L^4 links. QED.

**Theorem V4 (fixed N).** If n(U) != 0 then sum theta_i^2 >= 4 pi^2/N and N - Re Tr U >= (2/pi^2) sum theta_i^2 >= 8/N. With r^2 = 1/(12 N):

  P( n_p != 0 ) <= (1 + 4 sqrt(3) N)^(8 N^2) exp(-4 beta),   all beta > 0, N >= 3.

Sharper event. If an eigenangle has |theta| >= pi - gamma, then N - Re Tr U >= 2 - gamma^2/2. With r^2 = 1/48:

  P( an eigenvalue of U_p within the angle gamma of -1 ) <= (1 + 8 sqrt(3 N))^(8 N^2) exp( - N beta (1 - gamma^2/2) ).

These prove (VORT) and its sharper form for each fixed N, for beta above about 2 N^2 log(7 N) and above about 8 N log(14 sqrt N). In the 't Hooft scaling that is not a fixed range. The loss is the entropy of N^2 degrees of freedom against an energy of order one.

**Lemma V6 (uniform in N).** A = {Re tr U < 1/2}, u_A = N/2, r^2 = N/192: P( Re tr U_p < 1/2 ) <= exp( - N^2 (beta/4 - 8 log(1 + 2 sqrt(192))) ) <= exp(-N^2 beta/8) for beta >= 215 (8 log(28.72) = 26.86). Here the energy is of order N^2, so the entropy is paid for all N at once.

### 3.7 (VORT) uniform in N: reduction to one lemma

Define the core of a plaquette: core_p = z^(-n_p) U_p. By V2a and a sum over j:

  P( n_p != 0 ) <= 2 e^(-1.48 beta)/(1 - e^(-1.48 beta)) + P( n_p != 0 and [ Re tr core_p < 1/2 or |N Im tr core_p| > |n_p| ] ).     (PROVED given V2)

**(CORE), OPEN.** There are absolute beta_0, C, c such that for beta >= beta_0 and all N >= 3, on the torus: P( n_p != 0, and Re tr core_p < 1/2 or |N Im tr core_p| > |n_p| ) <= C exp(-c beta).

With (CORE) the corrected (VORT) holds on the torus with c_v = min(c, 1.48) (PROVED implication).

What (CORE) says. A winding is either a thin vortex (a centre element times a core that looks like a plaquette without winding), or it is carried by the nonlinear part of the eigenvalues: a tilt of the core beyond about pi j, or a core far from 1. Examples of the second kind: three eigenvalues at angle 2 pi/3 and the rest at 0 (n = 1; the core has tilt -3.7); two eigenvalues that pass through -1.
Why the twist cannot prove it (PROVED by the form of V2b): the twist compares U_p with z^(-j) U_p, and the tilt changes by about 2 pi j under it. So it bounds the tilt above the level pi only. (CORE) needs the tilt of a core at a level below pi. For U(N) the continuous twist gives the Gaussian tail at every level (3.3 Remark 4); for SU(N) the lattice of twists has spacing 2 pi/N and the question below one spacing is not a centre question.
Why (CORE) is expected for large beta (ARGUED): for a plaquette near 1 with n = 0, S = -sum (theta_i - sin theta_i), a signed cubic statistic. Its variance is N^2 Var(tr f(U_p)) for a fixed function f, which is of order one at large N (factorisation) and of order beta^-3. So the event has the form exp(-c beta^3). A proof needs a deviation bound for N tr f(U_p) at scale one, uniform in N. That is a moderate-deviation statement between pinning (scale eps, speed N^2) and the central limit scale. No tool in this ladder gives it; the action is not convex for beta > 1/12 (row 1717 as quoted in row 1730).
What is proved toward it: Lemma V6 (the real part of U_p itself, not of the core, for beta >= 215); V2b (tilt above pi); Theorem V4 (all of it at fixed N).

N = 3 note (guide, twin3.py): a version of the split that compares S(U_p) with 2 pi n_p (not the tilt of the core) is useless at small N: at N = 3 every winding has 2 pi - S >= 3.68. The core form above does not have this defect.

### 3.8 Thin against thick, and SU(2). ARGUED unless marked

**Energy of a unit vortex (PROVED as a computation for one family).** Thin: one plaquette equal to z costs N^2 beta (1 - cos(2 pi/N)), about 2 pi^2 beta. Thick: spread the same holonomy over A plaquettes along the shortest geodesic from 1 to z, with eigenangles (2 pi/(N A)) (1, ..., 1, 1 - N) on each. Then n = 0 on each plaquette (for A > 2) and the cost is about N beta A (1/2)(2 pi/(N A))^2 N (N - 1) = 2 pi^2 beta (N - 1)/A. So a thick vortex is cheaper than a thin one only when it is wider than about N plaquettes. The cosine is periodic and the geodesic length to z is of order one in N^(1/2) units, so the thin form wins at widths below N.
Consequences (ARGUED). (a) At large N in the 't Hooft scaling, centre flux is carried by thin sheets, with weight exp(-2 pi^2 beta W(p) j^2) per plaquette: a Villain-type integer gauge theory with stiffness 4 pi^2 beta W(p). It is frozen (rare closed sheets) for stiffness of order one and above, so (VORT) is expected for all beta of order one on the gapped side. (b) n_p is the right variable only for N large. At fixed N and beta -> infinity the vortices that matter are thick, they have n_p = 0, and (VORT) does not see them.

**SU(2) and the crux card.** For SU(2) the first form of (VORT) is empty (A3). The sharper form is V2c: P((1/2) Tr U_p <= -t) <= exp(-2 beta_W t), PROVED given V2. At the card's couplings (beta above 2^2800) thin vortices do not occur. The neutral sector of the card is the range of the average over the centre twists k with dk = 0 and nonzero class (spatial centre translations); these are exact symmetries, Gamma_k = 0. Lemma V1 uses the twists with dk != 0 and measures their cost. So V1 with dk = 0 is the symmetry that defines the neutral sector, and V1 with dk != 0 is thin-vortex suppression.
Twin test (card section 3): V2c holds line for line for compact U(1) (twist by -1, or by any phase: P(cos theta_p <= -t) has the same bound). So thin-vortex suppression reads the operation, not the law. It is not an input to the purity bound. The disorder that makes a gap in SU(2) is in thick vortices, which have n_p = 0 and plaquettes near +1; no statement of this row bounds or uses them.

## 4. Rung (RESP-Q)

Statement of row 1730: (RESP-Lip) of row 1724 section 11.3 with the SU(N) operator D^e, no centre row, and the row "delta(Theta_p^(J)) = 0" on the response class.

Notation. For an odd trigonometric polynomial P(theta) = sum_{j=1}^{J} c_j sin(j theta) put Theta_p^P = (1/N) sum_i P(theta_i(U_p)) = sum_j c_j Im tr U_(p^j). For a function delta on loops: delta(Theta_p^P) = sum_j c_j (delta(p^j) - delta(p^-j))/(2i). Omega_gamma(p) is the event that no eigenvalue of U_p is within the angle gamma of -1.

### 4.1 Proposition Q1 (the row has a source). PROVED

By definition (1/N) sum_i theta_i(U_p) = 2 pi n_p/N for every configuration. So for every P,

  Theta_p^P - 2 pi n_p/N = (1/N) sum_i ( P(theta_i) - theta_i ) =: E_p^P,   |E_p^P| <= eps_P(gamma) on Omega_gamma(p),   |E_p^P| <= M_P always,

with eps_P(gamma) = sup over |theta| <= pi - gamma of |P - theta| and M_P = sup |P - theta|. For every response functional rho and every spectator product Y (W real, so the centring constants drop):

  rho(Theta_p^P Y) = (2 pi/N) rho(n_p Y) + rho(E_p^P Y),   |rho(E_p^P Y)| <= eps_P(gamma) |rho|(|Y|) + M_P |rho|( 1[not Omega_gamma(p)] |Y| ).        (QR)

An explicit P (PROVED): c_j = 2 (-1)^(j+1) r^j / j with r = 1 - (log J)/J. Then eps_P(gamma) <= 2 (log J)/(J sin gamma) + 2/(J log J) for J >= 3. Proof: sum over all j is 2 arg(1 + r e^(i theta)); its r-derivative is 2 sin(theta)/|1 + r e^(i theta)|^2, at most 2/sin(gamma) on the arc; the tail is at most 2 r^(J+1)/((J+1)(1 - r)). QED. The rate exp(-c gamma J) of row 1730 needs a different polynomial (best approximation of an analytic function on an arc); ARGUED, not built.

Consequences (PROVED).
1. The homogeneous row is not true for the response. Its defect is the vortex response (2 pi/N) nu_Y(p), nu_Y(p) = rho(n_p Y), plus the truncation term.
2. (VORT) alone gives an absolute bound for the defect and no decay. For rho = Cov(., g): |nu_Y(p)| <= 2 sup|g| (E n_p^2)^(1/2) (E|Y|^2)^(1/2). Used as a residual this is a floor of order P(n_p != 0)^(1/2)/N with no factor e^(-mR). It is the floor tau/N of row 1730 Lemma C4(b), times the square root of the vortex rate. It stays far above exp(-c N^(2/3)).
3. So the row must be written with its source, and the source needs its own relative bound:

**(VORT-R), OPEN.** In the setting of Theorem R there are theta with kappa theta < 1/2 and C such that for all Y, p with links in G0: (2 pi/N) |rho(n_p Y)| + |rho(E_p^P Y)| <= theta w((p), Y) Psi + C tau w((p), Y) e^(-m R).

It has the form of (T1-C), with one difference: the left side now has the small factor of (VORT). It asks that the response of a rare local event is a small multiple of the responses of short loops near it. The indicator of n_p != 0 is a class function of degree of order N; so this is again the step from short-loop responses to an event, the kind of step that (CONV) of row 1730 names. GUESSED route: Lemma V1 for sheets, rho(F) = rho((F o T) e^(Gamma_k)), turns the response of a vortex event into the response of a vortex-free event times a tilt; with the tilt bounded as in V2b this is a polymer expansion in thin sheets with activity at most exp(-1.48 beta) per plaquette (V2a). Not built; it needs (CORE) and rung T3.

### 4.2 Proposition Q2 (in the product-weight class the row is void). PROVED as logic

Setting: the weights of Theorem R, w(l) = a^|l|/|l|^2 times e^(m lambda), a > 1. Let (RL0) be (RESP-Lip) with the operator D^e and no centre row and no winding row, on a class Cl that is closed under a change of the value at the two loops p^J, p^-J. Let (RQ_J) be the same with the rows delta(Theta_p^P) = 0, P of degree J with c_J != 0.

Claim. Let delta_0 in Cl with weighted norm 1, weighted residual r, and row values v_p = delta_0(Theta_p^P) with |v_p| <= V e^(m lambda(p)). Then there is delta' in Cl with all rows zero, norm >= 1 - s_J and residual <= r + s_J, where s_J <= C(beta, a, m) (V/|c_J|) J^3 a^(-4(J-1)). So kappa(RQ_J) >= (1 - s_J)/(r + s_J).

Proof. Put delta'(p^J) = delta_0(p^J) - i v_p/c_J and delta'(p^-J) = delta_0(p^-J) + i v_p/c_J for every p; no other value changes. Different plaquettes give different loops, so every row is now zero. The norm changes by at most (V/|c_J|)(4J)^2 a^(-4J). The residual delta - D^e delta changes only in rows where the loop p^J or p^-J enters: the row of p^(+-J) itself (coefficient 1, weight (4J)^2 a^(-4J)); rows of loops l with l (+-) p' = p^(+-J) (coefficient at most 3 beta, |l| >= 4J - 4); rows of loops l that split with one part p^(+-J) (coefficient at most |l|, |l| >= 4J + 2, weight |l|^2 a^(-|l|)). The centre line of D^e reads p and p^-1 only and J >= 2. The Lipschitz factor: every loop in these rows passes through the sites of p, and lambda is 1-Lipschitz, so the factors e^(-m lambda) of these rows and of p differ by a bounded factor (ARGUED: I did not check the definition of lambda on sequences in row 1708). QED up to the value of C.

Meaning.
- If the rowless hypothesis (RL0) fails because of a near-kernel direction that is bounded on the powers of plaquettes (V of order J), then (RQ_J) fails too for large J, with almost the same kappa. In the weighted class the row costs nothing to satisfy, because the norm lets delta(p^J) be as large as a^(4J) and the row reads delta(p^J) with coefficient 1/J.
- Such a direction exists in the twin (4.3: the odd solution; bounded, exact-rational guide) and, ARGUED, in 4D (the tangent of a family with constant flux nu_p = n_p/N).
- So (RESP-Q), read in the class of Theorem R, does not differ from (RL0). There it does not read the group through the row; U(N) "fails the row" only in a class that the row cannot control.
- The truncation makes it worse, not better: Q1 wants J large (error (log J)/(J gamma)), Q2 says large J empties the row.

### 4.3 The intrinsic form (RESP-Q*), and the twin

The repair of Q2 puts the function sin(J theta) into the response of the plaquette spectrum. That is weight on the whole circle. The true response is not of this kind:

**Lemma Q3 (plaquette spectral measure). PROVED.** For rho and Y put sigma_(p,Y)(A) = rho( (1/N) #{i: theta_i(U_p) in A} Y ). This is a finite signed measure on (-pi, pi] with delta_Y(p^j) + W(p^j) rho(Y) = integral of e^(i j theta) d sigma for all integers j, total mass rho(Y), total variation at most |rho|(|Y|), and

  integral of theta d sigma_(p,Y) = (2 pi/N) rho(n_p Y).

The part of sigma outside the arc |theta| <= pi - gamma has variation at most |rho|(1[not Omega_gamma(p)] |Y|). QED (definitions).

**(RESP-Q*), the form that can have content.** Class Cl*_gamma(B): functions delta on loops such that for every plaquette p in the region there is a signed measure sigma_p on the arc |theta| <= pi - gamma with delta(p^j) = integral e^(i j theta) d sigma_p for all j != 0 and variation at most B. Rows: the D^e rows of (RESP-Lip), and for every p the exact row integral theta d sigma_p = q_p, with sup_p |q_p| 16 a^-4 e^(-m lambda(p)) as one more entry of the maximum on the right side (as the centre row is in (RESP-Lip); the normalisation of this entry is a choice). No truncation is needed: on the arc the function theta is bounded and continuous.
In this class the repair of Q2 is not allowed (sin(J theta) d theta is not on the arc and has variation of order J V). The price: B is an a priori bound in total variation (from (AP): tau times the product of the b(l_i)), not a multiple of Psi. I did not prove that Theorem R runs with this class; the proof of form 11.3 takes any class that holds the functions l -> rho(x_l Y), so it does (ARGUED: same proof, the class is used only as a domain).

**Twin, N = infinity (one matrix V, loops V^h).** The planar equations (PROVED from the Schwinger-Dyson identity of SU(N) for F_a = Tr(T_a V^h), with sum_a (T_a)_ij (T_a)_kl = -delta_il delta_jk + delta_ij delta_kl/N): for h >= 1,

  sum_{j=1}^{h} W_j W_(h-j) + (beta/2)(W_(h+1) - W_(h-1)) - (beta/2) W_h (W_1 - W_(-1)) = 0,   W_0 = 1.

The last term is the SU(N) term. Check: W_1 = 1 - 1/(2 beta) gives W_2 = (1 - 1/beta)^2 (exact, guide.py). Linearise at a real solution in the odd sector, delta_(-h) = -delta_h:

  delta_(h+1) = delta_(h-1) + 2 W_h delta_1 - (2/beta)( delta_h + 2 sum_{j=1}^{h-1} W_(h-j) delta_j ).

(a) PROVED: the odd solutions of the linearised equations are a line, fixed by delta_1. For U(N) the term 2 W_h delta_1 is absent and the trace-direction equation gives beta delta_1 = 0; SU(N) has no such equation.
(b) Exact-rational guide (guide.py, h <= 59, delta_1 = 1). SU(N), beta = 2: delta_h = 0.5, 0.375, 0.246, -0.176, -0.125, -0.104 at h = 2, 5, 10, 20, 40, 59: bounded, slowly decaying. The winding row sum_j (2 (-1)^(j+1)/j) delta_j has partial sums near 1.385 (beta = 2) and 1.150 (beta = 4): not zero. Times 2 pi W_1 these are 6.53 and 6.32, near 2 pi, as for a tangent that is close to a rigid rotation of the spectrum by 2 pi nu.
(c) The same recursion without the SU(N) term (U(N)): delta_h is near 0.65 (-1)^h, an atom at -1, outside the spectrum.
So in the twin (GUESSED from (b); PROVED only as the count (a)): the rowless SU(N) hypothesis has a kernel direction inside the spectral class; it is the winding tangent; the exact row of (RESP-Q*) is not zero on it and removes it. This agrees with row 1730 section 3.3 item 3 and row 1724 section 11.1 item 3. It is a statement about a line in one model. It gives no kappa and no 4D information.

### 4.4 Status of (RESP-Q) and the one lemma

- As stated (truncated homogeneous row, class of Theorem R): the row is false for the response by the vortex source (Q1), and void as a restriction (Q2). So the stated form is not the right rung. It is not refuted as an inequality: where (RL0) holds, it holds.
- Corrected rung: (RESP-Q*) (4.3) as the linear hypothesis, plus (VORT-R) (4.1) as the bound for its source row. Neither is proved at any beta in 4D. (RESP-Q*) is not refuted in the twin.
- The one precise lemma that the two rungs share is the tilt at scale below pi: (CORE) for (VORT); and for (VORT-R) the same statement for responses. What is proved is the tilt above pi (V2b), for every N.
- 4D doubt (ARGUED). The row integral theta d sigma_p = 0 says that the response has no abelian field strength at any plaquette. In U(N) the corresponding row is the Maxwell row (one row per link, a divergence). So (RESP-Q*) replaces "divergence-free" by "flat": six rows per site in place of three. It removes the photon. It does not by itself give a mass to anything else, and Theorem R still asks for the inverse bound with m > 0, which is the gap hypothesis.

## 5. What reads the group, step by step

| Step | SU(N), N >= 3 | SU(2) | U(N) | U(1) |
|---|---|---|---|---|
| Integer n_p | integer, holds the thin vortices z^j | zero almost surely (A3) | sum theta_i is a real variable; no integer | the same; N = 1 |
| Lemma V1, twist identity | phases in (2 pi/N) Z | phase pi | every phase | every phase |
| V2a thin vortices | exp(-1.48 beta \|j\|); at the centre element exp(-2 N^2 sin^2(pi j/N) beta) | exp(-8 beta t) (V2c) | no centre lattice; a rotated plaquette e^(i phi) V has the same bound for every phi | P(cos theta_p <= -t) has the same form of bound |
| V2b tilt tail | above the level N tan(pi/N) only | Im tr = 0 | Gaussian at every level, variance about 1/beta | Gaussian at every level |
| (CORE) | open; the question is below one lattice spacing of the centre | empty (tilt zero); only the real part, V6-type | not needed (the continuous twist does it) | not needed |
| V4, V6, Lemmas B, E | no group read (energy against entropy) | same | same proof | same proof |
| Row of (RESP-Q*) | integral theta d sigma_p = (2 pi/N) nu_p, small if vortices are rare | 0 = 0; the content at N = 2 is that all traces are real (odd sector absent, SU(N) term of D^e zero) | false: the first moment is the U(1) field strength response | at N = 1 the row would say that the response of theta_p is zero; false for a photon |
| Q2 (void row) | in the class of Theorem R the row does not read the group | same | same | same |

Twin verdicts (README rule and card section 3).
- V1, V2 and corollaries: the proof is the same for every group with the twist in its centre. The lines hold for U(1) and U(N), with a better conclusion. They read the operation (the one-form centre symmetry), not the law. They are true and useful bounds; they are not group-reading steps for the purity target.
- The only place in this row where SU(N) differs from U(N) in kind is the lattice of twists: spacing 2 pi/N against a continuum. Its consequence is the missing control of the tilt below pi, (CORE). For U(N) that control is the Ward identity; for SU(N) it must come from the non-abelian measure (the cubic statistic of 3.7). So (CORE) is the first statement here whose proof must read SU(N).
- SU(2): the winding rung is empty at N = 2. Thin centre vortices are suppressed (V2c) by a line that U(1) also satisfies. The neutral sector of the card is defined by the twists with dk = 0. Nothing in this row bounds thick vortices.

## 6. Open items by name

(CORE); (VORT-R); (RESP-Q*) in 4D; the chessboard estimate and the link-plane reflection positivity rebuilt in the repository (both CITED from memory here); the maximum of Re Tr(e^(i psi) U) in A2 written out for non-central critical points; the constant C(beta, a, m) of Q2 and its Lipschitz-weight step; the exponential-rate polynomial of Q1; the uniform-in-N form of the sharper event (no eigenvalue near -1), which V4 gives at fixed N only; Theorem R run with the class Cl*; the Haar statement of A4.

## Ladder update

| Rung | Change |
|---|---|
| VORT | RESTATED and SPLIT. As written (C depending on beta) it was empty; uniform in all boundary conditions it is false (one free link beside a centre-valued boundary link: P(n_p != 0) -> 1); at N = 2 its first form is empty. Corrected: absolute constants, beta >= beta_0, periodic torus or exteriors with no forced flux. VORT-thin: PROVED given the chessboard estimate (CITED from memory, to be rebuilt): E exp(G_j(U_p)) <= 1 on the even torus, every N and beta; thin vortices at most exp(-1.48 beta \|j\|); tilt tail above N tan(pi/N); SU(2): P((1/2) Tr U_p <= -t) <= exp(-8 beta t). For every exterior, with no citation: the same for a whole sheet dk and for the six plaquettes at a link (Lemma V1). VORT-fixed-N: PROVED given chessboard, P(n_p != 0) <= (1 + 4 sqrt(3) N)^(8 N^2) exp(-4 beta). VORT uniform in N: reduced to (CORE). Needs the cross-provider check |
| CORE (new) | P(n_p != 0, and Re tr(z^(-n_p) U_p) < 1/2 or \|N Im tr(z^(-n_p) U_p)\| > \|n_p\|) <= C exp(-c beta), absolute constants, N >= 3, torus. Open. It is a deviation bound for the tilt N Im tr at a scale below pi; the centre twist cannot give it. Proved toward it: Lemma V6 (Re tr U_p >= 1/2 off an event exp(-N^2 beta/8), beta >= 215) |
| RESP-Q | RESTATED. The homogeneous truncated row is false for the response (its defect is the vortex response, Proposition Q1) and void in the product-weight class of Theorem R (Proposition Q2: repair at cost J^3 a^(-4(J-1))). Replaced by RESP-Q* and VORT-R. Not proved, not refuted in 4D |
| RESP-Q* (new) | (RESP-Lip) with the operator D^e on the class of responses that have a plaquette spectral measure sigma_p on the arc \|theta\| <= pi - gamma with bounded variation; exact row integral theta d sigma_p = q_p with q_p in the residual. Twin at N = infinity: odd kernel is one line (PROVED count), in the class and not in the row's kernel (exact-rational guide). Open in 4D |
| VORT-R (new) | Relative bound for the vortex response (2 pi/N) rho(n_p Y) and the arc term, of the form theta Psi + C tau e^(-mR). Open. Without it (VORT) gives a floor of order P(n_p != 0)^(1/2)/N |
| T1-C | No change to the refutation. Its guess "pinning of N sum_p Im x_p at scale one" is now proved one-sided above the level 6 N tan(pi/N), for every exterior (Lemma V1 Remark 3) |
| T3 | New demand from 3.2 and 4.1: exteriors with forced centre flux, and a polymer expansion in thin sheets (activity at most exp(-1.48 beta) per plaquette by V2a) |
| Crux card (SU(2)) | Thin centre vortices are suppressed by a line that compact U(1) also satisfies; it fails the twin test as a group-reading step and is not an input to the purity bound. The winding rung is empty at N = 2 |

RESULT: (VORT) proved in part, not uniform in N; (RESP-Q) restated, not proved, not refuted. PROVED (author only; chessboard estimate cited from memory): the centre twist is an exact change of variables, so on the even torus E exp(G_j(U_p)) <= 1 for every N and beta; thin vortices cost exp(-1.48 beta |j|); the tilt N Im tr U_p has a tail above pi; SU(2): P(Tr U_p/2 <= -t) <= exp(-8 beta t). Fixed N: P(n_p != 0) <= (1+4 sqrt(3) N)^(8N^2) exp(-4 beta). Uniform N reduces to (CORE), the tilt below pi, open. (VORT) as written was empty; false for all boundary conditions; empty at N = 2. (RESP-Q): its row has the vortex response as source and is void in Theorem R's weighted class; replaced by (RESP-Q*) on a spectral-measure class plus (VORT-R), both open. The twist bounds hold for U(1) too.
