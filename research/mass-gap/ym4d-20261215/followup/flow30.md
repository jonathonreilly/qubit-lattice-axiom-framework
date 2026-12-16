# FL30. A compact spatial Wilson flow detector with nonzero reflected norm

16 December 2026 UTC. OpenAI Codex, GPT-6 family, effort unspecified. Same-lineage working argument on supplied pure SU(2) dynamics. No independent or formal check. No framework axioms. The scale restriction is essential to the argument.

## Decision and statement

[CF28](coarse28.md) §6 asks for a temporally local smoothed energy or curvature with a surviving connected signal. Test actual Wilson gradient flow in an open spatial cube for a time proportional to its **squared side**, then read one elementary curvature or a covariantly transported difference of them. This avoids a long transport across a field at short flow time. The test succeeds at polynomial weak-coupling scales. The result identifies a Gaussian limit there and does not supply the matched interacting limit.

Use normalized probability Haar with density proportional to $e^{-\beta H}$, $H=\sum_p(1-\operatorname{Re}U_p)$ in unit quaternion conventions, on the even periodic isotropic four-cube. Let $m\to\infty$ be dyadic, $J=\log(2m)$, $\lambda=\sqrt\beta$, and $L>128m^3+\log(2\beta)$ the period. On the spatial vertices $B=\{0,\ldots,m-1\}^3$ in each slice independently evolve just its internal links by negative gradient of the sum of its internal face energies, with unit round link metric, for lattice time $t=\tau m^2$ at any fixed $\tau>0$. There is no $\beta$ in the generator. All open boundaries apply **only to the observable**. Use the unchanged periodic Wilson probability on the initial field. Read $\Phi_z=\operatorname{Im}V_{12}(m/2-1,m/2-1,z)$ in the flowed field. Compare the following alternatives.

* **Difference.** Use $z=m/8,3m/8,5m/8-1,7m/8-1$ with coefficients $w=(1,-1,-1,1)$. Assume $m^3J^2/\lambda\to0$.
* **Point.** Use $z=m/2$ with coefficient one. Assume $m^4J^4/\lambda\to0$.

Join the base of the first face to each other base by a straight flowed transport $T_z$ along axis 3. In slice $a$ set
$$
 X_a=\lambda m^2\sum_z w_z\operatorname{Ad}(T_z)\Phi_z,
 \qquad g_a=\exp(-|X_a|^2).
$$
The scalar is a bounded, neutral gauge-invariant mark depending only on one spatial cube. For the point it is an exponential of $-\beta m^4(1-(\operatorname{Re}V_{12})^2)$. The same limit holds replacing the expression in parentheses by $2(1-\operatorname{Re}V_{12})$, giving a direct Wilson energy detector.

Use the continuum Dirichlet and Neumann heat kernels on the unit interval at time $\tau$, denoted by $D,N$. Put
$$
 b(x)=D(1/2,x_1)D(1/2,x_2)\sum_z w_z N(\lim z/m,x_3)
$$
on the cube and zero elsewhere. With $\widehat b(p)=\int b(x)e^{-ip\cdot x}dx$, define
$$
 v_u=\int |\widehat b(p)|^2 \frac{p_1^2+p_2^2}{2|p|}
                e^{-u|p|}\frac{d^3p}{(2\pi)^3}.
$$
Then $v=v_0$, $c=v_8$ satisfy $0<c<v<\infty$, and
$$
 \operatorname{Cov}(g_0,g_{8m})\longrightarrow
 [(1+2v)^2-4c^2]^{-3/2}-(1+2v)^{-3}>0.                 \tag{FL30.1}
$$
This is the centered reflected norm squared for the time plane $4m$. More generally the proof below gives the joint radial Gaussian law for finitely many such points or differences on slices $8jm$ for fixed integers $j$, with the corresponding bilinear kernels (use the stronger condition if any individual points are included).

## 1. A forward flow estimate uniform in the open box

Write $d$ for oriented cubical coboundary with counting adjoint $\delta$, $\Delta=d\delta+\delta d$, $S_s^{(k)}=e^{-s\Delta}$ on $k$-cochains of the finite box. All spatial norms in this section use counting measure. For an initial representative with
$$
 \epsilon^2=\sum_{e\subset B}|1-V_e(0)|^2,\qquad
 m^{1/2}\epsilon\le c_\tau
