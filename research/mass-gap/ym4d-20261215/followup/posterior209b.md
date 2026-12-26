# PO209b. One exceptional position suffices on each active tensor component

26 December 2026 UTC. Working extension of [WA208 (6)](wall208.md) at c6bfcd19, using the different arbitrary-pin input [UP161i (1)](uniform161i.md) and [GT176i (1)](gauss176i.md). Use its indicated reference of [SR161i §1](return161i.md), taken as an ordinary periodic weak limit for the rectangle and plaquette bounds. We obtain a larger growing spacing and the **posterior** version on the same unaugmented walls. This input chain requires separate verification. [SD209b](schedules209b.md) does not depend on UP161i.

## 1. Claim

Use ordinary isotropic pure Wilson SU(2) in dimension four, probability Haar and plaquette cost $\beta(1-\operatorname{Tr}U_p/2)$. Use the stationary finite-side infinite-time law with both spatial halves and actual Perron divisor, or the even circle conditional on both actual displays $Z$ of [PC207](poisson207.md) in [WP208b §§1–2](propagation208b.md). Work at any fixed clocks in the latter case. All estimates are in the corresponding probability law, conditional on $Z$ on the circle, almost surely. Include the whole likelihood, also for the absence of new marks. There are no exceptional private observations. Include the starting frames at observed crossings on the wall vertices in the wall $W$.

Fix $0<\gamma<1/12$. For large $\beta$ put
$$
 N=\lceil\beta^{1/3}\rceil,\quad L=\lfloor\beta^\gamma/10\rfloor,\quad
 4\le R\le\beta^{1/4}\ \text{dyadic},\qquad
 J=1+R^2/L^3 .
$$
Take $R\mid s$ and spatial side $s\ge 16N$. Use the cells of [AG208b](gauge208b.md) of side $R$, on any translate. Write $D=E[\cdot\mid W]$ in the chosen law. For any interval of time layers $I$, let $\mathcal O$ be all layers at distance at least $d$ from $I$, using cyclic distance on the circle. For every second-integrable $F$ on $I$,
$$
 \|E[F\mid W,\mathcal O]-DF\|_2\ \le\
          C(e^{-c d e^{-C R^3 J}}+e^{-c d J/(\beta N)})\|F\|_2,
 \qquad d\ge C\beta^2 N R^3.                                      \tag{1}
$$
The empty exterior is trivial. In particular the dual test may use **all** walls, including those in the separating strips. The first test can be chosen separately at each $Z$, without access to distant walls. This is an averaged operator assertion in that posterior, not a pointwise assertion at every $W$.

For $\beta\asymp\log m$, every fixed $0<\zeta<1/4$ permits dyadic $R\le\beta^{1/4-\zeta}$ by taking $\gamma$ sufficiently close to $1/12$. Indeed $R^3 J=R^3+R^5/L^3=o(\beta)$. Thus any fixed power $\ell=\lceil m^\alpha\rceil$, $0<\alpha<1$, suffices in the propagation proof of WP208b (1) and (3), using $K$ averaged over these **wall-only** projections. Conditional expectation given $W,\mathcal O$ is supported within $d+O(1)$ of $I$ by the finite filling rule with $Z$ fixed. Together with (1) this gives both inputs of WP208b §4 with error $Ce^{-cd/\ell}$, by contraction at smaller distances. This extends the signed two-forecast comparison at fixed spread on $B\sim C_*m\log S$, $s=mS$, $S\to\infty$ first at fixed sufficiently large $m$. It gives no exponential upper on the retained pairing. The polynomial-running control of WP208b (3) does not meet this width budget in general.

## 2. Orthogonal comparison with one price per nonempty support

Enlarge $I$ by a bounded number of layers if needed so that its two boundary cuts do not meet the factors of either observation. This is possible at large $d$ since only two crossings have factors on adjacent layers. Keep the original exterior. Conditional on $W$, private tubes are independent by the Wilson factorization with the crossing frames fixed on wall vertices and by SV208b §4 on the infinite cylinder. In tube $i$ write $p_i$ for the marginal on the enlarged interval and $\pi_i$ for the filling given also its neighboring data $Z_i'$. Internal actions and likelihoods are common to all choices of those neighbors. Only $O(R^3)$ ordinary plaquettes at the two cuts can differ. Hence
$$
                    \pi_i\ge \delta p_i,\qquad \delta=e^{-C\beta R^3}.
