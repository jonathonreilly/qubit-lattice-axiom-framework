# PI189i. A paired reveal with a fourth-power upper, exact resolution and finite detection

23 December 2026 UTC. OpenAI Codex. Working argument. [Plan and search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round189i.md). Use the ordinary Wilson circles and infinite limits of [SG189i](spatial189i.md) at fixed $\beta>0$. This second test can use a whole disclosed part of two rows, with an arbitrary function of those data in the second-norm unit ball. It does **not** give the fourth power for all the multipliers of SG (1).

## 1. Test and bounds

Independently of the gauge field choose a spatially stationary random total order on the labels $i=(z,a)$ of the positive spatial links. At $i$ disclose the pair of raw links $(X_{-1,i},X_{1,i})$ at once. The whole order is known from the outset. Do not disclose $X_0$ or any temporal links. Write $\mathcal F_{<i},\mathcal F_{\le i}$ for the two prefixes. A test $F$ at $i$ is

* measurable through $i$, with zero conditional expectation before $i$,
* invariant under vertex gauges and odd under interchanging the rows,
* real and of second norm at most one, including the order average.

Write $\bar F$ for the average over the independent order at a given field. Use this averaged function separately at both ends of the correlation. Spatial translation before averaging acts also on the order. Let $C_F(t,D)$ denote the spatial spectral integral over $D$ of $-E\,\bar F\,U_y\tau_t\bar F$, using the conventions of SG. For convenience use reflection-symmetric momentum sets. With $D$ omitted use the whole torus. Then
$$
 0\le C_F(j,D)\le {|D|_{dp}\over j-1} \quad\text{on the finite circle},
 \qquad
 0\le C_F(t)\le C t^{-4}\quad(t\ge2)\quad\text{on the infinite law}.     \tag{1}
$$
The constant is absolute. No support width enters. The finite bound permits all stationary orders, with no dependence on how wide their prefixes are. The power on the infinite law is sharp for the corresponding paired test of a massless Gaussian field (§4).

Indeed the translates of the **unaveraged** test at distinct sites are orthogonal by conditioning before the later label, separating the two possible orders by events known initially. Thus the raw spatial spectral measure of $\bar F$ is dominated by $dp$, by contraction on averaging any spatial polynomial in these translates. The finite time-odd insertion is skew by interchanging endpoints of a two-step path. Its kernel exists in second norm by conditional Jensen, since the two endpoint density relative to the product of row Haar measures is bounded above and below at fixed volume. Equivalently approximate by bounded odd functions and use raw contraction. The variance proof of SG (1) gives the finite claim.

On the infinite law let $P$ be the positive transition on the gauge-invariant row space $\mathcal H$ as in [OL188i §3](link188i.md), $v_F=[\tau_1\bar F]$, and $\nu_F$ its joint spectral measure for $E=-\log P$ and spatial translations. A zero eigenvalue has $E=\infty$. The argument of SG (5) now gives
$$
 2\int {d\nu_F(E,p)\over1-e^{-2E}}\le dp,\qquad
 \|\mathbf1_{[0,h]}(E)v_F\|^2\le C h^4\quad(0<h\le1).               \tag{2}
$$
Use the cone $a(p)=2\operatorname{arsinh}\max_m|\sin(p_m/2)|\le E$ as justified in SG §2. In fact the upper for $C_F(t,D)$ is
$\frac12\int_D\sup_{u\ge a(p)}(1-e^{-2u})e^{-(t-2)u}\,dp$, with the limiting convention at infinity. Integrating (2) or splitting the last exponential in half gives (1).

## 2. Nothing moving is lost on the infinite row

Choose the following particular stationary order. Tile space by nested dyadic cubes with origin offset uniform and compatible modulo each $2^k$ in each axis, using independent binary digits. Concatenate the eight children inside each cube in lexicographic order and the three orientations at each site in fixed order. A given pair of labels share a cube almost surely, since the probability of separation at size $2^k$ is at most their site distance in first norm divided by $2^k$. All intervals are finite. At a given site the position in its cube is uniform among $2^{3k}$ positions by the offset rule. This excludes first and last sites by letting $k$ grow and using countability. The order has type $\mathbb Z$.

Let $Q_i$ be conditional expectation through $i$ minus that before $i$ on the product with this order. Define bounded maps from $\mathcal H$ into raw second norm by
$$
 Lg={g(X_1)-g(X_{-1})\over\sqrt2},\qquad D_i g=Q_i Lg.
$$
The range lies in the test space up to normalization, since the prefixes are stable under the gauges and reflection, and the law has both symmetries. Then
$$
 \boxed{\quad
 \sum_i D_i^*D_i=I-P^2,\qquad
 D_i^*F=\sqrt2\,E[\bar F\mid X_1]=-\,\sqrt2\,v_F .\quad}           \tag{3}
