# Row 2029: weak-side reopen (`gap-weak-reopen-fable`)

Worker: Claude Fable 5.2, laptop subagent. Started 2026-12-01T13:26Z (date -u). Written 2026-12-01T13:38Z. Author only. No second reader. No git command that changes the repository was run.

Files written: this note; `ym4d-weak-reopen/check_ent.py` (exact interval test, run and passing). No Lean file was written: no finite computation is a proof step here.

Labels: PROVED (here, by hand, author only), CITED (row or file), ARGUED, GUESSED. Floats are not used.

Credit. The release and its account are the work of Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text), on Balaban's method. Row 2023 (gpt-6.2-astra) reopened the three routes. Rows 1826, 1827 and 1831 own the STEP-1 coefficient. Row 1830 (Astra) owns identity (5) and the open bound (6a). Rows 1864 and 1876 (Carbon), with checks 1875 and 1884 (Opus), own the telescope, (IAEM) and (PCAE). Row 1751 owns the carry X. Rows 1520, 1521 and the registry own TWO-PER and R11.

## 0. Log

- 13:26Z Started. Read in full: row 2023 (`library/gap-obscheck-weak-astra62.md`), the band ledger to its last line, the crux card, FINISH rule 12, row 1830 (`library/gap-step1-uniform-astra62.md`), `library/ladders/SU2.md`. Read as RESULT texts: rows 1672, 1940, 1826, 1827, 1831, 1832, 1841, 1842, 1847, 1851, 1860, 1864, 1875, 1876, 1883, 1884, 1888, 1927, 2016, 2020-2028. Read Theorems 3.1-3.4 of `library/gap-iaem-carbon.md`. Not read: the proofs in rows 1895-1926 (CURV-L) and 1835/1845 (BG-SD-FLOW); I use their RESULT texts and row 2023's account of them.
- 13:35Z Route chosen (Section 1).
- 13:40Z Script `check_ent.py` written and run: 432 tests, 0 failures.
- 2026-12-01T13:38Z Sections 2-6 written.

## 1. Route choice

**Choice: (W11), the uniform signed STEP-1. Reason in one line: it is the only one of the three routes that is stated in the consumer's own readout, so it needs no return class and no transport before it can move the ceiling.**

| Route | What a success would give | What still stands between it and the ceiling | Verdict |
|---|---|---|---|
| W11, uniform STEP-1 | A signed change of J = -log purity on the consumer's boxes at the calibrated couplings | A budget (sum of gains). The step itself is the open item | chosen |
| W6, conditional CURV-L floor | A price (a number near 10^6) for one mark of a ternary step | The interacting return (rows 1962, 1963, 1969 and their checks), the signed regular error, the window probability, and a transport of the readout. Row 2023: "No repeat price is known" | not chosen |
| W13, BG-SD-FLOW, other profiles | A signed decrement of one pinned mode | A calibration of that mode against a coupling, and a transport to the consumer. Row 2023: "No step equates a single uncalibrated mode to a bulk coupling or a mass gap" | not chosen |

ARGUED support for the choice. The ledger (Section 5.2) asks for "any explicit number for the weak end". The record already has one explicit repeatable step: the star block of row 1799 with floor y_a = 1/2 (check 1803). The lead did not count it, because its decrement is not tied to the readout. So an explicit number alone does not move the ceiling. The tie to the readout moves it. W6 and W13 do not have that tie. W11 is the tie.

Scope of this choice. It ranks three routes. It is not an obstruction to W6 or W13, and I did not test them.

## 2. Where W11 stands on file (CITED)

Notation. At cutoff K: n = l L^K, u = n/512, beta_K the calibrated coupling. Z_+(s, t; beta) is the neutral Wilson mass on the torus s^3 x t. J(s, t; beta) = 2 log Z_+(s, t) - log Z_+(s, 2t) = -log purity. J >= 0.

1. Row 1830, identity (5): the step log P_K(L n) - log P_K(n) equals a fixed-reference gain, plus d_lat, plus the integral of B_K(y) over y >= 0. The open bound is (6a): a K-uniform bound on the integrated negative part of B_K.
2. Row 1876 (Carbon), Theorem 3.2: 0 <= J(l L^K, beta_K) <= M_*(l) for all late K, from release declarations. Check 1884: ARGUED hand proof, five hypothesis checks open.
3. Row 1876, Theorem 3.4 (2), with check 1884: if the action excess E(n_(K+N), u_(K+N); beta) = d J/d beta is at least kappa(l) > 0 for all beta in [beta_K, beta_(K+N)] and all late K, then the stride-N step holds for infinitely many K. This is (PCAE-l,N). Check 1884: it is equivalent in integrated form to the stride-N uniform step. It is not simpler.
4. Check 1831: on the trajectory 2 b_0 g_K^2 log n tends to 1. A fixed-box expansion in the bare coupling does not reach the calibrated boxes.
5. Rows 1825 and 1828: the terminal formula of the account (TERM) is not available on the purity boxes. They are not cubic, and 1024 | l is not 2 L^m.

