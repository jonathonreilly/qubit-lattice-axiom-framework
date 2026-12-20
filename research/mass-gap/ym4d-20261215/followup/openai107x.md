# DS107x. A positive finite comparison for every Wilson level

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensor lane, same-family research draft. Independent checks open. Pure isotropic four-dimensional Wilson SU(2), probability Haar, plaquette cost $\beta h=\beta(1-\operatorname{ReTr}U/2)$, $\beta\ge2$, periodic spatial side $n\ge4$, $V=n^3$. No measured, arithmetic or framework premise. Use infinite stationary time first at each cutoff. The optional long-time corollary uses [TP104](theta104power.md) with all the inputs of [TL104](theta104.md).

## 1. A comparison without stationary data

Let $T$ be the symmetric transfer with both spatial half weights and temporal Haar integration. Put $\lambda=\|T\|$, $R=T/\lambda$, $1=r_0>r_1\ge\cdots\ge0$ for $R$ on the full slice. Gauge averaging is an orthogonal projection commuting with the raw transfer, whose crossing kernel is positive semidefinite by the exponential series for a dot product. Thus the singular values give the physical spectrum padded by zeros. Strict kernel positivity gives the simple top. All norms below are on raw Haar spaces unless specified.

For each $t\ge2$ there is a sum $T^{[t]}=A B^*$ of at most
$$
             m\le \beta^{9/2}\exp[C(V+t)]                         \tag{1}
$$
nonnegative rank-one kernels, $0\le T^{[t]}\le T$ pointwise, with
$$
 \|T-T^{[t]}\|\le \lambda e^{-t}.
$$
The columns of $A,B$ are specified below. Form the two finite Gram matrices $U=A^*A,\ W=B^*B$. Write $s_i$ for the decreasing square roots of the eigenvalues of $U^{1/2}WU^{1/2}$, padded by zeros, and $z_i=s_i/s_0$. This uses only one-step data and its own normalization. Then
$$
 \sup_i |r_i-z_i|\le 2e^{-t},\qquad
 \left|(1-r_1^j)-(1-z_1^j)\right|
 \le 2 e^{-t}j\,\max(r_1,z_1)^{j-1}\quad(j\ge1).                  \tag{2}
$$
Indeed the $s_i$ are the singular values of $T^{[t]}$, by the polar decompositions. Minimax gives $|s_i/\lambda-r_i|\le e^{-t}$ and comparing $s_i/s_0$ with $s_i/\lambda$ costs at most another $e^{-t}$. Nonsymmetry of $T^{[t]}$ is permitted. We do not iterate its transition or assert that it has the Wilson vacuum.

This spends $O(V+t+\log\beta)$ nats for the factor index. Separate fine bins on every link would also charge $V\log\beta$. [H19](heat19.md) used complex shifts and a representation cutoff. [RC104 (2)](cubature104.md) gives a relative rule using exact vacuum and propagator values. Here the propagated error is additive, with a relative consequence in §4. Two choices matter. Charge the **sum** of the local depths. Encode the next spatial link relative to the three already recorded links of a plaquette.

## 2. Coordinates and weights

On a periodic $d$-rectangle of $N$ vertices, lengths at least two, set a tree to identity by the unique gauge equal to one at its root. In these coordinates $d$ seed links and $(d-1)N+1-d$ other links remain. The latter can be ordered with one distinct plaquette each whose other three links are earlier, seeds or tree. For $d=1$ take the path tree and its wrap seed. In higher dimension take every nonwrapping first-direction link and the recursive tree in the base layer, a spanning tree. Solve the base layer recursively. Propagate the transverse links in order through all other layers using first-direction plaquettes. The first-direction wrap at the base root is the new seed. Propagate these wraps along the base tree using wrap plaquettes. This includes a length-two time direction, which has two separate directed links per line. The tree gauges, seeds and chosen face holonomies in this gauge are independent probability Haar under reference measure, by successive left or right translations and inversion. This is the triangular construction in [RC55 §3](rare55.md).

Put $w=\beta^{-3/2}$. The four-dimensional partition function on $N$ sites satisfies
$$
 Z(\beta)\ge e^{-CN}w^{3N+1},\qquad Z(\beta/2)\le e^{CN}w^{3N-3}.
