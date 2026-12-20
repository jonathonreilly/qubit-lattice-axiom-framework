# PF115. Short plaquette closings after a whole observed tree

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, prefix. Working proof conditional on the local arguments [LR114i §§1–2](likelihood114i.md), [PC114i §§3–5](patch114i.md), [MP114i §2](planes114i.md), [HW114i §§2–4](window114i.md), [RR114i §§2–3](rare114i.md) and the coding and tree calculations [TC114 §§2,6](tensor114.md), [RP114 §3](period114.md), [CP110 (3a)](period110.md). No independent or formal verification. Section 5 separately uses [IP103i (1)](interface103i.md) for the whole table. The required sublinear information estimate on the remaining list and the physical gap are open.

## 1. Which terms can be bounded

Take the ordinary four-dimensional isotropic pure Wilson SU(2) law with probability Haar and cost $\beta(1-\operatorname{ReTr}U_p/2)$, side $s=m^{12}$, $S=s/m$, $V=s^3$, $2d/m\sim C\log S$, $C>0$, $T=4\lfloor s/(4L)\rfloor$, $L\to\infty$, $L\log S=o(S)$. Use the [CQ111 (5)](calibrate111.md) coupling with [RL111 (1)](refine111.md). Only $\tfrac14\log m<\beta\le m^{25/4}$ will be used. All rows and posteriors are at this same coupling and period. In the two-row density $K_d(x,z)K_{T-d}(x,z)/Z_T$ use the true transfer normalized by its top, with all temporal links and both spatial halves. Put
$$
 R=\left\lfloor\beta^{1/8}/\log(2\beta)\right\rfloor,
 \qquad a=\lceil\log(2\beta)\rceil .
$$
Thus $R=o(d)$ and $\sqrt\beta/(R^4\log^2(2R))\to\infty$.

Use all raw row links and the one-link code of TC114 (8) with mesh error one, independent noise on each bit. The following bound also holds with arbitrarily many bits in each of these codewords. For any fixed $A>0$, $0<q<2$, integers $1\le b\le R$, $1\le N\le c_q V/R^3$ with a sufficiently small $c_q>0$, one can read in order

* a whole spanning tree,
* order $V/(\beta\log V)$ long closing links,
* every remaining link in $N$ separated open three-dimensional cubes of side $b$ edges placed as in §4, giving $N b^2(2b+3)$ further links, each closing a unit square with three earlier links.

Read all other links subsequently. Let $J$ denote this initial string on either row and $Z$ the **whole** opposite row. Then
$$
 I(J;Z)\le C_A V^{-A}
       + C_q N\left(\frac{\max(a,b)}{R}\right)^{2q}.             \tag{1}
$$
Consequently the sum in TC114 (3) of the mutual information cells for which **either** index lies in the stated initial list is at most twice the right side of (1). Expand first on one list then on the other, apply data processing to the whole opposite noisy row and add the two bounds using nonnegativity. By TC114 (4) the same upper holds for the sum of expected squared conditional covariances in these cells. Keep every earlier observation of both lists in every later cell.

For example take $b=\lfloor\sqrt R\rfloor$, $q=3/2$. At maximum packing this controls order $V/R^{3/2}$ genuine short closings at cost $O(V/R^{9/2})$. To discard a strip at the price required by [round 114 (1)](sources114-slow.md), put $H=S/(L\log S)$ and use $N=\lfloor HR\rfloor$. This fits since $H R^4=o(V)$. The order $HR^{5/2}$ short closings cost $O(H/\sqrt R)=o(H)$, with their labels retained. One may instead take $b=\lfloor R/f\rfloor$ for $f\to\infty$, $f=o(R/a)$ and maximum packing, paying $O_q(V/(R^3 f^{2q}))$ on order $V/f^3$ links. None of these bounds gives the desired $o(H)$ on the entire table.

## 2. The circular law in the patch comparison

