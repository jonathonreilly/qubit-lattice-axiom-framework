# Repo search

**CITED.** Row 1796, lane pin `77c402f74382`. I searched Markdown and TeX on `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`), and `pr/10141` (`c73ad7b177d9`). Terms included “averaged block”, “transverse averaging”, “path averaging”, “random path”, “tree routing”, “perimeter suppression”, “plaquette coupling” and “pivots”. Broad searches had line caps. A five-ref search for the row name, “moderate repeat threshold”, “random-path decimation”, “parallel-path mixture” and related narrow terms had no hits. Searches for hierarchical face crossings and a lifted simple loop gave no hits. The Poisson-kernel search hit a finite-clock spectral note at line 521 on all five refs. The target-specific prior card and the checks for rows 1791 and 1795 are absent at this pin. Registry R12 asks for downstream Wilson carry. S12 concerns analytic closure of the account’s small-field family and OL-TRANSFER its Gaussian coefficient. FINISH assigns the present question to row 1796. [Earlier repo search, §12](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md)

| Source | Exact result and use |
|---|---|
| PR 10114, `ym4d-proof/FLOW.md` 4146–4156 | At a fixed momentum with nonzero first component the 11-entry of the straight projected free covariance grows on the order of the path length. The S4′ linear map includes transverse Dirichlet factors. These are flat-field results. |
| Main, `research/ym4d/library/st1-r4.md` 854–865. PR 10141, `research/ym4d/library/fp1.md` 142–168 | F3 gives the Haar and pivot Jacobians of the exact local fibre. FP1 equates two flat-fibre minima and bounds them between one and 256 times the coarse curvature norm squared. Both concern a specified fibre. |
| PR 10114, `ym4d-proof/CROSSOVER_LITERATURE_BRIDGE_ASTRA.md` 203–223 and its review 49–54 | In four dimensions each link has at most 18 plaquette conflicts. At least one link per 19 can be chosen on a simple loop. Separate Haar centering costs a factor at most $1-e^{-12\beta}$ per pivot. We use its choice of links and the sharper Wilson first moment from row 1145. |
| PR 10114, `ym4d-existence/EXISTENCE.md` 2287–2300 and `checks/x5_criteria.md` 21–36 | NA-R2 leaves the depth-uniform second-order remainder open for a flat-background polar soft chain. X5 specifies numerical tests of that smoothing and its one-plaquette mean. Their polar center divides by the norm of the path mean. The kernel (3a) below has that mean as its exact first moment. |
| Local Wilson estimates | Row 1145 (1) bounds each spin multiplier by $e^{-(n-1)/(1+6\beta)}$ in four dimensions for representation dimension $n$. The tree-plane estimate (13) bounds the second moment of a plane mean by $C(1+6\beta)^2/N^2$ on a plane of side $N$. Row 1283 bounds the Wilson free energy using small Haar balls. We reuse the Wilson multipliers, tree-path cancellation and small-ball bound. [Row 1145](gap-solve2-astra62.md) · [Tree-plane estimate](gap-seed4-astra62.md) · [Row 1283](gap-solve32-astra62.md) |
| Rows 1766, 1769 and 1770 | A full rooted real $C^2$ band fails the ordered-coefficient argument. Row 1770 gives a one-step Wilson estimate at the identity for the straight pin and a sufficient bare threshold $2^{2^{41}}$ conditional on the signed enclosure. [FL2](gap-floor-fl2-astra62.md) · [Check](gap-floor-fl2-astra62-check-opus.md) · [FL2b](gap-floor-fl2b-astra62.md) |
| Rows 1751, 1783, 1786 and 1793 | A normalized block carries each unnormalized twist mass. Row 1793 proves flattening for repeated straight products and a subtracted field Hessian. Its conditional central-kernel estimates apply more widely than its path composition. Row 1783 §7.3 and check 1786 call for the full classical head, global real control, adequate pin strength and detection of fine frustration. [CT4, (X3)](gap-cont-ct4-fable.md) · [Four repairs](gap-o1step-neon.md) · [Check, item 6](gap-o1step-neon-check-opus.md) · [FL3, (2)–(6)](gap-floor-fl3-astra62.md) |

**Plan saved at the start.** Check prior work and ownership, read the relevant source ranges, test repetition on the integrated Wilson law, and record the group and dimension comparisons.

## The test and the sector masses

**PROVED, author only.** No finite repeat floor exists for the two families and readouts below. The test uses the exact actions reached from bare Wilson. The four-dimensional SU(2) bounds use coordinate (7). It measures a coarse plaquette together with a plaquette from the field just integrated out.