$$
For the lower bound put the $3N+1$ free links in a chord ball of radius $1/\sqrt\beta$ after gauging, which costs at most $C$ in action per face. For the upper keep only the chosen faces. A Haar cap of radius $u\le1$ has mass comparable to $u^3$ by the angular density $2\sin^2\theta/\pi$, so the integral of $\exp(-c\beta h)$ is at most $C_c w$ for fixed $c>0$. With $N=bV$ take $b$th roots at even $b\to\infty$ at fixed cutoff. At $b=2$ use Hilbert–Schmidt norms. Thus
$$
 e^{-CV}w^{3V}\le\lambda,\qquad
 \|T_{\beta/2}\|/\lambda\le e^{CV},\qquad
 \operatorname{Tr}R^2\le e^{CV}w^{-3}.                             \tag{3}
$$
Here $T_{\beta/2}$ has all couplings halved, including the spatial halves. For explicit constants one may take $Z(\beta)\ge e^{-48N}(w/12)^{3N+1}$ by the geodesic cap of radius $1/\sqrt\beta$ (use $\sin\theta\ge2\theta/\pi$) and $Z(\beta/2)\le(3w)^{3N-3}$ by integrating the density $2\sqrt{h(2-h)}/\pi$ against $e^{-\beta h/2}$. Hence (3) allows $e^{59V}$ for the middle ratio and $e^{118V}w^{-3}$ for the trace upper. No short-period approximation to the physical vacuum enters.

## 3. Positive factorization, truncation and counting

Write $S(x)=\sum_{p\ {\rm spatial}}h_p(x)$. Gauge the left row $x$ to the above three-dimensional tree, denoting its links by $u_e$. Absorb this gauge into the temporal Haar variables so that the right links in this frame are $v_e=g_i y_e g_k^{-1}$ for $e=(i,k)$. The crossing integrand is
$$
 \exp[-\beta(S(x)+S(y))/2]\prod_e K(u_e,v_e),\qquad
 K(u,v)=\exp[-\beta|u-v|^2/2].
$$
One common $g$ is integrated for all edges. For tree links retain $K(1,v_e)$ exactly.

Use nested half-open dyadic cubes in $\mathbb R^4$ of side $2^{-d}/(2\sqrt\beta)$ for $d=0,1,\ldots$. For a cube $Q$ let $k_Q(v)$ be the minimum of $K(a,v)$ over its closure, extending the formula to ambient $a$. It is computed on the corners. Put $b_Q=k_Q-k_{\rm parent}$, taking the parent contribution zero at depth zero. Then
$$
             K(u,v)=\sum_{d\ge0}\sum_{Q:\,{\rm depth}=d}
                              \mathbf1_Q(u)b_Q(v).
$$
The terms are nonnegative and telescope by continuity. Multiply over all nontree links. A label $\ell$ is the list of cubes and their depths. Its two factors are
$$
 A_\ell(x)=e^{-\beta S(x)/2}\prod_{e\ {\rm off\ tree}}\mathbf1_{Q_e}(u_e),
\quad
 B_\ell(y)=e^{-\beta S(y)/2}\int
   \prod_{e\ {\rm tree}}K(1,v_e)\prod_{e\ {\rm off\ tree}} b_{Q_e}(v_e)\,dg .
$$
Keeping all labels is exact by monotone convergence. The left gauge can depend on $x$ because the change of temporal variables preserves Haar conditionally on each pair. The right factor has no remaining left-row variable.

Retain only cubes meeting the sphere. Let $q_e$ be the radially normalized center, and $q_e=1$ on tree edges. This gives $|q_e-u_e|\le2^{1-d_e}/\sqrt\beta$ on each cell. Let $\mathcal P$ be the $2V-2$ triangular faces. Accept a label exactly when
$$
 J(\ell):=\sum_e d_e+\beta\sum_{p\in\mathcal P}h_p(q)\le H,          \tag{4}
$$
where tree depths are zero. Use $H=640V+8t$.

**Price of discarding a label.** Given $u,v$, independently choose each depth $D$ with probability $b_{Q_D(u)}(v)/K(u,v)$. This is the conditional distribution on that actual crossing. It gives
$$
 \Pr(D>d\mid u,v)=1-k_{Q_d(u)}(v)/K(u,v)
        \le 2^{-d}(\sqrt\beta |u-v|+1).
