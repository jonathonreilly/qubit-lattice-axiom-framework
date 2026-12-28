# TG236. A single-period Wilson Gram test on the whole spectrum

28 December 2026 UTC. Working proof on the supplied isotropic four-dimensional pure SU(2) law. At the period of [GA30.5](activation30.md) one matrix tests both a log-heat ceiling and a polynomial upper on the second level relative to the first. The second test includes rare sectors. A successful estimate on Wilson at those periods remains open.

## 1. The true law and all levels

Use probability Haar, face cost $\beta(1-\operatorname{Tr}U_p/2)$, $\beta>0$, periodic spatial side $s\ge6$ even. Use $T$ with both spatial half weights and integrated time links, Perron value $\lambda$, $P$ its Markov conjugate in Perron units and $q_m=\|P^m|_{\mathbf1^\perp}\|$ at integer inverse spacing $m\ge1$. The strictly positive continuous kernel gives a simple Perron root and a Hilbert–Schmidt operator. The quaternion power series, gauge projection and half weights give positive semidefiniteness as in [SP235](shuffle235.md). At any integer $b\ge1$ put
$$
 Z_b=\operatorname{Tr}(T/\lambda)^{2b},\qquad
 \nu_b(dy)=\frac{T^{2b}(y,y)\,dy}{\operatorname{Tr} T^{2b}}.
$$
Read one row from each of $N$ independent ordinary Wilson circles of period $2b$. These rows $Y_i$ have law $\nu_b$ by integrating around the circle. Form
$$
 G_{ij}=\frac1N\frac{T^{2b}(Y_i,Y_j)}
 {\sqrt{T^{2b}(Y_i,Y_i)T^{2b}(Y_j,Y_j)}} .                          \tag{1}
$$
The marginalized arcs have the same length as the circle. For $w_y=T^b(y,\cdot)/\sqrt{T^{2b}(y,y)}$ in Haar row space,
$$
 \|w_y\|=1,\qquad C=E_{\nu_b}|w_y\rangle\langle w_y|
       =T^{2b}/\operatorname{Tr} T^{2b}.
$$
The thermal diagonal cancels the two normalizations before composition. The empirical second moment has the nonzero eigenvalues of (1). Write $\mu_j$ for the decreasing eigenvalues of $C$, starting at index zero, and $\widehat\mu_j$ for those of (1), padding by zeros. Then
$$
             \mu_0=1/Z_b,\qquad \mu_1/\mu_0=q_m^{2n}
                       \qquad (b=nm).                               \tag{2}
$$

Fix $B\ge1$, $0<x\le1/8$, $\alpha=x/B$, $0<h\le1/64$. No promise on $Z_b$ enters the following probability. With a sufficiently large absolute constant take
$$
 N=\left\lceil C_0 (\alpha h^2)^{-1}\log(2/(\alpha h^2))\right\rceil.
$$
With probability at least $7/8$ on this batch, simultaneously for every $j\ge0$,
$$
     |\widehat\mu_j-\mu_j|\le h(\mu_j+\alpha).                       \tag{3}
$$
Apply [AP233 (10)](pins233.md) to $z_y=(C+\alpha I)^{-1/2}w_y$. Only the second-moment part of that proof is needed. It uses independent draws, squared norm at most $1/\alpha$ and population second moment of operator norm at most one. These hold by functional calculus. The expected norm error $D$ on the transformed second moment satisfies $D\le C_1\sqrt{\log(2N)/(\alpha N)}\sqrt{1+D}$. Increasing $C_0$ gives $D\le h/8$. Markov, conjugation by $(C+\alpha I)^{1/2}$ and min–max give (3). The transformation costs no knowledge of $C$ in (1).

## 2. Finite decision with no heat promise

Use $h=1/64$. The computed symmetric array may use positive approximations to each arc in (1) with simultaneous absolute log error at most $\rho$, where $e^{2\rho}-1\le h x$. Denote its two largest eigenvalues by $\widetilde\mu_0,\widetilde\mu_1$. Accept when
$$
  \widetilde\mu_0\ge\frac{7}{8B},\qquad
  \widetilde\mu_1\le\tfrac54 x\widetilde\mu_0.                       \tag{4}
