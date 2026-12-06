## Repo search

**CITED.** At lane pin `a47141ec2` there is no row-specific prior. The November 8 search covers main and PRs 10114, 10133, 10134 and 10141. I checked the one-step loop correlation on PR 10114 (`MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–149), its rough-region count (`ROUGH.md` 390–414), and Theorem H′ on PR 10133 (260–276). These concern a one-step correlation, a conditional count, and entry into a contracting block law. Main's `research/ym4d/library/in1.md` 175–195 leaves common domination open. PR 10141's README identifies the snapshot. A search of the YM4D source paths on these refs and PR 10144 found no matching flowed-cell estimate. Registry entries R10, TWO-PER and WMIX-SLICE concern different measurements. Row 1783 owns the analytic block step in Neon §§5–6. Row 1784 owns the present test. [Search digest](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md) · [SU2 ladder](ladders/SU2.md)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the Wilson conditional law and its embedded-torus identity. I use that identity at fixed boundary links. The outline's phrase is “Integrating the variables in that torus window first”. CA-I 49495–49511 requires separate admission of the background for its free-current theorem on Bałaban's expansion. Neither passage evaluates the two boundary marginals here. Both sources are at `31a47c543775`. [Outline, 2094–2110](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2094) · [Outline, 24426–24437](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L24426) · [CA-I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L49495)

## The S1 test

**ARGUED outcome.** S1 remains open. On all four boxes the scaled mean fine energy on a boundary of fixed physical size tends to a common value. The signed mass outside a shrinking interval about that value is exponentially small in the face count times the squared interval width. A fixed detectable response must come from the boundary data inside that interval. The original flowed-plaquette mean and that response remain open.

**CITED definitions.** Choose admissible $L$, release parameters $M,g_0$, and a physical length $r>0$ with $s=rL^K$ integral at late cutoffs. Fix integers $v\ge8,\ j\ge1$ and $\ell=2048rv\in1024\mathbb N$ before selecting $K$. Use the same $\beta_K$ on every spatial cube of side $\ell L^K$ and its aligned half. The smaller side in mesh-$2r$ units is $m=512v$. Its time periods are $v,2v$. The larger side is $2m$, with periods $2v,4v$. Each of the four unmarked spatial plaquette means must satisfy $1/4\le\mathbb E[1-c(U_p)]\le3/4$. Those four bounds and (4) must hold on an unbounded common set of original cutoffs.

On mesh $r$, $U_e$ is the straight path product after fine flow time $s^2/8$. Row 1779 uses Martin Lüscher's Wilson flow on a separate free box for each edge. Use $c=\operatorname{ReTr}/2$ in SU(2) and $c(e^{i\theta})=\cos\theta$ in U(1). Write $W_{\partial x}$ for the eight-link boundary of the spatial mesh-$2r$ square. $C_x$ tests whether all eight outer staple sums have norm at most $(2d-3)/8$. Put $J_1=C_x,\ J_0=1-C_x$. After integrating the four independent noises, row 1779 gives $b_i=\mathbb E[J_i(1-Qc(W_{\partial x}))]/2$ with $Q=(3/4)^4$. The expectation sums the $2^{d-1}$ cut masses before division. With $s_0=1/4,\ s_1=1/2$, $H_i(v)=2V\log[(1-s_i b_i(m,2v))/(1-s_i b_i(m,v))]$, $V=m^{d-1}v$, and $A=\sum_i|H_i|$. A pass needs $|H_1(v)|\ge2^{-j}h$, $A(2v)\le A(v)/2$, and $A(2v)\le h/8$, with $h=\log(625/457)$. [Row 1779, (2)–(6)](gap-purity-direction2-astra62.md#L62) · [Wilson-flow source reading](prior/gap-purity-readlist-c-luna.md#L19)

## The calibration in the release

**CITED.** A weaker physical scale convention is available at release revision `3932084a9b82`. Set $r=3$, the exact displacement between the two reference bumps. Then $s=3L^K$ and $\ell=6144v$ obey the integer conditions. On the release's reference torus, its least root fixes the connected bump covariance to its prescribed positive level at **every** late $K$. The terminal inverse coupling of its blocking map lies above its chosen floor. I checked `Formulation/FixedReferenceBump.lean` 127–134 and 295–299, and `YangMills/ContinuumLimit/ReferenceRoots.lean` 9–24. This calibrates a length with a Wilson observable. Equations (14a)–(14b) give a quantitative replacement on the four neutral geometries at that length. The mean of the unmarked flowed plaquette remains open. Both twins can use this length and the same numerical $\beta_K$. The reference covariance identity belongs to 4D SU(2). [Release reading, §§1.3–1.6](prior/sa-ym4-lean-trajectory-opus.md) · [Row 1779, physical read and (4)](gap-purity-direction2-astra62.md#L62)

## What the flowed cell can realize

**PROVED at fixed cutoff.** The Wilson law gives positive probability to an unmarked loss strictly between $1/4$ and $3/4$. It gives positive probability to each staple class. All three statements hold even with the exterior fixed. Here and below $U$ denotes a flowed mesh link, before the extra noise.

To see this, take a constant abelian curvature on the fine box. Fix one circle in the group. In that circle choose a linear potential with curl $\Theta_{\mu\nu}/s^2$ on each fine $\mu\nu$ square. For example use $A_\mu(y)=\sum_\nu\Theta_{\nu\mu}(y-z)_\nu/(2s^2)$ on the positive link from $y$. The antisymmetric matrix $\Theta$ is in angle units. Changing $z$ adds a vertex gradient. For each straight path take $z$ at its midpoint. Inversion about $z$ preserves that thick box, its field and its flow. It reverses the path. Consequently the path product equals its inverse throughout the flow. The only such group elements are $1$ and $-1$. The path starts at $1$, so continuity fixes its value. Returning to the original gauge shows that every measured path keeps its initial transport. This argument uses the free faces of the specified boxes. One can extend the prescribed fine links arbitrarily outside their union.

The mesh plaquette now has angle $\Theta_{12}$. Set $\Theta_{12}=\pi/3$ for loss $1/2$. More generally this construction realizes every loss in $[0,2]$. For a separate example set $\Theta_{12}=0$. For $\mu=1,2$ and $\lambda>2$ choose $\cos\Theta_{\mu\lambda}=-1/[2(d-2)]$. Divide an outer staple by its direct link. The single in-plane staple is $1$. Each transverse pair sums to $2\cos\Theta_{\mu\lambda}$. The total is zero on all eight edges, so every sum lies strictly below its threshold. The flat field puts every sum strictly above its threshold.

**PROVED lower bound with the other fine links frozen.** Take $q$ distinct positively oriented mesh edges. One may take just the four in the calibration plaquette. Choose one pivot fine link on each path. The pivots are distinct. Freeze every other fine link and fix the cut. Let $F_t:G^q\to G^q$ map these pivots to the $q$ measured transports at flow time $t$. At time zero its coordinates are $a_j X_j b_j$ with fixed $a_j,b_j$. Thus $F_0$ is an orientation-preserving Haar isometry. The flows give a smooth homotopy from $F_0$ to $F_{s^2/8}$.

Put $g=\dim G$ and $k_f=2(d-1)$. In sphere coordinates the flow velocity is the tangent projection of the staple sum. A maximum chord change $D$ changes each staple by at most $3D$. The two projections differ in operator norm by at most $2D$. The velocity difference is at most $5k_fD$, including on free faces. Grönwall and the product triangle inequality give $\|DF_t\|\le\sqrt q\,s e^{5k_f t}$ in the product metric. For any nonnegative smooth $a$ on $G^q$, the integrals of $F_t^*(a\,dH)$ and $F_0^*(a\,dH)$ agree. This follows by Stokes on the homotopy cylinder since a top form is closed. Bounding the absolute Jacobian by $\|DF_t\|^{gq}$ and using the conditional Wilson density now gives
$$
\mathcal L(F_{s^2/8}\mid\text{other links, cut})
 \ \ge\ \omega_K\,dH^{\otimes q},\qquad
\omega_K=e^{-2\beta_K k_f q}\big(\sqrt q\,s e^{5k_f s^2/8}\big)^{-gq}.
\tag{8}
$$
At most $k_f q$ fine plaquettes meet the selected pivots. Their conditional Boltzmann weight is at least $e^{-2\beta_K k_f q}$ and their partition integral is at most one in the loss convention. Smooth nonnegative tests give the measure inequality by approximation. It holds after averaging the exterior and the cuts. Under product Haar the measured square has Haar holonomy. Taking $q=4$ in (8) thus brackets its mean loss between $\omega_K$ and $2-\omega_K$ on **all four** geometries. For the entire cell, the two strict examples above give open sets of positive Haar measure. In particular the commutator in row 1779 (7) can be arbitrarily small inside $C_x=1$, with positive probability at each cutoff. The lower bound $\omega_K$ tends to zero for fixed physical $r$.

**Twins.** The same reflection proof and chord bounds hold on the unit circle in 4D. The cosine choice is $-1/4$ there and in 4D SU(2). In 5D SU(2) it is $-1/6$. In that law $k_f=8$ and the outer sum has seven terms. Thus support alone cannot distinguish the three laws.

**PROVED colour test inside the marked class.** Keep the exterior mesh links of the zero-staple example. No three-link outer staple uses a perimeter link or a spoke of the square. Set the spokes to $1$. Each of the four little squares has a private perimeter link, so its based transport can be prescribed. In cyclic order choose
$$
A=(1+\sqrt3\,i)/2,\quad B=(1+\sqrt3\,j)/2,\quad
C=D=(1\pm\sqrt3\,k)/2,
$$
with $ij=k$. All four half-traces equal $1/2$, and the staple test still passes. The two choices give the same symmetrized trace $\bar c=-1/8$ in row 1779 (7), but its colour term is $X=\pm3\sqrt3/8$. Indeed $CD=-1/2\pm\sqrt3\,k/2$ and the cross product of the imaginary parts of $A,B$ is $3k/4$. By (8), at each cutoff both signs have positive Wilson probability even at the *same fixed fine boundary*. In small open neighbourhoods the four losses lie strictly in the calibration interval. The conditional mean of each of $(J_1X)_+$ and $(-J_1X)_+$ is at least $c_*\omega_K$ for fixed $c_*>0$. To obtain $c_*$ use the smaller Haar mass of two neighbourhoods where the relevant value exceeds $3\sqrt3/16$, times that threshold. This rules out a pointwise colour sign on calibrated cell configurations. The hot-minus-cold mean of the colour term remains open. The 5D SU(2) example uses its seven outer staples. In U(1) one can prescribe the same four cosines, but $X=0$ for both choices.

**PROVED necessary condition for detection.** If $|H_1(v)|\ge 2^{-j}h$, at one of the two smaller-box periods
$$
\Pr(C_x=1)\ \ge\ p_*=\frac{4}{1+Q}\bigl(1-\exp[-2^{-j}h/(2V)]\bigr).
\tag{9}
$$
In fact $0\le b_1\le (1+Q)\Pr(C_x=1)/2$ by row 1779 (2). The absolute log ratio in (3) is at most $-\log(1-\max_t b_1/2)$.

At a spatial edge of the square let $k=2d-3$. On the marked event $|\sum_{\rm outer} c(U_p)|\le k/8$ by projecting the staple sum onto the direct link. Hence each sum $\sum_{\rm outer}(1\pm c(U_p))$ is at least $7k/8$. The two time staples contribute at most four. The remaining $k-2$ are spatial. Spatial symmetry and translation invariance of the neutral law give, at the period in (9),
$$
1-|\mathbb E c(U_p)|\ \ge\ \frac{7k/8-4}{k-2}\,p_* .
\tag{10}
$$
The factor is $1/8$ in 4D and $17/40$ in 5D. The same projection works with cosine in 4D U(1). Thus collapse of the spatial means to either endpoint at both smaller-box periods would reject detection at that mesh. The bound runs from detection to the means. It supplies neither the stated interval nor a common physical mesh for the four laws.

## Boundary groups on the Wilson boxes

Use the closed fine cube of side $n_b=12s$. Condition on its tangential boundary links. Take the other links of the cube as interior links. Every plaquette touching an interior link lies in the cube. The marks lie strictly inside. Move the time seam outside. Let $T_p=c(\xi_{\partial p})$ on the elementary boundary faces $F$. The law $\pi_t$ of $\xi$ includes all cuts with their Wilson masses. Write $\Delta=\pi_v-\pi_{2v}$ at fixed spatial side $m=512v$. Use the same notation at spatial side $2m$ with periods $2v,4v$. Set
$$
g_i(\xi)=\mathbb E[J_i(1-Qc(W_{\partial x}))\mid\xi],\qquad M_g=1+Q=337/256 .
$$
Set $\delta_i=b_i(m,v)-b_i(m,2v)$. Then $0\le g_i\le M_g$ and $\int g_i\,d\Delta=2\delta_i$. The conditional function is common to the two periods by the Wilson specification. A single exact trace vector has zero point mass. One face has a continuous trace under Haar, and the finite Wilson law has a positive density. Signed masses therefore refer to measurable bins of vectors, or to their pushforward measure.

**PROVED exact signed masses in one partition.** Pick a spatial boundary face $p$ on the top time face and its mirror $p'$ on the bottom. Group by $T_p<T_{p'}$ or $T_p>T_{p'}$. A tie is null by conditioning on one edge of $p$ under Haar. Time reflection exchanges the groups. It preserves the flow boxes and the spatial mark. It preserves the neutral law since it inverts the half-turn cuts. Both groups therefore have mass $1/2$ at **each** period and signed mass zero. In either group the signed integral of $g_i$ is exactly $\delta_i$, half its total. Thus any constant representative there loses $\delta_i$ in the signed integral. This is an exact within-group error on the true laws even if the bin masses are known without error. It holds for both twins and for the doubled spatial side.

**CITED input, with constants for the twins.** If $S\subset F$, $d=4$ or $5$, $a_p=1-T_p$, and $g=\dim G$, then
$$
\mathbb E_{\pi_t}\exp\!\left(c_d\beta_K\sum_{p\in S}a_p\right)
 \le 2^{d-1}(2^g)^{|S|},\qquad c_d=1/(4d).
\tag{11}
$$
This is row 1155 (9) and its unnormalized twist estimate at line 420 for 4D SU(2). Row 1156 checked both estimates. Here is the extension of their argument and the constant used below. Halving a marked electric coupling costs at most $2^g$ in the scalar one-link integral $z_b=\int e^{-b(1-c)}\,dH$. In the class angle use $\theta\mapsto\theta/2$. Then $1-\cos(\theta/2)\le(1-\cos\theta)/2$ and $\sin^{g-1}\theta\,d\theta\le 2^g\sin^{g-1}(\theta/2)\,d(\theta/2)$. The normalized convolution decreases in positive-operator order on halving the coupling. For SU(2) its character multipliers are $I_{n+1}/I_1$, for circle charge $n$ they are $I_{|n|}/I_0$. Each is a product of increasing adjacent ratios. Indeed $I_{j+1}(b)/I_j(b)$ is the mean of $x$ under the density proportional to $e^{bx}(1-x^2)^{j-1/2}$ on $[-1,1]$. This follows by the power series for $I_j$ and differentiation. Its derivative is a variance.

On an untwisted torus take a direction common to a set of marked faces as time. The positive magnetic sandwich preserves the electric order. Trace Hölder bounds each layer by its Schatten norm with exponent equal to the period. The homogeneous norms multiply to the untwisted partition function. Split arbitrary marks among $d$ directions and use Hölder again. This gives strength $1/(2d)$. In the original time direction a temporal cut inserts a unitary of norm one. For temporal marks the same layer bound applies. For spatial marks use the positive layer $C^{1/2}M_i^2 C^{1/2}$ with electric convolution $C$ and magnetic factor $M_i^2$. Its Schatten power is the untwisted torus with that layer's marks repeated in time. The untwisted estimate pays $2^g$ per marked face after taking the period root. Hölder with exponent two joins the spatial and temporal sets. Divide first by the untwisted partition function. Summing cuts now costs at most $2^{d-1}$, since their total in those units is at least one. This proves (11) with $g=3, d=4$ for the target, $g=1,d=4$ for the circle, and $g=3,d=5$ for its SU(2) twin. [Row 1155](gap-solve7-astra62.md#L130) · [Twist estimate](gap-solve7-astra62.md#L420) · [Check](gap-solve7-check-opus.md#L175)

**PROVED signed bin bounds.** Partition each $a_p\in[0,2]$ into intervals. For a vector of bins $B$, let $l_p$ be its lower endpoints. For every such group, at both box sizes,
$$
-D(B)\le\Delta(B)\le D(B),\qquad
D(B)=\min\left\{1,\ 2^{d-1}
   \prod_{p\in F}\min(1,2^g e^{-c_d\beta_K l_p})\right\}.
\tag{12}
$$
Use (11) on the faces with $2^g e^{-c_d\beta_K l_p}<1$. Each period has mass in $[0,D(B)]$. The factor for the signed difference is $D(B)$. This estimate can be weak on bins with typical fine curvature.

One can sum the discarded groups without paying their number. Fix $0<\tau<2$ before $K$. Take a first group $B_0$ where $|F|^{-1}\sum a_p<\tau$. Split its complement by the vector of face bins, or by further intervals of the mean. If every member of a group has mean at least $a$, its signed mass is between $-D_a$ and $D_a$ with
$$
D_a=\min\{1,2^{d-1}(2^g e^{-c_d\beta_K a})^{|F|}\}.
\tag{13}
$$
Apply (11) to $F$. In particular $|\Delta(B_0)|=|\Delta(B_0^c)|\le D_\tau$. For **any** representative constants in $[0,M_g]$ on the discarded groups, their total within-group error is at most $2M_gD_\tau$ in $\int g_i\,d\Delta$. The full discarded integral itself is between $-M_g D_\tau$ and $M_g D_\tau$, by positivity at each period. These are absolute bounds for the actual neutral measures. The release slope gives $\beta_K\to\infty$ on the calibration used here. Indeed the fixed-offset result extracts the positive slope on a subsequence of every infinite set, which excludes an infinite set of exceptions to convergence. For fixed $v,r$ the physical factor $V$ is fixed. Thus even after multiplication by $V$ the error in discarding $B_0^c$ tends to zero. Both twins use the same numerical $\beta_K$ and satisfy the same conclusion. [Fixed-offset slope](../lean/gapchain/GapChain/PurIo.lean#L389)

**PROVED obstruction to this first calculation.** Replacing $g_1$ by a constant on $B_0$ can lose the whole detectable signal. More precisely, every bounded choice $\tilde g_1\in[0,M_g]$ constant on $B_0$ has $|\int\tilde g_1\,d\Delta|\le 2M_gD_\tau$, by (13) and the zero mass of $\Delta$. Similarly, give trace vectors the distance $d_F(T,T')=|F|^{-1}\sum|T_p-T'_p|$. For **every** function $f_K$ with Lipschitz constant $L_K$ in this distance,
$$
\left|\int f_K(T)\,d\Delta\right|
 \le \frac{2L_K}{c_d\beta_K}
       \left(g\log 2+\frac{(d-1)\log 2}{|F|}\right).
\tag{14}
$$
Subtract $f_K(\mathbf1)$ and use Jensen's inequality in (11). On any detecting sequence, (3) and $b_1\le337/512$ require $2|\delta_1|\ge (687/512)2^{-j}h/V$. The sum of the two mean absolute errors of $f_K(T)$ as an approximation to $g_1$ is at least this threshold minus the right side of (14). This rejects a proof of detection by trace functions with $L_K=o(\beta_K)$ and vanishing error. The same rejection holds for one constant on $B_0$ and bounded values off it. The surviving contributions can depend on fluctuations at the fine energy scale, on the locations of atypical faces, or on information lost by the trace map. The rejection applies equally to the two twins and only to these approximations.

### A calibration on all four boundaries

**PROVED for a different Wilson observable.** Fix the reference length $r=3$. For $N$ boundary faces $S$ of one orientation put $Y_S=\beta_K N^{-1}\sum_S(1-T_p)$. Let $g=\dim G$, $\varepsilon_K=[\log(2+\beta_K)]^{-1/4}$. For the actual neutral measure at either period and either side, at all sufficiently late cutoffs,
$$
\Pr\{|Y_S-g/d|\ge\varepsilon_K\}
       \le 2^d\exp[-cN\varepsilon_K^2].
\tag{14a}
$$
The centres are $3/4$ for 4D SU(2), $1/4$ for 4D U(1), and $3/5$ for 5D SU(2). Each orientation occupies $|F|/\binom d2$ faces of the full boundary. Hence the single trace group where every orientation mean is within $\varepsilon_K$ of its centre has complement of mass at most $D_*=\binom d2 2^d\exp[-c|F|\varepsilon_K^2/\binom d2]$. Its own signed mass has modulus at most $D_*$. Discarding its complement costs at most $M_gD_*$ in each signed integral.

For $S=F$ use the mean over all orientations in the definition of $Y_F$. The four laws satisfy
$$
\lim_{K\to\infty}\mathbb E\!\left[\frac d{2g}Y_F\right]=\frac12 .
\tag{14b}
$$
Equation (11) gives $\mathbb E e^{c_dY_F}\le 2^{g+(d-1)/|F|}$ by Jensen. This gives uniform integrability and proves (14b) from (14a). Thus the interval $[1/4,3/4]$ holds eventually for an energy measured on all four boundaries of fixed physical size. This replacement uses the scaled **fine** energy. Its limit is the same at every fixed $r$, so it does not identify the scale of the unmarked **flowed** plaquette. Every uniformly bounded family of functions of the orientation means with a common modulus of continuity has signed integral tending to zero. The same holds in the maximum norm for such functions of prescribed one-orientation patch means if their number times $\exp[-cN_{\min}\varepsilon_K^2]$ tends to zero. This excludes these averages as the source of a fixed detection even after multiplying the fine losses by $\beta_K$.

**CITED pressure input and its use with cuts.** For one orientation let $p(u)$ be the untwisted log partition function per site with coupling $\beta(1-u)$ on that orientation and $\beta$ elsewhere. At $|u|\le1/4$, trace Hölder in the original time direction removes the unitary closing cut. Use the positive layers $M C_i M$ for electric marks and $C^{1/2}M_i^2 C^{1/2}$ for spatial marks, as in (11). Repeat each chosen layer around the untwisted period. Repeat the remaining axes on these untwisted tori. This leaves the homogeneous tilt in fraction $N/|\Lambda|$ of the log bound and the original action in the rest. The neutral denominator includes the uncut mass. Thus $\mathbb E_{\rm neutral}e^{uN Y_S}\le2^{d-1}\exp(N[p(u)-p(0)])$ for either sign of $u$. In 4D SU(2) row 1151 proves $p'(u)=3/4+O_\eta(|u|+\beta^{-\eta})$, $0<\eta<1/24$. Its box comparison uses the shortest side to bound uncovered strips, so it applies to each of these fixed aspect ratios. Row 1236's spectral-band estimate uses the same pressure in a single spatial slice. The free-energy comparison is due to Sourav Chatterjee. Sussman and Alpoge, with Claude and Codex, also give the slab form of the chessboard inequality. [Orientation pressure, (21)–(22b)](gap-solve5-astra62.md#L255) · [Single-slice estimate](gap-solve27-astra62.md#L210) · [Outline, AM6](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2885)

**PROVED twin pressure bound.** Here are the dimension and group changes needed for the weaker rate in (14a). Write $\beta=\beta_K$ and $b=\lceil[\log(2+\beta)]^2\rceil$. Tile by free cubes of $b$ vertices per side. In each cube fix the tree whose root paths follow the axes in a fixed order. The loop for each free edge fills by at most $C_db^2$ elementary squares. Commute consecutive steps in different axes and cancel opposite steps. Thus every free link has angle at most $C_db^2\sqrt{S_0}$, where $S_0$ is the unweighted action in the cube. For the linear curl $D$ the same filling and summation over edges give $c b^{-d-4}I\le D^*D\le C I$ in tree coordinates. Positive orientation weights in $[3/4,5/4]$ preserve these bounds up to constants.

In the chart of maximum link angle $\rho=b^{-d-5}$, Taylor expansion of a four-link product has error at most $C\rho\sum_{\partial p}|X_e|$ in its linear curl. Here $X_e$ is the link logarithm. Summation gives norm error at most $C\rho b^{d/2+2}\|DX\|$. The action is therefore within a relative $O(\rho b^{d/2+2})$ of its Gaussian quadratic form. The log Haar Jacobian costs $O(\rho^2)$ per link. Outside the chart the Wilson weight is at most $\exp(-c\beta\rho^2/b^4)$. The Gaussian loses at most $C b^d\exp(-c\beta\rho^2/b^{d+4})$ of its mass there. The Gaussian tail fraction tends to zero. The Wilson tail is negligible relative to the Gaussian mass, which is at least $\exp(-C b^d\log\beta)$. These bounds also hold when boundary tree-gauge coordinates are fixed to zero.

Dropping joins gives the upper pressure bound. For the lower bound restrict joining links, non-tree boundary tangents and leftover links to angle $\beta^{-1}$. Their normalized Haar cost in the logarithm is $O((1/b+b/n_{\min})\log\beta)$ per site, with $n_{\min}$ the shortest torus side. All crossing plaquettes then have angles $O(\beta^{-1})$. In an internal square replace the restricted edges by identity. The squared chord bound $(a+b')^2\le(1+\beta^{-1/4})a^2+(1+\beta^{1/4})(b')^2$ pays a precision change $O(\beta^{-1/4})$ and bounded cost per restricted edge. Setting $O(b^{d-1})$ Gaussian coordinates to zero costs $O(b^{d-1}\log\beta)$ in the box log by the eigenvalue bounds and the Schur complement. The omitted volume fraction is $O(b/n_{\min})$. The per-site Gaussian log is $O(\log\beta)$. Hence the free Gaussian pressure approximates $p(u)$ with error $O(1/\log(2+\beta))$ uniformly for $|u|\le1/4$. Here $n_{\min}$ grows as $L^K$ and $\beta=O(K)$.

The free curl projection has rank $(d-1)b^d-db^{d-1}+1$ per colour by the tree count. Its image is unchanged under subtraction of a vertex gradient. Cube symmetries therefore share its trace equally among $\binom d2$ orientations. The derivative of the Gaussian log per site at zero is $g/2$ times that rank divided by $b^d\binom d2$, hence $g/d+O(1/b)$. Its second derivative is bounded since $0\le(D^*D)^{-1/2}D^*1_{\rm orient}D(D^*D)^{-1/2}\le I$ for the full tilted orientation. Subtract the two pressure bounds. The error after the linear term $(g/d)u$ is $O(u^2+|u|/b+1/\log(2+\beta))$. Apply the exponential Markov inequality to the two signs $u=\pm c'\varepsilon_K$ with small fixed $c'>0$. The last two errors are $o(\varepsilon_K^2)$. This proves (14a) with constants chosen before the cutoffs.

### Error inside groups of exact traces

**PROVED for 4D compact U(1).** For the full vector $T$, the within-fibre error is zero almost surely. This holds for the actual nonlinear flow and all finite positive Wilson couplings. On each oriented boundary face write its phase as $h_p$. Two boundary configurations with the same $T$ have phases $h_p$ and $h_p^{\sigma_p}$ with $\sigma_p=\pm1$. Around a boundary three-cube the oriented product of the six phases is one. If a proper nonempty subset had its sign changed, the product of the oriented phases on that subset would have square one. The subset has an exposed edge on the cube surface. Its product is a nonconstant Haar character in that edge. The exceptional set thus has measure zero. This applies to finitely many subsets and cubes. Positive Wilson densities have the same null sets.

It follows that the six signs agree on each cube. Face adjacency connects the boundary three-cubes, including at a corner of the large cube. Hence one sign works on the whole boundary. The boundary is a cell division of $S^3$. Two circle fields with the same oriented face phases differ by a vertex gauge. Transport their ratio from a root. Simple connectivity gives path independence. The other possible field is its complex conjugate up to gauge. Both the conditional Wilson law and the marked read respect gauge and conjugation. The conditional function $g_i$ is therefore a measurable function of $T$ almost surely. For instance choose the face phases from the finitely many sign choices in a fixed order, then reconstruct in a tree gauge. Thus on this twin exact traces suffice for the reduction. One must still evaluate the common conditional read and its integral against the signed trace distribution. A fixed bin width may still lose the response.

**PROVED for SU(2) in 4D and 5D.** Exact face traces leave continuous degrees of freedom even at a generic Wilson boundary. For side $n_b=n$, the boundary counts of vertices, edges and square faces are
$$
N_j=\binom dj n^j\big[(n+1)^{d-j}-(n-1)^{d-j}\big],\qquad j=0,1,2 .
$$
Count the possible moving directions of a $j$-cell, then require a fixed coordinate to lie on the boundary. Tree gauge leaves $N_1-N_0+1$ independent group coordinates modulo simultaneous conjugation. Two noncommuting coordinates have discrete common stabilizer. Commuting pairs have Haar measure zero. The generic orbit space has dimension $3(N_1-N_0)$. The trace map has at most $N_2$ independent real outputs. It is real analytic. Its rank is maximal off the zero set of a nonzero maximal minor in local coordinates (equivalently use invariant vector fields before the gauge quotient). The constant rank theorem thus gives local fibre dimension at least
$$
3(N_1-N_0)-N_2 =
\begin{cases}
24n^3 & d=4,\\
30n^4+40n^2-6 & d=5 .
\end{cases}
\tag{15}
$$
The positive boundary density transfers the generic statement to each period. The count alone gives no lower bound on variation of this particular $g_i$.

Even uniformly small trace losses allow large errors for general boundary loops. Take $n=12s$. Set only the direction-one links different from $1$. Let their values depend on the integer coordinate $y$ in direction two. Use $\exp(i f_1(y)/n)$ on a strip about $n/4$ and $\exp(J f_2(y)/n)$ on another about $3n/4$. Here $i,J$ are unit imaginary quaternions. Each triangular profile peaks at $\pi/2$, has half-width $n/6$ and vanishes outside its strip. Each elementary face sees at most one strip, so all face traces are independent of $J$. The class angle of each face is at most $3\pi/n^2$. On a flat boundary facet take the rectangle with long sides of length $n$ at the two peaks. Its normalized trace is $c(\exp(i\pi/2)\exp(-J\pi/2))$. It takes $1$ and $-1$ for $J=i$ and $J=-i$. This works in 5D too. In U(1) the same sign flip works on this exceptional configuration, which has many exactly flat faces. The almost-sure circle result concerns generic configurations.

**PROVED within-bin bound for the marked read.** There is also a bound that uses only Wilson factors near the boundary and the bin. For a bin $B$ with positive mass, let $p=\pi_v(B)$ and $q=\pi_{2v}(B)$. Factor the fine density at fixed $\xi$ into its common inside integral and an outside integral $O_t(\xi)$, summed over cuts. Assign boundary-only plaquettes to the common factor. Let $b$ count outside plaquettes that touch a boundary link after this assignment. It is the same at both periods. Each outside plaquette energy lies in $[0,2]$, so
$$
\operatorname{osc}_B\log (O_v/O_{2v})\le 4\beta_K b .
$$
For two laws whose log density ratio has oscillation $D$, their total variation distance is at most $\tanh(D/4)$. To see this, bound the likelihood by $a\le R\le b'$ with $a\le1\le b'$ and $b'/a\le e^D$. The chord bound for $(R-1)_+$ gives $(1-a)(b'-1)/(b'-a)$. Maximizing under that ratio constraint gives $(e^{D/2}-1)/(e^{D/2}+1)$.

Take $\bar g_B$ to be the mean of $g_i$ under the conditional law with the larger bin mass. Then
$$
\left|\int_B g_i\,d\Delta-\bar g_B(p-q)\right|
 \le M_g\min(p,q)\tanh\!\left(\tfrac14\operatorname{osc}_B\log(O_v/O_{2v})\right)
 \le M_g\min(p,q)\tanh(\beta_K b).
\tag{16}
$$
This is the error from changing the conditional law inside a bin. It also applies on a disintegration over exact traces, using conditional densities on the common Haar fibre. Combine (12) or (13) with (16) on rare bins. On the group $B_0$ the last factor can approach one. Exact circle traces remove the fibre error by the preceding proof. In both SU(2) dimensions the oscillation of the relevant exterior likelihood on typical fibres is uncontrolled by (15).

For a representative that can be fixed **before** either period is integrated, choose a boundary spanning tree. Fill each fundamental loop of a non-tree edge $e$ by a fixed list $D_e$ of boundary squares, with multiplicity. Such a filling exists by simple connectivity. In tree gauge $e$ is the based loop transport. Elementary face exchanges and the triangle inequality bound its angle from $1$ by
$$
d_e(B)=\min\!\left(\pi,\sum_{p\in D_e}\sup_B\arccos T_p\right).
$$
Set $d_e=0$ on tree edges. For the boundary plaquettes of the *inside action* that meet both an interior link and a boundary link, sum $d_e(B)$ over all their boundary-link occurrences. Call this sum $\Lambda_B$. At a fixed interior field, replacing the tree-gauged boundary by the flat boundary changes that action by at most $\Lambda_B$. Indeed the half-trace is 1-Lipschitz in geodesic distance on each link of a product. The boundary gauge extends to the inside, and the read is gauge invariant and supported strictly inside. The log likelihood ratio of the two conditional laws thus has oscillation at most $2\beta_K\Lambda_B$. The same total-variation inequality yields
$$
\int_B |g_i(\xi)-g_i(\mathbf1)|\,d(\pi_v+\pi_{2v})(\xi)
 \le M_g(p+q)\tanh(\beta_K\Lambda_B/2).
$$
This gives a two-period mean absolute error for every bin in both groups and dimensions. It is small on sufficiently flat bins. The probability estimate below determines where this bound can be small.

### Two further tests on the actual measures

**PROVED for bins at the natural angular width.** There is a fixed $w>0$ such that **every** single bin specifying an angle interval of width $w/\sqrt{1+k_f\beta_K}$ on each of $N_F$ boundary faces has
$$
|\Delta(B)|\ \le\ \max_t\pi_t(B)
 \ \le\ 2^{-\lceil N_F/[k_f(1+3k_f)]\rceil}.
\tag{17}
$$
Choose one pivot edge on each specified face. At most $1+3k_f$ edges equal a given pivot or share a plaquette with it. Each is pivot for at most $k_f$ faces. Greedy selection retains at least the number in the exponent, with no plaquette meeting two retained pivots. Condition on the other links and on a cut. Each retained pivot is independent, with a density proportional to $e^{h\cdot U}$ and $|h|\le k_f\beta_K$. Its measured class angle is the angle to a fixed axis. Row 1155 proves that the density of this angle on $S^3$ is at most $C\sqrt{1+|h|}$ for every axis. On $S^1$ a cap of radius $(1+|h|)^{-1/2}$ bounds the normalizer below by a fixed multiple of $e^{|h|}/\sqrt{1+|h|}$. Folding the angle gives the same bound with another $C$. Choose $w\le1/(2C)$ for both groups. Multiply the conditional bounds and average. Here $k_f(1+3k_f)=114$ in 4D and $200$ in 5D. [One-link angle estimate and its slice application](gap-solve7-astra62.md#L302)

Equations (16) and (17) give the same exponential bound times $M_g$ for the within-bin error on each such bin. Any list of $\exp(o(|F|))$ full-vector bins at this resolution has vanishing **total** contribution at fixed $r,v$, even with the exact values of $g_i$ inside them. One must sum entire families, or work with a lower-dimensional statistic. This rules out enumerating a sparse list of typical trace vectors as a way to prove (4). It leaves signed sums over a family of exponential size open. All three Wilson laws satisfy this bound.

In fact the flat representative estimate following (16) saturates on almost all the mass. Fix $A<\infty$. On a facet perpendicular to time, choose all faces in its middle half parallel to the 1 and 2 axes. There are at least $c n_b^{d-1}$ such faces at large $s$. Each of their links is incident to an inside mixed plaquette. In tree gauge each such link has angle at most $\Lambda_B$. Thus every bin with $\beta_K\Lambda_B\le A$ puts **all** those face angles in $[0,4A/\beta_K]$. For large $K$ this is a single interval narrow enough for (17). The union of all these bins has probability at most $2^{-\lceil c n_b^{d-1}/[k_f(1+3k_f)]\rceil}$ in each law. This excludes the flat-boundary estimate as a way to make the within-bin error small on the retained mass. The oscillation of the ratio of the two exterior likelihoods remains a separate question.

**PROVED finite resolution for the circle twin.** In 4D U(1) one can pay the within-bin error on *all* the mass, at a fine enough resolution. For the fixed boundary tree let $A_s$ sum $|D_e|$ over the same inside plaquette and edge occurrences as $\Lambda_B$, assigning zero to tree edges. Let $N_3$ count the boundary three-cubes. Use angular bins of width at most
$$
\epsilon_K=[(1+s)(1+\beta_K)(1+A_s+N_3)]^{-1}.
$$
Call a boundary exceptional if some proper nonempty subset of the faces on a three-cube has its oriented product within $3\epsilon_K$ of $+1$ or $-1$ in angle. Such a product contains one exposed edge to power $\pm1$. Condition on all other links. The circle density bound used in (17) shows that exception has probability at most $C' N_3\sqrt{1+k_f\beta_K}\,\epsilon_K$. There are only 62 subsets per cube. This argument also covers the neutral cut sum.

At a nonexceptional $\xi$, compare any representative of its bin with $\xi$. On each face their phases agree to within $\epsilon_K$ after a choice of sign. If signs disagree on a cube, its product identity puts the square of a proper-subset product within $6\epsilon_K$ of one. This contradicts the choice of $\xi$. One sign thus works everywhere. After that conjugation and tree gauge, the link differences are at most $|D_e|\epsilon_K$. The common inside action comparison following (16) bounds the read error by $M_g\tanh(\beta_K A_s\epsilon_K/2)$. On exceptional fields use $M_g$. For either period the mean absolute error is at most $C'' M_g/(1+s)$. The constants do not depend on the cutoff. This computes the precision needed for the circle reduction, although summing the signed bin masses to the required accuracy is still open. In 4D and 5D SU(2), equal traces permit continuous relative colour rotations. The sign reconstruction used in this estimate fails in both.

**PROVED upper bound before the physical scale.** For the specified flow, on each of the four boxes,
$$
\mathbb E[1-c(U_p)]\ \le\ C_d\,\frac{s^4+s^{d+3}}{\beta_K}.
\tag{18}
$$
Here $C_d$ can also depend on the fixed group. This gives a rejection for meshes with $s=o(\beta_K^{1/(d+3)})$. To prove it, (11) with one face gives a bound $C_d/\beta_K$ for its mean loss. The same argument applies to any fine plaquette away from a moved seam. Tile the straight unflowed square by its $s^2$ faces. Adding a face changes boundary transport by a conjugate of that face transport. The product triangle inequality and Cauchy–Schwarz give loss at most $s^2$ times the sum of the fine losses. Its mean is at most $C_d s^4/\beta_K$.

For one straight side let $S$ be the initial Wilson action on its flow box, without the coupling. Gradient dissipation gives $\int_0^{s^2/8}\sum_e|\dot U_e|^2\,dt\le S$. The squared chord change of its path product is at most $(s^3/8)S$, by Cauchy–Schwarz over time and the $s$ edges. This estimate works for each of the four different boxes. They contain at most $C_d s^d$ plaquettes each. Apply the product triangle inequality to the four changed sides and the unflowed loop, then square. The identity $|1-U|^2=2(1-c(U))$ gives (18). It entails $H_1(v)\to0$ at fixed $v$ on these shrinking meshes by (9)–(10). But $s=rL^K$ for every fixed $r>0$, whereas $\beta_K=O(K)$ here. The upper bound then exceeds two. Thus this route does not decide the physical calibration. The exponent $d+3$ is seven for either 4D group and eight for 5D SU(2).

### A signed calculation for any specified trace bin

**PROVED cancellation.** Write $T=2sv$ for the shorter period in fine links, and $n_b=12s$. Take any bounded read $F_*$ of the common fine cube, independent of $\beta$. This includes a trace-bin indicator and its product with $J_i(1-Qc(W_{\partial x}))$. In the short-minus-long expectation of $F_*$, the Taylor coefficients at $\beta=0$ of orders
$$
0\le k,\qquad n_b+2k+2<T
\tag{19}
$$
are exactly zero. This holds separately with each fixed closing cut. To prove it, differentiate the normalized expectation at zero. The order-$k$ coefficient is the sum of joint cumulants of $F_*$ and $k$ Wilson plaquette traces, divided by $k!$. This follows by differentiating the log generating function with one source for $F_*$. At zero coupling links have independent Haar laws. If the support graph disconnects, the generating function factors and the mixed log derivative vanishes. In a connected tuple each plaquette reaches the cube by a chain of at most $k$ plaquettes sharing links. The union lies within $k$ fine time steps of the cube. Under (19) it embeds injectively at both periods with the seam outside. The same lifted tuples occur with the same multiplicities and integrals. The common coefficients are independent of the cut. Averaging the normalized expectations with their analytic, mass-proportional cut weights preserves all these coefficients because the weights sum to one. Use $T=4sv$ for the other pair. This proves the cancellation also for the signed integral on a bin after subtracting any fixed representative there. Both twins have the same cancellation.

Here is a finite signed enclosure at general $\beta=\beta_K$. It has no unknown boundary marginal on its right side. Its cost explains the limit of a direct calculation. Let $z_p=(1+T_p)/2$ on the boundary, and let a bin $B$ specify intervals $I_p$ for $z_p$. In the following polynomial $m_0$ is a positive degree, separate from the spatial side $m$. Put
$$
b_{m_0}(z)=\prod_{p\in F}
   \sum_{\substack{0\le j\le m_0\\j/m_0\in I_p}}\binom{m_0}{j}z_p^j(1-z_p)^{m_0-j}.
$$
Take independent Haar links and independent uniform cuts on the two tori. Denote this integration by $\mathcal H$. Put $Y=\sum(1+\sigma_pc(U_p))/2$ over all plaquettes of both tori, where $\sigma_p$ is the closing sign. Let $N_P$ be their total count. The common Wilson tilt in this joint integral is $e^{2\beta Y}$ up to a constant. With $P_D(x)=\sum_{j=0}^{D}x^j/j!$, form the real number
$$
S_{D,m_0}(B)=
 \frac{\mathcal H[(b_{m_0}(z_{\rm short})-b_{m_0}(z_{\rm long}))P_D(2\beta Y)]}
      {\mathcal H[P_D(2\beta Y)]}.
\tag{20}
$$
The denominator is at least one. Both polynomials can be integrated monomial by monomial. Any odd coordinate exponent gives zero. For a single link with even exponents $2a_j$, the factor is $\prod_j(2a_j-1)!!/\prod_{k=0}^{\sum a_j-1}(g+1+2k)$. This is the normalized sphere moment in $g+1$ real dimensions. The lane has used this Haar calculation for other integrals. Equation (19) makes the numerator in (20) exactly zero for every $D$ in its range. Multiplication by the analytic product of the two partition functions preserves the zero coefficients. [Prior Haar and Bernstein calculation](gap-k2-integrated-activity-astra62.md#L78)

For any $0<\eta<1$, the signed mass lies in $[S_{D,m_0}(B)-E,S_{D,m_0}(B)+E]$, where one can take
$$
E=2\min\!\left(1,\frac{(2\beta N_P)^{D+1}}{(D+1)!}\right)
 +2|F|\left(\frac{1}{4m_0\eta^2}
                  +2\pi C\sqrt{2(1+k_f\beta)\eta}\right).
\tag{21}
$$
The relative Taylor remainder of $e^x$ is at most $x^{D+1}/(D+1)!$ for $x\ge0$. The normalized exact tilt is a mixture of the normalized polynomial tilt and its positive remainder. This proves the first error for a read in $[-1,1]$. The polynomial $b_{m_0}$ is the chance of reporting $B$ from independent binomial fractions of means $z_p$. Chebyshev bounds a displacement larger than $\eta$ by $1/(4m_0\eta^2)$ per face. Within $\eta$ of either interval endpoint the class-angle interval has length at most $\pi\sqrt{2\eta}$. Indeed $|\cos x-\cos y|/2\ge\sin^2(|x-y|/2)$ on $[0,\pi]$. Use the angular density bound in (17) and sum over both periods. These are polynomial bounds for the original hard bins. The auxiliary binomials are integrated exactly in (20).

Equations (16), (20) and (21) give a sign-sensitive finite-cutoff calculation with an explicit within-bin bound. Their group and dimension changes are exactly those in (11) and (17). For fixed cutoff the enclosure width in (21) tends to zero by taking $\eta$ small, then $m_0,D$ large. For a fixed absolute Taylor accuracy this bound uses degree of order $\beta_K N_P+1$. Here $N_P$ grows as $L^{dK}$ for fixed physical sizes. The remaining finite sums and the least-root value of $\beta_K$ were not evaluated numerically. No sign on a cofinal set follows from this finite formula. Equations (12)–(14), (17) and the zero coefficients (19) give the bounds obtained without such an evaluation.

## The two upper tests

**PROVED arithmetic, Wilson verdict open.** Let $\delta_i'$ denote the contrast at spatial side $2m$ and periods $2v,4v$. In 4D the two sufficient tests in row 1779 (6) read
$$
32\bigl(|\delta'_0|/3+|\delta'_1|\bigr)
       \le |\delta_0|/4+|\delta_1|/2,\qquad
|\delta'_0|/3+|\delta'_1|\le h/(256V).
\tag{22}
$$
The doubled volume is $16V$. Even for $v=8$, $V=2^{39}$ and the absolute threshold on the right is $h/2^{47}$. In 4D U(1) (22) is identical. In 5D SU(2) replace $32,256$ by $64,512$ and use $V=m^4v$. Those constants follow by inserting $s_0=1/4,s_1=1/2$ into (6).

Restrict each contrast to the group in (14a) where all orientation means are within $\varepsilon_K$ of $g/d$. Use the true conditional functions there. The error in each $\delta_i$ is at most $M_gD_*/2$. It costs at most $3VM_gD_*/4$ in $A_{\min}$ and $4VM_gD_*/3$ in $A_{\max}$ at that box. These costs tend to zero for both physical sizes. The signed masses on the retained set, weighted with the two different $g_i$, still need to be estimated. Equation (14) shows why a smooth function of the unscaled traces misses a fixed detectable signal. Equation (17) shows why a short list of finely resolved bins misses it as well. On the retained set (16) permits errors much larger than $h/2^{47}$. Its permitted error is an upper bound, so its size does not prove failure of (22). I have neither inequality in (22), nor either strict rejection inequality from row 1779 (6), on an unbounded set of original cutoffs.

**Twin signs.** For weak compact U(1), recovering $g_i$ from exact face cosines leaves the hot-minus-cold distribution of those cosines. For 5D SU(2), both that distribution and the colour information inside its fibres remain. Row 1779's free Maxwell quadratic calculation has positive volume-weighted magnetic response at both sizes. It does not give the interacting signs for these indicators. The proposed $A(2v)\ge3A(v)/4$ with $A(v)>0$ is open for both twins at the fixed pair. In 3D compact U(1), exact cosines again fix the boundary field up to gauge and inversion almost surely. Use the oriented product of all faces on $S^2$. Every proper nonempty subset has an exposed edge. Here (10) gives no positive spatial lower bound. For the gapped 3D Villain comparison one still needs the thermal correction of the specified mark. The Wilson weight in (11) and (20) is for the cosine action. At $\beta=0$ the target and both twin measures restrict to the same product Haar law on an embedded fine patch at either period. Both upper tests hold with zero costs and detection fails. [Row 1779, twin controls](gap-purity-direction2-astra62.md#L126)

## What remains in (5)

**CITED identity on the larger box.** Row 1779 gives $D_W=D_{\rm ref}+H_0(2v)+H_1(2v)+R_{\ge2}$. The required allowances are $D_{\rm ref}\le3h/4$ and $R_{\ge2}\le h/8$ at the same cutoffs as (4).

**PROVED bound for the two labels at one site.** Let $x=s_0b_0,\ y=s_1b_1$ at one period. At that site $B_{0,x}B_{1,x}=0$ since $J_0J_1=0$. Its two-label coefficient in the finite logarithm is exactly
$$
k(x,y)=\log(1-x-y)-\log(1-x)-\log(1-y).
$$
Let $V'=2^dV$ be the volume of the larger box at its shorter period. All same-site pairs in $R_{\ge2}$ contribute $R_{\rm same}=2V'[k_{\rm long}-k_{\rm short}]$. Each site has one unordered pair of labels. Row 1779 (2) gives $b_0+b_1\le337/512$. Hence $x+y\le337/1024$, and this holds on the segment between the two period means. On that segment
$$
|dk|\le\frac{337}{687}\left(\frac{|dx|}{1-x}+\frac{|dy|}{1-y}\right).
$$
Indeed $|\partial_x k|=y/[(1-x-y)(1-x)]$, and the other derivative interchanges $x,y$. Each coordinate is monotone on the segment. The integrals on the right are precisely the two absolute log differences in (3), before multiplication by $2V'$. Therefore
$$
|R_{\rm same}|\le(337/687)A(2v).
\tag{23}
$$
If S1 gives its last allowance, this spends at most $(337/687)h/8<h/16$. A sufficient remaining upper bound for coefficients touching at least two distinct sites is $(350/687)h/8$. The same calculation holds in 4D U(1) and 5D SU(2), with their actual moments. It uses the common noise mean and the two disjoint labels.

**ARGUED scope.** The many-site bound and $D_{\rm ref}\le3h/4$ remain open on the required cutoffs. The reference uses unnormalized cut masses. As row 1779 shows, adjoining a neutral identity transfer of dimension $q$ leaves the local reads fixed and adds $\log q$ to $D_{\rm ref}$. Neither the boundary estimates nor (23) control that scalar. The reference and the higher coefficients must be bounded for the same larger box where (22) is used. [Row 1779, (5) and spectator test](gap-purity-direction2-astra62.md#L91)


## Ladder update

**GUESSED, S1.** The original mean calibration and (4) remain open. The support bound (8) loses its lower margin at late cutoffs. The dissipation bound (18) reaches shrinking meshes. Equations (14a)–(14b) calibrate the scaled fine boundary energy on all four boxes. One can discard even boundaries whose scaled orientation means miss $g/d$ by $[\log(2+\beta_K)]^{-1/4}$. The remaining uncertainty is the signed response inside the retained group. It can depend on the arrangement of fine traces and on their correlations with the flowed read. In SU(2) it also permits colour variation at fixed traces. Neither the pointwise colour term nor the discarded groups decide (22).

**PROVED partial S4 bound.** Conditional on $A(2v)\le h/8$, (23) bounds the same-site part by less than $h/16$. The common reference mass and the coefficients on two or more distinct sites still require estimates. All new proofs here are hand arguments by Codex, without an independent check. No computer result is used as a proof step. This research row grants no status.

RESULT: S1 remains open. The scaled fine boundary energy admits a four-box calibration. Its period difference cannot supply detection through regular functions of patch averages. The unmarked flowed-plaquette calibration and both dyadic upper tests remain undecided.
