lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-12-01T02:28Z

# gap-k3-tool-fable (FINISH row 1942): the K3 certificate tool

Started 2026-11-30T14:28:45Z (date -u). Pinned commit 282117af3. Author: Claude Fable 5.2, high effort, Mac mini worker. Author only, unchecked. Research-stage working state; no status, no public claim.

Credit: the consumer chain, the calibrated cutoffs, the tori T_m and the label sums are from the complete account of Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text), commit 31a47c543775. The background machinery is Balaban's. Rows of this folder are cited by number.

## 0. Plan (written first)

The row asks for five things, in this order.

1. The whole chain from the tool's output to one consumer entry ((PUR-io) or (CUB-SEED)), every link PROVED on file (cited) or named as open. Say what carries one certificate to infinitely many cutoffs.
2. The tool's first target as numbers: lattice, boxes, coupling, quantity, precision. A proof that meeting the target is enough for the link it serves.
3. A certified method with a proved cost, or a proved lower bound on the cost of every certificate of this kind.
4. The first component, built, and run if small.
5. Summary and RESULT line.

Sections are appended one step at a time. Labels: PROVED, CITED, ARGUED, GUESSED.


## 1. Repo search and reading (written 14:49Z, date -u)

Read in full: `gap-crux-solve-fable.md` (row 1940), `gap-purity-crux-card.md`, `gap-band-ledger-opus.md` (S10, the updates, the K1-K3 note of 2026-11-30), `ladders/SU2.md`, `gap-verified-compute-sizing-fable.md` (row 1326, the sizing on which K3 was "stopped by size"). Read in part: `gap-middle-arch-fable.md` Section 7 (K1-K3) and its check `gap-middle-arch-fable-check-astra62.md` L120-L130; `gap-term-repair-fable.md` Sections 2 and 4 (Theorems CP, CS, BR, CUB, (WRAP)); `gap-wrap-fable.md` 3.4 ((EB-cub*)); `gap-cont-ct4-fable.md` 3.1-3.5 (row 1751: the exact carry (X3), the step triple, (W-par), (E)); `gap-seed-shape.md` 1.4-1.7 (Theorem SH, thresholds, L153); FINISH rows 1832, 1833, 1836, 1924, 1925, 1930, 1940, 1941, 1942.

Matches found before deriving (rule 0a). Each is cited where it is used.

| Item of this row | Match on file | What is left for this row |
|---|---|---|
| Sizing of a seed certificate | row 1326: (W-FIX), Lemma DIM, Remark OS, methods M1-M8 | the size after the reductions of Section 4; the chain to (CUB-SEED) |
| A seed box thinner than (a; (2a)^3) | `gap-seed-shape.md` L153: for 1 < r < 2 only Lemma E' is available; no instance is stated | the instance (3; 4^3) with its threshold (Lemma THIN) |
| Seed at one coupling gives the cubic defect | not found (grep "converse", "seed gives" in rows 1930, 1934; row 1930 2.5 has an ideal-gas guide only) | Lemma SC |
| Exact carry under exact-marginal blocking | (X3) of row 1751, check 1752 HOLDS | the same line for the cubic defect and for seeds (Lemma TRANS) |
| Transfer spectrum through the lower-dimensional Gibbs measure | not found: "Ostrowski" 0 files; "Schur complement" 97 files, none for the transfer operator against the strong-coupling vacuum (hits read: `gap-bridge-vectors-max.md` L400-L425, `gap-descent-sign-*`); "L^2(mu" 0 files | Theorem DR |

I did not search main or the PR branches for this row. The lead's row gives no "Repo prior work" list. So "not found" means: not found in this folder's `library/` by the greps named.

## 2. The chain from the tool's output to the consumer (written 14:49Z, date -u)

### 2.1 What the tool outputs

A K3 certificate proves one inequality between partition functions of periodic boxes, for one action or one class of actions:

  (CERT)(A; a, B, t): S_A(a; B) <= t,

where A is a reflection-positive lattice action with a transfer operator, B is a spatial box, a is a time and S is the thermal sum of `gap-verified-compute-sizing-fable.md` 1.1. In free-energy form (Theorem D-shape (a), row 705): 2 F(a; B) - F(2a; B) <= log(1 + t) is enough.

### 2.2 The links

The consumer entry is (CUB-SEED) of Theorem CUB. I chose it over (PUR-io) because its two tori are cubic and untwisted, so a certificate reads no centre twist.

| # | Link | Statement | Standing |
|---|---|---|---|
| C0 | consumer | (CUB-SEED) for infinitely many calibrated cutoffs gives the mass gap and the unique vacuum | PROVED, Lean kernel-checked: `massGap_of_cubic`, row 1930, check 1932 |
| C1 | seed to cubic defect, one coupling | S(n/2; n^3) <= 1/(120 q^3) gives Phi_q(n) <= (q - 1)/81 | PROVED here: Lemma SC, Section 4.2; Lean kernel-checked by the author (`ym4d-k3/GapChain/SeedToCubic.lean`) |
| C2 | seed ascent, one coupling | a seed below the threshold at one box gives S -> 0 on the dyadic family of boxes | CITED: Theorem SH (row 705, check 707); Theorem S is Lean kernel-checked for the Wilson action (rows 1508, 1525) |
| C3 | thin seed box | S(3; 4^3) <= 1/45000 gives the seed of C2 | PROVED here from Lemma E' and Theorem SH: Lemma THIN, Section 4.1; first half Lean kernel-checked (`ym4d-k3/GapChain/ThinSeed.lean`) |
| C4 | transport across block steps | exact-marginal blocking carries Z, so it carries S and Phi_q exactly | PROVED: (X3) of row 1751 (check 1752); restated for Phi_q as Lemma TRANS, Section 4.3 |
| C5 | the reached action is in the certified class | for every late cutoff K the action reached after the block steps lies in the class of the certificate, on both boxes of the seed pair, with the same local part | OPEN. It is (W-par-LF) of row 1924 across the weak zone, plus the torus bookkeeping of (WRAP) (rows 1930, 1934). No proof route on file |
| C6 | the certificate | (CERT) for every action of the class | OPEN. This is the tool. First instance: the class is one Wilson action |