$$
there is a time-dependent gauge, identity at zero, in which
$$
 \|\Phi(t)- S_t^{(2)}\Phi(0)\|_\infty
 \le C_\tau\epsilon^2 m^{-3}J.                        \tag{FL30.2}
$$
Here $\Phi$ lists **all** imaginary spatial faces in their base frames. The comparison uses the indicated gauge at time $t$. Its transports may also be used in the detector since the final norm is gauge invariant. An inverse flow density estimate would have exponential dependence on $t$.

### Heat estimates including free edges

For $0\le s\le\tau m^2$, write $r=1+s$. If $Q$ is a composition of $j=0,1,2$ operations $d,\delta$ of compatible degrees, then
$$
 \|Q S_s^{(k)}\|_{p\to q}\le C_\tau r^{-j/2-(3/2)(1/p-1/q)}
 \quad (1\le p\le q\le\infty).                         \tag{FL30.3}
$$
Indeed the product complex has incidence given by the signed sum of the one-dimensional incidences. Anticommuting terms in distinct directions cancel in the Laplacian. In a direction of the cochain one gets the edge Laplacian on $1,\ldots,m-1$, zero outside at $0,m$, labeling an edge by its upper endpoint. In other directions one gets the vertex Laplacian on $0,\ldots,m-1$ with endpoint degree one. These are restrictions of heat on period $2m$ by odd extension about zero for edges and even extension about $-1/2$ for vertices. Forward vertex differences and negative backward edge differences intertwine these extensions up to indexing shifts. Thus the derivative bounds include the outermost rows. The abstract intertwining $dS=S d$, $\delta S=S\delta$ follows from $d^2=0$.

For detail, on the infinite line the heat multiplier with $j$ differences is $e^{-4s\sin^2(p/2)}$ times $j$ factors $e^{\pm ip}-1$ up to sign and bounded shifts. Its kernel has sup $O(r^{-(1+j)/2})$ by integration and $\ell^1$ norm $O(r^{-j/2})$ by Cauchy–Schwarz with weight $1+x^2/r$. Indeed Parseval applied to the multiplier and its first derivative bounds the weighted squared kernel sum by $C r^{-j-1/2}$, while the inverse weights sum to $O(\sqrt r)$. Periodizing preserves the upper bound in $\ell^1$. For the periodic sup, summing the absolute multipliers divided by $2m$ gives the same bound via the Gaussian sum with mesh $\pi/m$ and $\sqrt r/m\le C_\tau$. Tensor products, interpolation of kernel norms and Young's inequality give (FL30.3). Extensions multiply the input norm by a bounded factor.

### Gauge damping and the quadratic remainder

Take $A_e=\operatorname{Im}V_e$ on the chart with positive real part. Add the tangent gauge velocity $\eta_xV_e-V_e\eta_y$ on $e=(x,y)$ with $\eta=\delta A$. Indeed this modified flow is gauge equivalent to the original by solving $\dot h_x=\eta_x h_x$ along the modified trajectory and undoing $h$, since the undamped gradient is gauge covariant. On the chart,
$$
 \dot A=-\Delta A-\delta B+C,\qquad B=\Phi-dA.          \tag{FL30.4}
$$
At a face $p$, $|B_p|\le C\sum_{e\in p}|A_e|^2$, by expanding the product and $\operatorname{Re}V=\sqrt{1-|A|^2}$. For each link use a fixed incident neighborhood, denoting its maximum $|A|$ by $a$ and maximum of $|dA|,|\delta A|$ by $b$. Then $|C_e|\le C'(ab+a^3)$. In fact the left generator of the gradient force from a face equals its signed $\Phi_p$ conjugated back by the face prefix (including the reversed link for a reverse occurrence), with negative sign for descent. This follows by differentiating the real part against an imaginary quaternion. Replacing those conjugations by identity costs $O(a|\Phi_p|)$, and taking imaginary parts after multiplication by $V_e$ costs the same order. The leading force is $-\delta\Phi$. The gauge term gives $-d\delta A$ up to $O(a b)$. This derivation retains the exact incidence multiplicities at the boundary. In particular the full forcing $R=-\delta B+C$ is bounded by $C'a^2$ where $a$ is small, enlarging the fixed neighborhood if needed.