$$
Use the maximum distance to a corner and $1-e^{-z}\le z$. Therefore for fixed $0<c<(\log 2)/2$,
$E e^{cD}\le C(1+\sqrt\beta|u-v|)\le C' e^{\beta|u-v|^2/4}$.
By the triangle inequality for quaternion products and bounded incidence,
$\beta\sum_{\mathcal P}h_p(q)\le 2\beta S(x)+CV$.
More explicitly, the last additive cost is at most $128V$ by the chord error $8/\sqrt\beta$ per plaquette. At $c=1/8$, writing $s=\sqrt\beta|u-v|$, the depth tail gives
$E e^{cD}\le 1+(e^c-1)(s+1)/(1-e^c/2)\le 2e^{s^2/4}$, using $s e^{-s^2/4}\le1$. Thus the conditional exponential moment of $J$ is bounded by
$$
 e^{19V}\exp\left\{\frac{\beta}{4}
       \left(S(x)+S(y)+\sum_e|u_e-v_e|^2\right)\right\}.
$$
Thus $0\le T-T^{[t]}\le e^{19V-H/8}T_{\beta/2}$ pointwise. Test on absolute values on both sides and use (3). This proves the operator estimate, even for endpoint tests on arbitrarily rare events. An ordinary probability bound on overflow would not give it.

**Counting.** Record each integer depth and each integer $\lfloor\beta h_p(q)\rfloor$ on $\mathcal P$. Their sum is at most $H$, hence there are at most $2^{H+O(V)}$ choices by weak compositions, rounding $H$ down. A depth-$d$ seed has at most $C\beta^{3/2}2^{3d}$ possible cubes by the volume of a shell of thickness $O(2^{-d}/\sqrt\beta)$ around the unit sphere. For each subsequent link its earlier three representatives predict the unique unit value giving identity plaquette. If the recorded face integer is $k$, the new representative is within $\sqrt{2(k+1)/\beta}$ of that prediction by invariance of chord distance. At most $C2^{4d}(1+k)^2$ cubes meet the resulting enlarged four-dimensional ball by elementary volume comparison. Use the actual previous representatives afresh at every step. There is no error propagation along the tree. Multiplication and $\log(1+k)\le k$ give (1), including the three seed charges. One can enumerate candidates in this same order and reject any that fail (4).

## 4. What remains true for arbitrarily long waits

Let $q_*=\max(r_1,z_1)$ and $Z_b=\operatorname{Tr}R^b$, $\widehat Z_b=\sum_i z_i^b$. For integer $b\ge3$,
$$
 |Z_b-\widehat Z_b|
   \le C e^{CV} \beta^{9/2} e^{-t}\, b q_*^{\,b-3}.                \tag{5}
$$
Indeed $\sum z_i^2=\|T^{[t]}\|_{\rm HS}^2/s_0^2\le\operatorname{Tr}R^2/(1-e^{-t})^2$ by pointwise domination. Apply the mean value theorem separately off the top using (2), retaining two powers for summability, and apply (3). For $b=3$ use $q_*^0=1$. Equation (5) applies also to log heats by their normalization. It charges the common leading value each time. A relative error on the exponentially small excited **trace** is not asserted.

If $2e^{-t}\le (1-r_1)/2$, (2) gives relative error at most $4e^{-t}/(1-r_1)$ in the slowest loss simultaneously for every $j\ge1$. In fact $j q_*^{j-1}\le\sum_{i=0}^{j-1}q_*^i\le 2\sum_{i=0}^{j-1}r_1^i$, by the geometric sum formulas. And $\sup_{b\ge3} b q_*^{b-3}\le 3/(1-q_*)$. Without a prior gap estimate one can use $1-z_1>2e^{-t}$ for a certified positive lower loss and increase $t$ until a desired relative accuracy is attained at a fixed cutoff.

Even without TP104, take $t=128V+6\log\beta$ for $a\downarrow0$, $L=an\to\infty$. Both $j$ with $aj$ converging to a fixed positive duration and $b$ with $ab\sim C_*\log L$ are $O(n)$, since $\log L/L\to0$. Thus (2), (3), (5) give absolute errors $\le e^{-V}$ eventually in the centered return norm and log heat there, using $\exp[O(V+\log\beta)]$ labels. The centered operator bound below includes all normalized survivors.

For a joint limit in the regime of [TP104 (P1)](theta104power.md), $\beta\to\infty$, $n/\beta^{1/3}\to\infty$, its conditional conclusion is $1-r_1\ge e^{-o(V)}$. With $t=128V$, (1) is then $\exp[O(V)]$ and the relative loss error and absolute log heat error are $\le e^{-V}$ eventually, uniformly over the indicated powers. In particular for $a\downarrow0,\ L=an\to\infty,\ ab\sim C_*\log L$, the upper test $\log \widehat Z_b\le L^{\delta+o(1)}$, $\delta<1$, suffices for [GA30 (5)](activation30.md) with its matching, density and reconstruction premises. The cost is still exponential in the **microscopic** spatial volume $(L/a)^3$. The bounds above do not prove this upper test.

