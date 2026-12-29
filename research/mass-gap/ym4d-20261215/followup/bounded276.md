# AB276. A bounded comparison on the unmodified time law

29 December 2026 UTC. Alternative to [CA276](critic276.md), on its hypotheses and notation. [Finite checks](bounded276.py). No empirical or phase assumption.

## 1. Keep the clock of LT275

Let $\mu=p\otimes p$. Use MD275's original common clock with scale $\tau=\eta\sqrt{M/n}$ in the identity case, $\tau=\eta M$ in the longer case, $\eta=10^{-8}$. In the lifted case take $\lfloor\eta M W/\ell\rfloor$ steps, $\ell=2r+1$, with the same relative clock $W$. Only $0\le W\le1$ and $\Pr(W\le t)\ge\sqrt t$ for $0\le t\le1$ are needed. There is no additional atom for the evolution. Write $k$ for this output density relative to $\mu$ and $h^2$ for the original one. Set $\gamma=1/3$ in the identity case and $2/3$ otherwise. Define
$$
 B=\int h^2(1+\log^+ h^2)^{-\gamma}\,d\mu,\qquad A=\int\sqrt k\,d\mu .
$$
Use the value zero for the integrand at $h=0$. The following is a sufficient test at the same period count as CA276:
$$
             \boxed{20(1-A)\le B.}                                      \tag{1}
$$
It is a single affinity threshold $20/21$ on a tagged space. Both laws sample branch one with probability $20/21$. There compare $k\,d\mu$ and $\mu$. Otherwise both sample $h^2\,d\mu$. In that branch append a zero bit on one law, and on the other a bit that is zero with probability $(1+\log^+ h^2)^{-2\gamma}$. The affinity is exactly $(20 A+B)/21$. This uses the original density as well as the evolved one. There is no family of likelihood tail tests, or a need to estimate an exponentially small affinity to relative precision. To estimate $A$ use $2\sqrt k/(1+k)$ under the equal mixture of $k\,d\mu$ and $\mu$, a reading in $[0,1]$. Both readings still require density evaluation and exact sampling.

With $G=G_j$, $q$ as in CA276, write $\phi=E e^{-4qW}$ or $\phi=E e^{-4D\lfloor\eta M W/\ell\rfloor}$ for the lift. The same Minkowski argument gives
$$
 \frac{1}{3\sqrt{1+4q}}\le\phi\le\langle h,\sqrt k\rangle^2.
$$
For the first inequality keep $W\le1/(1+4q)$. At a success $A\ge c=19/20$. As in CA276 the two scalar projections for $G\ge L=.105$ imply
$$
 4q\ge1-\phi\ge
       (c\sqrt{1-e^{-G}}-\sqrt{1-c^2}\,e^{-G/2})^2.
$$
Thus $q\ge1/500000$ for $G\ge L$ and $q\ge1/20$ for $G\ge1$, using $e^{-L/2}<.949$, $e^{-1/2}<.61$.

For $G\ge1$, split at $h^2=e^{G/2}$ and use $\int h\le e^{-G/2}$ to get
$$
 B\le e^{-G/4}+(1+G/2)^{-\gamma}\le4G^{-\gamma}.
$$
Here $G e^{-G/4}\le4/e<2$. Thus
$$
 \sqrt\phi\le\int h\,d\mu+\|\sqrt k-1\|_2
 \le e^{-G/2}+\sqrt{B/10}\le2 G^{-\gamma/2}.
$$
Consequently $1+4q\ge G^{2\gamma}/144$. For $G^{2\gamma}\ge288$ this implies $q\ge G^{2\gamma}/1152$, and below that threshold use $q\ge1/20$. Hence throughout $G\ge1$, $q\ge G^{2\gamma}/6000$.

Use the disjoint intervals and bins of CA276. In $[b,2b)$, $b\ge1$, each success charges an average decrement at least $b^{4/3}/(6000^2\eta^2 M)$ or $b^{4/3}/(6000\eta M)$ respectively. In the lifted version the probability of zero steps implies $\ell\le\eta M\min(1,16b^{-4/3})$ and $\ell\le\eta M$ below one. Thus the first intervals there together cost at most $28\eta M$. For the continuous columns they cost $O(\log s)$ as before. The rest number at most
$$
    M\eta^2(500000^2+5\cdot6000^2)
    \quad\text{or}\quad M\eta(500000+5\cdot6000),
$$
using $\sum_{i\ge0}2^{-i/3}<5$. Both totals are eventually below $M/32$. Thus (1) on $M/32$ periods forces $G_M<L$ as in CA276.

## 2. The difference from the critical probability

The copied $N$-label example now has $B=(1+\log N)^{-\gamma}$. For surviving copy probability $w=b(1+\log N)^{-\gamma}$, $b>0$ fixed, (4) of CA276 gives $1-A\sim w/2$. Hence (1) passes for $b<1/10$ and fails for $b>1/10$. The same surviving fraction in the second branch of CA276 fails (3) there for every $b>0$. This polynomial tolerance is a real change. It is bought by using a separate reading of the original density.

The massless tests fail since (1) implies $A\ge19/20$. In the massive scalar example at large fixed aspect the original information tends uniformly to zero in the two limits of LT275 §2. Then $A\to1$ and $\int h\,d\mu\to1$ by Jensen and data processing. Consequently $B\to1$ by convergence of $h$ to one in second norm and $h^2$ to one in first norm, so (1) passes. The original heat, Wilson upper, matched interacting construction, unselected vacuum and physical edge remain open. Test (1) when the exponential price of CA276 (3) is prohibitive.