### 2.3 What carries one certificate to infinitely many cutoffs

A certificate at one coupling for the Wilson action gives C2 and C1 at that coupling only. The consumer reads the bare couplings beta_K, which grow without bound, on boxes of side n_0 L^K. So a Wilson certificate at a fixed beta_1 is not on the consumer's path. It moves the Wilson strong edge to beta_1 and nothing else. Check 1925 says the same ("a certificate for one beta gives a fixed-coupling result").

The carrier is the pair (C4, C5). At cutoff K the bare torus has side n_0 L^K. Block it K times by an exact-marginal map of side L. By C4 the cubic defect of the bare pair equals the cubic defect of the blocked actions on the tori of sides n_0 and q n_0, and the seed sums agree too. If C5 holds, the blocked actions lie in one class that does not name K. Then one certificate for that class, at one box pair, serves every late cutoff. The count of steps is not bounded, so C5 must be a parametric statement (a class B(y) closed under the step for all y above y_a), not a list of certificates. This is K1 of row 1924 with K3 in the place of (CORE).

So the honest standing is:

- K3 for a class at order-one coupling can replace (CORE) only. It does not replace (W-par-LF).
- K3 for the Wilson action at one coupling is a first instance. It tests the tool. It is off the consumer's path.

### 2.4 Two requirements on the certified class (PROVED remarks)

(R-const) The class must fix the constant of the action exactly. Phi_q is unchanged when one adds c x (number of sites) to the action with the same c on both tori. A constant that differs between the two tori by delta per site moves Phi_q by delta times the volume. So a class that is a sup-norm ball around a local action, with the constant inside the ball, admits no certificate at all: the ball of radius rho contains shifts of Phi_q of size rho q^4 n^4. The class must be: one translation-invariant local part common to both tori, normalised at the unit configuration, plus torus-specific wrapping terms. This is the content of (CT2) of row 1930 and of Remark 1 of row 1818; I add nothing to it.

(R-width) A certificate at the centre of the class plus a Lipschitz bound in the sup norm does not work either. Let the local part change by at most rho per link in sup norm. Then F changes by at most rho times the number of links, so the bound on the change of 2 F(a; B) - F(2a; B) is 2 rho times the number of links of 2a x B. At the smallest admissible pair (Section 3: 1536 links, budget 2.3 x 10^-5) this allows rho below 10^-8 per link. At the pair 3 x 6^3, 6^4 (5184 links, budget 6.1 x 10^-4) it allows rho below 10^-7. The true change is far smaller (its first-order term is a finite-size effect of a local mean), but proving that needs the gap itself. So for a class of useful width the certificate cannot be "numbers at the centre plus continuity". It must treat the class by structure. CITED for comparison: the effective-action exit ball of row 1912 has radius 1/64 and was reached by a hand criterion, not by numbers.

Consequence (ARGUED). The only K3 instance that numbers alone can reach is a single action. For the consumer the single action would have to be the reached action itself, known exactly, at every late cutoff. No such description exists. This limits K3 more than its size does.


## 3. The first target as numbers (written 14:51Z, date -u)

### 3.1 Target T1

| Field | Value |
|---|---|
| Action | Wilson SU(2), weight exp(-beta (1 - (1/2) tr U_p)), card units |
| Coupling | beta_1 = 4/5 |
| Spatial box | 4^3, periodic (64 sites, 192 links, 192 plaquettes) |
| Time | a = 3 |
| Quantity | theta := S(3; 4^3) = Z(3; 4^3)/lambda(4^3)^3 - 1 |
| Inequality to certify | theta <= 1/45000 (about 2.22 x 10^-5) |
| A form with partition functions only | Z(3; 4^3) Z(k; 4^3) <= (1 + 1/45000) Z(k + 3; 4^3) for one k >= 3 |
| Tori read (k = 3) | 3 x 4^3 (192 sites, 768 links, 1152 plaquettes) and 6 x 4^3 (384 sites, 1536 links, 2304 plaquettes) |
| Precision | 2 F(3; 4^3) - F(6; 4^3) to 2.2 x 10^-5 absolute. F is about 91 and 182 on the two tori (GUIDE: 1152 log c_0(4/5), c_0 = 2 I_1(beta)/beta), so about one part in 10^7 if the two are enclosed separately |
| GUIDE size of theta | 240 u^12 = 7.2 x 10^-7 at leading order, u = I_2(beta)/I_1(beta) = 0.194871... (enclosed with exact rationals). The 240 lightest states are 192 one-plaquette loops and 48 straight winding loops of length 4, each with ratio u^4 per time step. Slack to the threshold: a factor 30 at leading order. Corrections are not bounded |

