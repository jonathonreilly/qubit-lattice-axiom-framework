# Item 5 - a power rate for the limiting pressure curve. Working notes (attacker)

Started 2026-12-23. T56 = record/ym4d-method-transfer-astra63/transfer.md

## 1. The step in my own words
- T56 (483) L9037 gives Phi_2(r d_A(b);b) -> Psi(r) without a rate. The error sources in its proof: (i) (474) L8880s: going from a true blocked law to the pure
  cold law of the same depth costs B^(-1/2) (B = coupling at the splice), only a power of log(1/a); (ii) L.2 (fixed number of remaining steps) is qualitative; (iii) compactness.
- Proposal: linear response of a zero-form insertion decays like exp(-delta j) per block step (not like (1+j/16)^-2), and two runs are compared at depth d / d+1 at equal coupling,
  bare coupling retuned so that the terminal couplings agree. Remaining steps t = K-d, so error exp(-delta t) = power of d_A.

(notes follow)

## 2. First finds (file:line checked later)
- T56 is UNCHECKED by any other model (FINISH row 2456, L2564: "running STOPPED ... not DONE").
- T56 (463): V_j=(1+j/16)^-2 + C_* B^(-3/2). The floor C_* B^(-3/2) is the generated marginal coefficient, so the exp envelope alone cannot close; it closes only if the marginal part is
  subtracted at every level (re-tuning), i.e. for T_j = J_j - lambda_j J^unit_j.
- T56 L15126 (CXXI) itself says the error in (473) "can grow with the volume much faster than the volume itself" -> Q2.
- Prior art in record: rows 1391 (GEO, LOG, REL, Lemma AGE), 1392, 1395-1422, 1414 (gap-univk-geo-astra62, geometric rate; "Not run: deferred by the owner ... (GEO) stays open as written"),
  1454, 1557-1593, 1711/1718, ladder CARRY (record/library/ladders/CARRY.md). Sheet's claim "nobody tried" must be tested against these.

## 3. Analysis so far (saved before the last searches; line numbers to be re-verified in section 9)

(a) Induction with exponential weights. Term by term: closes for small delta (delta < 1/2, e^-delta >= 3/4, delta*C_H below the slacks 6g and r_0/1280);
    (468) then gives V_i <= e^(delta s) V_j because age <= score; (418) handles (1+s) e^(delta s) at a FIXED top grid. NOT as written: a zero-form insertion generates a
    marginal coefficient with floor |c_j| <= C_* B^(-3/2) that does not decay. Repair = subtract the marginal part at every level (this is the re-tuning in (b)).
(b) Classes. The runs with depth d and d+1 have different classical actions A_d, A_{d+1}; (474) needs the same d. (479) is only a VALUE bound on totals. New lemma needed: exponential
    convergence of the cell shares in the size norm (derivatives, locality). After matching the terminal couplings nothing but a power (times logs) should survive; unmatched only B^(-1/2).
(c) Volume. Constants in (473)/(474) come from (418): exp(C n^4), n ~ r L^h. So the step gives C exp(C r^4) d_A^(-delta), not r^p; reach only r <= c (log d_A)^(1/4) ~ beta^(1/4).
    d_A itself is defined through R = sum 16^(-j-1) Phi_2(2^j D) (all volumes): with exp-in-volume constants the error of d_A is only a power of 1/log d_A.
(d) Use. "One late cutoff" already follows from (483) without a rate (locally uniform convergence, (494)). A rate only changes how large r may be. Onset not explicit.
    The statement is purely ultraviolet (true for gapless twins), so it brings no infrared information.
(e) Earlier attempts: statement = (A1) of Theorem T (row 1332) = M2b; the exponential-age step = Lemma AGE / (GEO) of row 1391, queued as row 1414, never run. The rest of (A1): rows
    1395-1422, 1557-1593. ROW 1586 (gap-univk-skeleton.md) + check 1596: tree of 27 leaves and the DECISION "STOP (A1)" with restart triggers. The sheet does not mention these rows.
(f) X (row 2587) is not the same statement (KL of two noisy observation bands); same purpose; no result on file.