We first supply the finite-period changes to the cited infinite-volume local arguments. All patch radii $r$ used below are $O_D(R\log(2R))$ with $D$ fixed. They are negligible compared to every circumference $n$, even after multiplication by $\log(2\beta)$. Local disintegration and gauge averaging hold directly. LR114i (2) holds here. Its trace Hölder proof works in each direction at its own length, with the last partition comparison costing $O(W+\log\beta)$ at $W=VT$ vertices as in CP110 §2. Indeed the recursive face count on a rectangular torus is still $3W-3$, since the step in dimension $j$ with base size $w$ and length $n$ adds $(j-1)(n-1)w+w-1$ faces. The annuli and the two-copy exchange of LR114i lie inside the torus unchanged. Thus its likelihood bound (1) holds locally.

For MP114i (1) the shifted reading keeps a common color frame along the temporal line through a single spatial root. It suffices to add $O(r\log(2\beta)/n)$ to its log bound. Here is the trace argument, to avoid assuming any thermal matching. Call $U$ the positive row kernel of the unprojected temporal-gauge step, including spatial half weights. Write $P$ for averaging over all vertex rotations and $P_*$ for averaging over all but this one root. Thus $\operatorname{Tr}(P U^n)$ is the ordinary partition function in this axis, before Perron normalization.

Here is the precise shift. Let $\lambda=\sqrt\beta$, $\sum_{je}a_{je}^2=1$ on a patch of side $O(r)$, and $v$ be a fixed unit color. Each $P_{je}(x)$ is a simple path in the lower row from the same root to the initial point of $e$ with length $O(r)$. Write
$$
 W_j(x)_e=\exp[(t a_{je}/\lambda)\operatorname{Ad}_{P_{je}(x)^{-1}}v]\,x_e,\qquad
 K(x,y)=\exp[\beta\textstyle\sum_e(x_e\cdot y_e-1)].
$$
Use zero coefficients off the patch. Suppressing the step index, take $g=K(Wx,y)/K(x,y)$ and $g_2=K(Wx,Wy)/K(x,y)$ as in MP114i §2. Let $U_g,U_{g_2}$ denote pointwise multiplication of the kernel by the respective factors. All commute with $P_*$ since the paths start at the root and $W$ is equivariant for rotations fixing that root. In temporal gauge on the active interval of $h=O(r)$ steps, the expectation of the product of $g_j$ is
$$
 \frac{\operatorname{Tr}(U_{g_1}\cdots U_{g_h}P U^{n-h})}
      {\operatorname{Tr}(P U^n)} .
$$
Indeed put the sole gauge seam on the unused arc by invariance of the Haar integrals, fixing the starting row frame. Insert $P_*$ on the active factors using $P_*P=P$. Trace Hölder at exponent $n$ per step uses $\|P U\|_n^n=\operatorname{Tr}(P U^n)$ on every unused step. For each active step
$$
 \|P_* U_g\|_n
 \le \|P_*U_{g_2}\|_n^{1/2}\|P_* U\|_n^{1/2}.
$$
Indeed write $K(x,y)=\langle\phi(x),\phi(y)\rangle$ by the exponential tensor series. With magnetic half weight $D(x)$ let $A_0,A_1$ send $f$ to the integrals of $D(x)f(x)$ against the features at $x,Wx$ respectively. The mixed compression equals $(A_1 P_*)^*(A_0 P_*)$. Apply Schatten Hölder at $2n$ to these Hilbert–Schmidt maps. Their Gram operators are the indicated positive compressions. No change of variables by $W$ is required.

