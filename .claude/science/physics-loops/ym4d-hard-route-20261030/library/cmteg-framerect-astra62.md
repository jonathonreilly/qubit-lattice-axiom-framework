# A rectangular Wilson loop on the second cut

Phase G, row 2225. Source revision `33f1229d73a49567270001d1b00327d4ff3e7639`.

Use product Haar measure with weight $\exp(\beta\sum_p w_p\operatorname{Re}U_p)$, $w_p=1/2$ on end-slice spatial plaquettes and $w_p=1$ elsewhere. At zero twist both spatial walls are fixed to unit links. Set $G_x(t)=U_0(x,0)\cdots U_0(x,t-1)$, $B_j(x,t)=G_x(t)U_j(x,t)G_{x+j}(t)^{-1}$. For $H(h)=-(h/n^3)\partial_\theta^2\log k_h(\theta,1)|_0$, each lower $s$-link is $e^{\theta X}$ with $|X|=1$. All height comparisons hold the spatial period $n$ fixed.

**PROVED.** At zero twist, for every fixed $0<\gamma<1$,

$$
 \sup_{\substack{2\le D\le\beta^\gamma,\ n\ge4D\\1\le t<D,\ x,j}}
 \frac{\beta}{t}\mathbb E|\operatorname{Im} B_j(x,t)|^2
 \ \le\ 3+o_\gamma(1)\qquad(\beta\to\infty).
$$

