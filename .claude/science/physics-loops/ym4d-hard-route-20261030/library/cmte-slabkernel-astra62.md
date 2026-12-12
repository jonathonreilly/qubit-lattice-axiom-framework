# Row 2212 · Gaussian response of a periodic one-wall slab

Source revision `0c5dda853f69defd5edc4ea7cfe7d9d3fe6cd941`. This note records an author calculation. The observable is the curvature at zero twist with the bottom spatial links fixed to the identity and the top spatial links twisted in one direction. Lengths below are in lattice units unless specified. The lane directory is `.claude/science/physics-loops/ym4d-hard-route-20261030`. Row references identify files in its `library/` directory.

**PROVED (Gaussian order).** A field of spatial radius at most $4h+6$ retains at least $1-[2/(9\pi)+1/128]/(g_1\log2)$, about **69.5%**, in the wide doubling limit $h=2d\to\infty,\ n/h\to\infty$. Its cumulative logarithmic fraction on $n\ge h$ is **1**. A doubling ending at a cube misses two thirds even with the optimal unrestricted field, by (16c). At fixed spatial side, the physical constant modes eventually reverse the step. Equations (5), (12) and (14a) give the finite cost, finite fraction and limiting wide cost. Equation (21) is the open interacting estimate.

## The finite Wilson quadratic form

**PROVED (author, Gaussian order).** Write $h=d$ or $h=bd$, $N=n^3$, $s=1$, $D=\operatorname{ad}H$, with $H$ a unit imaginary quaternion. Use the normalized Wilson action $\beta\sum_p(1-\operatorname{Re}U_p)$. Root temporal gauge at the *moving* wall $t=h$. Successive Haar changes set the open time lines to identity in this frame. The other spatial wall becomes $W_x W_{x+i}^{-1}$, with one Haar time-line product $W_x$ per spatial site. Its common right factor is an exact symmetry at every source. Locally write $W_x=\exp(\phi_x)g$, $\sum_x\phi_x=0$, and integrate $g$ with Haar measure. These coordinates are regular near the flat orbit by the inverse function theorem. The orbit factor and leading Haar density are independent of the twist. This removes exactly three real constant coordinates. Every spatial momentum plane contributes.

Put $f_t=t/h,\ l_t=1-f_t,\ B_i(t)=\exp(\delta_{is}f_t\theta H)$.
Interior spatial links in the temporal frame are $\exp(Y_i)B_i$, where to first order

$$
 Y_i(t)=v_i(t)+l_t(1-T_i)\phi,\qquad v_i(0)=v_i(h)=0 ,
 \qquad T_i u(x)=u(x+i).
$$

One can use $l_t\log(W_xW_{x+i}^{-1})$ for the second term in the nonlinear chart. The force on every interior spatial link at the affine background is zero. On the fixed wall the first-order force paired with a gradient sums to zero. In particular the saddle is stationary on the integration domain for each sufficiently small source. The flat orbit is its only zero-action orbit at zero source. Its normal Hessian is positive as shown below. Compactness, continuity and the implicit function theorem then justify the fixed-box saddle expansion near zero. These arguments give box-dependent constants.

With unweighted real spatial inner product (sum over sites and colours), let $\nabla_i^B=\operatorname{Ad}_{B_i}T_i-I,\ e=\theta/h,\ c_i=\cos(\delta_{is}e)$. The precision $A_\theta$, in variables $x=(v,\phi)$, is defined by

$$
\begin{split}
(x,A_\theta x)={}&\sum_{t=0}^{h-1}\sum_i c_i\|Y_i(t+1)-Y_i(t)\|^2\\
&+\sum_{t=1}^{h-1}\sum_{i<j}\|\nabla_i^B Y_j(t)-\nabla_j^B Y_i(t)\|^2\\
&-\sin e\sum_{t=0}^{h-1}(D Y_s(t),Y_s(t+1))
+\sin e\, (D\phi,T_s\phi). \tag{1}
\end{split}
$$

Orient the time plaquette as the trace of $U_i(t+1)U_i(t)^{-1}$. Cyclicity gives the word $\exp(-Y_t)\exp(Y_{t+1})\exp(\delta_{is} eH)$. Its quadratic action has the direct cosine term and the bracket $-\sin(e)(D Y_t,Y_{t+1})/2$ in direction $s$, by multiplying the two exponentials to second order. The linear terms telescope to $-\sin(e)\sum_x(H,Y_s(0,x))$. At that end $\log(\exp\phi_x\exp(-\phi_{x+s}))=\phi_x-\phi_{x+s}-[\phi_x,\phi_{x+s}]/2+O(\phi^3)$. This gives the last term in (1). The spatial plaquettes have unit background holonomy, so only their linearized covariant curl squared enters. The factor $1/2$ multiplying (1) in the action applies to all four terms. Tangent measure in these coordinates has source-independent density at the saddle.

**PROVED (mode inverse).** Use every $p_i=2\pi k_i/n,\ 0\le k_i<n$. Set $a_i=e^{ip_i}-1,\ u=a^*a$. The normalized sine modes of $v$ have $1\le j<h,\ \lambda_j=4\sin^2(\pi j/(2h))$. At $\theta=0$ the temporal cross between $v$ and the interpolation vanishes by telescoping. The spatial curl of $a\phi$ vanishes. The Hessian blocks and their inverses are

$$
 A_j=(\lambda_j+u)I-aa^*,\quad
 G_j=\frac{I+aa^*/\lambda_j}{\lambda_j+u},\qquad
 A_\phi=u/h,\quad G_\phi=h/u\quad (u>0). \tag{2}
$$

Multiplying the two spatial matrices proves the inverse using $(aa^*)^2=u\,aa^*$. At $p=0$ all the $v$ modes in (2) remain. Only the constant Fourier coefficient of $\phi$ is quotiented out. The $j=0$ temporal/holonomy degrees of freedom at all $p\ne0$ are present as $\phi$. Temporal gauge leaves a positive normal Gaussian on these coordinates. For a charged component with $D=iq,\ q=\pm2$, the covariant difference in (1) has symbol $e^{i(p_i+q f_t\theta\delta_{is})}-1$. Include $q=0$ as well, using the real trace or the sum over all complexified charges and all momenta on the original grid. The full unit-spacing Brillouin zone and Wilson action give one common ultraviolet regulator.

**PROVED (net curvature and direction).** Write $G=A_0^{-1},\ B=A'_0,\ C=A''_0$. The one-loop term $F_h$ in $H_{\rm 1w}(h)=\beta+F_h+O_{h,n}(\beta^{-1})$ is

$$
 F_h=\frac{h}{2N}\operatorname{Tr}(GC-GBGB). \tag{3}
$$

This follows by two derivatives of the real half log determinant. The derivative of the metric factor at the saddle is zero in the chart above. Finite-box differentiable Laplace expansion follows by rescaling the normal coordinates, Taylor expanding in a fixed small ball with a Gaussian majorant, and using the positive action gap on its complement. The first odd term integrates to zero. The classical curvature is exactly $\beta$. Write $B=O+S$, the spatial curl derivative and the two sine terms in (1). Thus the subtracted trace contains $2\operatorname{Tr}(GOGS)$ with its sign. $C$ includes the Wilson cosine contact.

For the centred Gaussian let $J=-x^TBx/2$ (log-density score in the harmonic lift) and $\delta V=\operatorname{div}V-(A_0x,V)$. Integration by parts gives $\mathbb E\delta V=0$ and $\mathbb E[J\delta V]=-\mathbb E[VJ]$, with $VJ$ the directional derivative. The excess of the variational upper bound over (3) is exactly

$$
 {\cal E}_h(V)=\frac hN\,\mathbb E[(J-\mathbb E J+\delta V)^2]. \tag{4}
$$

For $V=Mx$, put $L=B+2\operatorname{sym}(A_0 M)$. Wick contraction gives ${\cal E}_h=h\,\operatorname{Tr}(GLGL)/(2N)$, where the trace of $M$ centres the square. $M_*=-GB/2$ gives zero excess, with no locality guarantee. The finite gain bounded from below by the parent trial is computed from $H^{\rm Gauss}(d)-U^{\rm Gauss}(bd)=F_d-F_{bd}-{\cal E}_{bd}$. Subtracting two trial upper bounds would add an unearned child error.

