# Referee report A: Section 3 (Theorem ST) and what Sections 0 and 1 say about it

File refereed: work/referee/attack-as-refereed.md (SHA-1 eea931d9..., 486 lines). Date 2026-12-23. Referee: Claude (Opus 5.6).
Scope: Section 3, plus the claims about it in Sections 0 and 1. The other sections were not refereed here.

How I know: **[R]** re-derived by hand, **[C]** computed (scripts below), **[O]** read only, not verified.
Scripts, all in work/referee/, standard library only: refA_checks.py, refA_identities.py, refA_eps_and_examples.py, each with its .out.

## 1. Verdict in short

1. **The proof of Theorem ST is correct.** I found no step in 3.2 that does not follow. [R]
2. **The sentence "The record had not tried it" (line 33) is false.** The record contains the same bootstrap three times, without
   supersymmetry and without any analogue of (EB). The hypothesis (EB), which is the one thing 3.2 adds to the source paper, is not
   needed in a rotation-covariant theory. Section 4 below gives the short proof. [R for the argument, C for the identity]
3. Several sentences around the theorem overstate it or are wrong: "full strength at every scale", "The condition is open", Remark 4,
   and the silence about (EB) as a second missing input for Yang-Mills. Corrected texts are in the tables.

## 2. Item by item

### Sections 0 and 1, claims about Section 3

| Item | Verdict | Reason or corrected text |
|---|---|---|
| Row 3: statement of ST, "PROVED from the hypotheses listed there" | HOLDS [R] | |
| Row 3: "my part is a version without supersymmetry" | HOLDS AFTER CORRECTION [O, R] | True relative to the paper, not relative to the record (section 3 below). Text: "a version without supersymmetry was already in the record, three times; what is added here is the interval (0, e/2) and Lemma 2" |
| Row 3: "For pure Yang-Mills I know nothing that supplies the smallness" | HOLDS AFTER CORRECTION [R] | Add: "nor do I know a proof of (EB) for any interacting theory" |
| Line 33: "The record had not tried it (one text search; not a guarantee)" | **FAILS** [O] | See section 3. A search of record/ for the paper's own number, 2612.20720, already gives three files |
| Lines 33-34: "the only recent method I found that turns an approximate statement at one energy into an exact gap" | HOLDS AFTER CORRECTION [O] | The record's three versions do the same |
| Lines 35-36: "the whole bootstrap, if one adds a natural energy bound" | HOLDS AFTER CORRECTION [R] | The bound is not needed: use the rotation charge (section 4) |
| Line 36: "What does not survive is the source of the smallness" | HOLDS [R] | |

### 3.1 Setting and hypotheses

| Item | Verdict | Reason or corrected text |
|---|---|---|
| Hilbert space, joint spectrum, DD | HOLDS [R] | Uniqueness of the vacuum is not used for "no spectrum in (0, e/2)": Step 4 gives H P_d = 0 directly |
| Densities as compatible bounded blocks, covariance, tau_E nondecreasing, p_mu(f) as a form on DD | HOLDS [R] | |
| (F) | HOLDS as a consistent hypothesis [R] | It is used at all energies F >= e, so the input is not only "at one energy" |
| (EB) | HOLDS as a consistent hypothesis, and in free theories [R] | It forces the vacuum expectation of p_mu to vanish (let s -> 0). It fails in a finite periodic box (an eigenstate has <p_0> = E/V for every s). I know no proof of it for an interacting theory; even one-sided quantum energy inequalities are "not known to hold generally" (abstract of arXiv:1912.11102) [O] |
| (Q): normalisation of f_R | HOLDS [R] | the integral over t of R^{-1} alpha(t/R) is 1 |
| (Q1): sign and support | HOLDS [R, C] | i[Q_mu, phi] = d_mu phi for lower-index T_{0 mu}. Spatial distance >= 2R, time difference < 2R. Write "for every R > 0"; the proof uses R up to infinity |
| (Q2) | HOLDS as a hypothesis [R] | This is what carries completeness, see the product test in section 5 |
| Reading of (EB), "Vacuum fluctuations of size s^4 are covered" | HOLDS AFTER CORRECTION [C] | Only with K growing like the square root of the number of species |
| "Q_mu^R maps DD into the Hilbert space ... follows from (F) and Lemma 1" | HOLDS [R] | |
| **Theorem ST** | **HOLDS** [R] | |
| Converse | HOLDS [R] | Read P_e for P_E. "when the vacuum expectation is 0" is automatic under (EB) |
| "up to a factor 2 in e the condition is necessary and sufficient" | HOLDS [R] | Any factor > 1 works: E_n = e(theta + (1-theta)2^{-n}), 1/2 <= theta < 1, eps_0 depending on theta. theta = 1 is impossible: a free field of mass M just below e has tau_e/e^4 -> 0 [C] |

