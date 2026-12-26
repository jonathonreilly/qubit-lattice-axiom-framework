# WD209b. Two wider Wilson redraws from a repeated strip

26 December 2026 UTC. Working extensions of [SD209b (1)](schedules209b.md) and [SE209b (1)](seams209b.md), with their exact normalized Wilson SU(2) action, finite tiled spatial sides and stationary infinite time. Use mesh $R=r+1\ge4$, $s>4(R+1)$, $R\mid s$. The observation consists of the grid walls through all times. The following time widths are admissible in SD209b. Round each up.

* For $\beta\ge1$ and dyadic $R$, on [AG208b](gauge208b.md), [GT176i (1)](gauss176i.md) and [TB208b §9](tube208b.md), take
$$
             \ell=C_0(\beta R^{9/2}+\exp(C_0 R^3)).                  \tag{1}
$$
* For large $\beta$ and $R^5\log(2+\beta)\le c_0\beta$, on GT176i and the deterministic restricted kernel of [SC178i §4](screen178i.md) with [CW124 §3](tensor124.md) and [BR124 §3](bridge124.md), take
$$
             \ell=C_0 R^9\log(2+\beta).                              \tag{2}
$$

Constants $C_0$ are sufficiently large and $c_0$ sufficiently small. At logarithmic running (1) allows dyadic spacings up to a small constant times $(\log m)^{1/3}$ at, for example, $\ell\le m^{1/3}$ eventually. In (2) a fixed spacing costs only $O(\log\log m)$ in **width**, and the width is polynomial in $\log m$ even at its upper admissible spacing. The cost per update in SD209b is the width squared. These are estimates on the unaugmented projection, with no exceptional private readings and no spatial-volume error. They do not show that the other walls lose their shared signal.

## 1. How to pay for a strip test depending on the private law

We prove the two-interval estimate SD209b (2). Use a band of $w=\lfloor d/4\rfloor$ steps in the middle of the separation, reserving at least two extra steps on either side. For each cell use a nonnegative one-copy function $Y_i$ on that cell in the band. Put $M_i=E[Y_i\mid W]$. Here $W$ contains all grid walls. For a subset $S$, let $F_S,G_S$ be the two **local** norms in SE209b (4), now for intervals. Then
$$
 E[F_S G_S\prod_{i\in S}M_i]
        \le e^{C\beta R^3 |S|}\, E[F_S G_S\prod_{i\in S}Y_i].       \tag{3}
$$
Indeed, at fixed $W$ the private tubes are independent. Condition additionally outside the enlarged private band, retaining both tested neighborhoods. In each selected tube the density of the whole enlarged band for any exterior versus any other is between $e^{\pm C\beta R^3}$ by the two temporal cuts. This comparison also holds against the mixture. Take conditional expectations before multiplying by the endpoint norms. The same proof works for an indicator involving an entire window list in a tube. This is where averaging a rare cost over unrelated walls could fail.

Here is a transfer bound useful on the right of (3). Let $U$ be the raw Wilson operator over $a=w+O(1)$ steps containing the product of the $Y_i$ and spare layers, with both spatial half weights. It need not be symmetric. With $\Lambda$ the original Perron value,
$$
 E[F_S G_S\prod_{i\in S}Y_i]
       \le \|U\|\Lambda^{-a}\|F_S\|_2\|G_S\|_2,\qquad
 \frac{\|U\|}{\Lambda^a}
 =\lim_{j\to\infty}
 \left({\operatorname{Tr}(U U^*)^j\over\operatorname{Tr}T^{2aj}}\right)^{1/(2j)} .
                                                                    \tag{4}
$$
For the inequality project from each outer side onto the adjacent spatial end. For the identity use compactness of the bounded integral kernels at fixed parameters and the even powers of $T$. The ratio before the root is the ordinary periodic expectation of the marked strips repeated forwards and backwards. Reflection reverses temporal links with Haar measure preserved. Thus the inputs below are used on genuine periodic Wilson systems. Copies in this trace are **not** sampled independently.

