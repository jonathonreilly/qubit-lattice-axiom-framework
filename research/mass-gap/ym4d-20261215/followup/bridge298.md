# BR298. The loss after a wait from one Wilson path, uniformly in its start

30 December 2026 UTC. Working argument using [CH298 §§2–3](common298.md), the gauge estimate of [DS297 (4)](decode297.md) and the ordinary finite transfer. [Finite checks](bridge298.py). We change the observation from [PS297](shuffle297.md). The product of the ordered pieces is exactly the original link. No independence of the alternative products is assumed.

## 1. Estimate

Take isotropic pure Wilson SU(2) as in CH298 with spatial side $s$, $V=s^3$, $\pi=\Omega^2\,dY$, unit positive Perron vector $\Omega$, $P=\Omega^{-1}(T/\lambda)\Omega$. Keep the start $X$ of a path, time links integrated, and take its actual endpoint $Y$ after $M$ steps. At each **final** spatial link insert $q$ independent Haar pairs and the residue determined by the original product, as in CH298 §2. Independently across links, give the observer each pair unordered, with the last matrix visible. Call the entire display $D$. Only one path and $6qV$ auxiliary Haar matrices are needed. This is a cost for the record, excluding the stationary draw and evaluation of a posterior.

Suppose $\beta\to\infty$, $\beta=O(\log s)$, $M\ge\lceil\beta\rceil+2$ and
$$
            \rho=(5/8)^q,\qquad B=V\rho^4=o(\log\beta).
$$
For every start $X$, simultaneously on all invariant $f\in L^2(P^M_X)$, with variance using squared modulus,
$$
 (1-o(1))\operatorname{Var}_X f(Y)
       \ \le\ E_X\operatorname{Var}(f(Y)\mid D)
       \ \le\ \operatorname{Var}_X f(Y).                              \tag{1}
$$
The error is independent of $X$, $M$ and the reading. This includes bounded $B$ and even some $B\to\infty$. With stationary start the right side averaged over $X$ is exactly $\|f\|_\pi^2-\|P^M f\|_\pi^2$. In particular use any nonzero centered survivor $f=P^w u/\|P^w u\|$, without a bound on the wait $w$ or a lower bound on its prior overlap. At inverse spacing $m$, $\beta_m\asymp\log m$, $M/m\to A_*>0$ the hypotheses hold on all sufficiently large sides with $q=\lceil\log V/(4\log(8/5))\rceil$. This relative comparison does not bound either loss away from zero.

## 2. Forgetting a worst initial action

Write $S$ for the spatial action. The following averaged endpoint estimate is uniform in the starting configuration,
$$
 \sup_X E_X S(Y)/(\beta V)\le C(\log\beta/\beta)^{1/3}=:\eta.           \tag{2}
$$
By the cap lower for $\lambda$, $\lambda\ge\exp(-CV\log\beta)$, and $T\le1$ gives $\Omega\le1/\lambda$. Also $\min T\ge e^{-C\beta V}$ and $\int\Omega\ge\lambda$ give $\min\Omega\ge e^{-C\beta V}$. From $\Omega(Z)\le e^{-S(Z)/2}/\lambda$,
$$
                       \pi(S>h)\le e^{CV\log\beta-h}.
$$
Read the first $t=\lceil\beta\rceil+1$ steps. The density at all successive rows relative to Haar is bounded by
$$
       \exp(C\beta V+CtV\log\beta-\textstyle\sum_{i=1}^{t-1}S(X_i)).
$$
This follows by telescoping the Perron factors, retaining both halves at every internal row. Except with probability $e^{-ctV\log\beta}$ encounter a row of action at most $C_0 V\log\beta$ before $t$ for sufficiently large absolute $C_0$. Stop at the first such row $Z$.

