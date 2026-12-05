# Row 1861: (E3), the remainder constant of the one-step coupling recursion (gap-weak-e3-fable)

Status: done 2026-11-29 (author only: Claude Fable 5.2; not checked by another model; no Lean check). Pinned commit f072fc1d4.

Credit. The block average and the renormalization method are Tadeusz Balaban's. The account and the Lean release are by Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text). Lemma A is row 1859's. Equations (1), (2), (3), (7), (10), (14) quoted below are row 1827's (gpt-6.2-astra), with the verdicts of check 1831. Equation (3) of row 1855 is reused in section 2.

## Summary

- **No constant C is proved. No weak floor y_a follows.** The weak endpoint of the band stays the existential release floor y_F.
- **Readout.** I use the purity readout D of the card, computed from the eight twisted partition functions. Lemma A carries it exactly. So no kernel, pin or Jacobian can change it (Proposition J). This answers the warning of row 1799.
- **PROVED (Theorem 1).** For every coordinate that is a function of exactly carried data, the "coupling recursion" of the blocked actions is the box-size sequence of the bare Wilson law: y_k = Y(L^k n, beta). The block of Lemma A does not enter (E3) at all.
- **PROVED (Theorem 2).** Read on the torus that is being blocked (fixed physical box), the decrement is exactly zero. Then r = b log L for every y, and no C exists.
- **PROVED from row 1827's (1)-(3) (Theorem 3).** Read at a fixed lattice size, with constants that do not depend on the torus (item (iv) of (W-C)): no monotone coordinate h(D) obeys y' = y - b log L + r, |r| <= C/y, when b is not 0. In the Wilson-calibrated coordinate the step is y'/y -> exp(-4 (S_(Ln) - S_n)) < 1 at fixed n: the remainder grows like y. The cause is the lattice artefact of the one-loop thermal determinant. It is the same for U(1).
- **What is left (section 4, not proved).** A repaired statement (E3*) with a torus-size condition n^2 >= c y and an artefact-subtracted coordinate. It is a statement about the Wilson law alone. It is the uniform form of STEP-1 on file as open (check 1831, part D).

## 0. Plan (written first)

1. Read row 1859 in full; the band ledger; rows 1826, 1827, check 1831; row 1855; rows 1766, 1770, 1799, 1803; the crux card; the ladder README; row 1751 section 3.2.
2. Fix the readout of y' and say why its decrement is physical.
3. Prove an explicit C, or prove that no C exists for this block and readout.
4. Twins: U(1), 5D SU(2), K7. Ladder update. RESULT line.

Plan check: steps 1 to 4 done. Step 3 ended on the negative side for the form that row 1859 states. No explicit C was proved for any form.

## 1. Sources and conventions

Read in full: `library/gap-weak-step2-fable.md` (row 1859); `library/gap-band-ledger-opus.md` with its updates; `library/gap-weak-smeared-astra62.md` (row 1855); `library/gap-purity-crux-card.md`; `library/ladders/README.md`, `FLOOR.md`; row 1751 section 3.2. Read in part: `library/gap-step1-astra62.md` (row 1827), lines 1-87, 194-252, 345-408; the outline and verdict table of `library/gap-step1-check-opus.md` (check 1831); the FINISH result texts of rows 1766, 1770, 1799, 1803, 1826. I rely on the partial reads only for the CITED lines.

Conventions. beta = 4/g^2 is the Wilson coupling in the card's units (band ledger section 1). L >= 2 is the block side. n = 512 u is the spatial side, u the time extent, rho = n/u = 512. Z_0(n, t) is the neutral partition function (mean of the eight twisted ones). The readout is

  P(n, beta) = Z_0(n, 2u)/Z_0(n, u)^2,  D(n, beta) = log P(n, beta) + log(625/457).

D >= 0 is the passing condition of the card. In beta units the one-loop step is b log L with b = 11/(3 pi^2) (band ledger section 1: 11 log 2/(3 pi^2), about 0.2575, for L = 2). The coefficient 11/(8 pi^2) of rows 1826, 1827 is (3/2) b/4: it multiplies g^2 log L in D.