| Block | Depth from $y_0$ | Bound on the joint readout |
|---|---|---|
| Whole-face kernels (3), including the simultaneous Poisson average (3a) | $k_F=\lceil\log_b[38(1+24y_0)]\rceil$ | $Y_A\le64$ |
| Side-four means (8), including the logarithmic mean (9) | $k_M=\lceil\log_2[2+6(1+24y_0)]\rceil$ | $Y_A\le16$ |

Both depths grow only logarithmically with $y_0$. With a fixed maximum decrement $D>0$, losing half the initial coupling would take at least $y_0/(2D)$ steps. The second family also has a subtracted Hessian below $1/256$ in absolute value at the stated depth.

Let $G=\mathrm{SU}(2)$ or $\mathrm{U}(1)$. Use normalized Haar measure. Write $r(u)=\tfrac12\operatorname{tr}u$ on unit quaternions and $r(u)=\operatorname{Re}u$ on the circle. Put $s(u)=1-r(u)$. On an untwisted periodic box $\Lambda$ let $S=\sum_p s(U_p)$, with one plaquette per site and pair of axes $i<j$. The bare weight is $\exp(-\beta S)$ with $\beta=4y_0$. Use boxes whose sides admit all stated steps and whose final periods are at least four. They can be arbitrarily large.

**PROVED (exact carry).** Apply the same normalized block rule on each cut torus, using the lifted links across its seam. For an input mass $\mu^{z,t}$ at twist $z$ and time period $t$, define the whole output by $\nu^{z,t/b}(dV)=\int K(dV\mid U)\,\mu^{z,t}(dU)$ at block side $b$. Integrating in $V$ gives $\nu^{z,t/b}(1)=\mu^{z,t}(1)$, also for a hard block with a Dirac kernel. Use one lift for each stencil. A flat centre change of lift multiplies all paths between the same two endpoints in that patch by the same central factor. Use cut-covariant kernels. Repeat on periods divisible by $b^k$ and keep the normalizing scalar in each sector at every step. This is (X3) of row 1751. At fixed fine spatial size the eight-twist average obeys $Z_{0,k}(s)=Z_{0,0}(b^ks)$. If the fine long-time log rate is $p_0$, the coarse rate is $b^kp_0$ by taking $s^{-1}\log$ and the limit. Thus the finite-time excess is identical on compatible periods. The same identity holds separately at each twist in five dimensions and at each circle twist, including under a normalized centre average. The response tests below need only the periodic sector. On the release boxes with odd $L$, $n=\ell L^K$ and $u=n/512$, a run of $k$ side-four steps on $u$ requires $v_2(\ell)\ge 2k+9$. [Row 1751](gap-cont-ct4-fable.md) · [Check 1752, exact transport](gap-cont-ct4-fable-check-astra62.md) · [SU2 ladder](ladders/SU2.md)

**PROVED (a coordinate on the integrated law).** Write $P$ for the number of plaquettes. For a law $\nu$ use $a(\nu)=\nu(S)/(P\,\nu(1))$. Let $e_\Lambda(t)$ be this mean loss for the periodic bare Wilson weight $\exp(-tS)$ on the *current* box. Define
$$
 Y_E(\nu)=\tfrac14 e_\Lambda^{-1}(a(\nu))\quad (0<a(\nu)<1),\qquad
 Y_E=0\ \text{if }a(\nu)\ge1,\qquad Y_E=+\infty\ \text{if }a(\nu)=0 .
 \tag{1}
$$
One fixed matching rule serves every box. It gives $y_0$ exactly on the input. On an image it integrates the plaquette of the block field against the full fine law and kernel. No input coupling, step number or discarded vacuum constant enters its definition.

Indeed $e_\Lambda(0)=1$ by Haar integration of a single link. Its derivative is $-\operatorname{Var}_t(S)/P<0$ since $S$ is nonconstant and the density is positive. For $t>0$, monotonicity gives $e_\Lambda(t)\le-\log Z_\Lambda(t)/(tP)$ in the deficit convention $Z_\Lambda(0)=1$. To bound the last quantity, restrict all links to the ball of angle $\epsilon$ at one. There $s(U_p)\le(4\epsilon)^2/2$ by the triangle inequality. The number of links divided by $P$ is $2/(d-1)\le1$ for $d\ge3$. First let $t$ tend to infinity and then let $\epsilon$ tend to zero to obtain $e_\Lambda(\infty)=0$.

