## Repo search

Row 2177, Codex cross-provider research check of Claude Fable 5.2 on `7e22b5e46`. The first search found no row-specific prior note. This check grants no scientific status. The common repository prefix for `library/` and `ym4d-*/` below is `.claude/science/physics-loops/ym4d-hard-route-20261030/`. TeX source paths are relative to the Sussman–Alpoge source repository at the supplied revision `31a47c543775`.

On `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, and `pr/10141`, a bounded `git grep` of Markdown and TeX returned no hit for `walk85|Falsifier85|rateNeeded|1629/2000|2040/9889|corner.growth.{0,35}binary cycle|walk.KP block|625.{0,8}15600`. A second search used two-colour walk, zero-mark walk/block, minimal binary cycles, six-step visit/discount and the Bessel quotient. Its relevant hits supply the one-link identity. On main, `docs/INDUSTRIAL_SDP_BOOTSTRAP_INFRASTRUCTURE_NOTE_2026-05-03.md`, line 36, identifies the mean of the Haar coordinate under the Wilson tilt as $I_2/I_1$. On `pr/10114`, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_CONSTRUCTION_ASTRA.md`, eq. (12), gives $Z=2I_1/z$ and $Z'/Z=I_2/I_1$. The existence notes on that branch give the same normalized moment. The capped second search is a locator only.

In this lane, `library/gap-inner-astra62.md` supplies the visit, charge and block inequalities. `library/gap-walk45-repair-fable.md` §§1–3 and `library/gap-walk45-check-astra62.md` §§3–5 supply the per-arc series, short counts and Bessel comparison. `library/gap-walk45-lean-astra62.md` gives the certified folded tables and their use. `library/gap-sheet-astra62.md`, “Independent price for minimal binary cycles”, proves $G(1/5)<529/10^6$. Row 2176 is the obstruction under examination. The November 8 repo digest concerns other obligations. The open registry has no matching walk or cycle assignment.

Two earlier KP tests located by row 2173 use different counts. Main's `docs/GAUGE_WILSON_SPATIAL_LOOP_AREA_SUPPRESSION_BOUNDED_THEOREM_NOTE_2026-09-07.md`, lines 63–75, uses $ce\varepsilon\le1/4$ to bound the incompatible sum by $|\gamma_0|/3$. On `pr/10133`, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_CW_CROSSOVER_ATTACK.md`, lines 209–229, gives the normalized spin coefficient $I_{2j+1}/I_1$ and labels its numerical KP thresholds conditional on an unproved counting prescription.

The outline index (chunks 01–02 and the rooted-tree obligations) leads to Sussman and Alpoge with Claude and Codex, `YM4_sketch_500.tex` 1271–1290, 1357–1373 and 2206–2239. Their rooted theorem assumes the incompatible-activity inequality at each polymer. Their GL3–GL4 supply the positive series, the adjacent-order upper bound and the recurrence used below. CA-I, `theorem_0_complete_account_raw_I.tex` 22645–22663, assumes the single-polymer bound for logarithmic tree decay. CA-III, `theorem_0_complete_account_raw_III.tex` 4523–4533 and 16400–16407, applies KP to a strip-collar resummation. The index search for the six-step kernel, half-depth, zero-mark blocks, minimal binary cycles and named numerical tests returned no matching entry.

## 1. Bessel ratio — HOLDS

Let $z=|\beta|>0$, $q_j=I_{j+1}(z)/I_j(z)$ and $r=q_1$. In the positive series for $I_j$ the ratio of the $n$th summands for orders $j+1$ and $j$ is $z/[2(n+j+1)]$. Thus $0<q_2\le z/6$. The order-two recurrence $I_1-I_3=4I_2/z$ gives $r=z/(4+zq_2)\ge R(z):=6z/(24+z^2)$. This includes $0<z\le1$. For the SU(2) Haar coordinate $u=\operatorname{tr}(V)/2$, differentiating $r=(\log Z)'$ gives $r'=\mathbb E_z[u^2]-\mathbb E_z[u]^2>0$. The tilt has positive density and $u$ is nonconstant. This proves strict monotonicity for all $z>0$, including where an endpoint comparison uses only the value of $R$ at a smaller coupling.

## 2. The pole — HOLDS for the stated six-step tail

The test is for the bare Wilson SU(2) gas on even rectangular four-tori with every period at least 26, arbitrary plaquette signs, and the one-colour forests of row 2159, their translates and maximal-tree extensions. Its two-colour prices are uniform over the required roots.