Equation (5) gives an all-$\beta\ge1$ constant $4e+4$ for $\gamma=1/3$. Equation (7) gives fourth and all higher fixed moments. The proof splits a positive transfer step perpendicular to the two time lines and estimates their ordered products through a common midpoint. For the sewn response this controls an entire contact term and the diagonal of a score square. The exact signed gain in (18) still depends on interacting correlations. **CITED** for the open input addressed here and its former loss, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-wilsonsew-fable.md`, lines 117–138 and 199–211.

## A positive transfer step through the short side

**PROVED.** Take the transfer direction to be the periodic spatial direction $j$. A transfer slice contains the temporal links and the two remaining spatial directions. Write $a_e\in S^3\subset\mathbb R^4$ for its free tangential links. The transverse spatial links on the two physical walls are fixed to 1. Denote the product of the square roots of the within-slice Wilson weights by $M(a)>0$, as a multiplication operator. Let $P$ average independent vertex gauge transformations at the interior vertices of this slice, with identity at both physical walls. In the one-step kernel these transformations are exactly the integrated $j$-links. The $j$-links at the walls are fixed to 1. Up to constants the unprojected kernel and the physical transfer operator are

$$
 K(a,a')=\prod_{e\ \mathrm{free}}\exp[-\tfrac\beta2|a_e-a'_e|^2],\qquad T=M K P M .                                               \tag{1}
$$

Indeed a crossing plaquette is the quaternion inner product of $a_e$ and the gauge transform of $a'_e$ by the two crossing links at its ends. If $e$ is fixed at a wall that plaquette is constant, including its half weight. All wall weights within a slice are also respected. Haar invariance and bi-invariance of chordal distance give $[P,K]=[P,M]=0$, and $P$ is an orthogonal projection. Each Gaussian difference kernel in (1) is positive semidefinite by its Euclidean Fourier integral restricted to the sphere. Thus $T\ge0$, and sewing the periodic direction gives $\operatorname{Tr}(T^n)$, with the same constants in numerator and denominator.

Mark one transfer step. In that step absorb its crossing links into the right slice by a vertex gauge change. The rest of the cylinder has kernel $T^{n-1}$, invariant under independent interior gauge transformations at its two exposed ends since $T=PTP$. The joint law at the marked step now has density proportional to

$$
 R(a,a')K(a,a'),\qquad R=M T^{n-1}M\ge0 .                               \tag{2}
$$

Here $R$ is positive semidefinite as an operator and also has a nonnegative real kernel by its original integral. This uses spatial homogeneity, including the two identical end conditions in every spatial slice. It works for odd spatial periods as well. Along a temporal path of length $t$, write $A=\prod_{r=1}^t a_r$, $A'=\prod_{r=1}^t a'_r$ in time order. In (2) the crossed rectangle has trace that of $A(A')^{-1}$. At the lower wall the closing crossing link is 1. For an interior start the other closing link is included by the same gauge change, up to conjugation. In particular $|1-B|=|A-A'|$. Equivalently $A(A')^{-1}$ is the ordered product of the single-plaquette increments after parallel transport. Keeping the whole product matters here.

For the marked temporal links split each Gaussian kernel through an auxiliary quaternion $Y_r\in\mathbb R^4$ with Lebesgue measure. Completing the Euclidean square gives two factors $\exp(-\beta|a_r-Y_r|^2)$ and $\exp(-\beta|a'_r-Y_r|^2)$, up to a constant. All unsplit kernels still form a positive semidefinite product. Multiplying the kernel of $R$ entrywise by this product preserves positivity, by integrating its Gaussian Fourier features. Thus for every real vector-valued function $L(a,Y)$ with finite second moment,

$$
                 \mathbb E[L(a,Y)\cdot L(a',Y)]\ge0 .                       \tag{3}
$$

For fixed $Y$ this is the sum of quadratic forms of that positive kernel on the components of $L$ multiplied by the left Gaussian factors. Integrate over $Y$. Conditional on $a,a'$, the $Y_r=m_r+\xi_r$ are independent with $m_r=(a_r+a'_r)/2$, and each of the four real components of $\xi_r$ is a centered Gaussian of variance $1/(4\beta)$. The positivity and conditional Gaussian identities hold for the full interacting law.

**PROVED (midpoint inequality).** Put $d=(A-A')/2$, $m=(A+A')/2$. For any quaternion estimator $Z=Z(Y)$, taking $L=A-Z$ in (3) gives

$$
                  \mathbb E|d|^2\le \mathbb E|m-Z|^2.                        \tag{4}
$$

For every fixed $p\ge2$ there is a constant $c_p$ such that $\|d\|_p\le c_p\|m-Z\|_p$. In (3) use $L(u)=u|u|^{p/2-1}$ at $u=A-Z$, with the value zero at zero. With $v=m-Z$ the integrand becomes $(|v|^2-|d|^2)|v+d|^{p/2-1}|v-d|^{p/2-1}$. On $|v|\le|d|/2$ it is at most $-c|d|^p$. On the complement its absolute value and $|d|^p$ are at most $C_p|v|^p$. This proves the assertion. Taking a one-link path and $Z=Y_1$ proves $\|(a_r-a'_r)/2\|_p\le C_p/\sqrt\beta$ for each marked edge, uniformly in position, both slab dimensions and $\beta$.

## Multiplying the plaquette increments

**PROVED (a growing range with an explicit constant).** For $\beta\ge1$ and $1\le t<D$ with $t^3\le\beta$,

$$
 \beta\,\mathbb E|\operatorname{Im}B_j(x,t)|^2
 \le\beta\,\mathbb E|1-B_j(x,t)|^2\le(4e+4)t.                         \tag{5}
$$

Use the midpoint path product $Z=\prod_r Y_r$, in the same order as $A,A'$. Given the endpoints it has mean $M_I=\prod m_r$ and variance

$$
 \prod_r (|m_r|^2+\beta^{-1})-\prod_r |m_r|^2\le (1+\beta^{-1})^t-1 .
$$

This uses multiplicativity of the quaternion norm and independence of *auxiliary* Gaussians. Write $d_r=(a_r-a'_r)/2$. Interpolate simultaneously by $a_r(u)=m_r+u d_r$, $-1\le u\le1$. These quaternions have norm at most one. The second derivative of their ordered product has norm at most $2\sum_{r<s}|d_r||d_s|$. Taylor's formula at zero for the average of the two endpoints therefore gives

$$
                  |m-M_I|\le \sum_{r<s}|d_r||d_s| .                       \tag{6}
$$

For the numerical constant in (5), a one-edge estimate is convenient. In Euclidean dimension four the Fourier density of $\exp(-\beta|u-v|^2/4)$ is bounded by four times the Fourier density of $\exp(-\beta|u-v|^2/2)$. Restricting to $S^3$, multiplying both kernels by the other positive kernels in (2), and integrating against $R$ preserves the inequality of quadratic forms. Thus $\mathbb E e^{\beta |d_r|^2}\le4$, and $\mathbb E|d_r|^4\le8/\beta^2$. Equations (4) and (6) give

$$
 \beta\mathbb E|1-B|^2\le4\beta[(1+\beta^{-1})^t-1]
     +\frac{32}{\beta}\binom{t}{2}^{\!2}.
$$

Use $e^u-1\le(e-1)u$ for $0\le u\le1$ and $t^3\le\beta$. This proves (5). The positive cross term (3) is where the cancellation under the Wilson law enters. A pathwise bound on the sum of the plaquette distances would already lose a factor $t$ in its square.

**PROVED (higher moments and longer rectangles).** For every fixed $0<\gamma<1$ and every fixed $p\ge2$ there is a finite $C_{p,\gamma}$ with

$$
  \big\|1-B_j(x,t)\big\|_{L^p(\mu)}
       \le C_{p,\gamma}\sqrt{t/\beta},\qquad
       1\le t<D,\quad t\le\beta^\gamma .                                \tag{7}
$$

The proof works for every temporal subinterval, with the spatial link at each end closing the rectangle. In particular the requested domain $2\le D\le\beta^\gamma,\ n\ge4D$ is included. In the adjoint convention $3-\chi_{\rm adj}(B)=4|\operatorname{Im}B|^2$, since the eigenvalues of the adjoint rotation at quaternion angle $\theta$ are $1,e^{2i\theta},e^{-2i\theta}$.

First, condition on the endpoints. For all $t\le\beta$,

$$
               \|Z-M_I\|_{L^p(Y\mid a,a')}\le C_p\sqrt{t/\beta}.           \tag{8}
$$

It suffices to use even integer $p$ and then increase the exponent for other $p$. Replace the array $\xi$ by an independent copy $\eta$ and integrate the derivative of the product along $\xi(u)=\cos u\,\xi+\sin u\,\eta$, $0\le u\le\pi/2$. Jensen bounds the centered norm by the norm of the difference of the two copies. At each $u$, $\dot\xi(u)$ is independent of $\xi(u)$ and has its law. Conditional on $\xi(u)$, the derivative is an isotropic quaternion Gaussian with component variance

$$
 (4\beta)^{-1}\sum_r\prod_{i\ne r}|m_i+\xi_i(u)|^2 .
$$

Left and right quaternion multiplications are scaled orthogonal transformations, even when the factors do not commute. For $|m_i|\le1,\ \beta\ge1$, expanding the even moment and killing odd Gaussian monomials gives $\mathbb E|m_i+\xi_i|^p\le1+C_p/\beta$. Independence, the triangle inequality in $L^{p/2}$ for the variance sum, and $t/\beta\le1$ give (8) after integration in $u$.

Here is the range improvement. Call an exponent $\alpha$ admissible if for every fixed $p$ the bound on $\|d_I\|_p$ in (7) holds for every subinterval $I$ with $|I|\le\beta^\alpha$, where $d_I=(A_I-A'_I)/2$. The one-link midpoint bound makes $0$ admissible. For consecutive intervals $I,J$, let $m_I=(A_I+A'_I)/2$. The exact product identity is

$$
                   m_{IJ}=m_I m_J+d_I d_J .
$$

At every node of a balanced binary division of a block of length $k\le s=\lfloor\beta^\alpha\rfloor$, the cost in $L^p$ of dropping its last term is at most $C_{2p,\alpha}^2\sqrt{|I||J|}/\beta$ by Hölder. Both $m_I$ and $M_I$ have norm at most one. Telescoping down the tree and summing each depth therefore bounds $\|m_I-M_I\|_p$ on a block by $C_{p,\alpha} k\log(2k)/\beta$.

For $t\ge s$ split into blocks of size $s$ and one possible shorter block. Apply (6) to the *block products* at the two endpoints, each of norm one. Its $L^p$ cost is at most $C_{p,\alpha}t^2/(s\beta)$, since there are at most $2t/s$ blocks and each $\|d_I\|_{2p}\le C_{2p,\alpha}\sqrt{s/\beta}$. Replacing their midpoints by products of one-edge midpoints costs at most $C_{p,\alpha}t\log(2s)/\beta$ in total. Thus by (4) in $L^p$ and (8),

$$
 \|d_{[1,t]}\|_p\le C_{p,\alpha}
 \left(\sqrt{t/\beta}+\frac{t\log(2s)}{\beta}+\frac{t^2}{s\beta}\right).
$$

Set $\alpha'=(1+2\alpha)/3$. When $t\le\beta^{\alpha'}$, the last term is at most $2\sqrt{t/\beta}$ since $s\ge\beta^\alpha/2$. The middle term obeys the same bound with an $\alpha$-dependent constant since $\alpha'<1$. Shorter intervals were already covered. Hence $\alpha'$ is admissible. Finite iteration gives the exponents $1-(2/3)^k$ tending to 1. For each fixed requested $\gamma<1$ only finitely many moments at earlier stages are needed. This proves (7) without a limit exchange or any Gaussian approximation of the slab.

**PROVED (leading upper constant).** The radial noise of the auxiliary quaternions can be removed. For each fixed $\gamma<1$, uniformly on the range of (7),

$$
 \frac{\beta}{t}\,\mathbb E|1-B|^2
 \le 3+C_\gamma\!\left(\beta^{-1/2}
                         +\frac{t\log^2(2t)}{\beta}\right).                \tag{8a}
$$

Use $Z=\prod_r(Y_r/|Y_r|)$, with each factor normalized separately. Conditional on the endpoints put $\mu_r=\mathbb E[Y_r/|Y_r|\mid a,a']$ and $\rho_r=|m_r|=\sqrt{1-|d_r|^2}$. On $\rho_r\ge1/2$ the differential of normalization at $m_r$ is $\rho_r^{-1}$ times the rank-three tangential projector. On $|\xi_r|\le1/4$ its Taylor remainder is bounded by $C|\xi_r|^2$. On the complement the Gaussian tail and boundedness of the normalized vector give the same $O(\beta^{-1})$ bound in $L^2$ for the remainder. Hence

$$
  1-|\mu_r|^2\le \frac{3}{4\beta\rho_r^2}+C\beta^{-3/2},
  \qquad |\mu_r-m_r|\le C/\beta+|d_r|^2
       \quad(\rho_r\ge1/2).
$$

For the second inequality the linearized noise has conditional mean zero and $1-\rho_r\le|d_r|^2$. The one-edge exponential bound gives probability at most $4e^{-3\beta/4}$ for $\rho_r<1/2$. Also $\rho_r^{-2}\le1+4|d_r|^2$ on the good set. Taking expectations, the conditional variance per factor is at most $3/(4\beta)+C\beta^{-3/2}$, and $\|\mu_r-m_r\|_2\le C/\beta$. The full conditional variance is $1-\prod_r|\mu_r|^2$, bounded by the sum of these factor variances. The conditional mean is $\prod_r\mu_r$, within $Ct/\beta$ of $M_I$ in $L^2$ by telescoping. Once (7) is available, the binary division used above can be applied to the entire interval with its fourth moments to obtain $\|m-M_I\|_2\le C_\gamma t\log(2t)/\beta$. Splitting the right side of (4) into this squared bias and conditional variance gives (8a). The normalized error tends to zero even at the upper end of each such power range.

## Strip calibration and the cut law

**PROVED (independent strip).** Give each increment the central Haar density proportional to $e^{\beta\operatorname{Re}q}$, independently. Write its quaternion angle as $v\in[0,\pi]$, with radial Haar measure proportional to $\sin^2v\,dv$. The mean adjoint rotation is $\lambda I_3$ by conjugation invariance. Integration of $(e^{\beta\cos v}\sin^3v)'$ gives

$$
 \beta\mathbb E\sin^2v=3\mathbb E\cos v,\qquad
 \lambda=1-\frac4\beta\mathbb E\cos v,\qquad
 \beta\mathbb E|\operatorname{Im}(q_1\cdots q_t)|^2
       =\frac{3\beta}{4}(1-\lambda^t)\le3t .
$$

Indeed $0\le\lambda\le1$. The exponential expands in nonnegative multiples of characters of tensor powers of the defining representation, giving nonnegative adjoint coefficient, and each rotation has norm one. Concentration at $v=0$ follows by comparing any exterior interval with a smaller interval near zero in the radial integral. The strip ratio $\beta\mathbb E|\operatorname{Im}B|^2/t$ consequently tends to 3 when $\beta\to\infty,\ t=o(\beta)$. Independence only enters this calibration.

**PROVED (averaging and exceptional pins).** Let $N=n^3$ and

$$
 P_{d,D}(dz)=Z_D^{-1}k_d(0,z)k_{D-d}(z,1)\,dz .
$$

The half weights at the cut give one spatial plaquette weight there. Given $z$, the lower and upper interiors are independent. For $t\le d<D$, put $m_q(z)=\mathbb E_{d,z}|1-B_j(x,t)|^q$, with the boundary link $z_j(x)$ used when $t=d$. Equation (7) and conditional Jensen give, for $q\ge2,\ r\ge1$,

$$
 \mathbb E_P m_q(z)=\mathbb E_D|1-B|^q,\qquad
 \|m_q\|_{L^r(P)}\le C_{qr,\gamma}^q(t/\beta)^{q/2}.                    \tag{9}
$$

The second moment alone gives an $L^1(P)$ estimate and a Markov tail for its conditional mean. The fourth moment gives $L^2(P)$, hence bounds a product of that conditional mean with an $L^2(P)$ sewing weight by Cauchy–Schwarz. Higher fixed moments give the corresponding polynomial tails, for example $P\{m_2>Kt/\beta\}\le C_{r,\gamma}/K^r$. This does not estimate the norm of a *change of cut density* or its logarithmic derivative. For a new parent with two flat walls, (7) applies again to its own marginal.

Uniformity over arbitrary pins would be false at $t=d$. Choose $z$ with one plaquette having real part zero. The product of its four framed edges, with orientations, is conjugate to that plaquette. Its distance to $\{1,-1\}$ is $\sqrt2$. The product triangle inequality and ${\rm dist}(q,\{1,-1\})\le\sqrt2|\operatorname{Im}q|$ give $\sum_{e\in p}|\operatorname{Im} B_e|^2\ge 1/4$ in every conditional configuration. Some edge has conditional expectation at least $1/16$. The estimate also persists with a smaller constant in an open set of rough pins.

**PROVED (sewn score).** Write $J$ for the original lower-wall log-density score. A simultaneous left rotation of the temporal links leaving the bottom changes the twist axis by conjugation while preserving the kernel at fixed $z$. Consequently $\mathbb E[J\mid z]=0$ in SU(2). Set $u_d(z)=-(\log k_d)''(0,z)$. Differentiating under the compact integral gives the signed identity

$$
             H(d)-H(D)=\frac{d}{N}u_d(1)-\frac{D}{N}\mathbb E_P u_d(z).
                                                                         \tag{10}
$$

For a smooth field $V$ let $\delta_\mu V=\operatorname{div}V+V\log(d\mu/d{\rm Haar})$. Integrating by parts against a test function of $z$ gives

$$
 \mathbb E[\delta_\mu V\mid z]=\operatorname{div}\bar V+
 \bar V\log k_d(0,z)+\bar V\log k_{D-d}(z,1),\qquad
 \bar V=\mathbb E[V_{\rm cut}\mid z].
$$

If both constituent heights double, the change for a fixed marginal field $v$ is
$v\log[k_{2d}(0,z)/k_d(0,z)]+v\log[k_{2(D-d)}(z,1)/k_{D-d}(z,1)]$.
For an updated field one must also include its change in weighted divergence. Retaining the lower frame gives a more informative projection.

In detail, let $\eta=(\omega,z)$, $v(\eta)=\mathbb E[V_{\rm low,cut}\mid\eta]$, and let $\delta_{\rm lo}$ be weighted divergence for the density $e^{A_{\rm low}}$ with free terminal slice and its half weight. For $S_V=J-\mathbb EJ+\delta_\mu V$, testing against functions of $\eta$ and using conditional variance gives exactly

$$
 \frac DN\mathbb E S_V^2=
 \frac DN\mathbb E\operatorname{Var}(S_V\mid\eta)+
 \frac DN\mathbb E\!\left(J-\mathbb EJ+\delta_{\rm lo}v+
                      v_z\log k_{D-d}(z,1)\right)^2 .                     \tag{10a}
$$

For the field constructed below, conjugating the free lower-wall frame by $g$ at fixed raw $z$ sends its raw cut velocity at axis $X$ to that at $\operatorname{Ad}_{g^{-1}}X$. It is linear in $X$, so $\bar V(z)=0$ after that final frame average. Equation (10a) retains the far-wall score *before* this average. In particular the vanishing projected mean supplies no upper estimate on its square or its covariance with the other terms.

For a Gaussian transverse mode with spatial Laplacian eigenvalue $u$, put $2(\cosh\omega-1)=u$. Fixing its terminal value $z$, the harmonic profile in height $h$ is $z\sinh(t\omega)/\sinh(h\omega)$. Its outgoing half-weight boundary force is $(1+u/2)z-a_{h-1}=\sinh\omega\,\coth(h\omega)z$, with limit $z/h$ at $u=0$. Thus the summed cut precision has both contributions and the far-wall velocity sees $-\beta\langle v,S_h z\rangle$ from a returning block of height $h$. Applying the old return force after doubling would already give the wrong zero mode. The full interacting identities (including the conditional-variance term) precede this Gaussian calculation. **CITED** for the original field conventions and conditional divergence, §1 and §7 of `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-wilsonsew-fable.md`, lines 23–51 and 231–244.

**PROVED (Abelian control).** Quaternion commutators disappear in $U(1)$, but the first derivative of the conditional mass can survive. For height one, a constant pin $z_s=e^{i\varphi}$ shifts the lower twist to $\theta-\varphi$. The flat return kernel is even and nonconstant. In its Fourier expansion of the nearest-neighbour spin integral, the configuration of unit integer current along a winding spatial line has positive coefficient for $\beta>0$ and frequency $n$. The power series of $e^{\beta\cos v}$ gives nonnegative weights for every current. Thus its derivative at $-\varphi$ is nonzero for some pins. The Abelian sewn curvature is $\mathbb E_P[-(\log k_d)'']-\operatorname{Var}_P[(\log k_d)']$.

## What the rectangle buys in the joint square

**PROVED.** Write the parent height as $h$, $c_t=1-t/h$, and let $R_c$ left-translate the framed $s$-links at level $t$ with velocity $c_t X$. Its velocity at the cut $d$ is $c_d X$ in the transported frame. For $j\ne s$ put

$$
 E=B_j(x,t),\quad L=B_s(x,t)B_j(x+s,t)B_s(x+j,t)^{-1},\quad P=LE^{-1},
 \quad P^0_{x,t}=B_s(x,t)B_s(x,t+1)^{-1}.
$$

In a dot product a subscript $\perp$ denotes orthogonal projection away from $X$. After the ramp substitution the temporal plaquette is $\operatorname{Re}(e^{\theta(c_t-c_{t+1})X}P^0_{x,t})$, and the spatial plaquette is $\operatorname{Re}(e^{\theta c_tX}Le^{-\theta c_tX}E^{-1})$. The latter rotates the imaginary part of $L$ by $2\theta c_t$. Differentiation gives the centered score $J_R=J+\delta_\mu R_c$, its spatial summand $b_{xjt}$, and the direct spatial curvature summand $a_{xjt}$ in the following form.

$$
 J_R=-\frac{\beta}{h}\sum_{x,t}X\cdot\operatorname{Im}P^0_{x,t}
            +\sum_{x,j,t} b_{xjt},\qquad
 b_{xjt}=2\beta c_t X\cdot(\operatorname{Im}L\times\operatorname{Im}E),
 \qquad a_{xjt}=4\beta c_t^2(\operatorname{Im}L)_\perp\cdot(\operatorname{Im}E)_\perp .
$$

The remaining direct term is $\beta h^{-2}\sum_{x,t}\operatorname{Re}P^0_{x,t}$. The equality $|L-E|=|1-P|$ saves a power of $t$ in the score. For the spatial plaquette $P$ use (2) with one free spatial tangential edge in an interior slice and transfer across its other spatial side. This proves $\|1-P\|_p\le C_p/\sqrt\beta$ for any fixed $p$. The same one-edge estimate holds for $P^0$. The three links in $L$ have $\|1-B_i\|_p\le C_{p,\gamma}\sqrt{t/\beta}$ by (7). Thus

$$
 |\mathbb E a_{xjt}|\le C_\gamma c_t^2 t,\qquad
 \mathbb E|b_{xjt}|^2\le C_\gamma c_t^2 t .                              \tag{11}
$$

The second inequality uses the *fourth* moments of $1-P$ and $\operatorname{Im}E$. The normalized diagonal of the cut score square and the entire direct contact at this cut each cost at most $C_\gamma h c_d^2 d$, including the sum over the two $j$'s. Summing the direct estimate over heights gives the interacting ceiling $H(h)\le\beta+C_\gamma h^3$.

At $t=d$, $|1-P|=|1-z_p|$ is fixed by the raw pin. The product needed here is bounded explicitly by

$$
 \mathbb E_P\!\left[ |1-z_p|^2\,\mathbb E_{d,z}|\operatorname{Im}E|^2\right]
 \le (\mathbb E_P|1-z_p|^4)^{1/2}\|m_2\|_{L^2(P)}
 \le C_\gamma\,d/\beta^2.
$$

The two $L^1(P)$ estimates separately do not give this product estimate.

There is a smaller price for the nonlinear part of this vertex. Write $a_i=\operatorname{Im}B_i$, $L_1=a_s(x,t)+a_j(x+s,t)-a_s(x+j,t)$, and $b^{(2)}=2\beta c_t X\cdot(L_1\times a_j(x,t))$. Expanding the three factors about 1 gives $|\operatorname{Im}L-L_1|\le C(\sum_{\ell\in L}|1-B_\ell|)^2$, globally since each chord is bounded by two. Hölder and (7) with $p=6$ yield

$$
 \|b-b^{(2)}\|_2\le C_\gamma |c_t|t^{3/2}/\sqrt\beta,\qquad
 \frac hN\sum_{x,j}\mathbb E|b_{xjd}-b^{(2)}_{xjd}|^2
       \le C_\gamma h c_d^2d^3/\beta .                                  \tag{12}
$$

Over the whole slab the diagonal bound is $O_\gamma(h^5/\beta)$. In a square of the *sum*, all $x\ne y$, all different time levels, and the cross terms with the temporal score and the response remain. For example Cauchy alone gives $C_\gamma hN c_d^2d^3/\beta$ for the full squared sum of the nonlinear errors on that cut. An estimate on the spatial correlations is needed to remove this extra factor of $N$.

**PROVED (signed effect of moving this cut).** For a smooth correction $W$, let $\mathcal B_h(V)=h\,\mathbb E[(J-\mathbb EJ+\delta_\mu V)^2]/N$, $V=R_c+W$, and write $\mathcal A_c=-\partial_\theta^2\tilde A_\theta|_0$ for the direct term after the ramp. Differentiating the compact integral and using $\mathbb E[f\delta W]=-\mathbb E[Wf]$ gives the exact ceiling

$$
 U_\beta(h)=H(h)+\mathcal B_h(V)=\frac hN\mathbb E[
             \mathcal A_c-2WJ_R+(\delta_\mu W)^2].                      \tag{13}
$$

In comparing profiles inside the same slab, keep $W$ fixed and replace $c_d$ by zero to obtain $c^0$. Put $\Delta R=R_c-R_{c^0}$. The exact change of the joint square is

$$
\begin{split}
 \mathcal B_h(R_c+W)-\mathcal B_h(R_{c^0}+W)
 ={}&\frac{h\beta}{N}\sum_x\mathbb E[
 (-c_d^2-2c_d/h)\operatorname{Re}P^0_{x,d-1}
 +(-c_d^2+2c_d/h)\operatorname{Re}P^0_{x,d}]\\
 &+\frac hN\sum_{x,j\ne s}\mathbb E a_{xjd}
          -\frac{2h}{N}\mathbb E[W(\delta_\mu\Delta R)] .
\end{split}                                                              \tag{14}
$$

Indeed (13) subtracts on the same law, so $H(h)$ and $(\delta_\mu W)^2$ cancel, and $J_R-J_{R_{c^0}}=\delta_\mu\Delta R$. By the one-plaquette bound $1-\mathbb E\operatorname{Re}P^0=O(\beta^{-1})$, the first line is $-2h\beta c_d^2+O(hc_d^2+|c_d|)$. The rectangle prices the second-line contact by (11). For the ramp alone (14) prices the full change, including correlations. For the dressed field the last, signed, response correlation remains. The order-$\beta$ change here compares two profiles at one height. Equation (18) gives the signed difference between heights.

**PROVED (full ramp square).** Use (1) in the twist direction $s$. The crossing links on the bottom are now all $g=e^{\theta X}$. This inserts the unitary action of that same boundary rotation in each spatial transfer step. This action preserves the transverse wall pins, commutes with $K,M,P$, and hence commutes with $T$. Thus $k_h(\theta,1)$ is a constant times $\operatorname{Tr}[T^n U(g)^n]$, up to the convention $g\leftrightarrow g^{-1}$. Positivity of $T^n$ bounds its absolute value by the untwisted trace. Consequently $H(h)\ge0$ and (13) yields $0\le\mathcal B_h(R_c)\le\beta+C_\gamma h^3$. This is an interacting full-square bound, too large for the order-one comparison.

## One cut-moving field and its exact finite Gaussian margin

**PROVED (Gaussian calculation).** Use the Fourier grid $p_i=2\pi k_i/n$, $0\le k_i<n$, of the same torus at both heights. Work with one colour at a time and rescale the normal coordinates by $\sqrt\beta$. The temporal frame has a free terminal transporter $T_x$, with framed terminal links $T_xT_{x+i}^{-1}$. Use the local chart $T_x=\exp(\phi_x)g$, $\sum_x\phi_x=0$, before rescaling. The mean-zero constraint selects a transverse slice and removes the common right factor $g$. Lower-wall link tangents vanish. At momentum $p$, put $b_i=1-e^{ip_i}$ and $u=b^*b=\sum_i|b_i|^2$. The one-colour Gaussian energy is half the sum of squared temporal differences and squared spatial curls. The endpoint tangent is $a_i(h)=b_i\phi$. Subtract $(t/h)b_i\phi$ from the internal tangent $a_i(t)$ and call the result $v_i(t)$. Its time-difference cross term telescopes between zero ends, and the curl of $b\phi$ vanishes. Thus the wall has precision $u/h$. In the normalized Dirichlet sine mode $k=1,\ldots,h-1$, the longitudinal precision of $v$ is $\lambda_k=4\sin^2(\pi k/2h)$ and the transverse precision is $\lambda_k+u$. At $p=0$ remove only $\phi$ and keep *all three* Dirichlet spatial components.

Here are explicit evaluation rows $Y_{i,t}$ for $a_i(t)$ on white one-colour coordinates. Let $\Pi_L=bb^*/u,\ \Pi_T=I-\Pi_L$ at $u>0$, and use $\Pi_L=0$ at zero. The three columns at time mode $k$ are row $i$ of

$$
 \sqrt{2/h}\sin(\pi kt/h)
 \left(\frac{\Pi_L}{\sqrt{\lambda_k}}+
       \frac{\Pi_T}{\sqrt{\lambda_k+u}}\right).
$$

Let $w$ denote the row evaluating $\phi$, supported on the wall column with entry $\sqrt{h/u}$ when present. Add $(t/h)b_i w$ to $Y_{i,t}$. This also checks the scaling of (7) by another route. At $p\ne0$, undoing the interpolation makes the longitudinal covariance of $a(t),a(t')$ exactly $\min(t,t')$ because the Dirichlet covariance $\min(t,t')-tt'/h$ gains $tt'/h$ from the free wall. The transverse covariance is the massive Dirichlet inverse, bounded on the diagonal by $t(1-t/h)$ by positive matrix order. At $p=0$ the diagonal is just $t(1-t/h)$. The three-colour Gaussian rectangle second moment is therefore at most $3t$ in rescaled units.

For rows $l,e$ set $[l,e]=l^*e-e^*l$. For definiteness $X=e_3$. At each $p$ define anti-Hermitian matrices $S,O$ and rows $\ell_{jt},e_{jt}$ by

$$
\begin{split}
 e_{jt}&=Y_{j,t},\qquad \ell_{jt}=b_jY_{s,t}+e^{ip_s}Y_{j,t},\\
 S&=h^{-1}\left(\sum_{t=0}^{h-1}[Y_{s,t},Y_{s,t+1}]
                             -[w,e^{ip_s}w]\right),\\
 O&=2\sum_{t=1}^{h-1}c_t\sum_{j\ne s}[\ell_{jt},e_{jt}],\qquad L_*=O+S .
\end{split}                                                               \tag{15}
$$

For the derivation, expand $\operatorname{Im}(B_s(t)B_s(t+1)^{-1})$ to second order. Its linear part telescopes after summing $t,x$, and the remaining internal cross product enters with sign $+1/h$ in $J_R$. At the terminal link $\operatorname{Im}(e^{\phi_x}e^{-\phi_{x+s}})$ has quadratic term $-\phi_x\times\phi_{x+s}$, giving the minus wall bracket in (15). In the spatial score, the three-edge first-order tangent is $b_jY_s+e^{ip_s}Y_j$. For two white real colours $y^1,y^2$, each signed cross product is the bilinear form $(y^1)^T[l,e]y^2$ in real coordinates. These observations give the full score $Q=(y^1)^T L_* y^2$ with Fourier symbol (15), and $\operatorname{Var}Q=\sum_p\|O+S\|_{\rm HS}^2$ by independence of the two colours. Quaternion multiplication in the *direct* term gives a temporal loss of half the three-colour squared difference and two perpendicular colours in the spatial contact. Consequently the Gaussian coefficient of the stiffness is

$$
 F_h=\frac1N\sum_p\left\{
 -\frac{3}{2h}\sum_t\|Y_{s,t+1}-Y_{s,t}\|^2
 +8h\sum_{t,j\ne s} c_t^2\,\operatorname{Re}(\ell_{jt}e_{jt}^*)
 -h\|O+S\|_{\rm HS}^2\right\}.                                           \tag{16}
$$

The mixed term in the last square is $2\operatorname{Re}\operatorname{Tr}(O^*S)$. This derivation uses no numerical determinant and no fitted shape constant.

**PROVED (choice of field).** Use the ramp plus the filtered linear response with $m=4h$. On white coordinates let $r$ be diagonal with entry

$$
 r_m(z)=\left(\frac{\sin(m\arcsin\sqrt{z/16})}{m\sqrt{z/16}}\right)^2,
 \quad r_m(0)=1,
$$

at $z=\lambda_k+u$ on a sine block and $z=u$ on the wall. The response velocities on colours 1 and 2 in real coordinates are $(I-r)L_* y^2/2$ and $(I-r)L_*^T y^1/2$, and the neutral velocity vanishes. Its ordinary Gaussian divergence is zero. Contract the two velocities against minus the white coordinates and add $Q$. The resulting bilinear matrix is $(rL_*+L_*r)/2$, so the exact **joint-square price** at Gaussian order is

$$
 E_h=\frac hN\sum_p\sum_{\alpha,\nu}
       \left(\frac{r_\alpha+r_\nu}{2}\right)^2
       |O_{\alpha\nu}(p)+S_{\alpha\nu}(p)|^2.                             \tag{17}
$$

This fixes the trial. The sharp spatial cutoff of the wall dipole in the separate Schur trial has a different price. **CITED** for that other construction, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slab-fable.md`, lines 100–149.