So W11 is one statement in three forms on file: (6a), (IAEM), (PCAE). Section 3 adds a fourth form. Section 4 attacks it.

## 3. New exact lemmas: the entropy form (PROVED, author only)

Setting. T is a positive self-adjoint operator. Its nonzero eigenvalues are lambda_k > 0, counted with multiplicity. Assume sum lambda_k^(t_0) < infinity for some t_0 >= 1. For real tau > t_0 put

  Z(tau) = sum lambda_k^tau,  p_k(tau) = lambda_k^tau / Z(tau),  H = -log T,
  E(tau) = sum p_k(tau) (-log lambda_k),  S(tau) = log Z(tau) + tau E(tau).

S(tau) is the von Neumann entropy of the state T^tau / Z(tau). For the target, T is the Wilson transfer matrix on the range of the neutral projection P_0 (card, Section 1). P_0 commutes with T. For integer t > t_0 put J(t) = 2 log Z(t) - log Z(2t).

**Lemma ENT.** For every integer t > t_0,

  J(t) = 2t * integral over tau in [t, 2t] of S(tau)/tau^2.    (E1)

The weights 2t/tau^2 are positive and integrate to 1 on [t, 2t]. So J(t) is a weighted mean of the entropy over that interval.

Proof. For tau > t_0 the series for Z and its tau-derivatives converge locally uniformly, because lambda^tau |log lambda|^j <= C(delta, j) lambda^(tau - delta) for 0 < lambda <= ||T|| and 0 < delta < tau - t_0. So Z is smooth and (log Z)' = -E. Then

  d/dtau [log Z(tau)/tau] = (-tau E - log Z)/tau^2 = -S(tau)/tau^2.

Integrate from t to 2t: log Z(t)/t - log Z(2t)/(2t) = integral of S/tau^2. Multiply by 2t. QED.

**Lemma SAND.** S is nonincreasing on (t_0, infinity), and

  S(2t) <= J(t) <= S(t).    (E2)

Proof. S' = -E + E + tau E' = tau E', and E' = -Var_tau(H) <= 0. Then (E1) and the unit total weight give (E2). QED.

