# H9. Search for an error in `work/t17/curl-floor.md` (version 2)

**Verdict: correct, with one change in the statement: name the class of vacua (section 4, "Scope").**
I found no error in Step 6 and none in Steps 0 to 5, given the inputs I1 to I5. There was no step that I could not follow. The proof itself needs no change.

"CF:n" is line n of `work/t17/curl-floor.md`. PLAN = `record/library/next-plan-2569-astra63.md`, P = `record/library/plan-2569-P-astra63.md`, E = `record/library/plan-2569-E-astra63.md`.
Checked by me: every step of CF by hand, the programs in `work/attack2/h9/src/` and `own61.py`. Only read: the proofs inside PLAN, P and E and their checks. I re-derived I2, (6.1)-(6.3) of P and the iteration PLAN (13)-(16) in outline.
Not opened: other reviews, the Lean release. `step6.py` and `sharp.py` were read after my own derivation and tests.

## 1. Step 6, line by line: holds

- **w against N.** E_k <= v gives s <= v^2, |k| <= v, and int |k|^4 d^3k/(2E_k) <= pi v^6/3. So w^2 <= (pi/9) v^6 N. Right.
- **(6.1), v t <= 1.** With 1/t <= |k| <= 2/t and s <= v^2 <= 1/t^2 one has t E_k <= sqrt 5. The k-integral is at least a number times t^(-6), so y^2 >= c t^4 N(v), with c containing e^(-2 sqrt 5).
  All numbers, nothing from the phase. The written proof gives C = 1.80 in (6.1).
- **(6.1), v t >= 1.** w^2/v^10 <= y^2 (vt)^(-10) e^(2vt) <= y^2 (vt)^(-4) e^(2vt). Right, C = 1.
- (6.1) is linear in rho, so the best C is a supremum over single masses. I get 0.0887 (limit value 4/45, at v -> 0, s -> 0).
- **j <= J.** v_j t = 2^j/a gives C + log(y^2 a^4) - 4j log 2 + 2^(j+1)/a. Dropping -4j log 2 is allowed. The last term with weights 2^(-j-1) is 1/a for each j, in total (J+1)/a = 1. Right.
- **j > J.** Then j >= a, so v_j t = 2^j/a >= 2^a/a >= 2 and s_j <= t/2 in every case. The definition of K gives log^+ y(s_j) <= (2^j/a)^(1/2) log K(t).
  The weighted sum is a^(-1/2) 2^(-(J+1)/2) log K / (1 - 2^(-1/2)) <= 2.42 * 2^(-J/2) log K <= 2.42, because 2^(J/2) >= 1 + log K. Right.
- **Range of the supremum.** s_j -> 0, so all 0 < s <= t is needed, also below 1. That is what CF:17 says.
- **End.** The weights up to J add up to 1 - 2^(-J-1), in [1/2, 1). If log(y^2 a^4) >= 0 there is nothing to show, otherwise dividing gives -4A - C. This uses A >= 0, which is free (take c(B_0) <= 1).
  a <= 2.9 (1 + log(1 + log K)). Explicitly c = e^(-2A-5) works for all phases and all t.
- **Special cases.** y(t) large: trivial. K = 1: J = 0, a = 1, u = 1/t, one term, fine. t -> 0: log K(t) <= C(1 + log(1/t)), the bound falls very slowly, no conflict. t -> infinity: fine.

## 2. K(t) and the statements after the corollary: hold

- K(t) is finite: y(s)^2 <= C s^(10-2n) near 0, and (s/t)^(1/2) log(1/s) is bounded; y is continuous on [1,t].
- K(t) <= sup over s <= t of max(1, y(s)) holds because the weight is at most 1. "Largest value" (CF:17) should read "supremum": it can be infinite while K(t) is finite.
- "y bounded: the threshold is a constant" follows. The constant depends on the bound.
- "y(t) <= C t for t >= t_0": the part s >= t_0 gives at most log^+(Ct), the part s <= t_0 gives (t_0/t)^(1/2) log K(t_0) -> 0. So log K(t) <= 2 log t for t >= t_*, with c' universal. This is where the weight (s/t)^(1/2) is needed.
- The variant with 1 + M(t) (CF:131) also holds, with c depending on d.

## 3. Steps 0 to 5: no gap

- **Step 0.** Moebius maps, null vectors, density at most C b^(-4), Poisson mass and Jensen are right. A toy model with 170 random cone momenta (`src/step0.py`) shows the rate b/y also at |tau|, |X| = 6y.
- **Step 1.** |phi| >= p e^(-yE), choice of lambda, cut at E', the bound (r/y) sqrt(E'y) <= 3 C_5^(1/2) C_6^(-1/2) and log(1/a) <= C(K_0) K_p^(3/2) are right.
- **Step 2.** Total width (2C_h/v)(18 + (2/log 2)(B-1)), shell bounds and lower bound are right (also tested on 9 random spectra with B <= B_0).
- **Step 3.** eps = +1 or -1 follows from PLAN (11) for both components. Time differences are at most (2D_0+2)/v < R.
- **Step 4.** All domain and commutator steps in (a)-(e) are right.
- **Step 5.** Both identities are exact (numerical error 6e-14). Z(u) > A at one u gives w(v) <= C v^(5+2.88), so y -> 0, so a gap by I4. The case w(v) = 0 for some v is covered by I4.
- **Constants.** Everything depends on B_0 = 9 + 20 log 2 and fixed test functions only. The phase enters only through finiteness (polynomial bounds, domain D), never through a constant. The unit size of T comes from I3.

