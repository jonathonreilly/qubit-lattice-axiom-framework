# Row 2275 · Spatially uniform Wilson slab stiffness

Source revision `96d3975f6173678a5dce1020bed2958764c6e1d2`. Write $V=n^3$. Both slabs have the same $\beta$ and spatial torus. The initial test uses $d=2$, $D=128$, $n\ge128$. All proofs below are author proofs.

All sibling-note citations resolve under the repository-relative directory `.claude/science/physics-loops/ym4d-hard-route-20261030/library/` at this revision.

**PROVED in this note.** For each fixed $h$ and every $\epsilon>0$ there is a threshold independent of $n$ such that $H_h(n;\beta)\le\beta+F_h(n)+\epsilon$ for every $n\ge\max(h,2)$. For the **two-sided** comparison there are $c_{d,D}>0$ and $\beta_{d,D}<\infty$ such that
$$
\big|(H_d-H_D)-(F_d-F_D)\big|\le 1/50,\qquad
D\le n,\quad n^3\le c_{d,D}\beta,\quad \beta\ge\beta_{d,D}.
$$
The all-volume two-sided inequality is open in this probe. For $SU(2)$ the signed contribution from a cut with a large plaquette is controlled up to $n=\exp(\alpha\beta)$ for sufficiently small $\alpha>0$. The smooth-cut correlation is still unpaid there. For the commuting $U(1)$ model the **full** two-sided comparison has vanishing error up to $n=\exp(c\beta/h^2)$ at each fixed height.

## 1. Physical curvature and its Gaussian comparison

**PROVED.** Take $S=\sum_p(1-\operatorname{Re}U_p)$, with $\operatorname{Re}=\operatorname{tr}/2$ and unit imaginary quaternion $X$. Put the moving wall at $t=h$. Replace the temporal links on each line by their successive products based at that wall, and translate the two endpoints of each interior spatial link by the corresponding frames. Each substitution uses left or right invariance of Haar probability. All redundant frames integrate to one. The framed links at $0$ are $w_xw_{x+i}^{-1}$ and the common right multiplier of the $w$'s integrates to one. Write the interior links as $b_i(x,t)\exp(\delta_{i1}t\theta X/h)$, another Haar translation. Let $S_\theta$ denote this action. Differentiation under the compact integral gives, at zero source,
$$
J=-\beta S'_0,\qquad K=\beta S''_0,\qquad
H_h=\frac hV\{\mathbb E K-\operatorname{Var}J\}.                 \tag{1}
$$
A simultaneous colour rotation reversing $X$ makes $\mathbb E J=0$. If $J=\sum_x j_x$ in the unrooted, translation-invariant variables, $\operatorname{Var}J/V=\sum_y\operatorname{Cov}(j_0,j_y)$. All comparisons of this observable below start with the square of this **one signed sum**. We use $Z_h(\theta;\beta)=\int e^{-\beta S_\theta}$ throughout, including in ratios at different couplings.

At $b=w=1$ the magnetic holonomies are one and each of the $hV$ electric plaquettes in direction 1 has action $1-\cos(\theta/h)$. Interior electric forces cancel in successive pairs. The endpoint force is proportional to $\sum_x(\phi_x-\phi_{x+1})=0$. Thus the same point is stationary for every small $\theta$, including after rooting $w_o=1$. In these source-independent coordinates write $A_\theta$ for the normal Hessian, $A=A_0$, $B=A'_0$, $C=A''_0$, $G=A^{-1}$. The zero-source Hessian is positive on the rooted space by the electric-column argument in §3. In variables $z=\sqrt{\beta}\,A^{1/2}x$, the quadratic parts of $J$ and $K-K(0)$ are $-z^T\widehat Bz/2$ and $z^T\widehat Cz/2$, where $\widehat L=A^{-1/2}LA^{-1/2}$. For a standard normal $z$, its second moment gives $\mathbb E(z^T\widehat Cz)=\operatorname{Tr}\widehat C$. Pairing the four factors in two centred quadratic forms gives $\operatorname{Var}(z^T\widehat Bz)=2\operatorname{Tr}\widehat B^2$. In particular
$$
\frac hV K(0)=\beta,\qquad F_h(n)=\frac h{2V}\operatorname{Tr}(GC-GBGB). \tag{2}
$$
The Gaussian change of section from rooted to mean-zero wall tangent is invertible on the quotient with source-independent Jacobian. Both Hessians come from functions on that quotient. Their generalized traces agree. Equations (1) and (2) fix the contact, the sign of the susceptibility and the common classical term before any use of earlier bounds. The comparable physical quantity is the difference of the two **actual** curvatures.

## 2. The gapless part of the signed sum

**PROVED.** Put $T_i f(x)=f(x+e_i)$, $u(p)=\sum_i|e^{ip_i}-1|^2$ and $D_X=\operatorname{ad}X$. In the Gaussian variables decompose the interior link displacement as $Y_i(t)=v_i(t)+(1-t/h)(1-T_i)\phi$. The $v_i$ vanish at the two ends. Summation by parts in time and vanishing of the spatial curl of a gradient make $v$ and $\phi$ independent. At unit temperature the wall propagator is $h/u(p)$ for $p\ne0$. The sine-mode precision on $v$ is $(\lambda_j+u)I-aa^*$, $a_i=e^{ip_i}-1$, $\lambda_j=4\sin^2(\pi j/(2h))$. Its inverse is bounded by $\lambda_j^{-1}I$. At $p=0$ all interior modes stay.