Here is a bootstrap with all time costs. Put $D A=(dA,\delta A)$. On $0\le s\le t$ the bound is
$$
 \|A\|_2+r^{3/4}\|A\|_\infty+
 r^{1/2}\|DA\|_2+r^{5/4}\|DA\|_\infty\le K_\tau\epsilon.       \tag{FL30.5}
$$
The linear part satisfies it by (FL30.3). Under this bound and on the small chart, $\|R\|_1,\|R\|_2,\|R\|_\infty$ are bounded by $C K_\tau^2\epsilon^2$ times $1,r^{-3/4},r^{-3/2}$ respectively by bounded incidence. For the integral at time $s$, use input norm 1 on $[0,s/2]$ and the output norm on $[s/2,s]$. For zero or one derivative, the resulting $\ell^2$ estimates are $C_\tau K_\tau^2\epsilon^2 r^{1/4-j/2}$ and the $\ell^\infty$ ones $C_\tau K_\tau^2\epsilon^2 r^{-1/2-j/2}$. For example the early sup cost is $C r^{-3/2-j/2}s$, and the late cost is bounded by $C r^{-3/2}\int_0^{s/2}(1+u)^{-j/2}du$, apart from the common prefactor. Thus after weighting, the loss is at most $C_\tau K_\tau^2\epsilon^2 m^{1/2}$. Choose $K_\tau$ above twice the linear constant and $c_\tau$ small. Continuity closes the estimates and keeps the real parts positive since $\|A\|_\infty$ cannot reach the chart boundary.

For the improved final estimate take $d$ in the integral equation and keep the two pieces in (FL30.4) separate. In norms $1,\infty$ the bounds for $B$ are $C_\tau\epsilon^2(1,r^{-3/2})$, and those for $C$ are $C_\tau\epsilon^2(r^{-1/2},r^{-2})$ by (FL30.5), including the cubic. With $R_t=1+t$ the cost divided by $C_\tau\epsilon^2$ is bounded by
$$
 R_t^{-5/2}t+ R_t^{-3/2}\int_0^{t/2}\frac{du}{1+u}
 +R_t^{-2}\int_0^{t/2}(1+u)^{-1/2}du
 +R_t^{-2}\int_0^{t/2}(1+u)^{-1/2}du .
$$
The first two terms use two derivatives for $B$ by intertwining, the other two one for $C$. Also $\|B(t)\|_\infty+\|S_t^{(2)}B(0)\|_\infty\le C_\tau\epsilon^2m^{-3}$. This proves (FL30.2).

## 2. Applying the estimate under Wilson probability

Use the hierarchical tree frames of [W10.6–7](ward10.md) and [W11.2](signed11.md). Place each time slice of interest on the bottom of its own aligned side-$m$ four-cell with spatial cube $B$. The common root prefix to its corner leaves a spatial dyadic suffix. Restricting the frame to that slice thus differs from a purely spatial choice only by a common rotation. For a spatial edge of smallest common tree cell side $s$, rectangle sorting gives $\mathbb E|1-V_e(0)|^2\le Cs^2/\lambda^2$. At most $Cm^3/s$ edges have that side, so
$$
 \mathbb E\epsilon^2\le C m^4/\lambda^2 .
$$
These inputs use the normalized periodic Wilson law, with the elementary second moment and rectangle comparison of W10. No independence between slices or links enters. The exceptional event $m^{1/2}\epsilon>c_\tau$ has probability $O_\tau(m^5/\lambda^2)$. On its complement (FL30.5) gives $\|\Phi(t)\|_\infty\le C_\tau\epsilon m^{-5/2}$ and $|1-T_z|\le C_\tau m\epsilon m^{-3/2}$. Replacing all transports by identity thus costs $C_\tau\epsilon^2m^{-3}$ before scaling. In the damped final gauge (FL30.2) compares the detector vector to
$$
 Y_a=\sum_x f_m(x)F_{12}(a,x),\qquad
 f_m(x)=m^2\sum_z w_z S_t^{(2)}((m/2-1,m/2-1,z),x)
$$
in orientation 12, where $F_{12}=\lambda\Phi_{12}(0)$ in the initial common frame. The expected norm error restricted to the good event is $O_\tau(m^3J/\lambda)$. Use boundedness for the scalar observable on its complement. For the point variant, $\operatorname{Re}V_{12}(t)\to1$ in probability, so tightness of $|X_a|$ and $2(1-r)=(1-r^2)2/(1+r)$ justify the energy substitution. This proves the nonlinear comparison before any Gaussian limit is used, except that the energy substitution uses the tightness proved next.