For every centered unit $f$ orthogonal to the actual vacuum, every $w_0\ge0$ with $R^{w_0}f\ne0$ and $g=R^{w_0}f/\|R^{w_0}f\|$,
$$
 \langle g,R^j g\rangle\le r_1^j\le \min(1,z_1+2e^{-t})^j .
$$
The first bound is attained on an excited top eigenvector if $r_1>0$, including after any finite wait. Also the projection $E$ onto the column span of $A$ satisfies $\|(I-E)R\|\le e^{-t}$. On the entire spectral band $[c,1]$ of $R$, $c>0$, the norm of $I-E$ there is at most $e^{-t}/c$, by inversion in that band. This statement is about a subspace. Normalizing an approximate trajectory after its norm vanishes can have arbitrarily large error. For example a centered vector of squared weights $1-\epsilon,\epsilon$ at energies $1,\epsilon$ has return after a wait $W$ and increment $D$ equal to
$$
 \frac{(1-\epsilon)e^{-(2W+D)}+\epsilon e^{-\epsilon(2W+D)}}
      {(1-\epsilon)e^{-2W}+\epsilon e^{-2\epsilon W}} .
$$
At fixed $D>0$ this tends to one when $W=\log(1/\epsilon)$ and $\epsilon\downarrow0$, but tends to $e^{-D}$ at fixed $W$. If the soft weight is exactly zero, the latter ratio holds for all waits. With an independent stationary two-state factor having excited energy $L^{-2}$, log heat increases by at most $\log 2$ while the fixed-duration centered norm tends to one. A true edge $\mu>0$ instead bounds it by $e^{-\mu D}$ at duration $D$. For independent Bose oscillators of nonzero momenta $2\pi k/L$ and energies $|2\pi k/L|$ the modes $0<\|k\|_\infty\le L/(12ab)$ contribute at least $-\log(1-e^{-1})$ each at $ab\sim C_*\log L$. They violate the GA30 allowance. Energies $\sqrt{\mu^2+|2\pi k/L|^2}$ give $O((L/(ab))^3 e^{-\mu ab/2})$ there by the bound $(\mu+|2\pi k/L|_1)/2$ and geometric sums. These are discrimination controls, outside the Wilson law.

## 5. Cost of independent sampling

One can price the finite comparison without drawing from the vacuum. The following counts ideal independent experiments, assuming exact evaluations and arithmetic. They are not bit complexity claims. Each Gram entry admits a bounded importance sample under a product construction.