## 4. The (A1) line was STOPPED on file (found 2026-12-23, second session)
- record/library/gap-univk-skeleton.md (row 1586, FINISH L1677): L257 "(GEO) ... Row 1414 was never run ... No row has attacked it"; L259 Lemma AGE = L26, "O-M"; L299-310 Rule D and
  "**Decision: STOP (A1). Do not queue a proof row.**"; L312-315 restart triggers (R-a) an (A2) candidate or band engine with stated loss exponent, (R-b) account closes two-run chapter,
  (R-c) T0 reads a two-run statement; L319 "Row Y, gap-univk-geo-refiled" (named, not queued).
- Check 1596 (FINISH L1687, record/library/gap-univk-skeleton-check-astra62.md): L13 "**Stop the dedicated (A1) proof slot for now.** A proof of (A1) alone supplies no starting seed.";
  L15 corrections (D2 every-path claim fails, "A direct comparison of the total masses can bypass ..."); L90 RESULT "STOP the dedicated (A1) proof slot under Rule D1."
- The sheet mentions none of rows 1332, 1391-1422, 1557-1596, 1711-1756.
- CARRY ladder rows 1711 (L1801), 1718 (L1808), 1738 (L1828), files gap-carry-ca2a..ca2e: rate for the fixed box, other method; CA3 open.

## 5. More finds (second session)
- Check 1392 (record/library/gap-univk-rate-check-astra62.md) L25: general polynomial volume cost of degree p with a geometric tail, fit p(c kappa - log L) < log(1/q) = exactly the claimed use of the sheet
  (r^p against d_A^-delta), on file since 2026-11-22. L35: "even e^{D l^4} q^K pays for some unbounded loss, e.g. l_K = o(K^{1/4})" = what is left of the use with exp(C r^4) constants.
- record/library/gap-crux-sketch-carbon.md L343: with a finite-torus continuum limit the seed needs "only o_K(1) convergence at fixed physical l, NOT the geometric rate q^K needed by Theorem T".
- T56 L9236 (after (494)): "The first unproved dynamical estimate in (494) is a positive finite r satisfying (iii)." The rate does not touch it.
- next-plan-2583 (about L108): on row 1332 "I would not resume an unrestricted A1 or A2." FINISH L2694 (row 2586): "a success of X alone does not give (O)"; L2695 (row 2587): "A proof alone does not give a gap, because R-2583 is open."
- Direct comparison in step (b): T56 L8882 "The original hull label spaces can be quite different." So the straight path between the two hot densities is not in the ED class; T56 goes through the cold
  restriction for this reason. That detour costs nothing extra once the terminal coupling is re-tuned; the sheet's "instead of" is not needed and not available as written.
- d_A(beta) is defined in T56 (394) (about L7449) as min{D >= 3 : R_beta(D) <= A}, an integer, with R_beta(D) = log Z(D^4) - p_beta D^4 = sum_j 16^(-j-1) Phi_2(2^j D) (all volumes). Consequences:
  (i) delta <= 1 at best (rounding), (ii) with constants exp(C n^4) the error of the unit d_A itself is only an inverse power of log d_A: cut the sum at 2^J ~ (log 1/eps)^(1/4),
  tail sum 16^-j * O(4^j or 8^j). So in the unit of the sheet the step gives NO power even at r = 1. Repair: use the unit of the matched orbit, or a first crossing of Phi_2 itself.
- T56 CXXI-CXXII does have volume-uniform (extensive) estimates, (816), (825), but only for laws with likelihood ratio exp(zeta n^4) against a Wilson law, |b| <= H^-6 L^-4H (822)-(823).
  That is a second ingredient, not named in the sheet; it is the natural way to r^4.

## 6. Literature (web search 2026-12-23, generic queries)
- Husung, Marquard, Sommer, arXiv:1912.08498 (Eur. Phys. J. C 80, 200): in the Symanzik effective theory the cutoff effects of 4D Yang-Mills are a^2 times a power of the running coupling
  [g^2(1/a)]^gamma. Physics argument, not a proof. So the statement of the sheet is plausible with delta < 2 (delta <= 1 with integer d_A).
- No rigorous published two-cutoff rate for 4D Yang-Mills partition functions found (three searches, first result page only). Balaban/Dimock papers: bounds uniform in the cutoff, one run.