### 3.2 Proof

| Item | Verdict | Reason or corrected text |
|---|---|---|
| N = max(18, 2m+1) | HOLDS AFTER CORRECTION [R] | m is not said to be an integer: N = max(18, ceil(2m)+1) |
| Lemma 1 | HOLDS [R] | h(w)/w^N and its second derivative are integrable for N >= 2. The boundary case k^0 = -D is harmless: f - f~ is Schwartz and its transform vanishes to all orders there |
| "shells ... summable, because N > m. So p_mu(f) maps DD into the Hilbert space" | HOLDS [R] | |
| G(E) exists in norm; identity with h_r; insertion of P_E and Pi_j | HOLDS [R] | Both factors map DD into the Hilbert space; the partial sums converge in norm |
| P_E term: R^3 norm(f)_1 tau_E^2 per product | HOLDS [R] | |
| Pi_j term: R^{3-N}, 2^j E - E' >= 2^j delta, tau <= K 2^{(j+1)m} e^4, N >= 2m+1 | HOLDS [R] | |
| (1), and the limit r -> 0 | HOLDS [R] | The filter is applied only to the charge, so the bound does not see r |
| (2): splitting, L^1 kernels, scaling C/s | HOLDS [R] | Symbol of order -1: O(abs(x)^{-3}) at 0, rapid decay at infinity, integrable in R^4 |
| Step 3: E_n - E_{n+1} = e 2^{-n-2}, inequality for g_n | HOLDS [R] | |
| t_{n+1} <= K r^3 + 2 C_3 g_n/r, choice r = g_n^{1/4}, (3), case g_n = 0 | HOLDS [R] | |
| Induction: 2^{6n-18n}, 2^{(6-N)n}, L^{-9/2}, order "c first, then L" | HOLDS [R, C] | Recursion saturated for 400 steps with four sets of constants |
| tau_{e/2} = 0 | HOLDS [R] | |
| Step 4: shells from e/2, R^{3-N} -> 0, use of (Q2), conclusion | HOLDS [R] | |

### 3.3 Free theories

| Item | Verdict | Reason or corrected text |
|---|---|---|
| Lemma 2, kernels abs(B), abs(D) <= c sqrt(w w') | HOLDS [R] | because abs(k) abs(k') + M^2 <= w w' |
| First term (Young / Schur step) | HOLDS [R] | for T_00 the constant is 4/(3 pi^2) sup abs(ghat) |
| Second term, identity for norm(H psi)^2, adjoint term | HOLDS [R] | |
| "(F) holds in the massless case with m = 4" | HOLDS [R] | Needlessly restricted: s = 3E in Lemma 2 gives (F) with m = 4 and one K for every M >= 0 |
| Maxwell "word for word" | HOLDS [R] | field strengths have kernels of size sqrt(w/2) times a polarisation |
| Fermions (ARGUED) | HOLDS, the mark is right [R] | Missing step, for a proof: on w <= 6s both kernels are g_s-averages of finite-rank kernels with trace norm <= C s^4, and a fermion bilinear is bounded by the trace norm; for w > 6s, w' lies in [2w/3, 4w/3] and the Schur step applies |
| "(Q1) and (Q2) are the standard facts" | HOLDS [R for the scalar] | The heading says PROVED for the scalar field; these two are cited, not proved |
| "the hypotheses do not hide a gap"; tau_E = const E^4 | HOLDS [R, C] | massless scalar: const >= 1/(16 pi^2) = 0.0063 |