## 2. Dyadic gauge

Let $Q=R^{3/2}$. Inside the band put $L_i$ equal to the sum over steps of the single-row cost $H_i$ from AG208b (1) on the arrival row and the actual temporal plaquette costs in the cell. Let $Y_i=\exp(\kappa L_i/(QR^3))$, $\kappa>0$ small. The replicated expectation in (4) is at most $\exp(C(2j) w |S|/Q)$. To see this, use the joint estimate of AG208b §4 with the spatial coloring of TB208b §9 on the arrival rows and their reversed images. In detail, for $D$ in AG208b §2 color times with $O(\sqrt D)$ colors at separations greater than the transverse thickening. Color cells at bounded further cost so the thickened rectangles in different boxes of a color are disjoint. At a fixed relative link the ordinary rectangle moment from GT176i, followed by convexity over the deterministic rectangle averages, costs at most $C$ per slot. At a zero or small normalization the extra $4\beta$ charge has joint exceedance probability at most $(Ce^{-c\beta/D})^l$ for $l$ specified slots in one color. Expanding its exponential at coefficient $c'/D$ costs $\exp(C/D)$ per slot, since $D\le\sqrt\beta$. The ordinary part costs the same by concavity. Average over links and apply Hölder over colors. This gives log moment $C$ times the slot count divided by $D^{3/2}$ at coefficient $c/(D^{3/2}R^3)$. Reduce the coefficient to $\kappa/(QR^3)$ by concavity. For $\beta<4$ use the trivial uniform cost. The temporal faces obey the same final estimate by [TM138 (1)](tails138.md) and bounded multiplicity. Use Cauchy between the two costs. The spare layers keep forward and reverse arrival lists disjoint.

Call a cell bad if $M_i>e^{A w/Q}$. On a good cell perform the open-chain sign proof of SE209b §2. The paired gauges of TB208b §9 select one common seed at each arrival row using its unordered pair. The absolute sum $J$ of the sign couplings is at most $C(L_i^{(1)}+L_i^{(2)})$ there. This estimate applies in the actual orientation, without upper bounds on the cost of a prescribed pin. Hence $E[\exp(cJ/(QR^3))\mid W]\le e^{2Aw/Q}$. Outside probability $e^{-c w/Q}$ the sum is at most $C_A wR^3$. This gives the product bound $e^{-cw e^{-C_A R^3}}$. The squared reciprocal costs at most $e^{C_A R^3}$ in mean by Jensen as in SE209b. The one-cell maximal correlation is therefore $\le C e^{-cw e^{-C R^3}}$ when $d\ge\ell$ in (1).

For $S$ entirely bad, its indicator costs at most $e^{-Aw|S|/Q}\prod_{i\in S}M_i$. Equations (3) and (4) and the endpoint comparison SE209b (5) give a total factor
$$
            \exp\{[C\beta R^3-(A-C)w/Q]|S|\}.
$$
Take $A$ large. The first term is absorbed for $w\ge C\beta R^3 Q$. The same signed sum and orthogonality as in SE209b finish (1).

## 3. Windows with coherent interiors

Take $T_0=\lceil C_1 R\log(2+\beta)\rceil$ and $k\asymp w/T_0$ disjoint windows of $T_0$ steps separated by one unused step. Use the base plaquette and partial rectangle chord tests of SC178i §4, threshold $\eta=c_1R^{-2}$ with $c_1$ small. Define $Y_i=1_{A_i}$ where $A_i$ is failure of the tests in at least $k/4$ windows in the actual one-copy path. Write $z=\beta/R^5$. In (4) the repeated event probability is at most
$$
                          \exp(-c(2j) |S| k z).                       \tag{5}
