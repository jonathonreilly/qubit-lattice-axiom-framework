# NT39. Nine spatial directions in one Wilson moment

17 December 2026 UTC. Exploratory argument by tensors39, integrated by lead39 with a further reading by tensorcritic39, all OpenAI GPT-6.3 Astra at max, same family. Use [AT37](tensor37.md) conventions for the ordinary isotropic pure SU(2) transfer $R=T/\lambda$ with actual Perron top $\lambda=\|T\|$, stationary representation, $H=-a^{-1}\log R$, $Z_j=\operatorname{Tr}R^j$, even spatial side $n$, $L=an$, and $P=1_{[0,1/L]}(H)$. Let $A_F$ insert a real gauge-invariant future mark $|F|\le1$ of bounded physical support on any finite time interval starting at zero, initial slice as row. In the limit the time and spatial widths in physical units are uniformly bounded for the original marks.

**Conditional improvement.** Assume [GA30.5](activation30.md) on one sequence, $a\to0$, $L\to\infty$, $2au\sim C\log L$, $\log Z_{2u}\le L^{\delta+o(1)}$, $0\le\delta<1$. For $0<\gamma<1-\delta$ and
$$
 0<e<E_*:=\frac1C\min\{3-\delta,\ (333/70)(1-\delta)\},
$$
uniformly in unit $g=Pg$,
$$
 n^{-3}\sum_x\|1_{[L^{-\gamma},e]}(H)A_{F_x}g\|^2
 \le L^{-\kappa+o(1)},\qquad
 \kappa=\min\left\{\frac{1-\delta-\gamma}2,\frac{3-\delta-Ce}5,
 \frac{333(1-\delta)-70Ce}{473}\right\}.                     \tag{1}
$$
This raises the AT37 edge for every $0<\delta<1$, reaching $(3-\delta)/C$ through $\delta=123/263$. It includes bounded several-time marks without real-time locality or Gaussian smoothing. This heat assumption is open on other tunings and contradicted on CE37 by [HI39](heat39.md) given its premises.

## 1. A finite comparison with diagonal shifts

Take $V=\{e_i:1\le i\le3\}\cup\{e_i\pm e_j:1\le i<j\le3\}$, with $U_v$ translating one step by $v$. Set $G=\prod_{v\in V}[(1-U_v^{h_v})/2]^5 F$ with integer shifts $h_v\ge1$. Choose integer $w$ so every translated support in this expansion lies inside $[-w,w]^3$ and $5h_v\le w$. Time width is $d<n/2$. Use grid $100w\{0,\ldots,M-1\}^3$, $M=\lfloor n/(1000w)\rfloor$, even $2\le r\le M$. Put $l=\log(M/r)$, $b=\log r$ and
$$
 \phi=\min(3l/2+b,333l/140).
$$
Then
$$
 n^{-3}\sum_x\|R^{u/2}A_{G_x}g\|^2
 \le C_0\big(e Z_{n/2}^2\sqrt{Z_{2u}}\big)^{1/r}e^{-\phi},       \tag{2}
$$
where the $e$ inside parentheses is Euler's number. This holds for every unit $g=Pg$ and integer $u\ge1$ without a heat hypothesis.

In particular fix a translate, $f=A_{G_x}1$, $c_j=\langle f,R^jf\rangle>0$, and $q=c_{j+t}/c_j$ for **any** wait $j\ge0$, increment $t\ge1$ in lattice steps. For $4u\le n$ put $z=c_j q^{\max(1,(u-j)/t)}$. Then
$$
 1+\log Z_{2u}\ \ge\ c\min\{M^3 z^2,\ M z^{140/333}\}.              \tag{2a}
$$
Indeed $c_u\ge z$ by monotonicity and spectral Jensen in the law tilted by $R^j$. All spatial summands agree for the vacuum. Set $r=2\lceil1+\log Z_{2u}\rceil$, bounding the heat root in (2) by a constant, and invert the two branches of $\phi$. If $r>M$ the second branch is trivial. This pays explicitly for arbitrarily small surviving norm.