## 7. Cheap calculations (inline python, numpy; no file written; 2026-12-23)
A. Gapless twin, free compact U(1) photon on the periodic D^4 lattice (Villain, all six fluxes), exact mode sums, D = 3 ... 256. Here
   Phi_2(D; b) = 15 [ (3/2) log(2 pi b) + 6 log theta(b) ] + 25.51824 + c(D)/D^2 with c(D) between 49.2 and 87.0 (D = 3, 4, 8, 16, 32, 64: 87.0, 83.2, 56.1, 50.6, 49.5, 49.2).
   So the twin has a pure power rate, p = 0, delta = 2, for ALL D >= 3, and Phi_2 -> 51.3 (b = 1/2), 66.9 (b = 1), 118.7 (b = 10): never near 1/100.
   Multiply SU(2) by this neutral spectator: the statement of the sheet is unchanged (rate only), but no box passes at any cutoff. The rate carries no infrared information.
B. Hierarchical toy (Migdal-Kadanoff, SU(2), d = 4, factor 2, Wilson start; Phi_2 of the one-site torus with commutator plaquettes; 200 characters):
   (i) bare coupling chosen so that Phi_2(r=1) agrees: max over r = 1 ... 64 of |P_K - P_32| falls by 0.0757, 0.0728, 0.0712, 0.0701, 0.0692, 0.0686, 0.0680 per step (K = 2 ... 8), to 1/16.
   (ii) bare coupling shifted by the asymptotic slope only: error 1.05, 0.81, 0.56, 0.35, 0.21 at K = 2, 4, 8, 16, 30 (times K: 2.1 ... 6.3): no power.
   (iii) extra insertion u^2 (zero second order at the identity = "zero curvature form"), same bare coupling: error x beta_K = 98.6, 99.3, 98.7, 104.0, 107.2 at K = 2, 4, 8, 16, 30:
         the marginal floor is a REAL effect of size 1/beta, not a weakness of the bound. So step (a) alone, with exponential weights, cannot be true as a bound on the whole response.
   (iv) same insertion, bare coupling re-tuned: ratios 0.0669, 0.0652, 0.0644, 0.0639, 0.0636, 0.0633, 0.0632 -> 1/16. So the re-tuning of step (b) is what gives the power.
   Reading: the statement is plausible at fixed box in the matched form; step (a) needs the marginal part taken out at every level.

## 8. Third session: the step itself is on file for the other construction (rows 916, 924, 925, 1391, 1392)
Corrections to the notes above: (1) section 4 says the sheet mentions "none of rows 1332, ...": wrong, the sheet does cite row 1332; it does not mention rows 916-925, 1391-1422, 1557-1596, 1711-1775.
(2) section 3 (c): with T56's own weight (1+s)^3 the bound (418) gives constants polynomial in n (the fixed moments, L7830). It is the EXPONENTIAL score weight of the sheet that turns (418) into exp(C n^4).
(3) section 3 (a): the binding slack of the clipped shifts is 2g (differences, L8674), not 6g; and e^-delta >= 3/4 means delta <= 0.287.

- record/library/gap-univk-opus.md (row 924, FINISH L1011; check 925, L1012), the same comparison on the regular runs of the Sussman-Alpoge account:
  L200-212 Proposition 4.3 "(exponentially decaying step sources)": sources lambda_0^j give responses q_3^j for the coupling AND the irrelevant part, uniformly in the horizon (this is step (a) of the sheet, with the marginal part).
  L216-230 Proposition 4.4 "(two runs whose maps differ by decaying amounts). PROVED GIVEN (MAPCONV) and (CLASS).": run A of cutoff K from its step 1 against run B of cutoff K-1 from step 0, "and the same endpoint X" (this is step (b)).
  L234-236 Corollary 4.5: eps_K^reg <= 2 C ell^4 (H_* + s + t) q_3^(K-1), "beta' the run-B bare coupling tuned (R6, H = 0) to d's endpoint".
  L239-243: the account "does not supply (MAPCONV) for r_j, T_j, n_j, f_j"; L439 (MAPCONV) OPEN; L440 (CLASS) ARGUED only; L445, L448 vacuum and large-field parts OPEN.
  L401-402: "(UNIV-K) is a convergence statement along the first-passage chain. Through (ONE-K) it moves the seed to one cutoff; it does not supply a seed or a gap." = the claimed use of the sheet, and its limit.
  Check 925: 4.3 HOLDS, 4.5 HOLDS AFTER CORRECTION.
- "One cutoff is enough": Lemma ONE-K, row 916 (FINISH L1003; quoted in gap-shrink-box-fable.md L96); also gap-crux-sketch-fable.md L335-338: "(IR-LOSSY) is needed at one K_ref beyond a threshold. That is a single
  statement about one finite lattice system. It is far too large to compute, since beta there exceeds 2^2800, but the logic is finite."; L339 "The infrared input may be lossy."; L487 "(IR-LOSSY): no candidate with a first lemma."