For specificity the nonlinear field in (13) can be taken as follows. Return the white-coordinate map to the $v,\phi$ coordinates. Its one-colour Green multiplier before the score is $T=(I-r)G$ with $G$ the covariance in those coordinates. On a sine block it is $(1-r_m(\lambda+u))(I+bb^*/\lambda)/(\lambda+u)$, and on the wall it is $h(1-r_m(u))/u$. The quotient $(1-r_m(z))/z$ is a polynomial since $\sin^2(mv)=(1-\cos(2mv))/2$. The stencils are finite. For a row based at $x$, input $v_i(y,t)$ as $\operatorname{Im}B_i(y,t)-(t/h)\operatorname{Im}(T_yT_{y+i}^{-1})$. Input each wall combination $\sum_y k_{xy}\phi_y$ as $\sum_y k_{xy}\operatorname{Im}(T_yT_x^{-1})$. Each such row sums to zero by the gradients and the antisymmetric endpoint difference in (15). Use the two-colour rotation above, equivalently a cross product with $X$. If the resulting velocities are $v'_i,\phi'$, assign left velocity $\phi'_x$ to $T_x$, and $v'_i(x,t)+(t/h)(\phi'_x-\phi'_{x+i})$ to $B_i(x,t)$. These globally smooth functions have the specified differential at every point of the common flat orbit. The framed variables are an exact Haar coordinate change after integrating redundant interior frames. The lift to free links can keep the internal temporal frames fixed. This realizes one field $W$ in the original law and fixes its nonlinear continuation. The covariance and price here use the finite-range filter of `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md`, lines 66–93 (CITED for the filter design).