## 4. Inputs: every cited place says what is used

| Input | Place | Finding |
|---|---|---|
| I1 | P:190-237, 267-279; check 146-152 | holds. V is Hermitian there. The change to V V^* in CF:34 is right: only norms of V_s^* x and the commutator i^k int g^(k) V_s V_s^* occur |
| I2 | P:247-257; check 153-156 | holds. The source does it for one special operator, but the proof uses only the properties listed in CF. Re-derived |
| I3 | PLAN:314-321; `next-plan-2524-astra63.md`:320-338; checks 55 and 114-146 | holds, eigenvalue +1 or -1 |
| I4 | P:303-307 (6.3), P:165-169 (4.2), PLAN:50, 61-66 | holds. Row 2571 (log line 2679) and row 2578 (log line 2686) say HOLD. I found no later correction in the log |
| I5 | E:26-31 (1); check 50, 75 | holds, rho lives on s > 0, null and spin-zero parts drop out of the curl |

- **Scope, the one point to change.** CF:9 defines the setting by PLAN:30-52, which allows any MatchedRun. I1, I2 and the parts of I4 taken from P need the energy bound (2.2) of P.
  That bound is proved for the published SU(2) run with any increasing period sequence (P:17, 42, 52-56; check line 44), not for an abstract MatchedRun. CF should say so.
- **A shorter way to a gap in Step 5.** (6.3) uses PLAN (17). This is not needed: P:288-296 gives t^5 p(t) -> 0 directly, and PLAN:227-232 (3) needs only the insertion norm p(t). The theorem then rests on one link less.
- The places cited for support and history (Theorem 1410, (439'), (1796)-(1806), (1803), (2411), (AW.4), (AW.5)) say what CF reports. I read the proof of Theorem 1410 once and saw no error.

## 5. Attempts to break it

| Test (own program) | Result |
|---|---|
| (6.1) and Step 6 with explicit constants, 200 random spectra, 2.1 million (v,t) pairs, log K up to 5e5 (`step6_own.c`) | no violation |
| **Worst case over all positive measures** with Z <= A and log K <= L. This is a convex problem, solved by a barrier method (`worst.c`) | min y (1+log(1+L))^2 / y_photon = 1.27, 1.16, 0.97, 0.75, 0.61, 0.53, 0.48, 0.42, 0.39 for L = 3, 5, 10, 30, 100, 300, 1e3, 1e4, 1e5. y_min^(-1/2) grows linearly in log L, so the product tends to about 0.3 (extrapolated), not to 0. Solver accuracy in y: better than 0.5 % up to L = 1e3, about 4 % at L = 1e5 |
| Same with larger A (`worst_A.log`) | minimum falls like e^(-1.1 A) for log K = 1, in line with Step 6 |
| Theorem on free photons with P(-Box)T, maximising Z over the zeros of P (`theorem_toy.py`, `toy_search.c`) | no P was found that beats the plain photon P = 1 (about 590 starts, real and complex zeros, multiplicity up to 300; differences above zero are rounding, below 1e-9). With weights q^j instead of 2^(-j) the bound breaks at q = 0.45, 0.4, 0.3 (nothing found at 0.48 in 120 starts). So the test has power, and it fits a border at 1/2 |
| Extremal P of the sharpness example, Z at all scales (`Z_of_extremal.py`) | Z_P(v) <= Z_photon at every v |
| Free photons | y = sqrt(3/(128 pi^4)) = 0.0155 for all t, K = 1. No conflict (c is not computed) |
| Free massive scalar | y(t)/y(0) = 0.47, 0.026, 0.0009 at m t = 1, 3, 5, and Z = infinity for v < 2m. The threshold is crossed, and there is a gap |
| Reading that dips near one t | possible. The dip costs a large earlier K; the worst-case measures above are of this kind and stay above the bound |

No positive measure with Z <= A violates the corollary: Step 6 is a proof of this from I5 alone, and the search agrees. The search also shows that the power 2 is the best possible for positive measures.

## 6. Small points (none affects the proof)

1. CF:140. The numbers 3.97, 4.07, 4.11, 4.12 are reproduced. They use log^+ of y in units of its free value (`sharp.py` line 5), not K as defined in CF:17. With the true photon value they are 3.86, 4.02, 4.08, 4.11.
   The limit is (pi^2/4) sqrt(8/3) = 4.03 (my asymptotics; the increments up to n = 512 agree), so the values overshoot slightly before they settle.
2. CF:25-27. For bounded y the checked bound P:405-409 (8.2) already gives a constant threshold: y >= c exp(-C sqrt(1 + log^+ M)). The gain of the corollary is the weaker dependence on growing earlier readings. CF:27 quotes only the second half of (8.2).
3. CF:25. "One reading at one t" also needs a bound on all earlier readings, and c is an existence constant.
4. `step6.py` tests only log K <= 27. The tests above go much further and agree.