## 3. Characteristic estimate for the initially thin heat packet

Here are details because the point row lacks the high differences of [F18](flow18.md). Extend $f_m$ by zero. By (FL30.3), $\|f_m\|_1\le C_\tau m^2$, $\|f_m\|_\infty\le C_\tau/m$. In the difference case the zeroth and all first moments vanish exactly. Indeed the edge factors in axes 1 and 2 are identical in the four rows, and the axis-3 vertex heat kernel preserves constants. Reflection about $(m-1)/2$ commutes with that heat kernel and preserves the signed sum, giving the remaining first moment.

For any fixed real color contractions at the indicated times let $f$ be the corresponding combined space-time test and $Z=\langle f,F\rangle$. Use the infinite-lattice four-dimensional Hodge splitting of W10, multiplying $h_0=\delta\Delta^{-1}f$ and $l_0=d\Delta^{-1}f$ by a smooth cutoff one through radius $R$, zero past $2R$, to obtain $h,l$. Here and below $d,\delta,\Delta$ are four-dimensional until the spatial Fourier calculation. The cutoff varies at scale $R$, centered at the spatial origin and time zero. Use
$$
 R=m^3\quad\text{for the difference},\qquad
 R\asymp m^2J^2\quad\text{dyadic for the point}.
$$
Both choices fit the periods eventually. Set $q=f-dh-\delta l$, $P=d\delta\Delta^{-1}$. Then $\langle dh,f\rangle=\langle Pf,f\rangle$. In radius $C_0m$ with $C_0$ covering the fixed family and margins, $|h|+|l|\le C J/m$. Indeed the first Green difference decays as $(1+|x|)^{-3}$ by the Fourier annulus proof in W10, and a discrete shell on a fixed slice contains $O((1+|x|)^2)$ sites. At larger distance $r$, the estimates are
$$
 |h|+|l|\le C m^4 r^{-5}\quad\text{for the difference},\qquad
 |h|+|l|\le C m^2 r^{-3}\quad\text{for the point}.
$$
In the first case subtract the affine expansion at each packet center, using the two cancellations and bounding the second-order remainder by $Cm^2$ times the largest third Green differences along coordinate paths of length $O(m)$. Moving $d,\delta$ past the common cutoff leaves only annulus terms. For the difference $\|q\|_1\le C m^4/R^2$, so elementary moments give $\mathbb E|\langle q,F\rangle|=o(1)$. For the point, $|q|\le C m^2 R^{-4}$ and each first difference is $O(m^2 R^{-5})$ by one more Green and cutoff difference. Thus the deterministic-grid smooth Stokes estimate [S11.1](stokes11.md) gives
$$
 \|\langle q,F\rangle\|_2\le C m^2[J/R+R\sqrt J/\lambda]=o(1).       \tag{FL30.6}
$$
This is where the stronger point hypothesis enters. For mixed families simply use the point bounds throughout.

Choose an outer dyadic side-$16R$ grid with lower corner $-4R-mk_i$ in direction $i$, $k_i$ independent uniform integers $0,\ldots,R/m-1$. It contains the cutoff support with margins and preserves the indicated inner cells. Denote by $s_e$ the smallest common side of a link. In any radius $r\ge m$ about the origin, the sum over links of $\mathbb E_{\rm grid}s_e$ is bounded by $C r^4\log(2R)$ inside the grid. For side $s\le m$ count seams of spacing $s/2$. For larger $s$ count possible seams of spacing $m$, each with probability at most $C m/s$ of alignment at side $s/2$, including the top scales. This is the shifted-grid estimate W10.7.

For clarity the needed Ward bound is given explicitly. At a fixed grid put $\Psi(u)=\mathbb E e^{iuZ}$, $0\le u\le1$. Use the rooted derivative $D_h$ of W11.2, varying each positive edge by left generator $G_x^{-1}h_eG_x$. Its Haar divergence vanishes because the path to $x$ omits that forward edge. Thus $\lambda\mathbb E[e^{iuZ}D_h H]=iu\mathbb E[e^{iuZ}D_h Z/\lambda]$. As in W10.3–4, replacing $\lambda D_h H$ by $\langle dh,F\rangle$ and dropping $\langle l,dF\rangle$ costs in absolute expectation at most
$$
 C\lambda^{-1}\sum_x (|h(x)|+|l(x)|)
   \left(1+\sum_{e\text{ near }x}s_e\right).                            \tag{FL30.7}
