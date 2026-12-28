# SC254. Replacing just the observed part of a Wilson cylinder

28 December 2026 UTC. Working argument, OpenAI. Use the stationary finite-side Wilson problem of [LC253 §§1–2](cylinder253.md) with the inputs of [LL247 §§2,4](local247.md). In particular the ordinary mean [DA33.1](divergence33.md), its uniformity over the temperature interval, the cell reflection and transfer inputs are hypotheses here. No framework axiom, selected phase or matching input.

## 1. Statement

Isotropic pure SU(2), probability Haar, $H_p=\beta(1-\operatorname{Re}U_p)$ once per face, with quaternion real part equal to half trace. Take stationary time first on the spatial torus $8\mid s$, using temporal gauge, both spatial half weights, positive Perron conjugation and division by the top eigenvalue on every bond. Let $P$ be that Markov operator. Use $m\to\infty$, $s/m\to\infty$, $\beta\asymp\log m$. For fixed $a$, take any real spatially gauge-invariant unit $f$ with $\langle f,(I-P)f\rangle\le a/m$.

Read all spatial links in a cube of side $r$ on $T$ consecutive rows. Tilt by $f^2$ on the row immediately before the padding below. Write $\mu_f$ for the law of these data. For integer
$$
 1\ll L\le\beta^{1/8},\qquad 1\le r\le L/100,\qquad
 1\le T\le\beta^2,\qquad n=(T+r)r^3
$$
there is one probability $\sigma$ independent of $f$ such that
$$
                  D(\sigma\Vert\mu_f)\le C_a n L^{-4}.              \tag{1}
$$
The conclusion includes at most $\beta^2$ patches within a common window of length at most $\beta^2$, with disjoint padded spatial boxes including their boundaries, a common initial tilt and the sum of the costs. Use a product reference. Randomized postprocessing common to the tilts is allowed. No lower bound on the support probability of $f$ is required.

**Why compare only some variables?** The uniform cubic bound in [AX253 (4)](axial253.md) has a term $(T+L)L^9(\log\beta)^{3/2}/\sqrt\beta$. Even squaring a local error per link and paying over the whole box can lose the volume ratio when $r=1$. Instead keep the actual marginal of the unused coordinates. A conditional entropy enters with a minus sign. It pays for moving the remaining coordinates to their Gaussian law. The two risks are a large derivative on the terminal axial layer and an order-one color rotation across a long interval.

## 2. The axial chart and its two different kinds of edges

Restore time links on an open segment as in LC253 §2. The invariant tilt and both Perron ends leave the ordinary Wilson conditional density inside. The output kernel gauges internal temporal links to identity and randomizes the starting vertex frames by independent Haar. Gauge-equivalent inputs give identical output laws. Indeed the resulting frames can differ only by time-constant spatial vertex rotations, under which the actual reading law is invariant. Thus a common law up to gauge on the patch, including its time links, suffices.

