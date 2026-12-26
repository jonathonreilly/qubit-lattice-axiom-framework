# T17. Line-by-line check of work/attack2/h2/port1796.txt

23 December, by the author of review.md. The text was written by the attacker of item 1.2 (same model family as me, so this is not the check by another provider that the house rules ask for).

Statement. November construction, SU(2), selected vacuum. y(t) = t^5 sqrt(c(2t)) is the curl reading of plan 2569.
If the physical gap is zero, then the weighted geometric mean Z(v) is at most a universal A for every v > 0, and y(t) >= c (1+log(1+log t))^(-5) for all t >= t_*.

## Inputs, read at the cited lines

| Input | Where | What it says | Check on file |
|---|---|---|---|
| I1 | plan-2569-P-astra63.md 190-237, 267-279 | V a time smear of a stress component; S = int g V_s^2; Q = 1 + lambda S has a two-sided inverse R on D, 0 <= R <= 1, local; int g |V_s R x|^2 <= 1/lambda; 1-R <= lambda S | plan-2569-P-carbon-check.md 146-152, HOLD |
| I2 | same file 240-257 | averages over growing balls: derivative at most C sqrt(E) r L^(-3/2), limit = vacuum value | same check, 153-156, HOLD |
| I3 | next-plan-2569-astra63.md 314-321 (11); next-plan-2524-astra63.md 320-338 | quadratic moment of W_ij rotates W_ik into W_jk, between arbitrary stress words | next-plan-2569-astra63-check.md 57, HOLD; next-plan-2524-astra63-check.md 114-146, HOLD |
| I4 | plan-2569-P-astra63.md 306 (6.3), 167 (4.2); next-plan-2569-astra63.md 64 (1) | y <= l <= weighted sup of earlier y; y(t) <= C t; l(t) < kappa at one t gives a gap | row 2578 HOLD, row 2571 HOLD |

## The two places where the inputs are used in a slightly larger form

1. I1 for V V^* with V not symmetric. In lines 222-232 the operator V occurs only through |V_s x|. The k-fold commutator of H with S is i^k int g^(k) V_s V_s^* ds, and its matrix element between B_0^m x and B_0^(m-k) x is
   int g^(k) < V_s^* B_0^m x, V_s^* B_0^(m-k) x > ds. So the same integration by parts with V^* in place of V gives (5.4). From Q R = 1: |R x|^2 + lambda int g |V_s^* R x|^2 = <R x, x> <= |x|^2.
   And lambda S - (1-R) = (Q-1) R (Q-1) >= 0. Correct.
2. I2 for A' = 1 - (1 + lambda S')^(-1) with S' an average of B(t,x)^2. B is a bounded local contraction that maps D to D, translations act continuously on D, so S' maps D to D and commutes with spacelike separated stress smears on D
   and with its own spacelike translates as a bounded operator. (1 + lambda S')^(-1) is a norm limit of polynomials of S' (Weierstrass), so it has weak commutation with stress words and commutation with its own translates. That is what lines 249-257 use.
   A' has to be smoothed once more over radius r to have derivatives C/r. All translates by at most r still have probability >= 15/16 in the tested states, and the vacuum value does not change. Correct.

## Steps

- Step 0. f_v maps the upper half plane into itself, f_v(i) = A_v + iY for every s_v, the six null vectors add up to (tau + i y, X). Subharmonicity plus Jensen over the independent s_v. Correct.
- Step 1. |<R'u, U eta>| = |<B(t,x) R'u, U x>| <= |B(t,x) R'u|. lambda = exp[C (y/r)(1+Ey+K)] beats |phi| >= p e^(-yE). With y/r = C_6 (1+Er+sqrt K) the average costs at most C/sqrt(C_6). Vacuum value of A' at most lambda |B Omega|^2 <= lambda a.
  Hence log(1/a) <= C(K_0) K^(3/2). Correct.
- Step 2. q_j bumps of width 2C_h/(2^j v): total width at most C B(v)/v; transform at least 1/2 for |E| <= v/(2 D_0); on shell j >= 1 a shift by e <= v keeps |E - e| >= 2^(j-1) v. |P_v Y Omega| = w(v) because P_v commutes with rotations. Correct.
- Step 3. Times are at most (D_0+1)/v on both sides, the cutoff radius is 128 (D_0+1)/v, h has integral one. eps = +1 or -1 is real, which [Q,F F^*] = 0 needs. Correct.
- Step 4. (a) to (e) with lambda depending on B_0 only, then mu, then the smallness of v^(-5) w(v): the two bounds c_1/2 and c_1/4 contradict each other. Correct.
- Step 5. Identities checked by summation: sum 2^(-j) 5 (j+1) log 2 = 20 log 2. One Z(u) > A gives w(v) <= C v^(5+2/log 2) for v -> 0, so y(t) -> 0 like t^(-2.88), and I4 gives a gap. Correct.
- Step 6. Correct. Remark: with J = 2 log_2(1+log t) in place of log_2(1+log t) the tail sum goes to zero, so the constant c is universal and only t_* depends on the phase.

## What it does and does not give

- It replaces row 2578 (8.2), exp(-C sqrt(log t)), by (log log t)^(-5), and removes the need for estimate P of plan 2569: the amplified rows are not needed.
- The test case "very thin soft weight, density exp(-1/s)" of next-plan-2569-astra63-check.md 77 cannot occur in a local theory with this stress tensor, because Z(v) would be unbounded.
- It does not show that liminf y = 0 (estimate E as stated) gives a gap. The dip has to go below (log log t)^(-5).
- It says nothing about how to find a low value. Free photons have y constant.

Result: no error found. Status: hand proof, read by two agents of one model family. A check by another provider is still owed.
