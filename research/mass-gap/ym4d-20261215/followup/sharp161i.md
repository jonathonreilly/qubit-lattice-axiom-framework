# SX161i. A sharp cut under arbitrary Wilson conditioning

22 December 2026 UTC. OpenAI Codex. Working proof using [HW161i](wall161i.md), [AR160i](area160i.md), [MG160i](band160i.md), [MT160i](minima160i.md), [XC160i](cut160i.md) and the stated inputs there. Verification open. Use ordinary four-dimensional SU(2) Wilson cells, probability Haar and positive-face cost $\beta|1-U_p|^2/2$.

## 1. Result

Take concentric lattice cubes of integer radii $0\le r<R$ and $d=R-r$. Let $P_u$ be the marginal on the closed inner cube for any fixed tangential outer links $u$. Write $\Gamma(r,R)$ for the supremum of
$$
       \left|\log\frac{P_u(A)P_v(B)}{P_u(B)P_v(A)}\right|
$$
over all such $u,v$ and inner events $A,B$ of positive product Haar mass. For every $\epsilon>0$, uniformly in these radii for all sufficiently large $\beta$,
$$
 \boxed{\quad
 \Gamma(r,R)\le C_\epsilon R^3\beta^\epsilon
        \left(\beta^{-1/3}+\frac{\beta^{1/3}}d+\frac{\beta}{d^3}\right).
 \quad}                                                            \tag{1}
$$
Use the minimum with [AR (1)](area160i.md) for thin collars. For $d\ge\beta^{2/3}$ this saves every power less than $1/3$ over surface order. The proof estimates the change between the two products individually on the retained wall variables. Nothing requires an action bound on the altered configuration.

## 2. The two inputs under the original pins

It suffices to treat $0<\epsilon<1/20$. Write $a=\beta^{1/3}$, $S=R^3$, $J=1+\log\beta$, $\eta=\epsilon/100$. Use $\lesssim$ for fixed powers of $J$ and constants depending at most on $\epsilon$ and fixed geometric choices. For $d\le a\beta^{\epsilon/2}$, AR (1) suffices. For larger $d$ put $h=\lfloor d/4\rfloor$ and
$$
             G=\Gamma(r,r+h)+\Gamma(R-h,R).
$$
Take independent fields at $(u,A),(v,B)$, where the event also conditions the field. The density on the whole intermediate band $[r+h,R-h]$ of **each** sample against one fixed ordinary infinite stationary reference is at most $e^G$ by AR §3. Use the limit of dyadic tori there. This includes every tangential surface record used below. We will average a single cut against these laws.

Work in the middle third of the full collar with spare room to the intermediate band's ends. A gauge can be chosen in each sample such that for its link chord array $b^{\rm ch}$ there,
$$
   E\sum (b^{\rm ch})^4\ \lesssim\
        S d\,(\beta^{-2+4\eta}+d^{-4})+G\beta^{-1+\eta}.             \tag{2}