### 3.4 Remarks

| Item | Verdict | Reason or corrected text |
|---|---|---|
| 1 Credit | HOLDS AFTER CORRECTION [O] | See section 6 |
| 2 t <= C t^{2a/(1+a)}, better than linear exactly when a > 1 | HOLDS [R] | a = 3/2 gives the paper's 6/5. But "must give" is wrong as a statement about the method: with the rotation charge no such bound is needed |
| 3 No lattice version, a = 1 | HOLDS AFTER CORRECTION, the mark ARGUED is right [R, C] | With an energy-only window the norm is c s E^3, sharp (local exponent 0.47, 0.65, 0.78, 0.86 between s/E = 0.2 and 0.0125, limit 1). Correct the first sentence: "On a lattice with continuous time only time translations have a local generator. On the Wilson lattice the generator is -log of the transfer matrix, which has no known local density." |
| 4 "the number of low states ... does not enter" | **FAILS as stated** [R, C] | tau_e >= norm(P_e p_0(0) Omega), a square sum over all states below e, so faint levels add up. For n free scalars it is at least 6.2e-4 sqrt(n) e^4, and K grows the same way for large n. Text: "No separate bound on the number of low states is needed. The number still enters through tau_e and K." |

### 3.5 Where this attack stops

| Item | Verdict | Reason or corrected text |
|---|---|---|
| "applies word for word to U(1) ... What fails there is tau_e <= eps_0 e^4" | HOLDS [R] | for the free Maxwell theory in the continuum |
| "in substance a gap at the scale e with a factor to spare" | HOLDS AFTER CORRECTION [C] | Give the size: in this proof eps_0 <= 10^{-38.7} at m = 4 and <= 10^{-25.6} for the best m (K = 1), against 6e-3 for a free scalar |
| "So Theorem ST does not advance the crux" | HOLDS [R] | |
| Super Yang-Mills sentence | HOLDS as a description of the paper's claim [O] | The passage from the vacuum to all low states is the paper's Appendix D, which Section 8 does not list as read |
| "tau_E/E^4 is close to its value for three free gluons" | HOLDS AFTER CORRECTION | Plausible but unproved, and unmarked. Mark it ARGUED |
| Bullet 1, first sentence (tau_E > eps_0 E^4) | HOLDS, and is PROVED, not only ARGUED [R] | it is the contrapositive of ST |
| Bullet 1, "a stress tensor of full strength at every scale" | **FAILS** [C] | Only strength > eps_0 follows, and eps_0 is below 10^{-25}. Also, (EB) with one K at all low energies depends on the choice of T: adding c(d d - g box)phi to a free massless field changes no charge, gives norm 0.065 c E^3, and breaks (EB) for E << c |
| Bullet 2, "The condition is open" | HOLDS AFTER CORRECTION [R] | No argument is given; see section 5. The conditional sentence after it is just ST, and must add "and (F), (EB), (Q) hold at e for the deformed theory" |
| Bullet 2, use for a small gluino mass | HOLDS AFTER CORRECTION | Mark it GUESS: neither the hypotheses nor the smallness is argued for the deformed theory |

## 3. The record had this theorem