Why these choices (ARGUED).

- beta_1 = 4/5 lies above every proved edge (0.52021 in height, 0.4838 in wide scope) and above the proved ceiling 0.775 of worst-case vertex blocks (Proposition CEIL, row 836). So no hand criterion on file reaches it, and a certificate there is a first instance of "reading Wilson numbers in the middle".
- It is the easiest such instance. The leading-order slack is 30 at 4/5, 2.5 at 1 and below 1 at 11/10 for this box (exact enclosures of u; the factors are GUIDE). So T1 asks for an upper bound that is right to a factor 30, not for digits.
- The box 4^3 at time 3 is the smallest pair that the proved lemmas admit (Lemma THIN below). Row 1326 sized the pair 3 x 6^3, 6^4.

The form with partition functions is enough (PROVED). By (TM) of row 1930 2.1, Z(t; R) = lambda^t (1 + theta_R(t)) with theta_R non-increasing. So Z(k + 3)/Z(k) = lambda^3 (1 + theta(k + 3))/(1 + theta(k)) <= lambda^3, and 1 + theta(3) = Z(3)/lambda^3 <= Z(3) Z(k)/Z(k + 3). For k = 3 this is Theorem D-shape (a) of row 705. A larger k loses less: the form holds with slack 1 + theta(k) in place of 1 + theta(3).

### 3.2 Where T1 sits, and the next targets (for scale only)

- T1 lies in what row 1867 calls band A (from the edge to about 0.94 to 1.01): worst-case planar criteria are not excluded there by CA-FAIL, only vertex blocks are (0.775). So T1 is the cheapest test of the tool, not a coupling that only a certificate can reach.
- T2, the first instance beyond the CA-FAIL value 1.0109: beta = 11/10, box 5^3, time 4, S(4; 5^3) <= 1/106496 (Lemma THIN at a = 4: 1664 x 64 = 106496). GUIDE size 375 u^16 = 1.9 x 10^-7 with u = 0.262105..., so a leading-order slack near 50. Tori 4 x 5^3 (500 sites) and 8 x 5^3. The box 4^3 at time 3 does not pass there (slack below 1).
- T3: a coupling near 2.3, where the correlation length is a few lattice units: row 1326 3.1, tori 10 x 20^3 and 20^4.
- None of these is on the consumer's path (2.3).

## 4. Reductions: meeting T1 is enough for its link (written 14:51Z)