CITED facts.

- (A) Row 1859 Lemma A, items 3-5 (author only, unchecked; given Carbon round 2 Lemma 2.1): the cell-averaged block with the polar kernel k_a, 0 < a <= infinity, is an exact marginal. It carries each twisted partition function. So Z_0(L n, L t) of the fine law equals Z_0(n, t) of the blocked law, when L divides the periods.
- (B1) Row 1827 (1) (check 1831: HOLDS): for each fixed n = 512 u, u >= 3, as beta -> infinity,

  D(n, beta) = -(3/2) log beta - log log beta + c(rho) + 6 S_n + o_n(1),

 with S_n = sum over m != 0 in (Z/n)^3 of log tanh(u omega_n(m)/2), omega_n(m) = 2 arsinh sqrt(sum_i sin^2(pi m_i/n)).
- (B2) Row 1827 (2), (3) (check 1831: HOLDS): lim as g -> 0 of D(Ln, beta) - D(n, beta) = 6 (S_(Ln) - S_n) = C_rho (1 - L^(-2))/n^2 + O_rho(n^(-4)), with C_rho > 0. Row 1827 adds: "Even Maxwell has this lattice effect."
- (B3) Row 1827 (10), (14) (check 1831: HOLDS as a coefficient statement; two sub-steps UNVERIFIED there): the generalized g^2 coefficient K_n of D obeys K_(Ln) - K_n -> 11 log L/(8 pi^2), with g -> 0 at fixed n first. Row 1827 says that inverse-log terms can exceed g^2 and that (14) does not bound the step at a fixed g.
- (B4) Row 1827 (7): in 5D the same limit gives -(9/4) log L in log P.
- (C) Row 1855 (3): a full-flux stiffness read from the full mass is multiplied by exactly L^(d-4) under any exact normalized block, at every coupling.
- (D) Row 1799 with check 1803: a local star readout drops by 5/12 per step from the flow's Jacobian alone; the same for U(1) and 5D. Row 1855 (5): post-composing a block with a local diffeomorphism shifts the transverse Hessian of the blocked action by 8 (m + 2) t, at a fixed parent law.

## 2. The readout, and why its decrement is physical

**Choice.** The readout of an action family Phi on the torus of spatial side n is D[Phi; n], the number D above computed with the density e^Phi in place of the Wilson weight. For the Wilson law, D[W_beta; n] = D(n, beta). A coordinate is y = h(D[Phi; n]) with h a non-increasing function, h(x) -> +infinity as x -> -infinity (weak coupling is D -> -infinity by (B1)).

Why not a Hessian of the blocked action. Row 1859 item (iii) asks for a long-wave stiffness. For SU(2) on the periodic torus a uniform flux needs external data (row 1855 section 2), and the fixed-colour source fails (row 1855 (4) and section 4). The Hessian of Phi' at the identity moves under a change of the block that keeps every mass (D). So I take a readout that no such change can move.

**Proposition J (Jacobian-proof). PROVED, given (A).** Let M be any probability kernel from fine fields to coarse fields that commutes with the eight twists in the sense of Lemma A item 4 (the Lemma A block at any a; the same block followed by a twist-equivariant bijection P of the coarse field space, as in row 1855 section 5). Let Phi' be the blocked action. Then D[Phi'; n] = D[Phi; L n].

*Proof.* By (A) item 3, the integral of the blocked density over each quasi-periodic coarse field space equals the fine integral. A bijection P only renames the integration variable of a density taken with its Jacobian, so each integral is unchanged. D is a function of these integrals. QED.

So a change of D between two scales cannot come from a kernel strength, a pin, a polar projection or a flow Jacobian. This is the sense in which its decrement is physical. Section 3 shows that this is not enough: D still contains a lattice artefact that no group reads.