The estimate in MP114i §2 is pointwise $g_2\le\exp(\sum w_e z_e^2)$, $z_e=\sqrt\beta |x_e-y_e|$, $0\le w_e\le1/24$, $\sum w_e\le C |t|r\sum|a_e|/\sqrt\beta$ for $|t|\le c\lambda/r^{3/2}$. Indeed after a common left rotation is removed from the shifted chord, the norm of its vector change is at most $C|t a_e|\lambda^{-2}\sum_{f\in P_e}z_f$. Drop the negative square of the change in the log kernel and bound each $z_e z_f$ by $(z_e^2+z_f^2)/2$. The largest load on one path edge is bounded via $\sum_e|a_e|\le C r^{3/2}$ on each sheet. Replacing the kernel inside its positive trace integral by this majorant reduces crossing couplings to $\beta(1-2w_e)$ on every repeated sheet. The $P_*$ seam on the resulting invariant kernel fixes just one temporal holonomy to identity. Its ratio to the $P$ seam is at most $C\beta^{3/2}$. Indeed with all other temporal links in that column fixed, multiplication by their product preserves Haar in the last link. Given every other field link its density has the six-staple cap $C\beta^{3/2}$, also at the reduced couplings. Equivalently undo temporal gauge leaving just this holonomy pinned. LR114i (2) with level sets of $24w$ then gives
$$
 \frac{\operatorname{Tr}(P_* U_{g_2}^n)}
 {\operatorname{Tr}(P U^n)}
 \le C\beta^{3/2}\exp(C n\textstyle\sum w_e).
$$
Use zero weights for the unshifted factor. Combining the $h$ bounds costs $O(h\log(2\beta)/n)$ in log for the seam and $O(|t|r^3/\sqrt\beta)$ for the changes, since there are $O(r^4)$ coefficients of joint squared norm one. For adjacent rows $x=D_j$, $y=D_{j+1}$ in this frame put $S_*=\sum_{je}a_{je}\,v\cdot\operatorname{Ad}_{P_{je}(x)}\lambda\operatorname{Im}(x_e y_e^{-1})$. The quaternion real part under the shift has second derivative bounded in magnitude by $(a_{je}/\lambda)^2$. Thus $\sum\log g_j\ge -tS_*-t^2/2$. Either sign of $t$ gives
$$
 \log E e^{tS_*}\le t^2/2+C|t|r^3/\lambda+C h\log(2\beta)/n .
$$
Keeping $P$ on the unused arc makes the exponent of the root cap proportional to $h/n$.

This extra $o(1)$ in log leaves the sub-Gaussian tail bounds on the retained region of HW114i §4 unchanged up to constants. Its tree geometry and the whitening and normalization of PC114i §§3–5 use only the patch and the actual conditional law there. In particular for diverging scales $l\le R$, fixed $D$, we have the two event comparisons with exponents arbitrarily near one, additive $e^{-c r^4}$ and total variation $o(1)$, using $r/l\to\infty$ chosen sufficiently slowly as in HW114i. No statement about an infinite-volume limit of these tori entered this application.

## 3. The color carried by one actual connecting path

Center four-dimensional cubes at a row site. At radius $l$ let $p_l$ be the surface vertex on the positive first spatial axis. The inner record $X_l$ consists of all chords in a tree gauge rooted at $p_l$ in the closed cube. The surface record $Y_j$ at $j>l$ consists of all its surface chords rooted at $p_j$. Use the straight radial path from $p_j$ to $p_l$ with product $B_{jl}$, and set
$$
 X_{l\to j}=\operatorname{Ad}_{B_{jl}} X_l
$$
with conjugation on every chord. Other tree choices at the same root are invertible changes of these coordinates, commuting with common conjugation. The marginal of $X_{l\to j}$ is that of $X_l$ by gauge averaging at $p_j$ and $p_l$. The joint law with $Y_j$ is invariant under **simultaneous** conjugation. The conditional law of $X_{l\to j}$ given all links with both endpoints on or beyond that surface depends only on $Y_j$, by local disintegration and the vertex gauges fixing $p_j$.

For fixed sufficiently large $D$, $j=Dl$, write $P_1$ for the joint law of $(X_{l\to j},Y_j)$ and $Q_1$ for its marginal product. Uniformly along $a\le l\le R$, we claim
$$
       \limsup\int(dP_1/dQ_1-1)^2\,dQ_1\le C D^{-4}.               \tag{2}
$$
This differs from RR114i (2), which forgets the relative frame.

