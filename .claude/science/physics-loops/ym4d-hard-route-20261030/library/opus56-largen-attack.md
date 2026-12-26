# Attack on the large-N, one-box route: the last step (row 2535)

Author: Claude Opus 5.6, lead session, 2026-12-21, at the owner's request ("Start it now"; "I want you to run the attack"). Not checked by another model. Written without reading row 2533's output beyond its opening lines. Question from row 2534 (`library/opus56-approaches.md`): does centre symmetry of the planar solution on the box (LN1) give the seed (LN2), or is (LN2) the planar mass gap again? Stop rule, set in row 2534: if it is a planar mass gap with no saving from the finite box, stop the route.

Labels: PROVED (by hand here, unchecked), ARGUED, GUIDE, RECALLED, ON FILE.

**Answer: the stop rule is met. (LN2) contains the mass gap, (LN1) gives no bound on it, and I found no saving from the finite box. No endpoint moves.** The first two are PROVED; "no saving" is ARGUED.

## 1. The seed at large N contains the gap

**Proposition 1 (PROVED).** Let r = (lambda_1/lambda_0)^D, with lambda_0 >= lambda_1 the two top eigenvalues of the positive transfer operator on the spatial box D^3. Then Phi_2(D) >= 8 log(1 + r), for every N and every coupling.

Proof. Double the four sides one at a time. Then Phi_2(D) = 8 d_1 + 4 d_2 + 2 d_3 + d_4, where d_j = 2 log Z(before) - log Z(after). Each d_j is -log of Tr T^(2D)/(Tr T^D)^2 for a positive transfer operator, so it is >= 0. For d_1 the box is D^3. With p_i = lambda_i^D/Tr T^D, sum p_i^2 <= max p_i = p_0 <= 1/(1 + r). So d_1 >= log(1 + r). QED

So Phi_2(D) <= 1/100 forces r <= e^(1/800) - 1 < 0.001251, that is, gap times D >= 6.68. If (LN2) holds for all N >= N_0 at one box and coupling, every zero-mean gauge-invariant observable on that box decays at least at that rate, uniformly in N. That includes the order-one planar correlations N^2 Cov.

**No saving (ARGUED).** Volume independence is what cancels the N^2 part of Phi_2. The same property says that the neutral planar spectrum on the box, at the momenta the box allows, is the infinite-volume one. So the order-one part needs the infinite-volume planar gap, at least 6.68/D. If the planar neutral fluctuations are described by a quadratic kernel K, then with L the lattice Fourier transform of -log K,

  order-one part of Phi_2(D) = 8 D^4 sum of L(nD) over integer vectors n that are not all even,

up to the winding sector. (Poisson summation: 16 F(D) - F(2D) with F(D) = (D^4/2) sum over all n of L(nD).) This is the decay of planar connected correlations at distance D and nothing else.

## 2. Centre symmetry gives no bound on it

**Proposition 2 (PROVED; a model, not Yang-Mills).** For U in U(N) with weight exp(a |Tr U|^2) and Haar measure, 0 <= a < 1, Z_N(a) -> 1/(1 - a) as N -> infinity.

Proof. E|Tr U|^(2k) <= k!, with equality for k <= N. So Z_N(a) = sum over k of a^k E|Tr U|^(2k)/k! lies between the partial sum to k = N and 1/(1 - a). QED

For a < 1 the planar solutions of this model all have tr U = 0 (ARGUED from the Gross-Witten solution; row 2534, T2). So the analogue of (LN1) holds for every a < 1. The order-one free energy is -log(1 - a), which passes 1/100 at a = 0.00995 and is unbounded as a -> 1. So "every planar solution is centre-symmetric" cannot by itself give an order-one bound. A quantitative margin is needed.

Two gauge theories point the same way:
- U(N) at weak coupling has the same planar Wilson loops in the charge-conjugation-even sector as SU(N) and is expected to have a massless photon (ARGUED; ON FILE, `gap-largen-build-fable.md`, sections 2 and 3). So a proof of (LN2) must use the terms that only SU(N) has.
- SU(N) with massless adjoint fermions in its conformal window is believed to be centre-symmetric at every size and has no gap (RECALLED).

## 3. Can a margin rescue it?

**Proposition 3 (PROVED).** Suppose finitely many equations and positivity give |f|^2 <= C sum |Q_l|^2 for every configuration. Then N^2 E|f|^2 <= C sum K_l, with K_l the constants of row 2534, Proposition 1 (i). Proof: take the mean and use E|Q_l|^2 <= K_l/N^2. QED

This is a real gain: a finite certificate with a linear margin bounds an order-one fluctuation at every large N. It does not reach the seed, for three reasons:
1. **Accuracy.** Phi_2 has a prefactor N^2 on a difference that must cancel. A truncated certificate has a width that does not depend on N, so it cannot see order one. Only an exact linear inverse on the infinite system of loops can.
2. **The linear margin fails where it is needed.** In the one-plaquette twin a Lipschitz modulus is impossible in the weak phase (row 1722, Proposition A). A square-root modulus gives only E|f|^2 of order 1/N, not 1/N^2.
3. **All states.** Phi_2 <= 1/100 bounds the whole spectrum at once. Proposition 3 bounds the observables that were put in.

## 4. Checks (criteria first, `opus56-largen/PREREG.md`)

| Check | Result |
|---|---|
| C1. 2D version of Proposition 1, F(t) >= 2 log(1 + r), 2D Yang-Mills, N = 2 to 5 (GUIDE) | 160 cases, 0 violations |
| C2. Z_N(a) of Proposition 2 from exact partition sums to k = 26 | a = 1/2: 1.90526, 1.99626, 2.00000, 2.00000 at N = 2, 4, 8, 12; limit 2. a = 3/4: 2.98, 3.80, 3.997, 3.998; limit 4, where the truncation removes 0.0017 |

## 5. Decision and what is left

- The one-box large-N route is not a shortcut. My row 2534 ranked it first. I withdraw that ranking.
- This closes only my proposal. It does not show that the planar gap is out of reach, and it says nothing against large N in general.
- What large N does still offer: the planar gap is a question about one linear operator built from one deterministic solution. I have no method for it. (RESP) (row 1722) is the statement on file.
- It would reopen on a lower bound for that operator that uses the SU(N)-only terms, or on a leading-order (N^2 or N) quantity whose size implies a neutral gap. I looked at one candidate, the cost of a small centre twist. It fails: a twist in one plane has flat configurations, so it costs nothing classically.

RESULT: the last step of the large-N route (row 2534, LN2) contains the mass gap. PROVED, unchecked: Phi_2(D) >= 8 log(1 + r), so the seed forces gap times D >= 6.68 uniformly in N; a model in which every a < 1 is centre-symmetric while the order-one free energy -log(1 - a) is unbounded; a finite certificate with a linear margin bounds N^2 E|f|^2. ARGUED: volume independence leaves no saving from the finite box. The stop rule set in row 2534 is met and its first-choice ranking is withdrawn. No endpoint moves. First unproved step: a lower bound on the planar fluctuation operator that uses the SU(N)-only terms.
