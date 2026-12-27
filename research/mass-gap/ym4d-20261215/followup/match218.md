# MC218. A signed Wilson line bound from a single smeared curvature estimate

27 December 2026 UTC. Working argument for four-dimensional isotropic pure Wilson SU(2), probability Haar, action $\beta\sum_p(1-\operatorname{Re}U_p)$ on unit quaternions. Here $\operatorname{Re}$ is half trace. Use the stationary infinite-time cylinders of [AX216 §1](axis216.md), spatial period $s$ sent to infinity at each cutoff before refinement. Keep the physical transfer with both spatial half weights, temporal links integrated and the true Perron normalization. Only its finite-side transfer and sewing facts enter the estimates. No framework or empirical premise.

## 1. Result and scale

Let
$$
 h_0(x)=\frac{\beta}{24}\sum_{p\ni x}(1-\operatorname{Re}U_p),\qquad
 h=h_0-E h_0,\qquad Q=\sum_{i=0}^3(\tau_i+\tau_i^{-1}-2)^2.
$$
The sum uses the 24 incident faces. Also write $h_{B,0}$ for this sum restricted to the **twelve spatial faces** with exactly the same coefficient $\beta/24$, and $h_B=h_{B,0}-E h_{B,0}$ with its own mean. At finite side use that cylinder's mean. In any selected spatial limit use its own mean, also in its line test. Let $B_{s,r}(f)$ insert $f$ at the center of a slab of length $2r$, as in AX216 (3). For all sufficiently large $\beta$ and integers $r_0\le r\le\beta^{1/112}$,
$$
 \limsup_{s\to\infty}\|B_{s,r}(h)\|\le C r^{-4},\qquad
 \limsup_{s\to\infty}\|B_{s,r}(Qh)\|\le C r^{-8}.                   \tag{1}
$$
In particular both ends can be arbitrary unit row states, even ones supported on events of vanishing probability. Limits along selected sides also satisfy (1) with the limit subtraction. The powers in (1) come from two independent arguments of a curl kernel, including on the diagonal. Both bounds hold as well for $h_B,Qh_B$.

On **every** sequence $\beta_m\ge m^{128}$ the ordered separated products of $m^4h$ and $m^8Qh$, including mixed products, converge to the massless curl Wick squares of [SC217 §1](scattering217.md) and their $\sum_i\partial_i^4$ derivatives. Consequently, for each fixed $0<b\le1/2$, the normalized signed line of AX216 satisfies
$$
 \limsup_m D_m(b)\le
 \begin{cases}
 C b^{-4} & \text{for } h/\sqrt{E[h(0)h(2me_0)]},\\
 C b^{-8} & \text{for } Qh/\sqrt{E[(Qh)(0)(Qh)(2me_0)]}.
 \end{cases}                                                       \tag{2}
$$
This includes the unmodified and fixed-stencil marks on [HG217](hidden217.md)'s very fast trajectories. It leaves the varying high-degree marks there unrestricted. Both powers are necessary up to absolute factors. The generated separated completion in this window has a simple vacuum and energy infimum zero off it. The window does not reach $\beta\asymp\log m$. The large powers of $m$ are sufficient margins in the proof.

## 2. A single direction, uniformly over all endpoint states

Write $\lambda=\sqrt\beta$. In the cube with coordinates $[-r+1,r-1]^4$ choose paths from one common vertex to every face base. Use the monotone coordinate-order tree from a corner, with one run per axis. Write $G_x$ for its path product to $x$, and for positively oriented faces based at $x$ put
$$
 Y_p=\lambda G_x(U_p-1)G_x^{-1},\qquad F_p=\operatorname{Im}Y_p.
$$
These quantities can be evaluated after restoring gauge links. For $W=\overline{g(X_{-r})}k(X_r)$, $g,k$ gauge-invariant row functions of second norm at most one in the stationary law, we claim that for an absolute $\theta>0$,
$$
 \limsup_{s\to\infty}\ 
 \sup_{g,k,\,\sum c_p^2\le1}
 E_s\!\left[|W|\exp\!\left(\theta\left|\sum_p c_p Y_p\right|^2\right)\right]
 \le C .                                                         \tag{3}
$$
The coefficients are real, deterministic, and the faces, paths and supports are in this cube. In particular the marked exponential is gauge invariant. There is no division by $E_s|W|$, which is at most one by Cauchy and can be arbitrarily small. The functions $g,k$ can depend on all the parameters. Positive absolute values are allowed separately at the two ends since they are again gauge-invariant row functions with the same second norms. The bound is uniform over the same $\beta,r$ as in (1).

### From an operator to disjoint cells