## 3. The single random anchor of AR276

Keep exactly [AR276 §2](anchor276.md)'s one-block experiment. In (1) replace $B$ by
$$
 B_*=\int h^2[1+\log(1+\log^+ h^2)]^{-1/2}\,d\mu .
$$
Use the square of the same weight in the tagged bit. Since $B_*\le1$, leave the three low ranges of AR276 unchanged. On $y\le G<2y$, $y=2^i\ge4096$, splitting as above gives $B_*\le e^{-G/4}+1/\sqrt{1+\log(1+G/2)}\le2/\sqrt{\log y}$. For $u=\tau/y^2$ and $\Delta=G_{j-b(u)}-G_j$, Minkowski in the common clock and AR276 (1) give
$$
 \frac{e^{-4\Delta}}{\sqrt{1+2\log y}}
 \le \langle h,\sqrt k\rangle^2
 \le 2e^{-G}+B_*/5\le2e^{-y}+\frac{2}{5\sqrt{\log y}}.
$$
The upper times $\sqrt{1+2\log y}$ is below $.6$ at $4096$ and decreases thereafter. Indeed $\log y>8$ gives a bound $.001+.4\sqrt{2+1/8}<.6$. Thus $\Delta\ge1/10$ and the unchanged count proves AR276 (4). The logarithmic calibration replaces every tail test there with one extra bounded reading on the untreated display pair. The same scalar and stationary visibility controls apply. On the copied labels the tolerated surviving fraction now has order $1/\sqrt{\log(1+\log N)}$.

## 4. A failed simplification at fixed physical aspect

Requiring the first selected affinity to tend to one as the mesh is removed, even if later ones need only exceed $19/20$, fails for every fixed positive physical mass in the following comparisons. This matters for proposed replacements of the calibration by a deterministic tolerance depending on the rank of the period.

First take the symmetric sign transfer with eigenvalues $1,r$, $r=e^{-b/m}$ for a fixed $b>0$, split at both displays by its positive half power. Write $f(z)=z$ for a displayed sign. A row sign $Y$ at distance $a$ outward from an endpoint has correlation
$$
 E[f(z)Y]=\frac{r^{a+1/2}+r^{j-a-1/2}}{1+r^j}\ge r^{a+1/2}
$$
by the two paths. Conditional on an AR276 time, the compressed transition $C_t$ on displays satisfies $\langle f,C_t f\rangle\ge r^\tau$ by projection onto the anchor since $2a+1\le\tau$. This holds also for zero steps. The original joint correlation is $2r^{j/2}/(1+r^j)$. The two sides move independently given time, so the final correlation $c_1$ is at least $r^{M/2+2\tau}$. Hence
$$
 1-A=1-\frac{\sqrt{1+c_1}+\sqrt{1-c_1}}2\ge r^{M+4\tau}/8 .
$$
The right side has a positive limit at each fixed $M/m\to A_0>0$.

Now use the full massive scalar of LT275 with mass $\lambda/m$, $\lambda>0$. Take a normalized displayed unit-momentum mode $f=z_i/\sqrt v$ and lattice frequency $\omega$ so $M\omega\to\sqrt{\pi^2+\lambda^2 A_0^2}$. With LT275's covariance $C_a$, its correlation to the same mode of the anchor obeys
$$
 \frac{C_a+C_{a+1}}{\sqrt{vC_0}}\ge e^{-(a+1/2)\omega}.
$$
Indeed $C_a/C_0\ge e^{-a\omega}$ and $v/C_0=4\cosh^2(\omega/2)$. Thus $\langle f,C_t f\rangle\ge e^{-\tau\omega}$. The original joint law defines a positive semidefinite conditional expectation operator with eigenfunction $f$ of eigenvalue $\operatorname{sech}(j\omega/2)$. Gaussian regression gives the eigenfunction. Positivity follows by generating each pair of normalized modes of correlation $\rho\ge0$ from a common standard normal multiplied by $\sqrt\rho$ and independent noises of variance $1-\rho$. Decompose $C_t f$ along $f$ before applying that operator. The final correlation is at least $\operatorname{sech}(M\omega/2)e^{-2\tau\omega}$ even when the blocks mix modes. In LT275's Cauchy test the product of the two squared readings has expectation at most three by the marginal fourth moments. It follows that
$$
                    1-A\ge \operatorname{sech}^2(M\omega/2)e^{-4\tau\omega}/16 .
$$
This is again bounded away from zero at every fixed aspect. Neither example disproves a sufficient implication with such an early tolerance. They rule it out as a test passed by these massive controls.

In contrast, the same scalar family passes (1) with $B_*$ when the **fixed** aspect is sufficiently large. Under LT275 §2's information bound the total variation $\delta$ of $h^2\,d\mu$ from $\mu$ tends uniformly to zero in the mesh limit followed by large aspect, since $\int h\to1$ and $\int |h^2-1|\le2\|h-1\|_2$. For any $\epsilon>0$ the original probability of $|h^2-1|>\epsilon$ is at most $\delta+2\delta/\epsilon$. On the complement the bounded integrand weight in $B_*$ tends uniformly to one as $\epsilon\downarrow0$. Thus $B_*\to1$, while $A\to1$ by data processing. This gives a strict margin at large fixed aspect without forcing either limit to equal one at any single finite aspect.

**Decision.** Test AR276 with $20(1-A)\le B_*$ using both full densities. Drop the deterministic vanishing tolerance by rank. The actual Wilson comparison and all physical conclusions remain open.
