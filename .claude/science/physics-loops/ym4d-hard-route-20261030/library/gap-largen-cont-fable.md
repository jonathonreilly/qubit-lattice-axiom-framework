lead: anthropic/claude-fable-5-2 laptop subagent
Started Sat Nov 28 20:21:39 UTC 2026. Author only, checked by no one.

# FINISH row 1749: the continuation tool (ladder CONT)

## Plan (written first; steps are filled in as they are done)

1. Read ladders/README.md, ladders/CONT.md, rows 1720, 1726, 1716 (+1721), 1744.
2. CT1: state the continuation theorem (grid certificates + Lipschitz bound in b).
3. CT2: exact first step above 19/200 or 23/250.
4. CT3: margin behaviour, where the march stops.
5. CT4: the scale axis; join with CARRY and LANGEVIN.
6. Ladder update. RESULT line.

Sources read in full: the brief; ladders/README.md, ladders/CONT.md; row 1720 (gap-largen-gpu-build-astra62.md); row 1726 (gap-largen-lq5-astra62.md); row 1716 (gap-largen-ps-tool-fable.md). Read in part (RESULT lines, the section list, and the lines named below): checks 1743, 1747, 1721; row 1744 (section headings, PROVED statements and ladder update only) and its check 1748 (not finished when read); ladders CARRY.md, LANGEVIN.md, PS.md; row 1741 (gap-largen-lv4-fable.md, Theorem B statement and RESULT only); the twin test of gap-purity-crux-card.md. No web. Scripts: /private/tmp/claude-501/largen-cont/ (ct2.py, run_ct2.py, search3.py), run with python3 -I, fractions only.

Convention: the action is N beta sum_p ReTr U_p (row 1720). Row 1726 writes b for the same number. u = beta/2.

## 0. Answer to the owner's question, short

1. Yes, there is a standard method. It is certified continuation: a certificate at a grid point, plus an exact bound on how fast the certificate can degrade when the coupling moves, proves the statement on a whole interval. The grid is refined where the margin is small. Section 1 states it for our equations.
2. For the certificate that we have (row 1720), finer chopping in the coupling buys nothing. PROVED: that test is monotone in beta, so one certificate at the right endpoint covers the whole interval from 0. The resolution that matters is not the coupling. It is the loop length (the head) and the a priori bounds on all solutions.
3. First step, exact: the range moves from 19/200 to 193/2000 (section 2). The step is small because this certificate class is almost used up. It has a proved wall at beta = 1/6.
4. Chopping the coupling cannot close the crux alone. Two reasons. At large N the march must stop where uniqueness stops (the reported bulk transition, if it is real at N = infinity). For the SU(2) continuum target the bare coupling goes to infinity and the margin in lattice units goes to zero, so no finite grid ends. The axis that can work is the scale axis (section 4): finitely many order-one renormalisation steps as certified computations, between Balaban's weak-coupling steps and a strong-coupling certificate.

## 1. CT1: the continuation tool, exact specification

### 1.1 Objects

A tracial loop function is w(l) = tau(u_l) as in row 1720. Sol(beta) is the set of normalized tracial loop functions on Z^4 that satisfy (P) and (C) of row 1720 at beta. The statement to carry is

  U(beta): Sol(beta) has exactly one element W_beta.
  ST(beta; kappa): every tracial w with (P) residual at most eta on all rows, which obeys the a priori bounds of the certificate, has ||w - W_beta|| <= kappa eta in the certificate norm.

The certificate norm of row 1720 is ||delta|| = sup_l |delta(l)| / (r(l) a^|l|) on cyclically reduced loops, with a class factor r(l) in {1, r_B, r_T, r_U} from the maximal-vertex classes of row 1720, and x = a^2 > 1, z = x^-2.