For a numerical calibration, use the small-ball argument of row 1283. Take $\epsilon=1/16$. The circle ball has mass $\epsilon/\pi$. The quaternion ball has mass $(2/\pi)\int_0^\epsilon\sin^2 v\,dv\ge8\epsilon^3/(3\pi^3)>2^{-17}$, since $\sin v\ge2v/\pi$ on this interval and $\pi<4$. The circle obeys the same lower bound. Thus $e_\Lambda(64)\le1/32+17\log(2)/64<59/256<15/64$. Here $\log2<3/4$ follows from the first three terms of $\exp(3/4)$. In both groups and all three dimensions $d=3,4,5$ we have
$$
 a(\nu)\ge15/64\quad\Longrightarrow\quad Y_E(\nu)\le16 .
 \tag{2}
$$
[Earlier Wilson small-ball estimate](gap-solve32-astra62.md) · [Its check](gap-solve32-check-opus.md)

## A kernel that averages a whole face

Choose an integer $b\ge2$. Partition the lattice into cubes $bx+\{0,\ldots,b-1\}^d$. Choose a root and a spanning tree inside each cube. Every link incident on a cube uses that same tree. For neighboring cubes $C,D$ and each of the $b^{d-1}$ bonds $h$ crossing their common face, let $P_h(U)$ go from the root of $C$ to $h$ on the first tree, across $h$, and to the root of $D$ on the second tree.

A concrete block chooses $h$ uniformly and outputs $P_h(U)$, independently on each positive coarse link given $U$. Its conditional matrix mean is the arithmetic mean of *all* face transports. More generally, take any product of probability kernels on the coarse links with fundamental first moment
$$
 \int V_e\, K_e(dV_e\mid U)=\sum_{h} c_{e,h}P_h(U),
 \qquad \sum_h |c_{e,h}|\le1 .
 \tag{3}
$$
Take adjoints for reversed links. The coefficients and trees are fixed before sampling the fine field. They can depend on the step and the input *law*. The concrete block also permits independent central rotations of any stiffness, including a hard output. Their scalar first moments enter $c_{e,h}$. Higher moments are unrestricted subject to the product and covariance assumptions. One may mix complete schedules chosen independently of the Wilson configuration. Equation (3) defines the same family on the circle, using the charge-one character, and in five dimensions, using all $b^4$ face bonds.

**PROVED (a simultaneous full-face example).** Form the quaternion or complex number $A=b^{-(d-1)}\sum_h P_h(U)$ first. If $|A|<1$, draw $V$ from the Poisson kernel of the unit ball with density
$$
 \frac{1-|A|^2}{|V-A|^{p_G}},\qquad p_G=4\ \text{on }\mathrm{SU}(2),\quad p_G=2\ \text{on }\mathrm{U}(1)
 \tag{3a}
$$
against normalized Haar. If $|A|=1$, set $V=A$. This rule uses every face transport in one conditional density. Left and right endpoint rotations preserve the norm and Haar. At $A=0$ the output is Haar.

To check normalization and the first moment, rotate $A$ to the real number $\rho=|A|$. On the circle the density has Fourier series $\sum_{j\in\mathbb Z}\rho^{|j|}e^{ij\theta}$ by summing two geometric series. On the quaternion sphere put $\chi_n(\theta)=\sin((n+1)\theta)/\sin\theta$. The sine series gives $\sum_{n\ge0}\rho^n\chi_n=(1-2\rho\cos\theta+\rho^2)^{-1}$. Multiply by $\rho$ and differentiate in $\rho$. This gives the density $\sum_{n\ge0}(n+1)\rho^n\chi_n$. The series and its derivative converge uniformly for $0\le\rho\le r<1$, since $|\chi_n|\le n+1$. The characters are orthonormal by the sine integral against Haar's angular density $(2/\pi)\sin^2\theta$. The constant mode has weight one. Since $\chi_1=2\cos\theta$, the real part of the quaternion mean is $\rho$ and conjugation symmetry kills its vector part. The circle mean is also $\rho$. Rotate back to get $\int V K(dV\mid U)=A$. Hence (3a) belongs to (3). The exponent $p_G$ depends only on the group sphere. The same quaternion density works on a five-dimensional lattice.

**PROVED (lifting a loop).** For a simple cycle on the coarse lattice, integrate its link matrices conditionally using (3). Each edge occurs once, so this yields a sum of fine Wilson loops with total absolute coefficient at most one. At each visited cube the segment from its entry to the root followed by the segment from the root to its exit reduces to the unique tree path between the two. For a trace this cancellation works also in the first cube, by cyclicity. The reduced segment is simple, possibly of length zero. The cycle visits each cube once and crosses distinct faces. Distinct cubes share no sites. The crossing bonds are distinct, so the reduced loop is simple. Its list of cubes in cyclic order is the original cycle. This proves the same expansion after $k$ steps by induction, with total absolute coefficient still at most one. It is important to reduce the segments before applying (3) at the next step. A repeated edge could require a second moment.