**Corollary PASS (the consumer's test in entropy form).** Put h = log(625/457). Let S_n(tau; beta) be the entropy of the neutral state on the spatial cube of side n.
(a) If S_n(n/512; beta_k) <= h on every cube of side n = l L^k, then k is a passing cutoff.
(b) If k is a passing cutoff, then S_n(n/256; beta_k) <= h on every such cube.
Proof: (E2) with t = n/512. Hypothesis used: the neutral transfer matrix has summable eigenvalues at some power t_0 < n/512 (CITED: the card writes purity as sum lambda_i^(2u)/(sum lambda_i^u)^2; Carbon's Lemma 3.1 uses the same hypothesis). QED.

**Corollary DRIFT (no derivative in beta needed).** For two couplings on one lattice box,

  J(t; beta_2) - J(t; beta_1) = 2t * integral over [t, 2t] of [S(tau; beta_2) - S(tau; beta_1)]/tau^2.    (E3)

Proof: (E1) at each coupling. QED.

**Named input (ENT-UP-l,N).** There are kappa(l) > 0 and K_2 such that for all K >= K_2, on the cube of side n_(K+N) = l L^(K+N),

  S(tau; beta_(K+N)) - S(tau; beta_K) >= kappa(l) for every real tau in [u_(K+N), 2 u_(K+N)].

By (E3), (ENT-UP-l,N) gives J(n_(K+N); beta_(K+N)) - J(n_(K+N); beta_K) >= kappa(l). With the telescope and the cap of row 1876 (Theorems 3.2 and 3.4, CITED, check 1884), this gives the stride-N signed step for infinitely many K. I did not re-prove those two theorems.

Reading (ARGUED). The cube of side n_(K+N) at beta_(K+N) has physical side l. The same lattice cube at beta_K has physical side l L^N. So (ENT-UP) says: at fixed aspect, the entropy of the neutral thermal state falls by kappa when the physical box grows by L^N. For a scale-invariant theory the change is zero. For weak 4D U(1) the change tends to zero along the trajectory (CITED: row 1876's twin table gives E = 3/(2 beta) + O(beta^-2)). Uniform STEP-1 is a monotone statement for a thermal count of degrees of freedom along the flow. A thermal count of this kind is not monotone along flows in general (RECALLED from the literature on the thermal c-function of Appelquist, Cohen and Schmaltz; UNVERIFIED; not used in any step). So a proof must use the Wilson dynamics.

Status against "equivalent is not progress". (E1)-(E3) are exact restatements. They move no endpoint. Their use: the readout and its coupling step are now written with one positive, monotone, one-period quantity. No beta-derivative, no second period, and no four-box difference is left. Repo search: grep of `library/` for the entropy integral, "von Neumann" and "thermal entropy" with J found no statement of (E1), (E2) or (E3). Nearest hits: row 1830 (4a) (covariance form of the two-period action difference), Carbon's Lemma 3.1 (trace monotonicity), row 1751 (carry X), row 1832 Section 3.3 (level-count bound).

Script. `ym4d-weak-reopen/check_ent.py` tests (E2), the monotonicity of S, and the discrete form of (E1), S(b)(1/a - 1/b) <= log Z(a)/a - log Z(b)/b <= S(a)(1/a - 1/b), on six finite spectra with eigenvalues 2^(-e). It uses exact rationals and rational enclosures of logarithms. Output: "tests 432, certified strict 335, failures 0, PASS". It tests the algebra only. It is not a proof and it does not touch the Wilson operator.

## 4. Attack on the step (PCAE) / (ENT-UP)

Target. For beta in [beta_K, beta_(K+N)] on the cube n_(K+N): E = dJ/dbeta >= kappa(l), or its integrated entropy form (ENT-UP). In action terms (CITED: row 1830 (4a)): E = 2t [B(2t) - B(t)], where B(tau) is the mean Wilson action per time slice on the torus of time extent tau.

Size of the task (PROVED arithmetic from the definitions). E is the difference of two total actions, each of order s^3 t / beta. The wanted size is kappa, of order one. So the mean plaquette action on the two tori must be compared to a relative accuracy of order beta/(s^3 t), with s = 512 t and t of order L^K. A bound on a local density with an independent error on each torus cannot do this. Row 1830 says the same below its (4). Any proof must cancel the bulk exactly.

I tried four ways. Each stops at a named first line.

**A1. Reflection positivity and convexity.** PROVED facts: J >= 0 at every coupling (Lemma SAND, S >= 0). J = 0 at beta = 0, because every mass is 1. So the integral of E over [0, beta] equals J(beta) >= 0 on every box. First failing line: this is a sign for the mean of E over [0, beta]. It is not a sign on [beta_K, beta_(K+N)]. Reflection positivity gives log Z(2t) <= 2 log Z(t) at each coupling. An inequality cannot be differentiated in beta. log Z is convex in beta, but J is a difference of two convex functions. Stop.

**A2. Operator order between couplings.** If the normalised spectrum at beta_K majorized the one at beta_(K+N), every Renyi entropy would rise, and (ENT-UP) would follow. First failing line: majorization follows from a commuting contraction with factors monotone in the energy. The Wilson transfer matrix is e^(-beta V/2) K_beta e^(-beta V/2). The electric factor K_beta moves the spectrum one way as beta grows, and the magnetic factor moves it the other way. For the harmonic model H = p^2/(2 beta) + beta x^2/2 the spectrum does not depend on beta, so the two effects cancel exactly there. No order survives without the commutator of the two factors. This agrees with Lemma NOORD of row 1888 (CITED, unchecked). Stop.

**A3. Electric and magnetic split.** Write B(tau) = <V>_tau - <W>_tau, with V the magnetic action of one slice and W >= 0 the coupling-derivative of the electric weights (ARGUED: Hellmann-Feynman under the trace; I did not prove the regularity in beta of the eigenvalue sums). Then E = 2t [(<V>_2t - <V>_t) - (<W>_2t - <W>_t)]. Both brackets are expected to be negative: the hotter torus has more magnetic and more electric excitation. For a Gaussian model they cancel exactly (virial). So the sign of E is the sign of the virial imbalance. First failing line: the imbalance is the lattice trace anomaly. Its K-uniform size is the one-loop coefficient of the running coupling on these boxes, which is Balaban's coefficient b_j^0 in the account. This is trigger R11 of the registry and TERM. Not available on the purity boxes (rows 1825, 1828). Stop.

**A4. Entropy inequalities.** With (E1)-(E3) the step is a statement about one entropy at two couplings. Subadditivity in space bounds the entropy of a large box by a sum over cells. First failing line: the reduced state of a thermal state on a cell is not a thermal state. Its entropy has a boundary term of order (cell area) in lattice units. The target needs an error of order one on a box with s = l L^K. Strong subadditivity proves monotone counts along flows only for entanglement entropies in Lorentz-invariant continuum theories (RECALLED: Casini and Huerta; Casini, Teste and Torroba; UNVERIFIED; not used). The lattice thermal entropy at fixed aspect is a different object. Stop. GUESSED: this is the one place where a new idea could enter, because (ENT-UP) has the shape of a monotonicity theorem. I have no first estimate for it, so by the card's gate (item 4) it is not a candidate.

**What the four stops share (ARGUED).** Soft tools (positivity, convexity, order, entropy inequalities) hold for U(1) with the same proof. For weak U(1) the wanted quantity tends to zero. So every soft tool must give zero. The size kappa(l) can come only from a computation that sees the running of the coupling at the box scale, uniformly in K. On the calibrated boxes that computation is a renormalization-group step with the readout carried. At a weak physical size it is the account's own step and needs TERM. At order-one size it is the crux. This is check 1831's conclusion. I found no way round it.

**Obstruction work.** None proved here. The paragraph above is ARGUED and steers nothing by itself (rule 12 (g)).

## 5. Notes on the two routes not chosen (ARGUED, not tested)

- W6. On the proved patch s <= 1/228 the lossless mark price is at least 25 x 228^2 = 1299600 (CITED: row 2023). An explicit upper bound kappa_up for the loss slope on that patch would give a conditional price 1299600/(1 - kappa_up/228). That is a finite exact computation in the ternary chart. It would give a number near 2^21. It would not give a floor, because the return and the transport stay open. It is worth a row only when a conditional CURV-L branch consumes it. Row 2023 says the same.
- W13. Row 2023 leaves SU(2)-specific bounds, other profiles and calibrated blocks open. Each needs a normalization against a coupling before its decrement has a meaning for the band. No row on file supplies one.

## 6. Summary

| Item | Statement | Label | Check |
|---|---|---|---|
| Route | W11 chosen: the only route in the consumer's readout | ARGUED | none |
| Lemma ENT, (E1) | J(t) = 2t int_t^2t S(tau)/tau^2 dtau | PROVED by hand | script (algebra only); no second reader |
| Lemma SAND, (E2) | S(2t) <= J(t) <= S(t); S nonincreasing | PROVED by hand | script (algebra only) |
| Corollary PASS | entropy <= log(625/457) at tau = n/512 gives a passing cutoff; a passing cutoff gives it at tau = n/256 | PROVED given summable eigenvalues below n/512 | none |
| Corollary DRIFT, (E3) | the coupling step of J is the weighted mean of the entropy step; no beta-derivative | PROVED by hand | none |
| (ENT-UP-l,N) | named input; with row 1876 Theorems 3.2 and 3.4 it gives the stride-N signed step for infinitely many K | implication CITED from row 1876 and check 1884, plus (E3) | not re-proved here |
| A1-A4 | four attacks on (PCAE)/(ENT-UP), each stopped at a named line | ARGUED | none |
| Uniform signed STEP-1 | OPEN | - | - |
| Weak endpoint | unchanged: existential y_F > 2^2800 (row 1464, check 1467) | CITED | - |
| Lean | no file written | - | - |

Not done. I did not prove (PCAE), (ENT-UP), (6a) of row 1830 or any signed step on the trajectory. I did not test W6 or W13. I did not re-prove Carbon's Theorems 3.2 and 3.4. I did not prove the regularity in beta used in A3. No Monte Carlo was run.

Recommended next row (ARGUED). Do not fund a further open weak-side proof row on the purity boxes: the statement is on file in four equivalent forms and its first estimate needs TERM there. One bounded row can still change the weak side: **STEP-1-cub**. Compute the one-loop sign and coefficient of the cubic pressure defect of Theorem CUB (row 1930), q^4 log Z(N^4) - log Z((qN)^4), under N -> L N at fixed coupling, with the U(1) and 5D twins, as rows 1826 and 1827 did for the purity. The cubic tori are the account's own T_m and T_(m+i), so the terminal formula exists there given the account (rows 1930-1938; open (WRAP-H)). grep found no such row. If the sign passes, the uniform form is a port on those tori, not a new estimate. It is an entry sign, not an engine; the order-one band stays the crux.

RESULT: NOT SOLVED; the weak endpoint did not move (y_F > 2^2800 stays existential) and uniform signed STEP-1 stays OPEN. Route W11 was chosen because it alone is stated in the consumer's readout. PROVED by hand, author only, unchecked: J(t) = 2t int_t^2t S(tau)/tau^2 dtau for the neutral thermal entropy S (Lemma ENT), S(2t) <= J(t) <= S(t) (Lemma SAND), the entropy form of the passing test, and the exact entropy form (E3) of the coupling step; with row 1876's Theorems 3.2 and 3.4 the step reduces to the named input (ENT-UP-l,N), an exact restatement of (PCAE), not progress on the crux. Four attacks on it stop at named lines; each soft tool is blind to the group, and the size of the step needs a K-uniform renormalization step with the readout carried (TERM at weak size, the crux at order-one size). No obstruction is claimed. No Lean file.
