# Fourth moments and discrimination of stationary Wilson laws (FM322)

31 December 2026 UTC. Same-family working argument, independent scrutiny open. Use [VG264 §§1–2](vacuum264.md), [MT200 §§1–4](match200.md) and [MA53 (2)](match53.md) with their hypotheses on the supplied four-dimensional pure isotropic Wilson SU(2) system. Haar is probability and the cost is $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face. Stationary means invariant under all translations. We use no small-heat premise, phase uniqueness, Lorentz symmetry or identification of a field.

## 1. A power beyond the quadratic comparison

Let $d_\beta(r)$ be the supremum total variation distance on the internal links of $B_r=[-r,r]^4$ for pairs of stationary Wilson Gibbs laws at the same finite $\beta>0$. Use the event convention. There are absolute $C<\infty$ and $p>2$ such that for all integers $r\ge b\ge1$ and all $0<\beta<\infty$,
$$
 \boxed{\qquad 1-d_\beta(r)\ \le\
     C \left(\frac{b}{r\,d_\beta(b)}\right)^p .\qquad}                 \tag{1}
$$
Read zero denominators as vacuous. The compactness argument gives no numerical value of the exponent. The result is significant if the laws differ on a smaller box. No positive lower of the requisite size on their overlap in a growing box at physical tuning is known here.

In fact for **every stationary Wilson Gibbs law**, with $\Pi$ the raw joint translation-invariant projection and $A_R$ averaging all translations in $B_R$, every real gauge-invariant local reading $g$ in $B_b$ obeys
$$
 E|A_R g-\Pi g|^6\le C(b/R)^p E|g-\Pi g|^6,\qquad R\ge b .           \tag{1a}
$$
This holds for arbitrary finite sixth norm with no change in $p$. For second norms alone the static term satisfies
$$
 \operatorname{Var}(\Pi g)\le
 \frac{C (b/r)^2}{(1-d_\beta(r))^{2/p}}\operatorname{Var}(g).         \tag{1b}
$$
Equation (1b) reduces the overlap penalty in [VA316 (4)](vacuum316.md).

The estimate behind (1) is on the Wilson correlations themselves. In **any jointly ergodic** stationary Gibbs law take a real centered gauge-invariant mark $f$ on $B_b$ with $|f|\le1$ and invariant under all signed axis permutations about its center. Write $v=E f^2$, and
$$
 A_R f=(2R+1)^{-4}\sum_{x\in B_R}\tau_x f,\qquad R_j=2^j b .
$$
Then
$$
 \boxed{\qquad
 \lim_{J\to\infty}\ \sup_{\beta,\ \mathrm{law},\ b,\ f,\ v>0}
 \frac1J\sum_{j=J}^{2J-1}
        \frac{R_j^2}{b^2 v}\,E (A_{R_j} f)^4=0 .
 \qquad}                                                           \tag{2}
$$
In particular the estimate pays the variance even for a very rare bounded mark. The proof uses sharp one-coordinate cones and the fourth moment at the **second** moment normalization. It gives no Wick rule at the fourth power of the field normalization.

## 2. Limits of the second moments

The input in each axis is the positive reflected contraction $P$ with $P[1]=[1]$, axial and swap positivity and symmetry, and joint spectrum $(e^{-h},e^{iu_k})$ with
$$
 |\sin(u_k/2)|\le\sinh(h/2),\qquad -\pi\le u_k\le\pi .
$$
At each fixed coupling the stationary cylinder convention uses both spatial halves, temporal link integration and the true Perron divisor before the spatial limit. VG264 §§1–2 gives the geometry on every stationary DLR law, including ergodic components. For our ergodic law the raw translation measure of $f$ has no zero atom and has density $D$ in probability Haar angles. MT200 (4), (6a) give
$$
 D(u)\le C v(b^4+b^2/|u|^2),\qquad
 \|P^l V f\|\le C\sqrt v\, b/(b+l),                                \tag{3}
$$
where $V$ puts the near face at the reflection and $l\ge0$. For noninteger $l$ bound by the preceding integer via spectral monotonicity. The spatial marginal density is at most $Cv(b^3+b^2/|u_{\rm sp}|)$ as in MT200 §3. In fact on $|u_0|<1/b$ integrate (3) there. On its complement retain $u_0$ and use the three successive $Cb$ conditional density bounds of MT200 (3). This gives
$$
 \left\|(2R+1)^{-3}\sum_{|z|_\infty\le R}\tau_{(t,z)} f\right\|_2^2
       \le C v(b/R)^2,\qquad R\ge b.                                \tag{4}