* For $U_{\ell\ell'}$ use a row drawn by taking the $2V-2$ triangular holonomies independently with densities proportional to $e^{-\beta h}$, the other coordinates independent Haar as in §2. Divide the integrand by this proposal density. The remaining spatial action and indicators are at most one, so the sample lies in $[0,e^{CV}w^{2V-2}]$.
* For $W_{\ell\ell'}$ integrate two independent gauge copies given the row. By Haar invariance rotate the row to the first copy and retain a relative gauge $g'$ for the second. At the first copy draw the $3V$ row links $v_e$ independently with densities proportional to $e^{-\beta |q_e-v_e|^2/4}$ using label $\ell$. This dominates its corresponding crossing factors up to $e^{CV}$ before proposal normalization. Indeed $b_Q\le k_Q$ and any point of the cell on the sphere is within $2/\sqrt\beta$ of $q_e$, so the squared-distance triangle inequality gives the bound. At the second copy choose the root $g'$ Haar and propagate down the tree given $v$ with conditional densities proportional to $K(1,g'_i v_e(g'_k)^{-1})$ on each new gauge. Each normalizer is independent of the preceding variables by Haar invariance. The other factors are at most one. After dividing by both proposals the sample lies in $[0,e^{CV} w^{4V-1}]$.

Thus rescaling $U,W$ by dividing by these two upper bounds gives matrices with entries in $[0,1]$. The largest singular value of the product of their square roots is at least $e^{-CV}w^{3/2}$ by (2)–(3) and $s_0\ge(1-e^{-t})\lambda$. The new scale cancels from all normalized values. For simultaneous entry error $d\le1$ and failure level $0<\eta<1$, $\lceil 2m^2/(\eta d^2)\rceil$ independent repetitions per upper-triangular entry suffice by variance and the union bound. Reflect and project each empirical matrix onto the positive semidefinite cone by clipping negative eigenvalues. Each operator error is then at most $2md$ since the true rescaled matrices are positive semidefinite. The square-root errors are at most $\sqrt{2md}$. For completeness, if $0\le X\le Y+\alpha I$, square-root monotonicity by integrating $s^{-1/2}X(X+sI)^{-1}/\pi$ gives $\sqrt X\le\sqrt{Y+\alpha I}\le\sqrt Y+\sqrt\alpha I$. Apply in both directions. Hence the product error is at most $Cm\sqrt d$ by the triangle inequality, since the matrix norms are $\le 3m$. Normalizing costs at most twice this error divided by the true rescaled leading singular value, provided the approximation has nonzero top.

Taking $d=e^{-C_3(V+t+\log\beta)}$ small enough thus makes each normalized spectral error at most $e^{-t}/m$ with total sample count at most $\eta^{-1}e^{O(V+t+\log\beta)}$. This preserves (2) and (5) with changed absolute constants by the same power inequalities, since the squared sum of the extra errors is $\le e^{-2t}$. Each experiment draws $O(V)$ Haar or tilted unit quaternions. Plain rejection from Haar for each tilted draw costs $O(\beta^{3/2})$ proposals in expectation by the same cap lower bound. Normalizers require only one-dimensional cap integrals. A second gauge equal to the first would estimate a different Gram matrix. Likewise $q$ independent full stationary replicas have centered norm $r_1$ by decomposing a tensor product into constant and centered factors, and multiply log heat by $q$. A long list of labels on a shared path does not yield these independent experiments.

## 6. Decision and source trail

Test a finite **upper** on the second singular value by directly comparing the two Gram forms across a split of the triangular face variables. First retain the three winding seeds with all previous faces in both integrals. Dropping the previous data or testing only one leading singular direction risks losing the hidden mode of §4. The present finite size and weighted tail alone give no contraction at physical duration, no matched construction and no uniqueness of the limiting vacuum.

The earlier targeted reading in [reading-openai](reading-openai.md) and [IC106 §7](tensor106.md) prompted the summed depth budget. I checked these specific original TeX passages at OpenAI's pinned revision, including the proof steps indicated. I did not audit the full manuscripts, their cited results or the number-theory conclusions. No result in those manuscripts is needed for (1)–(5).

* [Euclidean geometry, width 300–339, 400–end](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L300-L339). In the tag construction, bounds on the total active transports permit compacting nonempty batches into a smaller fixed module list. The closing [induction and packing argument](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L400-L441) charges amplified shorter calls and uses the profile above width exponent one. Here counting all depth vectors replaces a fixed maximum depth at every edge.
* [Arithmetic geometry 3308–3355](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3308-L3355). At a fixed number of compression blocks, bounded contributing lists and bounded multiplicity preserve a sum of squared excess loads by Cauchy. In (4) incidence bounds charge every spatial coordinate only a bounded number of times.
* [Adelic comparison 16382–16461](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L16382-L16461). A common place, functional and phase serve every dyadic level. Decreasing tail events and support of a joint limiting law supply infinitely many successes before calibration. This cannot serve as an independence argument for §5.
* [Simultaneous comparison 9220–9306](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9220-L9306). The projection to sums of power indices counts weak compositions. The near-optimal projection comes from first truncating each index, and degree densities follow from two-sided score variation in iterated limits. We retain **all** allowed depth arrays at finite size and pay their whole count.
* [Dedekind application 11539–11639](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11539-L11639). The short interval argument sums the smooth Mellin tail using a unit interval zero count and the manuscript's zero-location claim. In the smaller range it charges deleted terms by a full majorant after verifying positivity even at inertia. Here positivity is verified directly by nested infima before charging deletion to $T_{\beta/2}$.

Bounded default-branch and public searches for Wilson transfer, nonnegative rank, dyadic separators and Haar factorization gave no estimate used here. No priority claim. Related [TN54](tensor54.md) and [RT54](root54.md) change the forest data in a conditional pair. [OW104](tensor104.md) uses two finite wall records. The two Gram forms here are computed directly from local Wilson weights. [Finite checks](openai107x.py) test the combinatorics, positivity, product spectral calculation and controls in simpler finite systems. No simulation is evidence for an asymptotic claim.

[Finite checks](openai107x.py) and [recorded output](OPENAI107X.txt). These test identities and controls only.