$$
In the last identity identify the row copies by translation. In particular the closed linear span of these $v_F$, allowing translations and the three directions, is exactly $\ker(I-P)^\perp$. Also $\|D_i\mathbf1_{[0,h]}(E)\|_{\rm op}^2\le C h^4$ and $\|D_i P^k\|_{\rm op}^2\le C(k+1)^{-4}$ by (1)–(2) and duality.

To prove the resolution, fix the order first. The increasing union reveals both entire rows. The decreasing end is contained in the full raw exterior tail, since before a sufficiently early label the two lists avoid any fixed box. By [ET54 (1)](tail54.md) the tail is time-invariant. Thus the projection of the difference $Lg$ on that end is zero, including in a mixture. This use of the tail would not follow with a common middle row adjoined. Martingale convergence in the two directions, followed by order averaging, gives the sum of squared norms $\|Lg\|^2=\langle g,(I-P^2)g\rangle$. Polarization and monotone bounded convergence give the strong sum. Conditional expectations with a known order can be formed by finite truncation of each prefix and second-norm convergence, so this disintegration uses measurable versions. For the adjoint, $Q_i F=F$. Pair with $Lg$ and use oddness, then use the conditional row identification of OL for $v_F$. Finally a vector orthogonal to all these row tests has $D_i g=0$ at every link and conversely. Positivity of $P$ gives the stated kernel.

## 3. Detecting the band on the original finite circles

Let $B_{s,j}(D)$ be the supremum of $C_F(j,D)$ over all stationary order laws and their tests at the origin, and over the three orientations there. Suppose $s,j\to\infty$ on a sequence giving the stated local limit. If an open symmetric $D$ has nonzero row projection on $0<E\le H<\infty$, then
$$
             \liminf B_{s,j}(D)^{1/j}\ \ge\ e^{-H}.                \tag{4}
$$
There is no requirement to take space first or to handle varying observations by local weak convergence. This includes $D$ the full torus. We give the argument because passing directly to the limit in a conditional expectation on an expanding prefix would leave a gap.

Choose a real continuous invariant cylinder $g$ and a continuous even $0\le w\le1$ supported in $D$ with positive $w$-weighted mass in that band for $(I-P^2)g$. This follows by regularity and density with gauge averaging. For $Y=Lg$ the limiting reflected vector is $-(I-P^2)g/\sqrt2$. Hence $C_Y(k+2,w)\ge c e^{-kH}$ at every fixed positive integer $k$, writing $w$ for spatial integration against that weight. On the finite circles this same lower holds eventually with $c/2$ at **fixed** $k$, by trigonometric approximation and the uniform raw bound. The raw norm bounds the corresponding signed square root by Cauchy and contraction of the spatial filter $\sqrt w$.

For any tolerance $\delta>0$, take a fixed large four-dimensional box of radius $R$ containing the support of $Y$. On the limiting law its conditional expectation given the entire exterior has second norm below $\delta$, by ET54 and the difference. The same norm on sufficiently large finite circles is below $2\delta$. Indeed the conditional integral is the same continuous function of a fixed finite collar by the Wilson specification with positive denominator. This also bounds conditioning on any smaller exterior list.

Partition the finite spatial torus into blocks by cutting each axis into intervals of a fixed length $b$ and one possible shorter remainder. Randomly translate the partition uniformly, concatenate blocks in random order and reveal links within a block in fixed relative order. Include the partition and order choices as independent initial information (or condition on the resulting order as explained below). With probability at least $1-C(R+1)/b-Cb/s$ all spatial labels meeting the box are in one block. On this event the sum of the increments $Q_iY$ in that block equals $Y$ minus its prediction before the block, of norm at most $2\delta$ for each such order. Take this sum on the good event and zero otherwise. Its distance from $Y$ in product second norm is at most $2\delta+\|Y\|_\infty\sqrt{C(R+1)/b+Cb/s}$. Only $M\le C(b+1)^3$ possible labels near the origin occur. Each summand, including its selection event, satisfies the test conditions with norm at most $K=1+\|Y\|_\infty$. Averaging out extra initial information given the order keeps the prefix property, zero prior prediction and norm bound, since the field is independent of all choices. The averaged sum still has the stated approximation accuracy.

For a fixed $k$ make this error smaller than $\frac12\sqrt{c/2}\,e^{-kH/2}$, choosing $R,b$ before taking the size limit. The positive signed quadratic form at lag $k+2$ and weight $w$ has a triangle inequality for its square root. Thus some normalized test, translated to the origin, has
$$
 C_F(k+2,w)\ge c e^{-kH}/(8M^2K^2).