$$
Use the squared normalized Dirichlet kernel bounded by $\prod_k\min(1,C/(R|u_k|)^2)$ and the integrability of its rescaled bound times $1+1/|u_{\rm sp}|$. In particular each summand in (2) is bounded.

For any sequence $R/b\to\infty$ allow **all** the data to vary. Use the density
$$
 d_R(q)=\frac{D(q/R)}{R^2 b^2 v}
$$
on $[-\pi R,\pi R]^4$, zero outside. This is the rescaled spectrum of the mark at positions $x/R$, with covariance multiplier $R^2/(b^2v)$. The convention off the torus is $d^4q/(2\pi)^4$. By (3), $d_R\le C((b/R)^2+|q|^{-2})$. After extraction it converges as measures on bounded sets against continuous compactly supported tests to a density $d$ bounded by $C|q|^{-2}$. This also gives covariance convergence for smooth compactly supported position tests with Riemann weights $R^{-4}$. Their lattice Fourier transforms on the central cube decay to any power uniformly by repeated summation by parts and $R|\sin(q_i/(2R))|\ge |q_i|/\pi$. The same argument works for two-position test kernels by summation in a single position.

In every axial splitting $q=(s,k)$ we have, initially for almost every transverse $k\ne0$,
$$
 d(s,k)=\int_{E\ge |k|_\infty}\frac{2E}{s^2+E^2}\,\nu_k(dE),
                  \qquad \nu_k\ge0 .                               \tag{5}
$$
Here are details including the possible contact at zero time. The joint spectral measure of $Vf$, multiplied by $R^2/(b^2v)$ and sent to $(E,k)=(Rh,Ru_{\rm sp})$, has integral against $e^{-tE}$ bounded by $C/t^2$ for every fixed $t>0$ eventually, by (3). Discard infinite energy. Take a vague limit. The cone gives uniform tightness in $k$ at bounded $E$ and the bound at $t/2$ controls the tail after damping. At separated positive scaled time the lattice covariance multiplied by $R^2/(b^2v)$ is exactly the transform with $e^{-(l-2b)E/R}$ for center displacement $l>2b$, by the reflection symmetry of $f$. Its limit is therefore the spatial Fourier transform of the damped limit measure $\nu(dE,dk)$ with support $E\ge |k|_\infty$. The convergence is locally uniform away from time zero on the scaled lattice by the same tail bound. This agrees as distributions there with the inverse transform of $d$ by the preceding Riemann comparison. For instance in two positions use a test in their difference times a smooth weight of integral one in the first position. On compact intervals of positive time separation, the resulting spatial distributions are tempered by the uniform damping bound.

Against smooth compactly supported momentum tests in $k$, the inverse transform in $s$ of $d$ is continuous right through time zero because $\int d(s,k)\,ds/(2\pi)\le C/|k|$. Thus increasing the positive exponentials to one as $t\downarrow0$ identifies the $k$ marginal of $\nu$ with this integral times $d^3k/(2\pi)^3$. No extra contact term is possible. Disintegrate relative to $d^3k/(2\pi)^3$ absorbing the density into $\nu_k$. Evenness and Fourier transformation of $e^{-|t|E}$ give (5).

Put $x_i=q_i^2$ and $L(x)=d(q)$ using evenness. With $X=\max_{j\ne i}x_j$, (5) gives
$$
 0\le-\partial_i L\le L/(x_i+X),\qquad
 0\le\partial_i^2L\le 2L/(x_i+X)^2 .
$$
Along almost every coordinate line $L$ is decreasing, $x_i L$ is increasing and $1/L$ is concave where positive. The last assertion follows from $(\partial_i L)^2\le L\partial_i^2 L/2$ by Cauchy. We use non-strict monotonicity. These line conclusions extend to the closed orthant away from the common origin. Indeed the bounds on first derivatives along almost all lines give locally bounded weak derivatives away from zero, hence a locally Lipschitz representative extending to faces there. In particular the inequalities
$$
 L(x+u e_i)\le L(x),\qquad
 L(x+u e_i)\ge L(x)\frac{x_i+X}{x_i+u+X},\qquad u\ge0               \tag{6}
