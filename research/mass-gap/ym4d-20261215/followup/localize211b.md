# LP211b. Diffusive localization for ordered Wilson redraws

26 December 2026 UTC. Working estimate. A sequence of $L$ simultaneous independent-link updates on the whole stationary Wilson history can be tested on a **finite time interval of radius of order $\sqrt L$** at any fixed accuracy, with constants independent of volume, coupling and the vector. There is no commutation between successive projections assumed. For the wall updates a larger width follows under the input below.

## 1. Which operations and which law

Use [SD209b §1](schedules209b.md)'s ordinary four-dimensional pure isotropic SU(2) law, probability Haar and $\beta(1-\operatorname{Tr}U_p/2)$, $\beta>0$. Spatial torus of side $s\ge8$, stationary infinite time at this fixed side and coupling. Keep all temporal links. The positive row transition $P$ with stationary law $\pi$ uses the temporal Haar integral, spatial half factors, its actual Perron divisor and ground-state conjugation. Norms on paths are in this probability.

For any deterministic list $D_1,\ldots,D_L$ of the following orthogonal conditional expectations, let $A_j$ be the same operation with the two closed outer rays through $-R$ and from $R$ **also kept**. The integer $R\ge1$. Closed intervals keep the spatial rows at both ends and temporal links with both endpoints inside. Thus $A_j\ge D_j$ as projections. The possibilities are as follows.

* Redraw a set of links, no two on one plaquette, holding all others. Use width $w_j=1$. The set can include infinitely many times. Conditional independence follows from the local specification on every finite subset.
* Redraw any subset of temporal links only, with width zero. Their conditional laws factor by time step given the spatial rows, even if there are interactions within one step.
* Redraw all private links inside spatial grid cells holding all walls through all times. Use exactly [WA208 (1),(6)](wall208.md)'s assumptions, including its inputs, sufficiently large $\beta$, $2\le r_j\le\beta^{1/24}$ and $r_j+1$ dividing $s\ge4(r_j+1)$. Use
$$
       w_j=\left\lceil C_0(\beta^2+\exp(C_0 r_j^3\beta^{5/6}))\right\rceil
$$
with sufficiently large absolute $C_0$. Each placement may be different.

In each case use the joint conditional law. In particular the finite bridge has the true stationary end-pair distribution. Independent randomization of a list is allowed by conditioning on it. Arbitrary sample-dependent selections and added observations need separate proof.

Let $H=\sum_j w_j^2$, $w_*=\max_j w_j$ and $Vv=v(X_0)$ for a row reading. For absolute $C,c>0$,
$$
 \boxed{\displaystyle
  \|(A_L\cdots A_1-D_L\cdots D_1)V\|
    \le C\exp[-c\min(R^2/H,R/w_*)] .}                           \tag{1}
$$
If all widths vanish the error is zero. With just link operations of widths zero and one, the pure bound $C\exp(-cR^2/H)$ holds. When $R>H$ the two results agree exactly by support propagation. The wall cost here is different from the two-interval cost in SD209b. We do not assume (1) for arbitrary whole-column updates.

## 2. Capped distance on the path Hilbert space

Let $P_k$ now denote conditional prediction on the closed interval $[-k,k]$, distinct from powers of $P$, and $P_{-1}=0$. These increase strongly to the identity. Put
$$
    X=\sum_{k=0}^{R-1} k(P_k-P_{k-1})+R(I-P_{R-1}).
$$
Thus the whole exterior tail receives weight $R$. For $w_j>0$,
$$
 \|(I-P_{k+d})D_jP_k\|\le C e^{-cd/w_j},\qquad
 \|(A_j-D_j)P_{\lfloor3R/4\rfloor}\|\le\delta_j=C e^{-c R/w_j}.     \tag{2}
$$
For independent links, only refreshed arguments in the mark matter and each conditional factor involves just a plaquette neighborhood. This gives strict propagation by at most one and we may set $\delta_j=0$ for $R\ge8$. For the grid apply WA208 (6) after shifting its central interval. The prediction using all walls and the two rays through distance $k+d$ is measurable on $[-k-d,k+d]$ by separation at the end rows. This proves the first estimate by best approximation. The same comparison gives the second. The choice of width absorbs the short-distance threshold using contraction. Temporal-only operations preserve every $P_k$ range and commute with $X$ by self-adjointness. They agree with their restricted versions on $P_k$ for $k\le R$.

Assume $R\ge8w_*>0$, set $M=\exp(zX)$, $0\le zw_*\le c_0$ small, and let $\chi=\chi(X)$ equal one up to $R/4$, decay linearly to zero at $3R/4$, then vanish. We claim
$$
  \|MD_jM^{-1}-D_j\|\le C zw_j,\qquad
  \|[D_j,\chi]M^{-1}\|\le C(w_j/R)e^{-zR/4}.                    \tag{3}
$$
For positive width partition the spectrum of $X$ into bins $[aw_j,(a+1)w_j)$. In blocks $a,b$, (2) and adjoints give norms at most $Ce^{-c|a-b|}$, enlarging $C$ for adjacent bins. Compare both exponentials to the scalar at the start of bin $b$ for the first difference. The relative error costs at most $Czw_j(1+|a-b|) e^{zw_j(1+|a-b|)}$. For the second difference subtract the same value of $\chi$ on the two bins, costing $Cw_j(1+|a-b|)/R$. A nonzero block requires at least one bin to reach $R/4$, so the inverse exponential on the right contributes at most $e^{-zR/4+zw_j(1+|a-b|)}$. Summing absolute block norm bounds in rows and columns proves (3).