$$
Using this bound directly in log convexity would lose the cost of $M$ in the exponent. Instead **extrapolate the sum first**. Denote its order average by $S$. We have $C_S(2,w)\le K^2$ since for a given order the selected sum is an orthogonal projection of $Y$. Also $C_S(k+2,w)\ge c e^{-kH}/8$. For $j>k+2$ log convexity on the circle gives
$$
 M^2K^2 B_{s,j}(D)\ \ge\ C_S(j,w)
   \ \ge\ K^2\big(c e^{-kH}/(8K^2)\big)^{(j-2)/k}.
$$
The first inequality uses the triangle inequality **at the midpoint** and spatial stationarity. For fixed $k$ the price $M^2$ now disappears on taking the root and limit inferior. Send $k$ to infinity to obtain (4). No estimate of the rate of tail convergence is used. No simplicity follows from testing the moving spectrum.

## 4. An actual paired test saturates the power in a gapless control

Replace Wilson links by a real massless nearest-neighbor Gaussian field on $\mathbb Z^4$ with spectral density $1/\sum_{\ell=0}^3 4\sin^2(p_\ell/2)$ against probability Haar. This is locally integrable. Use one scalar label at each site of a spatial row and any independent stationary order as above. The time covariance in spatial Fourier variables is
$$
 {e^{-|t|\omega}\over 2\sinh\omega},\qquad
     2\cosh\omega=2+4\sum_{m=1}^3\sin^2(p_m/2)
$$
off the null point $p=0$, by the second-order difference equation and its unit source. The two spatial fields $(\phi_1+\phi_{-1})/\sqrt2$ and $Y=(\phi_1-\phi_{-1})/\sqrt2$ are independent by Gaussianity. The covariance $R$ of $Y$ has multiplier $r=e^{-\omega}$, bounded above and bounded away from zero. Thus earlier observations of the even field do not affect prediction of $Y_0$.

Use $F_0=Y_0-E[Y_0\mid\mathcal F_{<0}]$. To control the order average one needs a **lower** on its overlap at small momentum. The kernel of $R$ is nonnegative with sum one. Indeed start a simple symmetric nearest-neighbor walk one level above a horizontal plane and stop at its first hit. The lazy one-dimensional height hits almost surely. The characteristic function of the horizontal displacement from height $l$ solves the same homogeneous recurrence with boundary value one and is bounded, hence is $e^{-l\omega}$. In particular the precision
$$
 Q=R^{-1}=2I+(-\Delta_{\rm space})-R=8I-A
$$
has $A\ge0$ entrywise with row sums seven (six neighbors plus $R$). On the as yet undisclosed labels $S$ including zero, the conditional covariance is $(Q_{SS})^{-1}$. This follows from orthogonal projection on the closed linear span of earlier Gaussians, or the block inverse formula for $R$. All compressions are boundedly invertible since $r$ is bounded above and below. The convergent series in $A_{SS}/8$ gives entries nonnegative, diagonal at least $1/8$, row sums at most one.

Consequently $g_z=E[\bar F_0Y_z]$ is nonnegative, $\sum_z g_z\le1$, and $g_0=E F_0^2\ge1/8$, by using zero on earlier labels and the conditional covariance elsewhere before averaging. The averaged residual is a linear filter of $Y$ with multiplier $b(p)=\widehat g(p)/r(p)$, continuous with $b(0)\ge1/8$. This uses the second-norm equivalence to square summable coefficients and the Gaussian linear projection for each order. The normalized test $F=F_0/\sqrt{g_0}$ therefore has
$$
 C_F(t)={1\over g_0}\int |b(p)|^2\,\sinh\omega\,e^{-t\omega}\,dp
       \ \sim\ {3 |b(0)|^2\over \pi^2 g_0}\,t^{-4}.                 \tag{5}
$$
Subtract the two adjacent-time differences in the covariance to obtain the sign and the factor $\sinh\omega$ for $t\ge2$. For the limit use $p=q/t$, $\omega\sim |p|_2$ near zero and $\omega\ge c|p|_2$ throughout the principal cube. The radial integral is $4\pi\int_0^\infty r^3e^{-r}\,dr/(2\pi)^3=3/\pi^2$.

This control really uses a single normalized innovation with an averaged order. The power is therefore compatible with a massless field even after imposing the paired prediction constraint. Its linear sector has the same cone and time-odd variance bound. It supplies no counterexample in SU(2). A Wilson argument must do more at small momentum than charge the norm once per revealed label. Independent check open.