$$
extend by continuity. They imply either identically zero or strictly positive away from zero, by comparing any two points to their coordinatewise maximum. Concavity and the uniform second derivative bounds on compact line intervals pass by limits of good lines, the latter as bounds on second differences. This also gives the Taylor bound with Lipschitz first derivative along such lines up to a one-sided endpoint.

## 3. What must happen at most dyadic scales

Average point masses at $(d_{R_j}, R_j^2 E (A_{R_j} f)^4/(b^2v))$ for $J\le j<2J$, along any sequence of choices of data with $J\to\infty$. The first coordinates use the topology of vague convergence of locally finite measures. By (3)–(4) the pairs are in a common compact metrizable set, using exhaustion by bounded cubes and the common locally integrable majorant. Take a weak limit of the averages. Every pair in its support is the limit of actual pairs with $R/b\to\infty$. Its first marginal is invariant under the continuous transformation $d(q)\mapsto d(q/2)/4$, since this sends $d_R$ to $d_{2R}$ and the two end terms cost $O(1/J)$ on bounded tests.

For a limiting density, $s^2d(s e_1)$ is bounded and increasing in $s>0$ by (6). Evaluations of the continuous representatives are measurable by local averaging. Invariance of the distribution makes the values at $s$ and $s/2$ equal almost surely, first simultaneously on positive rational $s$, then everywhere. Thus for almost every limiting density the axis values are $a/s^2$ for some $a\ge0$, on every axis by symmetry.

We claim this forces
$$
                         d(q)=a/|q|^2 .                             \tag{7}
$$
The zero case follows from (6). For $a>0$ write $F=a/L$. It is separately concave and $F\ge x_i$ by the axis formula and monotonicity. Thus $G=F-\sum_i x_i$ is increasing in every coordinate. Indeed from any fixed base, $F\ge x_i$ gives lower limiting secant slope at least one at infinity. By concavity every shorter chord from that base has slope at least one. Consequently $G\ge0$. It vanishes on each two-coordinate face by applying the second inequality in (6) from a point on an axis. The exact coefficient one in the limiting cone is important here.

For completeness, fix $x_1=B\to\infty$ and keep the other three coordinates bounded. In the larger range $0\le x_j\le\sqrt B$ for $j>1$, (6) gives $L\asymp a/B$. The derivative bounds above give $|\partial_jG|\le C$ and a Taylor remainder bounded by $C u^2/B$ on segments of length $u$ in these coordinates. For any fixed bounded values of the other coordinates, at $x_j=0$ compare the forward secant of length $\sqrt B$ in $x_j$ with the same secant when only $x_1$ is nonzero initially. The latter is zero and the difference is $O(B^{-1/2})$ by the first derivative bound. The Taylor bound gives the same estimate on the derivative at zero, and therefore on the increment to any fixed $x_j$. Add the three increments from the first axis. This gives $G(B,x_2,x_3,x_4)\to0$. Its nonnegative monotonicity proves (7) without assuming a rotation group in the limit.

## 4. A fourth moment incompatible with the extremal two-point limit

Take a convergent sequence of pairs as in §3 for which (7) holds. Look at the four-point functions
$$
 W_R(y_1,\ldots,y_4)=\frac{R^2}{b^2 v}
                E\prod_{\alpha=1}^4\tau_{R y_\alpha} f
$$
on the mesh. On each region where **one** coordinate strictly orders the four points these have a subsequence converging locally uniformly on the mesh to a real analytic function. If $t_1<t_2<t_3<t_4$ are their ordered coordinates, the limit satisfies
$$
                |W|\le C/[(t_2-t_1)(t_4-t_3)] .                     \tag{8}
$$

To justify analyticity first note that slab insertion of a bounded gauge-invariant word $g$, $|g|\le1$ on $0\le t\le w$, is a contraction on reflected states. On future representatives use $A_g F=g\,\tau_{w e_0}F$. Its adjoint for the reflected form on representatives is the same operation with the conjugate slab reflection $g^\sharp(t)=\overline{g(w-t)}$ in time notation (including link reversal), by translating the cut. Here the slab action $A_g$ is distinct from the averaging operator $A_R$. For $B=A_g^* A_g$ as an operation on representatives, all $\|B^kF\|_{\rm refl}$ are bounded by $\|F\|_{\rm raw}$ by pointwise bounds. Repeated Cauchy gives
$\|A_g F\|_{\rm refl}^2\le\|F\|_{\rm refl}^{2-2^{-j}}\|B^{2^j}F\|_{\rm refl}^{2^{-j}}$
by first writing the squared norm as $\langle F,BF\rangle$. Let $j$ increase. This also handles the null space, without assuming conditional independence of infinite half-spaces.