$$
On the event of (3),
$$
 \{Z_b\le B,\ \mu_1/\mu_0\le x\}
  \ \Longrightarrow\ (4)\ \Longrightarrow\
 \{Z_b\le5B/4,\ \mu_1/\mu_0\le2x\}.                                \tag{5}
$$
In particular an analytic lower strictly above $1/8$ on the probability of (4) with exact entries implies the right side deterministically. Conversely the left side yields probability at least $7/8$.

The entrywise absolute perturbation is at most $hxG$ since all entries are positive and the log errors cost at most $2\rho$. Testing on the componentwise absolute value of a unit vector gives operator error at most $h x\widehat\mu_0$, so this bounds each ordered eigenvalue error. Under the left side $\alpha\le x\mu_0$. Thus $\widetilde\mu_0\ge(1-4h)\mu_0$ and $\widetilde\mu_1\le(1+4h)x\mu_0$, giving (4). Conversely
$$
 \tfrac{7}{8B}\le(1+h)((1+h)\mu_0+h\alpha)
$$
forces $\mu_0\ge4/(5B)$. Now $\alpha\le2x\mu_0$, $\widehat\mu_0\le(1+3h)\mu_0$ and $\widetilde\mu_0\le1.07\mu_0$. Consequently
$$
 (1-h)\mu_1\le \tfrac54 x\widetilde\mu_0+h x\widehat\mu_0+h\alpha
                 \le 2(1-h)x\mu_0 .
$$
Thus log precision of order $x$ suffices for the decision even for enormous $B$. Any fixed common factor on all arc values cancels.

For failure probability $\zeta$, take a majority of $k$ independent batches for odd $k$ with $2^k(1/8)^{k/2}\le\zeta$. The bad event is that at least half the batches fail (3). One pays $kN$ independent circles and $kN(N+1)/2$ arc values, plus matrix operations. No efficiency of generating the laws or computing the arcs is asserted. Straight Haar rejection of a period $2b$ has mean proposals at most $\exp(24\beta b s^3)$ by counting faces. Any failure probability of the simultaneous arc tolerance must be added separately. The bound (3) concerns exact entries.

## 3. The physical period

At $L=s/m\to\infty$, $b=nm$ and $2n\sim C_*\log L$, take
$$
     \log B=L^{\delta+o(1)},\quad 0\le\delta<1,\qquad
     x=L^{-p},\quad p>0 .
$$
Only $O(BL^p\log(2BL^p))$ independent circles are needed per batch. The right side of (5) gives both [GA30.5](activation30.md) and
$$
 q_m^2\le(2L^{-p})^{1/n}=\exp(-2p/C_*+o(1)).                        \tag{6}
$$
Conversely $Z_b\le B$ and a finite-cylinder physical edge uniformly above $p/C_*$ by any fixed margin imply the left side of (5) eventually. The second level is an additional test. Log heat alone allows a hidden level of energy $L^{-2}$ at additive log price at most $\log 2$. A two-state reversible bit with transition $qI+(1-q)\mathbf1\pi$, $q=\exp(-g/m)$ and either stationary mass arbitrarily small has relative level $e^{-2ng}$, regardless of the mass. A product of independent bits with fixed $g>p/C_*$ passes the second test. An additional bit at $g=L^{-2}$ or a mode at $g=2\pi/L$ fails. A static bit would give a repeated top, outside finite Wilson positivity.

Equation (6) controls $\|P^{w+m}f\|^2/\|P^w f\|^2$ for every centered input and every integer wait with nonzero denominator. On the same sequence a common total, unselected strongly continuous match by fixed-time Grams and density would give a simple vacuum and physical edge at least $p/C_*$. This uses the single physical step $m$, without convergence of the matched observables at times growing like $\log L$. It needs no momentum reduction. A joint sequence does not by itself identify the spatial-first completion. A nonzero matched subspace does not supply totality. At $b=m$ the same argument controls the entire norm at that cutoff by using $B=M$ on the inputs of [RE216 (1)](rare216.md), since the diagonal is bounded by $M$. No successful uniform upper on the second level follows from the density bound.