Row 2165 majorizes $r^Fy^{K-F}$ by $r^Kt_0^{K-N_s}$, with $y=z/4$ and $N_s\le F\le K$. Its choice requires $t_0\ge y/r=1+zq_2/4>1$. The merge at $(1,1)$ gives $\rho=2t_0/3\ge2/3$. Hence $\alpha=1-3(1-\rho)/625\ge624/625$ and $\kappa=2+(7/10)(1+\rho)\ge19/6$.

There is also a necessity check within its pointwise visit comparison. Give every face of a unit cube the same label $k\ge1$. Its six selected nodes each have $k$ visits. Cancel $Q=\prod_v 2^{s_v}/(s_v+1)!$ on both sides of row 2165's per-profile inequality and take the sixth root. This requires $y^k A_{k+1}/A_1\le r^k t_0^{k-1}$. The positive Bessel series gives $A_{k+1}\ge1$, while $A_1$ is fixed at this coupling. Taking $k$th roots and letting $k$ increase forces $t_0\ge y/r$ even with the exact $A_{k+1}$. This tests the estimate before summing profiles.

Fix any finite exterior half-depth $d$ for which the short counts are valid on the tori in question. Identical pairs of exterior paths contribute to the squared collision norm, even with marks: each of the $5^d$ paths from one arc pairs with itself. In particular the ordinary tail in $S$ has strictly positive coefficient. With the stated six-step middle bound, the contribution after extracting that coefficient and $x^{2d}$ is

$$
\sum_{j\ge0} (25x^2)^j\alpha^{\lfloor j/3\rfloor}
  =(1+w+w^2)\sum_{m\ge0}(\alpha w^3)^m,\qquad w=25x^2 .
$$

The weights require $\alpha w^3<1$, hence $x^6<1/15600$. At equality the terms with $j=3m$ already fail to tend to zero. Exact counts to any finite length, including a longer finite prefix within the remainder, delete only finitely many terms. The denominator restriction survives. Powers of a short cyclic word also give unbounded lengths on a fixed torus. Passing to an infinite table, proving another middle-kernel bound, or estimating a joint marked block sum changes the tail argument. The obstruction has no implication for those alternatives solely from the algebraic block formula $P=Z+UH/(1-2U)$.

## 3. Forced prices, F-a and F-b — HOLDS

The selected graph is simple and bipartite. A repeated vertex in a cyclically nonbacktracking word of length four or six would split it into two nontrivial closed pieces, each even and of length at least four (length two would immediately reverse). Thus each word here is simple and primitive, visits each of its nodes once and has visit product one. At a selected vertex the oriented counts are 4 and 168. Times two for the rooting convention these give $8x^4+336x^6$ in $S$. Of the six-words, 24 rootings are the twelve zero-mark cubes and contribute $48x^6$ to $Z$. One planar four-cycle has a prescribed nonzero boundary mark, occurs with weight $4x^4$, and forces this much in the uniform prescribed-mark price $H$. These are the cover counts of `library/gap-forest-astra62.md`, “Pricing a prescribed nonzero mark” and “Ordinary returns and the two rooted prices”, and rows 2172–2174 as cited above. A valid upper estimate owes these same contributions when its tail starts before length six.

Write $u(t)=8t^4+288t^6$, $h(t)=4t^4$, $p(t)=48t^6+u(t)h(t)/(1-2u(t))$. Since $U=S-48x^6$, we have $U\ge u(x)$, $H\ge h(x)$, $Z\ge48x^6$. If $2U<1$, monotonicity in each argument gives $P\ge p(x)$. Also $p$ increases up to its first pole by positivity of its geometric series. One qualification to row 2176 §1 is needed: row 2165, “The full rooted price and its endpoint”, actually takes $c=P$ and uses a separate planted saving. Rows 2172/2174 use a strict margin. **The universal premise used here is $c\ge P$.**

**F-a.** At $z=17/20$, $R=2040/9889$ and

$$
 15600R^6=\frac{1124360559393177600000000}{935221024081397021492161}>1.
$$

Hence $x<R\le r(17/20)$, whereas the charge requires $x\ge r(17/20)e^{\kappa c}$. For the coarse test $15600R(z)^6>1$, the adjacent grid values are between $998034/10^6$ and $998035/10^6$ at $329/400$, and between $1001479/10^6$ and $1001480/10^6$ at $823/1000$. The signs are also in `ym4d-walk85/Falsifier85.lean`.

**FAILS if “it does not at $329/400$” refers to the pole itself.** At $z=329/400$, $q_4\le z/10$ gives $q_3=z/(8+zq_4)>1/10$. Hence $q_2<z/(6+z/10)$ and