Use that coordinate as time and represent the ordered product by the four slab insertions between constant states, with three intervening operators. Successive spatial displacements are represented by the commuting spatial shifts in each gap since the constant is invariant. Extend an intervening operator to complex scaled displacements $(z,\mathbf w)$ by the multiplier
$$
          \exp[-(Rz-2b)h+iR\mathbf w\cdot u_{\rm sp}] .
$$
Use principal angles, deleting the null transfer where the real gap is positive. On mesh displacements this is exact. By the lattice cone $|u_k|\le C_0h$ globally. On compact subsets with ordered real times, in a sufficiently small complex neighborhood the multiplier is bounded by $\exp(-R\Re z\,h/2)$ for large $R/b$. There it is operator holomorphic by local exponential domination. At the two ends act with the available damping on the end vectors $Vf$ or their reflected versions. Each costs $C\sqrt v\,b/(R\Re z)$ by (3). The other factors are contractions. Thus the normalized holomorphic functions are locally bounded and normal family compactness gives the claimed extraction and (8). Use exhaustion in the finitely many choices of axis and order. All limits agree on overlaps by common real mesh values.

In any such region the limit is harmonic in either **end point** as a function of its four coordinates. For example separate the first point by a fixed plane strictly between it and the second, allowing a small neighborhood of the first. Use the nearest site plane on the lattice. Test the first point against $\Delta\phi$ supported there, with $\phi$ smooth compactly supported and Riemann weights $R^{-4}$. The reflected squared norm of the smeared mark multiplied by $R^2/(b^2v)$ tends to zero. Indeed §2 gives the pairing of the two smearings reflected across the chosen plane in the limiting covariance (7). The inverse Fourier transform of (7) has Laplacian $-a\delta_0$ and their supports are separated. The reflection of the mark is itself at the reflected center. The other three marks have joint reflected norm at most $C\sqrt v\,b/R$ locally, by keeping the gap from the furthest one to its neighbor and using the slab contractions just proved. Reflected Cauchy gives the asserted vanishing after the normalization of $W_R$ even if $v\to0$.

Now fix any ordering region and **any** one of the four points. There is an open subset of that region where a second axis strictly orders the points with the chosen point at an end. Hence the Laplacian in this point vanishes there. It is real analytic throughout the first region, which is connected, so vanishes throughout. This step does not use locality of a reconstructed relativistic field.

Fix the other three points with mutually distinct entries in each coordinate. As the first point varies, the regions cover $\mathbb R^4$ except at most $3^4$ points obtained by choosing one of those three entries independently in each coordinate. Near any such exceptional point, take a coordinate of largest displacement from it. The four entries there are distinct, with at most one of their consecutive gaps small. Thus (8) gives $O(1/\mathrm{distance})$. These singularities of a harmonic function are removable in dimension four. For instance cut out a ball of radius $\delta$ with a smooth cutoff. The largest distributional Laplacian error is $O(\delta^4\delta^{-1}\delta^{-2})=o(1)$, so the harmonic equation holds across the point. At infinity the same estimate (8) using a coordinate of largest modulus gives decay to zero. Liouville gives $W=0$. The generic choices of the other three points are dense, proving this on all regions.

Finally average the four spatial centers independently at each fixed four-tuple of times. Even when times coincide the absolute value of this **averaged** normalized correlation is bounded by a constant by (4), Cauchy on two spatial averages and the supremum bounds on the others. The fraction of tuples with two scaled times within $\delta$ is $O(\delta+1/R)$. Away from these tuples the limit is zero uniformly by the ordered-region conclusion. Let $\delta$ decrease to zero. Thus $R^2 E (A_R f)^4/(b^2v)\to0$ on the sequence. The argument applies on every subsequence for which the pair converges and (7) holds. It follows that almost every pair in the limiting averages of §3 has second coordinate zero. Uniform boundedness proves (2) by contradiction.

## 5. From the averaged estimate to all radii