Use the endpoint argument of AT37 §2 with padding $p=n/2-d$ instead of $u$. For iid uniform grid positions $X$ of length $r$, put $K_X=A_{\prod_{x\in X}G_x}R^p$, $B=\mathbb E|K_X\rangle\langle K_X|$ on Hilbert–Schmidt operators, $h=|R^{-p}g|$. The grid mean to power $r$ is at most $\operatorname{Tr}(BQ)$, $Q(K)=R^uK|h\rangle\langle h|$. Indeed the grid mean pairs $\overline g(\xi_0)g(\xi_{2d+u})$ on a stationary path against the spatial average of reflected and forward $G_x$ products across gap $u$. Take the absolute endpoint weight before Jensen, with mass at most one. Majorize both endpoint moduli by $R^p h$ before expanding the even power into $\mathbb E_X\|R^{u/2}K_Xh\|^2$. Now $\|Q\|_{\rm HS}\le\sqrt{Z_{2u}}\exp(2p/n)$. The Gram entry $(K_X,K_Y)$ is the $n^4$ unnormalized periodic integral of the $2r$ marks, first list reflected in time, divided by $\lambda^n$. Thus $\operatorname{Tr}B^2=\mathbb E_{X,Y}|(K_X,K_Y)|^2$ with **independent lists on one geometry**.

For each direction separately read this integral transverse to the corresponding planes. For a diagonal, reverse an axis if necessary and take $z=x_i+x_j$. At every integer level keep plane links and split each crossing $ij$ plaquette using its two paths $s,t$ between the plane vertices. In quaternion coordinates,
$$
 e^{\beta s\cdot t}=e^{-\beta}\mathbb E_N
      e^{\sqrt\beta N\cdot s} e^{\sqrt\beta N\cdot t}
$$
for private standard four-dimensional Gaussians. Split constants and tangential face weights equally. The transfer $D$ advancing by $e_i+e_j$ across two levels is positive semidefinite. Indeed reflection in the middle level identifies its two halves, fixing the endpoints of each crossing path and carrying the initial plane to the final by that translation. This factors $D$ as a half-transfer times its adjoint. Its kernel is nonnegative, with finite Hilbert–Schmidt integrals by Gaussian exponential moments. An inserted bounded slab is dominated by the corresponding power. The GA30.3 padding proof still works for these unbounded kernels since pointwise domination, Tonelli and the Hilbert–Schmidt bounds justify each trace comparison.

The ordinary closure of $D^{n/2}$ has a unitary tangential shift $(n/2)(e_i-e_j)$. Removing it in a Schatten bound costs the plain trace $W$, on periods $n(e_i-e_j),(n/2)(e_i+e_j)$. By [H16](physical16.md), read along $i$ with time $n/2$, spatial length $2n$ in $j$ and a closing translation. Dropping that translation, then using sum of squares versus squared sum along $j$, gives $W\le(\lambda^{n/2} Z_{n/2})^2$. The ordinary axes satisfy the same upper bound. All comparisons keep the same Haar and face constants.

Write $D_{kv}$ for the nearest other distance to label $k$ in the integer projections $v\cdot X$ of the combined list **before** multiplication by $100w$, counting ties as zero. There is no shorter wrap. Each projected location fits a slab of width $4w$ in transfer units. Distinct centers have spacing at least $50w$. Apply GA30.3 and its simultaneous Cauchy argument, with the unitary left in the trace at a seam in an empty gap. At each singleton vary only the shift in direction $v$ via the adjacent empty powers, on a disc of radius one quarter of the nearest transfer distance. Throughout the five differences a disc of one eighth still fits. The fifth derivative bound times $(h_v/2)^5$ costs $C_1(1+D_{kv})^{-5}$. Repeated levels cost one. Taking the geometric mean over nine directions gives
$$
 |(K_X,K_Y)|^2\le C_2^{2r} Z_{n/2}^4
        \prod_{k,v}(1+D_{kv})^{-10/9}.                          \tag{3}