$$
 r>\frac{z}{4+z^2/(6+z/10)}=\frac{8004241}{40008810}
   >\frac{100027}{500000}=:\bar x .
$$

The last cross-product difference is $159262130$. Since $15600\bar x^6\ge1$, this also obstructs every larger coupling by monotonicity of $r$. Row 2176's previous-grid comparison is true only of its chosen lower estimate $R$.

**F-b.** At $z_1=1629/2000$ put $s=R(z_1)=6516000/32884547$. Then $s<1/5$ and $2u(1/5)=976/15625<1$. The independent exact fraction evaluation gives

$$
 \frac{200093149}{10^9}<s\bigl(1+19p(s)/6\bigr)<\frac{200093150}{10^9}.
$$

The strict comparison to $\bar x$ also has a short hand check. From $s>19814/10^5>198/1000$ one gets $s^4>153/10^5$ and $s^6>6/10^5$. Thus $u(s)>2952/10^5$, $h(s)>612/10^5$, and $p(s)>288/10^5+u(s)h(s)>306/10^5$. Consequently $s(1+19p(s)/6)>(19814/10^5)(1+969/10^5)>\bar x$.

For a feasible instance at $z\ge z_1$, one would have $x\ge r(z)\ge s$ and $2u(x)\le2U<1$. Therefore

$$
 x\ \ge\ r(z)e^{\kappa c}\ \ge\ s(1+\kappa c)
 \ \ge\ s(1+19p(s)/6)\ >\ \bar x\ >\ x .
$$

This also covers the equality choice $c=P$. At the preceding $407/500$, the same rational test lies strictly between $199969905/10^9$ and $199969906/10^9$, below $\bar x$. As $R$ increases up to $z_1$ and $p$ increases on this interval of arguments, $1629/2000$ is the first passing positive $1/2000$ grid point for this F-b test. This comparison leaves feasibility at $407/500$ undecided.

## 4. `rateNeeded` — HOLDS with the charge hypotheses

For $z=17/20$ take $R=2040/9889$. Any scheme imposing $x\ge r e^{\kappa c}$, $c\ge48x^6$ and $\kappa\ge19/6$ needs $x\ge R$ and hence

$$
 x\ge R(1+152R^6)=
 \frac{1930199717475834315524008440}{9248400707140935145535980129}
 >\frac{2087}{10000}.
$$

A nonnegative tail $\sum_n a_n x^n$ required to converge at this same $x$, with $n$ counting strands, has $\limsup a_n^{1/n}\le1/x<10000/2087<4.7916$. This allows convergence at its own radius. The strict rate comparison comes from the strict rational bound on $x$. For a uniform majorant the statement concerns its coefficients. It gives neither a rate obstruction for different charge rules nor a lower bound on the growth of the visit-weighted walks. The finite-memory extrapolation (M1) remains a guide.

## 5. M2 — HOLDS for the printed price at 17/20

Row 2169's theorem at $w=1/5$ is an **upper** bound on $G$. To test the *value of that upper estimate* at another $w$, use the construction. Put $z_c=6/25$, $C=z_c(43/50)^2(12/19)=33282/296875$. The lifted cycles of area at least 34 have total $z_c$-weight at most $C$. For $0\le w\le z_c$, replacing each $(w/z_c)^F$ by $(w/z_c)^{34}$ proves the reweighted tail estimate. Its root-face factor is already in $C$. The positive winding term is separate and can be dropped when **lower-bounding the price one would have to pay**. Dropping it does not give an upper estimate for all actual cycles.

Specifically row 2176 sets $B_A(w)=12[\sum_{F<A}N_Fw^F+C(w/z_c)^A]$ and $12G_b(w)=\min_{A=12,14,\ldots,34}B_A(w)$. The $N_F$ are the stated upper coefficients in `ym4d-sheet/SheetChecks.lean`, definition `bounds`. The factor 12 is six incident root faces divided by two incidences, times the fundamental dimension factor four. The test even grants earlier cuts, whether or not the two nonterminal updates have been justified for each such cut. The literal row-2169 split is $A=34$. Taking the minimum can only help the proposed test. All coefficients are nonnegative, so this minimum is nondecreasing in $w$.

At $R=2040/9889$, $q=R/z_c=8500/9889$. The minimum is at 34 and the exact-fraction evaluation encloses it by

$$
 12772130/10^9 < 12G_b(R) < 12772131/10^9 .
$$