Stay first in a jointly ergodic law. Let $T_j g=A_{2^j b}(g-Eg)$ for a scalar mark on $B_b$ (invariant under signed axis permutations). Form a measure $\lambda$ by summing copies of the law indexed by $J\le j<2J$ with weights $2^{2j}/J$. Write $Tg(j,\cdot)=T_jg$. By (2), for any prescribed $\epsilon>0$ we may fix one absolute $J$ large enough that
$$
                 \|Tg\|_{L^4(\lambda)}^4
                  \le 4\epsilon \|g\|_\infty^2 E|g|^2              \tag{9}
$$
on every bounded scalar mark, after centering and rescaling.

For $t>0$ the portion of $g$ on $|g|\le t/4$ contributes at most $t/2$ pointwise to $Tg$. Split the rest into $2^k t<|g|\le2^{k+1}t$, $k\ge-2$. Each part is scalar. Apply (9), triangle and Markov to get
$$
 \lambda\{|Tg|>t\}\le C\epsilon
 \left(\sum_{k\ge-2} 2^k\Pr(|g|>2^kt)^{1/4}\right)^4
 \le C'\epsilon\sum_{k\ge-2} 2^{5k}\Pr(|g|>2^kt).
$$
The second step is Hölder with $\sum_{k\ge-2}2^{-k/3}<\infty$. Integrate against $6t^5\,dt$ and sum $\sum_{k\ge-2}2^{-k}$. Thus $\|Tg\|_{L^6(\lambda)}^6\le C''\epsilon E|g|^6$. Truncation extends this to sixth norm at fixed $J$. Take $\epsilon$ so $C''\epsilon<1/16$, let $p=2+1/(2J)$ and $\alpha=p/6$. For any centered scalar $g$ we can choose $j$ from that interval with
$$
 \|A_{2^j b}g\|_6\le (b/b')^\alpha\|g\|_6,\qquad b'=(1+2^j)b .
$$
Indeed $(1+2^j)^p\le8\cdot2^{2j}$. Choosing the scale separately for different inputs is allowed.

Start with $g_0=g$, $b_0=b$ and repeat the step, giving $g_{i+1}=A_{b_{i+1}-b_i}g_i$ centered and scalar on $B_{b_{i+1}}$, $2b_i\le b_{i+1}\le Q b_i$ for $Q=2^{2J}$, and $\|g_i\|_6\le(b/b_i)^\alpha\|g\|_6$. Take the last $N$ with $b_N\le R$. Telescope
$$
 \|A_Rg\|_6\le\|g_N\|_6+
                C\sum_{i<N} (b_{i+1}/R)\|g_i\|_6 .
$$
Indeed the symmetric difference of $B_R$ and any translate by a point of $B_{b_{i+1}-b_i}$ has relative volume at most $C b_{i+1}/R$. Use stationarity and triangle. Since $\alpha<1$ the sum is geometric up to the fixed factor $Q$, and $b_N>R/Q$. This proves (1a) for scalar marks.

For a general mark let $S$ be the signed permutation average on $B_b$. On $h=(I-S)g$, [MT200 (2)](match200.md) bounds the entire raw density by $C b^4\|h\|_2^2$. Hence $A_R(I-S)$ has second-norm operator bound $C(b/R)^2$ by Parseval, and supremum bound two. Interpolation gives sixth-norm bound $C(b/R)^{4/6}$, smaller than needed. The operators are taken on the gauge-invariant sigma algebra of the box, where complex extension changes constants at most absolutely. Together with the scalar estimate this proves (1a) on ergodic laws.

Ergodic decomposition preserves the Gibbs specification almost surely. Indeed approximate any invariant event by local events, translating these outside any prescribed finite window without changing the approximation error. Thus invariant conditioning preserves each conditional identity. Use countably many windows and a countable determining family of continuous local tests before disintegrating. Integrate the just-proved estimate after centering separately inside each component to obtain (1a). No observation needs access to the component label when using the translation average.

In particular, even before assuming anything on the overlap of phases, Cauchy between (4) averaged in time and (1a) gives on every stationary Wilson Gibbs law for $|g|\le1$
$$
 E|A_R g-\Pi g|^4
 \le C(b/R)^{1+p/2}\,E|g-\Pi g|^2 .                                \tag{9a}
$$
Here $E|g-\Pi g|^6\le16 E|g-\Pi g|^2$. Thus the initial density-of-scales conclusion behind (2) improves to a power estimate at every radius.

## 6. Phase discrimination and the unselected vacuum

Take any two jointly ergodic stationary laws $P_1,P_2$ at this coupling and one real gauge-invariant reading $g$ on $B_b$ of finite variance $v_i$ and mean $a_i$ under each, with $\delta=|a_1-a_2|>0$. Then
$$
 1-d_\beta(r)\le C(b/r)^p
       \left(1+\frac{\sqrt{v_1+v_2}}{\delta}\right)^p.              \tag{10}
$$
Indeed take $R=\lceil C_1 b(1+\sqrt{v_1+v_2}/\delta)\rceil$ with a large absolute $C_1$. By (4) and averaging in time, thresholding $A_R g$ at the midpoint of the means gives an indicator $I$ on $B_s$, $s=b+R$, with both error probabilities at most $1/4$. Equations (3)–(4) hold also for this general centered reading by the same MT200 input. For $r\ge 2s$ threshold $A_{r-s} I$ at $1/2$. An error in either law requires a deviation of at least $1/4$ there. Apply (1a) to bound the sum of the two errors by $C(s/r)^p$. That sum bounds $1-d_\beta(r)$ from above. For smaller $r$ enlarge the absolute constant. The translated copies need no independence.

If $d_\beta(b)>0$ there are two jointly ergodic stationary laws and a gauge-invariant indicator with difference of means at least $d_\beta(b)/2$. First choose a pair above this threshold. The finite-box densities are invariant by local vertex gauge changes, so take a likelihood threshold. The difference of the means is an average of differences on component pairs. Now (10) proves (1).

For (1b) let $x=\operatorname{Var}(\Pi g)/\operatorname{Var}(g)>0$, assuming nonzero finite total variance. Choose two components with $\delta>0$ and $\delta^2\ge x(v_1+v_2)$. Indeed the mean over independent component pairs of $\delta^2-x(v_1+v_2)$ equals $2x^2\operatorname{Var}(g)>0$ by total variance. Thus (10) proves (1b). This includes arbitrarily rare readings without a lower bound on the mass of a phase. For complex $g$ apply (1b) to its real and imaginary parts. For readings that are not gauge invariant average first over vertex gauges. Their conditional means in each component are unchanged and variance can only decrease.

Consequently at inverse spacing $m$ with stationary time, then the unselected spatial limit at each cutoff, a sufficient condition at some $r_m/m\to\infty$ is
$$
             (r_m/m)^p(1-d_{\beta_m}(r_m))\longrightarrow\infty .      \tag{11}
$$
On [SH229 §3](shell229.md)'s entire buffered completion, (1b) kills the static part on every fixed physical box. VG264 §2 bounds the remaining squared weight below $E$ by $C(bE/m)^2$ on a raw unit. Take the cutoff limit at fixed positive delays, then delay to infinity and $E$ to zero to exclude a new atom from collapsing positive levels. Totality of those generators makes the vacuum simple. Conversely a second invariant forces $1-d_{\beta_m}(r)\le C_f(m/r)^p$ simultaneously for all $r$ above one generator's support scale on a set in the common ultrafilter. Indeed by the same positive-energy bound and totality there is a centered generator with static projection bounded below there. No minimum phase probability is needed.

For the real two-box source of [VA316 (1)](vacuum316.md), a second invariant thus forces $\eta\le C_f(m/r)^{p/2}+C\sqrt{b_{\rm src}}$ where $b_{\rm src}$ is its boundary term. A sufficient discrepancy test now uses $b_{\rm src}=o(\eta^2)$ and $(r/m)^{p/2}\eta\to\infty$. In particular an overlap or a squared discrepancy of order $(m/r)^2$ could now suffice. For matching at fixed physical scale, (1) gives total variation going to zero between every pair of stationary laws under (11). Thus bounded common marked words with uniformly bounded products compare in all fixed reflected Grams. This conclusion does not transfer arbitrary singular words between laws, give convergence between successive cutoffs, or identify a total interacting family.

## 7. Stress tests and sources

For a direct gapped and gapless comparison take the nearest-neighbor real Gaussian field in four dimensions with covariance symbol
$$
      (M^2+4\textstyle\sum_i\sin^2(q_i/2))^{-1}.
$$
For $M>0$ or $M=0$ the zero-mean laws are ergodic by decay of covariances and Gaussian finite-dimensional approximation. For $M=0$ the singularity is integrable. The axial and swap positivity and dispersion are as in [MT200 §6](match200.md). Choosing axis zero as time, the one-field energy satisfies $2\cosh h=2+M^2+4\sum_{k\ne0}\sin^2(q_k/2)$. For Wick-ordered products the energies add under the momentum integrals, by the Gaussian pairing rule between the two products. Polynomials span densely by finite-dimensional Gaussian approximation. Thus the first case has an edge, while the second has energies down to zero. Both have a simple vacuum in the respective ergodic reconstruction. For the one-site linear field the variance of $A_R$ is $O(R^{-4})$ for $M>0$ fixed and comparable to $R^{-2}$ for $M=0$, by the same normalized Dirichlet kernels and the subcube $|q|_\infty\le 1/(4R)$ for the lower. The sixth moment is fifteen times the cube of the variance. Thus (1a) does not improve the general power two for **second** moments. For a bounded check take the sine of the one-site field. Its translation average has squared gradient in independent Gaussian coordinates at most the variance of the linear average since all covariances are nonnegative (expand the inverse as a nonnegative walk series). Gaussian Poincaré, directly by Hermite expansion, first on this centered average and then on its square, bounds its fourth moment by five times that variance squared, consistent with (2).

The zero-mass model also has Gibbs laws shifted by different constants since its action uses differences. In two such laws a fixed difference $\delta>0$ of the means gives decision errors at most $e^{-c\delta^2R^2}$ by the Gaussian exponential moment applied to the linear average. In their mixture, omitting $\Pi$ from (1a) fails even for the bounded sine when its means differ. Tensoring either comparison with a frozen rare binary label of mass $u\downarrow0$ illustrates a separate danger. Its centered indicator divided by $\sqrt{u(1-u)}$ has static norm one, although every uniformly bounded centered reading of the label tends to zero in second norm. A label visible locally in this way has zero overlap between its two pure laws.

The coefficient one in the cone of (5) is essential to this argument. For example the symmetric average of $1/(2x_i+\sum_{j\ne i}x_j)$ over the four $i$, $x_j=q_j^2$, has constant $s^2 d(s e_1)$ and Stieltjes restrictions in each axial variable. It is not radial. Each denominator with the factor two in the varying axis allows $E^2=x_k/2$ on a single nonzero spectator, violating the cone. Testing reciprocal concavity without its support restriction would miss this example. [Finite algebra controls](fourth322.py) also test the exponent and the averaging boundary term. They do not verify the compactness argument or provide estimates on a sampled Wilson lattice.

Compared Zhongpu Qiu, [*Universal rotational invariance of two-point functions in cubic lattice models*](https://borowiecki.dev/pdf/2611.35889), mirror of arXiv:2611.35889v1, §4.1 Lemmas 4.1–4.2, pp. 14–15, (4.1)–(4.3). Qiu transforms a transverse packet correlation, then concentrates the packet and retains the endpoint at infinity of the measure of poles. Compare also Leon Hostetler, [*Rotation invariance of planar two-point functions from reflection positivity*](https://hexagonmath.org/pdf/2612.06251v1), mirror of arXiv:2612.06251v1, §3.2 Proposition 3.9 on reflected packet moments and §4.3 Lemmas 4.7–4.8, pp. 36–37, on an increment symbol and positive partial fractions of its reciprocal. Here the angular bound fixes the contact ambiguity, the reciprocal is used only along axial lines and the support in (5) gives the extra inequality (6). The dimension, moving normalized marks and possible signed correlations differ. Neither paper's rotation theorem is assumed. We obtained the rigidity and fourth moment route before comparing those proofs. No number-theory input. Searches on GitHub main and open PRs for Wilson phase distinguishability, Gibbs multiple hypothesis testing, Wilson phase diameter, strong mixing Gibbs phase, Wilson free pole fourth moment, harmonic rigidity massless residue, Jost Schroer Wilson phase and Wilson axial Stieltjes returned no matching argument. No novelty inference.

**Decision.** Seek a lower on the full overlap in (11) at least of quadratic order in $m/r$, or the weaker discrepancy requirement now available after (11), with the same physical tuning and no phase deletion. The large-box overlap remains open. In particular the theorem does not bound [GA30.5](activation30.md), prove the compact ordinary seed, or give a strict edge on the positive spectrum. Interacting identification and the totality test [PL321 (3)](matching321.md) remain separate.