## 4. When every circle misses a state

These are lower bounds for the sampled data in (1) on a class of finite positive symmetric transfers. They do not restrict methods supplied the full transfer or the unseen parts of the circles. Fix $B\ge2$, $0<x\le1/8$, $z=x/2$ and $k=1+\lfloor (B-1-4x)/z\rfloor$. Use one hidden site and $k$ ordinary sites with uniform unit vector $u$ on the latter. Take $0<d\le x^2$. For $y=x$ or $4x$ put $p_y=d/(1-y)$ and let
$$
 \psi_y=(\sqrt{p_y},\sqrt{1-p_y}\,u),\qquad
 v_y=(\sqrt{1-p_y},-\sqrt{p_y}\,u).
$$
Take the transfer on counting measure with eigenvectors $\psi_y,v_y$ of eigenvalues $1,y^{1/(2b)}$ and remaining eigenvalue $z^{1/(2b)}$ on their orthogonal complement. It is strictly positive entrywise. The cross entries have factor $1-y^{1/(2b)}$, and the ordinary block is $z^{1/(2b)}I$ plus a positive multiple of $uu^*$, since $1-p_y+p_y y^{1/(2b)}>z^{1/(2b)}$. Its power $2b$ has ordinary block
$$
                 zI+(1-d-z)uu^*,
$$
identical in both models, and hidden diagonal $d+y$. The traces $1+y+(k-1)z$ lie in $[B/2,B]$. Thus the first model satisfies the left side of (5) and the second violates the right side. Conditional on missing the hidden site the rows are uniform ordinary labels and even their raw arc entries agree. The miss probability in each model is at least $1-10Nx/B$. If $N\le B/(40x)$, both probabilities are at least $3/4$. Every decision using just these rows and entries then has error at least $3/8$ in one model, by summing the two errors on the common conditional law. The scale $B/x$ is necessary up to logarithms in this experiment. The vacuum mass $p_y$ can be arbitrarily smaller than the thermal mass of the hidden site.

Even the logarithm is needed for the simultaneous claim (3) in general. Use $D\ge3$ uniform sites with transfer eigenvalue one on the constant and $x^{1/(2b)}$ on every centered vector. Then $B=Z_b=1+(D-1)x$, the thermal law is uniform, and missing a site forces the sample Gram to have rank below $D$, contrary to (3) at $\mu_{D-1}=\alpha$. The number missing has mean $D(1-1/D)^N$ and variance at most its mean by nonpositive pair covariances. At $N\le(D/2)\log D$ the mean diverges and the probability of missing a site tends to one. Here $D$ can be comparable to $B/x$, for example at $Dx\ge2$.

## 5. Comparisons and decision

The transformed second moment follows [Francis Bach, On the Equivalence between Kernel Quadrature Rules and Random Feature Expansions, Appendix B.1, pp. 32–33](https://jmlr.csail.mit.edu/papers/volume18/15-178/15-178.pdf#page=32). His proof centers independent rank-one operators after regularization on both sides, controls their size by the maximal transformed feature norm squared and uses a dimension-independent Bernstein inequality. Here unit features give the direct bound $1/\alpha$ and AP233 (10) supplies the estimate instead. [GA30](activation30.md) and [SP235](shuffle235.md) use other experiments. Default branch and open PR searches for Wilson thermal Gram Nyström, Wilson period eigenvalue ratio sampling and Wilson sampling matrix spectral approximation returned no corresponding hits. No novelty claim.

[Exact finite checks](gram236.py) test the population diagonal, missed-level construction, rank failure and perturbation constants. Same-family work only. Test (4) on the true law at the stated period. There is no proof of this joint estimate, unique vacuum or total interacting match.