**PROVED (coarse interacting price for the whole dressed field).** The following bounds preserve the volume normalization even for the off-site terms involving $W$. On $2\le h\le\beta^\gamma,\ n\ge4h$,

$$
 \frac hN|\mathbb E[J_R\,\delta_\mu W]|\le C_\gamma h^{10},\qquad
 \frac hN\mathbb E[(\delta_\mu W)^2]\le C_\gamma h^{20},\qquad
 0\le\mathcal B_h(R_c+W)\le\beta+C_\gamma h^{20}.                        \tag{17a}
$$

Bounding the absolute terms loses the cancellation in (13) that gives the Gaussian price (17).

Here are volume-independent stencil bounds establishing (17a). In unwhitened $(v,\phi)$ coordinates the evaluation map to the stack $a(t)=v(t)+(t/h)b\phi$ has operator norm at most $C\sqrt h$ at every $p$. Thus the unwhitened score matrix has norm at most $Ch$ by the two brackets in (15) and the bounded spatial shifts. The sine-block multiplier $T$ has norm $O(h^2)$ by the lowest Dirichlet eigenvalue. The wall norm is $O(h^3)$ because $r_m$ is the squared modulus of the average of $e^{2ikv}$ for $0\le k<m$, $v=\arcsin\sqrt{u/16}$. This gives $1-r_m(u)\le Cm^2u$ by $1-\cos v\le v^2/2$. Thus each response row has $\ell^2$ norm at most $Ch^4$, also in ordinary time coordinates by unitarity of the sine transform. The polynomial formula for $T$ gives spatial radius $O(h)$. With only $O(h^4)$ input components in a row, the $\ell^1$ norm is at most $Ch^6$. The output combination giving a framed link velocity uses at most three such rows.