- record/library/gap-univk-rate-fable.md (row 1391): L216 and L220, Lemma AGE = the exponential envelope in the age after the marginal part went to the coupling; planned as `gap-univk-geo`, row 1414, never run (FINISH L1505).
  L139-150: table of what each form of the rate buys. L150: "a geometric rate with a constant exponential in ell^4, closes Theorem T only in the bounded-loss case, where (A2) is already the seed". Check 1392 softens this (L25, L29, L35): it is a
  sufficient test, and even exp(D ell^4) q^K pays for a loss o(K^(1/4)).
- So of the sheet's claim "nobody in the record tried this step" only this is left: nobody tried it with the T56 expansions (hot labels inside the class, the suppression path of XLVIII). I found no such run and no rate for (483).
- One-run power rates in the mesh do exist on file (T56 L14801-14805, O(d_N^(-1/32)) for replacing an insertion; two-slab solution.md L13625-13629, d_N^(-c_b) for a gluing law). Neither compares two cutoffs.

## 9. Question 4, the live line
- next-plan-2583-astra63.md: X is (X) at L79-83, a KL distance of the normalized joint law of two noisy bands, multiplied by t^3/L^3, on a chosen sequence of rectangles. L108 on Theorem T: "X pays only for a normalized, noisy pair of lists
  on a chosen sequence of rectangles", "I would not resume an unrestricted A1 or A2." Check: next-plan-2583-astra63-check.md L177 (difference), L182 "(O) is the same budget law as (A3) of Theorem T", L263 "They are not charges on X."
- X was dispatched on 2026-12-23 (FINISH L2695), no result in this copy. "A proof alone does not give a gap, because R-2583 is open." R-2583: "Every proved price grows with the box, so no choice satisfies (O)." (L2694).
- With constants exp(C r^4) the sheet's rate gives overlap only up to side d_A (log d_A)^(1/4), i.e. exponent alpha = 0 in (O). For alpha = 0 the plan needs no rate at all: L99 "can dispense with X", L550 "In that special case an X job would be redundant."
- In favour of a rate, on file: L114 "a rate could materially change how good a lattice theorem is needed, including on other approaches."

## 10. Verdict
NOT A ROUTE TO THE GAP. The statement is open and plausible (toys, Symanzik counting); I did not refute it and I did not find a proof. A success would move the infrared statement from "box side <= R_0 d_A at one beta >= beta_0(R_0)", which (483) + (494)
already give without a rate, to "box side <= d_A^(1+eps) at one beta >= beta_0". Nothing on file produces the infrared statement in either form. The statement is true in gapless theories, so it cannot help to produce it.
What a success would give, step by step: rate => one late box with Phi_2 <= 1/200 suffices => Psi(r) <= 1/100 => (494)(iv), all later beta => the seed => the conditional gap for SU(2) of the lane.
Still missing after that: that one box (M3-A, "a lattice-level, quantitative form of the gap problem", gap-crux-skeleton-combined.md L767-768); a check of T56 (L871); the inputs named at T56 L9236; other gauge groups (T56 L858).

## 11. Answers to the five questions
1. Closes for small delta (delta <= 0.287, delta C_H < 2g and < r_0/1280): H = s + C_H(X+m) (L8669) costs exp(delta C_H (X+m)), paid by the slack at L8674; age <= score (L8745) gives V_i <= exp(delta s) V_j. Not as written: |c_j| <= C_* B^(-3/2)
   (L8641) is a floor that does not decay; subtract the marginal part at every level. My reading, term by term; not a written proof.
2. Not with r^p by the tools named: exponential score weight + (418) (L7828) = exp(C r^4); T56 L15126 names the mechanism. Then the box may be only d_A (log d_A)^(1/4). r^4 needs (816) (L15137-15139) along the whole comparison path; T56 has its input (815)
   only for laws within exp(zeta n^4) of a Wilson law (L15253). Also the unit d_A reads all larger volumes (L7447-7449), so with exp(C r^4) constants the unit itself carries an error that is only an inverse power of log d_A.