$$

## 2. Charging a common witness once

For each label choose a nearest witness for each projection with deterministic ties. Expose the labels in an independent uniformly random order. At a label, the projections whose witness came earlier have rank $A$. Let $B'$ be the largest rank of those sharing one earlier witness, minus one, or zero if empty. Give the label score $Al+B'b$.

At fixed locations the mean score per label is at least $\phi$. Group the nine directions by witness. Among $m$ groups, the number preceding the label is uniform on $0,\ldots,m$ and conditional on it the subset is uniform. Write $\bar A,\bar B'$ for averages. The exact finite inequality is
$$
 \bar A\ge3/2,\qquad \bar A+(123/140)\bar B'\ge333/140.
$$
Here is a short verification. A rank-three group suffices by its probability $1/2$. Otherwise let $p_2$ count rank-two groups. Each plane contains at most four directions. With no such groups the nine singletons give $333/140$ by rank counting (16 coplanar triples and three quadruples). Otherwise $\bar B'=p_2/(1+p_2)$. For $m\ge5$ the lower bound on $(m+1)\bar A$ is
$3m-5+p_2/m+4/m$, counting rank one plus $p_2/m$ at one group, rank two at two through four, rank three above, and the chance a given double group occurs among four. This suffices since $p_2=1$ requires $m\ge6$. For $m=3,4$, $p_2\ge2$ and any $m-1$ groups have rank three, giving $\bar A\ge1.9$. Smaller $m$ cannot cover nine.

For fixed order multiply the product in (3) by the exponential of total score. Retain at each label a basis of the earlier constraints extending a basis of the largest common group. It uses at most $A-B'$ witnesses. Dominate by summing over every such choice using only earlier labels, forgetting nearestness and all restrictions on later labels. Given the earlier coordinates each term's retained weights average to at most $C_3 M^{-A}$ by fixing complementary coordinates and summing the $A$ independent integer projections with exponent $10/9>1$. There are at most $C_4 r^{A-B'}$ choices, exactly compensated with this cost by $\exp(Al+B'b)$. Integrate in reverse order. Jensen over orders now bounds the unweighted product expectation by $C_5^{2r}e^{-2r\phi}$. Hilbert–Schmidt Cauchy and averaging grid origins give (2). Separate choices of lists for each direction would lose this gain. Indeed the product in (3) is one if there are $r$ distinct triplets of grid coordinates each appearing twice. This event has probability $(2r-1)!!(M^3)_r/M^{6r}\ge(cr/M^3)^r$ with falling factorial notation. Thus even this upper-bound method cannot remove the first branch's factorial cost.

## 3. Returning to the original mark

First replace $F$ by $F'=(1-U_0^h)^2F/4$, $h=\lceil L^\gamma/a\rceil$. Take $r=2\lceil1+\log Z_{2u}\rceil$, $J=\lceil L^\kappa\rceil$, $s=u+w_0+1$ for original spatial width $w_0$. In the Fourier transform of the translation label, each strip $|v\cdot p|_{2\pi}\le1/(Js)$ costs at most $O(J^{-1})+L^{-(1-\delta-\gamma)/2+o(1)}$ in squared norm for the array $A_{F'_x}g$. Indeed average over shifts $ksv$, $0\le k<J$. Its multiplier has real part at least $\cos1$ there. Distinct offsets satisfy [AT37 (3)](tensor37.md) in a nonzero coordinate since $Js=o(n)$. Outside all strips average each $h_v$ independently from 1 through $\lceil20Js\rceil$. Geometric summation and Jensen bound the mean squared difference multiplier below by a positive constant. Choose $w\asymp Js$, so $M=L^{1-\kappa+o(1)}$. In (2) the heat root stays bounded and
$$
 \phi/\log L\ge\min\{3(1-\kappa-\delta)/2+\delta,333(1-\kappa-\delta)/140\}+o(1)
 \ge Ce/2+\kappa+o(1).
