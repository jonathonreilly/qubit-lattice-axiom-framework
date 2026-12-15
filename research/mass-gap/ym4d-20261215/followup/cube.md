# Positive layer losses for the Wilson test

This note treats the finite-cutoff side of (P4)–(P6) in one-box.md. It gives a positive, link-by-link expression for each ratio using only ordinary Wilson circles. The estimate proved here is for fixed strong coupling. A two-dimensional Wilson example at the end tests a possible sign shortcut.

## Two comparisons on homogeneous circles

Use a spatial $n^3$ torus with $n=4m$, $m\ge4$, and let $Z_j$ be the partition function at time length $jm$. Write $K=T^m$ for the kernel of the homogeneous transfer through $m$ layers, on spatial link configurations with product Haar measure. Use half the spatial weights on the two end slices and integrate temporal links. Reversing the slab gives symmetry, all kernel values are positive, and gluing gives $Z_j=\operatorname{Tr} K^j$ for the times used below. Write $K^{(2)}(X,Y)=\int K(X,U)K(U,Y)dU$.

The joint densities of the two opposite spatial slices of the $2m$ and $4m$ circles are
$$
 P(X,Y)=K(X,Y)^2/Z_2,\qquad Q(X,Y)=K^{(2)}(X,Y)^2/Z_4.
$$
On four labeled slice configurations compare
$$
 P_0=P(X,Y)P(X',Y'),\qquad P_1=P(X,Y')P(X',Y).
$$
These are two independent $2m$ circles with different pairings of the four labels. Let $J(f,g)=1-\int\sqrt{fg}$ be squared Hellinger distance in the convention with range $[0,1]$. Then
$$
 \begin{aligned}
  1-J_H&=1-J(P_0,P_1)=Z_4/Z_2^2=1/H,\\
  1-J_R&=1-J(P,Q)=Z_3/\sqrt{Z_2Z_4},\\
  D&=\frac{J_R(2-J_R)}{1-J_H}.
 \end{aligned}                                                   \tag{1}
$$
Indeed taking square roots gives four kernels in a cycle in the first line and one kernel times a two-step kernel in the second. No marked step or continuum limit enters. In particular the two integrated differences in (P6) are $-\log(1-J_H)$ and $-2\log(1-J_R)$.

Reveal the labeled spatial links one at a time in any fixed order. Write $f_{<i},g_{<i}$ for prefix densities and $f_i,g_i$ for conditional densities of the next link given that prefix. The identity
$$
 J(f,g)=\sum_i \int \sqrt{f_{<i}(x)g_{<i}(x)}
       \ J\big(f_i(\cdot\mid x),g_i(\cdot\mid x)\big)\,dx           \tag{2}
$$
follows by subtracting affinities of consecutive prefixes. The empty prefix has affinity one. All terms are nonnegative. One may reveal a spanning tree of each slice first, with zero loss on these links. Independent site gauges on each labeled slice act transitively on its tree variables, so their joint marginal is product Haar under either law.

This gives a precise local estimate to seek at general coupling. It suffices that the sum in (2) for the swap stays below $1-\epsilon$ for a common $\epsilon>0$ and the sum for the two lengths tends to zero, in the ordered limits of one-box.md. The weighting in (2) allows poor comparison on prefixes with small overlap. The conditional laws integrate over the unseen links. Replacing them by unconditioned marginals would erase the test entirely, since each single link alone is Haar.

## A single ordinary circle and a finite label

A related estimate lets leading heat weights differ. Only the $2m$ circle enters the estimate. Let $(X,Y)$ have density $P$ above. Choose any deterministic measurable label $F(X)$ with at most $r$ values and put
$$
 \varepsilon= I(X:Y\mid F(X))
   =\mathbb E_P\log\frac{P(Y\mid X)}{P(Y\mid F(X))}.
$$
For any fixed order on the $3n^3$ links of $Y$ this equals the sum of expected relative entropies
$$
 \sum_i\mathbb E_{X,Y_{<i}}\mathrm{KL}\!\left(
    P(Y_i\mid X,Y_{<i})\ \big\|\ P(Y_i\mid F(X),Y_{<i})\right).
$$
This follows by factoring the two conditional densities. Each summand is nonnegative. The comparison here averages prefixes under a single ordinary circle.

Let $w_i$ be the decreasing eigenvalues of $K^2/Z_2$, with multiplicity. Then
$$
 \sum_{i>r} w_i\le1-e^{-\varepsilon},\qquad
 \frac1{w_1}\le r e^\varepsilon.                                   \tag{3}
$$
If $F$ is invariant under a subgroup of spatial translations, the total $w_i$ outside the trivial character of that subgroup is also at most $1-e^{-\varepsilon}$.