The proof of (7) includes $t=h$ when both crossing links are fixed. In that case the rectangle is $T_xT_{x+i}^{-1}$. Every transporter difference in the stencil is a product of at most $Ch$ such terminal links, with orientations. The triangle inequality along this *spatial stencil*, now using the time-rectangle estimate, gives $\|w_\ell\|_p\le C_{p,\gamma} h^{15/2}/\sqrt\beta$ for every component of the actual group velocity. Each first or second group derivative of a velocity is bounded in supremum norm by $Ch^6$, since its defining summands are imaginary parts of products of at most two primitive $B,T$ variables. Only $O(h^4)$ other primitive variables occur in a row.

Each group gradient of $A_0$ has $L^2$ norm at most $C\sqrt\beta$ by the one-plaquette bound. Each row of its group Hessian has $O(1)$ nonzero entries bounded by $C\beta$, including the terminal time plaquettes containing $T$. Also $\|\partial_\ell J_R\|_2\le C_\gamma\sqrt{\beta h}$. In the spatial commutator a derivative leaves an imaginary factor bounded in $L^2$ by $C_\gamma\sqrt{h/\beta}$. In the temporal sum the identity pieces of the two incidence derivatives cancel at an internal link. The remainders are bounded by the chords of its incident plaquettes. At a terminal $T_x$ the incoming and outgoing spatial incidences cancel at identity. Adjoint rotation in the derivative adds at most a constant times the chord of the incident terminal framed link. All these estimates follow by differentiating the products in $J_R$.

