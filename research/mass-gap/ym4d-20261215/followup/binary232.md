# BP232. Two deterministic Wilson pins after excluding hot and cold patches

28 December 2026 UTC. Same-lineage working proof with the stated inputs, no empirical or framework premise. Use the ordinary isotropic four-dimensional Wilson SU(2) law with probability Haar and $H_p=\beta(1-\operatorname{Tr}U_p/2)$. At logarithmic running a binary test for the entire centered return can discard pins with anomalous action on **any** tangential patch of side $\lceil\beta^{1/3+\epsilon}\rceil$. Its sample bound uses the common reference in [VP232 §6](vacuum232.md). The required overlap on the surviving pins remains open.

## 1. An upper with no sum over modes

Let $Z$ be the whole inner cube $B_r$ or any of its readings, $U$ the tangential pins on $S_{2r}$, $p_u$ the finite filling law of $Z$ given $u$, and $\pi$ its actual marginal. Consider two congruent reflected inner records with their radius-$2r$ boxes separated by at least one empty layer. Use any stationary Wilson DLR law with the reflection and positive transfer assumptions of [SH229 §§2–3](shell229.md). This includes its stated volume-first setting with integration of time links, spatial half weights and division by the actual Perron root before taking the spatial limit. Conditional on the two pins, the two inner fillings are independent by Wilson separation. The actual pins may be correlated.

Choose a compact set of allowed pins $G$ such that
$$
       P(U\notin G\mid Z)\le\alpha<1
$$
almost surely. Use the reflected choice on the other end. With densities against any dominating reference set
$$
   \Delta_G=\inf_{u,v\in G,\ 0<w<1}
                 \int\frac{p_u p_v}{w p_u+(1-w)p_v}.
$$
Integrate against the same reference, with zero for $0/0$. Then on the **whole** centered raw unit ball, the two-end conditional operator has norm
$$
                       d\le 1-(1-\alpha)\Delta_G .                    \tag{1}
$$
The same upper applies to a positive semidefinite lag difference dominated by this centered operator. The bound depends only on a pair of deterministic finite fillings. It charges neither the number of possible directions nor the probability of a slow label.

Indeed take a centered real raw unit $f$, write $a_u=p_u f$, $\sigma_u^2=\operatorname{Var}_{p_u} f$, $t=E a_U^2$. At fixed parameters all fillings have bounded density against one another by counting the affected boundary faces, so all quantities exist. Cauchy on the actual joint pin law bounds the reflected quadratic form by $t$. Consider instead a binary choice between two fixed fillings with weights $w,1-w$. The mean posterior variance of its input indicator divided by $w(1-w)$ is exactly the displayed integral by Bayes. Taking covariance of the indicator with $f$ via the posterior expectation and applying Cauchy gives
$$
  w(1-w)(a_u-a_v)^2
  \le (1-\Delta_G)\big[w\sigma_u^2+(1-w)\sigma_v^2+w(1-w)(a_u-a_v)^2\big].
$$
Move the last term and minimize $\sigma_u^2/(1-w)+\sigma_v^2/w$ to obtain
$|a_u-a_v|\le\sqrt L(\sigma_u+\sigma_v)$ with $L=(1-\Delta_G)/\Delta_G$. Limiting weights allow zero variances. For $\Delta_G=0$ use the trivial contraction. The real intervals $a_u\pm\sqrt L\sigma_u$ for $u\in G$ intersect pairwise, hence have a common point $c$. Thus
$$
 t+c^2=E(a_U-c)^2
     \le L(1-t)+ E[1_{U\notin G}p_U((f-c)^2)]
     \le L(1-t)+\alpha(1+c^2).
$$
This proves (1). The **conditional** rejection bound permits the last step for arbitrary raw units. An unconditional small rejected mass would allow an entire rare label on those pins.

At $\alpha=0$ the coefficient $1-\Delta_G$ is optimal over arbitrary priors on $G$ and couplings with a common pin. Use a binary prior approaching the infimum and the centered posterior as the output direction. Conditional on the common pin draw both copies independently. The fraction of output variance predictable from a binary pin equals its squared correlation with the indicator, attaining the Bayes bound. These common-pin laws are controls, not assertions about actual Wilson pin couplings.

## 2. A Wilson exclusion on every wall