Indeed take $G(X,Y)=P_X(X) P(Y\mid F(X))$. The affinity with $P$ is at least $e^{-\varepsilon/2}$ by Jensen's inequality applied under $P$ to $\sqrt{G/P}$. The left range of the integral operator with kernel $\sqrt G$ lies in the span of the at most $r$ functions $\sqrt{P_X(X)}\,1_{F(X)=a}$. Write $\Pi$ for orthogonal projection onto this span. By Cauchy–Schwarz in the Hilbert–Schmidt norm,
$$
 e^{-\varepsilon}\le
 \|\Pi K/\sqrt{Z_2}\|_{\rm HS}^2
 =\operatorname{Tr}(\Pi K^2/Z_2)\le\sum_{i\le r}w_i .
$$
The last bound follows by writing the trace in an eigenbasis, where the diagonal entries of $\Pi$ are in $[0,1]$ and sum to at most $r$. In the invariant case the span is in the trivial sector because $P_X$ is translation invariant. This proves both assertions. For the rank bound alone it would also suffice to have the affinity estimate for any such trial conditional density.

### A sector test using only labeled partition sums

The information estimate has a counterpart with just two circle lengths and no logarithms. Let $Z_{2,a}$ impose $F(X)=a$ on one slice of the $2m$ circle. Let $Z_{4,aa}$ impose the same label on both opposite slices of the $4m$ circle. Omit labels of zero mass. Set
$$
 \pi_a=Z_{2,a}/Z_2,\qquad
 \delta=1-\sum_a\frac{Z_{4,aa}}{Z_2 Z_{2,a}}.
$$
Then $0\le\delta<1$ and
$$
 \sum_{i>r}w_i\le\delta,\qquad
 \frac1{w_1}\le\frac r{1-\delta}.                                \tag{4}
$$
For translation-invariant labels the normalized heat weight outside the trivial sector is at most $\delta$ as well, with the same subgroup convention as in (3).

To prove this, let $P_a$ multiply by the indicator of the label and define
$$
 \rho_a=K P_a K/Z_{2,a}.
$$
The operators are positive, have trace one and satisfy
$$
 \sum_a\pi_a\rho_a=K^2/Z_2,\qquad
 \operatorname{Tr}\rho_a^2=Z_{4,aa}/Z_{2,a}^2.
$$
The last equality follows by cycling the trace and identifies $\delta$ with the average of $1-\operatorname{Tr}\rho_a^2$. For each label the largest eigenvalue is at least this trace of the square. Choose a corresponding unit eigenvector. It can be taken nonnegative because the integral kernel is nonnegative, so taking the modulus cannot decrease the Rayleigh quotient. In the invariant case, average the nonnegative eigenvector over the translation subgroup and renormalize. The average stays a nonzero eigenvector. Projection onto the span of the chosen vectors thus captures at least $1-\delta$ of $K^2/Z_2$, proving (4).