**Comparison identity (row 1720, PROVED there, checked by 1743).** For w in Sol(beta), w' in Sol(beta'), delta = w - w' satisfies on each chosen row (l, e)

  delta(l) = (1/n_e) [ - sum_{x != y} s_x s_y ( delta(l_xy) w(l_yx) + w'(l_xy) delta(l_yx) )
                       + (beta/2) sum_x s_x sum_p ( delta(l^-) - delta(l^+) )
                       + ((beta - beta')/2) sum_x s_x sum_p ( w'(l^-) - w'(l^+) ) ].

So delta = A[beta; w, w'] delta + (beta - beta') g[w'], where A is linear, its split entries are values of w and w', its deformation entries are +-beta/(2 n_e), and |g(l)| <= 6.

### 1.2 What a certificate at one coupling is

A certificate at beta is the finite data (x, classes and factors r, a table E, a matrix M) and the finitely many rational inequalities that prove

  theta(beta; E) := sup over w, w' in the table E of | 1 - M (1 - A[beta; w, w']) |_omega < 1,   mu := |M|_omega finite.

Here |.|_omega is the weighted absolute row sum (row 1716, Lemma K). E is a table of a priori bounds: for each loop class an interval (or a cap on the modulus) that holds for **every** element of Sol(beta). With M = 1 this is the row-sum test of row 1720. With a head matrix M and a tail matrix it is Theorem C of row 1716.

**Lemma CT-0 (one coupling). PROVED** (it is row 1716 Theorem C with L = 1 - A; one line). If theta < 1 and the table E holds for all of Sol(beta), then U(beta) holds (when Sol(beta) is not empty, which row 1720 proves for every beta >= 0), and ||delta|| <= (mu/(1 - theta)) ||(1 - A) delta|| for every bounded delta. Proof: delta = (1 - M(1 - A)) delta + M (1 - A) delta. For two solutions at the same beta, (1 - A) delta = 0 and ||delta|| is finite (|w| <= 1 and r >= r_U > 0). QED.

### 1.3 The interval step

**Theorem CT (interval certificate). PROVED as an implication.** Let b_i < b_{i+1} = b_i + h. Suppose
- (EN-I) the table E_i holds for every element of Sol(beta), for every beta in [b_i, b_{i+1}];
- (C-i) the certificate at b_i passes with this table: theta_i := theta(b_i; E_i) < 1, with M_i, mu_i;
- (L-i) h < (1 - theta_i) / (mu_i c_D), where c_D bounds the weighted row sum of the deformation part of A per unit of beta.
Then U(beta) holds for every beta in [b_i, b_{i+1}], with theta(beta; E_i) <= theta_i + mu_i c_D (beta - b_i) < 1. For w in Sol(beta), w' in Sol(beta') in the interval,

  ||w - w'|| <= mu_i c_g |beta - beta'| / (1 - theta_i - mu_i c_D h),   c_g := sup_l |g(l)| / (r(l) a^|l|) <= 6/(r_U a^4).

Proof. A[beta] - A[b_i] has only deformation entries, each (beta - b_i)/(2 n_e) in modulus, and the split entries stay in the same table by (EN-I). So |M (A[beta] - A[b_i])|_omega <= mu_i c_D (beta - b_i). Apply Lemma CT-0 at beta. For the Lipschitz bound use the comparison identity with the inhomogeneous term. QED.

Exact constants in the norm of row 1720: a singleton row has 12 children, six of length at most |l| + 4 and six of length at most |l| + 2, so c_D <= 3 (x^2 + x) / r_U. (With the class bookkeeping of row 1720 the four rows give the sharper per-row values (3/2)(x^2+x)(1+r_U) - (x-1)/2 and so on; see section 2.)

A finite set b_0 < ... < b_m with (EN-I), (C-i), (L-i) at each i proves U on [b_0, b_m] and a Lipschitz master field there. The Lipschitz bound excludes a kink of the planar pressure on the interval (row 1720, section "The plaquette pressure", same argument). This is the tool. Finer resolution is used where 1 - theta_i is small: the step is at most (1 - theta_i)/(mu_i c_D).

**Corollary CT-M (monotone certificates). PROVED.** If M = 1, the table is a set of caps on moduli that are nondecreasing in beta, and all entries of the row-sum majorant are nondecreasing in beta, then theta(beta) <= theta(b) for 0 <= beta <= b. One certificate at b proves U on [0, b]. No grid is needed. Row 1720's test has this form (its caps and its four rows are nondecreasing in beta; row 1720 says so and check 1743 confirms the monotonicity, lines 109 and 115). So for that test the answer to "finer and finer pieces" is: one piece is enough, and the range is the range of the test.

When is a grid needed? When the certificate uses signs: a head inverse M != 1 tuned to W_{b_i}, or a table centred at numerical values of W_{b_i}. Such a certificate is not monotone. Then Theorem CT is used as written, and M_i is recomputed at each grid point.

### 1.4 The part that chopping does not supply: (EN-I)

(EN-I) is a bound on **all** solutions at each beta of the interval. It cannot come from the continuation itself. PROVED by example in kind: row 1744 gives exact solutions on the weak side that do not come from the strong branch, and row 1720 shows that a pressure kink gives two solutions at one coupling. A second solution can be far from W_{b_i}; stability at b_i says nothing about it. So "unique at b_i and stable" does not give "unique at b_i + h" for small h. What the Lipschitz bound gives is only this: inside a region that is already certified, a table centred at W_{b_i} with radius rho_l(h) = mu c_g a^|l| r(l) h/(1 - theta) is valid at b_i + h.

Sources of (EN-I), by name:
1. Monotone caps from the equations and trace positivity (force bound, moment recursions). Available now. PROVED in row 1720. They stop closing near beta = 0.11 in the present form (section 3).
2. Two-sided bounds from positivity of the loop Gram matrix plus the loop equations (a semidefinite programme with an exact rational dual certificate; this is item (EN) of row 1716, not built). A dual certificate found at b_i is a finite list of rationals; its bound is a polynomial in beta, so it holds on an interval with an explicit Lipschitz loss. This fits Theorem CT directly. ARGUED, not built.
3. Positivity plus the physical class: restrict Sol to limits of Wilson states (reflection positive, translation invariant, the flux test of row 1720). This changes the statement from U to "unique physical solution". ARGUED.

### 1.5 Volume uniformity

The equations are on Z^4 and the statement U is an infinite-volume statement. The finite statements come from locality, not from a finite-size criterion in the Dobrushin-Shlosman sense:
- (PS') free boundary: when theta < 1 with a strict margin, a function that solves (P), (C) approximately on a cube of side L is close to W_beta on the central short loops, for any boundary values. Row 1720 proves this with explicit L, l_1, delta on [0, 19/200] (checked; the update count is ARGUED per check 1743). The mechanism is general: n rows of the comparison reach distance n and length 4n, and the error is at most q^n. It applies to any certificate of Theorem CT with M of finite range. ARGUED for the general case; the constants must be recomputed per certificate.
- Finite rank and finite volume: row 1722 Lemma I' (rank cutoff, corrected in check 1719) turns (PS') into the separated-cube estimate, uniformly in volume above the rank cutoff. CITED from row 1720, not rederived here.

Is this the tail lemma (TL) that row 1716 left open in 4D? Partly, and the split is exact:
- For beta < 1/6 with M = 1 the tail is closed. Row 1720 closed it: the missing item in row 1716 section 4.3 was a bound on W on all loops, and row 1720 supplies it for reduced loops by the caps C_j and the generating function. So inside the window Theorem CT has no open tail input. PROVED (rows 1720 + 1743).
- For beta >= 1/6 every identity-tail certificate fails: PROVED for the weight e^(m r) a^|l| (row 1716 section 4.1, confirmed by check 1721) and for the four-class test (row 1720, beta_test <= 1/6, confirmed by check 1743). For general positive weights bounded below it is ARGUED, not proved. Past 1/6 the continuation needs a tail matrix N != 1. That is exactly (TL) of row 1716. It is open in 4D.

## 2. CT2: the first step, exact

**Result. PROVED by exact rational computation on top of the checked lemmas of row 1720 (not Lean-checked; author only).** The amended planar equations (P), (C) on Z^4 have exactly one normalized tracial solution for every

  0 <= beta <= 193/2000   (= 0.0965; the old endpoint was 19/200 = 0.095).

The new interval is (19/200, 193/2000]. By Corollary CT-M the single certificate at 193/2000 covers all of [0, 193/2000]. The master field is Lipschitz in beta there and the planar pressure has no kink there (row 1720's argument with the new q).

What is used from row 1720, all checked by 1743 (HOLDS):
- the moment inequalities of its section "Moment bounds": b^2 <= g m; A_1 <= max(m, g v); m <= u(1 + t_2 + 10 g v); t_2 <= min(b + m^2, m^2 + u(m + t_3 + 10 v)); t_3 <= b + 2 m t_2; v <= max(m, beta(A_4 + 5b)); A_j <= b + S_j; A_j <= max(m, S_j + g A_{j+1}); the same table formulas E_2, E_3, K_2, K_3, K_4, V, T_2, M;
- the split coefficient bound 2 sum_j C_j z^j for any caps C_j >= A_j, and the generating function F = g_0 + F^2 with S <= 1 - sqrt(1 - 4 g_0);
- the general four-row test of its section "Coupling range of the test" (check 1743, item 10: "The general four rows and the savings h and h r_B agree"), with D = 6u(x^2 + x), h = u(x - 1):

  S + (D/2)(1 + r_U) - h < 1,
  (D/2)(1 + r_U) - h < r_B,
  (D/2) r_U + (D/3) r_B + D/6 - h r_B < r_T,
  (D/2 + 2ux) r_U + 2ux^2 r_T + D/6 - h < r_U.

What is new here: the caps are iterated to (near) their fixed point by machine, with J = 32 bins instead of 5, and x, r_U, r_T, r_B are re-chosen. Every inequality is applied to valid caps and gives valid caps, so any number of rounds is allowed. Every value is rounded **up** to a multiple of 10^-6. Square roots are replaced by rationals that are verified by squaring (upper bound for the force cap, lower bound for sqrt(1 - 4 g_0)). Caps start from |w| <= 1.

Monotonicity in beta (needed for CT-M; PROVED, one line each): u, g, beta enter the cap formulas with nonnegative coefficients inside min, max, sums, products and square roots, so caps computed at 193/2000 are caps for every smaller beta >= 0. The four left sides are S plus beta times a constant, and the constants are positive: (3/2)(x^2+x)(1+r_U) - (x-1)/2; the same; and in rows 3 and 4 the terms D/3 - h = u(2x^2 + x + 1) > 0 and D/6 - h = u(x^2 + 1) > 0.

Core of /private/tmp/claude-501/largen-cont/ct2.py (complete logic; python3 -I; fractions only):

```
DEN = 10**6
def up(q):  n = -((-q.numerator * DEN) // q.denominator); return Fr(n, DEN)        # round up
def sqrt_up(q):
    s = Fr(isqrt((q.numerator * DEN * DEN) // q.denominator) + 2, DEN); assert s * s >= q; return s
def caps(beta, J, rounds, sweeps):
    u = beta / 2; g = 6 * beta
    b = min(Fr(1), sqrt_up(g)); d = Fr(1)        # |w| <= 1 ; b^2 <= g m <= g
    for _ in range(rounds):                      # first table of row 1720
        E2 = b + d * d; E3 = b + 2 * d * E2
        K2 = min(E2, max(d, d * d + g * E3)); K3 = b + 2 * d * K2; K4 = b + 2 * d * K3 + K2 * K2
        V = max(d, beta * (K4 + 5 * b))
        T2 = min(E2, d * d + u * (d + E3 + 10 * V))
        M = u * (1 + T2 + 10 * g * V)
        b = min(b, sqrt_up(g * M)); d = min(d, up(max(M, g * V)))
    A = [None, d] + [Fr(1)] * (J + 1)            # caps on bins 1..J+1
    def S(j): return sum(A[i] * A[j - i] for i in range(1, j))
    for _ in range(sweeps):                      # second table of row 1720
        for j in range(J + 1, 1, -1):
            c = b + S(j)
            if j <= J: c = min(c, max(d, S(j) + g * A[j + 1]))
            A[j] = min(A[j], up(c), Fr(1))
    return b, d, A
def split_bound(b, A, J, z):
    C = [None] + A[1:J + 1]; coef = []
    for j in range(1, J + 1):
        conv = sum(C[i] * C[j - i] for i in range(1, j))
        if C[j] < conv: C[j] = conv              # raising a cap keeps it a cap
        coef.append(C[j] - conv); assert coef[-1] >= 0
    g0 = sum(c * z ** (j + 1) for j, c in enumerate(coef)) + b * z ** (J + 1) / (1 - z)
    assert 4 * g0 < 1
    lo = sqrt_up(1 - 4 * g0) - Fr(4, DEN)
    while lo * lo > 1 - 4 * g0: lo -= Fr(1, DEN)
    assert lo > 0 and lo * lo <= 1 - 4 * g0
    return 1 - lo, g0                            # S <= 1 - sqrt(1 - 4 g0) <= 1 - lo
def rows(beta, x, S, rU, rT, rB):
    u = beta / 2; D = 6 * u * (x * x + x); h = u * (x - 1)
    assert 0 < rU <= rT <= rB <= 1 and x > 1
    return [(S + D / 2 * (1 + rU) - h, Fr(1)), (D / 2 * (1 + rU) - h, rB),
            (D / 2 * rU + D / 3 * rB + D / 6 - h * rB, rT),
            ((D / 2 + 2 * u * x) * rU + 2 * u * x * x * rT + D / 6 - h, rU)]
```

Exact output of run_ct2.py (J = 32, 30 rounds, 80 sweeps; 0.3 s; the decimals after "~" are prints of the exact rationals):

```
=== CT2 certificate at the new endpoint
beta = 193/2000  x = a^2 = 33/25  z = 625/1089  (rU,rT,rB) = 269/500 577/1000 67/100  J = 32
 force cap b = 46223/200000  A_1 cap d = 23063/250000
 caps A_2..A_8 = ['23063/250000', '51399/500000', '74073/500000', '26051/125000', '139989/500000', '351683/1000000', '82491/200000']
 g0 < 17247/125000  split coefficient S <= 330601/1000000
  row 1: lhs = 99693/100000 ~ 0.996929  <  1 : True ; lhs/rhs ~ 0.996929
  row 2: lhs = 666329/1000000 ~ 0.666328  <  67/100 : True ; lhs/rhs ~ 0.994520
  row 3: lhs = 286951/500000 ~ 0.573901  <  577/1000 : True ; lhs/rhs ~ 0.994630
  row 4: lhs = 107271/200000 ~ 0.536355  <  269/500 : True ; lhs/rhs ~ 0.996942
 q = max lhs/rhs = 996943/1000000  pass: True  margin 1-q >= 3057/1000000
=== the same test at the old endpoint 19/200 (re-optimised parameters)
beta = 19/200  x = a^2 = 32/25  z = 625/1024  (rU,rT,rB) = 119/250 129/250 31/50  J = 32
 force cap b = 224043/1000000  A_1 cap d = 88061/1000000
 caps A_2..A_8 = ['88061/1000000', '88061/1000000', '116501/1000000', '40893/250000', '223761/1000000', '146209/500000', '71467/200000']
 g0 < 2337/15625  split coefficient S <= 18309/50000
  row 1: lhs = 241677/250000 ~ 0.966707  <  1 : True ; lhs/rhs ~ 0.966707
  row 2: lhs = 37533/62500 ~ 0.600527  <  31/50 : True ; lhs/rhs ~ 0.968592
  row 3: lhs = 500227/1000000 ~ 0.500227  <  129/250 : True ; lhs/rhs ~ 0.969432
  row 4: lhs = 115369/250000 ~ 0.461475  <  119/250 : True ; lhs/rhs ~ 0.969485
 q = max lhs/rhs = 484743/500000  pass: True  margin 1-q >= 15257/500000
=== first failing grid value tried (no parameters found by the search; shown with the best found)
beta = 967/10000  x = a^2 = 331/250  z = 62500/109561  (rU,rT,rB) = 271/500 18157/31250 673227/1000000  J = 32
 force cap b = 232081/1000000  A_1 cap d = 2901/31250
 caps A_2..A_8 = ['2901/31250', '105757/1000000', '15257/100000', '26783/125000', '286627/1000000', '7147/20000', '210121/500000']
 g0 < 68709/500000  split coefficient S <= 65787/200000
  row 1: lhs = 62593/62500 ~ 1.001488  <  1 : False ; lhs/rhs ~ 1.001488
  row 2: lhs = 672553/1000000 ~ 0.672553  <  673227/1000000 : True ; lhs/rhs ~ 0.998999
  row 3: lhs = 580443/1000000 ~ 0.580443  <  18157/31250 : True ; lhs/rhs ~ 0.999000
  row 4: lhs = 271447/500000 ~ 0.542893  <  271/500 : False ; lhs/rhs ~ 1.001648
 q = max lhs/rhs = 62603/62500  pass: False  margin 1-q >= -103/62500
```

Cross-check against row 1720 at 19/200 (a test of the script, not a proof step): the script's force cap 0.224043 and A_1 cap 0.088061 are below row 1720's hand values .225 and .090, as they must be after more rounds; its fixed-point relations A_4 = S_4 + g A_5 and A_5 = S_5 + g A_6 were recomputed by hand from the printed values and hold to the rounding.

Scope and limits of CT2, stated plainly:
- The step is +0.0015 in beta. The margin at the new endpoint is 1 - q >= 0.003057.
- The parameters were found by a float-guided search (search3.py). Only the exact check counts.
- "Fails at 967/10000" means: the search found no parameters there. It is not a proof that the four-row test fails there.
- The explicit free-boundary constants L, l_1, delta of row 1720 were **not** recomputed for (19/200, 193/2000]. Row 1720 states that strict margins and continuity of the finite caps give a free-boundary modulus; with margin 0.003 the slack terms of its free-boundary section (2(10^-4) z/(1-z) + 2 z^(J+1)/(1-z)) must be re-budgeted, and its depth K must cover the 30 + 80 rounds used here, not 256. So on the new interval: U is PROVED; (PS') with explicit constants and the Lemma I' consequence are ARGUED, not computed.
- The LQ5 side (row 1726, N^2-connected decay, b <= 23/250) was not moved. Its test (4) is PROVED to fail at b = 1/10 at every rank, so its remaining room is at most 0.008.
- By the lane rule this is a computation specified and run, not formally checked. Lean work: the script is 60 lines of rational arithmetic; a kernel check by `decide`-style evaluation is realistic (about 10^5 rational operations).

## 3. CT3: the margin as beta grows, where the march stops, what that proves

### 3.1 Measured margin of the present certificate (exact values from section 2)

| beta | margin 1 - q (lower bound) | status |
|---|---|---|
| 19/200 | 15257/500000 = 0.0305 | passes |
| 193/2000 | 3057/1000000 = 0.0031 | passes |
| 967/10000 | no parameters found | float-guided search only |

The margin falls by about 0.027 for a step of 0.0015, a slope of about 18 per unit of beta. Two parts: the explicit beta-slope of row 1 is 2157799/312500 = 6.9 (exact, at the CT2 parameters); the rest is the growth of the caps, which feed the split coefficient S. So the certificate dies from the a priori caps, not from the deformation count alone.

The caps themselves stop closing soon after (exact runs of caps_edge.py, 200 rounds from the trivial start |w| <= 1): at beta = 53/500 = 0.106 the force cap is 0.2842 and the A_1 cap is 0.1270; at beta = 107/1000 the iteration stays at the trivial cap A_1 <= 1 (force cap 0.662). So between 0.106 and 0.107 the bootstrap "trivial bound in, small bound out" of row 1720's first table ends. Above that, source 1 of (EN-I) is empty in its present form. (A smaller fixed point of the cap map may still exist; it cannot be reached from |w| <= 1, so it proves nothing.)

### 3.2 Three walls, in order

1. **About 0.0966: the present four-row test with moment caps.** Computed, float-guided. Movable by more classes, by caps on actual loop classes (G_K of row 1720 over a finite loop list), or by row sums of a power A^k on a finite head (this is M = polynomial in A in Theorem C). This is the "finer resolution" that does help: resolution in loop length, not in coupling. GUESSED gain: to roughly 0.10 to 0.12; not computed.
2. **beta = 1/6: every identity-tail (absolute value) certificate.** PROVED for the two families we have (row 1716 section 4.1 with check 1721; row 1720 "beta_test <= 1/6" with check 1743). Reason: a row with a singleton pivot has 12 deformation children with coefficient beta/2 each, and absolute values cannot see their cancellation. The same kind of wall is PROVED for LQ5's test at b = 1/10 (row 1726, check 1747). Passing it needs signs: a head inverse M != 1, a tail matrix N != 1 (the open lemma (TL)), and two-sided enclosures (EN). Here the grid in beta and the Lipschitz step (L-i) of Theorem CT become necessary, because signed certificates are not monotone.
3. **The end of uniqueness.** A signed march can go no further than the first coupling where Sol(beta) has two elements. Row 1720 PROVED: a kink of the planar pressure at beta_* gives two solutions at beta_*. Finite-rank simulations report a first-order bulk transition for SU(N >= 5) with the Wilson action (CITED as recorded in prior/gap-tests-lit.md: Lucini, Teper and Wenger, section 10 and Table 16; not reread here). Whether the N = infinity pressure has a kink is GUESSED, not proved (rows 1720, 1744). Its location in this convention is not recorded in the files I read; I do not state a number.

How the margin must behave near wall 3 (ARGUED). Suppose the certified set is [0, beta_c) and Sol(beta_c) contains W^+ with |W^+(p) - lim_{beta -> beta_c} W_beta(p)| >= Delta > 0. If the certificates near beta_c also bound W^+ (their tables hold at beta_c), the Lipschitz bound of Theorem CT gives Delta <= a^4 mu c_g (beta_c - beta)/(1 - theta(beta)), so

  1 - theta(beta) <= 6 mu (beta_c - beta) / (r_U Delta).

The margin goes to zero at least linearly at a first-order point, and the number of grid points of a march with steps (1 - theta)/(mu c_D) grows like log(1/(beta_c - beta)). So a march can approach a first-order point but each certificate costs more (larger head), and it cannot cross. The other possible end is softer: uniqueness may continue but the tables (EN) may stop closing; then the march stops with no theorem about beta_c.

Also possible, and to be kept apart (PROVED obstructions already in the lane): the absolute contraction of the fluctuation operator is excluded for charged sources from b = 0.754... and for the fixed-exterior single link from b = 1/4 (row 1726; negative-edge obstructions only, per check 1747). These limit one method. They are not walls for uniqueness.

### 3.3 What a completed march would prove, and what it would not

Proved by a march to beta_1 (large N, Wilson action): a unique planar master field on [0, beta_1]; C^{1,1} planar pressure, so no bulk transition below beta_1; with (PS') constants, the large-deviation statement (LD) and the bulk limit of Wilson loop means above a rank cutoff (row 1720's last section). With LQ5-type certificates in addition: N^2-connected exponential decay, uniform in volume and in rank above a cutoff.

Not proved by any march in the bare coupling:
- Nothing at fixed rank 2 or 3 from the planar equations: they are closed only at N = infinity. The fixed-rank tool is the LQ5 line (SU(2): beta_card <= 69/250, row 1726), which is a bare strong-coupling statement.
- Nothing about the continuum. The continuum limit needs beta -> infinity. The mass gap in lattice units then goes to zero, so the margin of every certificate goes to zero and the grid is infinite. At N = infinity the strong side may also be cut off from the weak side by wall 3.
So ladder CONT in the coupling can end in one honest theorem: "the large-N Wilson theory has a unique, stable, gapped planar phase for 0 <= beta <= beta_1", with beta_1 below 1/6 by absolute tests and up to the end of uniqueness by signed tests. That theorem is a base for the scale axis. It is not the crux.

## 4. CT4: the second axis, chopping the range of scales

### 4.1 Why scales and not couplings

The SU(2) continuum target fixes a physical box and sends the lattice spacing to zero. In bare terms that is beta -> infinity, an infinite range. In scale terms it is K blocking steps, K ~ log(1/(spacing)), and the effective coupling g_k at step k grows slowly (asymptotic freedom; CITED in kind from the Sussman-Alpoge account and Balaban, not reread here). Split the K steps into three groups:

| Group | Steps | Effective coupling | Tool | Number of steps |
|---|---|---|---|---|
| UV | k = 1 .. K - k_0 | g_k <= g_small | Balaban steps as in the account; ladder CARRY makes the comparison of two cutoffs K < K' a rate, summable in K | unbounded as K grows |
| Middle | the next k_0 steps | g_small <= g_k <= g_strong | **certified steps (CT4)** | k_0, fixed, independent of K |
| IR | after the middle | g >= g_strong, effective strong coupling | a strong-coupling certificate: LQ5 at fixed rank (SU(2): beta <= 69/250), or LANGEVIN (6) with Q = E at lambda > 256/3, or CONT/row 1720 at large N | one statement |

"Chop into finer pieces and prove each" is right on this axis, for the middle group: it has finitely many pieces, each of order-one size, and the number does not grow with the cutoff. The UV group cannot be done piece by piece (infinitely many pieces as K grows); it needs the uniform analytic estimate, which is CARRY (A1 in rate form).

### 4.2 What one certified scale step is (specification, ARGUED; nothing built)

Data for step k: a Banach space X of effective actions (polymer activities with a weighted norm, plus the running coupling), a ball B_k in X given by rational centre data and radii, and the renormalisation map T (block, integrate the fluctuation field, re-express).
- (S-k) inclusion: T(B_k) is inside B_{k+1}. This is the scale analogue of (EN-I): an enclosure of the whole image, not of one trajectory.
- (G-k) fluctuation gap: for every action in B_k and every background, the fluctuation law of the step has a spectral gap gamma_f > 0. This is LV5 (row 1746), the open crux named by row 1741. Large fields are here.
- (E) end: B_{k_0} lies in the domain of the IR certificate.
Then LV4 Theorem B (row 1741, PROVED conditional, unchecked) is the joining lemma: uniform fluctuation gaps plus the blocked inequality at effective strong coupling give clustering of the original law (two-scale Lemma T: gap >= (1/gamma_f + a^2 L/(gamma' gamma_f^2))^-1 per step). Over k_0 steps the gap loses a bounded factor per step, so k_0 must be fixed before K.

Where Theorem CT enters on this axis: (S-k) and (G-k) must hold for a **ball** of inputs, because the UV group delivers the effective action only up to an error. A ball is covered by a grid of centres plus a Lipschitz bound of T and of the gap in the input, exactly as in section 1.3, with the coupling replaced by the coordinates of X. So the coupling tool of CT1 is reused as the inner loop of each scale step. Corollary CT-M (monotone majorants) is not expected to hold here; signs matter at order-one coupling.

### 4.3 How CONT joins CARRY and LANGEVIN

- CARRY (CA2b, CA3) gives: at the entry of the middle group the blocked law is in a ball B_1 whose radius is summable in K. Without a rate there is no ball and no certified step can start. Current status per ladders/CARRY.md: CA2a vacuous, CA2b queued (row 1738). So the entry ball does not exist yet.
- CONT CT4 gives (S-k) for k = 1 .. k_0: finitely many exact certificates.
- LANGEVIN LV5 gives (G-k); LV4 Theorem B turns (G-k) and (E) into clustering; LV2b or LQ5 gives (E).
- The coupling march of sections 1 to 3 enlarges the IR domain in (E). Each gain in beta_1 or in the LV2b threshold (now lambda > 256/3) lowers k_0 and g_strong. This is the use of CT2/CT3 for the continuum target: it shortens the middle group. It does not remove it.

Twin test (crux card, section 3). The coupling certificates of sections 1 and 2 hold for U(N) and SU(N) alike (row 1720: on the amended planar system the two groups agree), and compact U(1) at bare strong coupling is also gapped, so they read no group. On the scale axis the group must enter in (S-k): for U(1) the effective coupling does not grow under blocking, the trajectory never reaches the IR domain, and (E) must fail. A CT4 certificate that passed verbatim for the U(1) twin would be wrong. So the first CT4 instance must show the line where the non-abelian term moves the coupling (in the lane's terms: the commutator allowance gamma of row 1726, or the last term of the SU(N) equation), and must be run on the U(1) twin to see (E) fail.

### 4.4 Honest size of CT4

GUESSED: the middle group is a few steps (k_0 of order 3 to 6 for L = 2), but each step is a certificate on an infinite-dimensional ball with large-field control. No such certificate exists in the lane for one step. Computer-assisted renormalisation proofs of this kind exist for simpler models (from memory, UNVERIFIED, no reference read or cited). The first buildable component is small: (S-k) and (G-k) for **one** step, at large N, for the one-plaquette-per-block toy in which T is explicit, with the U(1) twin run beside it.

## Ladder update

| Rung | Result of this row | Label | Next |
|---|---|---|---|
| CT1 | Specification done. Lemma CT-0, Theorem CT (interval certificate with step h < (1 - theta)/(mu c_D), c_D <= 3(x^2+x)/r_U, Lipschitz master field), Corollary CT-M (monotone certificates need no grid). (EN-I), a bound on all solutions on the interval, is named as the input that chopping cannot supply. Volume uniformity comes from locality ((PS') free boundary) and Lemma I', not from a finite-size criterion; the tail is closed for beta < 1/6 by row 1720 and is the open (TL) of row 1716 above 1/6 | PROVED as implications; general-weight 1/6 wall ARGUED | other-provider check |
| CT2 | Unique tracial solution of (P), (C) for 0 <= beta <= 193/2000, by one exact certificate (x = 33/25, r = 269/500, 577/1000, 67/100, J = 32, q <= 996943/1000000). New interval (19/200, 193/2000]. Free-boundary constants not recomputed there | PROVED by exact computation on checked lemmas; not Lean-checked; author only | check; Lean kernel run of the 60-line computation; recompute (PS') constants |
| CT3 | Margin: 0.0305 at 19/200, 0.0031 at 193/2000; a priori caps stop closing between 0.106 and 0.107. Walls: about 0.0966 (present test), 1/6 (all identity-tail tests, PROVED for two families), end of uniqueness (kink gives two solutions; kink GUESSED). Margin at a first-order point vanishes at least linearly | computed / PROVED / ARGUED as marked | split: CT3a refine classes or use A^k head row sums below 1/6; CT3b build (EN) by a positivity dual certificate; CT3c signed certificate plus (TL) past 1/6 (same rung as PS2) |
| CT4 | Specified: UV steps by CARRY, k_0 certified middle steps (S-k), (G-k), IR certificate (E); Theorem CT reused on balls of effective actions; LV4 Theorem B joins; U(1) twin must fail at (E). Nothing built | ARGUED | CT4a: one certified step in the one-plaquette-per-block toy with its U(1) twin; depends on LV5 and CA2b |

Proposed split of CT3 and CT4 as above. No rung of another ladder is closed by this row. PS8 strong side moves from 19/200 to 193/2000 if CT2 is confirmed.

Open items by name: (EN-I) beyond beta = 0.106; (TL) with N != 1; whether the N = infinity pressure has a kink; (PS') constants on (19/200, 193/2000]; the 1/6 wall for general weights; every part of CT4; Lean check of CT2.

RESULT: CT1 specified (PROVED as implications): interval certificate, step h < (1-theta)/(mu c_D); monotone certificates need no grid, and row 1720's test is monotone, so finer coupling pieces add nothing there; the missing input is a bound on ALL solutions per interval. CT2 PROVED by exact computation on checked lemmas (not Lean, unchecked): unique planar solution for 0 <= beta <= 193/2000 (was 19/200), margin 0.0031; (PS') constants not recomputed. CT3: present test ends near 0.0966, caps stop closing at 0.106-0.107, identity-tail tests have a PROVED wall at 1/6, beyond needs signed certificates plus open (TL), final stop is loss of uniqueness (kink GUESSED). Coupling chopping cannot reach the continuum. CT4 ARGUED: finitely many certified order-one scale steps between CARRY (UV) and LQ5/LANGEVIN (IR), joined by LV4 Theorem B and LV5; nothing built.