$$
Use that both branches decrease in $r$ and invert output propagation at cost $\exp(aue)$. Finally $4A_{F'_x}g$ differs from $(1-R^h)^2 A_{F_x}g$ in norm by $O(h/n)$ as in AT37. The multiplier is bounded below on the target band, proving (1).

Every normalized input wait remains in $P$. Spatial averaging is redundant for a momentum eigenvector, in particular for the vacuum. Under fixed-time Gram matching on a dense vacuum-generated family with uniformly bounded representatives or limiting norm approximations by such representatives, compact spectral tests in $(0,E_*)$ vanish by (1), giving contraction by $e^{-sE_*}$ over every physical increment $s$ after every wait above the whole limiting kernel. At cutoff a second component of squared weight $L^{-7}$ and energy $1/L$ alongside energy one still dominates after $20\log L$. A static independent sign also escapes. The massless smeared sine of AT37 §5 violates (1) on a fixed positive shell below $E_*$ and fails GA30.5. A massive version above $E_*$ passes the vacuum exclusion. As in AT37 §6, resampling locations alone leaves the variance of the field-dependent conditional mean unchanged. Estimating a bounded normalized moment of mean $p>0$ with relative precision $v$ and failure probability $\eta$ by Chebyshev costs $\lceil 1/(p^2v^2\eta)\rceil$ independent full draws as a sufficient count, potentially exponential. The next obligation is an actual neutral heat upper bound on the matched sequence. By [J9](joint9.md), $Z_j\le8 Z_j^{\rm neutral}$ so the same log-heat exponent suffices. Neither vacuum simplicity nor matching follows from the estimate.

## Proof readings and tests

Read [the prior record](reading-openai.md), [sources38](sources38.md), GA30, AT37 and FD38. In openai/math at d8a83e95f2784780115951f4e26343f0de305676, the [Euclidean build/ew.tex 140–174](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L140-L174) prices a common projected label. The argument starts with convexity of a leg position and copying at an existing site, with a spectral-space hypothesis. In the respective build/main.tex files, [Arithmetic 7183–7228](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7183-L7228) chooses the order before charging successive digits, [Simultaneous 8279–8387](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8279-L8387) maximizes over bases accounting for determinants, [Adelic 8080–8127](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L8080-L8127) uses permutations on independent inputs, and [Dedekind 7249–7288](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7249-L7288) removes a carry only after independence from the entire auxiliary context. In particular the successive independent digits use the equal cardinality of feasible cosets, and the simultaneous upper bound clears the determinant in Cramer’s rule before using bounded windows away from radius zero. Product projection in the adelic proof needs independent inputs for its permutation step. The Dedekind carry bound spends the small-scale error divided by the scale plus the cost of the auxiliary read. These are not hypotheses verified for the Wilson measure. Here the determinant cost is integer injectivity, and the fresh randomness is only order and location. An attempted extension of the TH37 predictor-energy argument across times lacks control of shared rates by W37. No arithmetic theorem is imported. Repository and open PR searches for Wilson entropy transfer yielded no pertinent hit. A targeted literature search on diagonal Wilson positivity returned related reflection methods. See Vladimir Kazakov and Zechuan Zheng, [Fig. 5 and Table I](https://arxiv.org/pdf/2203.11360), for the path reflections. [Finite script](tensor39.py) and [log](TENSOR39.txt) enumerate all witness partitions and test the diagonal shift on an Ising control. The script also distinguishes sharing a placement list from sharing the field and detects loss of the late norm factor. No Wilson simulation or independent verification.


The [additional skew test](skew39.py) and [output](SKEW39.txt) use a finite $4\times4\times1$ gauge model with two-element group and only counting weights. They test a marked trace as well as the partition. Removing the closing shift changes the joint reading with diagonal separation. The first axial control gave identical values in both geometries and would have missed that error. For the diagonal reflection each crossing feature is indexed by the two vertices lying on the splitting plane in a fixed order. Reflection fixes those vertices individually, so the two paths are interchanged without reversing their chosen endpoints. This is the orientation needed in the factorization.