Now $\mathbb E[J_R\delta W]=-\mathbb E[WJ_R]$. Contracting the two $L^2$ bounds over $O(hN)$ primitive variables gives the first inequality in (17a). In $\mathbb E[(\delta W)^2]=-\mathbb E[W(\operatorname{div}W+WA_0)]$, differentiating a velocity in the divergence costs at most $Ch^6$ in second derivatives, multiplied by one velocity. Differentiating a velocity in $WA_0$ costs its first derivative times one velocity and one action force. There are at most $Ch^5N$ pairs in each sum. After multiplication by $h/N$ both are bounded by $C_\gamma h^{6+6+15/2}\le C_\gamma h^{20}$, using Cauchy–Schwarz and $\beta\ge1$. The action-Hessian term has only $ChN$ pairs with two velocities, giving $C_\gamma h^{17}$ after normalization. This proves the second inequality. Expand the **same** square with its twice-covariance and use the ramp bound following (14) to obtain the last inequality. Volume uniformity at this precision gives no order-one bound on the interacting difference from $E_h$.

**PROVED (signed gain and remaining error).** For each fixed box, $H(h)=\beta+F_h+O_{h,n}(\beta^{-1})$, $U_\beta(h)=\beta+F_h+E_h+O_{h,n}(\beta^{-1})$. To justify this, use a fixed tubular chart about the zero-action orbit. Vanishing temporal plaquette deficits force $B_i(t)=1$ and then $T_x$ constant. The positive normal precisions derived above give quadratic domination near the orbit, and compactness gives a positive action gap outside the tube. The ramp score starts in degree two after the temporal telescope, the direct term has a constant and then degree two, and $W$ vanishes on the orbit. In $\sqrt\beta$-rescaled coordinates the first correction to the even leading integrands is odd (including the density expansion). A smaller fixed tube and Gaussian domination bound the integrated Taylor remainders at fixed dimension, giving the orders quoted. The constants in this step depend on $h,n$.