Use a $2$ by $1$ coarse rectangle. Every final fine loop in this expansion visits the two side-$b^k$ cubes whose first coordinates in rectangle units differ by two along the long axis. Indeed recording the visited parent cubes recovers the preceding loop at each contraction. The two cubes have graph distance at least $b^k+1$ even on a period-four final torus. Both arcs between chosen points in the two cubes have at least this length. The fine loop therefore has length at least $2b^k$. A single coarse plaquette could instead shrink to a corner. The rectangle avoids that problem.

**CITED (Wilson pivots).** On a simple fine loop of length $n$, choose at least $n/(6d-5)$ bonds so that no plaquette contains two. Each bond meets $2(d-1)$ plaquettes with three other bonds apiece, so greedy deletion spends at most $6d-5$ bonds per choice. Conditional on every other link, the chosen links are independent. Each law is a translate of the density proportional to $\exp(t r(U))$, $0\le t\le 2(d-1)\beta$. Its fundamental matrix mean has norm at most $\exp(-1/B)$ with
$$
 B=\begin{cases}
 1+2(d-1)\beta,&\mathrm{SU}(2),\\
 1+4(d-1)\beta,&\mathrm{U}(1).
 \end{cases} \tag{4}
$$
This is row 1145 (1) for quaternions, from GL3 of Sussman and Alpoge (outline 2197–2231). The circle uses $I_1(t)/I_0(t)$ and row 1793's bound $e^{-1/(1+2t)}$. Each chosen link occurs once. Its mean can be inserted in the ordered product even when the other matrices do not commute. The operator norm of the product then gives an absolute trace bound $\exp[-n/((6d-5)B)]$ in normalized trace units. The four-dimensional pivot argument already occurs for a transverse tree path in the proof of (13) in the source below. The new point here is the lift at every depth. [Wilson multipliers](gap-solve2-astra62.md) · [Tree-path estimate (13)](gap-seed4-astra62.md) · [Circle bound](gap-floor-fl3-astra62.md)

**PROVED (finite-depth obstruction).** For every such rectangle $R$ under the exact depth-$k$ image $\nu_k$,
$$
 \left|\mathbb E_{\nu_k}r(V_R)\right|
 \le \exp\!\left[-\frac{2b^k}{(6d-5)B}\right].
 \tag{5}
$$
Here expectations use the normalized law. Choose
$$
 k_F=\left\lceil\log_b\!\big(2(6d-5)B\big)\right\rceil .
 \tag{6}