| Where (under record/) | What it states |
|---|---|
| ym4d-fresh-attack-astra63/build.md, section 576, lines 33632-33693, Theorem 1019 "(a single small norm opens an interval)", (2159)-(2160) | X(A_0) <= c A_0^4/(1+abs(log A_0))^4 at one energy implies X(A_0/2) = 0 and a gap of at least A_0/4 |
| ym4d-method-transfer-astra63/transfer.md, Experiment CXXVII "a small operator at one length can suffice", from line 15759, (856), (866), (868); without the logarithm (870), (872), lines 15977 and 16025 | the same for T_{0i} (d = 4) and its curl (d = 5). Summary at line 750: "The small norm is an open Yang-Mills estimate" |
| ym4d-fresh-attack-b-astra63/build.md, section J, lines 795-908, Theorem J, (J.4)-(J.5) | same bands (1/2 + 2^{-n-1})/R, same radii 4^n R, same kind of filter and shells |

- All three use the local rotation charge. Line 872 of the last file says why: a translation commutator "would give an energy difference
  on the left, losing all diagonal matrix elements". That is the defect (EB) is brought in to repair.
- J.3 (line 906) there is bullet 1 of 3.5: N(v) = o(v^4) implies a gap.
- The same file goes past the point where 3.5 stops: Theorem AQ (line 3992), (AT.3), (AU.3) replace the operator norm by a vacuum
  two-point test, for instance t^8 S(t) -> 0. [O; I did not verify that part]
- Status in the record: marked PROVED by their authors, unrefereed. FINISH.md rows 2453, 2456, 2467 date the runs 12 to 16 December. I
  found no later note that rejects them. My own derivation of the common core is the next section.

## 4. Corrected theorem: (EB) can be dropped

Keep the setting of 3.1 with i, j in {1,2,3}. Put B_ij^R = integral of f_R(x) (x_i p_j(x) - x_j p_i(x)) d^4x.