$$
Here the neighborhoods include the incident faces and cubes. Each face insertion differs by a local transport error bounded by the face magnitude times the sum of adjacent link defects. The cube product identity contributes the same errors plus pair products of face defects after scaling. Cauchy–Schwarz, the W10.2 elementary moment and W10.7 link bounds give (FL30.7). No comparison of exterior laws is needed. Averaging the displayed error over grids costs at most $C m^3J^2/\lambda$ for the difference and $C(m^3J^2+m^2RJ)/\lambda$ for the point, by the inner estimate and summation over dyadic outer radii.

For the other side replace $D_hZ/\lambda$ by $\langle dh,f\rangle$. Each face term has local insertion error bounded in mean by $C(J/m)(m+1)/\lambda$, since its edges are in the same $m$-cell. The derivative of its conjugating path adds a commutator bounded in mean by $C\lambda^{-1}\sum_{e\text{ on path}}|h_e|$. A monotone path has $O(r)$ edges inside radius $r$, so this sum is $O(J)$ by the same inner and outer estimates. Summing the test weights gives $O(m^2J/\lambda)$ total error. These bounds, including (FL30.6) or its difference counterpart, yield
$$
 \mathbb E_{\rm grid}|\Psi'(u)+u\langle Pf,f\rangle\Psi(u)|=o(1)
$$
uniformly in $u$. Integrating gives convergence of the grid-mixture characteristic function at one to $e^{-\langle Pf,f\rangle/2}$ up to $o(1)$. The integrating factor from $u$ to one costs at most one since $P$ is positive. All color combinations are available. One common random grid is used for all packets and all contractions. Their **norms** do not depend on that grid because the common prefix at each cell acts by conjugation. Joint vector limits are used only in this mixed frame.

## 4. The limiting norm and the scale restriction

The one-dimensional edge eigenvectors are $\sqrt{2/m}\sin(\pi k j/m)$ for $j,k=1,\ldots,m-1$. Vertex eigenvectors are the constant $1/\sqrt m$ and $\sqrt{2/m}\cos(\pi k(j+1/2)/m)$ for $j=0,\ldots,m-1$ and $k=1,\ldots,m-1$. Eigenvalues are $4\sin^2(\pi k/(2m))$ including zero for the constant. Direct substitution at endpoints verifies the formulas. At $t=\tau m^2$ the nonconstant multipliers are bounded by $e^{-4\tau k^2}$. Thus $m f_m$ converges in the Riemann-sum sense to $b$, and $m^{-2}\widehat f_m(\xi/m)\to\widehat b(\xi)$.

Write $a_i=4\sin^2(p_i/2)$, $D_p=\sum_{i=1}^3 a_i$ and $\cosh\gamma_p=1+D_p/2$. Integrating the time multiplier $(a_1+a_2)/(D_p+2-2\cos p_0)$ at separation $h$ gives
$$
 \frac{a_1+a_2}{\sqrt{D_p(D_p+4)}}e^{-|h|\gamma_p}
$$
by the decaying solution to the line difference equation at $D_p>0$. At $p=\xi/m$, multiplication by $m$ and $h=um$ gives the continuum multiplier in $v_u$. For domination, each one-dimensional heat row has bounded absolute sum, supremum $O(1/m)$ and internal differences $O(1/m^2)$ by the eigenvectors. The Dirichlet rows have endpoint values $O(1/m^2)$ and internal second differences $O(1/m^3)$. After zero extension their second differences have absolute sum $O(1/m^2)$, while the Neumann first differences have sum $O(1/m)$. Summation by parts on the rescaled Fourier cube gives
$$
 |m^{-2}\widehat f_m(\xi/m)|\le C_\tau
 \prod_{i=1}^2(1+|\xi_i|)^{-2}(1+|\xi_3|)^{-1}.
$$
The rescaled multiplier is at most $C(|\xi_1|+|\xi_2|)$, including high transverse frequency. Squaring the row bound and multiplying gives an integrable majorant. This directional estimate matters because the Neumann row can jump at the outer boundary. Consequently the projected diagonal and cross forms converge to $v$ and $c$. The packet is nonzero, since the first sine modes in the two edge directions have nonzero coefficients and the third direction has nonzero constant mode for the point or nonzero $k=2$ cosine mode for the difference. Strict inequalities follow from positivity off sets of measure zero.