Here is a downward arithmetic check for the quoted $1277/100000$. For $A\le32$, the cube and tail alone give $B_A(R)\ge48(41/200)^6+(4/3)(6/7)^{32}>129/10^4$, using $R>41/200$, $q>6/7$ and $12C>4/3$. For $A=34$ write $h=25R^2=104040000/97792321>26597/25000$. In units of $10^{-9}$, lower integer coefficients of $B_{34}$ in powers $h^3,\ldots,h^{17}$ are

```text
3072000, 0, 73728, 12582, 8074, 6163, 8701, 10203, 11028,
11223, 12535, 21789, 70393, 282834, 2733094
```

For $3\le j\le16$ these round $12\cdot10^9 N_{2j}/25^j$ down, and the last rounds $12\cdot10^9 C(25/36)^{17}$ down. Using zero coefficients below degree three, multiply downwards by $26597/25000$, discard the fractional part and add the next coefficient each time. The successive lower integers at degrees $17,13,9,5,3,2,1,0$ are $2733094,3957227,5115007,6656318,10605890,11283394,12004177,12771003$. Positivity makes the last a lower bound, already larger than $12770000$. This comparison concerns only the formula built from the stated coefficients. The single inequality $G(1/5)<529/10^6$ by itself cannot imply it.

**Why all charges fail.** A price above $0.01277$ at zero charge alone would leave open a crossing at positive charge. There is a shorter proof than the grid. Put $b=17/10$ and use the optimistic argument $w=R(1+bc)\le r(17/20)e^{bc}$, with $c\ge0$. In the range $w\le z_c$, every cut pays at least

$$
 12C q^{34}(1+bc)^{34}>\frac7{1000}(1+bc)^{34}.
$$

Indeed $(6/7)^8>291/1000$, so $(4/3)(291/1000)^4(36/49)>7/1000$. For $u>0$, the minimum of $(1+u)^{34}/u$ is $34(34/33)^{33}$, by differentiation at $u=1/33$. The first three binomial terms give $(34/33)^{33}\ge2+16/33$. As $(7/1000)(17/10)34(2+16/33)>1$, the tail alone exceeds $c$. At $c=0$ it is positive. For $w>z_c$, row 2169's size reweighting ceases to give this tail bound. Even a formal continuation of the tested expressions cannot pass: $A\ge12$ and $w/z_c>1$ give $B_A(w)\ge12C q^{12}(1+bc)^{12}>(1+12bc)/10>c$, since $q>5/6$, $(5/6)^{12}>1/10$, $12C>1$.

Thus “K3 on the constant” is fair for **this short table, this unmodified tail allowance and cuts through 34**. It cannot exclude deeper tables, a smaller remainder after accounting for short completions, or another use of the corner count. A lower bound on $G$ at positive $w$ does not follow by evaluating an upper bound. The lifted estimate supplies convergence at $6/25$ for that class, which allows growth at most $25/6$ per face.

## 6. K1 — HOLDS that there is none

The forced terms are positive summands of walk prices. M2 bounds below the cost of a chosen estimate. Neither calculation bounds below an actual Wilson activity at a value violating KP. The two-colour block decomposition with different summation estimates, a joint count of marked blocks, and full rooted KP at $17/20$ all remain open under this check.

**Verification.** `ym4d-walk85-check/check.py` evaluates F-a, F-b and the rate by exact fractions. It takes row 2169's numerical coefficients as fixed inputs, evaluates the cycle prices by adjacent-cut differences and verifies all 193 grid cells up to the first $w\ge z_c$. The all-charge proof above needs no grid. Row 2176's stored `ym4d-walk85/Falsifier85.lean.out` records seven ordinary `decide` proofs of closed natural-number comparisons, with empty axiom lists, no native evaluator. The trusted base for that arithmetic is the Lean 4.36.0 kernel and its reduction of core naturals. This covers the original F-a/F-b and rate arithmetic only. Fresh kernel replay was unavailable on this machine. The new `ym4d-walk85-check/Prices.lean` specifies the cut ordering, the finer billionth enclosure and the extra pole cross-product. Its new machine receipt is **GAP**. The written comparisons above establish the steering inequalities. None of the floating-point guides was used.

VERDICT: K3 for the rows 2165/2172/2174 two-colour price $P=Z+UH/(1-2U)$ with the stated charge and positive six-step $D x^{2d}T$ remainder, for every $|\beta|\ge1629/2000$, including $17/20$. The pole alone already suffices at $329/400$ and above. At $17/20$, K3 also holds for the specified row-2169 minimal-binary-cycle price with its current constants and cuts through area 34. No K1 and no new strong endpoint.