**Theorem 1 (the recursion is block-free). PROVED, given (A).** Fix beta and n. Let Phi^(k) be the action on side n obtained from the Wilson law on side L^k n by k steps of the Lemma A block (any a at each step). Then for every function h,

  h(D[Phi^(k); n]) = h(D(L^k n, beta)).

So the sequence y_k of any coordinate of this readout at a fixed lattice size n is Y(L^k n, beta), with Y(n, beta) = h(D(n, beta)). The step y_(k+1) - y_k is Y(L^(k+1) n, beta) - Y(L^k n, beta). It is a property of the Wilson law on two tori. The block, its kernel strength a, and the estimates (E1), (E2) of row 1859 do not occur in it.

*Proof.* Apply Proposition J k times, to the tori with time extents L^k u and 2 L^k u. QED.

**Theorem 2 (fixed physical box: zero decrement). PROVED, given (A).** Compare the fine law on side L n with its own blocked law on side n. Then D[Phi'; n] = D[Phi; L n], so y' = y for every coordinate h. In the form y' = y - b log L + r this is r = b log L for every y. For b != 0 no C gives |r| <= C/y above C/(b log L). So with this reading there is no floor.

*Proof.* Proposition J with the same torus on both sides. QED.

Theorem 2 is the purity form of (C). It says where the running is. It is not in the map Phi -> Phi' on one physical box. It is in the dependence of the readout on the lattice size at a fixed action, Theorem 1. Row 1859's item (iii) with a full-mass stiffness on the current torus therefore has delta_1 = delta_2 = 0 in 4D.

## 3. No constant C at a fixed lattice size

By Theorem 1, the statement (E3) of row 1859 with item (iv) of (W-C) ("the constants do not depend on the torus") reads, for this readout:

**(E3-h).** There are C, y_a < infinity with: for every n in {512 u : u >= 3} and every beta, if y = h(D(n, beta)) >= y_a then |h(D(L n, beta)) - y + b log L| <= C/y.

Write eps_n = 6 (S_(Ln) - S_n). By (B2), there is n_1(L) such that 0 < eps_(Ln) < eps_n for every n >= n_1 in the family (the ratio tends to L^(-2) <= 1/4).

**Lemma M. PROVED.** Let h be non-increasing on (-infinity, x_0). Let 0 < eps' < eps. Let e_1(x) -> eps and e_2(x) -> eps' as x -> -infinity. If h(x + e_1(x)) - h(x) -> c and h(x + e_2(x)) - h(x) -> c as x -> -infinity, then c = 0.

*Proof.* Put eta = (eps - eps')/4, A = eps' + eta, B = eps - eta. Then 0 < A < B. For x negative enough, e_1(x) >= B and e_2(x) <= A. Since h is non-increasing, h(x + e_1(x)) <= h(x + B) <= h(x + A) <= h(x + e_2(x)). Subtract h(x): both h(x + A) - h(x) and h(x + B) - h(x) tend to c. So phi(x) = h(x + B) - h(x + A) -> 0, and then h(x + (B - A)) - h(x) -> 0 (shift x by A). Take an integer N >= A/(B - A). Then

  0 >= h(x + A) - h(x) >= h(x + N (B - A)) - h(x) = sum over j < N of [h(x + (j + 1)(B - A)) - h(x + j (B - A))] -> 0.

So c = 0. QED.

**Theorem 3a (no torus-uniform C for one coordinate). PROVED, given (B1), (B2).** Let h be non-increasing with h(x) -> +infinity as x -> -infinity, and let b log L != 0. Then (E3-h) fails for every C and y_a. It fails already on the three sizes n, L n, L^2 n for each n >= n_1(L).

*Proof.* Z_0 is a finite positive integral of a weight that is continuous in beta, so D(n, .) is continuous. By (B1), D(n, beta) -> -infinity as beta -> infinity. So every x below some x_0 equals D(n, beta(x)) for some beta(x), and beta(x) -> infinity as x -> -infinity, because D(n, .) is bounded on bounded sets. Put e_1(x) = D(L n, beta(x)) - D(n, beta(x)). By (B2), e_1(x) -> eps_n. Assume (E3-h). Since h(x) -> infinity, the condition y >= y_a holds for x negative enough, and C/h(x) -> 0. So h(x + e_1(x)) - h(x) -> -b log L. The same argument on the pair L n, L^2 n gives e_2(x) -> eps_(Ln) and h(x + e_2(x)) - h(x) -> -b log L. Lemma M gives b log L = 0. Contradiction. QED.

**Theorem 3b (the Wilson-calibrated coordinate). PROVED, given (B1), (B2).** Fix n >= n_1(L) in the family. For beta large there is a coupling beta~ < beta with D(n, beta~) = D(L n, beta): the Wilson law on side n that has the readout of the blocked law. For every such choice,

  beta~/beta -> exp(-(2/3) eps_n) = exp(-4 (S_(Ln) - S_n)) < 1  as beta -> infinity.

So beta - beta~ >= kappa_n beta for large beta, with kappa_n > 0. No delta_2 gives y - delta_2 <= y', and no C gives |r| <= C/y.

*Proof.* Existence: for large beta, D(n, beta) < D(L n, beta) by (B2) and eps_n > 0, and D(L n, beta) -> -infinity while D(n, beta_0) is a fixed number. The intermediate value theorem gives beta~ in (beta_0, beta). Also beta~ -> infinity, because D(n, .) is bounded on bounded sets. Put G(x) = -(3/2) log x - log log x. By (B1) on both sides, G(beta~) - G(beta) -> 6 S_(Ln) - 6 S_n = eps_n. Put s = log(beta~/beta) <= 0. Then G(beta~) - G(beta) = -(3/2) s - log(1 + s/log beta), and both terms are non-negative (beta~ > 1 for large beta, so 0 < 1 + s/log beta <= 1). Their sum is bounded, so s is bounded. Then the second term tends to 0, and s -> -(2/3) eps_n. QED.

**Reading of Theorem 3.** At a fixed lattice size the weak limit of the step in D is the artefact eps_n. It is of order g^0. The asymptotic-freedom step is 11 g^2 log L/(8 pi^2), of order g^2. So at a fixed torus and large y the artefact wins, in every coordinate. The artefact has the sign of asymptotic freedom (D rises with the box). A step that only shows a decrease of a calibrated coordinate at a fixed torus can be pure artefact. This is a second trap of the kind that row 1799 found, and Proposition J does not remove it.

Size (guide; floats; ARGUED). With C_rho near pi^4 rho^5/20 (check 1831 quotes this limit), C_rho/n^2 is near 6.5 x 10^8/u^2 at rho = 512. For L = 2 the artefact is below a fraction theta of the asymptotic-freedom step only when u is above about 3.6 x 10^4 sqrt(beta/theta). On the calibrated trajectory at a fixed physical side this holds with a huge margin. On a fixed reference torus it fails for large beta. A guide script (python3 -I, floats) in a scratch directory outside the clone gave these numbers; it also gave S_(2n) > S_n at rho = 4, n = 12, 24.

**What Theorem 3 does not say.** A coordinate that depends on the lattice size, h_n(x) = h(x - 6 S_n), removes eps_n. Then (B1) decides nothing: its error o_n(1) in D is an error o(beta) in y. The step of that coordinate needs D to relative order 1/beta at each fixed box, with the inverse-log terms. That is (B3), which is a coefficient with unverified sub-steps and no bound at a fixed g.

## 4. What is left of (E3), and its size

**(E3*), not proved (ARGUED as the correct form; the 1/y rate is GUESSED).** Put y^(n, beta) = G^(-1)(D(n, beta) - c(rho) - 6 S_n). There are explicit y_a, C, c_0 such that for every beta and every n = 512 u with n^2 >= c_0 y^(n, beta): if y^(n, beta) >= y_a then

  |y^(L n, beta) - y^(n, beta) + b log L| <= C/y^(n, beta).

Facts about (E3*).

- PROVED from (B1): y^(n, beta)/beta -> 1 at each fixed n. So the Wilson law at beta has coordinate beta to leading order (item (i) of (W-C), weakly).
- By Theorem 1 it is a statement about the Wilson law alone. It is the uniform STEP-1 statement that check 1831 part D lists as open. It needs a fixed-box expansion with the inverse-log terms computed and a volume-uniform remainder. Neither is on file.
- (E1) and (E2) of row 1859 are not used anywhere in this row. They are not hypotheses under which I can prove C: they bound the blocked action, and (E3*) does not contain the blocked action. A proof of (E3*) through the blocked action would need (E1), (E2) with constants and then a small-box computation of D for the class B(y). I did not attempt it.
- The condition n^2 >= c_0 y cannot be dropped (Theorem 3). So item (iv) of (W-C) must be weakened to tori above a size of order sqrt(y).
- If the rate is only 1/log y (possible from the log log beta term of (B1)), the floor formula changes. I did not decide this. GUESSED: the rate is 1/y after the right coordinate is used.

**A lower bound on any valid C (ARGUED; the two-loop coefficient is recalled, not derived here).** If a coordinate obeys y' = y - b log L + r with |r| <= C/y and agrees with the continuum flow, then y r(y) tends to the universal two-loop value. With b_0 = 11/(24 pi^2), b_1 = 17/(96 pi^4) for SU(2) and y = 4/g^2 this is -(17/(3 pi^4)) log L. So C >= 17 log L/(3 pi^4), about 0.058 log L, and C/(b log L) >= 17/(11 pi^2), about 0.157. This bound has no use as a floor: it lies below the strong endpoint of the band. It only shows that the floor is set by the provable C, not by the true one. Row 1751 section 3.2 says the same.

## 5. Twins

| Claim | Label | 4D U(1) twin | 5D SU(2) | K7 (mixed weight near (1.5, 0.9)) |
|---|---|---|---|---|
| Proposition J, Theorem 1: the readout of the blocked law is the readout of the fine law; the recursion is Y(L^k n, beta) | PROVED given Lemma A (row 1859, unchecked) | holds verbatim (the half-turn replaces the centre) | holds verbatim (sixteen twists) | holds verbatim; the weight is not read. Not group-reading |
| Theorem 2: y' = y on a fixed physical box | PROVED given Lemma A | holds verbatim. Correct: no running | holds verbatim. The tree factor L of Lemma T is not seen by a full-mass readout of one box | holds verbatim |
| Lemma M | PROVED | no group in it | same | same |
| Theorem 3a: no torus-uniform C for one coordinate h(D) when b != 0 | PROVED given (B1), (B2) | void: b = 0. A slow coordinate (h(x) = sqrt(-x)) is then consistent with (B1), (B2): a bounded step in D gives y' = y + O(1/y). The theorem reads the group only through "b != 0" | b log L is replaced by the 5D step; by (B4) the weak limit of the step in D is -(9/4) log L plus an artefact, so the coordinate grows, as the tree factor L requires. Form (E3-h) with a 4D decrement fails at tree level (ARGUED from (B4)) | void at order-one coupling. At weak mixed couplings (B1) is not on file; ARGUED: it holds with beta replaced by beta_F + 8 beta_A/3 |
| Theorem 3b: Wilson-calibrated step beta~/beta -> exp(-(2/3) eps_n) | PROVED given (B1), (B2) | the same artefact with one colour (ARGUED from row 1827's Maxwell line; the U(1) form of (B1) is in row 1826 section 7.1, not re-read). So the twin satisfies it: the artefact reads no group | ARGUED: the artefact is present on top of the tree growth | void, as above |
| (E3*) | NOT PROVED | must fail with b > 0: K_(Ln) - K_n -> 0 (Maxwell step zero, row 1827) | must fail: (B4) | weak-coupling statement; void at K7 unless the class reaches mixed actions near the line |

Twin verdict (crux card section 3). Every proved line of this row holds for the U(1) twin or is void there. Nothing here is an input to the purity bound. The row is a statement about the form of (E3).

## Ladder update

**PROVED in this row (hand; author only; not checked).**

- Proposition J and Theorem 1 (given Lemma A of row 1859): for the purity readout D, and for any function of the twisted partition functions, the coupling sequence of the blocked actions at a fixed lattice size n is Y(L^k n, beta) of the bare Wilson law. The block does not enter (E3).
- Theorem 2 (given Lemma A): on a fixed physical box the decrement is exactly 0; r = b log L; no C.
- Lemma M, Theorem 3a, Theorem 3b (given row 1827 (1)-(3), check 1831 HOLDS): with torus-independent constants, no monotone coordinate h(D) obeys y' = y - b log L + r, |r| <= C/y; in the Wilson-calibrated coordinate y'/y -> exp(-4 (S_(Ln) - S_n)) < 1 at each fixed large n.

**CITED.** (A), (B1)-(B4), (C), (D) of section 1.

**ARGUED.** The reading of Theorem 3 and its size; the form (E3*); the lower bound C >= 17 log L/(3 pi^4); the U(1), 5D and K7 readings marked ARGUED in section 5.

**GUESSED.** The 1/y rate in (E3*).

**Not done.** No explicit C. (E3*) is not proved. The one-loop constant of the long-wave Hessian of the blocked action for the Lemma A block was not computed (a local readout; exposed to row 1799 and row 1855 (5)). n_1(L) is not explicit. Rows 1826, 1770, 1766 were read only through their result lines. No Lean check. Lemma A itself is unchecked.

**FLOOR ladder, for the lead.**

| Entry | Now on file | After this row |
|---|---|---|
| (E3) of row 1859 | y' = y - b log L + r, abs(r) <= C/y, torus-independent constants; C open | this form is FALSE for the purity readout: Theorem 2 (fixed physical box) and Theorem 3 (fixed lattice size). Replace it by (E3*) |
| (W-C) item (iii) | coordinate = long-wave stiffness | a full-mass stiffness has zero decrement in 4D (Theorem 2; row 1855 (3)). The coordinate must be read at a fixed lattice size, with the artefact 6 S_n removed |
| (W-C) item (iv) | constants independent of the torus | impossible (Theorem 3). Tori with n^2 >= c_0 y only |
| Weak endpoint | existential y_F > 2^2800 | unchanged |

**Next rungs (proposed).**

1. A cross-provider check of Proposition J, Theorems 1-3 and Lemma M. They are short.
2. (E3*) is the uniform STEP-1 statement. Its first missing piece is the fixed-box expansion of Z_0 with the inverse-log terms at relative order g^2 (check 1831 part D item 2). Without it the first step of the artefact-subtracted coordinate has no limit on file.
3. Decide (E1), (E2) only after rung 2: they do not enter (E3*) unless the proof goes through the blocked action.

RESULT: y_a: NONE (failure). No explicit C is proved, and (E3) in the form of row 1859 is false for the exactly carried purity readout D of the Lemma A block: PROVED (hand, author only, unchecked; given Lemma A of row 1859 and row 1827 (1)-(3) with check 1831) that (i) the recursion of any coordinate of D is the bare Wilson sequence Y(L^k n, beta), so the block does not enter (E3); (ii) on a fixed physical box y' = y exactly, so r = b log L and no C exists; (iii) at a fixed lattice size with torus-independent constants no monotone coordinate obeys y' = y - b log L + r, abs(r) <= C/y when b != 0, and in the Wilson-calibrated coordinate y'/y -> exp(-4 (S_(Ln) - S_n)) < 1 (a group-blind lattice artefact of order g^0, present for U(1) too). The repaired statement (E3*) (artefact-subtracted coordinate, tori with n^2 >= c_0 y) is block-free and equals the open uniform STEP-1; ARGUED lower bound on any valid C: 17 log L/(3 pi^4), which gives no useful floor. The weak endpoint is unmoved (existential y_F > 2^2800).