Use $\beta\asymp\log m$, $r\asymp_K m$ at fixed $K$, and any fixed $0<\epsilon<1/6$. Set $\ell=\lceil\beta^{1/3+\epsilon}\rceil$. On each of the eight three-dimensional walls of $S_{2r}$ take **every** axis-aligned cubical patch of side $\ell$ in links wholly in that wall. Require
$$
                c\ell^3\le\sum_{p\subset\text{patch}}H_p
                                  \le C\ell^3                         \tag{2}
$$
for absolute $0<c<C$ sufficiently small and large respectively. These conditions give a compact $G$ and, with the inputs below,
$$
         \alpha\le C' r^3 e^{-c'\ell^3}=o(1).                       \tag{3}
$$
This holds even conditional on the full inner record. The comparison here uses only local boxes at the patch scale.

For the upper, put a four-dimensional cube of radius $s=2\ell$ around the patch center rounded to a vertex. All its faces and a set of at most $C_0\ell^3$ distinct unit four-cells covering the patch faces lie strictly inside. Its radius-$2s$ enlargement misses the inner record. By [AD164i (1)](adaptive164i.md) with the comparison event the whole space, the probability of any inner event given the outer pins is bounded by its probability on an auxiliary ordinary Wilson torus times
$$
          \exp[C_\epsilon\beta^\epsilon(s^3/\sqrt\beta+\beta)]
                        =\exp(o(\ell^3)).
$$
Indeed average over the comparison pins of the torus, whose local conditional specification is identical. This works after any conditioning outside the enlargement. Take the torus side a multiple of $8\lfloor\beta^{1/40}\rfloor$ large enough to avoid wrapping. For the covering cells $S$ let $F_c$ be one fourth the sum of the 24 face costs. The patch action is at most $4\sum_{c\in S} F_c$. [EQ227 (2)–(3)](equilibrium227.md) at $h=1/2$ gives $\log E\exp(\tfrac12\sum_{c\in S}F_c)\le C_1 |S|$. Markov gives the required exponential bound after taking $C$ in (2) large enough. This uses the auxiliary torus estimate only, without EQ227's very large size assumption for its separate selected-loss conclusion.

For the lower select at least $c_0\ell^3$ patch plaquettes of one tangential orientation on a grid of spacing four. Choose one link per plaquette. Given all other links the choices are independent, since no face touches two chosen links. Each conditional Haar density is proportional to $\exp(\beta b\cdot x)$ on the unit three-sphere, $|b|\le6$. Its maximum is bounded by $C_2\beta^{3/2}$ by integrating over a cap of radius $\beta^{-1/2}$ about a maximizer. Thus each chosen plaquette has conditional probability at most $C_3 h^{3/2}$ of $H_p\le h$, by the Haar cap volume. Take a fixed $h>0$ making this at most $1/64$. If the lower in (2) fails with $c<c_0h/2$, at least half the chosen plaquettes satisfy $H_p\le h$. Summing over subsets costs at most $2^j(1/64)^{j/2}$ for $j$ choices. The inner record has remained fixed throughout. Sum the two bounds over $O(r^3)$ placements to get (3).

## 3. A common sample of the binary overlaps

By VP232 (5) use one reference $P_*$ for every pin, pushed forward to $Z$, with
$$
         \sup_u\int p_u^2\,dP_*\le B=\exp(C\beta r^{48/17}).
$$
Here $p_u$ denotes density relative to $P_*$. The integrand in $\Delta_G$ is nonnegative and at most $\max(p_u,p_v)$, so its second moment is at most $2B$ for **all** triples. For $0<e<1/4$ one shared sample of
$$
   O\left(B e^{-2}\left[r^3\log(2+\beta r^3/e)+\log(2/\zeta)\right]\right) \tag{4}
$$
independent $P_*$ draws suffices to estimate the infimum with additive error $e$ and failure probability at most $\zeta$.

In detail, take pin nets within $G$ at maximum-link chord precision $c_*e/(\beta r^3)$, using one representative from each intersecting cell of a product grid. Their log sizes are $O(r^3\log(2+\beta r^3/e))$. Counting the boundary faces and the normalization gives pointwise filling factors $\exp(\pm C c_* e)$. The harmonic integrand is increasing in each density and homogeneous, so pays this factor just once. For $w$ replace it by $(1-h)w+h/2$ rounded within $h/4$ on a grid of order $1/h$ with $h=e/16$. Each new weight is at least $1-h$ times the old one, so the ratio can increase by at most $(1-h)^{-1}$. As every integral is at most one by binary posterior variance, the grid infimum exceeds the true one by at most $e/2$ for small $c_*$. On each triple take the median of independent batch means. With batch size $\lceil64 B/e^2\rceil$ Chebyshev gives error above $e/2$ with probability at most $1/8$. Failure of the median over $j$ odd batches costs at most $2^j(1/8)^{j/2}$. Union bound over the grid gives (4). The same samples can be reused for all triples.