## 3. Pay squared losses at opposite ends

For a unit row input set $f_0=Vv$, $f_j=D_jf_{j-1}$ and $h_j=f_{j-1}-f_j$. The vectors $Mf_j,Mh_j$ are respectively in the range and null space of $MD_jM^{-1}$. Splitting against $D_j$ in their inner product bounds its absolute value by $Czw_j\|Mf_j\|\|Mh_j\|$ by (3). Therefore
$$
 (1-Cz^2w_j^2)\|Mf_j\|^2+\tfrac12\|Mh_j\|^2\le\|Mf_{j-1}\|^2,
 \qquad \max_j\|Mf_j\|^2+\sum_j\|Mh_j\|^2\le C e^{Cz^2 H}.           \tag{4}
$$
For the second inequality multiply each first inequality by the product of the preceding factors $1-Cz^2 w_i^2$ and telescope. Also $\sum\|h_j\|^2\le1$.

Compare the restricted product to $\chi f_L$, starting with $\chi f_0=f_0$. At step $j$ the defect before applying the later $A$'s is
$$
             A_j\chi h_j-(I-A_j)\chi f_j.
$$
The first term costs at most $\delta_j\|h_j\|+\|[D_j,\chi]h_j\|$ by (2) and $D_jh_j=0$. Sum with Cauchy, (3) and (4). Pair the second with $y_j=A_{j+1}\cdots A_L y$ for any final unit test $y$. Then $\sum_j\|(1-A_j)y_j\|^2\le1$ by the reverse projection losses. The other factor satisfies
$$
          \|(1-A_j)\chi f_j\|\le \|(1-D_j)\chi f_j\|
                                   =\|[D_j,\chi]f_j\|.
$$
Cauchy again costs only $\sqrt H$ times the common weighted bound. Adding $\|(1-\chi)f_L\|\le e^{-zR/4}\|Mf_L\|$ gives the error
$$
       C(1+\sqrt H/R)e^{-zR/4+Cz^2H}+\left(\sum_j\delta_j^2\right)^{1/2}.
$$
The last term is at most $C(\sqrt H/R)e^{-cR/(2w_*)}$ by extracting a factor $w_j/R$ from each exponential. Optimize with $z=c'\min(R/H,1/w_*)$ for a small absolute $c'$. For $R<8w_*$ or $H\ge R^2$ use the trivial error two, increasing $C$. This proves (1). In the independent-link case $R\le H$ gives the quadratic exponent and $R>H$ gives the exact support statement.

## 4. Physical interval and controls

Write $m$ for inverse spacing, $b=\lceil hm\rceil$ at fixed $h>0$, for example on a specified logarithmic tuning $\beta(m)\asymp\log m$. For $H\le A b^2$ and any fixed tolerance $\eta>0$, take $R=\lceil C_{A,\eta} b\rceil$. For the link schedules the criterion in [SD209b (1)](schedules209b.md) now needs only this much history. If for every centered unit, a prescribed list has restricted real return $\le1-2\eta$, (1) transfers at least $\eta$ loss to the full product with an appropriate $C_{A,\eta}$. This is uniform in side, any unit after any wait included. Conversely a full loss transfers with the same error. For a short restricted list the implication to physical decay can also be tested directly by the finer-conditioning statement of SD209b. Equation (1) supplies the reverse approximation of the *entire output* and applies to grid updates with their larger cost. It is not a trace norm comparison.

The range is necessary in order even in a simple comparison. Use one symmetric stationary binary chain with sign correlation $\lambda^{|t|}$, $\lambda=e^{-\mu/m}$, $\mu>0$. Redraw even and odd sites alternately starting with even, $L=\lfloor\alpha m^2\rfloor$, $\alpha>0$. The conditional mean is $q(X_{i-1}+X_{i+1})/2$, $q=2\lambda/(1+\lambda^2)$. For the product followed by its adjoint the duplicate end projection collapses and the restricted sign return is
$$
      E[q^{t\wedge\tau}\lambda^{|W_{t\wedge\tau}|}],
      \quad t=2L-1,\quad \tau=\inf\{j:|W_j|=R\},
$$
by the simple symmetric walk $W$ starting at zero and stopping at the held sites. With no restriction it is at most $q^{2L-1}\to e^{-\alpha\mu^2}$. With $R=o(m)$ the projection of the central sign on just one held end has squared norm $\lambda^{2R}\to1$, and all restricted operations fix that end, so restricted return tends to one. Thus the output norms cannot stay close. With $\lambda=e^{-1/m^2}$ and $R=O(m)$ the held end still forces return to one. A static copy does too.

**Decision.** The time extent needed for link updates can be reduced from infinite to fixed physical size at fixed error without changing the order of the number of updates. The missing ingredient is still a loss on what the redraws preserve, especially the common information in the two end rows. Test that information at the same size before inferring any heat bound. The cuts at fixed $R$ can preserve nonlinear functions of the two end rows even on a gapped comparison. [Finite checks](localize211b.py) exercise the capped weights, loss sums, ordered telescope and stopped binary walk. No empirical claims, independent verification, formal status or interacting match.
