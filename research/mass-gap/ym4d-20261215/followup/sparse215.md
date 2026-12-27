# SR215. Only the binned faces of physical space-time boxes

27 December 2026 UTC. Working estimates for the isotropic four-dimensional pure Wilson SU(2) cylinder with probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$. There are two results. On the **entire** time line a single sparse display gives a relative loss comparison independent of spatial volume. On a **finite passage** it gives a full heat comparison with a small error at logarithmic physical period. Both retain arbitrarily rare signals. The actual decay on the displayed variables remains open.

## 1. What is read

Let $P$ be the positive stationary row transfer with both spatial half weights, all time links, true Perron division and ground-state conjugation, with marginal $\mu$. Use the whole row space, $X_t$ the row at time $t$, spatial volume $V=s^3$. Choose an integer $R\ge2$, $s\ge4R$. Tile time in steps of $R$ with a grid plane at zero. Tile each spatial circle by integer intervals of lengths in $[R,2R]$ by distributing the remainder. Every link lying in a grid hyperplane is a wall link, all others are private to one four-dimensional cell. Every plaquette with any private links has them in just one cell. Indeed the unit square lies in a closed cell, and shared faces contain only wall links.

Choose $0<\alpha\le1/3$ and chord diameter
$$
 d=\frac{c\alpha}{(1+\beta)R^{3/2}}
$$
with sufficiently small absolute $c$. Display **only** the bin of each wall link. Use the same rule on all links, with inversion permuting bins up to Haar null sets. Refine the separated net rule in [BN215 §1](bins215.md) by its inverse. Each original cell meets only a bounded number of inverted cells by separation, so $O(d^{-3})$ positive-mass bins suffice. The deterministic grid is fixed before sampling. Over complete periods of the grid the reading costs at most
$$
       C\frac{\log(2+(1+\beta)R^{3/2}/\alpha)}{R}                   \tag{1}
$$
bits per space-time site, also on a finite passage of $j\ge1$ complete time cells including its two spatial ends. This counts stored labels, without claiming that sampling, evaluating a posterior or estimating a heat is cheap.

Let $t=jR$, and write $Y$ for either all displayed times ($\infty$) or just $[0,t]$ ($0$), retaining links with both endpoints inside. Define the pair kernel $B_j$ against $\mu$ by
$$
  \langle f,B_j g\rangle =
 E\big[\overline{E[f(X_0)\mid Y]}\ E[g(X_t)\mid Y]\big].
$$
Thus the two row samples are from **independent histories given the same display**. $B_j$ preserves the constant and is a selfadjoint Markov contraction by reversal, since the partition respects inversion. Positive semidefiniteness is not assumed. The two claims are
$$
 \boxed{\quad
 (1-\xi_j)(I-P^t)\preceq I-B_j^\infty\preceq(1+\xi_j)(I-P^t),
 \qquad \xi_j=\alpha^j/(1-\alpha) .\quad}                          \tag{2}
$$
and, for **both** display choices, almost everywhere against $\mu^2$,
$$
 \boxed{\quad e^{-q_j}P^t(x,y)\le B_j(x,y)\le e^{q_j}P^t(x,y),
 \qquad q_j=C V\alpha^j .\quad}                                   \tag{3}
$$
The order in (2) is quadratic, that in (3) is pointwise. In particular for the finite display
$$
   e^{-2q_j}\operatorname{Tr}P^{2t}
     \le 1+\|B^0_{j,\rm c}\|_{\rm HS}^2
     \le e^{2q_j}\operatorname{Tr}P^{2t}.                           \tag{4}
$$
Here and below remove just the constant. There is no assumed condition on the density of a rare row pair.

## 2. A uniform bound inside the cells and bins

At fixed display treat each wall link as a site of weight one and all the private links in one cell as a **single** site of weight $R^{3/2}$. Denote these weights by $w_i$. Two sites are adjacent if they share a plaquette. There is no adjacency between private sites. Each wall site has bounded degree, each private site at most $C R^3$ neighbors by its surface. For any two sites a mixed log difference has modulus at most $12\beta d$. Indeed vary the wall link over its bin in each of the two environments. The six affected half traces are 1-Lipschitz in that link. This works also with all other links of the cell changing at once. The oscillation gives a total variation influence at most $b_0=e^{12\beta d}-1$ per neighbor, for either site conditional, including a whole cell given its walls. Thus
$$
                  \sum_{l\sim i} b_0 w_l\le\alpha w_i.              \tag{5}
$$
All statements hold with any additional **whole sites** pinned at values respecting the display.

For clarity use the conditional coupling of [BN215 §2](bins215.md) with disagreement probabilities divided by $w_i$. A single resampling gives a new divided probability at most $\alpha$ times the largest previous divided neighbor probability. On any finite graph with two boundary specifications differing on a set $D$ of pins, couple sweeps starting in the respective Gibbs laws. After $l$ sweeps the disagreement at $i$ is at most $w_i\alpha^{\min(l,\operatorname{dist}(i,D))}$. This follows by induction through each sweep since no neighbor has distance smaller by more than one. Empty $D$ has infinite distance. These inequalities suffice for expectation differences by taking arbitrarily many sweeps. Distances may be taken in the original graph even if some sites are fixed identically. No union bound over the volume is needed for one site's marginal.