There is a direct local interpretation. For independent draws $X,X'$ from the conditional law given the same label $a$, the conditional expectation of
$$
 1-\left(\int\sqrt{P(Y\mid X)P(Y\mid X')}\,dY\right)^2
$$
is $1-\operatorname{Tr}\rho_a^2$. Indeed $\rho_a$ is the conditional average of the rank-one projectors onto $\sqrt{P(\cdot\mid X)}$. The expression is bounded above by twice the sum in (2) for these two pinned laws. For the single constant label, $\delta=1-1/H$. The point of multiple labels is that large correlations between labels themselves incur no penalty here.

**Application to (P1).** Assume the matched trace limits on the same representative as one-box.md. Specifically, for the rank bounds in (3) and (4) it suffices that all normalized moments $Z_{2j}/Z_2^j$ for positive integers $j$ have the claimed continuum readings. These are the moments of the probability measure $\sum_i w_i\delta_{w_i}$, starting with moment zero. Polynomial approximation on $[0,1]$ gives weak convergence. Above any positive threshold avoiding limiting atoms, integrate $1/t$ on the upper interval to obtain convergence of the counts there. Thus the ordered finite positions converge, also in the case of missing positions by taking the threshold to zero. For a fixed prime $p$ in (P1) one can work on meshes divisible by $p$ and require invariance of $F$ just under the shifts by $n/p$ sites in each coordinate. For the sector estimate also require the stated continuum reading of the $2m$ heat trace normalized by $Z_2$ with each of the $p^3$ translations inserted. Averaging this finite list projects onto momentum zero modulo $p$. These trace requirements specify the bridge needed from the finite estimate.

If the ordered limsup of either $\varepsilon$ or $-\log(1-\delta)$ is at most $\eta>0$, then in the continuum $w_i=e^{-sE_i/2}/M(s/2)$ in physical units. Thus $M(s/2)\le r e^\eta$. Both the tail after $r$ and, with the shift hypothesis, the weight outside zero residue, in units of the ground weight, are at most $u=r(e^\eta-1)$. For $u<1$ retain the $k$ positions of weight $e^{-sE_i/2}>u$. Then $1\le k\le r$, $sE_{k+1}\ge2\log(1/u)$ and all retained positions have zero residue when the shift hypothesis holds. Apply (P1) at rank $k$, $q=1/2$, $w=3/4$ and fixed sufficiently large $p$ in that case. Enlarge the absolute prime-range constant there if necessary to include this fixed choice for every $k$. Consequently $\eta\le e^{-Cr}$ suffices for sufficiently large absolute $C$. Without invariance or the inserted traces, (P2) gives the sufficient condition $\eta\le e^{-Cr^4}$. Neither uses (1667). The label itself need not have a continuum limit.

Both label estimates still need proof in the matched regime. Testing only $I(F(X):Y)$ would miss all correlations inside a label. Conversely small conditional information allows nonuniform label probabilities. For example a two-state positive semidefinite kernel $\operatorname{diag}(2,1)$ with counting measure and the full label has zero conditional information, $\delta=0$ and unequal heat weights, so the defect $D$ in (1) is positive. This is an algebra check of the distinction between the two sufficient tests.

## A four-dimensional estimate

Use $h=T(\beta)$ in the **influence** notation of strong.md, explicitly
$$
 h=\frac{\int_0^1\sinh(\beta x)\sqrt{1-x^2}\,dx}
         {\int_0^1\cosh(\beta x)\sqrt{1-x^2}\,dx}.
$$
Suppose $0<18h<1$. Let $\xi>0$ solve
$$
 (2h+12h^2)\cosh\xi=1-18h+48h^2.
$$
Define $B=2\beta^2e^{36\beta}/(h^2\cosh^2(\xi m))$. Then
$$
              J_H\le12n^3 B,\qquad J_R\le6n^3 B.                   \tag{5}
$$
In particular if $12n^3 B<1$, both $H-1$ and $D$ are bounded by $12n^3B/(1-12n^3B)$. The zero-coupling case has zero losses.

**Common slab.** Fix any prefix and the target link on a labeled slice at time zero. For either comparison, condition also on everything outside the open slab of links with midpoint times $-m<t<m$ in the target circle. Interior pins are identical under the two laws, as every other labeled slice is either at distance at least $m$ or on a disjoint circle. The only additional boundary data needed are the spatial links on $t=\pm m$. In the shorter circle these two faces carry identical data. They may be copied onto both ends of the open slab, since no elementary plaquette meets both ends and no interior link is duplicated. The conditional interior specifications therefore differ only in boundary values. This argument allows arbitrary boundary data before averaging them back under the two respective conditional laws.

**Boundary influence.** For two such slabs use the random single-link maximal heat-bath coupling of strong.md. If $p_i$ denotes a subsequential limit of time-averaged disagreement probabilities, then
$$
 p_i\le h\sum_{j\sim i}p_j
$$
at free links, $p_i=0$ on common pins and $p_i\le1$ on the faces. Here neighbors occur together in a plaquette. To see the inequality, start each chain at its own stationary distribution. A simultaneous update at $i$ has disagreement bounded by the stated sum by changing one neighbor at a time. Averaging the random-scan recursion cancels the probability of selecting $i$ and the telescoping remainder tends to zero.

A harmonic majorant at the **endpoint** exponent is
$$
 v_i=w_{o(i)}\frac{\cosh(\xi t_i)}{\cosh(\xi m)},\qquad
 w_{\rm space}=1,\qquad w_{\rm time}=\frac{12h\cosh(\xi/2)}{1-6h}.
$$
Indeed the two orientation weights, time first, form a fixed vector for
$$
 h\begin{pmatrix}6&12\cosh(\xi/2)\\4\cosh(\xi/2)&12+2\cosh\xi\end{pmatrix}.
$$
The counts are six parallel neighbors at equal time and six spatial at each half-step from a temporal link, or twelve spatial at equal time, one spatial at each full step and two temporal at each half-step from a spatial link. Thus $v_i=h\sum_{j\sim i}v_j$ at each free link. On each face $v=1$, and a positive maximum of $p-v$ in the interior contradicts $18h<1$. At the target $i$ this gives
$$
              \sum_{j\sim i}p_j\le \frac{1}{h\cosh(\xi m)}.
$$

**Quadratic loss.** The conditional target density given all neighbors is $g_z(u)=e^{z\cdot u}/\int e^{z\cdot v}dv$ on unit quaternions, with $|z|\le6\beta$. It is bounded below by $e^{-12\beta}$ and its parameter gradient has norm at most $2e^{12\beta}$. One changed neighbor moves $z$ by at most $2\beta$. Average the resulting Lipschitz estimate for the two target densities along the couplings above. Their marginals are stationary, so the same estimate holds with the limiting averaged disagreement vector. The difference in marginal densities has sup norm at most
$$
             4\beta e^{12\beta}/(h\cosh(\xi m)).
$$
This bound is uniform in both choices of boundary data and survives averaging them separately. For the conditional target densities $f_i,g_i$ from (2), the lower bound survives too, so
$$
 J(f_i,g_i)=\tfrac12\int(\sqrt{f_i}-\sqrt{g_i})^2
 \le \tfrac18 e^{12\beta}\|f_i-g_i\|_\infty^2\le B.
$$
Prefix affinity is at most one. The two problems reveal respectively $12n^3$ and $6n^3$ links, proving (5).

At fixed strong coupling this yields $O_\beta(n^3 e^{-2\xi m})$ for both integrated differences in (P6). Formula (2) sums only one index and the density error enters quadratically. The proof requires a uniform pinned contraction, which fails for this influence matrix once $18h\ge1$. This does not give the required estimates along continuum tuning.

## A sign test for the marked-layer interpolation

There is a pointwise nonnegative variant of the second logarithm in (P5). For the word partition functions write
$$
 \widetilde L_R=\log\frac{Z_{AB}Z_{ABABAB}}{Z_{ABAB}^2}.
$$
For Wilson layers of nonnegative coupling the single-step transfer is positive semidefinite. In temporal gauge the convolution on each spatial link has nonnegative character coefficients, temporal gauge averaging projects onto invariant fields, and spatial half-weights act by congruence. Write the marked blocks as $A=T^{(m-1)/2}T_aT^{(m-1)/2}$ and similarly for $B$, using operator powers. Cycling inside traces recovers the words. For $C=A^{1/2}BA^{1/2}$ positive, $\operatorname{Tr}C\operatorname{Tr}C^3\ge(\operatorname{Tr}C^2)^2$. At either zero axis one letter has rank one and equality holds. At the homogeneous endpoint $\widetilde L_R\ge L_R$ since for $F(t)=\log\operatorname{Tr}K^t$ convex, $F(2)+F(2+2x)-2F(2+x)$ is increasing for $x\ge0$. Compare $x=2$ with $x=1$.

Even this pointwise positivity does not secure a sign for the mixed derivative. Consider the **two-dimensional** SU(2) Wilson torus with 16 spatial sites, $m=4$ and $\beta=256$. A spatial slice modulo gauge is a single holonomy modulo conjugation. The irreducible characters of dimension $k\ge1$ form its orthonormal basis. The normalized convolution on one link at coupling $z$ multiplies representation $k$ by
$$
 u_k(z)=I_k(z)/I_1(z).
$$
Indeed Weyl integration with $\chi_k(\theta)=\sin(k\theta)/\sin\theta$ gives a coefficient proportional to $(I_{k-1}-I_{k+1})/k=2I_k/z$, divided by its $k=1$ value. The invariant character of the spatial product receives one factor per link. The block at a marked step $z$ thus has eigenvalues $[u_k(z)u_k(256)^3]^{16}$. For each word multiply its block eigenvalues and sum over $k$, once per dimension. Scalar normalizations cancel from both logarithms.

For $r=\exp L_R$ or $r=\exp\widetilde L_R$ and rectangle $[a,A]\times[b,B]$, set $c=r(a,b)r(A,B)/(r(a,B)r(A,b))$. The log of $c$ is the integral of the mixed derivative on that rectangle. The following open intervals for $1000c$ are certified by the rational arithmetic in cube.py.

| Rectangle | Original $L_R$ | Alternating $\widetilde L_R$ |
|---|---|---|
| $[8,32]\times[128,256]$ | $(997,998)$ | $(1003,1005)$ |
| $[128,256]^2$ | $(1001,1002)$ | $(999,1000)$ |

For reproducibility the script starts with $R_{1024}=I_{1025}(z)/I_{1024}(z)\in[0,1]$ and iterates $R_j=(2(j+1)/z+R_{j+1})^{-1}$ downwards with outward rounding. The initial bound follows because $I_{j+1}/I_j$ is the mean of $x$ under the tilt $e^{zx}(1-x^2)^{j-1/2}$ on $[-1,1]$, by integration by parts. For $j\ge128$ every ratio is at most $128/129$ by the recurrence. Each word has at least 32 factors at coupling 256, so its tail beyond dimension 128 is at most $129u_{128}(256)^{32}$. These estimates justify the interval operations without a floating point sign decision. The script also checks (1) on a two-state kernel and rejects the entrywise square in place of composition.

The test rules out a sign deduction from general Wilson transfer positivity valid across dimensions. It leaves the sign for the four-dimensional family open. It also leaves open any argument exploiting the full integral after cancellations.