By continuity of characteristic functions the mixed-frame initial vectors converge jointly to three independent Gaussian color pairs of covariance $\left(\begin{smallmatrix}v&c\\c&v\end{smallmatrix}\right)$. Their norms give the actual detector limit by §2. For each color the Gaussian exponential square integral for the pair is $[(1+2v)^2-4c^2]^{-1/2}$, and for the singleton $(1+2v)^{-1/2}$. This proves (FL30.1) with the disconnected part subtracted. The same argument with bilinear products of distinct heat rows and fixed time differences proves the stated finite-family extension.

At spacing $1/m$ this is macroscopic smoothing and a fixed positive time buffer. The condition on $\beta$ forces this to be a particularly weak regime. At an exponential candidate $m=e^{\gamma\beta+o(\beta)}$, $\gamma>0$, even the chart event estimate $C m^5/\beta$ is useless. Neither the Ward comparison nor the small-chart hypothesis is proved there. The limiting two-point law computed here is that of the massless linear exact-form field after spatial smoothing and a radial measurement. In particular its continuous time dependence $v_u$ has positive spectral weight arbitrarily close to zero by the Fourier formula (the compact nonzero profile has analytic Fourier transform). Positivity of the reflected norm alone cannot establish a gap. No continuum interaction, vacuum identification, or matched positive lower edge follows.

## 5. A spectral falsifier on the ordinary stationary Wilson cylinder

The covariance at the integer multiples in §4 is enough to identify the **whole limiting detector spectrum** at this tuning. For each fixed $m,L,\beta$, take the temporal period $T\to\infty$ through even $T\ge L$ first. Use the ordinary one-step Wilson transfer divided by its own top, in the stationary representation $\mathscr R=\Omega^{-1}R\Omega$ with measure $\Omega^2dU$ as in [C11](cylinder11.md) and [W19 §6](ward19.md). Let $\mu_m$ be the positive spectral measure of $-m\log\mathscr R$ on $g-\mathbb E g$, allowing $+\infty$ at zero transfer eigenvalue, with total mass the variance. Then $\mu_m$ converges weakly on $[0,\infty]$ to a finite absolutely continuous measure $\mu$. Its lower edge is zero. More precisely, after this limit,
$$
 \mu([0,E])\sim \frac{6 B_s^2\,\Gamma(a)^2}
  {(1+2v)^5\,\Gamma(2a+1)} E^{2a},\qquad
 a=4+2s,\qquad E\downarrow0.                                  \tag{FL30.8}
$$
Here $s=0$ for the point and $s=2$ for the difference. The coefficient $B_s>0$ is specified below. In particular the two powers are 8 and 16. This is an order-of-limits statement and supplies no uniform finite-cutoff tail asymptotic as $E\downarrow0$.

The preceding estimates hold uniformly over these temporal periods. Specifically C11 gives the uniform elementary second moment by the partition comparison and the rectangle estimate by positive transfers in each direction. For S11.1, the elementary exponential estimate S11.2 still follows by applying trace Hölder along each direction with its own period, then using the same partition comparison per volume. The rest of S11.1 uses only the embedded grid, elementary moments and rectangles. Thus all constants used in §§2–4 are uniform. The fixed-cutoff bounded continuous marks pass to the stationary law by the finite-spatial simple Perron limit of C11. For every fixed integer $j\ge0$, the $j$th moment of the pushforward of $\mu_m$ by $E\mapsto y=e^{-8E}$ is exactly the covariance at lag $8jm$, with the zeroth moment equal to the variance. Its limit is
$$
 C(8j),\qquad C(u)=[(1+2v)^2-4v_u^2]^{-3/2}-(1+2v)^{-3}.
$$
The following explicit finite measure has these moments. Put
$$
 \nu(dr)=\frac{r^3}{2(2\pi)^3}\int_{S^2}
      (\theta_1^2+\theta_2^2)|\widehat b(r\theta)|^2d\theta\,dr,
 \qquad
 \mu=(1+2v)^{-3}\sum_{k\ge1}\frac{(3/2)_k}{k!}
      \left(\frac4{(1+2v)^2}\right)^k\nu^{*2k},