Define $\epsilon_h=U_\beta(h)-\beta-F_h-E_h$ and $b_h=\mathcal B_h(R_c+W)-E_h$. The certified signed comparison and its exact Gaussian margin on the specified geometry are

$$
\begin{split}
 H(d)-U_\beta(h)&=F_d-F_h-E_h
                    -\underbrace{(\epsilon_h-\epsilon_d+b_d)}_{\text{interacting error}},\\
 M_{d,h,n}&=F_d(n)-F_h(n)-E_h(n)-\tfrac23 g_1\log(h/d),\qquad h=2d .
\end{split}                                                               \tag{18}
$$

Equations (15)–(17) make $M_{d,h,n}$ an exact finite expression. The true decrement adds $\mathcal B_h\ge0$ to the first line. In the next comparison $h\to2h$, $b_h$ now enters the error with a plus sign. The same middle height whose ceiling sufficed needs a floor. Equivalently the sufficient error bound at one step is $\epsilon_h-[H(d)-\beta-F_d]< M_{d,h,n}$. A uniform coefficient strictly above $2g_1/3$ requires a common positive slack in this inequality over the proposed doublings. Dropping the child residual or pricing the orbital and spin variances separately can change even the sign at small margins. Equations (11)–(12) control the indicated pieces of this error. Neither the mixed expectations at Gaussian accuracy nor the connected sum in the child joint square has been bounded uniformly by $M_{d,h,n}$.

More explicitly, assign the terms of $J_R+\delta_\mu W$ to their spatial base sites and center each density $q_x$. Translation invariance gives

$$
                         b_d=d\sum_{y\in(\mathbb Z/n)^3}
                               \operatorname{Cov}_\beta(q_0,q_y)-E_d.       \tag{18a}
$$

Integration by parts in (13) writes the other errors $\epsilon_h,\epsilon_d$ using the local density of $\mathcal A_c-2WJ_R-W\delta_\mu W$. A uniform comparison of its signed expectations and the connected sum (18a) to the Gaussian values would price the interacting step. Equation (12) compares a nonlinear vertex with its quadratic part **under the Wilson law**. Replacing that quadratic part and its mixed correlations by Gaussian expectations is a further estimate.

## Geometry of the margin

**CHECKED (row author, floating point).** Both comparisons in each pair below use a single fixed spatial torus. Equation (18) is the exact answer at Gaussian order. Numbers in the last column are stiffness units left for the signed interacting error, rounded for comparison.

| $n$ | Step | $F_d-F_h$ | Parent square $E_h$ | Paid gain | Margin $M_{d,h,n}$ |
|---:|:---:|---:|---:|---:|---:|
| 16 | $1\to2$ | 0.375923 | 0.036489 | 0.339435 | 0.167760 |
| 16 | $2\to4$ | 0.310830 | 0.011204 | 0.299626 | 0.127951 |
| 32 | $2\to4$ | 0.327680 | 0.036682 | 0.290998 | 0.119323 |
| 32 | $4\to8$ | 0.271672 | 0.011238 | 0.260434 | 0.088760 |
| 64 | $4\to8$ | 0.288411 | 0.036740 | 0.251671 | 0.079997 |
| 64 | $8\to16$ | 0.248238 | 0.011192 | 0.237046 | 0.065371 |
| 16 | $8\to16$, cube control | −0.004415 | 0.001033 | −0.005448 | −0.177123 |

For $n=64,h=16$ the twice-covariance in the *unfiltered* square is $+4.859637$ and is subtracted in (16). Its magnitude exceeds the margin by more than an order of magnitude. The script forms the combined square before summation. **CHECKED** against the stored background-gauge trace for $F$ and the independent precision-derivative calculation for the filter at common boxes. The present implementation uses ordered chord products for the insertions and a longitudinal/transverse Dirichlet bridge for their covariance. **CITED** for comparison data, `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-slabkernel/gauge-results.jsonl`, lines 17–20 and 24–27, and `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-slabkernel/mode-results.jsonl`, lines 13–16 and 20–22.

**PROVED (limiting price from the finite response).** The following also specifies the exact margin as the wide geometry varies, without fitting a difference of large seagull terms. Set $P=hp,\ r=|P|,\ t_k=\pi k,\ s_k^2=t_k^2+r^2,\ R_k=\operatorname{sinc}^2(s_k)$ for the filter $m=4h$, with $\operatorname{sinc} v=\sin(v)/v$ continued at zero. Put $R_0=\operatorname{sinc}^2 r$ and $R_{kl}=(R_k+R_l)/2$. Write $f_k(y)=\sqrt2\sin(\pi k y)$,
$X_{kl}=\int_0^1(1-y)f_k f_l\,dy$, $Z_k=\int_0^1 y(1-y) f_k\,dy$. Define the angularly averaged density

$$
 \begin{split}
 k_4(r)={4R_0^2\over3r^2}
 +4r^2\left[
 {8\over3}\sum_{k,l\ge1}{R_{kl}^2X_{kl}^2\over s_k^2s_l^2}
 +{4\over3}\sum_{k,l\ge1}{R_{kl}^2X_{kl}^2\over t_k^2s_l^2}
 +{4\over3}\sum_{k\ge1}{R_{0k}^2Z_k^2\over s_k^2}
 \right].
 \end{split}                                                              \tag{19}
$$