- (Q1') If h is real, smooth, invariant under spatial rotations and supported in abs(x) <= R, then i[B_ij^R, p_i(h)] = p_j(h), i != j.
- (Q2') is (Q2) for the momentum charges, with -P_j in place of H. The joint spectrum is Lorentz invariant.

**Statement.** (F) for p_1, p_2, p_3, (Q1'), (Q2') and max_j norm(p_j^e) <= eps_0 e^4 imply that H has no spectrum in (0, e/2).

*Proof.* (Q1') is the rotation Ward identity: i[B_ij, T_0k] = (x_i d_j - x_j d_i) T_0k + delta_ki T_0j - delta_kj T_0i. The orbital part
vanishes against a rotation-invariant h, and the field comes back without a derivative (free-field identity checked in 360 exact cases,
refA_identities.py). Insert the shells of Step 1. Since norm(x_i f_R)_1 = R^4 norm(x_i f)_1, with tau now the maximum over j = 1, 2, 3,

  tau_{E'} <= C R^4 [ tau_E^2 + (R delta)^{-N} e^8 ],  hence  t_{n+1} <= C lambda_n^4 [ t_n^2 + (L 2^{n-2})^{-N} ].

There is no Step 2. The bound t_n <= c L^{-4} 2^{-8n} propagates if C c <= 2^{-9}, N >= max(16, 2m+1), and then L is large. So
p_j^{e/2} = 0. As in Step 4, P_j psi = 0 for psi in the range of P_d, d < e/2. A point (E, 0) of the spectrum with 0 < E < e/2 would, by
a small boost, give a point with energy below e/2 and nonzero momentum. So there is none. QED [R; induction also C]

The gain is quadratic instead of t^{3/2}, and Lemma 2 is not needed. What 3.2 still adds to the record is the interval (0, e/2) (the
record states a quarter) and a version that uses translations only.

## 5. Tests of the hypotheses

| Example | Result |
|---|---|
| Free massless scalar, Maxwell | all hypotheses hold; tau_E = const E^4; the smallness fails [R, C] |
| Free scalar of mass M | all hold with one K and m = 4. M < e/2: tau_e/e^4 >= 0.006 (seven masses computed). M > e: tau_e = 0. M just below e: tau_e small, gap M. All consistent with ST [R, C] |
| Product of two theories, T = T_1 + T_2 | holds with 2K; tau_e is at least that of each factor [R] |
| Product with T = T_1 only, theory 1 gapped, theory 2 massless | (F), (EB), (Q1) and the smallness all hold and there is no gap. (Q2) fails. So (Q2) is what excludes this, and it does [R] |
| Improvement term linear in phi | same charges; (EB) fails for E << c with fixed K [R] |
| Finite periodic box | (EB) fails as s -> 0; ST says nothing about boxes [R] |

The hypotheses are consistent, do not contradict each other and do not hide the gap. I found no counterexample to ST.

*Openness.* Convergence of vacuum correlation functions gives only lower semicontinuity: liminf tau_{E'}(deformed) >= tau_E(limit) for
E' > E. Up to that shift this makes {tau_e <= c} closed, not open, and it does not stop new low states from appearing at once. Openness
needs an upper bound of tau_e by vacuum data, uniform along the deformation. The paper's Appendix D.2-D.3 or (AP.5) of the record might
supply one. The file has neither.

## 6. Attribution to arXiv:2612.20720 (v2.txt)

- Accurate: E_n and R_n (E.2), filter (E.4), last step (lines 1214-1226), D as a projected derivative (7.1), exponent 3/2 and b^{6/5}
  (7.4)-(7.5). [O]
- Incomplete. Also in the paper, not named in Remark 1: the split into small and large transfer with cost 1/s, which is Step 2 (lines
  1179-1191); the polynomial bound that is (F), and the dyadic shells (lines 2253-2257); the approximate identity h_r (lines 2257-2259);
  the induction ansatz and the order "c, then L" (lines 2271-2280); "one energy" itself (line 1206).
- The author's own relative to the paper: T_{0 mu} in place of D, hypothesis (EB), Lemma 2. I found no variant without supersymmetry in
  the paper. The paper says its text was written entirely by GPT (line 59), so a reader should know the source is an unrefereed draft.
- Relative to the record the version without supersymmetry is not new (section 3).

## 7. Where the text misleads

1. "Small" is never quantified. With norm(f)_1 >= 36 pi, norm(alpha^{(N)})_1 >= 2^{N-1} N!, C_1 >= 1, C_3 >= 2, the scheme as written gives
   eps_0 <= 10^{-38.7} for K = 1, m = 4, at most 10^{-25.6} over all m, and 10^{-46} for K = 100, m = 4. [C] This limits the proof as
   written, not the best possible constant.
2. "One energy": the smallness is at one energy, but (F) is needed at all higher energies and (EB) at all windows s <= 3E.
3. "Natural energy bound" hides that (EB) is a second unproved input for Yang-Mills.
4. The condition is equivalent to a gap up to a constant factor in e. The file says so honestly, and also that the crux is not advanced.

## 8. The three most serious problems

1. **Novelty, and an unnecessary hypothesis.** Line 33 is false. The record has the theorem three times, without (EB), and goes further.
   Either drop (EB) (section 4), or present ST as a translation-only variant and cite the record.
2. **Strength and missing inputs are not stated.** (EB) is not known for interacting theories and is not listed as missing in Sections 0
   and 3.5. eps_0 is below 10^{-25} in this proof, so "full strength at every scale" is wrong.
3. **Wrong or unsupported remarks.** Remark 4 fails as stated. "The condition is open" has no argument, and the easy semicontinuity goes
   the other way. The sentence about three free gluons is unmarked. The lattice remark is too generous to the Wilson lattice.

None of these is a hole in the proof of Theorem ST.

## 9. What I did not check

The operator identities and Appendices A to D of the paper; sections AP to AU of the record file; whether (F) and (Q) are available in the
cited continuum constructions; Sections 2 and 4 to 9 of the refereed file.