$$
where $d\theta$ is surface measure and $(3/2)_k$ the rising factorial. Indeed $v_u$ is the Laplace transform of $\nu$, and the positive binomial series converges in total mass since $2v<1+2v$. Each summand has a density. Polynomials in $y$ are uniformly dense on $[0,1]$, the masses are uniformly bounded, and $[0,\infty]\to[0,1]$ by $y=e^{-8E}$ is a homeomorphism reversing endpoints. This proves the claimed convergence, including absence of escaped mass at infinity. In particular one need not assume a Ward estimate in a common spatial frame at arbitrarily rounded time shifts to identify the stationary limit.

Let $P_s$ be the leading homogeneous Taylor polynomial of $\widehat b$ at zero. The integrated Dirichlet row $d_\tau=\int_0^1 D(1/2,x)dx$ is positive by the alternating sine series with decreasing magnitudes $4 e^{-\tau\pi^2 k^2}/(k\pi)$ at odd $k$. For the point $P_0=d_\tau^2$. For the difference let $n(z)=\sum w_i N(z_i^*,z)$ with limiting positions $z_i^*$. Its zeroth and first moments vanish. Its second moment is strictly positive. Indeed the odd cosine modes cancel, and at mode $2j$ the row coefficient before the factor $2 e^{-4\pi^2 j^2\tau}$ is $2(\cos(\pi j/4)-\cos(3\pi j/4))$, equal to $2\sqrt2$ at $j=1$ and bounded in modulus by $2\sqrt2$ at every integer $j$. The quadratic moment of $\cos(2\pi j z)$ is $2/(2\pi j)^2$. The first term dominates since $\sum_{j\ge2}1/j^2<1$. Hence $P_2(p)=-d_\tau^2 p_3^2\int z^2 n(z)dz/2$. Taylor expansion on the sphere gives the density of $\nu$ asymptotic to $B_s r^{a-1}$ where
$$
 B_s=\frac1{2(2\pi)^3}\int_{S^2}(\theta_1^2+\theta_2^2)
           |P_s(\theta)|^2d\theta>0.
$$
For $k=1$, the integral over two nonnegative energies summing to at most $E$ is asymptotic to $B_s^2 E^{2a}\Gamma(a)^2/\Gamma(2a+1)$ by rescaling the simplex. For $k\ge2$ bound each convolution mass there by $\nu([0,E])^{2k}$, giving a summed $O(E^{4a})$. This proves (FL30.8).

Thus every sufficiently small fixed interval $(0,E)$ carries positive limiting **centered, neutral, local detector weight**, and the neutral nonvacuum lower edge in units $1/m$ (energy multiplied by $m$) tends to zero. The spectral conclusion uses the actual Wilson transfer and a specific polynomial regime, including the indicated volume order. It excludes a uniform strictly positive edge on these vectors at this scale. It gives no such exclusion for a different matching trajectory or for vectors discarded by the physical identification.

## 6. Quantitative windows that shrink with the cutoff

One can go beyond the sequential statement for a restricted range. Define
$$
 e_m=m^3J^2/\lambda+m^{-2}\quad\text{for the difference},
 \qquad e_m=m^4J^3/\lambda+J^{-1}\quad\text{for the point}.
$$
For either detector, if $u=u_m\to\infty$ with $e_m u^{2a}\to0$, then for constants depending on the detector and $\tau$,
$$
 c_1 u^{-2a}\le\mu_m((0,1/u])\le C_1 u^{-2a}.                    \tag{FL30.9}
$$
These are two-sided bounds, without the asymptotic coefficient of FL30.8.

First take $h=wm$ with positive integer $w$, $h\le R/4$. Uniformly in these lags the stationary covariance equals
$$
 [(1+2v_m)^2-4c_m(w)^2]^{-3/2}-(1+2v_m)^{-3}+O_\tau(e_m),