In $x^T Bx$ the term containing two wall fields is exactly $h^{-1}(D_X\phi,T_1\phi)$. In the magnetic derivative one factor is the flat curl and kills the interpolated gradient. In the interior electric bracket the two evaluations of the pure wall component are parallel, so their bracket vanishes. The surviving term comes from the quadratic bracket in $\log(\exp\phi_x\exp(-\phi_{x+1}))$, paired with the endpoint electric force. Equivalently, multiplying the two quaternion exponentials gives the term $-\phi_x\times\phi_{x+1}$ in their imaginary product. This checks the endpoint source independently of a bulk momentum shift. The complete quadratic form and endpoint orientation are recorded in [.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md, lines 21–42](cmte-slabkernel-astra62.md#L21).

The two charged colours diagonalize $D_X$ with eigenvalues $\pm2i$. Symmetrizing $T_1$ against this skew matrix selects $i\sin p_1$, so the squared whitened pure-wall insertion has trace $8\sin^2 p_1/u(p)^2$. Its contribution to $h\operatorname{Var}_G J^{(2)}/V$ is
$$
4h\,I_n,\qquad I_n=\frac1V\sum_{p\ne0}\frac{\sin^2 p_1}{u(p)^2}.     \tag{3}
$$
The part with two $v$'s and that with one $v$ have zero covariance with the centred pure-wall quadratic by Gaussian independence and parity. The pure-wall piece of the **Gaussian stiffness decrement** is consequently $+4(D-d)I_n$. Other terms in the full determinant must still be added.

For $q\le1$, the sum in $I_n$ restricted to $0<|p|\le q$ is at most $Cq$, uniformly in $n$. Indeed $\sin^2p_1\le u(p)$ and folded momentum shells of index $k=\max_i|\widetilde k_i|$ contain $O(k^2)$ points with $u\ge c k^2/n^2$. Each shell costs $O(1/n)$ and there are at most $Cnq$. The same shell count gives $V^{-1}\sum_{p\ne0}u^{-1}\le C$. Thus no singular power of the side survives this signed wall-current calculation. For fixed $h$ every remaining whitened insertion is bounded by $C_h$ at each momentum because $v$ has the temporal gap and every other occurrence of $\phi$ has a spatial difference cancelling $u^{-1/2}$. There are $O(h)$ rows per momentum and finitely many time layers in each insertion. In particular
$$
\|\widehat B\|_{\rm HS}^2\le C_h V.                                  \tag{4}
$$
This is a bound on the variance of the **full** score jet, with all interference between the interior insertions retained. Applying an inverse-Laplacian operator norm to the two wall propagators would lose this estimate.

## 3. Two-sided comparison on a larger spatial window

**PROVED (fixed-height estimate).** There are $c_h,C_h>0$ such that, for $\beta$ sufficiently large,
$$
e_h(n,\beta):=|H_h(n;\beta)-\beta-F_h(n)|
 \le C_h\sqrt{\frac{V+\log(2+\beta)}{\beta}},
\qquad V+\log(2+\beta)\le c_h\beta,\quad n\ge\max(2,h).          \tag{5}
$$
The measure need not have density close to the Gaussian density on the full chart. What has to be close is the **Hessian in the Gaussian metric** on the part carrying the mass. This suffices to compare a centred quadratic variance to its Wick value with a dimension-independent relative error.

### The chart and the excluded configurations

Use principal logarithms $x=(a,\phi)$ of $b,w$ with $\phi_o=0$. Write $E(x)=|A^{1/2}x|$ and use Euclidean $\ell^2$ norms with counting measure. At zero source the electric energy in each column is half the sum of the squared chords between successive entries, one endpoint being 1. Cauchy–Schwarz up each column, then summation over columns, gives
$$
 \sum_{i,t,x}|b_i(x,t)-1|^2\le 2h^2S,\qquad
 \sum_{x,i}|w_x-w_{x+i}|^2\le 2h S.                               \tag{6}
$$
Here the first sum uses the free interior links. Applying Fourier Cauchy–Schwarz to $f_x-f_o$ yields
$$
 |f_x-f_o|^2\le
 \left[\frac1V\sum_{p\ne0}\frac{|e^{ip(x-o)}-1|^2}{u(p)}\right]
 \sum_{y,i}|f_y-f_{y+i}|^2.
$$
The bracket is bounded absolutely by the shell estimate after (3). This works for the four real quaternion coordinates before taking logarithms. Thus whenever $S$ is smaller than a constant depending only on $h$, every group variable belongs to a fixed regular chart at 1. On that chart the logarithm is Lipschitz. The quadratic action is a sum of squares of differences in time, spatial curls and the electric endpoint differences. Bounded incidence gives
$$
 E(x)^2\le C\big(\|a\|_2^2+\|\nabla\phi\|_2^2\big).
$$
Linearizing (6) gives the reverse bound with a factor $C h^2$, and $\|\phi\|_\infty\le C\sqrt h\,E(x)$. In particular $E$ is a norm and every scalar coordinate functional has $E$-dual norm at most $C_h$. For $0<r<r_h$ the complement of the event $\mathcal B_r$ that the logs exist in this chart and $E(x)\le r$ implies $S\ge c'_h r^2$. This implication also covers data outside the chart.

There is a useful entropy bound on the positive, unmodified Wilson measure:
$$
 \frac{Z_h(0;\beta/2)}{Z_h(0;\beta)}\le \exp(C_h V),\qquad
 \mathbb P_\beta(\mathcal B_r^c)\le\exp(C_h V-c''_h\beta r^2).       \tag{7}
$$
To prove the first bound use (6), keeping every free $b$ and only a spanning tree of the $w$ bonds. The tree increments and rooted $w$ coordinates have the same product Haar reference. A group integral of $\exp[-c_h\beta|g-1|^2]$ is bounded by $C_h\beta^{-3/2}$ by radial integration on the unit three-sphere. If there are $m=3(h-1)V+V-1$ group variables, this bounds the numerator by $(C_h\beta^{-3/2})^m$. For the denominator restrict all $m$ corresponding original rooted variables to a ball of radius $\beta^{-1/2}$. Their Haar mass is at least $(c\beta^{-3/2})^m$ and each plaquette costs at most $C/\beta$ by the triangle inequality for products. The powers of $\beta$ cancel in the ratio. Markov's inequality applied to $\exp(\beta S/2)$ proves the second bound. The $C_h$ in the exponent of (7) can be taken $O(h\log(2h))$, since the coefficient retained in the tree estimate is at least $c/h^2$.

### A uniformly convex extension on tangent space

On $E(x)\le 2r_h$, for $r_h$ sufficiently small, $S-Q$ with $Q=E^2/2$ satisfies
$$
 |S-Q|\le C_h E^3,\qquad
 \|D(S-Q)\|_{E,*}\le C_h E^2,\qquad
 \|D^2(S-Q)\|_{E\to E^*}\le C_h E.                              \tag{8}
$$
Here the constants are independent of the side. To verify the derivative bound, express $S$ as half the squared $\ell^2$ norm of the plaquette defects. For interior electric or magnetic words, in each differentiated product put one varying link in $\ell^2$ and the remaining factors in $\ell^\infty$. Each input link has bounded incidence. For an endpoint use
$$
 e^{\phi_x}e^{-\phi_y}-1=(e^{\phi_x}-e^{\phi_y})e^{-\phi_y}
     =L(\phi_x,\phi_y)(\phi_x-\phi_y).
$$
The last matrix, obtained by integrating the differential of the exponential on the line segment, includes right multiplication by $e^{-\phi_y}$. It has uniformly bounded derivatives up to third order on this chart. Each differentiated endpoint-difference term contains either $\nabla\phi$ or a gradient of a test variation, which is controlled in $\ell^2$. Apply the preceding $E$-to-$\ell^\infty$ bound for the other wall factors. Endpoint terms involving an interior link also allow that link variation in $\ell^2$. This bounds the first three derivatives of the defect map into $\ell^2$ by $C_h$ times the product of the input $E$ norms, and its value by $C_h E$. Differentiating its squared norm bounds $D^3 S$ in the $E$ metric. Taylor's formula yields (8).

Let $L(x)=-\sum_j\log[(\sin|x_j|/|x_j|)^2]$. Its constant and gradient vanish at zero. Its Hessian in the $E$ metric is bounded by $C_h V$, since each coordinate has bounded $E$-dual norm and there are $3m=O(hV)$ real coordinates. With $z=\sqrt\beta A^{1/2}x$ let $\chi(E/r)$ be a smooth radial cutoff, equal to one up to $r$ and zero from $2r$ on, and set
$$
 U(z)=|z|^2/2+\chi(E/r)\{\beta(S(x)-Q(x))+L(x)\}.
$$
Define the correction to be zero outside its support. Estimate (8), the corresponding quadratic and linear bounds on $L,DL$, and the cutoff derivative bounds $C/r,C/r^2$ give
$$
 \|\nabla^2 U-I\|_{\rm op}\le \delta=C_h(r+V/\beta).               \tag{9}
$$
Choose $r=L_h\sqrt{(V+\log(2+\beta))/\beta}$ with $L_h$ a sufficiently large fixed constant. Then choose $c_h$ in (5) small enough that $2r$ lies in the chart and $\delta\le1/2$. The probability measure $\nu(dz)\propto e^{-U(z)}dz$ agrees with the Wilson law **conditionally on** $\mathcal B_r$. The constant linear Jacobian and the value of the Haar density at zero cancel in this statement.

For $\nu$ the probability of $|z|>\sqrt\beta r$ is at most $\exp(C hV-c\beta r^2)$. Indeed $U(0)=0$, $\nabla U(0)=0$ and (9) traps the density between two centred Gaussian weights. Keep half the smaller quadratic exponent on the tail and integrate the remaining Gaussian, paying $\exp(C hV)$ in normalization. By (7) the same choice of $L_h$ makes both exterior probabilities smaller than any **prescribed fixed** inverse power of $\beta$. All physical score factors on the excluded configurations remain bounded by $C h\beta V$ each. Thus this estimate controls their weighted cost in (1), including for the squared score. The replacement would be unjustified on an unrestricted volume.

### Comparing the signed quadratic variance

**PROVED (dimension-independent comparison).** For the extension above,
$$
 \|\operatorname{Cov}_\nu z-I\|_{\rm op}\le C\delta,\qquad
 \left|\operatorname{Var}_\nu(z^TMz)-2\operatorname{Tr}M^2\right|
       \le C\delta\,\operatorname{Tr}M^2                              \tag{10}
$$
for every real symmetric $M$. The constants in (10) are absolute. Global colour conjugation gives $\mathbb E_\nu z=0$ since each original tangent slot is in the three-dimensional adjoint representation and $A$ intertwines that action.

Here are details of the variance inequality used in the proof. A smooth potential with $\nabla^2U\ge cI$ satisfies $\operatorname{Var}_\nu f\le c^{-1}\mathbb E_\nu|\nabla f|^2$. In this application the potential is quadratic off a compact set and has bounded Hessian. For the diffusion with generator $\Delta-\nabla U\cdot\nabla$, synchronous coupling of two initial points contracts their distance by $e^{-ct}$ by differentiation of its square. Differentiating the flow gives $|\nabla P_tf|^2\le e^{-2ct}P_t|\nabla f|^2$. Integration by parts makes $\nu$ stationary and gives $-\partial_t\mathbb E_\nu(P_tf)^2=2\mathbb E_\nu|\nabla P_tf|^2$. For bounded Lipschitz $f$ the variance of $P_tf$ tends to zero by contraction between two independent starting points and finite second moments. Integration in $t$ and smooth truncation prove the inequality, also for the polynomial-growth functions used below. The argument also applies to $U-ta\cdot z$. Thus the log moment generating function of $a\cdot z$ has second derivative at most $c^{-1}|a|^2$ at every tilt. Every scalar coordinate of $x$ has $L^k(\nu)$ norm at most $C_{h,k}/\sqrt\beta$ for each fixed $k$, by its bounded $E$-dual norm. The variance estimate is the uniformly convex case of [Brascamp and Lieb, §4](https://doi.org/10.1016/0022-1236(76)90004-5).

Put $e(z)=\nabla U-z$. Its mean is zero by integration by parts and $\mathbb E z=0$, and $\|\nabla e\|\le\delta$. The variance inequality gives $\operatorname{Cov}z\preceq c^{-1}I$, $\operatorname{Cov}e\preceq c^{-1}\delta^2I$. Now $\mathbb E[z(\nabla U)^T]=I$, so the cross covariance of $z,e$ proves the first estimate in (10). For $q=z^TMz$, $a=(Mz)\cdot e$, integration by parts with the vector field $Mz$ gives
$$
 \operatorname{Var}q+\operatorname{Cov}(a,q)=2\mathbb E|Mz|^2.
$$
The right side is $2\operatorname{Tr}M^2+O(\delta\operatorname{Tr}M^2)$. Furthermore $\nabla q=2Mz$ and $\nabla a=Me+(\nabla e)^TMz$. By the variance inequality and the preceding covariance bounds, $\operatorname{Var}q\le C\operatorname{Tr}M^2$ and $\operatorname{Var}a\le C\delta^2\operatorname{Tr}M^2$. Cauchy–Schwarz now gives (10). The Hilbert–Schmidt norm of the source insertion is enough even if its largest eigenvalue increases with $n$.

### Returning to the Wilson derivatives

There are $O(hV)$ source plaquettes, each involving a bounded number of variables with uniformly bounded third derivatives on the chart (all lift speeds have modulus at most one). The total linear terms vanish by stationarity. On the inner ball Taylor expansion and the coordinate sixth-moment bounds give
$$
 \|(J+z^T\widehat Bz/2)\mathbf1_{\mathcal B_r}\|_{L^2(\nu)}
       \le C_h V/\sqrt\beta,\qquad
 \mathbb E_\nu\!\left[|K-K(0)-z^T\widehat Cz/2|\mathbf1_{\mathcal B_r}\right]
       \le C_h V/\sqrt\beta .                                      \tag{11}
$$
For the contact, $\|\widehat C\|_1\le C_h V$ (trace norm). Indeed each local quadratic monomial becomes a symmetrized tensor product of two coordinate functionals, each of bounded $E$-dual norm. For the score, $\mathbb E_\nu z^T\widehat Bz=0$ by reversal of $X$. Equations (4) and (10) bound its $L^2$ norm by $C_h\sqrt V$. Replacing $J^2$ by its quadratic-score square in (1) therefore costs at most $C_h(\sqrt{V/\beta}+V/\beta)$ after normalization. For the two jets (10) costs $C_h\delta$ in total. In applying (11) on the group use the agreement of the conditional laws and their two tail bounds. The omitted $\nu$-moments of the quadratics are negligible by Cauchy–Schwarz since their fourth moments are at most a fixed polynomial in $h,V$, from $\|\widehat B\|_{\rm op}\le\|\widehat B\|_{\rm HS}$, the trace-norm bound on $\widehat C$, and the bounded one-coordinate moments of $z$. On the group the omitted normalized contribution is bounded by $C_h(\beta+\beta^2 V)\mathbb P_\beta(\mathcal B_r^c)$. Increasing $L_h$ once absorbs these costs. Substitution of (9) in (1)–(2) proves (5).

**PROVED (height dependence of this window).** In (5) $C_h,L_h,c_h^{-1}$ can all be bounded by a fixed polynomial in $1+h$, with no optimization of its degree. To see this, the coordinate and norm comparisons in (6) cost powers of $h$, the inverse sine-mode bound costs $O(h^2)$, and the lengths and counts of the time sums in (4) cost powers of $h$. The words in (8) have bounded length and are differentiated a fixed number of times. The per-coordinate chart can be fixed, so its radius in $E$ need only shrink by a power of $h$. The entropy appears *in a logarithm* as $O(h\log(2h))V$. These are all the $h$-dependent inputs to (7)–(11). The inverse power of $\beta$ needed in the tails can be chosen fixed since $h\le n$ and $V\le\beta$. These observations give an absolute $a<\infty$ such that $(1+h)^a(V+\log(2+\beta))/\beta\to0$ suffices for vanishing error. For a fixed pair first add (5) at $d,D$, then choose $c_{d,D}$ sufficiently small and $\beta_{d,D}$ sufficiently large for the tolerance in the statement. The argument gives uniform convergence whenever $n^3=o(\beta)$ for fixed heights. The earlier explicit joint-height window and rate remain available. **CITED** [.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-signedsusc-opus.md, lines 24–62](cmteh-signedsusc-opus.md#L24).

## 4. An all-volume one-sided theorem and an all-volume contact comparison

**PROVED.** For each fixed $h$,
$$
 \lim_{\beta\to\infty}\sup_{n\ge\max(2,h)}
       (H_h-\beta-F_h)_+=0,\qquad
 \lim_{\beta\to\infty}\sup_{n\ge\max(2,h)}
 \left|\frac hV(\mathbb E K-K(0))-\frac h{2V}\operatorname{Tr}(GC)\right|=0 .
                                                                    \tag{12}
$$
Here $x_+=\max(x,0)$. The supremum includes sides exponential in $\beta$. We give the approximation and the order of limits, since a fixed, nonzero Gaussian trial error would weaken the first assertion.

### A local change of variables

For a smooth group vector field $Y$, write $\delta_\beta Y=\operatorname{div}Y-\beta YS$ and $J=-\beta S'_0$ as in (1). Haar integration by parts yields $\mathbb E[\delta_\beta Y]=0$ and $\mathbb E[f\,\delta_\beta Y]=-\mathbb E[Yf]$. Consequently
$$
 \begin{split}
 U_h(Y)&=H_h+\sigma_h(Y),\qquad
 \sigma_h(Y)=\frac hV\mathbb E[(J-\mathbb E J+\delta_\beta Y)^2],\\
 U_h(Y)&=\frac hV\mathbb E\,[\beta(S''_0+2Y S'_0+Y^2S)-Y\operatorname{div}Y].
 \end{split}                                                        \tag{13}
$$
This keeps the original law, including the Haar divergence. The local upper-bound identity is also [cmte-slabkernel-astra62.md, lines 429–440](cmte-slabkernel-astra62.md#L429).

We use a polynomial approximation in the original tangent slots $(a,\phi)$ before rooting, with the constants in the wall slot quotiented out at the end. The precision $A$ is a finite-range, bounded-incidence matrix with $0\le A\le L I$ for an absolute $L$ (enlarge $L$ if necessary). For an integer $m\ge1$ let
$$
 R_m=(I-A/L)^m,\qquad T_m=L^{-1}\sum_{k=0}^{m-1}(I-A/L)^k,\qquad
 M_m=-T_mB/2.
$$
Both $A$ and $B$ have spatial range bounded independently of $n$. The wall-input coefficients of every row of $M_m$ sum to zero since $B$ kills common wall displacements. Realize $M_m$ as the jet of a smooth local $Y_m$ by replacing each input interior logarithm by $\operatorname{Im} b_i(y,t)$ and wall logarithm difference $\phi_y-\phi_x$ by $\operatorname{Im}(w_yw_x^{-1})$, for output based at $x$. Use these linear combinations as left velocities. This construction is smooth on all group configurations, respects common right multiplication, and is covariant in $X$. For small tori the same stencils are periodized. It suffices to integrate (13) before rooting.

At unit Gaussian coupling the centred residual jet in (13) has normalized variance
$$
 E_{h,n,m}=\frac h{2V}\left\|
       \tfrac12(R_m\widehat B+\widehat B R_m)\right\|_{\rm HS}^2 .     \tag{14}
$$
Indeed the matrix of the quadratic is the whitening of $B+AM_m+M_m^TA$. The constant in the divergence centres the quadratic. The common wall input is annihilated and contributes zero. For $p\ne0$, (6) at the tangent level gives $A(p)\succeq c_h\min(u(p),1)I$ in these slots. In passing from the $(v,\phi)$ used for (3)–(4) to $(a,\phi)$ at each momentum, the whitened forms are unitarily equivalent because either whitening maps the same quadratic energy to the Euclidean norm. Thus the per-momentum squared norm of $\widehat B$ is bounded by $C_h(1+u^{-1})$. At $p=0$ only the gapped physical slots contribute. For $0<q\le1$, (3)'s shell bound applied below $q$, and exponential damping of $R_m$ above $q$, give
$$
 \sup_{n\ge\max(2,h)} E_{h,n,m}
 \le C_h(q+e^{-c_h m q^2}+e^{-c_h m}).
                                                                    \tag{15}
$$
First take $q$ small, then $m$ large. This is an arbitrarily accurate finite-range Gaussian trial, uniform in the entire spatial volume.

### Transferring the local expectation, including rough configurations

We spell out the local pressure argument used here. Its block construction is due to [.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-longstep-astra62.md, lines 113–193](cmteg-longstep-astra62.md#L113), where a particular polynomial and height-dependent constants are used. In this proof $h,m$ are fixed first and the bound on the tilt may depend on both. We differentiate only an **auxiliary linear tilt of an already identified local response**.

Assign each plaquette to its spatial base. Average over an orthonormal triple of axes for $X$. By colour invariance the expectations in (13) are unchanged. Set
$$
 f_x=\big\langle h(S''_{0,x}+2Y_m S'_{0,x}+Y_m^2 S_x)-1\big\rangle_X,\qquad
 q_x=-h\big\langle Y_m\operatorname{div}_xY_m\big\rangle_X .
$$
Then $U_h-\beta=V^{-1}\mathbb E\sum_x(\beta f_x+q_x)$. For the contact alone set $Y=0$. These smooth finite-range functions vanish at the flat orbit. Their individual first derivatives vanish there because they are common-frame invariant and, after the axis average, invariant under conjugation on tangent slots carrying the adjoint representation. The axis average of each quadratic expression in $X$ is invariant under all rotations. There are constants $K_*,l$ depending only on $h,m$ such that for any set $I$
$$
 \sum_{x\in I}(|f_x|+|q_x|)
 \le K_*\sum_{p:\operatorname{dist}(\operatorname{base}p,I)\le l} s_p,
 \qquad s_p=1-\operatorname{Re}U_p .                                 \tag{16}
$$
For a single centre right-translate $w_x$ to 1. Control each $b$ by its own time column and $|w_yw_x^{-1}-1|$ by a path of at most $l$ complete columns. Squared chord lengths along a column cost at most $2h$ times its electric energy and squaring a path costs its length. Geodesic distance is bounded by a constant times chord distance on the sphere. Taylor expansion along shortest geodesics from the identity uses only the bounded second derivatives of a fixed smooth function of a fixed number of inputs. Summing over $I$ has bounded overlap. This proves (16) also for retained centres whose paths stay inside a block. Taking the quadratic term along rays gives the same energy domination for the associated forms.

Write $D_x=f_x+q_x/\beta$ and $p(t)=V^{-1}\log\int\exp[-\beta(S-t\sum D_x)]$. For a fixed sufficiently small $|t|$, divide the torus into rectangular blocks of sides in $[R,2R]$, with $R=\lceil(\log(2+\beta))^2\rceil$, when $n\ge2R$. Otherwise use the entire torus as one block. Keep all plaquettes internal in their variables, in particular each interior link's time chain to 1 and every complete column on internal wall bonds. In the upper bound for $p(t)$ drop crossing plaquettes, reduce the internal plaquette weights in a fixed-width collar by a quarter, and keep only tilt centres farther than $2l+2$ from a face. Call the free-block energy $S^-$, the full internal energy $S_*$, and the retained tilt $D_*$. By (16) the tilt of a discarded centre is paid from the changed collar and crossing weights for $|t|K_*$ sufficiently small. Hence the sum of the new energies is at most the original tilted energy, and each new energy dominates $S_*/2$. The common wall right frame integrates to one in each free block. Choose a root on its collar.

For a lower bound on $p(0)$ restrict each block's original frame to angle at most $\beta^{-1/2}$ from 1 and tether every rooted group variable in an enlarged collar by $K'\,|1-z_j|^2$ in addition to $S_*$. Choose $K'$ fixed and sufficiently large. A missing plaquette costs at most a constant times the sum of the squared chords of its variables plus $O(1/\beta)$ from the frames. This follows by telescoping a word of bounded length, including any endpoint product. Bound the incidence of those plaquettes at each variable and take the collar wide enough to contain their supports. The tethered partition functions thus give a lower bound after a cost $O_{h,m}(V/R)$ in the log mass and $O(V\log\beta/R^3)$ for the frame restrictions. In the single periodic block there are no changed weights, collars, tethers or frame costs.

Here is the uniform estimate for each free tilted or tethered integral. If its energy is $L_*$ and its rooted quadratic part is $Q_*$, there are $O_h(R^3)$ real coordinates. Along each time column and a root path of length $O(R)$ one has $\max_j\operatorname{dist}(z_j,1)^2\le C_{h,m} R L_*$, including for the single periodic block. The quadratic limit gives eigenvalues of $Q_*$ between $c_{h,m}R^{-4}$ and $C_{h,m}$ (bounded incidence gives the upper bound). On the coordinate chart of radius $\beta^{-2/5}$ in each group slot the absolute exponent error in replacing the integral by its tangent Gaussian is $O_{h,m}(R^3\beta^{-1/5})$, including the Haar log Jacobian. The exterior mass in Haar probability is at most $\exp(-c_{h,m}\beta^{1/5}/R)$, whereas the full Gaussian mass, with its flat Haar density, is at least $\exp(-C_{h,m}R^3\log\beta)$. The Gaussian exterior obeys the same negligible relative estimate by keeping half its energy in the integral. Hence each log integral has additive $o_{h,m}(1)$ error, uniform in block sizes. These estimates bound the positive mass of the actual chart complement without postulating typical pin values.

For clarity the remaining Gaussian steps are as follows. The untilted tethered and free-block energies differ on $O_{h,m}(V/R)$ real coordinates in total. The generalized eigenvalues are bounded above by $C_{h,m}R^4$ and below by one in the tethered/free order. Thus the Gaussian log-mass cost per site is $O_{h,m}(\log(2R)/R)$. For a tilted free block, the quadratic form of $D_*$ has generalized eigenvalues $\lambda$ with $|\lambda|\le C_{h,m}$ by (16). Its log determinant ratio is $-\frac12\sum\log(1-t\lambda)$, giving, after division by $tV$, the unit-coupling free-block Gaussian expectation per site plus $O_{h,m}(|t|)$. To compare the latter with the whole periodic Gaussian, set every enlarged collar coordinate to zero in the globally rooted space and in the direct sum of rooted block spaces. The restricted energies and observable forms agree since every changed or crossing term has its whole support in the enlarged collar. After whitening, restriction to codimension $j$ changes the trace of a form dominated by $C_{h,m}$ times the energy by at most $C_{h,m}j$. The total error per site is therefore $O_{h,m}(1/R)$. Finally $Q_{q_x}/\beta$ in the Gaussian trace costs $O_{h,m}(1/\beta)$ by (16). All the boundary errors are zero in the single-block case.

Convexity gives $p'(0)\le[p(t)-p(0)]/t$ for $t>0$. The just-described upper bound at $t$ and lower bound at zero yield
$$
 \frac1V\mathbb E_\beta\sum_x(\beta f_x+q_x)
 \le \frac1V\mathbb E_G\sum_x Q_{f_x}+O_{h,m}(t)+o_{h,m,t}(1),
$$
where $G$ denotes the unit-coupling Gaussian on the full quotient and $Q_f$ the quadratic Taylor term. The $o(1)$ is uniform in $n$, since $R$ grows polylogarithmically with $\beta$. Reversing both $f,q$ gives the lower estimate. Send $\beta\to\infty$ before $t\downarrow0$.

At each fixed $h,n,m$, (1)–(2) and the quadratic jet of (13) identify the displayed Gaussian mean for $Y_m$ as $F_h+E_{h,n,m}$. More explicitly, rescale at the unique rooted flat saddle. The local $\beta f_x+q_x$ tends in expectation to $Q_{f_x}$, since $q_x(0)=0$, and the square in (13) tends to (14). Fixed-box Gaussian domination on a small ball and the positive action gap outside justify these limits. This step is an equality between finite Gaussian expressions. Uniformity comes from the preceding block estimates. For $Y=0$ the Gaussian mean is directly $h\operatorname{Tr}(GC)/(2V)$. This proves the contact assertion. For the first assertion of (12), choose $m$ in (15) to make $E_{h,n,m}$ uniformly small and use $H_h\le U_h(Y_m)$. No subtraction of two upper bounds occurs.

**PROVED (some growth of $h$ for the one-sided bound).** At fixed tolerance $\epsilon$, one can also take $h\le\beta^\gamma$ in the inequality $H_h\le\beta+F_h+\epsilon$ for some $\gamma>0$ and sufficiently large $\beta$. Here is the dependence in the preceding proof. All the constants and inverse gap parameters in (15) are polynomially bounded in $1+h$ by (4), (6) and the sine gap. Take $q$ a sufficiently small constant times $\epsilon(1+h)^{-a}$ in (15), then $m$ a sufficiently large polynomial in $1+h$ with coefficients depending on $\epsilon$ to make the right side less than $\epsilon/3$. The stencil has radius $O(m+1)$ and operator norm at most $C m\|B\|$, with $\|B\|$ polynomially bounded by local incidence. Each scalar row coefficient is bounded by that norm and there are at most $C h(m+1)^3$ inputs per row. The replacement by group components has bounded degree. The finite number of differentiations and products in $f,q$ therefore costs only a polynomial in $h,m$. Path length, incidence in (16), collar width, tether size and inverse block eigenvalue prefactors have the same property. Take $t$ an inverse polynomial times a constant depending on $\epsilon$ so that the tilt and Gaussian Taylor error meet their bounds. Now take $R=\lceil\beta^b\rceil$ with $b>0$ and $4b<1/5$. In the block proof the entropy in a chart is at most a polynomial in $h,m$ times $R^3\log\beta$, against an exterior exponent at least $\beta^{1/5}/(\operatorname{poly}(h,m) R)$. The relative log-integrand error is at most $\operatorname{poly}(h,m) R^3\beta^{-1/5}$. The collar and restriction costs per site, even after division by $t$, are at most $\operatorname{poly}(h,m,t^{-1})(1+\log\beta)/R$. There are only finitely many such powers. Choosing $\gamma$ small relative to $b$ and $1/5-4b$ absorbs all of them, including $1/t$ in the log-integrand error and the requirement that the block be wider than the stencil. This gives the assertion with existential constants. The two-sided height statement remains the one following (11).

## 5. What is still present after subtracting the heights

**PROVED (signed reduction at every volume).** Use a fixed sufficiently long stencil at each height and put
$$
 b_h=U_h-\beta-F_h-E_{h,n,m},\qquad W_h=J_h+\delta_\beta Y_m=\sum_x A_{h,x}.
$$
At zero source $\mathbb E W_h=0$. The preceding transfer proves $\sup_n|b_h|\to0$ at fixed $h,m$. Equations (1) and (13) also show that the *difference* of actual signed variances $h[\operatorname{Var}J_h-\operatorname{Var}W_h]/V$ agrees with $h\operatorname{Tr}(\widehat B^2)/(2V)-E_{h,n,m}$ up to $o(1)$ uniformly in $n$, using the contact assertion in (12). The unpaid term in the two-height problem is
$$
 \begin{split}
 (H_d-H_D)-(F_d-F_D)&=b_d-b_D-\mathcal R,\\
 \mathcal R&=\frac1V\{d\operatorname{Var}_d W_d-D\operatorname{Var}_D W_D\}
                   -(E_{d,n,m_d}-E_{D,n,m_D}) .                     \tag{17}
 \end{split}
$$
In this equation the two expectations have their respective true Gibbs laws at the same $\beta,n$. The variance at height $h$ divided by $V$ is exactly $\sum_y\operatorname{Cov}_h(A_{h,0},A_{h,y})$. Thus the common $\beta$ and the two known Gaussian costs have been accounted for. The test needs an absolute estimate on the **difference** in (17). Equations (12) and (13) also give the following coarse all-volume estimate for a fixed stencil
$$
 0\le\operatorname{Var}_h W_h
 \le \frac{n^3}{h}\{\beta+F_h(n)+E_{h,n,m}+o_{h,m}(1)\}.
$$
Here we used $H_h\ge0$ for the homogeneous flat walls. Spatial transfer writes the seam partition function as the trace of a positive operator times the commuting wall rotation. Its circle Fourier coefficients normalized at the identity are probabilities, giving $H_h=(h/n)\operatorname{Var}(k)\ge0$. The $o(1)$ above is uniform in $n$. This only bounds the normalized residual at scale $\beta$. The required accuracy in (17) is $1/50$. **CITED** [.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-checkwallcharge-astra62.md, lines 48–69](cmteh-checkwallcharge-astra62.md#L48).

For example, take the same spatial partition at both heights and include a collar wider than each interaction and score range. Condition on its group variables $\eta_h$. Allocate all score terms touching the interior of block $B$ to $U_{h,B}$ and the entirely exposed terms to $I_h$. The interiors are conditionally independent by factorization of the Wilson density. Exactly,
$$
 \operatorname{Var}_h W_h
  =\mathbb E_h\sum_B\operatorname{Var}_h(U_{h,B}\mid\eta_h)
     +\operatorname{Var}_h\left(I_h+\sum_B\mathbb E_h[U_{h,B}\mid\eta_h]\right).
                                                                    \tag{18}
$$
Both terms occur with prefactor $d/V$ at the short height and $-D/V$ at the long height in $\mathcal R$. A block's conditional mean can depend on its pin. Taking the variance of a sum of those means produces the remaining interblock covariances even though the cores are conditionally independent. The free/tethered pressure bounds used for (12) bound a different, local expectation. They give neither a cancellation of the expectations in (18) between heights nor a small bound on the second term.

There is an exact check on the cost of replacing this conditioning by independent free boxes. Open the spatial period in direction 1 and leave its two lateral faces free. The site frames $\exp(x_1\theta X)$ at the source wall now remove its entire twist without a returning seam. Haar changes on the incident links preserve the remaining plaquettes. The free-box curvature is identically zero, whereas the periodic curvature in (5) is $\beta+O_h(1)$. The missing classical term is already visible in that substitution.

### A common temporal cut and the actual cost of omitting its frames

**PROVED.** There is a version of the unpaid estimate involving *only two distinct wall planes in a slab of height $d$*. Take the source wall at the near end, use half the spatial action on each end of the kernel $K_j$, and write $\mathbf1$ for the identity wall. For $D>d$, at zero source the cut after $d$ has law
$$
 P(dz)=\frac{K_d(\mathbf1,z)K_{D-d}(z,\mathbf1)}{K_D(\mathbf1,\mathbf1)}\,dz .
                                                                    \tag{19}
$$
Each kernel has the free incident links integrated. Their two halves restore the magnetic weight of the cut. Introduce independent total angles $\alpha,\gamma$ on the direction-1 wall bonds in two distinct planes normal to direction 1, at coordinates $i,j$. A change of frame $\exp(t_{x_1}X)$ on the source wall shifts these bond angles by a periodic gradient. The mass depends only on $\alpha+\gamma$, equivalent to uniform per-link angle $(\alpha+\gamma)/n$. This holds at any untransported far pin $z$. Let $P_i,P_j$ denote the two log-weight scores, in the original variables with the far pin held fixed. Each is a sum over $n^2$ temporal plaquettes with one factor $\beta$. The source-wall magnetic plaquettes equal one identically for these planar backgrounds. Each remaining plaquette sees at most one of the two angles. The mixed log-weight contact vanishes. A common colour rotation at the source wall reverses $X$ and leaves $z$ fixed, so the conditional means of both scores are zero. Hence if $C_{d,z}=\operatorname{Cov}_{d,z}(P_i,P_j)$,
$$
 C_{d,\mathbf1}=-\frac n d H_d,\qquad
 \int C_{d,z}\,P(dz)=-\frac nD H_D .                               \tag{20}
$$
In the second identity total covariance gives the expectation of the conditional covariance **plus** the covariance of the conditional means. The latter is zero by the just-proved source-wall symmetry for this untransported temporal cut. Such a symmetry was not available for the fixed oriented spatial collar in (18). These identities also follow from [.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-windowstep-astra62.md, lines 175–191](cmteh-windowstep-astra62.md#L175) and the kernel composition in [cmteg-longstep-astra62.md, lines 195–202](cmteg-longstep-astra62.md#L195).

Writing $s=D/d$, the exact requested estimate is equivalently
$$
 \left|s\int C_{d,z}P(dz)-C_{d,\mathbf1}
              -\frac nd(F_d-F_D)\right|\le \frac{n}{50d}.            \tag{21}
$$
Within (5), each of the first two terms before subtraction has leading value $-\beta n/d$, including the factor $s$ on the first. This is a signed planar covariance of order $n\beta/d$ at these fixed heights. The $n^4$ pairs of wall bonds have already been summed. At unrestricted $n$, (12), (20) and positivity give $|C_{d,\mathbf1}|\le(n/d)(\beta+C_d)$ and $|\int C_{d,z}P(dz)|\le(n/D)(\beta+C_D)$ for sufficiently large $\beta$. The cancellation to accuracy $n/(50d)$ in (21) is still unpaid.

**PROVED (separate tree-level normalization check).** In the quadratic Maxwell action before making the affine lift, keep the spatial mean $y$ of the direction-1 tangential field on the transported cut. Its endpoint at the identity wall is zero because a periodic gradient has mean zero. The other spatial momenta decouple. With endpoints $\theta X,0$ the two zero-mode factors depending on $y$ are proportional to
$$
 \exp\left[-\frac{\beta V}{2d}|y-\theta X|^2
           -\frac{\beta V}{2(D-d)}|y|^2\right].
$$
This follows by subtracting the affine interpolant in each time segment and telescoping the temporal difference cross term. At zero source each component of $y$ has variance $d(D-d)/(\beta V D)$. When the transported vector is fixed the conditional curvature is $\beta V/d$ and the variance of its conditional score $(\beta V/d)X\cdot y$ is $\beta V(1/d-1/D)$. Their difference is $\beta V/D$. If only the rotation class is kept, Haar-averaging the orientation makes the conditional mean score vanish. The conditional curvature then contains $-(\beta V/d)^2|y|^2/3$, with exactly the same averaged subtraction. This check locates the leading cancellation of relative size $1-d/D$ before estimating the order-one stiffness correction. Only (19) is used as the interacting cut law.

**PROVED (frame part of the rough-pin cost).** Choose any spanning tree of the spatial graph on the untransported cut and any Haar-measurable neighbourhood $B$ of 1 with probability $a\in(0,1)$. Let $\mathcal T$ be the event that all $V-1$ tree links lie in $B$. For every integrable gauge-invariant function $f(z)$,
$$
 \int_{\mathcal T} f\,dP=a^{V-1}\int f\,dP .                         \tag{22}
$$
Indeed (19) is invariant under independent changes of gauge at all cut sites. Average $1_{\mathcal T}$ over Haar changes $g_x$ with one $g_o=1$. For each fixed $z$, the new tree transports $g_xz_{xy}g_y^{-1}$ are independent Haar, by successive integration from leaves or the invertible triangular tree substitution. The average is $a^{V-1}$ and $f$ stays fixed. A change of the incident links on the cut shows $C_{d,z}$ itself is invariant. Consequently the signed contribution from the omitted tree event is exactly
$$
 \int_{\mathcal T^c} C_{d,z}\,P(dz)
       =-(1-a^{V-1})\frac nD H_D .                                  \tag{23}
$$
Thus restricting every raw pin link to a small chart would discard a sector carrying nearly the entire signed curvature. These are pure gauge frame directions and can be integrated exactly at **every** $\beta,n$. One may set all tree links to 1 by a change of variables and retain the induced joint law of the remaining holonomies. The missing bound in (21) is on that physical law. For a gauge-invariant chart $\mathcal G$ its exact complement contribution is $s\int_{\mathcal G^c}C_{d,z}\,P(dz)$. Its absolute contribution to the normalized stiffness difference is at most $D\beta^2 n^3 P(\mathcal G^c)$, since each plane score is bounded by $\beta n^2$.

### Paying for large plaquettes on an exponential subrange

**PROVED (both groups).** At zero source in the homogeneous flat-wall slab, for each plaquette $p$, $n\ge4$, $\beta\ge1$ and $a>0$,
$$
 \mathbb P_{\beta,h,n}(s_p\ge a)
       \le \exp(C h\log(2h)-c\beta a)                               \tag{23a}
$$
with absolute positive constants (either $SU(2)$ or $U(1)$). This is a bound for every side, including odd periods.

Here is the reflection argument. In one spatial direction let a half torus extend from a site plane to the opposite site plane for even $n$, or to the last site plane before the opposite bond for odd $n$. Write $\vartheta$ for reflection about the first plane with the usual reversal of oriented links. For a real observable $f$ supported on the closed half, $|\mathbb E f|^2\le\mathbb E(f\,\vartheta f)$. For even $n$ the reflected bilinear form is an integral of a squared half-slab amplitude conditional on the two site planes. On each such plane split tangent plaquette weights into halves. For odd $n$ the remaining transition across the opposite bond is unmarked. If $A_s$ is a half-slab amplitude from the common site-plane data $s$ to the last plane, the form is proportional to $\int ds\,\langle A_s,T A_s\rangle$. To verify positivity of the single transition $T$, observe that the basic link kernel $\exp(\beta\operatorname{Re}(uv^{-1}))$ is positive by the tensor-power expansion of the exponential of the real Euclidean dot product of unit quaternions (unit vectors in the plane for the circle). Its product over tangential links commutes with the orthogonal Haar projection on interior site gauges because simultaneous endpoint transformations preserve the kernels. Integration of the normal links gives that projection, with identity frames on the two flat walls. Conjugating the product times the commuting projection by the square root of the positive in-plane weight gives $T\ge0$. This proves positivity of the reflected form in both cases. The asserted estimate follows from its Cauchy–Schwarz inequality with the constant function. The identical argument applies in each spatial direction. The transfer identification can also be checked in [cmteh-checkwallcharge-astra62.md, lines 48–63](cmteh-checkwallcharge-astra62.md#L48).

Place the marked plaquette in one closed spatial unit cube, with its original time coordinate. Reflect its indicator across a face of the cube and iterate, each time doubling the marked strip into the adjacent strip. The last pre-doubling width in any given direction is at most $\lfloor n/2\rfloor$, so all marks used at that step lie in the permitted half. Do this in the three directions up to width $N$, the largest power of two at most $n$. With $M=N^3$, iteration gives $\mathbb P(s_p\ge a)^M$ at most the probability that all $M$ reflected marks occur. The spatial unit cubes have distinct interiors, each spatial plaquette or edge belongs to a bounded number of their closures, and reflection preserves its Wilson action. Thus the event forces $S\ge c a M$. The partition-ratio proof of (7) gave $\mathbb P(S\ge t)\le\exp(C h\log(2h)V-\beta t/2)$ for every $t$, with no upper bound on $V$. The proof for the circle uses a factor $\beta^{-1/2}$ per variable in both numerator and denominator. Since $M\ge cV$, taking the $M$th root proves (23a).

Let $\mathcal G_a$ be the event that all spatial plaquettes of the actual pin in (19) have $s_p<a$. By (23a) and a union bound under the full parent Wilson law,
$$
 \frac Dn\left|\int_{\mathcal G_a^c}C_{d,z}\,P(dz)\right|
    \le C D\beta^2 n^6\,\exp(C D\log(2D)-c\beta a).                \tag{23b}
$$
In particular this cost tends to zero exponentially for fixed $D,a>0$ and $n\le\exp(\alpha\beta)$ with a sufficiently small $\alpha>0$ depending on $a$. On a fixed contractible spatial patch, small plaquettes admit a local frame with small link deviations. A tree of coordinate paths expresses each remaining link as a based loop from which a bounded number of plaquettes can be peeled. Conjugated plaquette chords add by the triangle inequality. Large loops and global holonomies remain under the physical law. The same union argument over all $O(hV)$ plaquettes of the slab pays for inserting their bad-event indicator into $h\,\mathbb E W_h^2/V$ on an exponential subrange, since $|W_h|\le C_{h,m}(1+\beta)V$. In the moving-wall frame (6)'s column paths then bound each $b$ and each fixed-range relative $w_yw_x^{-1}$ on the complementary event. For unrestricted $n$, (23a) still bounds the density of bad plaquettes. Extending (23b) to those $n$ would require more than the union estimate. Even where (23b) pays in full, the signed comparison of the currents on $\mathcal G_a$ is open.

## 6. Abelian control, a direct commutator check, and the running range

**PROVED (commuting control).** For $U(1)$ denote by $\alpha_p$ the oriented time–direction-1 electric angle at zero source. In the same lift the only change in the action is $\alpha_p\mapsto\alpha_p+\theta/h$. It follows for the actual compact law that
$$
 H_h^{U(1)}=\frac{\beta}{hV}\sum_p\mathbb E\cos\alpha_p
       -\frac{\beta^2}{hV}\operatorname{Var}\!\left(\sum_p\sin\alpha_p\right).
                                                                    \tag{24}
$$
The product of the plaquette phases in these columns is one after telescoping down the columns and then around the flat spatial wall. A sum of principal angles can wind. In the tangent expansion the linear sum telescopes exactly and there is no quadratic score. In the full compact measure the sine variance in (24) remains. There is no magnetic commutator. At Gaussian order $B=0$ and the cosine contact is $F_h^{U(1)}=-\operatorname{Tr}(G A_{\mathrm{el},1})/(2hV)$. The three electric directions have equal trace by cubic symmetry and their sum is bounded as a form by $A$. The physical scalar tangent dimension is $(3h-2)V-1$. Therefore $-1/2\le F_h^{U(1)}\le0$, for every side and height considered here. There is no logarithmic Abelian decrement. Equations (5) and the contact part of (12) apply to this control with inversion in place of colour conjugation and the circle Haar chart in place of the three-sphere chart. The unmodified compact law is used in (24). Compare [cmte-slabkernel-astra62.md, lines 356–365](cmte-slabkernel-astra62.md#L356).

In the Abelian temporal sewing the conditional-mean term can survive. For a far pin $z_a$ with every direction-1 link $e^{ia}$, subtract $a$ from every direction-1 link on each time slice. This preserves the magnetic plaquettes and sends the two endpoints to $\theta-a,0$. Thus $K_d(\theta,z_a)=K_d(\theta-a,\mathbf1)$. For fixed $d,n$ and sufficiently large $\beta$, (5) gives positive flat curvature. The first log derivative is zero at $a=0$ and nonzero for sufficiently small nonzero $a$. Continuity and the full support of (19) give a positive variance of conditional mean scores for the uniform twist. In SU(2) reversal of the source axis by a common rotation at that wall sets those means to zero for every pin. Compare [.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-checktwist-astra62.md, lines 26–30](cmteg-checktwist-astra62.md#L26).

### Exponential spatial range in the commuting control

**PROVED.** For $U(1)$ at each fixed $h$ there is $\alpha_h>0$ such that
$$
 \lim_{\beta\to\infty}\ \sup_{\max(4,h)\le n\le e^{\alpha_h\beta}}
     |H_h^{U(1)}(n;\beta)-\beta-F_h^{U(1)}(n)|=0 .                 \tag{25}
$$
One may take $\alpha_h=c/h^2$ for a sufficiently small absolute $c$. In particular two fixed Abelian heights have the two-sided comparison on the common exponential subrange.

Choose $\delta=\delta_0/h$ with a fixed sufficiently small $\delta_0>0$. Let the good event require every principal plaquette angle to have absolute value less than $\delta$. Its complement has Wilson probability at most $C h V\exp(C h\log(2h)-c\beta\delta^2)$ by (23a). On the good event follow each time column from the identity wall. All interior angles and the far bond angle $\xi_i(x)=\arg(w_xw_{x+i}^{-1})$ have unambiguous lifts with absolute value at most $h\delta$. We choose $4h\delta<\pi$, so the real curls of the interior angles coincide with their principal plaquette angles. The signed sum of the $\xi$ around a spatial plaquette is a multiple of $2\pi$ of magnitude at most $4h\delta$, hence zero. The period in direction $i$ is $2\pi k_i$ and is the same on every parallel cycle. Subtracting $\lambda_i=2\pi k_i/n$ leaves a real gradient, so $\xi_i=(1-T_i)\phi+\lambda_i$ with real rooted $\phi$. This follows by summing the zero-period closed bond field from the root along any path.

Subtract $(1-t/h)\lambda_i$ from each interior link angle at time $t$ and call the resulting real coordinates together with $\phi$ the vector $x$. Let $Lx$ be the electric differences and spatial curls with endpoint $(1-T_i)\phi$ and zero at the other end. The actual plaquette angles, with consistent orientation, are $Lx+D_0\lambda$, where $D_0\lambda$ equals $-\lambda_i/h$ on the electric plaquettes in direction $i$ and zero on magnetic plaquettes. Telescoping gives
$$
 L^TD_0=0,\qquad D_0^TD_0=(V/h)I,\qquad L^TL=A .
$$
In a sector $k$ the good group configurations, apart from null boundaries, are in bijection with $\max_p|(Lx+D_0\lambda)_p|<\delta$. In the reverse direction the temporal differences reconstruct all original interior angles with magnitude at most $h\delta$ from the upper wall. The far bond field has the given integer periods and exponentiates to the required endpoint links. The root fixes the common phase. Two lifts of the same configuration have the same small temporal increments and the same small far-bond angles, hence identical $k,x$. The Haar-to-Lebesgue factor in every sector is the same because each $w_x$ angle is $\phi_x$ plus a fixed winding shift modulo $2\pi$, and each interior angle is translated by a fixed number. This uses no smallness of the **absolute** angle $\phi_x$.

Choose a smooth even $v$ agreeing with $1-\cos u$ on $|u|\le\delta$, with $c_0\le v''\le1$ and $|1-v''(u)|\le C u^2$ globally, with $c_0>0$ absolute. For example take $v''=1-\chi(u)(1-\cos u)$ with $0\le\chi\le1$ smooth and even, equal to one on $|u|\le\delta$ and supported on $|u|<2\delta$, then fix $v(0)=v'(0)=0$. Extend each sector integral to all $x$ with potential $U(x,\lambda)=\beta\sum_p v((Lx+D_0\lambda)_p)$, and denote its integral by $I(\lambda)$. At $\lambda=0$ the law $\nu_0$ is even and in the $z=\sqrt\beta A^{1/2}x$ coordinates its Hessian lies between $c_0I$ and $I$. The tilted linear-observable bound proved after (10) applies, since bounded Hessian and uniform convexity suffice for the diffusion and its Gaussian tails. Each row of $L A^{-1/2}$ has norm at most one. Thus $\nu_0(\max|Lx|\ge\delta)\le C h V e^{-c\beta\delta^2}$.

The relative winding-sector masses obey
$$
 I(\lambda)/I(0)\le \exp[-c_0\beta V|\lambda|^2/(2h)] .
$$
For details, write $F(\lambda)=-\log I(\lambda)$. Its directional Hessian is $\mathbb E U_{\lambda\lambda}[a,a]-\operatorname{Var}(U_\lambda a)$. For fixed $\lambda$ the matrix variance bound $\operatorname{Var}f\le\mathbb E[\nabla f^T U_{xx}^{-1}\nabla f]$ follows by solving $-(\Delta-\nabla_x U\cdot\nabla_x)u=f-\mathbb E f$. The gap proved in §3 gives the centred solution, or its resolvent limit. Integration by parts gives $\operatorname{Var}f=\mathbb E\,\nabla f\cdot\nabla u$ and $\mathbb E[(\Delta u-\nabla U\cdot\nabla u)^2]=\mathbb E[\|\nabla^2u\|_{\rm HS}^2+\nabla u^TU_{xx}\nabla u]$. Weighted Cauchy–Schwarz gives the claimed bound, with smooth truncation justified by uniform convexity and bounded Hessian in the fixed finite dimension. Applying it to $f=U_\lambda a$ bounds $F''[a,a]$ below by the expected Schur complement, namely the expectation of $\min_b U''[(b,a),(b,a)]$. The latter is at least $c_0\beta\min_b|Lb+D_0a|^2=c_0\beta(V/h)|a|^2$. Evenness gives $F'(0)=0$. This proves the winding bound. Summing it at $\lambda=2\pi k/n$, $k\ne0$, costs $O(e^{-c\beta n/h})$ relative to $I(0)$ by geometric summation in three directions. The original partition function is at least the good zero-sector mass, the common Jacobian times $I(0)\nu_0(\max|Lx|<\delta)$. Hence this bound, divided by that good probability, pays for all nonzero windings on the good event in the **original** law.

In the zero sector write $l=Lx$ and $P_1$ for the set of direction-1 electric plaquettes. Its exact identity $\sum_{p\in P_1}l_p=0$ permits a smooth extension of the signed score given by
$$
 J_*=-\frac\beta h\sum_{p\in P_1}\{v'(l_p)-l_p\}.
$$
It equals $J$ on the good zero sector and is odd under $\nu_0$. By the isometry $L A^{-1/2}$,
$$
 |\nabla_z J_*|^2\le \frac{\beta}{h^2}\sum_{p\in P_1}|v''(l_p)-1|^2 .
$$
The linear-observable bound gives $\mathbb E_{\nu_0}l_p^4\le C/\beta^2$. The variance inequality of §3 now yields $\mathbb E_{\nu_0}J_*^2\le C V/(h\beta)$ at every $n$. On the good zero sector use equality of the conditional laws and divide by $\nu_0(\max|Lx|<\delta)$. Everywhere else the original $|J|\le\beta V$. The normalized cost of that complement is at most
$$
 C_h\beta^2 V^2 e^{-c\beta\delta^2}
       +C_h\beta^2 V e^{-c\beta n/h}
$$
when the extended good probability is at least $1/2$. Both terms vanish uniformly throughout (25) for a sufficiently small $\alpha_h=c/h^2$. Thus $h\,\operatorname{Var}J/V=o(1)$ there. The all-volume contact comparison from (12) for the circle and (24) prove (25).

### Where the non-Abelian argument changes

For a small $SU(2)$ wall bond write $\xi_e=\log(w_xw_y^{-1})$. Around a plaquette the ordered product is one, but its expansion gives $\sum_e\xi_e=-\tfrac12\sum_{e<f}[\xi_e,\xi_f]+O(\max|\xi_e|^3)$, using oriented bonds. Thus the additive curl equation used in the winding reduction of (25) is already changed at quadratic order. This is the order at which (3) survives in the zero-momentum current.

**PROVED (a smooth homogeneous Wilson saddle tests the convex extension).** Take $p=2\pi/n$, $n\ge4$, and $Y$ an imaginary quaternion orthogonal to $X$. Along the path
$$
 w_x(t)=\cos t\,e^{p x_1 X}+\sin t\,Y,\qquad
 g_x(t)=w_x(t)w_{x+1}(t)^{-1},\qquad
 b_1(x,\tau)=g_x(t)^{1-\tau/h},\quad b_2=b_3=1
$$
choose $Y$ of unit length. All spatial plaquettes equal one and $\cos\ell(t)=\operatorname{Re}g_x(t)=\sin^2t+\cos^2t\cos p$. The exact zero-source action is $S(t)=hV[1-\cos(\ell(t)/h)]$. At $t=0$ all electric holonomies in direction 1 are the same commuting element. Opposite electric forces cancel at every interior link, and the wall force has zero lattice divergence since the current is the same $X$ on each bond in that direction. This is a stationary point on the full integration domain. A common right translation roots the path without changing its action. Differentiating $\ell$ gives
$$
 S''(0)=-2V\sin(p/h)\tan(p/2)\ \sim\ -4\pi^2 n/h
 \quad(n\to\infty,\ h\text{ fixed}).
$$
All plaquettes on the saddle have action at most $1-\cos(p/h)$, arbitrarily small as $n$ grows. Thus even a stationary point in the small-plaquette set has a negative action Hessian in an allowed transverse colour direction. A single convex extension agreeing with the Wilson **action** on that whole set would contradict this calculation in any regular coordinate chart around the saddle. Its action above the flat configuration is $hV(1-\cos(p/h))$, of order $n/h$. The calculation measures a field variation at a stationary configuration. Its probability contribution to the source susceptibility is a separate question.

**PROVED (magnetic Ward insertion).** In a spatial $1j$ plaquette at layer $\tau$, put $c=\tau/h$, $T=b_j(x+e_1)$ and $L=b_1(x+e_j)^{-1}b_j(x)^{-1}b_1(x)$. Its lifted real trace is $\operatorname{Re}(L e^{c\theta X}T e^{-c\theta X})$. Its log-weight derivative is exactly
$$
 \beta c\,\operatorname{Re}(L[X,T])
      =2\beta c\,X\cdot(\operatorname{Im}L\times\operatorname{Im}T).
$$
This term vanishes identically for commuting links in the twist subgroup. In SU(2) its quadratic jet supplies the orbital insertion in addition to the electric brackets. The sign and the mixed covariance are consequently fixed already on the original group.

**CHECKED by the author by an independent real-space calculation.** Choose $X=e_1$ and $w_x=\cos t+\sin t(e_2\cos(px_1)+e_3\sin(px_1))$ with $p$ a nonzero allowed momentum and $t$ small. Set $g_x=w_xw_{x+1}^{-1}$, $b_1(x,\tau)=g_x^{1-\tau/h}$ and $b_2=b_3=1$. The common wall angle $\ell=\arccos\operatorname{Re}g_x$ satisfies $\cos\ell=\cos^2t+\sin^2t\cos p$. Every spatial plaquette is one even in the lift. Cyclically ordering an electric plaquette gives $g_x^{-1/h}e^{\theta X/h}$ inside its real trace. Since $\operatorname{Im}g_x\cdot X=-\sin^2t\sin p$, direct differentiation gives
$$
 S'_0=V\,\frac{\sin(\ell/h)}{\sin\ell}\,\sin^2t\,\sin p.
$$
The leading term is $Vt^2\sin p/h$. It reverses with the sense of rotation of the two noncommuting colours. At fixed $n,h$ a Gaussian-sized amplitude $t=\sqrt{h/(\beta V u(p))}$ gives an order-$\beta^0$ score of magnitude $|\sin p|/u(p)$ in the weak-coupling limit. The lowest wave has magnitude of order $n$, but its contribution at that scale to $hJ^2/V$ is of order $h/n$. This checks the signed source and the soft factor in (3) on a family of allowed configurations of the homogeneous action. No probability weight for the family is asserted. In the full Hessian $\partial_\theta$ also differentiates the magnetic covariant curl, producing the orbital insertion. Its interference with the electric bracket is kept in $\operatorname{Tr}\widehat B^2$. Evaluating the logarithmic SU(2) coefficient requires the complete determinant, including its contact and mixed terms. The primary determinant calculation is [cmte-slabkernel-astra62.md, lines 135–177 and 190–197](cmte-slabkernel-astra62.md#L135).

**PROVED consequence of CITED Gaussian limits (wide aspect).** Write $g=g_1\log64$, $g_1=11/(3\pi^2)$, $\kappa\log64=2g/3+1/50$. For the infinite spatial volume coefficient the cited result is $F_h(\infty)=-g_1\log h+C_\infty+o(1)$, with $F_h(n)-F_h(\infty)\to0$ jointly for $h\to\infty$, $n/h\to\infty$. Hence for each $\eta>0$ there are finite $d_0,\rho_0$ such that $F_d(n)-F_{64d}(n)\ge g-\eta$ for every $d\ge d_0$, $n\ge64\rho_0d$. Failure of such joint cutoffs would give a sequence with both ratios tending to infinity and a difference bounded away from $g$. Take $\eta=(g/3-2/50)/2>0$ (already $\pi<4$ and $\log2>1/2$ suffice). On precisely these heights and aspects the Gaussian margin over $\kappa\log64$ is at least $1/50+\eta$. Intersecting with $n^3\le c_{d,64d}\beta$ from (5) gives $H_d-H_{64d}\ge\kappa\log64+\eta$ there. This includes a fixed pair obtained by fixing any $d\ge d_0$. The constants $d_0,\rho_0$ are existential. The concrete pair $2,128$ has the two-sided comparison (5). The record's numerical test at $n=128$ supplies no strict running conclusion here. The large-$d$ cube-ending numerical margin is likewise outside the proved wide-aspect margin. **CITED** [cmte-slabkernel-astra62.md, lines 109–116 and 225–232](cmte-slabkernel-astra62.md#L225) and [cmteg-longstep-astra62.md, lines 18–33](cmteg-longstep-astra62.md#L18).

**PROVED (scale reach).** For SU(2) at fixed heights the largest two-sided range proved here for the prescribed tolerance has $n=O_{d,D}(\beta^{1/3})$, with a sufficiently small prefactor. On this range $\log n\le (\log\beta)/3+O_{d,D}(1)$. Even allowing growing heights within the proved region only makes $O(\log\beta)$ of Gaussian stiffness change available, by $|F_h(n)+g_1\log h|\le C_{\rm W}$ for $n\ge h$ in the cited determinant bound. A fixed physical side with $\log n$ of order $\beta$ is covered by the all-volume ceiling and contact comparison, while its two-sided comparison is unpaid. The exponential rates in (23b) and (25) have not been matched to a particular calibrated trajectory.

## No-Go Discipline Gate

**ARGUED (limits of this attempt).** The recorded failure concerns the all-$n$ proof. No homogeneous Wilson counterexample was found.

- **N1.** The convex extension compares the whole signed current through (5). The finite-range variational field controls the local change in susceptibility at all volumes in (12)–(17). The two-plane source makes (21) an exact test on the joint cut law. Reflection pays the large-plaquette complement in (23b). The convex winding-sector argument closes the exponential range in the circle model. The non-Abelian saddle tests its proposed extension.
- **N2.** For the absolute error, the normalized residual variance in (17) and the pin average in (21) encode the same physical difference. The Gaussian margin is a further question only for a running conclusion. The two cut formulae do not count as independent dynamical obstructions.
- **N3.** Convexity was proved for the extension in (9). Passing back to Wilson uses (7) on the stated window. For arbitrary $n$ the local transfer uses the individual free and tethered integrals and controls their complements before summing log masses. Neither argument assumes uniform convexity of the Wilson law. Equation (22) checks explicitly what a fixed-frame restriction would discard.
- **N4.** The residual in [cmteh-signedsusc-opus.md, lines 99–107](cmteh-signedsusc-opus.md#L99) is a Gaussian-subtracted zero-momentum covariance of a specified trial score. Equation (17) has the same physical target with a new stencil and its own Gaussian subtraction (14). The local remainder (N) in [cmteg-longstep-astra62.md, lines 180–193](cmteg-longstep-astra62.md#L180) bounds the other term in that decomposition.
- **N5.** The single rotating wave prices a mode. The sum in (3) prices its whole Gaussian sector. The covariance in (23) is a Wilson signed average on raw frame events. Only (5) and (12) estimate the actual flat-wall curvature, on the domains written there.
- **N6.** Gauge averaging exactly pays the tree frame cost. Equation (23b) also pays a gauge-invariant rough-pin cost on an exponential range. The conditional comparison can use more cancellation between heights on the remaining holonomies.
- **N7.** A possible stronger argument would integrate successive shells of the common spatial partition, compare the surviving conditional mean currents at the two heights on each shell, and sum their differences. The Gaussian shell below momentum $1/R$ costs $O_h(1/R)$ by (3)–(4) and the bounded interior symbols. A corresponding summable dyadic error for the Wilson conditional covariances, including the physical rough pins, would bypass the extensive entropy in (7). This shell estimate remains open here.
- **N8.** Row 2246 already exploited cancellation within a single box, and row 2226 already transferred a local upper observable. The distinction persists beyond the larger volume in (5). Neither earlier result supplies the signed bound in (21).

**CHECKED by the author.** The direct compact-integral derivative, rotating-quaternion calculation and distinct-plane Ward calculation test the normalization along different paths. The new estimates, including (5), (12), (23b) and (25), are analytic author proofs without independent review. No floating-point values or exact finite data tables enter them. The execution environment denied the Mini SSH memory preflight before a memory reading. No Lean job ran and there is no new axiom output. No numerical simulation ran.

**CITED (literature scope).** Theorem 1.3 for the nearest-neighbour classical $O(N)$ model controls fixed-degree spin correlations in its selected infinite-volume measure. Its uniform-in-position absolute remainder does not by itself control the spatial sum of a current covariance. The Wilson slab at $h>1$ also retains the interior link variables. [Giuliani and Ott, §§1.1–1.3, Theorem 1.3](https://arxiv.org/html/2302.07299)

RESULT: PROVED for $SU(2)$ the all-volume Gaussian upper and local contact comparisons, and the two-sided 1/50 comparison for fixed heights through $n^3\le c_{d,D}\beta$, including $d=2,D=128$. Ratio-64 running on this window uses a proved wide-aspect Gaussian margin at sufficiently large fixed $d$. On a small exponential spatial range the physical rough-cut cost is paid in $SU(2)$ and the full two-sided comparison is proved in $U(1)$. A smooth $SU(2)$ Wilson saddle has a negative action Hessian. The unrestricted $SU(2)$ two-height claim was neither proved nor refuted. The first unpaid term is the signed zero-momentum variance difference (17), or the weighted two-plane comparison (21) under the real cut law, already on the smooth part where (23b) pays the complement.