For the finite net alone it suffices to maximize the reference functional of VP232 §6 over probabilities on the net, using its all-priors estimate (6). No infinite-volume samples are required. This is an existence and sampling estimate assuming exact finite integrals, a reference optimizer and exact draws. It does not bound enumeration, integration, optimization or evaluation time. At $e=\zeta=1/m$ the log count in (4) is $O_K(\beta m^{48/17})$.

## 4. Consequences and limitations

Take the original whole reflected cubes of [SH229 §§2–3](shell229.md), $r=\lceil Km\rceil$ and lag $n=2\lceil K^2m/2\rceil$, $K\ge4$. Under its unselected volume-first and buffered completion hypotheses, an extra invariant forces the centered return norm to be at least $1-O(K^{-2})$ after the fixed-$K$ ultralimit by the spatial averaging argument after SH229 (6). Thus it requires
$$
                       \lim_\omega\Delta_G\le C/K^2 .
$$
This excludes any explanation of an extra invariant requiring only pins rejected by (2). For vacuum simplicity it would suffice to beat that scale by an unbounded factor along unbounded $K$. For the **positive edge** one would need the stronger $1-\lim_\omega\Delta_G\le e^{-cK^2}$ there or a separate dynamical estimate. These radii only spend a clearance of order $K$ physical units, so for the stronger estimate one should instead test pin laws at radius $\lfloor n/4\rfloor$. The same proof of (1)–(4) works there. VP232 applies by conditioning first at $2r$ and Jensen for the positive mixture. The number of pin links in (4) changes to $O(n^3)$, leaving the log order at fixed $K$. The estimate tests the entire SH229 completion including its long physical waits. No normalized cutoff claim for growing raw norms follows. See [BT232 §4](tensor232.md) for the separate full-row test.

**Control.** Take $j$ independent binary channels with fair input and bit persistence $x\in(0,1)$, and share the pin vector between the ends. At this actual product prior the centered norm is $x^2$ by the product sign basis. Yet for opposite deterministic inputs the harmonic overlap at $w=1/2$ is at most the Hellinger affinity $(1-x^2)^{j/2}$. At $x=j^{-1/4}$ the actual norm vanishes and (1) permits a norm approaching one. Regularity at every coordinate does not exclude repetition of a common signal by an adversarial pair. Conversely a common hidden static label in the permitted pins with nearly disjoint readings defeats the overlap itself. No positive overlap at the required scale, unique vacuum, nonstatic signal, interacting match or physical gap has been shown.

**Search and source.** Compare Or Ordentlich and Yury Polyanskiy, [Strong Data Processing Constant is Achieved by Binary Inputs](https://arxiv.org/pdf/2010.01987), Theorems 1–2, for countable input and general divergence contractions. Section 1 proves the needed second-norm version directly for compact continuous pins, including conditional rejection. Searches of main and open PRs for Wilson binary contraction and Ordentlich Polyanskiy returned no matching proof in the displayed material. The live part's [EC225](entropy225.md) concerns a site scan. [VP232](vacuum232.md) uses a diameter of stationary laws and [BT232 §7](tensor232.md) an averaged ratio with a sum over directions. These comparisons do not supply the binary upper on the remaining pins. No novelty or formal standing claimed. [Finite controls](binary232.py).

### Several scales on the same field

With $r_j=2^j r$ through $r_J\le n/4$, let $\Delta_j,\alpha_j$ denote the bounds for predicting the inner record at radius $r_j$ from pins at $r_{j+1}$. After the first stage use only the current tangential surface as inner record. Section 1 bounds the **squared** centered norm of each one-ended conditional map by $1-(1-\alpha_j)\Delta_j$, by the bound on $t$. These conditional expectations compose by Wilson separation. Cauchy across the final pin pair and the same bounds on the reflected end give
$$
 d\le\prod_{j<J}\big[1-(1-\alpha_j)\Delta_j\big]
      \le \exp\left[-\sum_{j<J}(1-\alpha_j)\Delta_j\right].
$$
At fixed $K$ there are boundedly many stages. An extra invariant therefore requires $\sum_{j<J}\lim_\omega\Delta_j=O(K^{-2})$. For each stage one may replace the infimum over weights by the half-prior integral within a factor of two, since every convex denominator is at most the sum of the densities. No independence between these nested surfaces is assumed.