For the all-time display, the maximal correlation of one entire grid row against its full complement, conditional on that display, is at most $\alpha$. Indeed on finite unions of sites the alternating two-block proof of BN215 applies verbatim with the divided probabilities. They start at most one. After $2l$ block draws with $2l$ internal sweeps per draw, each row-link disagreement is at most $\alpha^{2l}$ since its weight is one. The spectral bound follows before taking limits. Let the time ends recede with all bins fixed. Finite marginals lose dependence on distant pins by (5) and the preceding distance estimate, so the conditional inequality passes to all local tests and then by density to the infinite law. The full conditional law has the required local Gibbs specifications by disintegration. This step does **not** discard unknown stationary boundary factors in the law given a finite display.

## 3. Loss on one common display

Given the all-time display, the rows on the time grid are a generally inhomogeneous Markov chain. Conditional on a row, the original past and future are independent and the bin conditions on either side are separately measurable there. The condition on the row itself is then redundant. Conditional expectation from one grid row to the next preserves conditional centering, and each centered norm is at most $\alpha$ by §2. The product has norm at most $\alpha^j$.

Write $D(f)=E\operatorname{Var}(f(X_0)\mid Y)$. The integrated residual covariance is bounded by
$$
      |\langle f,(P^t-B_j^\infty)f\rangle|\le\alpha^j D(f).
$$
This uses Cauchy and stationarity under grid shifts. At $j=1$, $\langle f,B_1^\infty f\rangle\le\|f\|^2-D(f)$ by the same stationarity. Consequently
$$
  (1-\alpha) D(f)\le\langle f,(I-P^R)f\rangle
                       \le\langle f,(I-P^t)f\rangle ,
$$
using positivity of the original transfer. This proves (2) without charging the probability of any favorable display.

## 4. A finite bridge, with its exterior left intact

Condition on the bins in $[0,t]$. For fixed end rows in the specified bins the interior has exactly the binned Gibbs law. Given the all-time display the same is true, because the two exterior factors depend separately on the respective end rows. At fixed parameters all these densities are strictly positive on the allowed rectangles up to null sets. One may also see this by conditioning first on the two neighboring exterior rows and links. At fixed side the finite number of faces touching either end has bounded action, so integrating any compatible exterior does not create further holes. The exterior laws given the two end rows factor by the original Markov property, also for infinite displays by disintegration.

Consider the interior partition $H(x,y)$ including the temporal couplings. Arbitrary positive factors of just one end cancel from the following odds. Change a **single** link of $x$ within its bin to get $x'$. Then $H(x',y)/H(x,y)$ is an expectation of a weight ratio $F$ in $[e^{-6\beta d},e^{6\beta d}]$ under the pinned interior law. Changing an adjacent site changes $F$ by at most $e^{6\beta d} b_0$. The link in question shares no plaquette directly with $y$ since $R\ge2$. Compare to the same expectation when $y$ is changed within its bins to $y'$, with $x$ held fixed. Every graph site spans time at most $R$, and more precisely each site can be assigned the time of its initial grid plane for a private cell, or the time of its lower endpoint for a wall link. Adjacent assigned times differ by at most $R$. Thus the changed link has graph distance at least $j$ from the changed pins and each of its neighbors has distance at least $j-1$. By the coupling and (5) the two expectations differ by at most
$$
           e^{6\beta d} b_0\sum_{l\sim i} w_l\alpha^{j-1}
                      \le e^{6\beta d}\alpha^j .
$$
Taking logs costs at most $e^{6\beta d}$. Sum over the $3V$ single changes taking an arbitrary row to a second one within the same bins. This bounds the absolute log cross ratio of the joint conditional density by $q_j$. Integrating the crossed-product inequalities in the two primed variables compares the density with the product of its own two conditional marginals within $e^{\pm q_j}$. Average over the **actual** displays to obtain (3). Squaring and integrating gives (4). Replacing the bins by independently sampled ones at the two ends does not implement this identity.

## 5. Physical scales and what would refute the test

Take $R=m$ at integer inverse spacing $m$, or round with $R/m\to1$. At $\beta\asymp\log m$, $\alpha=m^{-1}$ for large $m$, (1) is $O(\log m/m)$. At $j=1$ the relative error in the physical loss tends to zero uniformly in $s$. The infimum of the centered Rayleigh quotient of $I-B_1^\infty$ is between the two multiples in (2) of $1-\|P_{\rm c}^R\|$. A positive common lower on the former suffices. For example use the symmetric pair's cut bound proved by layer cake in [FL215 §3](flags215.md) for all events of one row. This uses the top quadratic return, not the absolute size of any negative eigenvalue. There is no loss of an already tiny gap to an additive tolerance.