$$
Indeed use the covering in MG §§2–3 with largest dyadic scale $B_0\asymp\min(\beta^{1/2-\eta},d/10000)$. All neighborhoods used fit. There are $O(Sd/l_0^4)$ centers at each scale $l_0\le B_0$. For any fixed color modulo 32, any subset of $k$ failed patches at that scale has ordinary probability at most $\exp(-c\beta^{1-\eta} k)$. To see this, repeat MG (5) on a $64l_0$ comparison cube using [SQ160i (6)](pressure160i.md) with power margin $\eta/2$. Its exponent $1-3\eta/8$ absorbs the pressure cost $O(J)$ and the factor 16 in the root. Off its exceptional set, removal of the constant links on the free patch gives fourth power sum below one by SQ §4. Thus the subset argument of MG gives changed expected count $\le C G\beta^{-1+\eta}+C(Sd/l_0^4)e^{-c'\beta^{1-\eta}}$. Apply MG (4) and sum over scales. One may minimize the chord fourth power sum on the band to obtain measurable gauges. No large-volume union bound is taken.

Choose $l=\lfloor c_*' a\rfloor$ with sufficiently small fixed $c_*'>0$. Use the annuli and grid of XC §2 inside the middle third. Their number is comparable to $d/l$. The random offsets, then a uniform choice of one annulus, give each link probability at most $C/d$ of being a selected wall link, by the $O(1/l)$ bound there times $O(l/d)$. Count incidences with the tiles of the selected annulus, at most a fixed multiplicity. The tiles have sides between $l$ and $2l$, number at most $CS/l^3$. Write $b$ for the tangential logs in the chosen gauges. Include both samples in sums below. Then
$$
 \begin{split}
 E\sum_{\partial}|b|^4&\lesssim S v,\qquad
 E\sum_{\partial}|b|^2\lesssim S\sqrt v,\qquad
 v=\beta^{-2+4\eta}+d^{-4}+\frac{G}{S d}\beta^{-1+\eta},\\
 E\sum L&\lesssim S l v .                                          \tag{3}
 \end{split}
$$
Use comparability of chords and shortest logs, then Cauchy and HW (1). The order of choice of frames and grids matters.

For the unscaled minima $M$ of the same tiles and any prescribed small constant $\nu>0$, taking $c_*'$ small enough gives
$$
        \beta E\sum M\le C(S+lG/d),\qquad
        \beta E\sum M1_{\{M>\nu\}}\le C(lG/d+Se^{-c\beta}).          \tag{4}
$$
For a fixed grid use **all** its annuli together before picking one. For every subset of tiles the ordinary exponential moment of $c\beta\sum M$ is at most $\exp(C l^3\#\text{tiles in subset})$ by the proof of MT (5). It uses [PA160i (1)](pinned160i.md) at $\beta$ and a small fixed fraction of it, [TL114i (3)](tilt114i.md) and SQ (2), valid here by reducing $c_*'$. For the second estimate expand the product with factors $1+1_{\{M>\nu\}}(e^{c\beta M/2}-1)$. A subset of size $k$ costs at most $\exp((Cl^3-c\beta\nu/2)k)\le e^{-c'\beta k}$. In either bound pass to each sampled law by paying $G$ once in log, then use Jensen and average over annuli. This proves (4), even when there are very many tiles.

## 3. Integrate the cut

In the chosen annulus take $j$ uniformly from its middle third as a cut in maximum coordinate radius. Exchange the two closed inner pieces and all free tile wall links with both vertices below $j$. Keep free wall links with both vertices at or above $j$. The remaining free wall links straddle the vertex partition. Both radial ends are untouched by the straddlers. There are $O(S/l)$ straddlers per field since each tile side meeting the cut has a varying coordinate within one step of the cut and hence $O(l^2)$ such links. Fixed coordinates on the partition planes miss the cut, by the annulus construction in XC §2. On either new copy use the old vertex frames from the side actually supplying its retained data at each vertex. Choose a Haar cap of log radius $\beta^{-1}$ about identity in these frames on each straddler. The centers in the original variables may depend on the entire pair of old fields.

Use primes for the new values. The log arrays for each tile in these frames obey HW (3) with the same cut and assignment on every incidence. Define $D$ as the sum of its nonnegative change bounds, and write $L_*,q_*$ for sums of $L,q$ over both ordinary samples and all selected tiles. Then uniformly over the caps,
$$
   q_*'\le q_*+D,\qquad L_*'\le L_*+C J^3 l S\beta^{-4},
       \qquad E\beta D\lesssim S(\beta/l)(\sqrt v+\beta^{-2}).      \tag{5}
$$
The last estimate uses (3) and averages over $j$ **after** observing the old logs. For the exceptional term in HW (2), a tile with either new $q>c$ has old pair sum $>c/2$ or change bound $>c/2$. In the latter case, if the old sum is $\le c/2$ it is bounded by that change bound. By the small-$M+L$ estimate in HW §2, an old pair sum above $c/2$ requires one old $M$ or $L$ above a fixed $\nu>0$. The pair's $M$ sum in that case is at most a constant times the sum of its $L$'s and its $M1_{\{M>\nu\}}$'s, reducing $\nu$ if necessary. The first line of HW (2) thus bounds the total old and new exceptional terms by
$$
          C D + C J^C\left(L_*+\sum M1_{\{M>\nu\}}\right).
$$
This fixes the threshold used in (4) before choosing $c_*'$.

For clarity let $x=G/S$, $z=l x/d$, $y=\beta l v$, $w=(\beta/l)(\sqrt v+\beta^{-2})$. HW (2), (3)–(5) and Cauchy now give an upper bound $W$ on the logarithm of the product of ordinary pinned tile integrals divided by the exchanged product, independent of the cap points, with
$$
                 E W /S\lesssim l^{-1}+z+y+w+\sqrt y .               \tag{6}
$$
Indeed the Gaussian factors cancel, the quadratic change costs $w$, and the $l^2$ errors sum to $O(S/l)$. Use the deterministic bounds in (5) on $L_*',q_*'$ before the mixed term. After taking expectations the scaled $q$ sums divided by $S$ cost $\lesssim1+z+y+w$ and the scaled $L$ sums $\lesssim y$ since $v\ge\beta^{-2}$. Their mixed error is bounded by the square root of the product, giving (6).

Apply the measure argument of XC §4. In the unnormalized pair integral first keep all variables except the tile interiors and the free straddlers. The exchanged variables retained are a **fixed permutation** at a given geometry, preserving product Haar and all weights off the annulus including complementary pure face fractions and the exchanged event restrictions. For every old assignment the integral of the new tile product in the straddlers is at least the old product times $\exp(-W-CJS/l)$ by cap mass. Its left side is independent of old straddlers and old interiors. Average the right first in the conditional old interiors and then in probability Haar on the old straddlers. Integrating the retained variables and dividing by the old total gives a lower on the exchanged ratio by the ordinary conditioned expectation of that exponential. Now average geometry and use Jensen. No frame chosen from the old fields has been used as a change of integration variables. Swapping event names gives the other sign.

## 4. Close the width induction

Put $b_0=a^{-1}+a/d+\beta/d^3$. The terms of (6), including the cap cost, give
$$
 \Gamma(r,R)/S
 \ \lesssim\ \beta^{4\eta}\left(b_0+(a/d)x+\sqrt{(a/d)x}\right).    \tag{7}
$$
For example $y\lesssim\beta^{4\eta}(a^{-2}+\beta a/d^4+z)$ and $w\lesssim\beta^{2\eta}(a^{-1}+\beta/(a d^2)+\sqrt{a x/d})$. Use $d\ge a$, $l\asymp a$ and $\sqrt{\beta a}/d^2=a^2/d^2\le a/d$. To bound the mixed term with its full log coefficient use $2uv\le \delta u^2+v^2/\delta$ with $u=\sqrt x$ and any fixed $\delta>0$. Since $a/d<\beta^{-\epsilon/2}$ and $8\eta<\epsilon$, for all sufficiently large $\beta$ this yields
$$
                \Gamma(r,R)/S\le C_{\epsilon,\delta}\beta^\epsilon b_0+
                                                   2\delta x .
$$
Both smaller collars have width $h\ge d/5$ and outer radius at most $R$. Their $b_0$'s cost at most $125 b_0$ each. Choose $500\delta<1/2$ and induct on $d$ from §2's bound for short widths. This proves (1).

## 5. Which probabilities are excluded

In the [MA57](match57.md) volume-first laws at fixed record aspect, enclose the first record and leave clearance a fixed fraction of $m$ before the reflected partner. Use the full event for $B$ in (1), average in the second pin and use the finite conditional law. A row of the artificial transition at gap $m$ is dominated almost everywhere by $e^U$ times its stationary marginal, where
$$
            U=C_{A,\epsilon}\beta^\epsilon
                   (m^3\beta^{-1/3}+m^2\beta^{1/3}+\beta).
$$
One may first obtain the domination on a countable generating algebra. Stationarity gives it at every later artificial step as well. Thus every event of probability $p>0$ has conditional return at most $\min(1,p e^U)$ at every positive integer lag. The same upper holds for the uncentered diagonal pairing of a raw unit supported there by the first-norm bound. At a growing last crossing at the levels of [LS160i §5](signal160i.md), $m>\beta^{1/2-\delta}$ eventually for every $\delta>0$, so one may take $U=C_{A,\epsilon}m^3\beta^{-1/6+\epsilon}$ by decreasing the internal margins. At $\beta=O(\log m)$ the exponent is $-1/3+\epsilon$ instead. The redraw example with $p=e^{-m}$ in [160i §1](sources160i.md) still passes this allowance. Neither the strict test at all rare probabilities nor any positive physical edge follows.