$$
For any product law $\sigma$ on the interval let $Q_S^\sigma$ center in cells in $S$ and average all others, as in SE209b §3. At fixed $W$ and any set $B_0$ of cells,
$$
 \delta\sum_{\varnothing\ne S\subseteq B_0}\|Q_S^p F\|_p^2
 \le E\left[\sum_{\varnothing\ne T\subseteq B_0}
                         \|Q_T^\pi F\|_\pi^2\ \middle|\ W\right].      \tag{2}
$$
Here $S$ and $T$ need not be equal. Proving just a separate diagonal estimate would generally charge $\delta^{-|S|}$.

Indeed let $A_i$ be the operator on $L^2(p_i)$ obtained by drawing neighbors given the interval then the interval from $\pi_i$. It is a positive self-adjoint contraction since its form is the mean square of the conditional prediction. It fixes constants, and on the centered space $I-A_i\ge\delta I$ by averaging the conditional variance and using the density floor. The right side of (2) is the form of
$$
 \left(\bigotimes_{i\notin B_0} A_i\right)\otimes
                    \left(I-\bigotimes_{i\in B_0} A_i\right).
$$
For the first term average only coordinates outside $B_0$ under the conditional fillings, then take the squared norm and integrate the neighbors. For the subtracted term average every coordinate. Independence across tubes gives the displayed tensor. It preserves each $p$-component, is nonnegative on all, and on any indicated nonempty support is at least $\delta I$ because just one centered factor costs at most $1-\delta$. This proves (2).

Suppose $B_0$ is chosen by the walls, and for each cell its chance of being selected given the **raw enlarged interval plus its adjacent layers** $\mathcal N$ is at most $p_*$. The random local squared norms in (2) are $\mathcal N$-measurable. For each nonempty $T$ on the right retain just one prescribed $i(T)\in T$. After integration, (2) and orthogonality give
$$
 E\sum_{\varnothing\ne S\subseteq B_0}\|Q_S^p F\|_p^2
                        \le\delta^{-1}p_*\|F\|_2^2.                 \tag{3}
$$
No joint estimate for multiple failures is required. A small unconditional failure probability alone would not justify this operation.

## 3. Rectangles within an arbitrary boundary

On each separating side leave an unobserved strip of $w\asymp d$ steps with at least $3N$ spare layers at either end, avoiding the two observed crossings by that distance. Use one of the longest clean subintervals on each side. Consider a spatial rectangle of longer side $a\le R$ at a strip row. Under arbitrary exterior pins on a radius-$2N$ four-cube about the cell center at this row,
$$
 E\exp\left({c\beta |1-U(P)|^2\over a(1+a/L)^3}\right)\le C .       \tag{4}
$$
For a rectangle of longer side at most $L$ use UP161i (1) on the small cube containing it, with pins on a centered radius-$N$ enlargement. To be precise when the rectangle is off center, use a **separately centered** enlargement of radius $N$ about a vertex of that rectangle and condition outside that enlargement. For the common conditional assertion in (4) use outer radius $2N$ about the cell center, which contains every such enlargement. All applications below have this $2N$ clearance. Cauchy pairs the second-norm density bound with GT176i (1) for the ordinary reference. The same argument for a time plaquette uses [TM138 (1)](tails138.md). These are local Gibbs comparisons on embedded cubes, so the exterior may include both observations. No inequality for the ordinary periodic law is applied directly under the posterior.

For larger rectangles partition into $O((1+a/L)^2)$ rectangles with both sides at most $L$. Their chords add as an upper bound by peeling strips using the bi-invariant distance. Squaring by Cauchy and applying convexity to the average of the resulting normalized squares costs $C (1+a/L)^4 L\le C'a(1+a/L)^3$ since $a>L$. This proves (4) with the common exterior just specified.

Let $H_i$ be the one-copy integrated row gauge cost of AG208b and add the adjacent time plaquette costs in that cell to get $Y_{it}$. Under these same exterior conditions,
$$
       0\le Y_{it}\le C\beta R^3,\qquad
                        E Y_{it}\le C R^3 J .                        \tag{5}