$$
In fact choose a color subclass of at least a constant fraction of the cells of $S$ with closed boxes vertex-disjoint by bounded-degree coloring. In each selected strip choose $\lceil k/4\rceil$ failing windows and one failed rectangle in each. All these rectangles are vertex-disjoint and have shorter side one, so the thickening in [PR176i §1](perimeter176i.md) is empty. Their longer sides are at most $R$. The side conditions hold on the repeated torus for large $j$. GT176i (1) charges $C e^{-cz}$ per witness. The lists cost at most $2^k(C R^3(T_0+1))^{\lceil k/4\rceil}$ per strip. Take $c_0$ small in (2), so $z$ dominates this log cost per chosen window.

Flag a cell if $M_i>e^{-a_0 k z}$ for small fixed $a_0>0$. For all $S$ flagged, use (3)–(5) and the endpoint comparison to pay at most
$$
                  \exp\{(C\beta R^3-c' k z)|S|\}.
$$
Thus $k\ge C R^8$ suffices.

It remains to check that an unflagged tube has small **maximal correlation**. Condition on its walls and take two independent copies. At the two spatial caps just outside the window list let $P_c$ be the joint law and $P_1,P_2$ its marginals. Its density factors as a left weight, the integrated tube kernel and a right weight, by one-dimensional separation. On two copies write $r_*$ for the log straight-to-crossed ratio of those kernels. If $M$ is the straight-pair law and $M'$ its image exchanging the two right caps, then
$$
      \chi^2(P_c\Vert P_1P_2)\le\chi^2(M\Vert M')=E_M(e^{r_*}-1).     \tag{6}
$$
Indeed marginalizing to replica one gives the two laws on the left, and the likelihood is conditionally averaged under $M'$. Always $e^{r_*}\le e^{C\beta R^3}$ by comparing last steps and canceling cap-only factors.

Consider the common mass of the restricted straight and crossed windows in SC178i §§2,4. Membership is ensured by all the indicated rectangle tests passing in a path. For a pair in the restricted product the rejection probability is at most $(2+\beta)^{-10}$ by CW124 (5) on its product-of-balls domain. Keep the same wall-based choice for all four endpoint assignments. The first successful mark permits interchanging the two tails. Thus $e^{-r_*}\ge1-p$ where $p$ is conditional no-success probability at the four caps. Given the caps let $p_f$ be the probability either copy is in $A_i$. Off that event at least half the windows pass in both copies, and the auxiliary marking coins are independent at the different windows given the paths. Consequently
$$
 p\le p_f+(2+\beta)^{-5k},\qquad
 E_M p_f\le 2 e^{-a_0 k z}.
$$
On $p\le1/2$ the positive contribution in (6) is at most $2p$. On $p>1/2$ necessarily $p_f>1/4$, so that event has probability at most $8e^{-a_0 k z}$. In particular
$$
 \chi^2(P_c\Vert P_1P_2)
        \le C\left((2+\beta)^{-5k}
                        +e^{C\beta R^3-a_0 k z}\right).                \tag{7}
$$
Charging the large likelihood on every rejection, including an ordinary marking coin failure, would lose this width. Again $k\ge C R^8$ absorbs the likelihood cost. The square root bounds the centered correlation, and Markov separation at the two spatial caps extends it to both tested intervals. The resulting bound is $C e^{-cw/R}$ for $d\ge\ell$ in (2). The signed product sum proves SD209b (2) at that width. For $d<\ell$ contraction suffices in both cases. Apply SD209b §§3–4 unchanged.

## 4. Residual test

At fixed logarithmic running, try changing the translated wall placements on the scale (2) before using the larger cells of (1). A bound on the amount **retained** in common is needed, even though the estimates now cover a greater fraction of unbounded-size private arrays. Independent fills inside one wall leave a copied static bit unchanged. The [controls](widths209b.py) distinguish a high likelihood on a rare true failure from the elementary rejection probability, and check the replicated norm identity in finite dimensions. They do not certify GT176i, the gauge or the restricted bridge. Independent review is open.