**CITED (checked by row 2082).** At fixed $n$, sewing uses the *same* $d$-kernel on the moving side and the return kernel of height $(b-1)d$. The cut measure is proportional to their product with the spatial weight of the cut counted once. Independent source-wall conjugation kills the first derivative at every far slice. Thus the exact gain is $d[u_d(1)-b\,\mathbb E_Pu_d(z)]/N$. Differentiating both slab masses gives (3) at their respective heights at Gaussian order. The subtracted expectation is the curvature of the parent mass. [Row 2078, lines 132–156](gap-p4-band-carbon.md#L132) [Row 2082, lines 18–50](gap-p4-band-carbon-check-astra62.md#L18) [Row 2067, lines 63–73](gap-p4-slab-astra62.md#L63) [Row 2090, lines 99–105](gap-h1w-var-astra62.md#L99)

The ordinary wall score at fixed interior links is $J_{\rm wall}=\partial_\theta\log w_\theta|_0$. A change of variables by the harmonic lift has first velocity $V_{\rm ramp}$. Differentiating its density and its Jacobian gives $J_{\rm lift}=J_{\rm wall}+\delta V_{\rm ramp}$. Therefore (4) is equally the square of $J_{\rm wall}-\mathbb E J_{\rm wall}+\delta(V_{\rm ramp}+V)$ on the original interior links. In the lifted coordinates the order-$\sqrt\beta$ terms have already cancelled and $J$ in (4) is the order-one part of $J_{\rm lift}$.

The joint Gaussian matrix at the sewn cut can also be read directly from (1). On the parent $h=bd$, let $z=Y(h-d)$ be the tangential cut displacement from its affine trace in the transported frame, and use $y=(Y(t):0<t<h,\ t\ne h-d;\ \phi)$ for the other variables. This triangular substitution has unit determinant. Retain all four blocks of its precision $K$. The cut precision and scalar factor after integrating $y$ are $K_{zz}-K_{zy}K_{yy}^{-1}K_{yz}$ and $(\det K_{yy})^{-1/2}$. Integrating the remaining $z$ gives $(\det A_\theta)^{-1/2}$ up to a source-independent factor, by ordinary block elimination. The actual transfer kernel uses an untransported cut and integrates its gauge frames. Its score at a fixed cut is defined with that cut held fixed. The shifted, transported $z$ here computes the joint mass. Differentiating its scalar factor alone would miss the derivative of the cut determinant. The child in (12) is the separate pinned stiffness from (1) at $h=d$.

## A trial with compact spatial support

**PROVED (author).** Take the following real linear field in the physical coordinates of (1). For an integer $m\ge2$, put

$$
 r_m(z)=\left({\sin(m\arcsin\sqrt{z/16})\over m\sqrt{z/16}}\right)^2,\quad
 r_m(0)=1,\qquad Q_m(z)={1-r_m(z)\over z}.
$$

Continue $Q_m$ at zero by its polynomial value. For $m=1$ take $Q_1=0$. The identity $\sin^2(mw)=(1-T_m(\cos(2w)))/2$ shows that $r_m$ is a polynomial of degree $m-1$ and $Q_m$ has degree at most $m-2$. The geometric sum for $\sin(mw)/\sin w$ gives

$$
 0\le r_m(z)\le\min(1,16/(m^2z)),\qquad 0<z\le16 .
$$

Replace $G_j$ in (2) by $T_j=Q_m(\lambda_j+u)(I+aa^*/\lambda_j)$ and $G_\phi$ by $T_\phi=hQ_m(u)$. Use $M=-TB/2$. Only the temporal interval is inverted exactly. Each power of $u$ takes one spatial nearest-neighbour step, $aa^*$ takes at most two, and the products in $B$ take at most four by (1). Hence spatial taxicab radius $m+4$ suffices in $(v,\phi)$. Two extra steps allow for the endpoint links in the coordinate and velocity transformations. The total time span is at most $h$. For $m=\lceil Ah\rceil$, the move has range comparable to $h$, including on tori much wider than that range. Bauerschmidt also obtains finite support from propagation properties of polynomials in a lattice operator. The displayed identities give the filter used here. [Bauerschmidt](https://arxiv.org/abs/1206.2212)

The linear field is realizable as the linearization of a covariant move on free links. In the moving-wall frame use internal spatial links and the endpoint products $W_xW_{x+i}^{-1}$ to compute $v$ to first order. Every occurrence of an input $\phi$ in $B$ kills constants because gradients supply the interpolation and the Hermitian part of the endpoint bracket is proportional to $\sin p_s$. Thus each such finite stencil is a sum of differences $\phi_y-\phi_x$, realized by the imaginary part of $W_yW_x^{-1}$. In a general wall frame use boundary parallel transport along the same finite paths. Transport the output velocities from the moving wall along the time lines. Realize $\dot\phi_x$ by a left velocity on the last free temporal transporter at the fixed end, adjusting internal spatial velocities for $\dot v_i+l_t(1-T_i)\dot\phi$. Link by link these are the differentials of the triangular temporal change of coordinates above. The linearized output $\dot\phi$ has zero spatial mean, since the $\phi$-row of $B$ at zero spatial momentum vanishes. Smooth functions of the framed group products agreeing to first order at identity (for SU(2) their imaginary parts suffice) give a global extension of the required jet. For the deterministic harmonic wall lift one right-translates the interior framed spatial links by $B_i(t)$. This construction concerns the jet and the Gaussian cost. Its nonlinear Wilson cost is a separate observable.

Let $\widehat B=G^{1/2}BG^{1/2}$. Give its row $\alpha$ the number $r_\alpha=r_m(\lambda_j+u)$ or $r_m(u)$ according to (2). Since $A_0T=I-r$, the exact *truncation constant* for each finite box, paid once at the parent height, is

$$
 E_{h,n,m}={h\over2N}\sum_{p,q,\alpha,\nu}
       \left({r_\alpha+r_\nu\over2}\right)^2|\widehat B_{\alpha\nu}(p,q)|^2 .
 \tag{5}
$$

The real-space calculation uses $L=B-\operatorname{sym}(A_0TB)$ in (4). Formula (5) includes the orbital-spin cross term in each squared entry. It is an upper bound on the minimum attainable cost at the indicated range. For a specified finite range class, the exact optimum can also be written as an orthogonal projection. Take a basis $M_i$ of the allowed linear stencils and put $D_i=2G^{1/2}\operatorname{sym}(A_0 M_i)G^{1/2}$, $K_{ij}=\operatorname{Tr}(D_iD_j),\ a_i=\operatorname{Tr}(D_i\widehat B)$. Completing the finite least-squares problem gives $h(\|\widehat B\|_{\rm HS}^2-a^TK^+a)/(2N)$, with the Moore–Penrose inverse on the span. For square-integrable local fields in the Gaussian divergence domain, it suffices to minimize over the linear part of $V$. A linear Gaussian observable orthogonal to the local coordinates is independent of them. Hence projection of a local field onto the linear Gaussian observables uses only local coordinates. Integration by parts against Hermite polynomials maps the degree-$j$ part under weighted divergence into degree $j+1$. All contributions besides degree two in the centred score add orthogonal squares.

**PROVED (explicit uniform envelope in four dimensions).** For all $n\ge2,\ h\ge1$,

$$
 0\le E_{h,n,m}\le
 15600 (h/m)^3+52 h/m+
 {8h\over n^3}\min\{1,16(h/m)^4\}. \tag{6}
$$

These convenient upper constants are deliberately loose. To check them, work at one momentum and charge. Write $Y$ for the map from whitened Gaussian coordinates to all time layers of (1). The trace of the Dirichlet covariance in time is $\sum_{t=1}^{h-1}t(h-t)/h=(h^2-1)/6$, by solving the second-difference equation with a unit point load. The extra interpolation has total trace $h\sum_{t=0}^h l_t^2\le h^2$. Thus $\|Y\|_{\rm HS}\le\sqrt2\,h$. Each of the flat curl and temporal difference applied to $Y$ has operator norm at most one by (1). The differentiated curl has HS norm at most $|q|\sqrt2\,h$. Consequently its two Gram derivatives have combined HS norm at most $2|q|\sqrt2\,h$. For the electric spin term use $\operatorname{Re}(DY_t,Y_t)=0$ to replace $Y_{t+1}$ by its time difference, giving HS norm at most $|q|\sqrt2$. The whitened endpoint bracket has norm $|q\sin p_s|/u\le |q|/\sqrt u$. Hence $\|\widehat B\|_{\rm HS}\le |q|(5h+1/\sqrt u)$. At $p=0$ only the time spin term remains and all surviving $\lambda_j\ge4/h^2$. This gives the last term of (6).

For $p\ne0$, $(5h+u^{-1/2})^2\le50h^2+2/u$. After folding momentum indices about zero, the shell of maximum coordinate $\ell\ge1$ has at most $26\ell^2$ points and $u\ge16\ell^2/n^2$ by the sine chord bound. The residual squared is bounded by $\min(1,(X/\ell)^4)$, $X=n/m$. The sums of this weight times $\ell^2$ and times $1$ are at most $3X^3$ and $4X$. For $X\ge1$ split at $\lfloor X\rfloor$ and integrate the decreasing tails $\ell^{-2}$ and $\ell^{-4}$. For $X<1$ sum the pure powers by the same integral comparison. Substitution in (5) with $\sum q^2=8$ gives (6). In particular truncation loses $O_A(1)$ in a long step. For $n\ge h$, increasing $A$ makes this absolute cost small uniformly even for a single step.

## The full logarithm before truncation

**PROVED (author calculation, including the momentum quadrature).** In the four-dimensional Wilson regulator there is a finite constant $C_{\rm W}$ such that

$$
 |F_h(n)+g_1\log h|\le C_{\rm W},\qquad n\ge h\ge1,\qquad
 g_1={11\over3\pi^2}. \tag{7}
$$

Here and below $C_{\rm W}$ is an existence constant. Formula (3) gives the actual finite-box offset. The numerical crossover ratio $b$ in the uniform long-step bound remains undetermined. Translating the electric momentum before summing would change the finite calculation.

**A second gauge for the determinant.** Work at $p\ne0$, with source $E=\theta/h$. Use spatial link midpoints and time-link midpoints. Put $k=p_s,\ u_\perp=\sum_{i\ne s}|a_i|^2,\ d_t=2\sin[(k+qtE)/2]$. Write $D$ and $N$ as subscripts for Dirichlet interior sites and Neumann link midpoints, with the latter difference energy summed only across interior sites. In this section let

$$
 K_X(E)=L_X+u_\perp+\operatorname{diag}(d_{t_X}^2),\quad
 G_X=(L_X+u)^{-1},\qquad X=D,N .
$$

Here $L_X$ is the unit-spacing one-dimensional positive difference Laplacian with the indicated ends. Introduce internal gauge parameters zero at the two ends. The change from physical coordinates plus these parameters to all link coordinates has a source-independent absolute determinant. Indeed time differences of the parameters plus their time-line sum give the temporal coordinates by a fixed invertible linear map. Given those coordinates the spatial coordinates are translated by covariant gradients and rotated by unitary midpoint phases. The physical zero-momentum block is computed directly in (17). Integrating a normalized Gaussian background-divergence condition over the internal parameters now divides by $\det K_D(E)$, the determinant of the gauge gradient squared. Thus in the gauge-fixed integral one multiplies by this ghost determinant. This is a determinant calculation only. The positive trial square (4) still uses the physical coordinates.

For completeness, the following are the charged vector entries. A spatial tangential component $i$ has block $K_D(E)+2\delta_{is}(\cos E-1)$. The temporal block is $K_N(E)+2(\cos E-1)$. The only mixed entries are between $s$ and time. Their row on a temporal vector $z$, up to reversing the convention for the temporal variable, is

$$
 i[(d_{t+1}-d_t)z_{t+1/2}+(d_t-d_{t-1})z_{t-1/2}]. \tag{8}
$$

To verify the spatial entries, use the gauge gradient $i d_t$ in direction $s$ and $2i\sin(p_j/2)$ in the others. Squared curl plus squared spatial divergence gives their scalar squared length on each component. In a temporal plaquette the off-diagonal tangential coefficient before midpoint rotation contains $\cos E-i(q/2)\sin E=\exp(-iqE/2)$. The two half-link phases cancel it. The unchanged diagonal in direction $s$ is $2\cos E$. For two temporal variations at neighbouring sites the same plaquette has diagonal symbol $2\cos E-2\cos[k+q(t+1/2)E]$, by expanding $\exp z_x B_s(t+1)\exp(-z_{x+s})B_s(t)^{-1}$. This gives the asserted temporal entries. For the mixed row, stationarity implies $A_{\rm gf}D_B=D_BK_D$, where $D_B$ is the full gauge gradient and $A_{\rm gf}$ includes its divergence square. The required row composed with time difference is $-i[L_D,d]-2i(\cos E-1)d$. Equation (8) gives this since $d_{t+1}+d_{t-1}=2\cos E\,d_t$. A local row on two time links is determined by this composition on Dirichlet gradients when $h\ge3$, since their orthogonal complement is the constant vector on all $h$ links. For the single row at $h=2$, the same two electric plaquettes and the divergence square give the same stencil by embedding that row in a longer interval at the same $E$ and background. For $h=1$ there is no mixed row. The spectator rows are zero by the same identity. This derivation specializes the background-gauge method of Lüscher, Narayanan, Weisz and Wolff to one varying spatial direction and to the present zero-mode prescription. [Original paper, ``6–7 and Appendix D](https://arxiv.org/abs/hep-lat/9207009)

Two spectator Dirichlet half log determinants cancel the ghost in four dimensions. Set $w=2\sin k,\ w'=2\cos k$, and let $J_0z(t)=z(t-1/2)+z(t+1/2)$ define the time matrix $J_0$. Per charge and per nonzero spatial momentum, *before* the spatial average, (3) is the sum of

$$
\begin{split}
 P(p)&={q^2\over2h}\partial_k\!\left[w\sum_{X=D,N}\operatorname{Tr}(t_X^2 G_X)\right],\\
 B_h(p)&={q^2 w^2\over4h}\sum_{X,t,v}(t-v)^2G_X(t,v)^2
 -{q^2\cos^2(k/2)\over h}\operatorname{Tr}(G_D J_0G_NJ_0^*)
 -{1\over h}\sum_X\operatorname{Tr}G_X . \tag{9}
\end{split}
$$

Indeed, for either scalar block the orbital insertions are $q w t_X$ and $q^2 w't_X^2$. Use $\partial_kG_X=-wG_X^2$ and symmetrize the two positions to get the squared difference. The mixed first insertion from (8) is $iq\cos(k/2)J_0$. Its cross with a diagonal first insertion vanishes by component trace in *this gauge*. In (1) the two pieces have a generally nonzero cross trace. The last term of (9) is the charged contact. The neutral block has zero first insertion. Its negative second insertion is the electric $ts$ energy, bounded by the full flat energy in (1). Its total normalized contact is bounded by the number of physical coordinates divided by $2hN$.

**The derivative on a finite grid.** For a temporal mode $j$, $a=\lambda_j+u_\perp=2(\cosh\zeta-1)>0$. Its weight $\langle j|t_X^2|j\rangle\le h^2$. The exact one-dimensional grid average is

$$
 {1\over n}\sum_{k}\partial_k\,{2\sin k\over a+2-2\cos k}
 ={2n e^{-n\zeta}\over(1-e^{-n\zeta})^2}. \tag{10}
$$

Expand $\log[2(\cosh\zeta-\cos k)]=\zeta-2\sum_{l\ge1}e^{-l\zeta}\cos(lk)/l$, differentiate twice, and keep multiples of $n$. For folded transverse indices $v$ one has $n\zeta\ge c((n/h)j+|v|)$ by the sine chord bound and comparability of $\operatorname{arsinh} x$ with $x$ on this compact interval. For $n\ge h$ the exponential series over all $(j,v)\ne(0,0)$ is bounded independently of the box. The normalization $1/(2hn^2)$ and the weights give $O(h/n)$. In applying (10) the derivative at $k=0,v=0,j\ge1$ has to be subtracted, since (9) excludes the physical $p=0$ sector. Its value without the weight is $2/\lambda_j$. The sum costs $O(h^3/n^3)$ by $\lambda_j\ge4j^2/h^2$. For $v=0,j=0$ the punctured derivative is $-\tfrac12\csc^2(k/2)$. Its grid average is $O(n)$ by the same chord bound, giving $O(h/n)$. This includes the transverse-constant line with nonzero electric momentum. In particular, setting the derivative sum to zero would change a shape-dependent term of order one.

**Time boundaries and the logarithm.** Let $K=|p|$ in the centred Brillouin zone and $\omega=2\operatorname{arsinh}(\sqrt u/2)$. They are comparable, and $\omega=K+O(K^3)$ near zero. For $0<K<1/h$, separation of the $N$ constant time mode in the sine and cosine inverses gives $|G_D|\le Ch,\ |G_N|\le C/(hK^2)$ because normalized mode entries are bounded by $\sqrt{2/h}$ and $\sum_{j\ge1}1/\lambda_j\le Ch^2$. Thus $|B_h(p)|\le Ch/K^2$ in this region, whose normalized grid sum is bounded by shell counting. The physical $p=0$ term, calculated below, is $O(h^3/n^3)$. These estimates also give uniform boundedness for the finitely many small heights when $n$ grows.

For $hK\ge1$ put $g_r=e^{-\omega |r|}/(2\sinh\omega)$. Reflecting the point-source solution of the difference equation oddly about $0,h$ for $D$ and evenly about $0,h$ on the link midpoints for $N$ gives the interval kernels. Explicitly they sum $g_{t-v+2lh}\mp g_{t+v+2lh}$ over $l\in\mathbb Z$, with minus for $D$. Substitution at the endpoints verifies the difference boundary conditions. Geometric summation gives $|G_X(t,v)|\le C e^{-\omega|t-v|}/\omega$ and

$$
 |G_X(t,v)-g_{t-v}|\le (C/\omega)
  [e^{-\omega(t+v)}+e^{-\omega(2h-t-v)}].
$$

In the spin trace divided by $h$, replacing the pair of interval kernels by the line products costs $O(1/(h\omega^4))$. In the orbital moment with $(t-v)^2$ it costs $O(1/(h\omega^6))$ before multiplication by $w^2$. Indeed an end term is bounded by a pair amplitude $C/\omega^2$ times $\sum_{t,v\ge0}e^{-\omega(t+v)}(1+|t-v|^j)=O(\omega^{-2-j})$ for $j=0,2$. The line sum outside the slab obeys the same bound by reflecting its exterior index about the end. Half-link offsets in $J_0$ contribute only bounded factors $e^{O(\omega)}$. Missing one Dirichlet row in the average costs at most the same bounds.

The line spin sum is $\sum_r g_r(2g_r+g_{r+1}+g_{r-1})=\omega^{-3}+O(\omega^{-2})$ since $\sum_r g_r^2=\coth\omega/(4\sinh^2\omega)$ and a unit shift changes the leading term by relative $O(\omega)$. Also $\sum_r r^2g_r^2=1/(8\omega^5)+O(\omega^{-4})$, by two derivatives of the geometric series. The contact is bounded by $C/\omega$ here. It follows that for $1/h\le K\le1$

$$
 B_h(p)=-q^2\left(K^{-3}-{k^2\over4K^5}\right)
 + O(K^{-2}+1/(hK^4)). \tag{11}
$$

For $K\ge1$ it is bounded. Both remainders in (11) have bounded normalized sums when $n\ge h$. For example, on a dyadic annulus of radius $r\ge1/h$ the number of grid points is at most $C(nr)^3$, giving errors $O(r+1/(hr))$, summable across the annuli. The same shell count down to the first nonzero grid frequency applies to the low-$K$ bound above.

Cubic permutation symmetry averages $k^2/K^5$ to $1/(3K^3)$ exactly in the radial range of (11). The grid average of $K^{-3}$ there equals $\log h/(2\pi^2)+O(1)$. To see the error, bound the gradient in each cell at radius $r\gg1/n$ by $C/r^4$. Integration from $1/h$ to $1$ gives $O(h/n)$. Cells intersecting the two spherical ends contribute $O(1+h/n)$, with the few cells at $r=O(1/n)$ estimated directly. The radial integral uses $4\pi/(2\pi)^3$. Summing $q^2=8$ in (11) gives (7). On $n\ge c h$ the same argument works with a constant depending on any fixed $c>0$, since the few annuli with $nr<1$ and the bounds in (10) now depend on $c$. For definiteness all uniform rates below use $n\ge h$.

## Which fraction is retained?

**PROVED (long steps).** Take $m=\lceil Ah\rceil$ for a fixed $A>0$, using at least 2. On $n\ge bd$ the gain certified by the parent trial, in units of the full bulk step, is exactly

$$
 f_{d,b,n}(A)=
 \frac{F_d(n)-F_{bd}(n)-E_{bd,n,\lceil Abd\rceil}}{g_1\log b}. \tag{12}
$$

Equations (3) and (5) are finite sums for this fraction, including the actual aspect and truncation cost. Uniformly on these boxes $|f_{d,b,n}(A)-1|\le (2C_{\rm W}+C_A)/(g_1\log b)$, with $C_A=15600/A^3+52/A+8\min(1,16/A^4)$ from (6). In particular the **best leading logarithmic fraction is 1**. The trial attains this coefficient, and (4) gives the matching upper bound from the exact curvature. This is a limit as the length ratio grows, or equivalently the cumulative coefficient from the bare scale. A box-by-box optimum for a prescribed stencil radius is given below (5). An individual fixed-$b$ step has an aspect-dependent finite correction of either sign. Even the exact ratio can exceed 1 at finite cutoff.

**PROVED (truncation constants as the box grows).** An informative part of (5) can be integrated exactly. At $p\ne0$, the $\phi\phi$ entry of $\widehat B$ equals $q\sin p_s/u$. The flat spatial curl vanishes on the interpolated wall gradient and the internal electric bracket of two proportional temporal profiles has zero real part. The diagonal $\phi\phi$ square is therefore disjoint from all remaining entries:

$$
 E_{\rm end}={4h\over n^3}\sum_{p\ne0}r_m(u)^2{\sin^2p_s\over u^2}.
 \tag{13}
$$

The complementary square includes the orbital–spin interference. Its whitened HS norm before filtering, for each $q,p$, is bounded by $|q|\sqrt{3/2}(2h+1)$ by the proof of (6), retaining the sharper bound $\|Y\|_{\rm HS}^2\le3h^2/2$.

For $h\to\infty,\ n/h\to\infty,\ m/h\to A>0$, put $P=hp$ and $\operatorname{sinc}z=\sin z/z$. A Riemann sum in (13) gives

$$
 \lim E_{\rm end}=4\int_{\mathbb R^3}\operatorname{sinc}^4(A|P|/4)
       {P_s^2\over|P|^4}{d^3P\over(2\pi)^3}
   ={8\over9\pi A}.
$$

Indeed $\int_0^\infty\operatorname{sinc}^4 x\,dx=\pi/3$ by Plancherel applied to the convolution of two interval densities $\mathbf1_{[-1,1]}/2$. It is $(2-|x|)_+/4$. The remaining square has upper limit at most

$$
 {4\cdot6\over2\pi^2}\int_0^\infty P^2\min\{1,(4/(AP))^4\}\,dP
 ={1024\over\pi^2 A^3}.
$$

To justify these bounds under grid refinement, split the $P$ sum into $|P|\le\epsilon$, a fixed annulus and $|P|\ge M$. The low shell bound from (6) gives $O(\epsilon)$ for (13) and $O(\epsilon^3)$ for the other entries, plus the vanishing $p=0$ term. The high shell tails are $O_A(1/M)$ or better by the sine chord bound. On the annulus $h^2 u\to |P|^2$ uniformly. This proves the bounds independently of numerical integration. Thus the density-limit truncation constant $E(A,\infty)$ of this particular filter satisfies

$$
 \boxed{\displaystyle {8\over9\pi A}\ \le E(A,\infty)
  \le {8\over9\pi A}+{1024\over\pi^2 A^3}.} \tag{14}
$$

The $1/A$ loss in (14) is intrinsic to this filter acting on the gapless wall mode. It supplies no lower bound against a different trial.

Here is the limit of (5) also for a fixed aspect $n/h\to\rho>0$. Sum over $P=2\pi v/\rho,\ v\in\mathbb Z^3$, with weight $1/(2\rho^3)$ and both charges. In the wide limit replace this weight and sum by half the continuum momentum integral. In (5) replace the $v_j$ residual by $\operatorname{sinc}^2(A\sqrt{\pi^2 j^2+|P|^2}/4)$ and the wall residual by $\operatorname{sinc}^2(A|P|/4)$. Replace $\widehat B/h$ by the following matrix. Set $x=t/h,\ L_j=\pi^2j^2,\ G_j^c=(I+PP^T/L_j)/(L_j+|P|^2)$. The evaluation map has columns $\sqrt2\sin(\pi jx)(G_j^c)^{1/2}$ and the wall column $-i(1-x)P/|P|$. Call it $Y_c$. Let $C_0Y_c$ be its spatial curl with symbol $iP$, and $C_1Y_c$ the differentiated curl with symbol $iqx\,\mathbf e_s$. The limiting matrix is $(C_0Y_c)^*C_1Y_c+(C_1Y_c)^*C_0Y_c$, with the time inner product integrated from 0 to 1, plus $qP_s/|P|^2$ on the wall diagonal. At $P=0$ the omitted wall coordinate and the vanishing rescaled interior score give zero in the limit. To verify convergence, identify time-grid functions with normalized step functions. Each fixed sine column follows from (2). After the $h^{-1/2}$ rescaling of the time evaluation, the squared time norm of column $j$ is bounded by $C/j^2$ by the sine chord inequality. Hence the evaluation maps converge in HS norm, with uniformly small tails on compact $P$ annuli. The rescaled flat curl there is a bounded multiplier. The internal electric spin term divided by $h$ tends to zero by its HS bound. The shell estimates above control the remaining momentum tail. This proves existence of $E(A,\rho)$, gives a convergent expression for its value and preserves (6). The finite axial cross term in (5) is needed before taking this limit.

**PROVED (individual wide doublings).** At spatial density,
$F_h(\infty)=-g_1\log h+C_\infty+o(1)$, and $F_h(n)-F_h(\infty)\to0$ if $n/h\to\infty$ and $h\to\infty$. The following argument strengthens (7) just enough to take a *fixed* ratio. Split the charged $B_h$ integral in (9) at $K=M/h$, $M>1$. Above the split use the exact lattice line products in the proof of (11), including their lattice contact. The integrated image error there is $O(1/M)$ for spin and orbital terms by $C/(hK^4)$. The contact error is $O(1/h)$ since its reflected diagonal sum is $O(1/(hK^2))$. The neutral contact converges by the same argument or by summing its free eigenvalues. At $p\ne0$ its unnormalized time average is $-[\sum_{j\ge1}\lambda_j/(\lambda_j+u)+|a_s|^2\sum_{j\ge0}1/(\lambda_j+u)]/(2h)$, uniformly bounded, with a Riemann limit. The charged line integrand has the homogeneous singular part in (11) and integrable difference $O(K^{-2})$. Thus its outer integral plus $g_1\log(h/M)$ converges to a constant independent of $M$. Below the split, after $p=P/h$, the interval kernels divided by $h$ converge to the continuum unit-interval Green kernels by the same image formulas for $P\ne0$. The low ball bounds following (10) give domination $C_M(1+|P|^{-2})$. This part converges at fixed $M$. The resulting continuum low integral plus $g_1\log M$ has a finite limit as $M\to\infty$, by the continuum image bound $O(|P|^{-4})$ for the end correction at $|P|\ge1$. This proves the density expansion. The density average of $P(p)$ is zero: for each time mode and almost every transverse momentum its $k$-primitive is smooth and periodic, and the punctured $j=0$ singularity is locally integrable in three dimensions.

For $n/h\to\infty$, the discrete derivative correction tends to zero by (10), and the physical zero mode has weight $O((h/n)^3)$. Below $M/h$ the momentum Riemann sums on the $P$-scale converge by the same low-shell bounds. Above it, the image remainder is $O(1/M)$ in either integral or sum. The gradient of the exact bulk line response is $O(K^{-4})$ at small $K$, by differentiating its convergent geometric-series formulas. On compact subsets excluding zero momentum the gradient is bounded. Cell comparison costs $O(h/(Mn))$, including the spherical interface. This proves the stated joint limit. At fixed finite $\rho$ the identical split instead keeps a discrete low-$P$ sum and the term (10); it gives a finite shape constant $\Phi(\rho)=\lim[F_h(n)-F_h(\infty)]$. For example (10) converges separately after $n/h\to\rho$ by exponential domination over transverse and time indices. The subtracted terms are dominated by $C_\rho/j^2$. The punctured cotangent derivative converges after scaling by $n$, by the sine chord bound at both ends of the grid. The bulk cell-comparison error is $O_\rho(1/M)$. Thus (12) tends, for fixed $b$ and $n/(bd)\to\rho$, to

$$
 1+{\Phi(b\rho)-\Phi(\rho)-E(A,\rho)\over g_1\log b},
 \qquad \Phi(\infty)=0. \tag{15}
$$

Equations (3), (5), (9), (10) and this ball split specify the shape correction without a continuum momentum shift.

For evaluating (15), the shape constant also has an explicit continuum sum with a common radial cutoff. Let $G_X^c$ be the Green kernel of $-\partial_x^2+|P|^2$ on the unit interval with the indicated end condition, and let $w_{Xj}=\int_0^1x^2|e_{Xj}(x)|^2\,dx$ for its normalized sine or cosine modes. Put $b(P)=8[P_s^2\sum_X\int(x-y)^2(G_X^c)^2\,dx\,dy-4\int G_D^cG_N^c\,dx\,dy]$, where the two kernels in each product have arguments $(x,y)$. With $P_v=2\pi v/\rho$,

$$
 \Phi(\rho)={4\over5\rho^3}+\Psi(\rho)+
 \lim_{M\to\infty}\left\{\rho^{-3}\sum_{0<|P_v|<M} b(P_v)
             -\int_{|P|<M}b(P)\,{d^3P\over(2\pi)^3}\right\}.
$$

The first term is the physical constant mode (17). The last two terms inside braces are the low-ball limits of (9), taking $M$ away from grid radii. The high-ball difference is $O_\rho(1/M)$ by the estimate above. To compute the finite-grid derivative contribution, write $t_j=\pi j$, $v_\perp\in\mathbb Z^2$, $z=\sqrt{(\rho t_j)^2+|2\pi v_\perp|^2}$ and $\alpha(z)=e^{-z}/(1-e^{-z})^2$. Then

$$
 \Psi(\rho)=8\left[
 {1\over\rho}\sum_{X,j,v_\perp:\,z>0}w_{Xj}\alpha(z)
 -{1\over\rho^3}\sum_{X,j\ge1}{w_{Xj}\over t_j^2}
 -{w_{N0}\over12\rho}\right].
$$

The completed grids in (10) give the first sum. The removed $k=0$ samples give the second. For the last term use $\sum_{l=1}^{n-1}\csc^2(\pi l/n)=(n^2-1)/3$, obtained by taking two logarithmic derivatives of the sine product for $\sin(nx)$ and cancelling the pole at $x=0$. Both sums converge absolutely. This expression and the convergent cost following (14) determine a fixed-aspect doubling without extrapolating the table.

For example $A=16$ has upper loss $1/(18\pi)+1/(4\pi^2)$ in the wide limit. For a doubling this gives a retained fraction at least

$$
 1-\frac{1/(18\pi)+1/(4\pi^2)}{[11/(3\pi^2)]\log2}> {5\over6}-{1\over100},
 \tag{16}
$$

about $0.8330$ as a lower bound. The displayed strict rational bound also follows from $\pi<22/7,\ \log2> 2/3$, by substitution in the ratio $(\pi/6+3/4)/(11\log2)$. It leaves a strict margin over $2/3$ for sufficiently large finite $d,n/d$. The existence of this margin uses the limits and hand inequalities, with no finite example needed. Over fixed finite range multipliers $A$ taken arbitrarily large, the supremum of the limiting wide-doubling fraction is 1 by (14). The coefficient 1 for long steps in (12) already holds at any fixed $A>0$.

**PROVED (a four-height range multiplier).** The following tighter evaluation of the complementary square improves (14) at modest $A$. It also gives a one-dimensional quadrature for the full price. Write $r=|P|,\ t_j=\pi j,\ s_j^2=t_j^2+r^2,\ R_j=\operatorname{sinc}^2(As_j/4),\ R_0=\operatorname{sinc}^2(Ar/4)$, and $\bar R_{jl}=(R_j+R_l)/2$ (index 0 denotes the wall only here). With $f_j(x)=\sqrt2\sin(\pi jx)$, put $X_{jl}=\int_0^1xf_jf_l\,dx,\ Z_j=\int_0^1 x(1-x)f_j\,dx$. Then the wide price is exactly

$$
\begin{split}
 E(A,\infty)={8\over9\pi A}+{2\over\pi^2}\int_0^\infty r^4\,dr\,
 \bigg\{&{8\over3}\sum_{j,l\ge1}
    {\bar R_{jl}^2 X_{jl}^2\over s_j^2 s_l^2}
 +{4\over3}\sum_{j,l\ge1}{\bar R_{jl}^2 X_{jl}^2\over t_j^2 s_l^2}\\
 &+{4\over3}\sum_{j\ge1}{\bar R_{0j}^2 Z_j^2\over s_j^2}\bigg\}. \tag{14a}
\end{split}
$$

To derive it, take one longitudinal direction $\hat P$, one transverse direction in the $(\hat P,\mathbf e_s)$ plane, and a second transverse direction. Write $c=\hat P_s$. The orbital insertion between evaluation maps is $qrx(2cI-\hat P\mathbf e_s^T-\mathbf e_s\hat P^T)$. Its longitudinal diagonal vanishes. Its transverse diagonal entries are $2c$ times the common factor and its only mixed polarization coefficient is $-\sqrt{1-c^2}$. The longitudinal column has denominator $t_j$, either transverse column $s_j$, and the wall column is $-i(1-x)\hat P$. Squaring entries counts two transverse polarizations and both orders of the two mixed pairs. Average $c^2$ over directions to get $1/3$. This proves (14a) directly from (5), including the end cost (13).

An explicit bound with faster decay is

$$
 0\le E(A,\infty)-{8\over9\pi A}
 \le {1\over A^4}\left({512\zeta(3)\over9\pi^4}
                   +{512\over45\pi^2}\right)<{2\over A^4}. \tag{14b}
$$

Here are details of the constants. Use $\bar R_{jl}^2\le(R_j^2+R_l^2)/2$ and $R_j^2\le256/(A^4s_j^4)$, with $s_0=r$. Parseval gives $\sum_l X_{jl}^2=\int x^2 f_j^2=1/3-1/(2t_j^2)$ and $\sum Z_j^2=1/30$. Also $\sum t_j^{-2}=1/6$ by integrating the unit-interval Dirichlet Green diagonal. In the transverse pair use $r^4/s_l^2\le r^2$ and $\int r^2/(r^2+t^2)^3\,dr=\pi/(16t^3)$ from 0 to infinity. Its contribution after multiplying by $A^4$ is at most $256\zeta(3)/(9\pi^4)$. For the longitudinal-transverse pair the $j$-weighted integral is bounded by $\int r^2/[t_j^2(r^2+t_j^2)^2]\,dr=\pi/(4t_j^3)$. The $l$-weighted integral equals $3\pi/(16t_j^2t_l)$. The resulting bound is $256\zeta(3)/(9\pi^4)+32/(9\pi^2)$, using $t_l\ge\pi$. For the wall-transverse pair the two integrals are $\pi/(2t_j)$ and $3\pi/(16t_j)$, giving the bound $352/(45\pi^2)$. All integrals follow by $r=t\tan v$. Finally $\zeta(3)\le5/4$ by summing the first two terms and integrating the tail, and $\pi>31/10$, which prove the strict inequality.

For $m=4h$, (14b) and (15) give a **proved wide-doubling fraction**

$$
 f\ \ge\ 1-\frac{2/(9\pi)+1/128}{[11/(3\pi^2)]\log 2}
       \ >\ \frac23 . \tag{16a}
$$

The lower bound evaluates to about $0.695$, a margin of about $0.028$. The strict comparison follows already from $\pi<22/7$ and $\log2>2/3$ after multiplication by $3\pi^2$. This uses a spatial radius at most $4h+6$ for the parent of height $h$, regardless of $n$. For $A=2$ or $3$, (13) alone costs more than $g_1\log2/3$ in the wide limit, so those members of this particular filter family miss the doubling target. Their cumulative logarithmic coefficient remains 1 by (12).

**PROVED (a doubling ending at a cube misses the threshold).** The same calculation gives a restriction inside the bounded-aspect geometry. For $b=2$ and $n/(2d)\to1$, even the exact gain has upper limit strictly below $(2/3)g_1\log2$. Here is a bound that uses no numerical lattice sum.

In any radial sum or integral the cubic symmetry replaces $P_s^2$ by $r^2/3$. In $b(P)$ above this gives the radial function

$$
 \bar b(r)={2\over9}\operatorname{csch}^2r
     -{22\over3}\left({\coth r\over r^3}-{1\over r^4}\right).
$$

For verification, write $G_{D,N}^c=[\cosh(r(1-|x-y|))\mp\cosh(r(1-x-y))]/(2r\sinh r)$. In the two time integrals integrate on $y\ge x$ and double, setting $a=1-y+x$. At fixed $a$, $\int_0^a\cosh^2(r(a-2x))dx=a/2+\sinh(2ra)/(4r)$. This gives $\int G_D^cG_N^c=(\coth r/r^3-1/r^4)/4$. For the summed squared-difference moment the remaining numerator over $r^2\sinh^2 r$ is $\int_0^1(1-a)^2[a+(a/2)\cosh(2ra)+\sinh(2ra)/(4r)]da$. The last two summands are the derivative of $a\sinh(2ra)/(4r)$. Integrating by parts gives the moment $1/(12r^2\sinh^2r)+\coth r/(4r^5)-1/(4r^6)$, proving the displayed radial formula.

Set $c_*=22/3$, $Z=\sum_{v\in\mathbb Z^3\setminus0}|v|^{-4}$, $\chi(r)=\bar b(r)+c_*/r^3-c_*/r^4$, and $X(\rho)=\rho^{-3}\sum_{v\ne0}\chi(2\pi|v|/\rho)$. In the derivative correction put

$$
 S(\rho)={1\over3}\sum_{v\in\mathbb Z^2\setminus0}\alpha(2\pi|v|)
 +{2\over3}\sum_{j\ge1,\,v\in\mathbb Z^2}
      \alpha\!\left(\sqrt{(\rho\pi j)^2+4\pi^2|v|^2}\right),\qquad
 W(\rho)=-{4\over45\rho^3}-{2\over9\rho}+{8S(\rho)\over\rho}+X(\rho).
$$

Indeed $w_{N0}=1/3$ and $w_{Dj}+w_{Nj}=2/3$ for $j\ge1$. Combine the physical zero mode with the two negative terms in $\Psi$. In the braces defining $\Phi$, take cutoffs $M=2\pi K/\rho$ at both aspects with common integer-index radius $K$. The log-divergent sums of $-|v|^{-3}$ cancel term by term. The continuum integrals over the resulting annulus cancel $g_1\log b$ in (15) in the limit. The exact *untruncated* fixed-aspect gain is consequently

$$
 D_b(\rho)=W(b\rho)-W(\rho)+{c_*(b-1)\rho\over(2\pi)^4}Z. \tag{16b}
$$

For $\rho=1,b=2$ the two power terms in $W(2)-W(1)$ give $17/90$. Monotonicity of $\alpha$ gives $S(1)-S(2)/2\ge(2/3)[\alpha(\pi)-\alpha(2\pi)/2]$ by keeping just $j=1,v=0$ in the difference. The maximum-norm shell 1 in $Z$ contributes at most $6+20/4=11$ because the six axial points have Euclidean length one and the rest have squared length at least two. The outer shells contribute at most $26\sum_{\ell\ge2}\ell^{-2}\le26$, so $Z\le37$. For $r\ge\pi$,
$\chi(r)=\alpha(2r)[8/9-(44/3)(1-e^{-2r})/r^3]$ lies in $[0,(8/9)\alpha(2r)]$. Hence $X(2)-X(1)\le (26/9)t(1+t)/(1-t)^5$, $t=e^{-2\pi}$, by summing $\sum\ell^2t^\ell$. We obtain

$$
 D_2(1)\le {17\over90}+{(22/3)\,37\over(2\pi)^4}
 -{16\over3}[\alpha(\pi)-\alpha(2\pi)/2]+{26\over9}{t(1+t)\over(1-t)^5}
 < {13\over80} < {2\over3}g_1\log2. \tag{16c}
$$

For the strict comparisons, $\pi>31/10$ gives a bound $37/200$ for the second term. Since $e^\pi<25$ and $e^3>19$, $\alpha(\pi)>25/576$ and $\alpha(2\pi)<1/350$. Their indicated difference exceeds $1/24$. Also $t<1/361$ gives a last term less than $1/100$. The exponential inequalities follow from $\log25=4\operatorname{artanh}(2/3)>4[2/3+(2/3)^3/3+(2/3)^5/5]>22/7$ and the Taylor sum for $e^3$ through degree six. Finally $\log2>2/3$ and $\pi<22/7$ give the threshold comparison. Thus all sufficiently large cube-ending doublings in this limit miss two thirds, even at unrestricted range. The bounded shape term is absorbed over a long step in (12).

## The spatially constant sector and the aspect condition

**PROVED (author, physical zero mode).** On $p=0$ the $s$-component of a charged spatial link has the tridiagonal Dirichlet matrix with diagonal $2\cos e$ and off-diagonal of modulus one. A diagonal unitary removes its phase. The tridiagonal determinant obeys $D_k=2\cos(e)D_{k-1}-D_{k-2}$, $D_0=1,D_1=2\cos e$, hence $D_{h-1}=\sin(he)/\sin e$. The neutral $s$ determinant contributes $(h-1)\log\cos e$. Each of the two transverse spatial components for each charge has the direct insertion $2q^2 f_t^2$ and a vanishing first insertion. Therefore the *entire* $p=0$ contribution is

$$
 F_h^{[0]}={h\over2n^3}
 \left[32\sum_{t=1}^{h-1}(t/h)^2\,{t(h-t)\over h}
       -{2\over3}(1-h^{-2})-{h-1\over h^2}\right]
 ={4\over5}{h^3\over n^3}+O(h^2/n^3). \tag{17}
$$

The leading constant follows from the ordinary Riemann integral $\int_0^1 x^3(1-x)\,dx=1/20$, with $O(1/h)$ quadrature error for this smooth function. Integrating the common wall frame leaves precisely these transverse modes in the slab.

For $p\ne0$ the midpoint vector and ghost precision at zero source has smallest eigenvalue at least $u$. In angle units the first and second derivative matrices have operator norm bounded by absolute constants because (8) and the diagonal blocks have finitely many entries per row, phases of modulus one and factors $t/h\le1$. The neutral contact is already bounded. Each mode has at most $4h$ vector rows and $h$ ghost rows. In (3) its absolute contribution is at most $Ch^2(u^{-1}+u^{-2})/n^3$. The shell bound from (6) gives $\sum_{p\ne0}u^{-2}\le C n^4$ and $\sum u^{-1}\le C n^3$. Hence

$$
 F_h(n)={4h^3\over5n^3}+O(nh^2+h^2/n^3). \tag{18}
$$

At each fixed even $n$, or along $n\to\infty,\ h/n^4\to\infty$, the gain $F_d-F_{bd}$ tends to minus infinity for every fixed $b>1$. Equation (4) places the same upper bound on every variational certificate. If “large even $n$” means every $n\ge n_0$ independently of $d,\beta$, **the proposed interacting inequality itself fails**. For each selected fixed $d,n$, send $\beta\to\infty$ in it using (3). Every $0<\gamma<1/2$ admits that fixed $d$ eventually. The inequality would give $F_d(n)\le-\kappa\log d+C$, contradicting (18). No uniform exchange of the weak and large-volume limits is used. The band's geometry in row 2078 takes the growing time height only up to the spatial side. The tall-slab sequence is outside that geometry. [Lane source, `5.2, equations (5.5)–(5.6)](gap-p4-band-carbon.md#L254)

## Controls

**PROVED, four-dimensional $U(1)$.** $D=0$, so $B=0$, $M=0$, and (4) has zero excess after the harmonic lift. The Maxwell determinant is independent of the twist. The Wilson plaquette at nonzero lattice spacing still has the cosine in (1). Its second derivative contributes

$$
 F_h^{U(1)}=-{1\over2hN}\operatorname{Tr}(G A_{\rm electric,\ s}),
 \qquad 0\le A_{\rm electric,\ s}\le A_0.
$$

It is uniformly bounded, hence the logarithmic gain is zero. Finite Wilson values of $F_d^{U(1)}-F_{bd}^{U(1)}$ can be nonzero. Dropping this contact to force a zero finite difference would also drop it in the SU(2) result.

**PROVED, five dimensions.** Add a fourth periodic spatial direction and use $h/n^4$ normalization. One more tangential Dirichlet half log determinant survives the ghosts. In (9) its orbital term has the same bulk degree, $K^{-3}$. The radial measure now gives $K^3\,dK$, so the integrated bulk coefficient approaches a cutoff-dependent constant, with no growing logarithm. More explicitly, on $n\ge h$ the end error from (11) is $O((1+\log h)/h)$ by summing $1/(hK^4)$ in four dimensions. The finite-grid total derivative estimate has one extra $1/n$ in its normalization and its three transverse-index exponential series still converges. The low modes $h/K^2$ and the physical zero sector contribute $O(1/h)$. The line integrand's grid error is $O((1+\log h)/n)$ by cell comparison. The neutral contact is bounded as above. Its time sums of $\lambda/(\lambda+u)$ and $|a_s|^2/(\lambda+u)$ are Riemann sums of bounded monotone functions and have uniform $O(1/h)$ quadrature error at $p\ne0$. For the compact trial use 20 in the filter in place of 16 to cover the enlarged spectrum. The shell bound for its excess is proportional to $h$ times the spatial average of $(h^2+u^{-1})\min(1,C_A/(h^4u^2))$ for $p\ne0$. The low ball is $O_A(1/h)$ and the upper shells cost $O_A((1+\log h)/h)$. Thus neither the stiffness nor the paid trial develops the four-dimensional bulk log. This estimate allows a suppressed surface log.

**PROVED, the thin $O(4)$ sheet.** Use the specified EMB geometry with short sides 2 and 1, its fixed links, half boundary bond weights and zero short-plane strength. The active plaquette traces reduce to nearest-neighbour inner products of unit quaternions at aligned spectators. This control tests that sheet, with its own pin geometry. [Lane construction, lines 320–350](gap-pinned-cell-gauge-max.md#L320) [Gaussian control, lines 258–290](gap-net-screen-astra62.md#L258)

Parametrize spins by a parallel tangent frame on the great circle of angle $tE$. The nearest-neighbour time bond has tangent longitudinal difference energy times $\cos E$, and adds $(\cos E-1)(u_t^2+u_{t+1}^2)/2$ to the half difference energy in each of the two perpendicular coordinates. This follows by taking the dot product of the two spins expanded as $n(1-|u|^2/2)+\sum e_i u_i$, with $n$ and the longitudinal unit tangent rotating through $E$ and the other two frame vectors fixed. The transverse spatial bond is unchanged. All first precision derivatives vanish in this frame. The finite periodic-long-direction expression and its pinned-square counterpart are

$$
 F_h^{\rm sheet}=-{1\over hn}\sum_{1\le j<h,k}
 {2+\lambda_j/2\over\lambda_j+4\sin^2(k/2)}
 =-{1\over\pi}\log h+O(1),\qquad n\ge h. \tag{19}
$$

For periodic spatial ends use $k=2\pi l/n,\ 0\le l<n$. For the pinned square use Dirichlet $k=\pi l/n,\ 1\le l<n$. To see the coefficient, write $2(\cosh\omega_j-1)=\lambda_j$. The spatial periodic average of the inverse is $\coth(n\omega_j/2)/(2\sinh\omega_j)$, by periodizing the line Green function. Since $n\omega_j\ge c n j/h$, replacing the coth by 1 changes the normalized sum by $O(1)$. Moreover $1/\sinh\omega_j=h/(\pi j)+O(j/h)$ uniformly for $1\le j<h$, by the sine formula for $\lambda_j$. The harmonic sum gives (19). The longitudinal term is bounded by $1/2$. The Dirichlet spatial sum is the even periodic sum on length $2n$ with the two unpaired end frequencies removed with half weights. Their cost is $O(h/n)$ using $\sum\lambda_j^{-1}\le Ch^2$. This gives the positive gain $1/\pi$ on the actual pinned square as well. The parallel lift pays its full Gaussian price in the direct term.

## Numerical checks and comparison with the continuum screen

**CHECKED (Codex author team, deterministic floating point).** The first path whitens each Fourier block with the explicit sine inverse (2), then evaluates (3) and (5). The second assembles the real Wilson plaquette differences and both bracket stencils on sites, factors the precision by Cholesky on a Helmert basis for the wall quotient, and evaluates the trial by a real-space Chebyshev recurrence. It uses neither a spatial momentum transform nor a temporal sine transform. At $n=2,4,\ h=1,2,3,4,\ m=h,4h$, the largest absolute discrepancies were $8.0\times10^{-15}$ in $F$ and $1.4\times10^{-15}$ in the paid excess. The full matrix times its lifted inverse agreed with the projector removing the three wall constants to $9.8\times10^{-15}$. At $n=h=4$ this solves for 1917 real normal coordinates. For $n=64,h=32$ the axial mixed term $h\operatorname{Tr}(GOGS)/N$ is about $10.2431$ in the subtracted variance. Its signed combination with the other terms gives $F=-2.13938$. A third calculation in midpoint gauge, based on (8) with Dirichlet and Neumann time resolvents, checked the full curvature at 26 boxes, including $n=4,h=64$. The largest absolute stiffness discrepancy was $8.2\times10^{-11}$. The independent variable choices and inversion algorithms test the same Wilson observable within the author team. A further direct solve uses reflection subspaces and sparse real-space LU on a $32^3$ torus. Translation invariance evaluates the normalized traces from the site-zero columns. At $h=2$ this represents 393213 real normal coordinates. The spatial radius is at most 14, less than half the period. Its $1\to2$ paid fraction is 1.28632, with mode/direct discrepancies below $1.6\times10^{-13}$ in the two stiffnesses and $1.4\times10^{-14}$ in the two excesses.

| $n$ | $d\to 2d$ | $F_d-F_{2d}$ | parent $E$, $m=4(2d)$ | paid fraction (12) |
|---:|:---:|---:|---:|---:|
| 4 | 1 → 2 | 0.3072495 | 0.0014336 | 1.18758 |
| 4 | 2 → 4 | −0.1003782 | 0.0008749 | −0.39320 |
| 8 | 2 → 4 | 0.2791221 | 0.0019034 | 1.07653 |
| 16 | 4 → 8 | 0.2437482 | 0.0020307 | 0.93867 |
| 16 | 8 → 16 | −0.0044149 | 0.0010334 | −0.02116 |
| 32 | 1 → 2 | 0.3850933 | 0.0538500 | 1.28632 |
| 32 | 8 → 16 | 0.2211537 | 0.0020461 | 0.85086 |
| 64 | 4 → 8 | 0.2884110 | 0.0367397 | 0.97732 |
| 64 | 8 → 16 | 0.2482383 | 0.0111923 | 0.92052 |
| 64 | 16 → 32 | 0.2087043 | 0.0020351 | 0.80256 |
| 96 | 2 → 4 | 0.3399484 | 0.0601168 | 1.08667 |

For example the direct solve at $n=4,h=4,m=16$ gives $F=-0.791454623699686,\ E=0.000874903805628390$. Its child at $h=2$ has $F=-0.891832837301588$. At $n=96,h=4$ the permitted spatial radius 22 is smaller than half the spatial period. For the cube-ending doubling $32\to64$ at $n=64$, the independent gauge sum gives an exact-curvature ratio of about $-0.0663$ *before* charging the parent trial. These finite statements are guides to (12). A negative entry is a poor step for that geometry and cutoff.

Direct radial quadrature of (14a), with 64 time modes and radial cutoff 384, gives the following wide-doubling guides. All entries of its integrand are nonnegative, so mathematical truncation underestimates the excess. The quadrature itself has no certified rounding or discretization enclosure. Only the hand bound (14b) is used for (16a).

| $A=m/h$ | wall cost $8/(9\pi A)$ | full $E(A,\infty)$, guide | paid fraction, guide |
|---:|---:|---:|---:|
| 2 | 0.141471 | 0.169048 | 0.34353 |
| 3 | 0.094314 | 0.099449 | 0.61381 |
| 4 | 0.070736 | 0.072495 | 0.71848 |
| 8 | 0.035368 | 0.035474 | 0.86224 |
| 16 | 0.017684 | 0.017690 | 0.93130 |

**CHECKED (author, limiting aspect ratios).** The program `shape.py` evaluates (16b) and the discrete limit of (5). For $Z$ it uses the Mellin representation of $|v|^{-4}$, splitting the integral at 1 and applying Gaussian Poisson summation on the lower part. With $\vartheta(t)=\sum_{j\in\mathbb Z}e^{-\pi t j^2}$ this gives $Z=\pi^2[3/2+\int_1^\infty(t+t^{-3/2})(\vartheta(t)^3-1)\,dt]$. This accelerated numerical guide uses a different representation from the bound $Z\le37$ in the proof.

| Limiting parent aspect $n/(2d)$ | exact-determinant fraction, guide | parent cost $E(4,\rho)$, guide | paid fraction, guide |
|---:|---:|---:|---:|
| 1 | −0.09076 | 0.000891 | −0.09422 |
| 2 | 0.75915 | 0.001937 | 0.75163 |
| 4 | 0.86327 | 0.011041 | 0.82040 |
| 8 | 0.92811 | 0.036557 | 0.78615 |
| $\infty$ | 1 | 0.072495 | 0.71848 |

The finite-aspect cost entries use 48 time modes and radial cutoff 128. Increasing the cutoffs adds nonnegative terms before floating-point rounding. These approximations illustrate the aspect correction. The proved cube exclusion in (16c) is an upper bound of $13/80$ in stiffness units. The negative limiting sign in this table is a numerical guide.

**CITED (scope of row 2064).** The continuum screen integrates over spatial density, and retains a transverse pass band on internal planes. The conserved bulk fraction 1 there agrees with the leading coefficient here. Its $35/44$ bound concerns changes of the internal cuts in a stack with pinned outer ends. In (12) the outer height changes, the compact field pays (5), and the finite momentum derivative (10) survives. The row 2060 projected-variance numbers use a different observable. Row 2090's interacting guide has a different coupling regime. [Row 2064, lines 18–36, 90–98 and 159–185](gap-net-screen-astra62.md#L159) [Row 2060, lines 180–204](gap-engine-screen-astra62.md#L180) [Row 2090, lines 80–105 and 129–149](gap-h1w-var-astra62.md#L129)

The finite five-dimensional guide at $n=32$ gave $F_h=-0.79407,-0.86950,-0.91049$ for $h=4,8,16$. In the sheet control on the periodic cylinder with $n=8h$, the measured coefficient from $h/2$ to $h$ was $0.32633,0.32231,0.32031$ at $h=64,128,256$, approaching $1/\pi$. These are deterministic sums. The pinned-square coefficient follows separately from (19).

The scripts and cached JSON lines are under `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-slabkernel`. From that directory, `python3 modes.py 4 4 4 --full-grid` and `python3 direct.py 4 4 16` evaluate the same box and trial. `python3 direct_columns.py 32 2 8` repeats the larger spatial solve. `python3 gauge_trace.py 64 32` uses the midpoint representation. `python3 limit_cost.py 4 --time-modes 64 --cutoff 384` evaluates (14a). All jobs used inherited niceness 15 and one BLAS thread. The largest observed process peak was 596 MiB in the wider position-space inversion. The group-product check in `verify.py` also differentiates the original quaternion Wilson plaquettes before any Gaussian matrix is assembled. Its replay log is `verification.txt`. The proofs use the displayed analytic bounds. The optional `Margins.lean` contains the rational endpoint comparisons, with plain `decide` and a `#print axioms` immediately after every theorem. SSH denied the remote memory preflight in this sandbox. Kernel replay was skipped, so that file carries no formal verification and there is no axiom output to report.

## Weak-coupling Wilson remainder

**PROVED (identity and fixed-box remainder).** In the harmonic lift, write $\ell_\theta$ for the log Wilson density including the change-of-variables Jacobian, $J_\beta=\partial_\theta\ell_\theta|_0$, and $\delta_\beta V=\operatorname{div}_{\mu_\beta}V$. Use a smooth covariant extension of the jet described after (4). On the compact product of free links there are no integration endpoints. Differentiation and integration by parts give the exact variational upper bound

$$
 U_\beta(h,V)={h\over N}\mathbb E_\beta[
 -\ell''_0-2 VJ_\beta+(\delta_\beta V)^2]
 =H_{\rm 1w}(h)+{h\over N}\mathbb E_\beta[
  (J_\beta-\mathbb E_\beta J_\beta+\delta_\beta V)^2]. \tag{20}
$$

Here $V$ is the correction to the harmonic lift. In particular both the action force and the Haar divergence occur in $\delta_\beta$. Define the signed remainder $\mathcal R^U_\beta=U_\beta-(\beta+F_h+E_{h,n,m})$. For each fixed $h,n,m$, $\mathcal R^U_\beta=O_{h,n,m}(\beta^{-1})$. In rescaled normal coordinates $y=\sqrt\beta\,x$, stationarity of the harmonic lift for each source gives $J_\beta=-y^TBy/2+O(\beta^{-1/2}\operatorname{poly}(|y|))$. The smooth extension $V=Mx+O(|x|^2)$ gives $\delta_\beta V=\operatorname{Tr}M-y^TA_0My+O(\beta^{-1/2}\operatorname{poly}(|y|))$. The next corrections to the density and to these two even leading expressions are odd in $y$ at order $\beta^{-1/2}$. Taylor expansion under Gaussian domination in a fixed small ball and exponential suppression off the flat orbit, as for (3), give the claim. Constants in this local Laplace argument depend on the full box.

**PROVED (conditional weak-band implication).** Fix $0<\gamma<1/2,\ A=4,\ 2\le h\le\beta^\gamma$ and any even $n\ge h$. Any bound

$$
 \mathcal R^U_\beta(h,n,\lceil Ah\rceil)
 \le C_0+\epsilon g_1\log h,\qquad
 0\le\epsilon<1/3,\quad \beta\ge\beta_0, \tag{21}
$$

with common constants gives $H_{\rm 1w}\le\beta-(1-\epsilon)g_1\log h+C$ by (6), (7), (20). **GUESSED (uniform dynamical estimate).** A stronger sufficient upper bound for the remainder in (20) would be $C_0+C_1 h^2/\beta$, since $h^2/\beta\le\beta^{2\gamma-1}$. Uniform control of the signed sum of the local score derivative, the direct action curvature and the squared weighted divergence in (20) is required. It includes correlations between forces and the local field. For a *single doubling* in the wide regime the allowable extra loss is smaller. Put $\mathcal R^H_\beta(d)=H_{\rm 1w}(d)-\beta-F_d$. The sufficient comparison is an upper bound on $\mathcal R^U_\beta(2d)-\mathcal R^H_\beta(d)$ strictly below the actual Gaussian margin $F_d-F_{2d}-E_{2d}-(2/3)g_1\log2$. Formula (16a) provides a positive limiting lower bound for that margin on wide slabs. A bounded absolute remainder per height suffices for a sufficiently long step by (12). These are conditional implications. No uniform estimate (21), interacting cut-law gain, order-one coupling step or mass gap was established here.

## No-Go Discipline Gate

| Check | Scope of the aspect restrictions (16c) and (18) |
|---|---|
| N1 · quantified family | For every fixed integer $b>1$, compare the same Wilson spatial torus at heights $d,bd$, with no aspect restriction. The exact determinant already loses on (18). For fixed $b=2$ with parent aspect tending to one, (16c) also puts the exact gain below the threshold. Every admissible trial, nonlinear ones included, has the nonnegative error (4). This exhausts variational upper bounds for this observable on that domain. |
| N2 · dependencies | Both restrictions concern the exact finite-box determinant. Equation (18) uses dominance of one block as the box becomes tall. At the cube (16c) instead requires the sum of the shape and winding terms. The trial square transfers either bound to the trial. |
| N3 · assumptions | The common right Haar factor, both walls, the order of the zero-source derivative and the quantifier over the side are explicit. The weak-coupling implication takes $\beta$ large at each fixed box first. |
| N4 · prior witnesses | Equations (16c) and (18) give the two witnesses, on their respective aspect regimes. Row 2090 lines 80–105 tests another field at finite $\beta$. Row 2082 lines 33–50 tests a spatial density. Neither is used to prove (18). |
| N5 · resolution | The charged $p=0$ spatial transverse block supplies the term in (17). The summed bound on every other mode is essential to the lattice-wide sign. The winding sum is needed at the cube. The signs asserted here refer to the full slab. |
| N6 · narrower geometry | Taking $n\ge h$ throughout removes the tall counterexample. Equation (12) permits sufficiently long steps ending at a cube. Equation (16a) permits doubling on sufficiently wide slabs with the same Wilson law. |
| N7 · strongest alternative | A frame choice could appear to remove the constant mode. At the trivial walls its actual orbit removes only the constant $\phi$. Equation (1), the physical inverse and the explicit determinants in (17) retain both charged transverse fields. Taking spatial density first is an effective alternative and changes the quantifiers. |
| N8 · earlier finite-volume cautions | Row 2082 identified the finite-grid momentum-shift issue resolved by (10). The one-site limit in row 2090 lines 38–45 concerned the $1\to2$ step. The tall-slab witness works at any fixed spatial side and along a sequence of growing even sides. |

RESULT: At Gaussian order the best leading long-step fraction is 1 on $n\ge bd$. The explicit parent range $4bd+6$ keeps at least $1-[2/(9\pi)+1/128]/(g_1\log2)>2/3$ in the wide-doubling limit, with guide value 0.71848. A doubling ending at a cube has exact limiting gain below 13/80, short of the threshold even before trial costs. Independent uniformity in the spatial side and height fails through the physical constant sector $4h^3/(5n^3)$. On the engine geometry the first unproved step is the uniform interacting Wilson remainder (21).