$$
The right side of (5) is then at most $e^{-4}<1/16$. Express $V_R$ as the product of the two plaquettes with their base points brought together. For unit quaternions or unit complex numbers, $s(A)=|1-A|^2/2$ and $|1-AB|\le |1-A|+|1-B|$, so $s(V_R)\le2(s(V_p)+s(V_{p'}))$. Average the rectangle over sites and planes, with the smaller axis index used as the long direction. Each plaquette occurs twice. At every finite depth (5) is strictly below one, so the mean plaquette loss is positive. At $k_F$ we obtain $a(\nu_{k_F})\ge15/64$ and (2) gives $Y_E(\nu_{k_F})\le16$. The argument permits arbitrary fixed trees and weights, including ones that break translation symmetry.

For four-dimensional SU(2) the integer in (6) is $\lceil\log_b(38(1+24y_0))\rceil$. For four-dimensional compact U(1) replace $24$ by $48$. For five-dimensional SU(2) the argument of the logarithm is $50(1+32y_0)$. Formula (6) also applies to compact U(1) in dimension three. The loss of a long transported first moment occurs in each case.

**PROVED (uniform choices, checked by composing the trees).** For the uniform hard face draw one can sample the entire set of crossings before sampling $U$. In each larger cube join its child trees by the selected crossing bonds of its tree on the children. Contracting the child trees leaves exactly that tree, so the joined graph is a spanning tree. Products along its paths cancel the same internal stems. Induction gives a single side-$n$ tree rule with $n=b^k$ and one fine crossing on each macro face. There are $b^{d-1}$ equally likely child faces on any fixed face. Given the child face, induction makes its fine crossing uniform there. The macro crossing is therefore uniform. This is a second check of the fine geometry for the uniform hard kernel.

For one elementary final plaquette take the entry point at an $i$-face of a visited cube and the exit at a $j$-face, $i\ne j$. The entry's distance $t$ in coordinate $j$ from the exit face is uniform on $\{0,\ldots,n-1\}$. The simple tree path across that cube has at least $t$ edges. With $H_*=(6d-5)B$, averaging the pivot estimate gives
$$
 |\mathbb E_{\nu_k}r(V_p)|\le\frac1n\sum_{t=0}^{n-1}e^{-t/H_*}
 \le \frac{1+H_*}{b^k}.
 \tag{6a}
$$
The last inequality uses $e^{1/H_*}\ge1+1/H_*$. Equation (3a) has the same uniform first moment as the hard draw. The simple-cycle expansion therefore gives the same plaquette expectation at every depth for (3a), even though a single output draw has a continuous density when $|A|<1$. The bound applies in $d=4,5$ for SU(2) and on the circle with its own $B$.

**PROVED (a readout of the fields just integrated out).** The following version measures both fields in a step. For every positive coarse plaquette $p$, choose the parallel unit plaquette $\square(p)$ in its base block on the preceding lattice. In block coordinates take its base site to have all coordinates $\lfloor(b-2)/2\rfloor$. Set
$$
 A_p(U)=1+\tfrac12s(U_{\square(p)}),\qquad
 a_A=\frac{\sum_p\mathbb E_{\mu K}[A_p(U)s(V_p)]}
            {\sum_p\mathbb E_{\mu K} A_p(U)} .
 \tag{7}
$$
Use (1) with $a_A$ in place of $a(\nu)$ and call the coordinate $Y_A$. At the bare input take $A_p=1$. Each later step uses its own joint law of the preceding and current fields. Use the ordinary full marginal as the input law for the next step. The insertion changes only the measurement. In particular (X3) remains exact. Any measurable weights between one and two obey $a_A\ge a(\nu)/2$. At (6), $a_A\ge15/128$. The same small-ball bound gives $e_\Lambda(256)<1/32+17/256<15/128$. Hence $Y_A\le64$ for every block in (3), with constants fixed before the volume, in both groups and $d=3,4,5$. This proves a bound on a joint fine/coarse observable even when the fine insertion is correlated with the coarse plaquette.

## A simultaneous logarithmic mean with two end bonds

Use side four with coarse sites $x\in4\mathbb Z^d$ modulo the periods. The base block in (7) is $x+\{0,1,2,3\}^d$. For a coarse edge from $x$ to $x+4\hat\mu$, let $a=x+\hat\mu$ and $c=x+3\hat\mu$. Join $a$ to $c$ by the direct two-bond transport $P_0$. For each $\nu\ne\mu$ and sign $\sigma$, take the transport $P_{\sigma\nu}$ along the detour from $a$ to $a+\sigma\hat\nu$, then to $c+\sigma\hat\nu$, then to $c$. Define the coarse link by
$$
 V_e=U[x,a]\,M(P_0,(P_{\sigma\nu}))\,U[c,x+4\hat\mu] .
 \tag{8}
$$
Use any Borel group-valued $M$ that transforms with the same two endpoint frames as its inputs. Its arguments are only the displayed paths. The choice of function may vary by link and level and may use the preceding law. It is fixed before the field is sampled. For a concrete logarithmic mean, take equal weights $w_i=1/(2d-1)$ on all the paths. When every $r(P_iP_0^{-1})>0$, set
$$
 M=\exp\!\left(\sum_i w_i\log(P_iP_0^{-1})\right)P_0 .
 \tag{9}
$$
Use the principal logarithm on that chart and $P_0$ elsewhere. Conjugation at $a$ preserves the chart and conjugates each logarithm, so (9) has the required covariance on the whole group. If just one longitudinal bond on a detour equals $\exp(tT)$ and all other fine bonds equal one, (9) yields $\exp(w_i tT)$ for small $t$. Thus even its hard output reads side bonds omitted by the straight product. The family also allows an independent central rotation on each output link with any fixed law at that step. The arguments work on the circle with angle logarithms. In five dimensions (9) uses nine paths.

**PROVED (the fine factors which remain).** The sets of fine bonds used by different positive edges in (8) are disjoint. To check this, orient a fine bond positively for the count. A stencil bond running from residue 1 to 2 or 2 to 3 along its own axis modulo four lies on a middle longitudinal segment. Its axis and the nearest multiples of four in its transverse coordinates specify the parent. The end bonds have an endpoint at a multiple of four along their axis and all transverse coordinates multiples of four. A detour connector also has an endpoint at such a multiple along its own axis. Exactly one other coordinate is 1 or 3 modulo four. This gives its parent's longitudinal axis, and the containing length-four interval on that axis specifies the parent edge. The three cases are disjoint. The argument applies on the torus as well. Stencils may share sites.

Expand the two end bonds in (8) by the preceding rule. Continue down their two end branches only. After $k$ steps each final link is an ordered product with $2^k$ distinct bare links interspersed with factors which use none of those link variables. To see this, each end contributes its own two ends and its own middle. The middle and all other edges use disjoint child stencils. By induction they do not read any marked descendant. This is functional disjointness. The bare law still couples fine neighbors through plaquettes. The marked links lie on the final straight segment at offsets whose $k$ base-four digits belong to $\{0,3\}$. Their orientations are positive.

Drop the first and last marked links on every final edge. There are $m=2^k-2$ left per edge. No fine plaquette contains two of these retained links anywhere on the grid. Collinear bonds cannot share a plaquette. Distinct parallel lines are at least $4^k$ apart. Perpendicular grid segments can share a plaquette only through end bonds at a common coarse vertex. Condition on every other bare link and the auxiliary rotations. The Wilson conditional product from (4) now applies to all retained links at once. In the word for each final edge, every fixed intervening matrix transports a central density into a translate of the same density. Equivalently one can move each independent central noise to the end of the word by conjugation. Each final link therefore has a translated central convolution density. Given these data the final links are independent. This statement allows every choice of the middle function in (8), including the off-chart rule.

Put
$$
 \tau=\exp[-(2^k-2)/B],\qquad
 k_M=\left\lceil\log_2(2+6B)\right\rceil .
 \tag{10}
$$
At $k_M$, $\tau\le e^{-6}<1/256$ since $e>8/3$. The conditional fundamental mean of each link has norm at most $\tau$. Thus $|\mathbb E[r(V_p)\mid\text{other data}]|\le\tau^4$ for each final plaquette and $Y_E\le16$. The fine mark in (7) is fixed in this conditioning. Indeed its preceding-lattice bonds lie inside a side-four cube, away from each of the end child links of all final edges. Disjointness of the descendant stencils gives the assertion at the bare scale. Multiplication by the nonnegative mark gives $a_A\ge1-\tau^4$, hence $Y_A\le16$ at $k_M$ too. The same conclusion holds for any nonnegative integrable marks measurable in those conditioning data with positive total mean. These bounds apply in both groups and in $d=3,4,5$ with (4).

**PROVED (other local field measurements).** In the SU(2) representation of dimension $n+1$, the conditional central multiplier from the marked bonds is at most $\tau^n$. On the circle the multiplier at charge $j$ is at most $\tau^{|j|}$. These are the higher-mode versions of (4) from rows 1145 and 1793. For $\tau\le1/256$ their Fourier sums give, for the central factor $p_e$ of each translated density,
$$
 \|p_e-1\|_\infty\le u=\frac{4\tau}{1-4\tau},\qquad
 \|\partial_T\log p_e\|_\infty\le S_*=24\tau .
 \tag{11}
$$
The bounds hold for every unit generator $T$. The derivative costs at most the largest weight of the representation. Translation can conjugate this generator and preserves the bounds. [Character and derivative sums](gap-floor-fl1-astra62.md) · [Circle Fourier sum](gap-floor-fl3-astra62.md)

On any fixed $r$ final links, telescope the difference of the conditional product law and product Haar, replacing one factor at a time. Its total variation distance is at most $ru/2$. Mixing the conditional laws preserves the bound. The same estimate holds after weighting the conditioning data by any nonnegative integrable function of positive mean and normalizing. Given $\epsilon>0$, take $\tau_0=\min(1/256,\epsilon/(8r))$ and $k=\lceil\log_2(2+B\log(1/\tau_0))\rceil$. Then the distance is at most $\epsilon$. This applies in both groups and both target dimensions. It excludes any fixed local readout bounded in such a neighborhood of Haar, uniformly in volume, whose bare value divided by $\log(2+\beta)$ tends to infinity uniformly on the tested boxes. The contradiction is given below. This extension allows many readouts beyond the mean plaquette.

**PROVED (the subtracted Hessian).** Let $H$ be the Hessian of the negative log density at the identity field. All positive links are coordinates and a unit generator satisfies $T^2=-I$. The finite-volume Hessian exists at every depth, including the first. Choose one end descendant per final link. Freeze all other bare links and all auxiliary rotations. In each output $V_e=D_eU_{i(e)}E_e$ the two multipliers are now fixed, and the selected indices $i(e)$ are distinct. This product change of variables preserves Haar. The bare Wilson density evaluated at the substituted links is strictly positive and smooth in $V$. On the finite compact group its derivatives of each order have uniform bounds over the frozen multipliers at fixed volume and $\beta$. Integration gives a strictly positive smooth density, even for Borel $M$. On direction-2 links in one unit colour let $b_q(x)=e^{iqx_1}/\sqrt{|\Lambda|}$, with $|\Lambda|$ the number of final sites. For each allowed $q\ne0$ and the constant wave $b_0$, set $Y_H(q)=(b_q^*Hb_q-b_0^*Hb_0)/(4w)$, $w=4\sin^2(q/2)$. On bare Wilson the curl squared of this transverse unit wave is $w$, and that of the constant wave is zero. Hence $Y_H(q)=\beta/4$ there.

Row 1793 (3) applies to a gauge-invariant mixture of products of translated central factors satisfying (11). That mixture is exactly what the marked-link argument gives. The SU(2) estimate is
$$
 |Y_H(q)|\le \frac{S_*^2 c_*}{(1-2d c_*)^2},\qquad
 c_*=(1-8\tau)^{-2}-1 .
 \tag{12}
$$
The spatial estimate matters because the readout divides by $w$. Conditional on the data, averaging over coarse-site gauges makes each link score have mean zero by global conjugation. The single-site influence is at most $c_*$ along each adjacent edge. Row 1793 (4)–(5) bounds the score covariance by the corresponding nearest-neighbor walk sum. Its squared axial displacement has sum $2c_* /(1-2dc_*)^2$, which gives (12) after subtracting the constant wave. Thus the estimate is uniform also as $q$ tends to zero. At $k_M$, $c_*<1/15$ and $S_*\le3/32$. Equation (12) gives $|Y_H(q)|<1/256$ in four dimensions and $|Y_H(q)|<1/128$ in five. [Spatial estimate and constants](gap-floor-fl3-astra62.md)

For the circle take equal periods in the two tested directions. Every path in (8) has the same endpoints as its direct segment. A constant phase gradient $t/4^k$ on the fine direction-2 links shifts the final direction-2 links by $t$ and fixes the bare plaquettes. At a middle segment all candidates get the same phase, which passes through $M$ by endpoint covariance. Thus the constant wave has zero full Hessian. The upper bound in row 1793 (6) now applies. In the conditional coarse-gauge integral a longitudinal wave is a gauge variation. Subtracting it cancels the diagonal. Passing to the Hessian of the full mixture subtracts a positive score covariance. This gives $Y_H(q)\le S_*^2[2c_* /(1-2dc_*)^2+1/(4(1-2dc_*))]<1/32$ in four dimensions at (10). On the circle we use only this upper bound. Nonnegative Fourier coefficients of the full nonlinear output would be an extra hypothesis for the lower bound in row 1793 (6). [Circle Hessian estimate](gap-floor-fl3-astra62.md)

## Why the step cannot repeat above a finite floor

**PROVED.** Fix any finite floor $y_a$ and finite maximum decrement $D\ge0$ before choosing the coupling or the boxes. Admit arbitrarily large bare $y_0$. Suppose each input in the class with readout $y\ge y_a$ has an exact image in the class with readout at least $y-D$. This is one necessary half of the requested two-sided estimate. For (3) take $k=k_F$ and $C=16$ for $Y_E$ or $64$ for $Y_A$. For (8) take $k=k_M$ and $C=16$ for either plaquette reading, or the appropriate Hessian cap above. Each $k$ is $O(\log(2+y_0))$. Choose $y_0$ so large that $y_0-kD>\max(y_a,C)$, then choose any compatible tori. Induction would keep all $k$ inputs above the floor and give $y_k>C$. The estimates give $y_k\le C$ on every such torus. The finite-volume plaquette readings exist at every step by positivity of the loss and of the marks. A bulk return requires all its intermediate limits to exist. These uniform bounds pass to any such limit, including the small-momentum Hessian limit. For a local coordinate following (11), use its bare value in the induction and its fixed Haar-neighborhood bound for $C$.

The same test works with one explicit scalar function independent of the box. Take $Y=\max(0,1/a_A-1)$, using the unmarked loss at the bare input. For $\beta\ge1$, the proof of (2) with $\epsilon=1/(16\sqrt{\beta})$ gives $e_\Lambda(\beta)\le[1/32+17\log2+(3/2)\log\beta]/\beta$. The quaternion ball has mass above $2^{-17}\beta^{-3/2}$, and the circle ball is larger than that bound. Hence the bare $Y$ grows faster than $\log(2+\beta)$ uniformly. At (6), $a_A\ge15/128$ bounds this readout by $113/15$. At (10), the mark in (7) gives $Y\le\tau^4/(1-\tau^4)$. This checks the conclusion without inverting a finite-volume Wilson curve.

For a coordinate calibrated to bare $y_0$, telescope its $k$ finite readouts. Some decrement is at least $(y_0-C)/k$. If $y_0-kD>C$, a floor for a run restricted to that finite starting band must exceed $y_0-(k-1)D$, or else it requires the contradicted last step. For example, take four-dimensional SU(2), $b=4$ and $y_0=1024$. Equations (6) and (10) give $k_F=10$ and $k_M=18$, since
$$
 4^9<38(1+24\cdot1024)<4^{10},\qquad
 2^{17}<2+6(1+24\cdot1024)<2^{18}.
$$
For the joint coordinate (7) at least one step drops by $96$ or more in the face family and by $56$ or more in the logarithmic-mean family with the specified mark. These are lower bounds on a maximum over steps. The depth of the first such drop can vary.

The same induction excludes a bounded decrement in four-dimensional compact U(1). In five-dimensional SU(2) it also excludes a proposed lower law $y'\ge b y-D$ above a positive floor. In three-dimensional compact U(1) equations (2)–(10) still bound the plaquette readings. At $\beta=0$ the fine Wilson field is Haar. In the concrete sampled-face kernel, conditional on the internal tree links, distinct chosen face links are independent Haar. In (8) disjoint end bonds give the same Haar output. These tests distinguish loss of information in a block from a group-specific response of the thermal law. The proof gives no signed purity gain in the budget $\log(625/457)$.

## The scope at QC3

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex, build on Tadeusz Bałaban’s background-field method. In the supplied source snapshot at `31a47c543775`, outline QC1–QC3 (7957–7987) forms internal contour means, closes all starting-site transports against one straight reference, averages their logarithms and restores that reference. RF10 (20348–20363) asks for the actual lattice trace. RF23 (20760–20779) bounds the cumulative drift of a formed prefix and requires analytic closure to take the next step. CA-I 4136–4207 cites the small-field theorem with a coupling ceiling chosen after its other constants. CA-II 27042–27069 and 27108–27118 assumes the flow and one-loop lemma and explicitly leaves the individual signs open. The coefficient has $N\ge2$ in four dimensions. [Outline QC3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L7957-L7987) · [CA-I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L4136-L4207) · [CA-II](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L27042-L27118) · [Index](sa-index/README.md) · [Index obligations](sa-index/obligations.md) · [Bałaban source record, §3](lit-balaban.md)

**CITED and PROVED (a distinction visible on one bond).** Put only the central crossing pivot of an odd side-$L$ QC3 block at $\exp(tT)$, with $T^2=-1$ in quaternion units and $t$ small. The calculation in the proof of (4.3) of the support-envelope note gives the output $\exp(\lambda tT)$, $\lambda=L^{-3}$. QC15–QC16 (outline 8167–8199) count the $L$ of $L^4$ segments that meet the pivot. A face draw matching this derivative has matrix mean $(1-\lambda)I+\lambda\exp(tT)$ on this configuration. The second derivatives at zero are $-\lambda^2 I$ for QC3 and $-\lambda I$ for the draw. Thus even on the common Cartan subgroup agreement of the tangent does not give (3) for QC3. Nor does the fractional pivot coefficient supply the full group factors in (8). For circle angles the same calculation holds. In the five-dimensional equal-start analogue the fraction is $L/L^5=L^{-4}$. This last comparison defines a five-dimensional test of the map. The source's theorem is in four dimensions. [Earlier single-pivot calculation](support-envelope.md) · [Outline index, QC15–QC16](sa-index/chunk-07.md)

**ARGUED.** Changing the classical head, increasing the pin strength, or controlling every fine bad plaquette leaves (5) and (10) intact for their stated maps. The tests integrate the full Wilson measure and include the hard output. A simultaneous mean across the whole bond can combine information from several paths before one coarse link is formed. QC3 does that. Its finite-coupling decrement requires control of that joint nonlinear response on the reached actions. **GUESSED** remains the status of row 1793's moderate floor for that map and a coupling read from its integrated fields. For the circle and five-dimensional SU(2) an analogous claim would need its own weak-scale law.

## Ladder update

- **FLOOR FL3b — PROVED, hand arguments.** No finite repeat threshold exists for the face kernels (3), including the Poisson kernel (3a), with the Wilson-matched plaquette (1) or the joint fine/coarse coordinate (7). For the means (8), including the logarithmic mean (9), the conclusion holds with either coordinate and also with the subtracted Hessian. Equations (6) and (10) give explicit depths.
- **SU2 S3.** These families fail on the reached Wilson actions even with unrestricted action remainders and exact sector masses. The full starting-site QC3 return and its moderate floor remain open. The circle and five-dimensional results above limit the physical interpretation of the obstruction.
- **Evidence.** This is author-only research text at lane pin `77c402f74382`. The proof uses hand inequalities and the cited finite-volume estimates. The two tree constructions check the geometry in the hard uniform example. The arguments have not had independent review or Lean verification. Every numerical bound has a hand proof. This research text grants no status.

RESULT: No finite repeat threshold exists for whole-face kernels (3), including the Poisson average, or for nonlinear means (8) with the stated integrated plaquette readouts. The means (8) also fail with the Hessian readout. The full QC3 floor remains open.