First, the two records and the straight segment can be included in one HW114i tree. Put singleton coordinate cuts at the faces and along the transverse coordinates of the line. Connect the inner cells and the surface cells separately, then connect these two trees by the straight intermediate cells on the axis, before spanning the other cells. The number of coarse pieces stays bounded. In the patch gauge each chord is recovered by exponentiating the additive circulation divided by $\sqrt\beta$. Both records have the same remaining root rotation, possibly depending on the field. An additional independent **common** Haar conjugation returns their true joint law, by simultaneous invariance. Thus §2 gives the same event and variation comparisons as RR114i to the unrotated Gaussian circulation lists with this mapping. Their whitened cross covariance has Hilbert–Schmidt norm $\le C D^{-2}$ by RR114i (3), since the tree connector cancels from each additive circulation. Formula RR114i (4) gives squared likelihood distance $O(D^{-4})$ after mapping, and bounded moments of any fixed prescribed order for sufficiently large $D$. No separate averaging of the two colors is available.

For the very small events needed in transporting this estimate, condition on every link except one strictly intermediate path edge. Neither local untransported record uses it. Its density is at most $C\beta^{3/2}$. Replacing that one edge by independent Haar gives the law of the two records with their relative orientation randomized. That law is obtained by a separate channel on each original raw record, and its marginal product is exactly $Q_1$. Thus by LR114i (1), for arbitrarily fixed $\theta'<1$ close to one and sufficiently large $D$,
$$
        P_1(E)\le C\beta^{3/2} e^{C_{\theta'} l^4} Q_1(E)^{\theta'} .
$$
The prefactor is absorbed on $Q_1(E)\le e^{-c' r^4}$ when lowering the exponent to $\theta<\theta'$, since $l\ge a$ and $r/l\to\infty$. Above this threshold use the section and Hölder comparison of RR114i §3, choosing $c'$ small enough for its additive error. This gives $P_1(E)\le C Q_1(E)^\theta$ for $\theta>2/3$ and hence a bounded third likelihood moment. The truncated quadratic variational formula of RR114i §3 transfers the Gaussian squared distance and proves (2). The constant in the right side of (2) is absolute from the Gaussian estimate. Only the cutoff threshold needs to depend on fixed $D$.

Choose $D$ so large that the square root of the bound in (2) is strictly below $D^{-q}$. For large cutoff the centered conditional expectation operator from the inner record to the outer surface has Hilbert–Schmidt norm at most $D^{-q}$, uniformly for the scales used, by (2) on any violating sequence. Its kernel is $dP_1/dQ_1-1$. The same bound holds on centered operator norm.

To iterate, write $h(y)=E[f(X_{l\to j})\mid Y_j=y]$. Simultaneous invariance gives
$$
 E[f(\operatorname{Ad}_g X_{l\to j})\mid\mathcal E_j]
      =h(\operatorname{Ad}_g Y_j)
$$
for any transport $g$ measurable on the exterior $\mathcal E_j$ including the surface. One may take the conditional kernel from the finite positive density, equivariant by gauge change of variables. In particular take $g=B_{kj}$ to go to the next radius $k=Dj$. Since $Y_j$ is a based subrecord of the whole cube at $j$, this is exactly the composition of two centered operators with an isometric inclusion. Use the Hilbert–Schmidt bound once and the operator bound at every later step. With $l=\max(a,b)$, $J_*=lD^{\lfloor\log_D(R/l)\rfloor}$, this gives
$$
 I(X_{l\to J_*};\mathcal E_{J_*})
 \le C_q (l/R)^{2q}                                               \tag{3}
$$
when at least one step fits, by $D_{\rm KL}\le\chi^2$. When none fits, use one step to $Dl$ and allow outer radii up to $DR$, changing the packing constant. For an exterior-measurable continuation $g$, compare the new conditional distribution to the original invariant marginal $\mu_l$ of $X_l$. Then
$$
 I(\operatorname{Ad}_g X_{l\to J_*};\mathcal E_{J_*})
 \le E\,D_{\rm KL}(\mathcal L(\operatorname{Ad}_g X_{l\to J_*}\mid\mathcal E_{J_*})\Vert\mu_l)
 =I(X_{l\to J_*};\mathcal E_{J_*}).
$$
The inequality drops the divergence of the new marginal against $\mu_l$. The equality follows from invariance of $\mu_l$ for each fixed rotation. The same argument applies at $Dl$ in the single-step case.

## 4. Placing the cubes and retaining the common posterior

Reserve a slab of width about $s/3$ for the long links. Use the RP114 §3 tree there on nonwrapping first-axis chains, with odd lines segmented at lengths between $\ell=\lceil C_A\beta\log V\rceil$ and $2\ell$. Attach each odd path to its preceding even line at the start, retaining the transverse base tree. Use only the missing terminal links between successive segments, omitting the last terminal on each open chain. Since $\ell=o(s)$, the count remains of order $V/(\beta\log V)$. Their based products, successively and with the opposite row fixed, have density $1+O(e^{-c\ell/\beta})$ against Haar by RP114 §3. Each costs at most $O(e^{-2c\ell/\beta})$ in information by using Haar as trial reference. Increasing $C_A$ suffices for (1).

Place $N$ centers in another slab on a grid of pitch $10DR$ with margins. For each, take the open spatial cube $[0,b]^3$ based on its center, rooted at $p_b$. Include a local spanning tree as in CP110 §2 without wraps. Its chords can all be ordered as unit-square closings by the same recursion, first completing the base, then propagating transverse edges one layer at a time. The count is $3b(b+1)^2-(b+1)^3+1=b^2(2b+3)$. Attach each little tree by the straight axis out to the boundary of its spatial box of radius $2DR$. Take a common exterior tree connecting the attachment ends and the long-link slab tree, based outside all boxes. Such a tree exists since the separated boxes have connected complement, with their boundary included. Extend the resulting tree to every unused vertex by adding one new vertex per edge. Thus paths to each of the other clusters and all earlier long products stay outside the present box.

For the initial **raw** row list, replace every off-tree edge by its based product at the common root. This is invertible given the tree. Rooted vertex gauge averaging makes all tree values product Haar independent of these based products and of the opposite row. Hence one may drop the tree in computing just this initial information. The based products of a new cluster are a function of its cube record transported along the radial path and then conjugated by the common exterior continuation. Every earlier cluster product and the opposite row are in that exterior. By the chain rule the additional information against the opposite row given those earlier products is at most the information against their union with the opposite row, hence at most (3). This argument takes the entire cube at once, so prior edges **inside** the cube do not require conditional estimates at each bit. Sum and apply data processing to the entire actual initial noisy list. This proves (1).

## 5. A bound on the whole table from an earlier period

This separate consequence uses the spatial-first pressure comparison [IP103i (1), §§4–5](interface103i.md) at eac415d75, with the dispersion and normalized momentum integral of [LA103i §1](layers103i.md) at fde89060d. It does not need the patch comparison of §§2–4. For $J_\beta=\log(2\beta)$,
$$
 \frac1V\sum_{i,j} E c_{ij}^2\le\frac{I(X_0;X_d)}{V}
       \le C\beta^{-9/22} J_\beta^{3/2}.                           \tag{4}
$$
This holds on the actual ordinary circle of §1. It is a vanishing upper **per spatial site**, still far larger in total than the required order $H$.

Indeed use $p_{s,v}=(Vv)^{-1}\log\mathcal Z_{s,v}$ with unnormalized Wilson partition integral, $p_{s,\infty}=V^{-1}\log\lambda_s$ with the actual Perron value, and $p_v,p_\infty$ for their respective spatial limits. Compare one torus of spatial side $k s$ with $k^3$ independent side-$s$ tori, at the same period, identifying the positive links by their starting sites. At most $C k^3s^2v$ plaquettes cross spatial joins, each changed cost at most $2\beta$. Thus $|p_{s,v}-p_{ks,v}|\le C\beta/s$ uniformly. This also holds for $v=\infty$ by taking the trace limit at fixed $s,k$. Let $k\to\infty$ separately in these bounds. For normalized log heat $G_{s,u}$,
$$
 G_{s,u}/V=u(p_{s,u}-p_{s,\infty})\le a_\beta(u)+C u\beta/s,
 \qquad a_\beta(u)=u(p_u-p_\infty).
$$
The input IP103i (1) is the **absolute error** uniform in integer $u\ge4$ at large $\beta$,
$$
 a_\beta(u)=6\pi^{-3}\int_{[0,\pi]^3}-\log(1-e^{-u\omega(p)})\,d^3p
   +O(u\beta^{-6/11}J_\beta^2+\beta^{-5/11}J_\beta),
 \quad \omega(p)=2\operatorname{asinh}\sqrt{\textstyle\sum_i\sin^2(p_i/2)} .
$$
The integral is $O(u^{-3})$ by $\omega\ge c|p|$ and radial scaling, using the integrable logarithm at zero. Take $u=\lfloor\beta^{3/22}/\sqrt{J_\beta}\rfloor$. This uses no asymptotic equivalence from IP103i (2), which requires strict slack. The three terms are $O(\beta^{-9/22}J_\beta^{3/2})$ and $u\beta/s$ is smaller since $\beta^{34/22}/s\to0$ under RL111 (1). Also $u=o(d)$, $d=o(T)$. By TC114 (1), discarding the nonnegative discrepancy and using monotonicity,
$$
 I(X_0;X_d)\le \frac{T}{T-2d}\,G_{s,2d}\le \frac{T}{T-2d}\,G_{s,u}.
$$
The first inequality of (4) follows by the coding data processing and TC114 (3)–(4). All limits in the pressure input were taken at fixed coupling before inserting the finite calibration.

## 6. Independent conditional samples

For each pair of bits use the common exterior in TC114 (5) with both normalizing integrals and both earlier likelihoods. The strip proof bounds a sum before removing any of its nonnegative cells. It makes no independence assertion after the prefixes are imposed. For a fixed cell and fixed prefixes, a sample $Y$ of the conditional covariance $c$ is
$$
           Y=(a(H_1)-a(H_2))(b(H_1)-b(H_2))/2 .
$$
Here $H_1,H_2$ are independent draws of the **same joint posterior** of the exterior of the two tested links. The functions $a,b$ are the two bit means at that exterior with the local likelihoods included. One can equivalently use the actual pair of next bits on each conditional draw, since the two interiors given the common exterior do not interact. Thus $|Y|\le1/2$, $EY=c$. Giving the two means independent fields before taking their covariance always gives zero. Reusing a single difference product for its square adds variance.

**Sampling consequence of a sum bound.** Take any $J$ cells, $0<\xi\le B\le J$, $0<\eta<1$, with $\sum E c_{ij}^2\le B$. For all or the remaining cells one may use (4), for instance $B=\min(J,V\beta^{-9/22}J_\beta^2)$ for sufficiently large cutoff. An unbiased estimate of this sum with absolute error at most $\xi$ except on probability $\eta$ uses
$$
 O\left(\frac{JB}{\eta\xi^2}\log^3(2J/B)\right)                     \tag{5}
$$
ordinary and conditional draws. The same bound applies to the exact sum of the corresponding entropy cells. This improves the direct $O(J^2/(\eta\xi^2))$ count when $B/J$ is small.

Put $\delta=B/J$, $K=\lceil\log_2(1/\delta)/2\rceil$, $t_i=2^{-i}$, $0\le i\le K$. Draw a uniform cell and both its prefixes using one ordinary circle. At each $i<K$ take an independent pilot average of $\lceil 8t_i^{-2}\log(2(K+1)/\delta^2)\rceil$ draws of $Y$ at those prefixes. Stop at the first $i$ where the absolute pilot exceeds $t_i$, stopping at $K$ by default. Except on conditional probability at most $\delta^2$, every pilot differs from $c$ by at most $t_i/4$. Indeed the log moment generating function of $Y-c$ has second derivative at most $1/4$ by its range under each tilt. The two exponential tails of an average of $n$ such samples at tolerance $x$ total at most $2e^{-2nx^2}$.

Use a **separate experiment per scale** $i$, generating the pilots only as far as needed to decide if the stop is exactly $i$. A trial at that scale returns zero otherwise. On that stop multiply two fresh independent averages of $\lceil t_i^{-2}\rceil$ draws of $Y$. The sum of the trial means over scales is exactly $E c^2$ at the random cell. This is because the stop probabilities partition unity even on inaccurate pilots, and neither fresh average enters the decision.

The second moment of a trial at scale $i$ is at most $C t_i^2\delta$. Indeed given the cell, prefixes and pilots it is at most $(c^2+t_i^2)^2$ on the stop. On accurate pilots that stop implies $|c|\le 5t_i/2$ and, except at the last scale, $|c|\ge3t_i/4$. Thus the bound averages to $O(t_i^2 E c^2)$ except at the last scale, where $t_K^2\le\delta$ suffices. Pilot failures cost $O(\delta^2)=O(t_i^2\delta)$ since $t_K^2>\delta/4$.

Independently average $\lceil C (K+1) t_i^2\delta J^2/(\eta\xi^2)\rceil$ trials per scale, sum and multiply by $J$. Chebyshev gives the claim by choosing $C$ sufficiently large. Each trial costs $O(t_i^{-2}\log(2/\delta))$ draws by the geometric sum, and $\sum_i t_i^{-2}=O(1/\delta)$, giving (5). For exact entropy multiply the nonzero trial also by the independent conditional estimate of its Taylor weight in TC114 §3. For each table entry draw $t$ uniform and count independent trials to first success with probability $(1-t)u_a+t w_a$, using fresh joint or product draws. Sum the four counts weighted by $1-t$. Each success probability is at least $1/16$, giving bounded expected cost and bounded second moment. The estimate remains unbiased and (5) then counts **expected** draws.

**No upper needed to test a fixed threshold.** Let $F$ denote either actual sum. Use the same scheme with any $0<B\le J$ and $\xi=\varepsilon B$, $0<\varepsilon\le1$, without assuming $F\le B$. The scale second moment is now at most $C t_i^2\max(B,F)/J$, since $E c^2\le F/J$ in both cases. The same trial counts therefore give variance at most $\eta\varepsilon^2 B\max(B,F)$ for the estimate of $F$. With failure probability at most $\eta$ the absolute error is at most $\varepsilon\max(B,F)$, at cost
$$
 O\left(\frac{J}{\eta\varepsilon^2 B}\log^3(2J/B)\right).
$$
Thus one can test at a prescribed fraction of $H$ even without (4). For example $B=H/2$, $\varepsilon=1/4$ and the threshold $3H/4$ separate $F\le H/2$ from $F\ge 2H$ at a given cutoff. This gives no asymptotic certificate from finitely many cutoffs.

For independent replicated tables, adding independent estimates multiplies the variance by the copy count, whereas reusing one estimate multiplies it by the square of that count. The crude Haar rejection bound per conditional draw is $e^{12\beta VT}4^{2M}$ in expected proposals with at most $M$ observations per list. There is no efficient Wilson sampling assumption or mixing guarantee here.

**Exact controls outside Wilson theory.** To test the root projection, take $U$ on two signs with diagonal $3/4$, off-diagonal $1/4$, $P$ uniform averaging, $P_*=I$. For $B$ diagonal with entries $3/2,1/2$, use the mixed Gram $U_g=BU$ and shifted Gram $U_{g_2}=BUB$. The trace ratio with two active steps and any nonempty projected return is $9/8$, by the sign eigenvalue $1/2$. Inserting $P$ also between the two active steps gives 1. For the sampling check let the exterior be a fair bit and let the two signals equal that bit before independent flips of probability $1/4$. Their covariance is $1/16$. The single difference product divided by two is $1/8$ with probability $1/2$ and zero otherwise. Its second moment $1/128$ is twice the desired square. These are hand identities only.

**Failures and limits.** With one isotropic pair of three-dimensional standard normal vectors of component correlation $u$, the unrotated squared likelihood distance is $(1-u^2)^{-3}-1=3u^2+O(u^4)$. Independent color rotations remove the entire bilinear term, leaving $O(u^4)$. Thus the stronger exponent of RR114i cannot be imported by forgetting the connecting path. For the nonzero massless oscillators of [OM114 §3](midpoint114.md), order $(S/\log S)^3$ modes have correlation at least $1/(2e)$ and so fail the $o(H)$ information test. Yet even this massless order is compatible with the size of (4). Indeed at $\omega_j=2\pi|j|/S$, $j\ne0$, put $x=e^{-\omega_j d/m}$, $y=e^{-\omega_j(T-d)/m}\le x$. Then $1-r_j^2=(1-x^2)(1-y^2)/(1+xy)^2$, so the mode information is at most $\log\coth(\omega_j d/m)$. The sum is $O((S/\log S)^3)$ by radial shells, using logarithmic growth at zero and exponential decay at infinity. On RL111 (1) the total upper scale in (4) is at least $m^{36-225/88}$ in order, with exponent strictly larger than 33. A lone mode of energy $S^{-2}$ at $L=\log S$ can pass the $o(H)$ test at $O(\log S)$, leaving the separate area test indispensable. Neither control has been identified with a Wilson law.

Once earlier products cross the very annuli being used, they need no longer be exterior functions. Equation (3) does not pay for those additional pins. This is the failure of repeating the packing argument on the rest of the row.

## 7. Keep the cap on the remaining two-prefix response

Apply [QT115 (4)](quantile115.md) on the same two coded rows. Write $M$ for their common length and $B_0$ for the right side of (1). At their actual prefixes set
$$
 V_*=\sum_{i,j\ {\rm outside\ both\ initial\ strings}}c_{ij}^2 .
$$
This is random. For $1\le n\le M$ one has
$$
 A_n(d)\le C(1+B_0)+C E\min(n,\log(2M)V_*).                       \tag{6}
$$
The short-loop cost here has **no** extra logarithm. This is also valid for any lag used in QT115 with both arcs longer than the patch diameters, applying §§1–4 at that lag. The upper from §5 alone still falls short.

Indeed in predicting bit $A_i$ with its own earlier list fixed, expose $C_1,\ldots,C_M$ in order on the opposite side. Write $q_j$ for the current probability of $C_j=1$ given both earlier lists. The prediction changes by
$$
             c_{ij}(C_j-q_j)/(q_j(1-q_j)).
$$
The sum of expected squared total changes over the early $i$ is bounded by a constant times $I(J_A;C)$ by the binary entropy chain. For the other $i$, first charge the changes from $J_C$ in the same way by $I(A;J_C)$. Both cost $O(B_0)$. This keeps the labels in every subsequent prediction.

For each remaining $i$ the sum $D_i$ of the remaining changes has conditional exponential estimate
$$
 E\exp(\lambda D_i-4\lambda^2 V_i)\le1,\qquad
 V_i=\sum_{j\ {\rm remaining}} c_{ij}^2 .
$$
The increments have mean zero and conditional range at most $16|c_{ij}|/3$, so the tilted-variance proof in §6 applies. Peel $V_i$ into $[0,M^{-4}]$ and subsequent doubling bands up to $M$. On a band of upper end $v$, the probability of $|D_i|>\sqrt{K v\log(2M)}$ is at most $2(2M)^{-K/16}$ by choosing $\lambda$ of the appropriate sign and magnitude $\sqrt{K\log(2M)/v}/8$. Union over $i$ and bands with large fixed $K$. Outside probability at most $M^{-4}$, $\sum_i D_i^2\le C\log(2M)(V_*+M^{-3})$. Use $(x+y)^2\le2x^2+2y^2$, the cap and QT115 (4) to obtain (6). The argument never stops one martingale by looking at future bits in another. Controlling only the mean under independently resampled prefixes would not justify this bound on histories.