3. Not as they stand: hull label spaces differ (L8882), classical actions differ with the depth (L8942), (479) bounds values only (L8962). Same two gaps on file as (MAPCONV), (CLASS). After matching the end points only a power (times logs) survives; unmatched 1/beta.
4. Not the same statement, same budget law (section 9).
5. No: L large, floors last (L9037), compactness and subsequences (L9137). "One late cutoff" is a logical reduction, it cannot be checked by a computation: gap-crux-sketch-fable.md L336-338 (beta > 2^2800), gap-shrink-box-fable.md L118 (9 x 10^64 sites a side with C_U = 1).

## 12. Errors in the sheet
- "nobody in the record tried this step, and nothing on file has such a rate": rows 924/925 have it for the regular part, conditional on (MAPCONV), (CLASS), matched ends; rows 2065, 2070, 2075, 2193 have rates on growing sides. True only for the T56 form.
- "stopped by a process rule": the main line (A1) was stopped for content, rows 1586 and 1596: no infrared statement reads it. Rule 13 (c) was relaxed on 2026-12-23 (row 2588); that does not touch this reason.
- "The seed would no longer be needed at infinitely many cutoffs ... One single late cutoff would do": this comes from (483) + (494), not from the rate. The rate only replaces R_0 by d_A^eps.
- Row 2061 is leaf M2a (scale lock), not a two-cutoff rate (FINISH L2146); rows 2079, 2081 replace the rate by a weaker input (FINISH L2164).
- For real r the side must be rounded and d_A is an integer (T56 L7449), so delta <= 1.

## 13. What would revive it
An infrared estimate with a stated loss: a bound for boxes of side d_A^(1+eta) at late beta with a number eta (restart trigger (R-a), gap-univk-skeleton.md L313; the live candidate is R-2583). Then ask for p eta < delta, name the second ingredient ((816) along the path),
fix the unit, and compare with X, which pays three powers instead of four. If the rate is wanted for its own sake (uniqueness of the limit with a rate), the T56 form of (a) + (b) is the first place I would look; nobody ran it.

## 14. Not read, not done
review.md, the other sheets and folders in work/, FIND.md: not opened. The large run files only by grep, except T56 L856-872, L7440-7452, L7684-7850, L8600-9410, L15100-15350. Of the gap-univk files: 1391, 1392, 924, 1586, 1596 in the passages quoted, the others by title and log row.
The primary accounts (YM4_1400, CA-I to III) and all Lean files: not available here, not read. The proofs of T56 were not checked; everything said about them is conditional on them. The toys are guides, not proofs. Web: six standard searches, first result pages only.
One preprint server page could not be opened (bot protection). Two early appends used zsh heredocs, which make a temporary file under /tmp for a moment; since then the prefix points into this folder.

## 15. Addendum: the public releases in `_releases/` and the SA release (looked at last, by grep and headers only)
- FINISH L1545 (row 1454, a reading, unchecked), on the Sussman-Alpoge Lean release that T56 builds on: "No Lean statement gives (A1) in rate form or (A1*), on or off the trajectory: no comparison of log Z, the blocked density, its vacuum value or
  its local part between two bare couplings at two cutoffs; the release takes its limit by compactness". So the inputs of T56 supply no two-cutoff estimate either.
- `_releases/OpenAI-YM-20261104/README.md` L15: "Neither comparator proves that a mass gap exists or that the infinite-volume limit and its vacuum sector are unique."
- `_releases/OpenAI-YM-20261028/YM/WilsonBulk/Vacuum/Schur.lean` L4-19: a two-cutoff rate for the FREE (flat) kernel only, by a Schur identity, "Actual curvature and nonlinear lifts need separate bounds" (L18-19); YM/RG08/Cast/Rate.lean L26: a factor (a_N/a_i)^c for
  such kernels. This could supply the quadratic part of the missing lemma of question 3 (exponential convergence in d of the cell shares of the classical action, with derivatives and locality). The nonlinear part remains.
- Repeat of toy A with an independent script (2026-12-23): Phi_2 = 76.54, 72.07, 68.65, 67.75, 67.07, 66.92 at D = 3, 4, 6, 8, 16, 32 for b = 1; limit 66.87; (Phi_2 - limit) D^2 = 87.0, 83.2, 64.1, 56.1, 50.6, 49.5. Agrees with section 7.
- Correction to section 14: three (not two) heredocs ran with the default prefix (a temporary file under /tmp for a moment, one of them empty); the primary accounts are not in the folder; the releases are, and were not read beyond this.
