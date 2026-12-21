# The whole problem again: new or better approaches (row 2534)

Author: Claude Opus 5.6, lead session, 2026-12-21, at the owner's request: "can you take a look at the whole problem and come up with new / better approaches". Not checked by another model. Written without reading the output of row 2533 (Astra's plan, still running). This is a proposal. It queues no row.

Labels: PROVED (by hand here, unchecked), ON FILE (row named), ARGUED, GUIDE (floating point), RECALLED (literature from memory, not opened).

**Nothing here proves the crux. The band endpoints do not move.**

**Update, same day (row 2535): the first decisive step of section 2 was run and its stop rule is met. The first-choice ranking below is withdrawn. See `library/opus56-largen-attack.md`.**

## 1. What the problem looks like after the failures

1. The seed is one inequality on one finite box, Phi_2(D) <= 1/100 (S1a, S1b). Propagation in volume is done (S12; S5 (i) for every compact simple G, proved, unchecked).
2. With an ultraviolet carry (S1d, A1) it is needed at one cutoff only. So the crux is one finite inequality at one coupling.
3. For SU(2) that inequality is an integral over a very large number of variables with no small parameter. The failed lines all look for a structural reason for it to be small: a monotone quantity, a symmetry, convexity, a sign.
4. The solved cases cross the band in one of two ways: with an inequality valid at every coupling (2D O(3), O(4), by OpenAI; rows 1009, 1010), or with a second small parameter (large number of components).

So there are two kinds of new approach: find the every-coupling inequality, or bring in a second small parameter. Section 3 gives my reading of the first kind. I rank the second kind first.

## 2. First choice: large N in one physical box

**Idea.** Prove the seed for SU(N), N >= N_0, in place of SU(2). At N = infinity the integral of point 3 becomes a system of deterministic equations with positivity (planar loop equations). The seed needs them only on one finite periodic box, at one coupling. S5 then gives the gap for those groups. The target contract credits this at its scope (cmtev-contract-r8, 0.3 (e)). It is not the Clay statement for every G.

**Why it was parked, and why that reason is gone.** Rows 1779 and 1781 parked large N because there is "no bridge from large N to N = 2". On 2026-12-20 the owner dropped "SU(2) first". The parking reason was only the choice of group.

**What differs from ladders LD, PS, THM-T (rows 1708-1776).** Those asked for clustering uniform in the volume and in the boundary condition, at an order-one bare coupling. Their hard inputs were uniform local large deviations (LD) and uniqueness of the planar solution, and uniqueness fails in the 2D transcription (row 1765). Here:
- the box is finite and periodic, so no uniformity in volume or boundary is asked;
- uniqueness is not asked: only that EVERY planar solution on the box is centre-symmetric;
- the bulk first-order transition at N >= 5 is not crossed: the carry works from the weak side.

**Proposition 1 (PROVED as an implication, unchecked).** Fix a periodic box and the coupling per N^2. Suppose every positive tracial solution of the planar loop equations on that box has tr P = 0 for every straight winding loop P. Then for each eps > 0 there are c > 0 and N_0 with Prob(|tr P| > eps) <= exp(-c N^2) for N >= N_0. Moreover finitely many equations and positivity conditions already prove it.