For $L=s/m$, $2jR\sim C_*m\log L$, one has $q_j\le L^{-J}$ eventually for **any fixed** $J$ at every sufficiently large $m$, by taking the spatial limit first. Thus it suffices in (4) to establish $\|B^0_{j,\rm c}\|_{\rm HS}^2\le L^{-\gamma+o(1)}$ for any common $\gamma>0$, choosing $J>\gamma$. This gives $\limsup_m\limsup_{s\to\infty}\|P_{\rm c}^{\lceil um\rceil}\|\le e^{-\gamma u/C_*}$ for every $u>0$, covering the entire complement after arbitrary waits. The [GA30](activation30.md#limits-and-discrimination) log test retains its separate hypotheses.

For a bounded signed pairing with readings of modulus at most one, take a new independent display per trial and independent conditional fills for the two readings. The variance per trial is at most one. To estimate a squared conditional mean one must reuse one display in both draws. A mean of $\lceil1/(\eta^2\zeta)\rceil$ independent trial products suffices for absolute tolerance $\eta$ with failure probability $\zeta$ by Chebyshev. This says nothing about exact sampling, the entire heat or a uniform cut certificate. For two squared-norm factors computed by overlapping histories, independence must be specified again.

**Controls.** For a massive sign of physical energy $u>0$ with exact sign displayed, the one-period contribution to centered heat is $L^{-C_*u+o(1)}$ and the fixed physical loss stays positive. A displayed sign of energy $L^{-2}$ forces both decisive estimates to fail, regardless of its stationary mass in $(0,1)$. Omitting this degree of freedom invalidates the conditional maximal correlation premise. For a massless Bose cube with the zero oscillator omitted, the $\gtrsim(L/\log L)^3$ oscillators of energy $\le 1/(C_*\log L)$ contribute a positive constant each to log heat. Any comparison satisfying (4) must fail even the proposed logarithmic upper on that cube. These are controls on the logical transfer of bounds.


## 6. A cut involving only label events and one shared row

There is a direct test of the remaining loss with no separated row-pair sampling. Use the all-time sparse display. On it choose with probability $1/2$ a shift by one grid time with either direction equally likely. Otherwise, conditional on its true row $X_0$, draw an independent stationary history through the same row and keep its display. In the latter operation the row itself is first distributed conditionally given the initial display. This defines a reversible transition $L_0$ under the stationary display law. For simulation of the pair one may instead start with the true stationary row and generate both conditional histories independently. Denote centered infima of the Rayleigh quotients of $I-L_0,I-P^R$ by $\lambda_0,\lambda$ and put $K=(1-\alpha)^{-1}$. Then
$$
        \frac{2\lambda_0}{1+K+2K\lambda_0}\le\lambda\le8\lambda_0 .     \tag{6}
$$
Indeed write $D=E\operatorname{Var}(G(Y)\mid X_0)$ and $S=E|G(Y)-G(\tau_R Y)|^2/2$ for a centered unit label test. Its energy is $(D+S)/2$. For $u(X_0)=E[G(Y)\mid X_0]$ stationarity and the triangle inequality give
$$
 \lambda(1-D)\le E|u(X_0)-u(X_R)|^2/2
              \le(\sqrt{2D}+\sqrt S)^2\le3(D+S).
$$
Use $\lambda\le1$ and take the infimum. Conversely take a centered unit row test $f$ of energy $d_f$ under $I-P^R$. For $G=E[f(X_0)\mid Y]$ we have $\|G\|^2\ge1-Kd_f$ and $D\le Kd_f$ by §3 and best prediction from the row. Also $S\le d_f$ since both shifted predictions condition on the same complete display. This proves (6), including when $1-Kd_f$ is nonpositive.

By [FL215 §3](flags215.md) the uniform physical test is now to prove that for **every finite cylinder event** of sparse displays with mass in $(0,1/2]$, the sum of its one-shift and shared-row escape flows is at least a common positive fraction of the mass. Approximation in probability and taking complements extend this to all events. Either term alone can fail. On an exactly displayed stationary sign the current sign never changes in the shared-row draw, and a sign with very small energy also rarely changes on a shift. Conversely even for iid signs the sign of an odd long-window sum changes rarely on a shift, since a change requires the old sum to be within two of zero and this has probability $O(n^{-1/2})$ by the binomial formula for length $n$. This explains why the two operations have different roles.

**Decision.** The sparse walls now require finitely many symbols and have vanishing bit density along logarithmic running. Small posterior correlation only prices the part **lost** by the display. Attack the surviving change of a conditional prediction under a shift by one full grid time, or the absolute excess in (4). A proof based just on counting the possible wall values would also admit a persistent hidden sign. Matching, the full vacuum and the physical gap remain open. [Finite checks](sparse215.py) test weighted coupling constants, the bridge odds and relative loss.