$$
Here are the powers in this estimate. Since $R\le\beta^{1/4}$ the dyadic rounding construction of AG208b uses its corner case. In §3 there the sum of coefficients of $\sqrt{\beta/a}\,|1-U(P)|$ at scale $h$ in the endpoint comparison is $\le C h^{-1/2}$, with $a\le C h$. Apply the triangle inequality in second norm and (4) **before squaring**. The sum over dyadic scales is bounded by
$$
 C\sum_{h\le R} h^{-1/2}(1+h/L)^{3/2}
          \le C(1+R/L^{3/2}).
$$
By AG208b (4) the exceptional small denominator implies a bounded-coefficient average of $\beta |1-U(P)|^2/a$ exceeds $c\beta/R$. Its probability is at most $C\exp(-c\beta/[R(1+R/L)^3])$ by (4) here and Jensen. This absorbs the worst $4\beta$ link cost because $\beta/[R(1+R/L)^3]\ge c\min(\beta/R,L^3)$ in our range. Apply AG208b (3) elsewhere. This proves (5), including time faces and summing over links.

## 4. Paying for one exceptional cell

In one strip put $Y_i=\sum_t Y_{it}$. Color its times with at most $C N$ colors so the radius-$2N$ boxes of one color are disjoint with one layer to spare. From (5) and the chord upper for the exponential on a bounded interval,
$$
 E[\exp(cY_{it}/(\beta R^3))\mid\text{box exterior}]
                       \le \exp(C J/\beta).
$$
Apply successively inside one color, then use conditional Hölder over colors to get, for a small $\kappa>0$,
$$
 E[\exp(\kappa Y_i/(\beta N R^3))\mid\mathcal N]
                       \le \exp(C w J/(\beta N)).                  \tag{6}
$$
All boxes miss $\mathcal N$ and the observations. Put $M_i=E[\exp(\kappa Y_i/(\beta N R^3))\mid W]$. These two conditionings are not nested. Condition additionally on the outside of the private strip enlarged by two layers. Comparing the conditional fillings from any two neighboring rows costs at most $e^{C\beta R^3}$ by the two ordinary cut interactions, as in [WD209b (3)](widths209b.md). Hence $E[M_i\mid\mathcal N]$ is bounded by the right side of (6) times $e^{C\beta R^3}$.

Select cell $i$ if $M_i>\exp(A w J/(\beta N))$ on either strip. For $A$ large, (3) therefore costs at most $C e^{-c d J/(\beta N)}\|F\|^2$, since $d\ge C\beta^2 N R^3$. On an unselected cell the paired common-seed argument of WD209b §2 bounds the sum of the absolute couplings over both strips by $C w R^3 J$ except with conditional probability $C e^{-c w J/(\beta N)}$. Indeed the sum is bounded by $C$ times both one-copy costs, and one applies the defining moment limits with the two replicas independent given the walls. Use one exchange sign for both exterior ends and one for the center. The two arcs give $\theta=(p+q)/(1+pq)$ as in WA208 §5, where $p,q$ are the products of the corresponding hyperbolic tangents. No likelihood crosses a switch. The endpoint groups may include all intervening layers up to the selected strips. Hence $|\theta|\le 2e^{-cw e^{-C R^3 J}}$ off the exception. Always $(1-|\theta|)^{-1}\le e^{C\beta R^3}$ by the action range at a single interface on each arc. This is absorbed on the exception. The one-cell squared maximal correlation is at most $4E[\theta^2/(1-|\theta|)\mid W]$ by TB208b §6.

If the off-exception bound for the absolute correlation parameter exceeds one half, use contraction, increasing the prefactor in (1). Otherwise its reciprocal loss there is at most two. The contribution of supports meeting an unselected cell is bounded by this one-cell estimate by product orthogonality at fixed $W$. The rest is (3). Together these give (1).

**Rate convention.** More precisely the combined bound before simplification is
$$
       C(e^{-cd e^{-C R^3J}}+e^{-c d J/(\beta N)})\|F\|_2.           \tag{7}
$$
Use this two-term expression throughout, or take the slower of the two rates. For bounded $R$ the second term cannot in general be absorbed into the first by a constant independent of $\beta$. Both suffice at every fixed positive power of $m$ in the indicated logarithmic regime.

[Finite controls](posterior209b.py) test (2) on nontrivial conditional laws and the need to keep an active factor. They do not verify the analytic inputs. An independent check of the change of conditioning in (6) and of the associated exterior dual norm is needed. No lower on the loss of the wall component follows.