Facts used, all CITED from row 1930 2.1 (each Lean-checked there): (TM), (X), (A), (E'). And (T): theta_R(2t) <= theta_R(t)^2 for t >= 3, because theta_R(t) = sum r_i^t with r_i in [0, 1].

### 4.1 Lemma THIN (a seed from the box (a + 1)^3) — PROVED from (E') and Theorem SH; first half Lean kernel-checked

Let a >= 3. If S(a; (a + 1)^3) <= 1/(1664 a^3), then S(a; (4a)^3) <= 1/25, and the conclusions (i) to (iii) of Theorem SH hold for the pair (a, (4a)^3) with K = 22.2 (line r = 4 of `gap-seed-shape.md` 1.5): a gap on every periodic cube of side at least 4a, and S(2^k a; (2^(k+2) a)^3) <= (22.2 s_1)^(2^k)/22.2 with s_1 = S(a; (4a)^3).

For a = 3 the hypothesis is S(3; 4^3) <= 1/44928, and 1/45000 is below it.

Proof. Use (E') on each of the three axes in turn, with time a, b = a + 1 and h = 4a. The conditions 3 <= a < b <= h hold. Each exponent is h/(b - a) = 4a. So log(1 + S(a; (4a)^3)) <= 64 a^3 log(1 + S(a; (a + 1)^3)) <= 64 a^3 S(a; (a + 1)^3) <= 1/26. Now e^(1/26) <= 1/(1 - 1/26) = 26/25, because e^(-x) >= 1 - x. So S(a; (4a)^3) <= 1/25. Theorem SH with (j, p, q) = (2, 2, 3) needs min b_i > 3a, which holds at b_i = 4a; its threshold is 1/25 with K = 22.2 (CITED, check 707; if the reading of that line needs a strict inequality, lower the constant 1664 by any amount). QED

Lean: the first half (S(a; (4a)^3) <= 1/25) is `TorusData.thin_seed` in `ym4d-k3/GapChain/ThinSeed.lean`, kernel-checked (Section 7). The second half is the hand proof of Theorem SH.

Standing against the file. `gap-seed-shape.md` L153 notes that for 1 < r < 2 only Lemma E' is available and that the threshold tends to 0. The lemma above is that remark with a route through the line r = 4 and a number. The route matters: the direct recursion at ratio 4/3 has exponent 512 per step and a threshold near 4 x 10^-6; the route through (4a)^3 gives 2.2 x 10^-5.

What it saves. The certificate reads the box 4^3 in place of 6^3: 192 and 384 sites in place of 648 and 1296. The smallest transfer slice has 48 sites in place of 108 (Section 8).

### 4.2 Lemma SC (a seed gives the cubic defect at the same coupling) — PROVED; Lean kernel-checked

Let n >= 6 be even and q >= 2. Put Phi_q(n) = q^4 F(n; n^3) - F(qn; (qn)^3) as in Theorem CP. If

  S(n/2; n^3) <= 1/(120 q^3),

then Phi_q(n) <= (q - 1)/81.

Proof. Put a = n/2 >= 3 and s = S(a; n^3). For k = 0, 1, 2, 3 let R_k be a box with k sides qn and 3 - k sides n.

Step 1. By (X), F(qn; R_k) = F(n; R_(k+1)) for k <= 2: both are the torus with k + 1 sides qn and 3 - k sides n. So the sum over k = 0..3 of q^(3-k) [q F(n; R_k) - F(qn; R_k)] telescopes to q^4 F(n; R_0) - F(qn; R_3) = Phi_q(n).

Step 2. By (TM), q F(n; R) - F(qn; R) = q g_R(n) - g_R(qn) <= q g_R(n) <= q theta_R(n), since g_R >= 0 and log(1 + x) <= x.

Step 3. By (T), theta_R(n) <= theta_R(a)^2.

Step 4. By (E') with time a, b = n = 2a and h = qn, once for each long side of R_k: each exponent is qn/(n - a) = 2q. So 1 + theta_(R_k)(a) <= (1 + s)^((2q)^k) <= exp(x_k), x_k := (2q)^k s.

Step 5. x_k <= 8 q^3 s <= 1/15. For 0 <= x <= 1/15: e^x - 1 <= x e^x <= 1.069 x (e^(1/15) < 1 + 0.0667 + 0.00223 + 0.00006 < 1.069). So theta_(R_k)(a)^2 <= 1.143 x_k^2. Hence

  Phi_q(n) <= sum_k q^(4-k) 1.143 (2q)^(2k) s^2 = 1.143 s^2 q^4 (1 + 4q + 16 q^2 + 64 q^3).

For q >= 2: 1 <= q^3/8, 4q <= q^3, 16 q^2 <= 8 q^3. So the bracket is at most 73.125 q^3 and Phi_q(n) <= 84 q^7 s^2 <= 84 q/14400 < q/162 <= (q - 1)/81. The last step is q <= 2q - 2. QED

**Corollary SC-W (PROVED given Theorem SH).** Fix one coupling. Let a >= 3 and S(a; (2a)^3) <= 1/1650, or S(a; (a + 1)^3) <= 1/(1664 a^3). Then for every q >= 2 there is k_0 such that Phi_q(2^(k+2) a) <= (q - 1)/81 for all k >= k_0. For q = 256 and the worst case of the hypothesis, k_0 = 6.

Proof. In both cases s_1 := S(a; (4a)^3) < 0.0396 (row 705, two-stage line; or Lemma THIN) and Theorem SH (i) gives s_k' := S(2^k a; (2^(k+2) a)^3) <= (22.2 s_1)^(2^k)/22.2 with 22.2 s_1 <= 0.88. Put n = 2^(k+2) a. Then n/2 = 2^(k+1) a and by (T), S(n/2; n^3) <= s_k'^2 <= 0.88^(2^(k+1))/492. Lemma SC applies when 0.88^(2^(k+1)) <= 492/(120 q^3) = 4.1/q^3. For q = 256 this is 0.88^(2^(k+1)) <= 2.4 x 10^-7, true for 2^(k+1) >= 128 since 0.88^128 < e^(-16.3) < 10^-7. QED

Lean: Lemma SC is `TorusData.phiQ_le_of_seed` in `ym4d-k3/GapChain/SeedToCubic.lean`, kernel-checked with n = 2a (Section 7). The Lean proof uses e^x - 1 <= x/(1 - x) <= (15/14) x in Step 5, which gives the same constant 84. Corollary SC-W is a hand corollary and is not in Lean.

Reading. At one coupling the fixed-coupling seed and the inequality of (CUB-SEED) are the same kind of fact: Theorem CP and Corollary CS go from the cubic defect to a seed, and Lemma SC goes back at a larger dyadic size. So a K3 certificate for a class would enter the cubic consumer at the sizes n_0 = 2^(k+2) a, with no further estimate.

### 4.3 Lemma TRANS (transport) — PROVED (one line; it is (X3) of row 1751)

Let k(V|U) >= 0 be a block kernel defined on every torus whose sides are multiples of L_c, with the integral of k(V|U) dV equal to 1 for every U. For an action A on a fine torus T put A'_T(V) = log of the integral of e^(A(U)) k(V|U) dU, an action on the coarse torus T/L_c. Then Z_(A'_T)(T/L_c) = Z_A(T). So every quantity that is a function of the numbers Z_A(T), T in a family of tori, has the same value for the family A'_T: the thermal sums S, the defects Phi_B(a) and Phi_q(n). (For S: lambda(B) = lim Z(t; B)^(1/t) and theta_B(a) = Z(a; B)/lambda^a - 1 read only the numbers Z(t; B).)

What it does not give: A'_T depends on the torus T. That one action in one class describes both tori of a pair is link C5, not this lemma.

### 4.4 Sufficiency of T1 (PROVED given the cited results)

T1 gives, at beta = 4/5: by Lemma THIN, S(3; 12^3) <= 1/25 and the gap of Theorem SH on every periodic cube of side at least 12, with rate at least log(1/(22.2 s_1))/(2a) on large cubes (Theorem SH (iii)); exponential clustering in every limit state at that coupling (row 700, check 703); and by Corollary SC-W the inequality of (CUB-SEED) at beta = 4/5 on the cubic pairs (3 x 2^(k+2), 256 x 3 x 2^(k+2)), k >= 6. So T1 moves the Wilson strong edge, in the seed form, from 0.52021 to 4/5. It is link C6 for the class with one member, joined to C3, C2, C1. It is not a step on the consumer's path (2.3).


## 5. A reduction of what the certificate reads: Theorem SO and Theorem DR (written 14:54Z, date -u)

Aim. T1 as stated reads partition functions of four-dimensional tori. This section proves that the thermal sum of the box B is bounded, up to an explicit factor, by a trace built from the covariance of the three-dimensional Wilson measure on B. So the certificate may read the three-dimensional Gibbs measure of the box and the heat-kernel numbers u_j, and nothing four-dimensional. Author only, unchecked.

### 5.1 Setting (CITED facts, standard; Osterwalder and Seiler, Luscher; the lane's operator is `Transfer.lean` L548-L666)

B is a periodic spatial box with all sides at least 3, E its set of links, P its set of plaquettes. H is the space of gauge-invariant functions in L^2 of SU(2)^E with the product Haar probability measure. E_0 is the Haar mean and 1 the constant function.

- M is multiplication by exp(beta sum over p in P of x_p), x_p = (1/2) tr U_p. Put m = M/E_0[M]. Then m > 0 is bounded and E_0[m] = 1. The probability measure mu = m dHaar is the Wilson measure of the box B alone, at coupling beta, in one dimension less.
- K is the product over the links of the convolution operators with k(g) = e^(beta x(g))/c_0, c_0 = 2 I_1(beta)/beta, restricted to H. On the spin-j isotypic part of one link, convolution with k is the number u_j = I_(2j+1)(beta)/I_1(beta), with 1 = u_0 > u_(1/2) > u_1 > ... > 0. So 0 <= K <= 1, K 1 = 1, and K is diagonal in the electric (spin-network) basis: K e_s = kappa(s) e_s, kappa(s) = product over links of u_(j_l(s)).
- The transfer operator of the box is a positive multiple of m^(1/2) K m^(1/2). Its non-zero eigenvalues, with multiplicity, are those of T'' := K^(1/2) m K^(1/2), because the two are A A^* and A^* A for A = m^(1/2) K^(1/2). So with lambda_0 >= lambda_1 >= ... the eigenvalues of T'': S(a; B) = sum over i >= 1 of (lambda_i/lambda_0)^a.

I use these three facts as the definition of the model in this section. I did not re-read `Transfer.lean` to match its normalisation line by line; the statement below is invariant under a positive multiple of T. This identification is a gap until it is read against the Lean operator.

### 5.2 Theorem SO (trial vector, Schur complement, Ostrowski) — PROVED

Let T >= 0 be a compact operator on a Hilbert space, psi a unit vector, e := <psi, T psi> > 0, Q the projection on the orthogonal complement of psi, v := Q T psi/e, nu := ||v||, and

  D~ := (Q T Q - e |v><v|)/e   (the Schur complement of the corner e, divided by e).

Let lambda_0 >= lambda_1 >= ... be the eigenvalues of T and c := 1 + nu + nu^2. Then D~ >= 0 and

(a) lambda_0 >= e;
(b) lambda_1/lambda_0 <= c ||D~||;
(c) for every real a >= 1 for which the traces are finite: sum over i >= 1 of (lambda_i/lambda_0)^a <= c^a tr(D~^a) <= c^a ||D~||^(a-1) tr(D~);
(d) conversely, lambda_i(1 + D~) <= c lambda_i(T)/e for every i, where 1 + D~ denotes the operator that is 1 on psi and D~ on the complement. So the passage to D~ loses at most the factor c in each direction.

Proof. Write the space as C psi + Q. In this splitting T/e has the blocks 1, v^*, v, Q T Q/e. Put L := 1 + |v><psi| (it maps psi to psi + v and fixes the complement). Then L (1 + D~) L^* has the blocks 1, v^*, v, |v><v| + D~, so

  T/e = L (1 + D~) L^*.

L is invertible with inverse 1 - |v><psi|. So 1 + D~ = L^(-1) (T/e) L^(-*) >= 0, hence D~ >= 0.

Norm of L. L^* L acts on the span of psi and v as the matrix with rows (1 + nu^2, nu), (nu, 1), and as 1 elsewhere. Its largest eigenvalue is 1 + nu^2/2 + nu (1 + nu^2/4)^(1/2) <= 1 + nu + nu^2 = c. The same holds for L^(-1) (replace v by -v).

Eigenvalues. For A >= 0 compact and L bounded, L A L^* and A^(1/2) L^* L A^(1/2) have the same non-zero eigenvalues, and A^(1/2) L^* L A^(1/2) <= ||L||^2 A. By the min-max principle lambda_i(L A L^*) <= ||L||^2 lambda_i(A) for every i. With A = 1 + D~ this gives lambda_i(T)/e <= c lambda_i(1 + D~). With L^(-1) in place of L it gives (d).

(a) is the variational principle. (b) The eigenvalues of 1 + D~ are 1 and those of D~. Its second largest is at most ||D~|| (if ||D~|| <= 1 it equals ||D~||; if not, the largest is ||D~|| and the second is at most that). So lambda_1 <= e c ||D~|| and lambda_0 >= e. (c) The sum over i >= 1 of lambda_i(1 + D~)^a equals 1 + tr(D~^a) - max(1, ||D~||)^a <= tr(D~^a). Divide lambda_i(T) <= e c lambda_i(1 + D~) by lambda_0 >= e. The last inequality of (c) is D~^a <= ||D~||^(a-1) D~. QED

Remark (the size of the loss). The only loss is the factor c^a, and by (d) it is two-sided. nu is the relative residual of psi as an eigenvector: ||T psi - e psi|| = e nu. So the theorem says: a trial vacuum with relative residual nu turns the excited thermal sum into the trace of its Schur complement, with a loss of at most (1 + nu + nu^2)^a.

### 5.3 Theorem DR (the Wilson box against the strong-coupling vacuum) — PROVED given 5.1

Apply Theorem SO to T'' = K^(1/2) m K^(1/2) with psi = 1. Then, with mu the Wilson measure of the box B in one dimension less:

(i) e = E_0[m] = 1.
(ii) nu^2 = <m, K m> - 1 = sum over s != 0 of kappa(s) |E_mu[e_s]|^2. In kernels: nu^2 = the mean of K(U, V) - 1 over two independent copies of mu.
(iii) D~ = K_Q^(1/2) C_mu K_Q^(1/2), where K_Q is K on the complement of the constants and C_mu is the covariance form of mu: <f, C_mu g> = Cov_mu(f, g). In the electric basis D~ has the entries kappa(s)^(1/2) kappa(s')^(1/2) Cov_mu(e_s, e_s'), s, s' != 0.
(iv) ||D~|| = sup of Var_mu(K^(1/2) f) over f in H with E_0[f] = 0 and E_0[|f|^2] = 1. tr(D~) = sum over s != 0 of kappa(s) Var_mu(e_s) <= the mu-mean of K(U, U) - 1.
(v) Hence S(a; B) <= (1 + nu + nu^2)^a ||D~||^(a-1) tr(D~), and the ratio lambda_1/lambda_0 of the box is at most (1 + nu + nu^2) ||D~||.

Proof. K^(1/2) 1 = 1, so e = <1, m 1> = 1. Q T'' 1 = K^(1/2) m - <1, K^(1/2) m> 1 = K^(1/2) (m - 1), because <1, K^(1/2) m> = <1, m> = 1. So nu^2 = <m - 1, K (m - 1)> = <m, K m> - 1; expanding m - 1 in the electric basis gives (ii), since <e_s, m> = E_mu[conj e_s]. For f orthogonal to 1 put F = K^(1/2) f; F is orthogonal to 1 too. Then <f, Q T'' Q f> = E_mu[|F|^2] and <v, f> = <m - 1, F> = E_mu[F]. So <f, D~ f> = E_mu[|F|^2] - |E_mu[F]|^2 = Var_mu(F). This is (iii) and (iv); the bound on the trace drops the squares of the means. (v) is Theorem SO (b), (c). QED

### 5.4 What Theorem DR gives for T1, and what it does not

**The three numbers (3D-IN).** On the box 4^3 at beta = 4/5, T1 follows from

  nu <= 1/4,  tr(D~) <= 1/2,  ||D~|| <= 1/250.

Check: (1 + 1/4 + 1/16)^3 = (21/16)^3 = 9261/4096 < 2.262, and 2.262 x (1/250)^2 x (1/2) = 1.81 x 10^-5 < 1/45000 = 2.2222... x 10^-5. PROVED arithmetic.

GUIDE sizes at leading order (u = 0.19487): nu^2 is about 192 u^4 (2u)^2 = 0.042 (winding loops have mean zero by the centre symmetry), so nu is about 0.21; tr(D~) is about 240 u^4 = 0.35; ||D~|| is about u^4 = 1/693. So the three bounds have room of 1.2, 1.4 and 2.8 at leading order. The first two are tight; a certificate would use (v) with enclosures, not these round numbers.

**What changed.** The certificate no longer reads a four-dimensional torus. It reads three functionals of one three-dimensional Gibbs measure on 192 links, and the numbers u_j. Two of them (nu^2 and the bound on tr(D~)) are means of explicit non-negative kernels. The third is a variance bound: for every gauge-invariant F in the range of K^(1/2),

  Var_mu(F) <= ||D~|| <F, K^(-1) F>_Haar.

This is a Poincare-type inequality for the three-dimensional measure against a Haar form of "heat-kernel order". It has no boundary condition in it: mu is the periodic Gibbs measure itself. So it is an in-law statement, not a worst-case one, and CA-FAIL (which concerns suprema over boundary values) does not apply to it.

**What it does not give.**

1. It is a reduction, not a bound. By Theorem SO (d) it loses only the factor c^a, so (3D-IN) is as hard as T1 up to that factor. I do not count it as progress on the crux. It changes what a certificate must compute.
2. The reference vector 1 is good only on small boxes. nu^2 = <m, K m> - 1 grows like exp(const |B| u^6) - 1. At T1 it is 0.04; on 6^3 at beta = 1 it is about 0.6 (GUIDE); on a box of the size of T3 it is astronomically large and the theorem is void. Theorem SO allows any trial vector; a certificate at larger size needs a better one.
3. The variance bound is not proved, and I found no method for it. Two attempts, both failed, recorded so that they are not repeated:
   - Holder against Haar plus hypercontractivity on S^3. The density m has ||m||_(p') of order exp(|P| beta^2 (p' - 1)/8), so p' must be close to 1 and p large; the hypercontractive constant then costs a factor of order 2p - 1 for each excited link, against the gain 1/u (about 5). It fails by many orders at beta = 4/5.
   - The Hilbert-Schmidt route. tr(D~^2) <= E over two copies of mu of (K(U, V) - 1)^2, a non-negative integrand, and S(3) <= c^3 tr(D~^2)^(3/2). Holder against Haar loses exp(2 |P| beta^2/(8 (p - 1))) times the L^(2p) inflation of a sum of 240 mean-zero terms (about 2p/e). The best p loses a factor near 40 to 60 (GUIDE arithmetic), and the leading-order room on tr(D~^2) at T1 is 3. In this arithmetic the route closes only for beta below about 0.45, under the proved edge.
4. Group and dimension. Theorems SO and DR hold for every compact group, every dimension and every central weight with positive character coefficients. They read nothing. The numbers enter only in (3D-IN). So the K7 and twin tests apply to a proof of (3D-IN), not to this section.

**Why it may still be the right shape (ARGUED).** The step lowers the dimension by one and keeps the statement in-law. The same step applies to the three-dimensional measure (its transfer operator on 4 x 4 slices, against the two-dimensional Wilson measure), and the two-dimensional Wilson measure on a torus is explicit (independent plaquettes up to one constraint). So there is a ladder 2 -> 3 -> 4 whose bottom rung is exact. What is missing is the passage from the spectral data of one rung (thermal sums of the transfer operator of mu) to the variance bound (iv) that the next rung reads. That passage is the open lemma of this design:

  **(COV-K)** For the Wilson measure mu of the periodic box B in dimension d, with transfer data (lambda, theta) on its slices: Var_mu(F) <= rho <F, K^(-1) F>_Haar for all F, with rho given by an explicit function of beta, of |B| and of finitely many thermal sums of the slices.

I have no proof and no counterexample. Its first test is the toy run of Section 7.


## 6. First component, part one: a run that tried to refute Theorems SO and DR (written 14:55Z, date -u)

GUIDE only. A run can refute, not prove. The proofs of Section 5 do not use it.

Model. Z_2 lattice gauge theory in 2 + 1 dimensions with one coupling beta. Spatial box: the periodic 3 x 3 square lattice (18 links, 9 plaquettes). The gauge-invariant characters are the 2^10 cycles c of the box. kappa(c) = tanh(beta)^|c|. The two-dimensional measure mu is explicit: E_mu[chi_c] = (t^A + t^(9-A))/(1 + t^9) if c bounds A plaquettes, t = tanh(beta), and 0 if c winds. So T'' = K^(1/2) m K^(1/2) is an explicit 1024 x 1024 matrix with entries kappa(c)^(1/2) E_mu[chi_(c+c')] kappa(c')^(1/2). The theorems hold for every compact group, so this is a fair test of the algebra.

Pass and fail were written first (in the script header): fail if any of (a), (b), (c) for a = 1, 2, 3, 4, (d) for every index, or D~ >= 0 is violated beyond a relative 10^-9. Run under the numeric lock (holder k3tool-fable-1942, acquired 14:55:14Z) at 68 percent free memory, one core, peak 241 MB, a few seconds.

Result: no violation at any of nine couplings (the three-dimensional Z_2 transition is near 0.76). Columns: nu, c = 1 + nu + nu^2, the true ratio r_1 = lambda_1/lambda_0, the bound c norm(D~), the true S(3), the bound c^3 tr(D~^3).

| beta | nu | c | r_1 | c norm(D~) | S(3) | c^3 tr(D~^3) | verdict |
|---|---|---|---|---|---|---|---|
| 0.10 | 0.0030 | 1.0030 | 9.927e-04 | 9.957e-04 | 5.8420e-09 | 5.8945e-09 | PASS |
| 0.20 | 0.0231 | 1.0236 | 7.912e-03 | 8.103e-03 | 2.8374e-06 | 3.0483e-06 | PASS |
| 0.30 | 0.0748 | 1.0804 | 2.790e-02 | 3.032e-02 | 1.0848e-04 | 1.3912e-04 | PASS |
| 0.40 | 0.1691 | 1.1976 | 7.626e-02 | 9.399e-02 | 1.6958e-03 | 3.1773e-03 | PASS |
| 0.50 | 0.3172 | 1.4179 | 1.899e-01 | 2.978e-01 | 1.9949e-02 | 7.7255e-02 | PASS |
| 0.60 | 0.5400 | 1.8315 | 4.242e-01 | 1.039e+00 | 2.0210e-01 | 3.0149e+00 | PASS |
| 0.76 | 1.1710 | 3.5424 | 8.481e-01 | 9.337e+00 | 1.6950e+00 | 2.3569e+03 | PASS |
| 0.90 | 2.1477 | 7.7602 | 9.570e-01 | 6.229e+01 | 2.5433e+00 | 7.2158e+05 | PASS |
| 1.20 | 5.6559 | 38.6450 | 9.950e-01 | 1.591e+03 | 2.9407e+00 | 1.2075e+10 | PASS |

Reading (GUIDE). For nu below about 0.1 the bound is sharp to a few percent. At nu near 0.3 it loses a factor 4 on S(3). Beyond the transition nu is large and the bound is void, as Section 5.4 item 2 says. So the reduction is useful exactly where the reference vector is good, which for the Wilson box means |B| u^6 of order one or less. T1 lies there (nu about 0.2 at leading order).

The run does not test (COV-K). In this toy the matrix D~ is known exactly, so nothing about its norm had to be proved.

Script (Python 3 with numpy; arguments `3 3 0.1 0.2 0.3 0.4 0.5 0.6 0.7613 0.9 1.2`):

```python
# GUIDE run. Tests Theorem SO / DR of gap-k3-tool-fable.md Section 5 on a finite model:
# Z_2 lattice gauge theory, spatial box = periodic n1 x n2 square lattice, isotropic coupling beta.
# T'' = K^(1/2) m K^(1/2) in the electric basis (cycles of the spatial lattice).
# PASS criteria (written before the run), for every beta in the list, tolerance 1e-9 relative:
#   (a) lam0 >= e = 1
#   (b) lam1/lam0 <= c * ||D~||,   c = 1 + nu + nu^2
#   (c) S(a) <= c^a tr(D~^a) <= c^a ||D~||^(a-1) tr D~   for a = 1, 2, 3, 4
#   (d) lam_i(1 (+) D~) <= c * lam_i(T'')  for all i
#   (e) D~ >= 0 (min eigenvalue >= -1e-12)
# FAIL if any line is violated. A pass proves nothing; a fail refutes the theorem or the script.
import sys, itertools, math, resource
import numpy as np
n1, n2 = int(sys.argv[1]), int(sys.argv[2])
betas = [float(x) for x in sys.argv[3:]]
sites = [(i, j) for i in range(n1) for j in range(n2)]
# links: (site, dir) dir 0 = +x, 1 = +y
lid = {}
for (i, j) in sites:
    for d in (0, 1):
        lid[(i, j, d)] = len(lid)
NL = len(lid)
def plaq(i, j):
    return (1 << lid[(i, j, 0)]) ^ (1 << lid[((i + 1) % n1, j, 1)]) ^ (1 << lid[(i, (j + 1) % n2, 0)]) ^ (1 << lid[(i, j, 1)])
plaqs = [plaq(i, j) for (i, j) in sites]
N = len(plaqs)
wx = 0
for i in range(n1): wx ^= 1 << lid[(i, 0, 0)]
wy = 0
for j in range(n2): wy ^= 1 << lid[(0, j, 1)]
gens = plaqs[:-1] + [wx, wy]          # basis of the cycle space, dimension N + 1
G = len(gens)
dim = 1 << G
masks = np.zeros(dim, dtype=object)
area = np.zeros(dim, dtype=np.int64)   # number of plaquette generators used
wind = np.zeros(dim, dtype=np.int64)
length = np.zeros(dim, dtype=np.int64)
for code in range(dim):
    mk = 0
    for b in range(G):
        if code >> b & 1: mk ^= gens[b]
    length[code] = bin(mk).count("1")
    area[code] = bin(code & ((1 << (N - 1)) - 1)).count("1")
    wind[code] = code >> (N - 1)
codes = np.arange(dim)
X = codes[:, None] ^ codes[None, :]
Ax = area[X]; Wx = wind[X]
ok = True
for beta in betas:
    t = math.tanh(beta)
    W = np.where(Wx == 0, (t ** Ax + t ** (N - Ax)) / (1 + t ** N), 0.0)   # E_mu[chi_{c+c'}]
    kap = t ** length.astype(float)
    sq = np.sqrt(kap)
    T = sq[:, None] * W * sq[None, :]
    lam = np.linalg.eigvalsh(T)[::-1]
    e = T[0, 0]
    v = T[1:, 0] / e
    nu = float(np.linalg.norm(v))
    c = 1 + nu + nu * nu
    Dt = T[1:, 1:] / e - np.outer(v, v)
    d = np.linalg.eigvalsh(Dt)[::-1]
    normD, trD = d[0], d.sum()
    r1 = lam[1] / lam[0]
    line = [f"beta={beta:.2f} t={t:.4f} dim={dim} e={e:.6f} lam0={lam[0]:.6f} nu={nu:.4f} c={c:.4f} r1={r1:.3e} ||D~||={normD:.3e} c||D~||={c*normD:.3e} trD~={trD:.3e} minD~={d[-1]:.1e}"]
    good = lam[0] >= e * (1 - 1e-9) and r1 <= c * normD * (1 + 1e-9) and d[-1] >= -1e-12
    for a in (1, 2, 3, 4):
        S = float(((lam[1:] / lam[0]).clip(min=0) ** a).sum())
        b1 = c ** a * float((d.clip(min=0) ** a).sum())
        b2 = c ** a * normD ** (a - 1) * trD
        good = good and S <= b1 * (1 + 1e-9) and b1 <= b2 * (1 + 1e-9)
        line.append(f"  a={a}: S={S:.4e} <= c^a tr D~^a={b1:.4e} <= c^a||D~||^(a-1)trD~={b2:.4e}  ratio={b1/S if S>0 else float('nan'):.3f}")
    lamA = np.sort(np.concatenate(([1.0], d)))[::-1]
    good = good and bool(np.all(lamA <= c * lam / e * (1 + 1e-9) + 1e-12))
    line.append("  PASS" if good else "  FAIL")
    ok = ok and good
    print("\n".join(line))
print("ALL PASS" if ok else "SOME FAIL", " maxrss_MB=", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6)
```