For $n/h\to\rho$ with $h\to\infty$, the limiting cost $E(4,\rho)$ is $\rho^{-3}\sum_{v\ne0}k_4(2\pi|v|/\rho)$ at finite $\rho>0$, and $(2\pi^2)^{-1}\int_0^\infty r^2 k_4(r)\,dr$ at $\rho=\infty$.

To verify (19) from (15), divide $Y$ by $\sqrt h$. Its sine columns tend to $f_k$ times the longitudinal or transverse projectors divided by $t_k$ or $s_k$, and the wall column tends to $-iy\hat P$. In $h^{-1}O$ the curl difference gives, up to an overall sign, the imaginary matrix $2ir(2\hat P_s I-\hat P e_s^T-e_s\hat P^T)$ between these columns, integrated with $1-y$. Its longitudinal diagonal vanishes. The two transverse diagonals have coefficient $2\hat P_s$, and one longitudinal/transverse pair has coefficient of magnitude $\sqrt{1-\hat P_s^2}$. Squaring both orders of that pair, the two transverse diagonals and the wall/transverse pair gives the three sums in (19) since the spherical average of $\hat P_s^2$ is $1/3$. Cubic permutation gives the same average on every complete lattice orbit. The internal temporal insertion divided by $h$ vanishes. The wall bracket divided by $h$ has magnitude $2|P_s|/r^2$ and occupies the wall diagonal alone. This accounts for the first term of (19).

For convergence, the stacked evaluation has Hilbert–Schmidt norm $O(h)$ since $\sum_{k<h}\lambda_k^{-1}\le Ch^2$ by the sine chord bound and the wall column has squared norm at most $Ch^2$. Both a flat curl and a temporal difference applied to it have operator norm at most one by the Gaussian energy. In the orbital bracket replace $\ell$ by $\ell-e$, exactly a curl. In the internal temporal bracket replace $Y_{t+1}$ by $Y_{t+1}-Y_t$. This bounds the orbital matrix by $Ch$, the internal spin matrix by $C$, and the wall bracket separately by $C/\sqrt u$ in Hilbert–Schmidt norm. All filter entries are bounded by $\min(1,1/(h^2u))$. Thus on the centered $P$-grid the squared rescaled matrix has integrable envelope $C(1+r^{-2})\min(1,r^{-4})$. The omitted $p=0$ wall and the $O(1)$ internal spin term at zero give vanishing normalized cost. Shell counting controls both tails of the Riemann sums. On a compact annulus, in the time norm with mesh $1/h$, the columns of $Y/\sqrt h$ have squared-norm tails bounded by $C\sum_{k>K}k^{-2}$. The scaled spatial curl has bounded multiplier there. These estimates justify taking the limit in the squared matrices.

In the density limit the endpoint part of (19) integrates to $2/(9\pi)$ since $\int_0^\infty\operatorname{sinc}^4 r\,dr=\pi/3$ by Parseval for the convolution of two uniform interval densities. The other three positive sums are also paid. Taking the supplied $g_1=11/(3\pi^2)$ and the density limit of the unfiltered determinant, the **exact wide Gaussian margin** is

$$
 \tfrac13 g_1\log2-\frac{1}{2\pi^2}\int_0^\infty r^2 k_4(r)\,dr .         \tag{20}
$$

At fixed aspect it is instead $\tfrac13 g_1\log2+\Phi(2\rho)-\Phi(\rho)-E(4,\rho)$, where $\Phi(\rho)=\lim[F_h(n)-F_h(\infty)]$. This follows directly by substituting the definition in (18). In particular neither the density-limit price nor a fraction measured on an aspect-changing pair should be used for $n=4h$.

**CITED (determinant limits and shape obstruction).** The proof of the existence of $\Phi$ and of $F_h(\infty)+g_1\log h\to C_\infty$ is in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md`, lines 225–254. Its bounds (16a)–(16c), lines 265–333, bound the wide price above by $2/(9\pi)+1/128$, and the *unfiltered* cube-ending gain above by $13/80<(2/3)g_1\log2$ in the limit. The source's numerical integrations, lines 399–421, give a guide of about $0.01334$ for (20) and about $0.0396$ at $\rho=4$. Equations (15)–(19) independently set this row's finite margin and the filter cost. The sign obstruction at the cube is already visible in the independently computed final line of the finite table.

**PROVED (conditional shape accounting).** At fixed $n$ define the finite offset $\Sigma_h(n)=F_h(n)+g_1\log h$. The identity $F_d-F_h=g_1\log(h/d)+\Sigma_d-\Sigma_h$ makes the offset telescope exactly between the first and last heights. In the fixed-aspect limit the signed shape terms $\Phi(n/d)-\Phi(n/h)$ telescope as well. Field costs $E_h$ and interacting errors still have to be paid. Alternatively use one terminal dilation of ratio $b$ ending at $h=n$. If $|F_h(n)+g_1\log h|\le C_W$, $E_h\le C_4$ on $n\ge h$, and the signed error in (18) for that fused step is bounded above by $L$, its certified gain is at least $g_1\log b-2C_W-C_4-L$. Thus $(g_1-\kappa)\log b>2C_W+C_4+L$ suffices for a terminal gain of $\kappa\log b$, assuming the whole step is in the controlled interacting range. The two uniform Gaussian envelopes are given in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md`, lines 95–116 and 179–188 (CITED). A bound on $L$ has not been proved. This row yields no signed interacting recurrence.

## Verification record

**CHECKED (row author).** Nine values of $F_h$ in the four runs matched the stored background-gauge calculation to within $4.1\times10^{-13}$. Six overlapping filtered prices matched the stored precision-derivative calculation to within $1.5\times10^{-16}$. In the run directory, `python3 gaussian_margin.py 64 4 8 16` reproduces the third pair in the table with positive niceness and the environment settings `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1`. The script requires Python 3.12 or newer and NumPy.

**CHECKED (row author).** The Gaussian evaluator and four complete JSONL runs are in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteg-framerect/` (`gaussian_margin.py`, `gaussian-n16.jsonl`, `gaussian-n32.jsonl`, `gaussian-n64.jsonl`, `gaussian-cube.jsonl`). The runs used inherited niceness 15, one BLAS thread and less than 40 MiB peak RSS per process. No interacting simulation was used. No finite numerical evaluation is a premise of the proofs. No Lean job was required or run, so there is no axiom output. No independent reviewer has checked the new midpoint argument. Lüscher established positivity of the Wilson transfer operator. Equation (1) gives the construction with the physical walls fixed. [Lüscher, 1977](https://doi.org/10.1007/BF01614090)

RESULT: PROVED the interacting rectangle bound, all fixed higher moments and a uniform leading upper constant 3 for every fixed $0<\gamma<1$, with an explicit $4e+4$ second-moment constant at $\gamma=1/3$. The estimates survive the sewn pin average and price the direct and diagonal cut terms. FAILED to prove an interacting signed decrement. The first unproved step for this field is a uniform bound on $\epsilon_h-\epsilon_d+b_d$ below the finite Gaussian margin (18), including the mixed response, the far-wall score and the spatially summed child residual.