At any two such rows $Z,Z'$ use DS297 (4) with $d=\lceil(\beta/\log\beta)^{1/3}\rceil$ and the following kernel lower there. The disjoint box gauges and integration over temporal caps give
$$
              T(Z,Z')\ge e^{-C H},\qquad
              H=V\beta^{2/3}(\log\beta)^{1/3}.
$$
The set of these rows has $\pi$ mass at least half, hence integral of $\Omega$ at least $\lambda/2$. Thus $\Omega(Z)\ge e^{-C'H}$. For every remaining duration $n\ge1$,
$$
 \|dP_Z^n/d\pi\|_2\le\|dP_Z/d\pi\|_2\le1/(\lambda\Omega(Z))
$$
by reversibility and $T\le1$. Cauchy on $\{S>C_1H\}$ gives probability at most $e^{-cH}$ for sufficiently large $C_1$. Use the Markov property at the stopping row and $S\le6\beta V$ on the exceptions. This proves (2) without estimating how fast the signal itself moves.

## 3. The centered numerator

Fix $X$. Let $p$ be the density of $P^M_X$ against product Haar, and $\mathcal A=A^{\otimes3V}$ the pair-order average. The law of $D$ has density $\mathcal A p$ relative to the independent reference arrays. All final vertex gauges preserve the endpoint law at fixed $X$. Its $j$-link marginal is bounded by $K^j$, $K=C(1+\beta)^{3/2}$ as in CH298. To see the six-face conditional law at this endpoint, extend the path by one unobserved step before conditioning on the other raw links. The two Perron factors are then outside the endpoint. Mixtures preserve the upper.

Set $h=f-E_X f$, normalized to second norm one under $p$ unless the variance is zero. We claim
$$
 \|\mathcal A(ph)\|_2^2\le C e^{CB} B(\eta+\rho+K^2(8/9)^q)=:\xi,
           \qquad \xi\le\beta^{-1/3+o(1)}.                            \tag{3}
$$
The norm on the left is for reference arrays. Use the CH298 decomposition. The input squared norm at $\ell$ fundamental and $j$ higher edges is still at most $4^\ell K^j$. After taking the fundamental projections, the marginal of $p|h|$ has squared integral at most $K^j E_X|h|^2$ by conditional Cauchy. The constant vanishes. Count any higher edge or component of size at least five as in (4) there. For the remaining vertex-disjoint plaquettes $J$, put $d_p=E_X(1-\chi_2(U_p)/2)$, with $\sum_p d_p\le C V\eta$ by (2). The input coefficient squared is bounded by
$$
  4^{|J|} E_X\left|\prod_{p\in J}(\chi_2(U_p)/2)-1\right|^2
                  \le 2\cdot4^{|J|}\sum_{p\in J}d_p.
$$
Use centering, telescoping and the bound by two on the difference. Mark one face carrying $d_p$, pay $C\rho^4\sum_p d_p$ and sum the others at cost $e^{CB}$. This proves (3), since $q\ge c\log V$ eventually and $\beta=O(\log s)$.

## 4. A two-mask estimate for arbitrary planted values

A small denominator under reference alone is insufficient. Condition on the ordered endpoint being **any** $y$ and write $E_y^*$ for the remaining independent bridge randomness. On a single link, two independent bit masks on the same display give two alternatives. At each pair their joint increment is $(1,1),(C,1),(1,C)$ or $(C,C)$ with equal probabilities, using the commutator of CH298 §2. In the tensor of irreducibles of dimensions $i,j$ the Fourier matrix of one step is
$$
   \tfrac14\left[(1+i^{-2}+j^{-2})I+
   \sum_{l=|i-j|+1,\,|i-j|+3,\ldots,i+j-1} l^{-2}P_l\right].         \tag{4}
$$
Here $P_l$ are the orthogonal SU(2) Clebsch–Gordan projections under simultaneous rotation. The maximum eigenvalue off constants is at most $5/8$, and at most $5/9$ if either index is at least three. For equal indices use $l\ge1$, for one trivial index $l$ is the other, and for unequal nontrivial indices $l\ge2$.

Consequently each projection of the joint law into trivial, fundamental or higher on each coordinate, except trivial on both, has total variation norm at most $C\rho$, improved to $C\sigma$, $\sigma=(5/9)^q$, when either is higher. This holds even given $y$. To justify the passage to total variation, stop at the first appearance of two **different** nonidentity mask types from $10,01,11$. Nonoccurrence by step $r$ has probability at most $3\cdot2^{-r}$. Conditional on types up to the stopping step, the pair then has bounded second-norm density. One commutator has squared density norm $\sum_{d\ge1}d^2 d^{-4}<\infty$ by Plancherel. Repeating the first type convolves it with a probability. Introducing the second uses an independent such density and a Haar-preserving change of two coordinates, for example $(a,b)\mapsto(ba,a)$. The remaining independent steps give the claimed spectral powers in second norm. Sum over stopping steps by $1/2<5/9$. On nonoccurrence the projections are bounded on measures since the higher projection removes only two finite coefficient spaces. Translation by the planted product preserves the bounds. No density of the full pair law at fixed $y$ is presumed.

## 5. The denominator and rare directions

For the overlap graph of elementary spatial plaquettes (adjacent if they share a vertex), form the finite independent-set sum
$$
 J(D)=\sum_{F\ \text{vertex-disjoint}}\prod_{p\in F} b_p,
                 \qquad b_p=2\mathcal A\chi_2(U_p).
$$
We have uniformly in both $X,y$,
$$
                         E_y^*|\mathcal A p-J(D)|^2\le\xi             \tag{5}
$$
after increasing the absolute constants in (3).

Indeed decompose the **input** error before applying $\mathcal A$ into the same three types on each edge. The constant is zero. The term for a prescribed support with $\ell$ fundamental and $j$ higher edges has sup norm at most $4^\ell 6^jK^j$ for $p$. Integrate the fundamental kernels of absolute value at most four first and then use the higher projections of sup operator norm at most six. The correction from $J$ is only on vertex-disjoint fundamental plaquettes and there is bounded by $4^{|F|}$ in sup norm. All decompositions have finitely many types at fixed volume. The marginal kernels are continuous, so these estimates apply to every planted value.

Expand the square using two bit masks. In a pair of input terms, each edge in the union of their supports costs $C\rho$ by §4, or $CK^2\sigma$ if either side is higher, absorbing the sup bounds and the bounded number of type choices. This uses the product of the projected joint laws on the union, including mixed trivial and nontrivial edges. The union has no leaf. The connected-set count of CH298 now charges a component of size at least five or any higher type by at most $C e^{CB}B(\rho+K^2\sigma/\rho)$. If the union consists of disjoint elementary squares, each input term uses complete squares since it has no leaf. On the first term the coefficient error from replacing its Wilson expectation by $2^{|F|}$ costs at most $2^{|F|}\sum_{p\in F}d_p$ by telescoping. Use a crude bound on the second term. Mark one face and sum as in (3). This proves (5).

The polynomial $J$ is positive with high probability even under planting. For the quaternion length $a$ of CH298 (6), $E a^2=5/8$, $E a^4<5/8$ and the underlying independent pairs have unchanged distribution given $y$. Therefore
$$
 \sup_y E_y^*\sum b_p^2\le C B,\quad
 \sup_y E_y^*\left|\sum b_p\right|\le C(B+\sqrt B),\quad
 \sup_y E_y^*\sum b_p^4\le CV(E a^4)^{4q}=o(1).
$$
For the middle bound use $E_y^* b_p=2\rho^4\chi_2(y_p)$ by (3) of CH298 and bounded dependence. In particular $\max|b_p|$ is small with high probability.

For completeness if this maximum is below a small constant depending only on the bounded overlap degree $\Delta$, every induced subgraph sum $J_H$ is positive and the deletion ratios satisfy
$$
 \left|J_H/J_{H-v}-1\right|\le2|b_v|,\qquad
 \log J=\sum b_p+O_\Delta\left(\sum b_p^2\right).
$$
Write $J_H/J_{H-v}=1+b_v J_{H-v-N(v)}/J_{H-v}$. Delete the neighbors successively. By induction the product of inverse deletion ratios is positive and bounded by $(1-2\max|b|)^{-\Delta}\le2$ and differs from one by at most $C_\Delta\sum_{u\sim v}|b_u|$. Expand the log and sum along a deletion order, using $2|b_u b_v|\le b_u^2+b_v^2$. This proves both inequalities.

Take $\delta=\beta^{-1/12}$. Since $B+\sqrt B=o(\log\beta)$, the last bounds imply $\sup_y\Pr_y^*(J<2\delta)=o(1)$. Equation (5) costs at most $\xi/\delta^2=o(1)$ more. Hence
$$
             \sup_{X,y}\Pr_y^*(\mathcal A p<\delta)=o(1).              \tag{6}
$$
The explained variance at fixed $X$ is the reference integral of $|\mathcal A(ph)|^2/(\mathcal A p)$. Above $\delta$ use (3), paying $\xi/\delta$. Below it conditional Jensen bounds the integral by $\int |h(y)|^2p(y)\Pr_y^*(\mathcal A p<\delta)\,dy=o(1)$. Subtract from one to prove (1). No deletion of exceptional readings by their original frequency is justified here.

## 6. Discrimination and choice

If the supplied Wilson limit had a slow surviving unit with $\|P^M f\|\to1$, (1) would give vanishing conditional spread on it. On the [TA297](annulus297.md) short-distance spectral windows with $x^j\le1/2$ and $M/j\to\infty$, (1) instead gives loss tending to one, conditionally on the existence of those windows. A fixed uniform lower over the full centered complement would give a physical edge on a total match, passing the centered norm estimate at fixed physical times after stationary time, then space and cutoff. That lower remains open.

The integrated high-frequency argument alone cannot remove the plaquette deficit in (2). Here is a gauge-invariant comparison. On $n$ disjoint SU(2) squares with product Haar reference let $f_j=\chi_2(U_j)/2$, let $d\mu_\pm=\prod(1\pm c f_j)\,dH$ for $0<c<1$, and let $\pi=(\mu_++\mu_-)/2$, $F=(d\mu_+-d\mu_-)/(2d\pi)$. This $F$ is the posterior mean of the fair component sign $S$. The sign of $\sum f_j$ estimates $S$ with error $O(e^{-c' n})$ by independence, boundedness and $E_{\mu_\pm}f_j=\pm c/4$. Thus $b=\|F\|_\pi^2=1-O(e^{-c'n})$. The reversible positive transition $\pi(dY)(1+uF(X)F(Y))$, $0<u\le1$, has sole nonzero centered eigenvalue $ub$. Draw the endpoint by first choosing $S$ with mean $u(ub)^{M-1}F(X)$ and then using $\mu_S$.

For $z_j=\mathcal A f_j$, the display given $S$ has independent factors $1+c S z_j$ against reference, with reference second moment $E z_j^2=\rho^4/4$. If $n\rho^4\to\infty$, the sign of $\sum z_j$ estimates $S$ with error $O(1/(n\rho^4))$ by Chebyshev. Hence the observed residual on $F/\sqrt b$ tends to zero, even at $u=e^{-1/m}$, $M/m\to A_*>0$, $m e^{-c'n}\to0$, where the true loss tends to $1-e^{-2A_*}$. Taking $n\rho^4\to\infty$ arbitrarily slowly is enough. If $n\rho^4\to0$, the squared likelihood distance from reference is $(1+c^2\rho^4/4)^n-1\to0$ for either sign. Thus the display changes optimal bounded squared prediction by $o(1)$, by coupling to a display independent of the sign and using that $F(Y)$ approximates $S$ in second mean. For $u=e^{-2\pi/s}$ with $M/s\to0$ or $u=1$ the true loss collapses under the same control on $m e^{-c'n}$. A separate static copy has zero loss. This comparison is nonlocal and does not implement the Wilson law or a relativistic continuum field.

**Decision.** Keep (2) and the planted estimate (6) for arbitrary starts. Their contribution is to preserve a loss even on rare inputs, within the stated growth of $B$. The comparison above rules out using bounded one-link densities and gauge invariance alone for that conclusion throughout the growing range. Test the conditional spread of the actual Boolean posterior, or its common thermal ratio, against normalized slow inputs. No interacting total match, uniqueness, physical gap, general-group extension, independent review or formal verification follows.