Set $M=\exp(\theta|\sum c_pY_p|^2)$. At fixed $s,\beta,r$ the integral in (3) is bounded by $\|B_{s,r}(M)\|$ by conditioning on the complete end rows. The norm is the limit of the $p$th roots of periodic expectations of $p$ insertions spaced $2r$ apart in time, alternating $M$ and its time reflection, for even $p\to\infty$. Indeed the trace quotient is $\operatorname{Tr}(B^*B)^{p/2}/\operatorname{Tr}P_s^{2rp}$, with $P_s$ the normalized empty transfer. At fixed parameters both kernels are Hilbert–Schmidt, since the row space is compact, the weights and $M$ bounded and all link integrations finite. The ordinary transfer before ground-state conjugation has the spatial half weights on both sides of a product kinetic kernel proportional to $\exp(\beta\sum_e X_e\cdot X'_e)$ in temporal gauge. This is positive semidefinite by the exponential series. The commuting slice gauge projection implements the temporal integrations on physical states. The ordinary kernel is strictly positive, so after Perron normalization its top eigenvalue is one. The Schatten norm limit of the marked kernel and the unit top of the ordinary kernel give the asserted root. All reflections here act on the actual oriented links, including inversion on reversal. The original line is inside one spatial cell in each direction.

In a spatial direction of period $s$, if the pattern occupies a slab of width $w$ with kernel $D$ and $2w\le s$, use the empty transfer $T$ in that direction. Hilbert–Schmidt Cauchy gives
$$
 |\operatorname{Tr}D T^{s-w}|^2
 \le \operatorname{Tr}(D D^* T^{s-2w})\,\operatorname{Tr}T^s .
$$
Use $T^{(s-2w)/2}D$ and $T^{s/2}$. The right side uses the slab and its reflection sewn together. The transfer is positive semidefinite, so this works for odd sides too. Starting at $w=2r$, double up to $q$ cells, $q$ the largest power of two with $2rq\le s$. Do this in all three spatial directions. Cancellation of the empty partition at each step bounds the original root by the $(p q^3)$rd root of a **single** torus expectation on the disjoint cells. Their density is at least $c/r^4$ for $s\ge2r$. Each mark is pulled back under the relevant reflections. This use of positive tilts avoids taking absolute values of the eventual centered insertion.

### A uniform pressure comparison

Write $J=\log\beta$, take $A$ the least multiple of $2r$ at least $r^4J$, and let $p\to\infty$ through even values with $2rp$ a multiple of $A$. Partition the torus into vertex-disjoint free boxes of $A$ sites on each side aligned with the cell grid, plus the remaining spatial strips. Use half-open cell coordinates so every marked support lies strictly inside its cell. Write $N$ for the number of full boxes, $V=A^4$ and $V_*$ for the total remaining vertex count. Then $V_* /(s^3\,2rp)=O(A/s)$ at large $s$. No occupied cell crosses a box boundary. For $\theta=1/8$ each tilt uses at most $2\theta$ times the action on its cell, by Cauchy and $|Y_p|^2=2\beta(1-\operatorname{Re}U_p)$. Thus in the upper bound delete all plaquettes outside the full boxes, including any tilts in the strips.

In each full box set the coordinate-order spanning tree to identity. Haar invariance leaves independent probability Haar on the $D$ non-tree links before inserting the density. This change also works with links between boxes, by transforming each of their endpoints with the corresponding tree gauge. Write $d$ for the ordinary lattice exterior derivative, $z_e=\lambda\operatorname{Im}U_e$ in this tree gauge, $z_e=0$ on tree links. The common tangent integral is
$$
 Z_{\rm lin}=(2\pi^2\lambda^3)^{-D}
                 \int_{\mathbb R^{3D}}\exp(-\|dz\|_2^2/2)\,dz.
$$
Here $d$ is injective on tree-zero links, since a curl-free field on the box is a gradient and the tree connects it. A non-tree link is reconstructed by filling its fundamental cycle with at most $C A^2$ unit faces, by sorting coordinate runs. Consequently $\|z\|_\infty\le C A^2\|dz\|_2$. The same sorting gives $|1-U_e|\le C A^2\max_p|1-U_p|$ in tree gauge by the bi-invariant chord distance.

On the free-box action cutoff $S\le K V J$ with $K$ a fixed large constant, $\lambda|1-U_e|\le C_K A^4\sqrt J$. The links are on the positive real hemisphere. Relative to the displayed constant Jacobian, the Haar log error is $O_K(A^{12}J/\beta)$ by the factor $(1-|z_e|^2/\beta)^{-1/2}$. For every face the scaled chord differs from the imaginary quaternion $(dz)_p$ by at most $C_K A^8J/\lambda$ before transporting. Transport along the marked paths of length $O(A)$ enlarges the bound to $C_K A^9J/\lambda$. Indeed the quadratic remainder of the four-link product is bounded by a constant times the sum of squared link chords, and conjugating a chord costs its norm times at most twice the sum of path chords. A reflected face can have a different base corner. Transport to that corner adds at most two edges. Reversal conjugates the unit quaternion in the sense of taking its inverse, negating its imaginary part. The reflected linear form thus still has coefficient norm at most one, by the signed permutation of faces. Across the whole box the error in second norm is at most $C_K A^{11}J/\lambda$. The original scaled chords have second norm at most $C_K A^2\sqrt J$. The action and sum of tilt exponents thus have combined additive error
$$
                   O_K(A^{13}J^{3/2}/\lambda)=o(1).
$$
Indeed $A\le C\beta^{4/112}J$. The combined linear map of all cell directions is a contraction, by disjoint support. Each cell contributes at most three real output coordinates in the tangent integral.

Under the normalized tangent Gaussian, $dz$ is standard normal on its image. With $l$ marks in this box the exponential moment of the linearized tilts is at most $(1-2\theta)^{-3l/2}$ by diagonalizing the contraction square. The omitted region of the Wilson integral costs at most $e^{-(1-2\theta)K VJ}$, negligible against $Z_{\rm lin}\ge e^{-C VJ}$ by restricting all scalar $z$ coordinates to $[-1,1]$. The tilted integral is therefore at most $Z_{\rm lin}\exp(C+Cl)$.

For the ordinary lower bound keep the same tree gauges. In the tangent Gaussian write $\xi=dz$ in orthonormal image coordinates. The map to the non-tree boundary links $z_e$ with at least one vertex on the surface has rank at most $C A^3$. Restrict the projection of $\xi$ on the row span of this map to a ball of radius $c A^{-2}$, and its orthogonal complement to norm $\le C A^2$. This costs at most $C A^3\log(2A)$ in negative log probability by independence, a coordinate cube in the small ball and the second moment on the complement. The inverse bound above ensures $|z_e|\le1$ for every boundary link. Everywhere $|z_e|\le C A^4$. The same direct Taylor and Jacobian estimates apply on these coordinates by using the positive-hemisphere inverse. Put every link outside the full boxes, including cross links, within chord $1/\lambda$ of identity in the transformed gauge. Their number is $O(NA^3+V_*)$, their Haar price per link at most $C J$ in negative log. Every plaquette missing from the box actions now costs $O(1)$ since any of its links within a box is a boundary link. Hence the ordinary partition is bounded below by
$$
        Z_{\rm lin}^N\exp[-C(NA^3+V_*)J].
$$
The same tangent integral has canceled, including all tree factors. Dividing the log ratio by $p q^3$ gives at most
$$
              C+C r^4 J/A+C r^4 J A/s .
$$
First take the time root, then the spatial limsup. This proves (3) with the supremum as stated. In particular every fixed moment of $F(c)=\sum c_p F_p$ is bounded by a constant depending only on its order in the measure $|W|\,d\mathbb P_s$ for unit coefficients. Below, inequalities on these cylinders are meant for all sufficiently large $s$ at fixed $\beta,r$, increasing absolute constants to absorb the limsup.

## 3. Cancellation of contacts between arbitrary end states

Use $\mathcal P=dd^*\Delta^{-1}$ on the infinite lattice of two-forms, separately on each of three colors, where $\Delta=dd^*+d^*d$ is the positive component Laplacian. In Fourier space $d$ wedges with $(e^{ik_j}-1)_j$ and $d^*$ contracts with its adjoint. Thus $\mathcal P$ is an orthogonal projection, $d\mathcal P=0$ and $d^*\mathcal P=d^*$. Only compact coefficients or matrix entries of this comparison occur. For scalar components $F(v)=\langle v,F\rangle$ with face and color coefficients use the polynomials
$$
 H_k(v_1,\ldots,v_k)=E_s[W:F(v_1)\cdots F(v_k):_{\mathcal P}].
$$
The colon polynomial is the mixed coefficient of $\prod_i t_i$ in
$\exp(\sum_i t_i F(v_i)-\frac12\sum_{i,j} t_i t_j\langle v_i,\mathcal P v_j\rangle)$.
It is used with the actual Wilson variables. By (3), color splitting and Hölder,
$$
       |H_k(v_1,\ldots,v_k)|\le C_k\prod_i\|v_i\|_2 .             \tag{4}
$$
Fix all but the first coefficient, with their norms at most one. Regard the first variable as a two-form $u$ by testing the unit face and color vectors there. At all stencils supported in the cube with a fixed margin of four sites,
$$
                |du|+|d^*u|+|\Delta u|\le C_k r^4/\lambda .       \tag{5}
$$
Each bound is componentwise. It holds with coinciding supports and without any estimate on the derivatives of $g,k$ at the ends.

Here are details of the approximate field equations. All fixed moment norms in this paragraph use $|W|\,d\mathbb P_s$. By (3) each elementary chord costs $O(1/\lambda)$ in those norms. For the rooted link $V_e=G_xU_eG_y^{-1}$, sorting paths as in §2 gives $\|1-V_e\|_j\le C_j r^2/\lambda$. Thus with $a_e=\lambda\operatorname{Im}V_e$ we have
$$
                   F_p=(da)_p+O_{L^j}(r^4/\lambda).
$$
This follows by the same four-link expansion, valid with a quadratic error on the whole group. Hence $dF$ has that error. In the colon polynomial the terms pairing the first slot against $\mathcal P$ have vanishing exterior derivative. This proves the closedness estimate in (5).

For a single positive interior edge $e=xy$ and unit imaginary basis vector $b$, differentiate by left multiplication on $U_e$ with generator $G_x^{-1} b G_x$. Call the derivative $D_e$. It has Haar divergence zero. If the tree path to $x$ uses this edge it uses its inverse last, so the same variation is right multiplication with generator $G_y^{-1}bG_y$ independent of the link. Otherwise the left generator is independent of it. Put $\varepsilon$ for the edge test with value $b$ there. Restoring gauge links, Haar integration by parts on this edge gives
$$
 E_s[W L D_e S/\lambda]=E_s[W D_e L/\lambda]
$$
for smooth interior $L$, with $S$ the Wilson action on the incident faces. No boundary row or Perron factor is differentiated. Truncation justifies this also for the stated endpoint functions.

Moving the generator to the base of an incident face through its rooted links gives
$$
 D_e S/\lambda=\langle d\varepsilon,F\rangle+O_{L^j}(r^2/\lambda),\qquad
 D_e F_p/\lambda=(d\varepsilon)_p+O_{L^j}(r^2/\lambda).
$$
For the first formula the derivative of minus real part is the dot product of the transported generator and the imaginary part. A reversed incidence includes the inverse in the prefix and a minus sign. Replacing each bounded-length rooted prefix by identity costs $O_{L^{2j}}(r^2/\lambda)$ before multiplying by $F_p$. For the second formula differentiating the transport to a base also gives a commutator bounded after division by $\lambda$ by $C|F_p|/\lambda$, since that path uses the edge at most once. The derivative directly on the plaquette gives the signed unit generator up to the same prefix error and the elementary chord. Consequently differentiating any one of the other unit linear forms has error at most $C_j r^4/\lambda$ after division by $\lambda$, using its $\ell^1$ bound $Cr^2$.

Take $L=:F(v_2)\cdots F(v_k):_{\mathcal P}$. Its derivative has one term for each removed slot, with coefficient $\langle d\varepsilon,v_i\rangle$ after division by $\lambda$, up to the indicated error by Hölder. These terms exactly cancel the pair subtractions with slot one in $H_k(d\varepsilon,v_2,\ldots,v_k)$, because $\mathcal P d\varepsilon=d\varepsilon$. This proves the coclosedness estimate. Applying the bounded local differences to the two estimates proves (5).

### An interior averaging identity

Use the infinite lattice Green kernel $G=\Delta^{-1}$ and a smooth sampled cutoff $\chi_r$ equal to one near zero and vanishing beyond radius $r/8$, equal to one through radius $r/16$. Write
$$
        b_r=\chi_r G,\qquad a_r=\delta_0-\Delta b_r .
$$
For $0\le j\le 4$ and any $j$ unit forward or backward differences,
$$
 \|b_r\|_1\le C r^2,\qquad
 \|\nabla^j a_r\|_1\le C_j r^{-j},\qquad
 \|\nabla^j a_r\|_2\le C_j r^{-2-j}.                              \tag{6}
$$
Indeed differences of $G$ of order $i$ cost $C_i(1+|x|)^{-2-i}$. A smooth dyadic Fourier shell of radius $\rho\le1$ contributes $C_{i,N}\rho^{2+i}(1+\rho|x|)^{-N}$ by rescaling and integration by parts, with the smooth high-frequency remainder rapidly decreasing. The discrete product rule in $\Delta(\chi_r G)$ leaves, off the central delta, only an annulus with terms of size $O(r^{-4})$ and one extra inverse power for each difference. This uses the cancellation of first differences of the cutoff in the second difference. Counting sites proves (6).

For points $x$ in the central half cube, every component satisfies the exact identity
$$
 u(x)=\sum_y a_r(y-x)u(y)+\sum_y b_r(y-x)\Delta u(y).
$$
Here and below choose $r_0$ large enough to cover the fixed margins. Thus any one point slot of $H_k$ can be replaced by the corresponding translated $a_r$ at cost $C_k r^6/\lambda$ for the other unit slots. A fixed number of consecutive replacements costs the same order by (6).

### The two centered insertions

For a face direction and color write $p$ for its indexed basis vector and $a_{r,p}$ for the translated $a_r$ in that component. In the following sum the normalization is over faces, and each square is summed over the three colors. Define
$$
 c_*=\frac1{48}\sum_{p\ni0,\,\mathrm{color}}\langle p,\mathcal P p\rangle,\qquad
 \mathfrak h_r(x)=\frac1{48}\sum_{p\ni x,\,\mathrm{color}}
        \left(F(a_{r,p})^2-\langle a_{r,p},\mathcal P a_{r,p}\rangle\right).
$$
Use the **same** root, frame and paths for the whole stencil of centers near zero. Since $\beta(1-\operatorname{Re}U_p)=|Y_p|^2/2$, replacing $Y_p$ in this square by its imaginary part costs $O(\beta^{-1})$ in each fixed moment by (3) and $|\operatorname{Re}Y_p|=|Y_p|^2/(2\lambda)$. Applying the two slot replacements for $k=2$ now gives
$$
 \|B_{s,r}(h_0(x)-c_*-\mathfrak h_r(x))\|\le C r^6/\lambda,\qquad |x|_\infty\le 2.
                                                                    \tag{7}
$$
This is an operator bound by the arbitrary $W$ in (5). The same bound up to an absolute factor holds after taking $Q$ on the center variable. The auxiliary mark need not be reflection symmetric.

By (4) and (6), $\mathfrak h_r(0)$ costs at most $Cr^{-4}$ between the two ends. Each term of $Q$ is a fourth forward difference followed by a shift. Its product rule on the two coefficient slots of $H_2$ splits the four differences into $j,4-j$, costing at most $C r^{-2-j}r^{-2-(4-j)}=C r^{-8}$. Since $r^6/\lambda$ is smaller in this window, (7) proves (1) for $h_0-c_*$ and $Qh_0$. Taking both end states constant bounds $|E_s h_0-c_*|\le Cr^{-4}$ as well. This proves (1) for the stated centerings. For $h_B$ use the restricted sum in both $c_*$ and $\mathfrak h_r$ throughout. All estimates are per indexed face before summation, so (7), (1) and the argument below apply with that choice and the magnetic subtraction. The restriction is made relative to the original time axis.

## 4. A whole ordered word against arbitrary remote states

Fix a word length, compact scaled center positions and a positive lower bound on successive scaled time separations. Let $V_m$ be the product of $m^4h$ or $m^8Qh$ at these centers on the mesh of inverse spacing $m$. Allow also $m^4h_B$ and $m^8 Qh_B$ in any slots with the same rules. For the lattice comparator $\mathcal W_m$ take the expectation of the same product with $h$ replaced throughout by
$$
      h_{\rm G}(x)=\frac1{48}\sum_{p\ni x,\,\mathrm{color}}
                  :Z_p^2:_{\mathcal P},\qquad Z\sim N(0,\mathcal P).
$$
For $h_B$ restrict that sum to the twelve spatial faces, with the same coefficient $1/48$. Only finitely many coordinates of $Z$ are needed. Take $\beta=\beta_m\ge m^{128}$ and an integer $R$ with $R/m\to\infty$, $R\le\beta^{1/112}$, for example $\lfloor m^{1+1/16}\rfloor$. In the slab from $-R$ to $R$, for large $m$,
$$
 \limsup_{s\to\infty}
 \|B_{s,R}(V_m)-\mathcal W_m P_s^{2R}\|
       \le C\left[(m/R)^2+m^8 R^6/\sqrt\beta\right].              \tag{8}
$$
The constant can depend on the fixed word data. For a subtraction from a selected spatial limit take the corresponding sides throughout. Both errors tend to zero. There is no lower bound required on the overlap of the incoming states with the vacuum. Projecting both ends onto lattice energies at most $a/R$ and stripping off empty exterior pads costs at most $e^{2a}$ for fixed $a$.

**First replace the squares in small slabs.** Choose $r=\lfloor c m\rfloor$ with fixed $c>0$ sufficiently small for the slabs of radius $r$ around all marks to be disjoint, also allowing the fixed shifts. By (1), (7) and the corresponding estimate on $\mathfrak h_r$, replacing each $h_0-c_*$ by $\mathfrak h_r$ and each $Qh$ by $Q\mathfrak h_r$ costs at most $C m^8 r^6/\lambda$ in the full padded operator norm. Indeed all scaled individual padded norms are bounded independently of the cutoff, the intervening transfers contract, and we telescope. The extra mean subtraction on plain letters costs $C(m/R)^4$ by taking the scalar estimate at radius $R$. These statements use the same paths within the stencil, translated to the individual letter.

By the discrete product rule each resulting scaled letter is a bounded sum, with a bounded number of terms, of colon products of two linear forms with coefficient norms $O(1)$. The coefficients are translates of $m^{2+j}\nabla^j a_r$ with $0\le j\le4$, up to fixed constants. Their first norms are $O(m^2)$ by (6). All supports have radius $O(m)$, but the normalizations do not grow in second norm.

**Choose a common color frame.** For applying (4)–(5) at radius $R$, use one large coordinate-order tree. In the sum over colors in each small slab we may conjugate the whole local frame by the large path to its small root. This leaves each paired expression unchanged, since the two coefficient profiles coincide across the colors and $\mathcal P$ is the identity on color times a spatial matrix. The path so obtained to any face base differs from the large path by a loop that fills with $O(R^2)$ face swaps in the large cube. Indeed compare the two paths by sorting their coordinate runs and canceling opposite runs, all within the bounding box of their coordinates. Alternatively, in the large tree gauge replace each small path edge by its fundamental cycle. Sorting the added unit step through the later coordinate runs uses only $O(R)$ swaps per edge. Thus the error in the resulting conjugation of $F_p$ is $O_{L^j}(R^2/\lambda)$ for fixed $j$ under the single large-slab measure $|W|\,d\mathbb P_s$, by (3) and Hölder. The first norm of a small coefficient profile costs at most $C m^2$. All large-frame linear forms are bounded in every fixed moment by (3). Consequently the whole replacement inside the expectation with $W$ costs at most $C m^2 R^2/\lambda$ by another telescoping and Hölder. The $\mathcal P$ subtractions remain unchanged.

**Now compare all orders at once in the scale parameter.** For fixed $k\ge1$ the large-frame $H_k$ on these profiles satisfies
$$
              |H_k(v_1,\ldots,v_k)|
             \le C_k\left[(m/R)^2+m^2 R^6/\lambda\right].          \tag{9}
$$
Apply the averaging identity at scale $R$ to the first slot only. The remaining slots cost their bounded second norms in (4)–(5). The averaged coefficient costs at most $C m^2 R^{-2}$ in second norm by (6) and convolution. The error is bounded by the first norm $C m^2$ times the pointwise replacement cost $C_k R^6/\lambda$. This avoids paying a power of $m$ for every additional slot.

Expand the product of local colon pairs as the sum over partial cross pairings with covariance $\mathcal P$, leaving the other variables in one colon polynomial. This is the generating function identity obtained by multiplying the local exponentials. Terms with a nonempty remainder satisfy (9), since each pairing is bounded by the two coefficient norms. The fully paired terms are $E_s W$ times the corresponding Gaussian expectations. They equal $E_s W\,\mathcal W_m$ **exactly**. In fact there are no contractions internal to one letter. Between two different letters $\mathcal P$ is componentwise harmonic in either variable on every averaging neighborhood, since $\Delta\mathcal P=dd^*$ is local and the small slabs have the fixed gap margin. The identity (6) therefore removes each average exactly in every cross contraction, expanding the shifts of $Q$ first. This proves (8) by duality.

Equation (8) also controls limiting phase means of all these products. In a selected infinite law take a translation-invariant event of positive probability in the gauge-invariant sigma algebra. Approximate its indicator in second norm by bounded continuous gauge-invariant local functions, and translate the same approximation separately far to the past and to the future. Its error is unchanged. At each fixed cutoff apply (8) first to such exterior tests by passing from stationary cylinders and conditioning on the two boundary rows, which contracts their second norms. Taking the approximation limit gives the bound in (8) for the moment on the event, after division by its probability. The two exterior norms multiply to that same probability. The word is bounded at fixed cutoff, which suffices for this approximation. Testing all events gives the estimate for conditional expectations almost surely for each real word. Countable intersections cover the finite mesh words. Thus rare invariant components cannot change these ordered limits.

## 5. Physical powers and controls

For clarity the Gaussian calculation uses the projection $\mathcal P$ itself. In spatial Fourier coordinates $k=p/m$ the time integral at positive lattice separation $t$ has scalar factor $e^{-t\omega}/(2\sinh\omega)$ with $\cosh\omega=1+2\sum_j\sin^2(k_j/2)$. Evaluate the finite-difference numerator $dd^*$ at $k_0=i\omega$ after the finitely many shifts, as in SC217 (3). For each fixed lower physical gap the covariance scaled by $m^4$ is bounded in the rescaled momentum integral by $C|p|e^{-c|p|}\,d^3p$. This uses $\omega\asymp |k|$ on the spatial zone and the numerator bound $C|k|^2$ at the pole. Each center difference scaled by $m$ costs at most a constant times the sum of incident $|p|$'s, up to a bounded exponential of their lattice frequencies. Thus dominated convergence applies termwise in every fixed Wick pairing. Four incident faces per orientation give the limiting coefficient $4/48=1/12$ in front of the six-orientation, three-color Wick square. A magnetic slot keeps just its three spatial orientations with the same coefficient. For $m^8 Qh$ the additional operator is $\sum_i\partial_i^4$.

For two points of the full incident scalar on the time axis, with $p=r u$, $q=l v$, $|u|=|v|=1$, summing the entrywise products of the continuum curl matrices in SC217 (3) gives $2(1-u\cdot v)^2$. The axial returns have strictly positive coefficients times
$$
 \int_{\mathbb R^3\times\mathbb R^3}
   e^{-T(r+l)}rl(1-u\cdot v)^2
   \left[(r+l)^4+\sum_{j=1}^3(p_j+q_j)^4\right]^{2a}d^3p\,d^3q ,
 \qquad a=0,1 .
$$
Here $a=0$ is the plain square and $a=1$ its derivative. The integral is a positive constant times $T^{-8-8a}$. In particular (8) gives the respective squared normalizations at time $2m$ asymptotic to positive constants times $m^{-8}$ and $m^{-16}$. Thus (1) and the exact line identity AX216 (3) give (2). Testing the padded mark on the vacuum gives the square root of the return ratio at $2\lfloor bm\rfloor$ to that at $2m$, tending to $b^{-4-4a}$. This matches both powers of (2).

Positive reflected Grams and time contractions pass from the cylinders on the ordered word span. Continuity of the limiting kernels gives strong continuity there and then on the completion. Positive time translations hence give $e^{-tH}$, $H\ge0$. In a pairing of two fixed words separated by a time tending to infinity all Wick diagrams with a crossing decay, by the same integrable Fourier bound. The others give the product of the vacuum means. Thus $e^{-tH}$ tends weakly on the dense span to the constant projection. The spectral theorem identifies this projection with $\mathbf1_{\{0\}}(H)$. The polynomial normalized returns exclude a positive edge in this simple-vacuum space. Even the actual finite-side second normalized eigenvalue obeys
$$
          \lim_{m\to\infty}\limsup_{s\to\infty}
                         (-m\log\lambda_2(s,m))=0.
$$
Indeed the fixed stencil has zero mean on every side. Insert $Tm$ extra steps between the reflected marks at $\pm m$ for each fixed integer $T>0$. Their return ratio is at most $\lambda_2^{Tm}$ and tends in the indicated order to $(1+T/2)^{-16}$ by (8), uniformly in the sense of limiting upper and lower envelopes. Let $T$ grow only after the two limits.

The estimates distinguish the fixed stencil from the varying high-degree example in HG217. They do not estimate the physical lower edge at logarithmic running. A massive Gaussian scalar Wick square provides a gapped comparison to the polynomial-return conclusion. For dispersion $\sqrt{|p|^2+\mu^2}$ with $\mu>0$ and covariance $e^{-T\sqrt{|p|^2+\mu^2}}/(2\sqrt{|p|^2+\mu^2})$ in spatial Fourier space, two independent lines in its square have energies summing to at least $2\mu$, with positive mass arbitrarily close above. The stencil retains this boundary because its temporal fourth power is nonzero there. Every nonconstant Wick component of a product of squares has even order at least two, so the generated centered edge is $2\mu$. Conversely tensoring a visible field with any independent slow or static bit preserves every visible padded norm and the bound (8) whenever it held, by multiplication by a contraction. A strictly slower bit lowers a positive visible edge, and a static bit enlarges the vacuum. These are controls outside the asserted Wilson model.

## 6. A bound on transfers at logarithmic running

This part uses only (1) for the plain mark. Now let $\beta$ be sufficiently large, $r=\lfloor\beta^{1/112}\rfloor$, $d\ge2r$ an integer. On the finite spatial torus let $\Pi_p,\Pi_{p'}$ project onto any two sets of momenta within coordinatewise circular distance $K/d$ of $p,p'$ respectively, with $K\ge0$. Put $\delta=\max_j\operatorname{dist}_{\mathbb T}(p_j,p'_j)$. Then
$$
 \limsup_{s\to\infty}
 \|\Pi_{p'} B_{s,d}(Qh)\Pi_p\|
 \le C\beta^{-1/28}\left(\delta+(1+K)/d\right)^4.                  \tag{10}
$$
The estimates are uniform in the centers, with the corresponding right side before the limsup if they vary. Large individual momenta are allowed. Only their difference enters. In particular this applies at fixed physical pads and $\beta\asymp\log m$.

Write $A=B_{s,r}(h)$, $n=d-r$. The translated time insertion is $P_s^{n+j} A P_s^{n-j}$ for $|j|\le2$ up to reversing $j$. The fourth difference with shift $-2$ puts $P_s^{n-2}$ outside on both sides and the fourth power of left minus right multiplication by $P_s$ on $A$. Replace both multipliers by $P_s-I$ in the difference. Since $\sup_{0\le z\le1}z^{n-2}(1-z)^a\le C_a d^{-a}$ for $0\le a\le4$, its norm costs $Cd^{-4}\|A\|$. For spatial axis $j$ the same centered fourth difference acts by the fourth power of left minus right multiplication by the unitary translation $U_j$ and two exterior inverse squares. Subtract $e^{ip_j}$ from both multipliers. On the respective bands the two differences have norms at most $\delta+K/d$ and $K/d$, and translations commute with the empty heat. Expanding the fourth power proves (10).

On any selected spatial limit with the same-law axial transfer and [MA53 (2)](match53.md) cone the **unprojected** padded operator of this scalar satisfies
$$
                       \|A_d(Qh)\|\le C\beta^{-1/28}d^{-4}.        \tag{11}
$$
Indeed (1) passes to that law by the cylinder argument of AX216 §1. Now subtract one from the two spatial multipliers. With $P=e^{-E}$ in lattice units, $\|(U_j-I)^aP^n\|\le C_a d^{-a}$ follows by the sine cone for $E\le1$ and trivial bounds above. Null transfer vectors are killed by the positive padding. This proves (11) in the selected representation. Applying a cone at finite periodic side without proof would give an unjustified bound for the full line.

These estimates still require division by the actual $\sqrt{E[(Qh)(0)(Qh)(2me_0)]}$ for the normalized mark. For comparison, (2) uses a divisor of order $m^{-8}$ in a different regime, where fixed physical pads are shorter than $\beta^{1/112}$. No such power is assumed at logarithmic running.

## 7. Sources, comparison and next test

The pressure argument uses ideas in [Sourav Chatterjee, *The leading term of the Yang–Mills free energy*](https://arxiv.org/pdf/1602.01222), §4 pp. 10–11 and §14 pp. 32–33, especially (14.2)–(14.4). In that $U(N)$ free-box argument a boundary subset controls the volume cost of keeping a Maxwell field small. Here we restrict only the Gaussian row span mapping to the boundary in independently tree-fixed boxes. Its cost is charged to the actual number of marked cells. For comparison the [December 2026 manuscript submitted by Toru Tanaka](https://hexagonmath.org/pdf/2612.05597v1), pp. 11–12, the four-link linearization and Proposition 4.3 with Theorem 4.4, uses an $L^2$ coupling to a product Gaussian to obtain a lower bound on a periodic real-trace covariance. That argument requires normalized joint marginals. Here (3) is proved for unnormalized endpoint weights and the Wick pairing subtractions occur inside Haar integration by parts. No result or formalization from either source is assumed.

Compared [RA37](angle37.md), [RC44](rotationcheck44.md), [SL44](criticslow44.md), [TP158i](tile158i.md), [GA30](activation30.md), [LN215](line215.md), AX216 and [QS217](stencil217.md). In particular the weighted integration by parts of RC44 §2 is used with an additional polynomial and many smeared slots. The rank bound in §2 comes from disjoint supports within one torus. Main code and open PR searches on Wilson harmonic curvature between incoming states, slab pressure endpoints and plaquette lines with Gaussian determinants yielded no matching proof. The open results included the unrelated broad recovery #10172. This search gives no priority claim. [Exact finite controls](match218.py) exercise the disjoint-direction cost, curl projection, contact terms and fourth differences. Run `python3 -I match218.py`. Same-family working proof, independent and formal verification open.

**Decision.** The two separate steps to test beyond this window are (3) on a growing spatial and temporal region, and a cancellation of the error terms of the actual Wilson equations in (5). Even a uniform (3) at physical radii would leave the displayed $r^6/\lambda$ error useless there. A nonzero interacting limit would also have to depart from the massless Wick comparison (8). No identification with a total interacting theory or claim for other gauge groups follows.