Proof. (i) Concentration of the equations. For a loop l and a link e of l let Q_l be the single-link residual, including its explicit 1/N^2 terms. Integration by parts with a test function G, a polynomial in normalized traces, gives |E[Q_l G]| <= N^(-2) K E[|dG|], where |dG| is the sum of the absolute values of the coefficients of the derivative of G at e, and K depends on l and G but not on N or the volume. Take G = conj(Q_l)^k Q_l^(k-1). Its derivative is at most (2k-1)|Q_l|^(2k-2) times a constant. So E|Q_l|^(2k) <= (2k-1) (K'/N^2) E|Q_l|^(2k-2), hence E|Q_l|^(2k) <= (2k-1)!! (K'/N^2)^k and Prob(|Q_l| > d) <= 2 exp(-c' d^2 N^2). (ii) Positivity of the trace holds for every single configuration. (iii) Suppose no finite set of equations with a tolerance d > 0 forces |tr P| <= eps. Take tables of traces with ever more equations, d -> 0 and |tr P| > eps. A weak-* limit is a positive tracial solution with |tr P| >= eps, a contradiction. (iv) Use (i) for that finite set and a union bound. QED

ON FILE: step (i) is the configuration-wise concentration of row 1744 (9)-(11), and (iii) is the argument of Corollary U (row 1717). I found them again. The finite periodic box, and centre symmetry of all solutions in place of uniqueness, are what I did not find in the large-N files searched.

**What is still open on this route.**
- (LN1) At one box and one coupling, every planar solution is centre-symmetric.
- (LN2) From there to Phi_2 <= 1/100. The N^2 part of Phi_2 should cancel by volume independence (RECALLED: Eguchi-Kawai; Kovtun-Unsal-Yaffe). The order-one part is the linear response of the planar solution. It is a linear problem on the box, but it is the same kind of input as (RESP) (row 1722), which is open. **This is the main weakness.**
- (LN3) The carry A1 for SU(N) with constants uniform in N at fixed N g^2. A1 is open for SU(2) too.

**Three attempts to break it (criteria written before the runs, `opus56-approaches/PREREG.md`).**

| Test | Would kill it | Result (GUIDE) |
|---|---|---|
| T1. 2D Yang-Mills on a torus, character sum: area at which 4 log Z(t) - log Z(4t) = 1/100 | seed size grows with N | does not: 15.99, 15.05, 14.39, 14.00, 13.80, 13.61, 13.53 for N = 2, 3, 4, 5, 6, 8, 10 |
| T2. One-matrix centre model at N = infinity: couplings excluded by loop equations and Toeplitz positivity at order n | no progress with n | progress but slow: excluded below 0.499, 0.735, 0.831, 0.881 at n = 4, 6, 8, 12; true edge 1.000. With a first-order term: 0.099, 0.335, 0.431, 0.481; edge of solutions 0.889; transition 0.929 |
| T3. N^2 E\|R_k\|^2 for U(N) one-matrix residuals, N = 4, 8, 16, 32 | growth in N | flat: about 2.1, 4.0-4.1, 6.0-6.3 for k = 1, 2, 3 |

Reading of T2: a certificate stops where broken solutions cease to exist, not at the transition. That costs a larger box, which the carry can pay for only within its window.

**What could still kill it.**
1. Extra planar solutions with broken centre at every affordable box. The 2D transcription has a continuum of extra solutions (row 1765; check 1776). Whether any breaks the centre on a 4D box is not known. More conditions that true limits obey (reflection positivity, the selection test (V) of row 1777) may be needed.
2. Size. Just on the weak side of the bulk transition the unbroken box is about 9 links wide (RECALLED, Narayanan-Neuberger). Loops that wind it are at least that long. I expect a direct certificate to be far too large. A coarser effective action would be needed.
3. (LN2) may be as hard as the planar mass gap.

**First decisive step.** On paper, before any large computation: write (LN2) as an explicit linear problem on the box and decide whether centre symmetry with a margin implies its solvability. If it is equivalent to a planar mass gap with no saving from the finite box, stop the route.

## 3. The other approaches, with verdicts

| Approach | Verdict |
|---|---|
| **A. Make the crux a certified finite computation for SU(2).** With explicit constants in A1, one bound at one coupling decides the seed: if the seed holds with a margin, a finite computation proves it | Sound in principle, second choice. The work is explicit constants in A1 and a much lower weak floor. No method for the integral itself at a useful size. Section 2 replaces that integral by equations |
| **B. One-sided variance bound on stiffness** (direct term minus a trial covariance). An upper bound at every coupling | Found again: row 1244 Lemma 2.1, row 1383 Lemma BOG. In one step the error grows like (log length)^2/beta against a gain of log length, so by itself it does not show the needed 2/3 of the one-loop rate (ARGUED). 2D wins by iterating it over cells |
| **C. Port the 2D O(4) iteration** | Still blocked where the record says: it needs a continuous twist that is not a gauge change, and SU(2) gauge theory has only centre twists (rows 1011, 1016, 1188, 1193). I found no way round |
| **D. Spin dominates orbital, 4 against -1/3 in 11/3**, as an inequality at every coupling | No candidate inequality found. Not an approach yet |
| **E. A budget over scales** (finite total free-energy drop forces a quiet scale) | Found again: rows 1017, 1028. It does not exclude a plateau |
| **F. Define the trajectory by the gap itself** (approach the supremum of gapped couplings) | The gap becomes automatic, but asymptotic freedom becomes the open point. It moves the crux and does not shrink it |
| **G. Control theory: SU(2) with two massless adjoint fermions** (believed to have no gap) | On file as a screen (row 1686). It warns against soft arguments. It proves nothing |

## 4. Recommendation

Reopen large N in the finite-box form for one bounded question only, the first decisive step of section 2. Compare with Astra's own choice (row 2533) before any allocation. Do not reopen B, C or E without a new idea.

Credits: OpenAI (2D O(3), O(4)); Kazakov and Zheng (positivity with loop equations); Eguchi and Kawai; Kovtun, Unsal and Yaffe; Narayanan and Neuberger; lane rows as named.

RESULT: no proof of the crux and no endpoint moved. Proposed first choice: the seed for SU(N), N >= N_0, on one finite periodic box, where N = infinity turns the crux into deterministic loop equations with positivity. Large N was parked only for not reaching SU(2). PROVED as an implication, unchecked, mostly from lane results: if every planar solution on the box is centre-symmetric, winding traces are small with probability 1 - exp(-cN^2), and a finite certificate suffices. OPEN: (LN1) that symmetry at one box, (LN2) the order-one part of Phi_2 (main weakness), (LN3) a carry uniform in N. Three pre-stated kill tests did not kill it (GUIDE). Other approaches: found again, blocked or not yet approaches.