Surround the cube with a box of spatial side $L$ with margins at least $L/4$, and add $L$ rows at both ends of its time interval. Condition on the exterior, including the tangential boundary links. A free edge before gauge fixing has an interior endpoint. No face uses variables from two such boxes. Use coordinates $(x,y,z,t)$, taking $x$ first in the axial fixing. On each time slice, paths from the low spatial corner run in order $y,z,x$ up to $x=L-1$. For $x=L$ run $x,y,z$ from the corner. Connect the corners along their temporal column. These paths along the boundary to boundary vertices stay there, including on the caps. They form a tree by consistency of prefixes. Interior vertices attach in straight lines from $x=0$. Set the tree to identity, using only exterior data for the boundary gauge. Conditional on the tree variables the remaining reference is product Haar by endpoint translations, and the interior tree variables disappear. This is the axial fixing principle of Sourav Chatterjee [§9](https://arxiv.org/pdf/1602.01222#page=20) with several attachments to a fixed boundary.

Call the $x$ edges from $L-1$ to $L$ terminal, denoted by $\tau$. All other edges are regular. Each framed regular link closes a loop of length $O(L)$ filled with $O(L)$ plaquettes. Move the appended transverse edge past later runs, or move the time step past the spatial path. The tree uses the same convention on every slice. Terminal loops can require $O(L^2)$ plaquettes. Indeed the two orders for reaching the far plane differ by swaps of whole runs. All these fillings use a bounded number of rectangles with bounded multiplicity. The paths retain this property on a four-box of side a fixed multiple of $L$.

Put $\lambda=\sqrt\beta$, $\ell=\sqrt{\log\beta}$. LL247 §2 gives for every relevant cell $c$
$$
 E_f \tfrac14\sum_{p\subset c}H_p\le 9/2+C_a/\lambda,\qquad
 \Pr_f(H_p>h)\le C_a e^{-c_0 h}+O_a(\mathrm{poly}(\beta)m^{-1/2}).  \tag{2}
$$
Here and below shifting the tilt by $j=O(\beta^2+L)$ rows costs at most $2\sqrt{2ja/m}$ in first norm. We may move it outside an auxiliary box to bound **unconditional** moments of polynomially bounded observables and then return it. Use (2) before truncation for moments of any fixed order, since $H_p\le2\beta$. No reflection under $f^2$ is being assumed.

Use $q(z)=(\sqrt{1-|z|^2/\lambda^2},z/\lambda)$ on links, with zero tree values. Let $d$ be the linear curl. Take a convex chart $D$ on free coordinates, extended by the given boundary, specified by
$$
 |z_{\rm reg}|\le C_0 L\ell,\qquad |z_\tau|\le C_0 L^2\ell,\qquad
 |(dz)_p|\le C_0\ell.                                               \tag{3}
$$
All bounds are componentwise in edges or faces with Euclidean color norm. For sufficiently large fixed $C_0$ even the chart with constants divided by ten holds except with probability $O_a(\beta^{-300})$. For links use (2), the chord triangle inequality for the fillings and a union bound. A crude product expansion for the scaled curl would lose $O(L^4\ell^2/\lambda)$, which need not be $O(\ell)$ at the endpoint. For the curl bound use the imaginary part of the difference of **two paths of length two** around the face. On a terminal face choose one terminal and one regular link in each path. Its scaled error is at most $C(L^3\ell^2/\lambda+L^6\ell^3/\lambda^2)=o(1)$, by quaternion multiplication. The chord of the difference is the plaquette chord. Increasing fixed constants, all estimates hold on auxiliary boxes as well.

Keep exteriors for which the conditional small-chart probability is at least $1-\beta^{-140}$, including the boundary condition in the event. Omitted probability is $O_a(\beta^{-160})$ per box. Let $\nu$ denote the true conditional restricted to $D$, normalized, and $u=E_\nu z$ including the boundary. Below, averaging over good exteriors and $\nu$ increases upper bounds on nonnegative moments by at most a bounded factor. This also applies after jointly requiring goodness. The log cost of these restrictions is negligible. Very small error terms below allow any fixed number of powers needed for the indicated dimensions, at most $C(T+L)L^3=O(\beta^3)$ per cylinder.

Use the Hilbert norm $|v|_d=\|dv\|_2$ on free variations with zero boundary and tree. In ordinary counting norms,
$$
 \|v_{\rm reg}\|\le CL |v|_d,\quad
 \|v_{\rm reg,near}\|\le C\sqrt L |v|_d,\quad
 \|v_\tau\|\le C L^{3/2}|v|_d.                                    \tag{4}
$$
The middle bound is on the regular sides of terminal faces. A transverse value at $x<L$ is the sum of the $x$-transverse curls along its strip from zero. At the last layer this costs just $\sqrt L$ in norm. Regular variations at $x=L$ vanish. The transverse differences of the terminal values are controlled by the last strip values and terminal curls, hence cost $C\sqrt L$ in norm. A one-dimensional sum from a transverse **spatial** boundary gives the last estimate, independent of $T$. In particular a single regular evaluation has norm at most $C\sqrt L$. Subtracting a gradient zero on the boundary can set all interior tree variations to zero, so the curl image is unchanged.

## 3. Uniform convexity and the cost of a derivative

Let $V$ be the negative log chart density before normalization, including Haar. Use orthonormal coordinates for $|\cdot|_d$. Write $R(z)=V(z)-|z-u|_d^2/2$. On (3), also with any fixed enlargement,
$$
 \|\nabla^2 R\|_{\rm op}\le C L^{5/2}\ell/\lambda=o(1).             \tag{5}
$$
We will also use, **after** the moment improvement in §4, for any deterministic unit $h$ in this metric,
$$
              E_{\rm ext} E_\nu \|\nabla^2R\, h\|^2
                        \le C_a L^4/\lambda^2 .                     \tag{6}
$$
Here are details including the distinction between the two estimates.

Write the action of a face as $|F|^2/2$ with $F=\lambda(q_1q_2-q_3q_4)$ for the two paths with a common start and finish. Inversions negate chart coordinates. The imaginary derivative is $d+E$ with orientation chosen accordingly. For a product $q(b)q(c)$ its scaled imaginary part is
$\sqrt{1-|c|^2/\lambda^2}\, b+\sqrt{1-|b|^2/\lambda^2}\, c+b\times c/\lambda$.
In $E$ the first-order coefficients on regular faces are $O(L\ell/\lambda)$. On terminal faces they are $O(L^2\ell/\lambda)$ on a regular variation and $O(L\ell/\lambda)$ on a terminal one. By (4) these give (5)'s size. Remaining coefficients are $O(L^4\ell^2/\lambda^2)$, costing $O(L^{11/2}\ell^2/\lambda^2)$ even on terminal variations. This last bound is $O(L^2/\lambda)$ since $L^4\le\lambda$.

For the scalar component use the unit length of both products. Each lies within $C L^2\ell/\lambda$ of identity and $|F|\le C\ell$ by (3) and the refined product estimate. Subtract the derivatives of the positive square root at the two product vectors. This gives
$$
 \|D F_{\rm real} v\|\le
 C(L^2\ell/\lambda)\|(d+E)v\|+C(\ell/\lambda)\|v\|.
$$
Consequently the scalar derivative squared and $E^*E$ cost at most $C L^5\ell^2/\lambda^2=O(L^2/\lambda)$ in operator norm. It would be wasteful to estimate the two scalar derivatives separately.

The other Hessian term is $F\cdot D^2 F$. Its leading imaginary contribution pairs the two variations **on different edges of one path** with coefficient $O(|F|/\lambda)$. This costs $CL^2\ell/\lambda$ by (4), since there is no terminal-terminal product. Other imaginary second derivatives cost $O(L^2\ell/\lambda^2)$ per coefficient. Scalar second derivatives cost $O(1/\lambda)$ but $|F_{\rm real}|\le C L^2\ell |F|/\lambda$. In both cases the form costs $O(L^5\ell^2/\lambda^2)$ using (4). The negative log Haar term $\tfrac12\log(1-|z|^2/\lambda^2)$ per free edge costs $O(L^3/\lambda^2)$ in Hessian norm. This proves (5).

For (6) it remains to average only the first-order terms $d^* E+E^*d$ and the mixed imaginary contribution just described. The bounds used from §4 are
$$
 \|z_{\rm reg}\|_{L^2}\le C_a\sqrt L,\qquad
 \|z_\tau\|_{L^2}\le C_a L,\qquad \|F_p\|_{L^2}\le C_a               \tag{7}
$$
per edge or face. In each bilinear term evaluated on $h,v$, first take counting Cauchy against the unweighted $v$ factor using (4), then square and average the coefficient on the deterministic $h$ factor. Incidence is bounded. Thus the first-order bounds above hold with the coefficients $L\ell,L^2\ell,\ell$ replaced by $\sqrt L,L,1$ respectively, for either position of $h$. The three products for the derivative error are bounded by $C_a(\sqrt L\,L+L\sqrt L+\sqrt L\, L^{3/2})/\lambda$. The mixed term costs $C_a L^2/\lambda$. This proves (6) without taking an expectation of a maximum.

We use the variance inequality $\operatorname{Var}_\nu g\le 2E_\nu|\nabla g|^2$, also under linear tilts, by (5). This is the strongly convex case of the Brascamp–Lieb inequality, see Saumard and Wellner [Prop. 10.1(b)](https://arxiv.org/pdf/1404.5886#page=47). For the convex restriction, extend $V-|z-u|_d^2/4$ in affine coordinates by the supremum of supporting planes on the chart, then add the quadratic back and penalize by $j$ times squared distance to the chart. Smooth the convex terms by convolution, apply the inequality on full space, take the smoothing radius to zero then $j\to\infty$ by domination by a Gaussian times a constant at fixed dimension. Here the norm on affine coordinates uses any fixed origin. The functions tested are linear or smooth near the compact chart and can be extended with cutoffs. Integrating the tilted variance twice bounds the centered log moment generating function of a linear reading by its squared dual norm times the squared parameter. This gives sub-Gaussian tails in that norm.

## 4. Two passes on the tilted law

We need a pointwise conditional mean estimate for **regular interior** faces. The following argument prevents a volume loss from the terminal layer. First work on a four-box of side $B\asymp L$ with the above axial tree and the tilt outside. All constants can depend on fixed margins. Write $P_D$ for the projection onto scalar curls of zero-boundary variations, as in LL247 §4, independent of the chart restriction. For a face $p$ at depth $\ge c B$ choose $dv=P_D e_p$ with
$$
                   \|v_\tau\|^2\le C L,\qquad
                   \|v_{\rm reg}\|^2\le C L^2 .                    \tag{8}
$$
Indeed before fixing the tree take $v^0=\Delta_1^{-1}d^*e_p$ with relative boundary conditions. Here $\Delta_1=d^*d+d_0d_0^*$, $d_0$ is the gradient of interior vertex functions zero on the boundary. The right hand side is orthogonal to gradients, so the solution is as well and $dv^0=P_D e_p$. On edges in direction $i$ the Laplacian is the sum of $DD^*$ along $i$ and $D^*D$ transversely, where $D$ differences a zero-endpoint function. The mixed differences cancel between the two products. The eigenvectors are products of normalized edge cosines at half-integers ($0\le k_i<B$) and transverse vertex sines ($1\le k_j<B$), with eigenvalue $\sum_j4\sin^2(\pi k_j/(2B))$. Each curl evaluation is bounded by $C B^{-2}|k|/B$ on these vectors, by differencing a sine. Thus
$\|v^0\|^2\le C B^{-4}\sum_k B^2/|k|^2\le C$ by four-dimensional shell counting. Gauge fixing by a gradient along each axial line leaves its sum on the terminal edge, proving (8) with (4).

Write $Y_p=\lambda\operatorname{Im}U_p$ in the tree frame. Work first on the **whole compact group** at fixed exterior. For a color component $Y$, translate the free edges on the left by $\exp(t v_e b/\lambda)$ with the same imaginary unit $b$ and differentiate at zero, denoting this by $\partial$. With $S=\sum H_p$ the conditional action, Haar integration by parts and the nonnegative square of $Y-E_\partial Y-\partial S$ give
$$
 \operatorname{Var}_\partial Y\ge 2E_\partial\partial Y-E_\partial\partial^2S,
$$
where $E_\partial$ means conditional expectation. At identity both derivatives on the right equal $(P_D)_{pp}$. As in [AX253 §1](axial253.md), every coefficient is a real part with two equal color insertions including the one in $Y$. Its linear error vanishes by cyclicity and $b^2=-1$. The absolute coefficient error is bounded on the whole group by a constant times the sum of squared link chords on that face, expanding each link about one. This includes repeated derivatives of one edge. Thus if the regular and terminal **scaled** chords have second moments bounded by $b_0,b_1$ respectively, the averaged loss is at most
$$
 C\lambda^{-2}\big[(1+L^2)b_0+L(b_0+b_1)\big].                    \tag{9}
$$
Here the regular variations on faces touching a terminal edge cost only $O(L)$ in squared norm by (4). The derivative of $Y$ uses only the interior face and costs at most $C L b_0/\lambda^2$.

Initially $b_0=C_a L^2,b_1=C_a L^4$ by (2) and the fillings. Use the LL247 interior diagonal $(P_D)_{pp}\ge 1/2-C L^{-4}$. On the 24 faces of a cell about the point, in all three colors, the summed fluctuation lower divided by eight is at least $9/2-C_a(L^{-4}+L^5/\lambda^2)$. Since $H_p\ge |Y_p|^2/2$, (2) bounds the remaining squared conditional mean on any one face by $C_a L^{-3}$. On good exteriors the same bound holds for the linear curl of the chart mean in (10).
$$
                  E_{\rm ext}|(du)_p|^2\le C_a L^{-3}.             \tag{10}
$$
Dropping the chart complement changes the conditional $Y_p$ mean by at most $2\lambda\beta^{-140}$. The error from replacing $Y_p$ by $(dz)_p$ has squared mean at most $C_a L^4/\lambda^2$ by the fourth moments of the four regular scaled chords, each $O_a(L^4)$ using the fillings, and the quadratic expansion of the four-link word.

**Improving the loop moments.** Enclose any of the preceding framed-link loops in a fresh four-box of fixed multiple of $L$, with all loops and their fillings at depth at least a fixed fraction of its side. Its tilt may first be shifted as described after (2). The observable being bounded is the chord of the closed loop, invariant under this new choice of tree. Apply (5) and (10) in the auxiliary box. Write $N$ for the filling size with multiplicity. The linear circulation is a signed sum of $N$ linear curls, with dual norm at most $C\sqrt N$ by bounded multiplicity. Its conditional fluctuations therefore have every fixed norm $O(\sqrt N)$ by §3. Its conditional mean has second norm $O_a(N L^{-3/2})$ by (10). For the fourth norm, the eighth norm of each conditional mean curl is bounded by a constant by (2), the regular chord moment bounds and the same linearization. Interpolating the second and eighth norms gives fourth norm at most $C_a L^{-1/2}$ per mean curl. All these estimates average only after conditioning.

The actual scaled chord is bounded by the norm of the circulation plus an error of fourth norm $O_a(L^4/\lambda)=O_a(1)$. Indeed the product remainder after the linear terms is bounded by a constant times the square of the sum of link chords, by telescoping with unit factors. Real-part errors obey the same bound. There are $O(L)$ links, all regular in the auxiliary frame, each with scaled eighth norm $O_a(L)$. Omitted events cost negligible moments by compactness. With $N=O(L)$ on regular loops and $N=O(L^2)$ on terminal loops this proves (7) and, in addition,
$$
          \|\lambda\,|1-U_{\rm reg}|\|_{L^4}\le C_a\sqrt L.         \tag{11}
$$
The bounds concern individual framed links, also on the original boundary. They use no moment comparison between a tilted rectangle and an ordinary reflected rectangle.

**Second pass.** In (9) take $b_0=C_a L,b_1=C_a L^2$. Now (10) holds with $C_a L^{-4}$, including the cell mean error since $\lambda\ge L^4$. For the long box, center a time interval of $L$ bonds about each required interior face, keeping the same spatial section. The short frame agrees up to a rotation from the preceding boundary column measurable in the short exterior. Apply conditional Jensen to $Y_p$ from the short to the long exterior, then the long chart restriction and the regular linearization as before. The original tilt can stay in place here since it precedes even the long cylinder. Consequently
$$
                  E_{\rm ext}|(du)_p|^2\le C_a L^{-4}               \tag{12}
$$
on all faces within $10r+2$ of the observed region. This order of the two passes uses (5), never (6), to prove (7).

## 5. Paying for only the replaced coordinates

In the free variation space choose a deterministic subspace $X$ of dimension $d_X\le C n$ containing

* the Riesz vectors in the curl norm for all observed **free** coordinates (spatial and internal temporal), and
* all variations supported on a patch enlarged by $3r$ in space and $r$ in time.

Write $z=u+x+y$ in $X\oplus X^\perp$, and $\gamma$ for the standard Gaussian on $X$ in the curl metric. The observed coordinates of $y$ are zero. With $\nabla_X$ the projected gradient,
$$
        E_{\rm ext}E_\nu|\nabla_X R|^2\le C_a d_X L^{-4}
                                      +O_a(\beta^{-40}).           \tag{13}
$$
Indeed sum the variance bound of §3 for directional derivatives over an orthonormal basis of $X$, using (6). For the mean, $E_\nu(z-u)=0$ and the mean gradient of $V$ is negligible by integration by parts with a smooth cutoff equal to one on the small chart and zero near the boundary of (3). One can multiply cutoffs on the individual squared constraints with transitions between one quarter and one half of their full radii. The gradient of the cutoff and $\nabla V$ have norms at most $C\beta^{10}$ on the chart by (4), bounded incidence and the dimension bound. The transition and omitted region have $\nu$ probability at most $2\beta^{-140}$. This step would fail for a hard restriction carrying appreciable boundary mass.

Keep $y$ with its actual $\nu$ marginal restricted to a good set of probability $p\ge 1-O(\beta^{-100})$. Require that $y$ obey (3) for variations with sufficiently large fixed constants. This follows from §3 applied to projected linear readings. Their norms are at most $C\sqrt L,C L^{3/2},1$ respectively by (4) and the strip estimate. Replace $x$ independently by a law $\rho$ on $X$ for which $u+y+x'$ lies in a fixed enlargement of (3) for every retained pair. Denote this trial law by $Q$ and the true, unrestricted conditional by $\mu$. Then
$$
 D(Q\Vert\mu)\le C D(\rho\Vert\gamma)+C E_\nu|\nabla_X R|^2
                                           +O(\beta^{-90}).        \tag{14}
$$
The enlargement need only be inside the positive-real chart. The original density there uses the same normalizer.

To verify (14), put $q=\mu(D)$ and $\nu_y=\mathcal L_\nu(x\mid y)$. Denote expectation over the restricted $y$ by a bar. Direct subtraction of the two log densities gives exactly
$$
 D(Q\Vert\mu)=-\log(pq)+D(\rho\Vert\gamma)
 -\overline{D(\nu_y\Vert\gamma)}
 +\overline{E[R(u+y+x')-R(u+y+x)]}.                                \tag{15}
$$
Indeed the true density on the enlarged chart is $q$ times the extension of the normalized chart density. Conditional on $y$ its log there, after subtracting the log marginal and $\log q$, is $\log\gamma(x)-R(u+y+x)$ plus a function only of $y$. Integrate at $x$ to eliminate that function. All conditional entropies here are finite almost everywhere and integrable by bounded chart densities, bounded supports and the entropy chain rule at fixed cutoff.

At fixed $y$ couple the two inputs through $\gamma$. The squared cost is at most $4[D(\nu_y\Vert\gamma)+D(\rho\Vert\gamma)]$ by the Gaussian transport inequality of Michel Talagrand. For clarity, in one dimension change from the standard normal $Z$ to its increasing transport $T(Z)$. Gaussian integration by parts gives entropy
$E[(T-Z)^2/2+T'-1-\log T']$ for smooth positive laws, as in Gozlan and Léonard [Theorem 1.5](https://arxiv.org/pdf/1003.3852#page=6). Approximate a bounded input $W$ by $\sqrt{1-\epsilon}\,W+\sqrt\epsilon Z$ with independent noise. The normal is fixed by this channel, so entropy does not increase. The smoothed quantile has at most linear growth by boundedness of $W$, justifying the boundary term, and the laws converge in second moment. In multiple dimensions use successive conditional quantiles on independent normals and sum using the entropy chain rule. The couplings can thus be chosen measurably.

Taylor expand the difference in (15) at $x$. Its upper is
$C|\nabla_X R|^2+|x'-x|^2/8$
for large $\beta$, by Young's inequality and (5) on the enlarged convex set. Half the negative entropy suffices. This proves (14). A comparison of the two normalizers by their separate absolute errors would miss that negative term.

## 6. Removing the mean without removing the observations

Let $J$ be the spatial cube enlarged by $2r$ on each side. In $J$ use the low corner $o$ and coordinate paths in order $y,z,x$ on each slice. On the needed slices let $\phi_{v,t}$ be the negative sum of $u$ on the path to $v$, and $b_t$ the temporal value of $u$ at $o$. For an edge $i$ with endpoints $v,w$ (including their times) put
$$
 a_i=\phi_v-\phi_w+1_{\{i\ {\rm temporal}\}} b_t,\qquad V_i^0=u_i-a_i.
$$
On an axial $x$ edge both terms are zero because $x$ is last on the path. In this region $dV^0=du$ and $V^0_i$ is a sum of $O(r)$ signed curls of $u$ by appending an edge or using the time ribbon. As in LC253 §4 let $k=\chi V^0$ with an edge cutoff one on the observed patch, supported in $J$ and within $r$ times of the readings, changing by $C/r$ on incident edges. Use the positive part of one minus the maximum-norm midpoint distance to the closed patch divided by $r$. Then $k\in X$, and
$$
 E_{\rm ext}|k|_d^2\le C_a n L^{-4},\qquad
 \max|dk|\le C\ell,\qquad \max |k_i|\le Cr\ell.                    \tag{16}
$$
Indeed subtract a common cutoff on each face and use (12) for the mean square, (3) for the maxima. On good exteriors, $\|u_i\|_{L^4({\rm ext})}\le C_a\sqrt L$ for regular edges by (11). Also $\|(du)_p\|_{L^8({\rm ext})}\le C_a$ here by the regular linearization and (2). Interpolating with (12) as before gives $\|(du)_p\|_{L^4({\rm ext})}\le C_a L^{-2/3}$. Consequently $\|a_i\|_{L^4({\rm ext})}\le C_a\sqrt L$, $\|\phi_v\|_{L^4({\rm ext})}\le C_a L^{3/2}$. In the sup norm $|a_i|+|b_t|\le C L\ell$ and $|\phi_v|\le C L^2\ell$.

Choose unit quaternions $g_t$ recursively by $g_tg_{t+1}^{-1}=q(b_t)$ for observed bonds and identity increments otherwise. Let $R_t=\operatorname{Ad}g_t$ and $g_v=\exp(\phi_v/\lambda)g_t$ at a vertex of time $t$. These frames agree along observed axial edges. For $w$ from $\gamma$ we want the actual observed link at $i=(v,w')$ to be exactly
$$
                           g_v q(w_i)g_{w'}^{-1}.                  \tag{17}
$$
Here $w_i$ denotes evaluation of the variation, zero on tree edges. The rotation $R_t$ need never approach identity.

Let $U\subset X$ be the span of just the observed evaluation vectors. The map $S:U\to\{\text{observed free values}\}$ is bijective, since any such values extend by zero. Define $A$ on $U$ by applying $R_t$ to these values at their starting times and lifting in $U$, and take identity on $X\ominus U$. Thus $\det A=1$. We claim
$$
 \|A^*A-I\|_{\rm op}=o(1),\qquad
 E_{\rm ext}\|A^*A-I\|_{\rm HS}^2\le C_a d_X L^4/\lambda^2.         \tag{18}
$$
For $h\in U$ rotate its **entire** minimum energy extension at each starting time. This preserves zero boundary and tree values. Its curl is the rotated curl plus $B h$, where on time faces only the shifted spatial edge contributes a difference, bounded by $C|b_t||h_e|/\lambda$. The shifted spatial edge can be terminal. Therefore $\|B\|_{\rm op}\le C L^{5/2}\ell/\lambda=o(1)$ and $E_{\rm ext}\|B\|_{\rm HS}^2\le C_a d_X L^4/\lambda^2$. For the latter sum over a fixed orthonormal basis using $E_{\rm ext}|b_t|^2\le C_a L$ by (7) and the squared $C L^3$ variation allowance in (4). The new minimum energy is bounded above by this rotated extension energy. In an eigenbasis of $A^*A$ each positive eigenvalue excess is at most $2\|Bh\|+\|Bh\|^2$ on its unit eigenvector. Apply the same proof to $A^{-1}$ using inverse rotations to treat deficits, since $1-s\le 1/s-1$ for $0<s\le1$. This proves (18). In particular
$\|A\|_{\rm HS}^2-d_X\le C\|A^*A-I\|_{\rm HS}^2$
by summing $s-1-\log s$.

## 7. The nonlinear change and the exact common law

In $X$ use the map
$$
 x'=Aw-k+h(w),\qquad
 h_i=\lambda\operatorname{Im}(g_v q(w_i)g_{w'}^{-1})-a_i-R_t w_i    \tag{19}
$$
on observed free edges and extend $h$ by zero on all other edges. For the calculation multiply each $h_i$ by a smooth radial cutoff, one up to $K\sqrt L\ell$ and zero beyond twice that, extending by zero. Use the cutoff only as an extension for Gaussian integration. On the inner event $A_0=\{\max_{\rm obs}|w_i|\le K\sqrt L\ell\}$, $u+y+x'$ has exactly (17) on the patch since $y_i=0$ and $u_i-k_i=a_i$. All corresponding scalar parts are positive by the bounds below.

Here are estimates for the error in (19). With $P_i=|\phi_v|+|\phi_{w'}|+|a_i|+|b_t|+|w_i|$ and $M_i=|a_i|+|b_t|+|w_i|$ (omit $b_t$ on spatial edges), before the cutoff
$$
              |h_i|\le C P_i M_i/\lambda,\qquad
              \|D_{w_i}h_i\|\le C P_i/\lambda.                     \tag{20}
$$
Indeed factor the word as
$\exp(\phi_v/\lambda)q(R_t w_i)q(b_t)\exp(-\phi_{w'}/\lambda)$
with the middle time increment omitted on spatial edges. To estimate the remainder, start with the two potentials equal to $\phi_{w'}$ and both middle vectors zero, where the word is one. Vary their difference and the two middle vectors along a line. The scaled imaginary derivative differs from the derivative at the all-zero arguments by $O(P_i/\lambda)$ by bounded second derivatives in unscaled variables. The length in scaled variables is $O(M_i)$ since $\phi_v-\phi_{w'}=a_i-1_{\rm temporal} b_t$. This avoids a square of a long potential.

Consequently
$$
 E_{\rm ext} E_\gamma (|h|_d^2+\|Dh\|_{\rm HS}^2)
       \le C_a n L^4/\lambda^2+O(\beta^{-80}),\qquad
                       \|Dh\|_{\rm op}=o(1).                        \tag{21}
$$
For the first term use the zero extension, bounded incidence, and the fourth norms $C_a L^{3/2}$ and $C_a\sqrt L$ of $P_i,M_i$ from §6 and the regular Gaussian evaluation norm. For the derivative the squared norm of each scalar evaluation row is at most $C L$, and $E P_i^2\le C_a L^3$. The cutoff derivative is supported on a Gaussian tail of probability $O(\beta^{-150})$ for large fixed $K$. For the operator norm use (4) to restrict an arbitrary variation to observed edges at cost $C L$, then zero extension at bounded cost. The scalar derivative including the cutoff is at most $C L^{5/2}\ell/\lambda$ since the cutoff varies at rate $C/(\sqrt L\ell)$ and $|h_i|\le C L^3\ell^2/\lambda$. Thus even $C L^{7/2}\ell/\lambda=o(1)$. This makes (19) injective with nonsingular derivative by (18).

Choose $A_1\subset A_0$ requiring also that $Aw$ satisfies the variation bounds (3) with sufficiently large constants. Gaussian tails from (4) and (18) give $\gamma(A_1^c)=O(\beta^{-120})$, uniformly in the good exterior. This second restriction can depend on the exterior. For all good $y$ and these $w$, $u+y+x'$ lies in a fixed enlargement of (3), by (16), (19) and (20) since $L^3\ell^2/\lambda=o(1)$. Hence we may use (14) with $\rho$ the image of $\gamma(\cdot\mid A_1)$.

For clarity the change of Gaussian density gives
$$
 D(\rho\Vert\gamma)=-\log\gamma(A_1)+
 E_{\gamma\mid A_1}\left[\tfrac12(|Aw+h-k|_d^2-|w|_d^2)
                              -\log|\det(A+Dh)|\right].
$$
Replacing this expectation by the full Gaussian expectation costs $O(\beta^{-40})$ by Cauchy. Indeed (16), (18), (20) with cutoff, $\|A^{-1}Dh\|_{\rm op}=o(1)$ and $d_X=O(\beta^3)$ give second norm at most $C\beta^{10}$. Expand the log determinant at $A$, retaining $\operatorname{tr}(A^{-1}Dh)$ with error at most $C\|Dh\|_{\rm HS}^2$ by the trace series. Gaussian integration by parts on the whole space gives
$E\langle Aw,h-k\rangle_d=E\operatorname{tr}(A^*Dh)$.
The difference of these traces costs at most $C(\|A^*A-I\|_{\rm HS}^2+\|Dh\|_{\rm HS}^2)$ by Cauchy. Together (16), (18) and (21) give
$$
                    E_{\rm ext}D(\rho\Vert\gamma)\le C_a n L^{-4}.   \tag{22}
$$
Bounding the change of the Gaussian quadratic form by its absolute first variation would not give (22).

**Removing the exterior dependence.** Define the reference using $w\sim\gamma(\cdot\mid A_0)$ and the output kernel of §2 on $q(w_i)$, with identity on the tree. At each good exterior split this same reference by $A_1$ and $A_0\setminus A_1$. The first conditional output has the trial (19) by (17). For the second use the following crude bound before applying the kernel. If $p_*=\gamma(A_0\setminus A_1)>0$, the observed free coordinates of the Gaussian conditioned on that event have density bounded by $C^{d_X}/p_*$ against Lebesgue. Indeed the unconditioned covariance on the observed free coordinates is at least $cI$ by the minimum energy formula and zero extension. The push to Haar costs at most $(C\lambda)^{d_X}$ on the chart. The actual marginal on those free links has density at least $\exp(-C\beta (T+L)L^3)$ against product Haar since each face action is in $[0,2\beta]$. Both laws have the same fixed tree values. Thus the second entropy times its mixture weight is bounded by
$$
 C p_*[\beta(T+L)L^3+d_X\log(C\lambda)+\log(1/p_*)]=O(\beta^{-90}).
$$
At zero weight omit the term. Convexity in the first argument, data processing, (13), (14) and (22) give (1) after averaging and charging the discarded exteriors by their negative log survival. For several boxes use the same joint exterior conditioned on goodness. The true conditionals factor there and the reference is a product, so conditional entropies add. The good exteriors themselves need not be independent.

## 8. What this buys for the spectral test

At $L=\lfloor\beta^{1/8}\rfloor$, (1) costs $C_a (T+r)r^3/\sqrt\beta$. At $T\asymp\beta$ this is $O_a(\sqrt\beta)$ for fixed $r$ and $O_a(\beta^{7/8})$ even for $r=\lfloor L/100\rfloor$. For a true nonconstant invariant eigenvalue $q_*\ge e^{-a/m}$ take the separately normalized positive and negative parts $u_\pm$ of a real centered eigenfunction. Positivity gives $P u_\pm\ge q_* u_\pm$. If both wrong probabilities of a binary predictor are at most $\xi$ under the two central squared tilts, [LC253 (7)–(8)](cylinder253.md) gives
$$
 2\xi+C(T+L+1)(1-q_*)\ \ge\
            \tfrac14\exp[-C_a\textstyle\sum (T+r)r^3/L^4].          \tag{23}
$$
Indeed at least one error has reference probability at least $1/2$. Binary entropy bounds that error from below under the exterior tilt. Displacing its square root to the central row costs squared norm at most $2(T+2L+1)(1-q_*)$. In particular even $o(\beta^{1/8})$ such separated maximal cubes cannot attain $m^{-c}$ error for any fixed $c>0$ at $T\asymp\beta$. The actual full classifier of LC253 §5 on [CW251](crit251.md)'s inputs attains $O((T+1)/m)$ at that level. This also excludes approximating that classifier to $m^{-c}$ disagreement under both central tilts when all posterior inputs fit in the indicated patches.

**Two attempts at accumulation.** First sum the comparison over disjoint patches. At $T\asymp\beta$ and maximal radius this already loses the contradiction in (23) at order $L$ patches. There are order $(s/L)^3$ such patches on the full row, even before filling the seams. Second try to use accuracy on each patch plus conditioning successively on earlier readings. The trial of (14) retains the true unused marginal but changes the conditional probability of an earlier reading whenever the two sets share its variables. Even for disjoint patches, the averaged score estimate (13) does not bound it after conditioning on a rare previous outcome.

Specialize the parity control of [RP248 §5](row248.md) to one uniform binary string of length $N$ conditioned on its parity. Refresh every row independently given a stationary sign chain of persistence $e^{-1/m^2}$, using the current sign as that parity. This is a reversible positive semidefinite Markov chain, zero on the orthogonal complement of functions of parity. Whatever the tilted initial row, **every** proper subset of the string on each subsequent row has the same fresh fair law, jointly over time for deterministic subsets, even if the missing site changes. The last bit conditional on all the others at a fixed parity is deterministic. All partial comparisons have zero cost and the full parity has physical retention $e^{-\lfloor m\rfloor/m^2}\to1$ after any wait. The two restricted rates on the full observation approach one. This example changes the dynamics. It invalidates the inference from the marginal comparisons alone. The Wilson estimate remains open.

[Search and source scope](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round254.md). [Finite controls](slice254.py). The next test must use the Wilson interaction between complementary observations, or control the same score after the previously exposed information. No bound uniform over all full splits, [GA30.5](activation30.md#limits-and-discrimination), unselected vacuum theorem, nonzero interacting total match or general group construction follows. Independent and formal verification remain open.