$$
where $v_m,c_m(w)$ denote the exact infinite-lattice projected diagonal and cross forms of §4 **before** their continuum limits. To see uniformity, cut the two Green potentials separately about their own centers with the same radius $R$. Each cutoff is still one with margins at both packets. Apply the shell estimates in §3 separately about each center. The grid shift count is identical for a translated center and the monotone path bound works about either center, even when the packets are far apart. The grid still contains both cutoffs. Each test contraction by colors $\xi,\eta$ gives the characteristic function error bounded by $C_\tau(1+|\xi|+|\eta|)^2e_m$, since actions and cube costs are linear in the test and the differentiated phase is quadratic. Integrate against independent centered normals of covariance $2I$ to obtain the exponential-square readings. The nonlinear comparison in §2 and its exceptional probability cost $O_\tau(e_m)$ for these bounded Lipschitz marks. For the point energy substitution on the good event the exponent is multiplied by $2/(1+\operatorname{Re}V_{12})$, with deviation from one at most $C_\tau\epsilon^2m^{-5}$ by (FL30.5) and the positive chart near identity. Use $\sup_{x\ge0}xe^{-x}<\infty$. This yields the same additive error after centering.

For all sufficiently large $m,w$,
$$
 c_m(w)\asymp_\tau w^{-a}.
$$
Indeed let $b_m(\xi)=m^{-2}\widehat f_m(\xi/m)$. The absolute mass and bounded rescaled support bound all fixed-order derivatives uniformly. The first $s$ Taylor orders below degree $s$ vanish exactly. The homogeneous term of degree $s$ converges to $P_s$ by Riemann sums. Hence $|b_m(\xi)|\le C\min(1,|\xi|^s)$, and on the cone $1/3\le|\xi_3|/|\xi|\le2/3$ for small radii one has $|b_m(\xi)|\ge c|\xi|^s$ for large $m$. On the rescaled Fourier cube $m\gamma_{\xi/m}\asymp |\xi|$, and the other rescaled multiplier in §4 is bounded by $C|\xi|$ everywhere and below by $c|\xi|$ in this cone. Integrate the upper bound against $e^{-cw|\xi|}$, and restrict the lower integral to this cone at radii between $1/w$ and $2/w$. This gives the two estimates. Since $v_m$ is bounded, the Gaussian connected expression is comparable to $c_m(w)^2$ by differentiation with respect to its square.

Thus at integer $w$ comparable to any fixed positive multiple of $u$ the actual stationary Laplace transform $M_m(w)$ of $\mu_m$ is between $c w^{-2a}$ and $C w^{-2a}$ eventually, with constants independent of the multiple. All such $w$ meet $wm\le R/4$ since $e_m\ge m^{-2}$ eventually. There is no zero-energy atom by centering and Perron simplicity. For the upper bound take $w=\lceil u\rceil$ and use $\mu_m((0,1/u])\le e^{w/u}M_m(w)$. For the lower take $w=2\lceil Ku/2\rceil$ with $K$ fixed and sufficiently large. The contribution above $1/u$ to $M_m(w)$ is at most $e^{-K/2}M_m(w/2)\le e^{-K/2} C 2^{2a} w^{-2a}$, less than half the lower bound. This proves FL30.9.

## Dependencies and verification

The branch handoff [R29](R29-REPLAY.md), [CF28](coarse28.md) §§4–6, [F18](flow18.md), [W10](ward10.md), [W11](signed11.md), [S11](stokes11.md), [C11](cylinder11.md) and [W19](ward19.md) supplied the search scope and inputs detailed above. The local search for spatial flow, flowed energy, gauge damping and derivative estimates found the short-flow CF28 result and the unflowed F18 packet. The lead reports a main-branch Wilson flow query without hits and open-PR searches surfacing broad chirality consolidation, conditional YM4D crossover and the YM4D physics loop. This is a scope record only. The lead also reports inspecting Martin Lüscher, [Properties and uses of the Wilson flow in lattice QCD](https://arxiv.org/pdf/1006.4518), §2 (2.2)–(2.10), for gauge damping and heat expansion. The finite-box nonlinear estimate here is derived directly, with no perturbative error estimate imported.

[Finite diagnostics](flow30.py) use synthetic noncommuting links to compare the gradient to energy variation, damped and ordinary flow, and linear curvature heat. They test the actual open-box incidence operators against the factorized heat kernel. Planted errors include wrong reversed-edge insertion, periodic transverse boundary and broken first-moment symmetry. A separate finite Maxwell calculation tests the time Green function and the centered determinant. Low-frequency ray slopes on the finite rows and discrete spectral convolutions test the leading power and centered expansion. No Wilson ensemble was sampled. The tests do not certify the asymptotics. The next obligation for this route is to control the actual forward smoothing beyond the tree-chart regime, including the contribution of its complement, and obtain the matched separated covariance with a different low-energy law. None of these results supplies it.
