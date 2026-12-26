# Row 2226 · The one-wall long step on a fixed spatial torus

Source revision `33f1229d73a49567270001d1b00327d4ff3e7639`. Throughout, `LANE` denotes the repository-relative directory `.claude/science/physics-loops/ym4d-hard-route-20261030`.

**Test protocol fixed before this row's evaluations.** Use a step of ratio $s=64$ at fixed spatial side, including the step ending at $n=64d$. Use the full one-loop curvature of the Wilson mass at both heights. This is the Gaussian value of directly differentiating the two log partition functions. It charges no trial-field error because there is no variational truncation. For F1 use the finite lattice sum, including its physical zero sector and Wilson contact, at $d=2,4,8$ and larger sizes as feasible. The pass threshold is $(2/3)g_1\log64+0.01$. F2 uses the Abelian Wilson contact on the same boxes. F3 uses the determinant with four periodic spatial directions. Computed values are guides. The proposed interacting estimate must compare the two actual curvatures at the same coupling and spatial side.

## F1–F3 at Gaussian order

**CITED.** Let $N=n^{m}$, where $m$ is the number of spatial directions, and let $r$ denote a slab height. At the flat saddle in temporal gauge, the physical Hessian is $A_\theta$. The sum used here is
$$
 F_r(n)=\frac{r}{2N}\sum_p\operatorname{tr}\!\left[
 A_0(p)^{-1} A_0''(p)- A_0(p)^{-1} A_0'(p) A_0(p)^{-1} A_0'(p)\right].
$$
Primes differentiate the wall angle. The trace includes all three colours. At $p=0$ only the common right frame is removed. The finite coefficient of the gain is $F_d(n)-F_{64d}(n)$. The fixed-box differentiable Laplace expansion and its normalization are in §1 of row 2212. Its constants can depend on the box. [LANE/library/cmte-slabkernel-astra62.md, lines 9–58, 118–151 and 337–347](cmte-slabkernel-astra62.md)

**CHECKED by the author, floating-point GUIDE.** The implementation sums over all transverse momenta with reflection and permutation multiplicities. For each transverse momentum it sums the distinguished direction analytically. In the midpoint time basis insert $g_j(k)=[a_j+2-2\cos k]^{-1}$, with $a_j=\lambda_j+u_\perp$. Products with $i\ne j$ use $g_i g_j=(g_i-g_j)/(\lambda_j-\lambda_i)$. The periodic one-dimensional average of $g_j$ for $a_j>0$ is $\coth(n\omega_j/2)/\sqrt{a_j(a_j+4)}$, where $2\cosh\omega_j=2+a_j$. This follows by summing the images of the one-dimensional Green function. The singular line is punctured and the physical zero sector is added separately by row 2212 (17), with $16(m-1)$ in place of 32. All non-zero modes on the distinguished axis are included. On four small boxes the answer agrees with a direct axial-gauge trace to $4.4\,10^{-13}$ in SU(2) and $5\,10^{-16}$ in U(1). The boxes $(n,d,s)$ were $(4,2,2),(7,2,3),(8,2,4),(16,4,4)$. On the five-dimensional $(9,2,3)$ box the discrepancy from the original two-resolvent midpoint sum was below $1.4\,10^{-15}$. [LANE/ym4d-cmte-slabkernel/modes.py, lines 39–104](../ym4d-cmte-slabkernel/modes.py) · [LANE/ym4d-cmte-slabkernel/gauge_trace.py, lines 19–84](../ym4d-cmte-slabkernel/gauge_trace.py) · [New finite sum](../ym4d-cmteg-longstep/finite_step.cpp)

**F1, CHECKED numerically.** The threshold is $1.0400472273$. All 24 four-dimensional boxes passed. The entries are absolute decrements at fixed $n$. The cube column includes the last step and reports the rounding check of the same finite sums.

| $d$ | $n=64d$ | $n=96d$ | $n=128d$ | $n=256d$ |
|---:|---:|---:|---:|---:|
| 1 | 1.454880 | | | |
| 2 | 1.321692 | 1.549778 | 1.600348 | 1.661198 |
| 4 | 1.234786 | 1.462791 | 1.513349 | 1.574195 |
| 8 | 1.186243 | 1.414228 | 1.464783 | 1.525628 |
| 16 | 1.160727 | 1.388706 | 1.439260 | 1.500105 |
| 32 | 1.147656 | | | |
| 64 | 1.141043 | | | |
| 128 | 1.137717 | | | |

The $n=64d+1$ values are also above threshold for $d=2,4,8,16$. The independent limiting-shape expression (16b) at ratio 64 and parent aspect one gives $1.13437789$ by numerical summation. The approach to this limit provides a check on the downward trend. These tests allow an interacting proof attempt. They give no certified infimum over $n,d$. [Finite results](../ym4d-cmteg-longstep/finite-guide.csv) · [LANE/ym4d-cmte-slabkernel/shape.py, lines 37–64](../ym4d-cmte-slabkernel/shape.py)

**F2, PROVED at Gaussian order and CHECKED numerically.** In U(1) the harmonic lift has no commutator insertions. In fact at any coupling it gives the exact flat-wall formula $H=\beta(rN)^{-1}\sum_{p}\mathbb E\cos\phi_p-\beta^2(rN)^{-1}\operatorname{Var}(\sum_p\sin\phi_p)$, with consistently oriented electric plaquettes $p$ in the twist direction. This follows by shifting each such plaquette angle by $\theta/r$. The same calculation supplies no logarithmic lower bound on this variance. The Maxwell determinant is twist independent. The Wilson cosine contributes $-\operatorname{Tr}(G A_{\mathrm{electric},1})/(2rN)$, where $0\le A_{\mathrm{electric},1}\le A_0$. There are at most $3rN$ real normal coordinates. The contact lies in $[-3/2,0]$ uniformly in the step ratio. At cube-ending child heights $2,4,8,16,32,64$ its gains are $0.0357982,0.0176079,0.0087911,0.0043948,0.0021974,0.0010987$. No Abelian logarithmic step is produced. [LANE/library/cmte-slabkernel-astra62.md, lines 356–365](cmte-slabkernel-astra62.md) · [Exact Wilson lift, LANE/library/cmte-wilsonsew-fable.md, lines 85–89](cmte-wilsonsew-fable.md)

**F3, CITED asymptotic and CHECKED numerically.** With four spatial directions and $r/n^4$ normalization the singular bulk term of the midpoint sum is of order $|p|^{-3}$, integrable against $|p|^3 d|p|$. There is one more Dirichlet scalar determinant. The integrated finite-time boundary error and the grid quadrature error are $O((1+\log r)/r)$ for $n\ge r$. The physical zero sector is $O(r^3/n^4)$, and the neutral contact has a common large-box limit by temporal quadrature. Thus both end heights approach the same bulk value as $d\to\infty$ at fixed ratio, also when the second height equals the side. Cube-ending decrements at $d=1,2,3,4,6,8$ were $0.506322,0.291301,0.206686,0.161344,0.113381,0.088097$. [LANE/library/cmte-slabkernel-astra62.md, lines 147–174 and 367](cmte-slabkernel-astra62.md) · [Finite results](../ym4d-cmteg-longstep/finite-guide.csv)

The largest cube-ending tests used $(d,n)=(128,8192)$ in four dimensions and $(16,1024)$ in five. The five-dimensional gain was $0.047711$. At $d=128$ the four-dimensional Abelian gain was $0.00054934$. F1–F3 were run before the interacting proof. A subsequent rounding check subtracted the affine interpolant at $\lambda=0,4$ before summing temporal divided differences, and restored its exactly known contribution. For the orbital weights $\sum c_j=0$ and $\sum\lambda_jc_j=-\sum_{i\ne j}|\langle i|t|j\rangle|^2$ with the scalar multiplicities. For the mixed weights the latter moment is $-\|J_0\|_{\rm HS}^2=-2(r-1)$. The largest gain shift was $0.000132$, attained at the largest four-dimensional box ($1.137585$ to $1.137717$). The pass margin there exceeds $0.097$ under either arrangement. This checks rounding sensitivity and carries no interval certificate. [Pre-proof sums](../ym4d-cmteg-longstep/first-pass.csv) · [Rearranged sums](../ym4d-cmteg-longstep/finite-guide.csv)

## The estimate and the class

**PROVED below (item 3, the alternative (21)).** Write $r$ for the height to distinguish it from a proposed upper bound $h$ on the stiffness. Use the harmonic lift and the polynomial response with $m=4r$ of row 2212, with the following explicit smooth extension of its jet. In the notation of its (3), (5) and (20), one has
$$
 \boxed{\quad U_\beta(r,V)-\beta-F_r(n)-E_{r,n,4r}\ \le\ 1,\quad
 2\le r\le\beta^\gamma,\quad n\ge r,\quad
 \gamma=\frac{1}{2\cdot10^9},\quad
 \beta\ge\beta_0=(2\cdot10^8)^{2\cdot10^9}.\quad}                 \tag{A}
$$
Here $C_0=1$ and $\epsilon=0$. All integer spatial sides in this range are allowed. This is a signed, one-sided estimate. In particular the range of heights tends to infinity. The very small exponent permits a whole spatial block to be treated in a single common-frame chart. No value of a Gaussian lattice sum enters the proof. [Definition of the remainder, LANE/library/cmte-slabkernel-astra62.md, lines 429–450](cmte-slabkernel-astra62.md)

**Definition of $\mathcal C$.** Use homogeneous Wilson slab specifications with spatial periods $n$ and coupling $\beta>0$. A specification stores its positive, *unnormalized* temporal kernels for every pair of endpoint link configurations and the disintegration over retained slices. The measured stiffness is always that of the flat exterior walls, with a twist on one of them. Internal endpoints, when present, are integrated under the one joint slab law. Exact marginals on a temporal subsequence, with their segment lengths in original lattice units, are allowed descriptions of the same specification. One may represent each homogeneous segment of $j$ layers by $T_\beta^j$, where $T_\beta$ has half the spatial action on each end. This definition ranges over all sizes and couplings and imposes no pin-Hessian requirement. F4 below verifies the closure used here. More explicitly, the marked slice law at exterior pins $a,b$ has density $\prod_{\nu=1}^k K_{j_\nu}(z_{\nu-1},z_\nu)/K_{\sum_\nu j_\nu}(a,b)$ with $z_0=a,\ z_k=b$, and the mass in the denominator is retained as data. Height means $\sum_\nu j_\nu$ in fine lattice units. A member is this endpoint-indexed family with an ambient flat-wall readout.

The homogeneous one-layer start obeys $H(1,n;\beta)\le\beta$ by the electric direct-term bound and subtraction of the wall-score variance. This applies in particular at every positive calibrated coupling. [LANE/library/gap-p4-band-carbon-check-astra62.md, lines 12–18](gap-p4-band-carbon-check-astra62.md)

**GUESSED (long step, to specify the numerical target).** A candidate with all constants fixed is $s=64$, $C=0$, $h_1=\beta_0$, $\kappa=(2/3)g_1+1/(50\log64)$. The requested implication would be $H(d)\le h,\ h\ge h_1\ \Longrightarrow\ H(64d)\le h-\kappa\log64$ for $n\ge64d$. The choice of $h_1$ here is only a proposed test point. Ratio 64 is allowed in this probe. The particular composition written in row 2082 uses $s=L^{r_0}$ with $L$ odd. Using that composition verbatim would require a compatible ratio. The one-height estimate (A) is independent of this choice. The theorem (A) bounds one contribution to this comparison. It does not establish these constants for a step. [LANE/library/gap-p4-band-carbon-check-astra62.md, lines 77–107](gap-p4-band-carbon-check-astra62.md)

## A local expression for the signed remainder

**PROVED.** Identify SU(2) with the unit quaternions, assigning imaginary unit generators Euclidean norm one. Set $N=n^3$. Reflect the homogeneous slab in time, so that the twisted wall is at $t=r$, and base temporal gauge there. Write $b_i(x,t)$ for the interior framed spatial links and $w_x$ for the wall-to-wall transporter. In the harmonic lift the interior links are $b_i(x,t)\exp(\delta_{i1}t\theta X/r)$. The endpoints are $w_xw_{x+i}^{-1}$ at $0$ and $\exp(\delta_{i1}\theta X)$ at $r$. Temporal-link integration leaves independent normalized Haar references for $b,w$. This follows by successively changing temporal links to their partial products, then translating both ends of each interior spatial link. Right multiplication of all $w_x$ by a common quaternion leaves the integrand unchanged. Write $S_\theta=\sum_x S_{\theta,x}$ for the positive Wilson action without $\beta$, assigning each plaquette to its spatial base, and $S=S_0$. Each electric plaquette at zero source has action $|b_i(x,t+1)-b_i(x,t)|^2/2$, including the endpoint values. The other terms are $|1-U_p|^2/2$. [LANE/library/cmte-slabkernel-astra62.md, lines 9–42](cmte-slabkernel-astra62.md)

In tangent variables let $P(v,\phi)=(a,\phi)$, where $a_i(t)=v_i(t)+(1-t/r)(1-T_i)\phi$ is the physical interior variation, and $T_i$ is a unit spatial shift. Let $G=A_0^{-1}$ on the physical quotient and $B=A'_0$ in the $(v,\phi)$ chart. The finite-range matrix $T$ approximates $G$. In each Dirichlet time block it is $Q_m(\lambda_j+u)(I+aa^*/\lambda_j)$, and on the wall it is $rQ_m(u)$, with $a_i=e^{ip_i}-1$, $u=a^*a$, $\lambda_j=4\sin^2(\pi j/(2r))$. Here $Q_m(z)=(1-r_m(z))/z$ is continued polynomially at zero and $r_m(z)=[\sin(mw)/(m\sin w)]^2$, $w=\arcsin\sqrt{z/16}$. These are row 2212 (1), (2) and its trial after (4). In particular the response jet in $(a,\phi)$ coordinates is
$$
 M_{\rm phys}=P(-TB/2)P^{-1}.
$$
Use the polynomial on the unquotiented wall variables as well. Its $B$ factor annihilates a common constant $\phi$. For an output left velocity at site $x$, replace each interior input $a_i(y,t)$ in this stencil by $\operatorname{Im} b_i(y,t)$ and each wall input $\phi_y$ by $\operatorname{Im}(w_yw_x^{-1})$. This defines $V$ on interior links and on the $w$ variables. It has the stated jet since its wall-input coefficients sum to zero. The field descends under common right multiplication of the $w$'s and is covariant under rotation of the twist axis. All expressions may be calculated before removing the common right frame. [LANE/library/cmte-slabkernel-astra62.md, lines 66–93](cmte-slabkernel-astra62.md)

For derivatives along $g\mapsto\exp(u e_a)g$, let $\operatorname{div}_x V$ be the Haar divergence summed over the variables based at $x$. Put brackets $\langle\cdot\rangle_X$ for the average over the three orthonormal imaginary axes. At zero source define
$$
 f_x=\left\langle r\big(S_{\theta,x}''+2V S_{\theta,x}'+V^2 S_x\big)-1\right\rangle_X,\qquad
 q_x=-r\left\langle V\operatorname{div}_x V\right\rangle_X .
 \tag{B}
$$
Here $S_x=S_{0,x}$. In (20) $\ell=-\beta S_\theta$, the reference is Haar, and $\delta_\beta V=\operatorname{div}V-\beta VS$. The identity $\mathbb E(\delta_\beta V)^2=-\mathbb E V\delta_\beta V$ follows by integration by parts on the product group. Common colour rotations preserve the zero-source law and conjugate both the lift and response. Therefore each of the three axis expectations equals the original single-axis ceiling. This gives the exact equality
$$
 U_\beta-\beta=N^{-1}\mathbb E_\beta\sum_x(\beta f_x+q_x).
 \tag{C}
$$
In particular (C) has no square of a spatial sum. The corresponding square in the *slack* $U_\beta-H$ remains.

For a smooth function with zero constant and linear parts use $Q$ as a prefix for its quadratic Taylor polynomial, including the factor $1/2$. For $S$, write $Q_S$. Let $\mathbb E_G$ be the Gaussian with density proportional to $\exp(-Q_S)$ in tangent coordinates with one common right frame removed. Then
$$
 N^{-1}\mathbb E_G\sum_x Q_{f_x}=F_r(n)+E_{r,n,4r}.                \tag{D}
$$
For verification, at each **fixed** $r,n$ the unique flat orbit has $b=1,w_x=w$ because all electric differences must vanish and the spatial graph is connected. Its Hessian on the quotient is positive. In the physical normal coordinates the rescaled score tends to $-y^T B y/2$ in the $(v,\phi)$ chart, and the rescaled divergence to $\operatorname{Tr}M-y^TA_0My$ for $M=-TB/2$. Wick's identity for a centred quadratic gives the excess $r\operatorname{Tr}(G L G L)/(2N)$, $L=B+2\operatorname{sym}(A_0M)$. Using $A_0T=I-\operatorname{diag}(r_m)$ on each mode gives exactly row 2212 (5). The curvature of the Gaussian determinant is its (3). Equivalently apply the fixed-box Laplace expansion there to (C), where $q_x$ vanishes at the flat orbit and rescaling gives $Q_{f_x}$ in the expectation. The proof of uniformity below uses (D) solely to identify a finite Gaussian expectation. [LANE/library/cmte-slabkernel-astra62.md, lines 44–58, 81–93 and 429–440](cmte-slabkernel-astra62.md)

A direct check of the identification uses no low-temperature exchange of limits. At the affine background the interior electric forces from adjacent layers cancel. The magnetic background plaquettes are identities, and the remaining endpoint electric force against $\phi_x-\phi_{x+i}$ sums to zero by periodicity. Thus the gradient on the integration domain is zero for each source near zero. Put $A=A_0$, $C=A''_0$ and expand the global action to quadratic order. Since $V$ vanishes at the saddle, only its linear part $M$ enters $Q_{VS'}$ and $Q_{V^2S}$. At unit Gaussian covariance $G=A^{-1}$, the right side obtained from (B) is
$$
 \frac rN\left\{\tfrac12\operatorname{Tr}(GC)
 +2\operatorname{Tr}(M^TBG)+\operatorname{Tr}(M^TAMG)+\operatorname{Tr}(M^2)\right\}.
$$
Expanding $\tfrac{r}{2N}\operatorname{Tr}(GC-GBGB+GLGL)$ for $L=B+AM+M^TA$ gives this expression by cyclicity. This verifies the sign and normalization in (D), including the transport contribution from differentiating $V$ in $V^2S$.

## Uniform local estimates used in the pressure comparison

**PROVED.** The proof uses
$$
 a=10^8(r+1),\qquad K=a^{1000},\qquad \ell=32(r+1),\qquad
 t=K^{-4},\qquad R=\lfloor\beta^{1/1000}\rfloor .
 \tag{E}
$$
Here $t$ is a pressure parameter. The hypotheses of (A) give $a\le\beta^{2\gamma}$, hence $\beta\ge K^{10^6}$. In particular $R\ge\beta^{1/1000}/2$ and $R>100\ell$. Write $s_p=1-\operatorname{Re}U_p$ at zero source. For any set $I$ of spatial sites,
$$
 \sum_{x\in I} (|f_x|+|q_x|)
 \ \le\ K\sum_{p:\,{\rm dist}({\rm base}(p),I)\le\ell}s_p .       \tag{F}
$$
The same estimate holds inside a spatial box whenever the indicated neighbourhoods fit inside it. For interior centres the right side needs only plaquettes internal to that box. Taking the quadratic part along rays proves the corresponding absolute bounds for the quadratic forms. The functions in (B) involve only variables based within taxicab distance $\ell$ of $x$.

The geometric sum expresses $1-r_m(z)$ as the average of $1-\cos(2(i-j)w)$ over $0\le i,j<m$, with $w=\arcsin\sqrt{z/16}\le(\pi/2)\sqrt{z/16}$. The inequality $1-\cos u\le u^2/2$ gives $0\le1-r_m(z)\le m^2z$, so the wall block of $T$ has norm at most $rm^2$. On a Dirichlet time mode its norm is at most $1/\lambda_j\le r^2$, by (2) and $Q_m(z)\le1/z$. The field map $Y:(v,\phi)\mapsto(Y_i(t))$ in (1) and both $P^{\pm1}$ have norms at most $1+\sqrt{12(r+1)}$. In differentiating (1), the norm of the flat spatial curl is at most 6 and that of its derivative at most 6 (nearest-neighbour shifts of norm one and $|\mathrm{ad}X|=2$). The two electric first-derivative terms have norms at most $2\|Y\|^2/r$ and $2/r$. Consequently $\|B\|\le 2000(r+1)^2$ and $\|M_{\rm phys}\|\le10^7(r+1)^6$. The polynomial in the spatial Laplacian has degree at most $m-2$, and the coordinate changes, $aa^*$ of (2), and the two curl stencils add at most eight spatial steps altogether. One output of $V$ has input radius at most $m+8$. These bounds can first be taken on a torus wider than twice the stencil and then periodized for smaller sides.

Use ordinary real quaternion components to bound the derivatives. Each row of the stencil has at most $12(r+1)(2m+17)^3$ scalar entries, each bounded by $\|M_{\rm phys}\|$. The replacement by $\operatorname{Im}(w_yw_x^{-1})$ uses at most four signed monomials per component. The sum of absolute coefficients of each scalar velocity is thus below $a^{20}$, at degree at most two. Folding a stencil to a smaller torus does not increase this sum. The terms of $S_x,S'_{\theta,x},S''_{\theta,x}$ at zero source are quaternion words of at most four variable factors, summed over at most $6r$ plaquettes. Twist derivatives insert unit generators with speeds of modulus at most one. Their real component coefficient sums are below $a^3$. Acting on a polynomial of degree $k$ with $V$ costs at most $16k a^{20}$ times its coefficient sum and adds at most two to its degree. This follows by differentiating one factor at a time using $Vb=v_b b$, $Vw=v_w w$ and the differentiated inverse for conjugate factors. A single left-coordinate derivative only replaces components by signed components. In $\operatorname{div}_x$ there are at most $9r$ such derivatives. Thus $f_x,q_x$ together have degree at most ten and coefficient sum at most $a^{100}$. Two applications of $V$ extend the radius by at most $2(m+8)$ beyond the original plaquette, within $\ell$. Along simultaneous group geodesics of maximum speed $v$, the absolute directional derivatives of order $j=1,2,3$ of these polynomials are bounded in sum by $a^{102}v^j$ because each component of $\exp(uz)b$ has $j$th derivative of magnitude at most $|z|^j$, and the product rule costs at most $10^j$.

At the flat orbit $V=0$ and $rS_{\theta,x}''=1$, so both functions vanish. They are invariant under common right multiplication of the $w$'s. After setting $w_x=1$ by that symmetry, they are invariant under simultaneous conjugation of all variables because averaging the axes takes the trace of a quadratic expression in $X$. At the identity each tangent argument is an adjoint vector. Conjugation by a half-turn reverses any given adjoint direction, so an invariant linear functional must vanish. Thus the first derivatives of the **individual** scalar functions vanish there. For any input at $y$, compare $b_i(y,u)$ to 1 along its time column from $r$. Its squared chordal distance is at most $2r$ times the sum of that column's electric actions. At the other endpoint this controls $|w_yw_{y+i}^{-1}-1|^2$ as well. Join $x$ to an input site by a spatial path of length at most $\ell$ in the support neighbourhood. The triangle inequality gives $|w_yw_x^{-1}-1|^2\le 2r(\ell+1)^2\sum_{\rm near}s_p$. The same bound controls all relevant interior links. A shortest SU(2) geodesic has length at most $\pi/2$ times the chord. Taylor's theorem with the second-derivative bound along these geodesics bounds $|f_x|+|q_x|$ by $4a^{102}r(\ell+1)^2\sum_{\rm near}s_p$. In the sum over $I$, each plaquette is counted at most $(2\ell+1)^3$ times. This proves (F) with room in $K$. The paths can be chosen in a lifted taxicab ball, or inside a rectangular box for its interior sites.

## Removing the spatial-volume dependence

**PROVED.** Define $D_x=f_x+q_x/\beta$ and
$$
 p(u)=N^{-1}\log\int\exp[-\beta(S-u\textstyle\sum_x D_x)]\,d{\rm Haar}.
$$
Convexity and (C) give $U_\beta-\beta=p'(0)\le[p(t)-p(0)]/t$. We compare the upper partition function at $t$ and the lower one at zero to Gaussians. Only their free energies per spatial site enter.

**Spatial subdivision.** If $n<2R$, use one periodic block and remove one common right frame exactly. There is no collar, no discarded term and no frame cost. Otherwise subdivide each spatial period into $\lfloor n/R\rfloor$ intervals, their lengths differing by at most one. Each resulting rectangular block $B_*$ has side lengths in $[R,2R]$. Let $v_*$ denote its number of spatial sites. Assign each variable to its base site. Keep in $S_*$ all plaquette terms whose group variables belong to this block. In particular keep the entire interior $b_i(x,\cdot)$ time column from the identity wall even if $x+i$ lies in the next block. Its end term involving $w_x,w_{x+i}$ is kept when both belong to the block. Every internal nearest-neighbour pair of $w$'s is connected by such a complete column. All removed plaquette terms are positive.

Let $I_*$ comprise the sites at distance greater than $2\ell+2$ from the block faces. Let $S^-_*$ equal $S_*$ with coefficients $3/4$ on the retained plaquettes based within $4\ell+4$ of a face, and coefficient 1 elsewhere. Define $D_*=\sum_{x\in I_*}D_x$. For a single periodic block take $S^-_*=S_*=S$ and $I_*$ equal to the whole torus. From (F), $tK<1/4$ and the discarded-centre neighbourhoods lie next to faces. Termwise allocation of this quarter of the collar energy and at most a quarter of the crossing energy gives
$$
 S-t\sum_xD_x\ \ge\ \sum_*(S^-_*-tD_*),\qquad
 S^-_*-tD_* \ \ge\ S_*/2 .                                         \tag{G}
$$
The right sides are invariant under an independent common right frame in each block. Set $w_{\rm root}=1$ per block by using $w_yw_{\rm root}^{-1}$ and integrating out $w_{\rm root}$. The corresponding changes of product Haar measure have unit Jacobian. Write $I^-_*(u)$ for the resulting rooted partition functions with energy $S^-_*-u D_*$.

For the lower bound at zero, use the collar of width $8(\ell+1)$ and call its set of group variables $J_*$. Define in rooted variables $z$ the energy
$$
 S^+_* = S_*+K\sum_{z\in J_*}|1-z|^2 ,
$$
with an empty sum in the single periodic block. In a tiled torus restrict each original right frame to geodesic distance $\beta^{-1/2}$ of 1. Its normalized Haar mass is at least $\beta^{-3/2}/100$, by integrating $(2/\pi)\sin^2 u$ on this interval. On this event each missing zero-source plaquette costs at most a sum of collar masses, plus a frame cost. Explicitly, for a word of length $k$ in group variables and inverses, $|1-\prod g_i|^2\le k\sum_i |1-g_i|^2$. A missing spatial word has length four, and the missing electric end word has length three before the root substitution. An original $w_y=z_y g_*$ satisfies $|1-w_y|^2\le2|1-z_y|^2+2/\beta$. Each interior spatial variable is incident to at most six plaquettes and each $w$ occurs in at most six end columns. Thus the tether coefficient $K$ covers all variable costs, and the additional cost in $\beta S$ is at most $K^2 N/R$ by the bound of $6[8(\ell+1)+1]v_*/R$ collar sites per block. Put $I^+_*(0)=\int\exp(-\beta S^+_*)$ in the same rooted coordinates as $I^-_*$. The two comparisons give
$$
 \begin{split}
 Np(t)&\le\sum_*\log I^-_*(t),\\
 Np(0)&\ge\sum_*\log I^+_*(0)-K^2N/R
                 -(N/R^3)\log(100\beta^{3/2}).
 \end{split}                                                        \tag{H}
$$
In the single periodic block the last two costs can be set to zero. This comparison uses free integration on independent blocks above and a restricted integral below. No estimate conditional on arbitrary rough face data is used.

**Uniform block Laplace comparison.** For $I^-_*(t)$ or $I^+_*(0)$ denote its rooted energy by $L$, its quadratic part by $Q_L$, and the corresponding Gaussian integral by
$$
 {\cal Z}(Q_L)=(2\pi^2)^{-k/3}\int_{\mathbb R^k}e^{-\beta Q_L(y)}\,dy,
 \qquad k=3\,[3(r-1)v_*+v_*-1]\le9rv_* .
$$
The factor is the density of normalized SU(2) Haar measure at the origin, once per free group variable. Including $S^-_*$ at zero tilt, these integrals satisfy
$$
 \left|\log I-\log{\cal Z}(Q_L)\right|\le\beta^{-1/10},\qquad
 (K^2R^4)^{-1}\|y\|^2\le Q_L(y)\le K^2\|y\|^2 .                 \tag{I}
$$
We give the details because a saddle expansion on the **whole** spatial torus would lose this uniformity.

Every rooted variable is connected to identity in a controlled way. For $b$ use the column from the moving wall, giving $|1-b|^2\le 2r S_*$. For $w_y$ connect the root to $y$ by a simple spatial path of length at most $6R$. Along that path the squared differences on its distinct edges sum to at most $2r S_*$ by the complete columns. Hence $|1-w_y|^2\le12rR S_*$. The same proof works in the small periodic block. All three energies dominate $S_*/2$. Using geodesic length at most $\pi/2$ times chord gives $\max_j{\rm dist}(z_j,1)^2\le 100rR L$. Taking the quadratic limit yields $Q_L(y)\ge\max_j |y_j|^2/(100rR)$, which proves the lower spectral bound since $k\le72rR^3$. For the upper spectral bound each flat plaquette form is half the square of a signed sum of at most four inputs. Each link or wall variable appears in at most six plaquettes, counting repeated appearances. For the wall variables this count comes from the electric end columns. Thus $Q_{S_*}\le100\|y\|^2$. The collar tether adds at most $K\|y\|^2$, and for the tilt (F) costs at most $tK Q_{S_*}$. This proves both bounds.

Take $\rho=\beta^{-2/5}$. In exponential coordinates with $\max_j|y_j|\le\rho$, Taylor's theorem gives $|L(y)-Q_L(y)|\le K^2v_*\rho^3$. Indeed the degree and geodesic derivative estimates preceding (F) apply to each tilt term. The at most $6rv_*$ Wilson terms and at most $3rv_*$ mass terms have bounded third derivatives per word (with the extra coefficient $K$ for a mass). All linear and constant parts vanish. The log Haar Jacobian relative to its value at zero has magnitude at most $2k\rho^2$, by $(\sin u/u)^2$. Since $v_*\le8R^3$, $K\le\beta^{1/10^6}$, the total log-integrand error is at most $2\beta^{-1/6}$. Outside this chart box the compact integral is bounded by $\exp[-\beta\rho^2/(100rR)]$ since Haar has total mass one. By the upper spectral bound the full Gaussian integral is at least $\exp[-2k\log\beta]$. Its relative tail is at most $2^{k/2}\exp[-\beta\rho^2/(200rR)]$, by keeping half the Gaussian energy for integration. Here $k\le72rR^3\le\beta^{1/100}$ while $\beta\rho^2/(200rR)\ge\beta^{\,19/100}$. These estimates give (I) by integrating inside and outside. In particular constants from the total number of sites do not enter the small-field test.

**Gaussian boundary costs.** Write $Q^-_*=Q_{S^-_*}$ and $Q^+_*=Q_{S^+_*}$. Their difference depends only on the collar variables $J_*$. After restriction to the complement of these coordinates the forms agree. The upper quadratic form exceeds the lower one by a positive semidefinite form of rank at most the number of real collar coordinates, since both the tethers and the restored quarter of the boundary plaquettes are supported there. By (I), every generalized eigenvalue of $Q^+_*$ relative to $Q^-_*$ is at most $K^4R^4\le\beta$. At most the collar rank can differ from one. Summed over the blocks that rank is at most $KN/R$, by the site count following (H). This gives
$$
 0\le N^{-1}\sum_*\log\frac{{\cal Z}(Q^-_*)}{{\cal Z}(Q^+_*)}
       \le \frac{K\log\beta}{2R}.                                  \tag{J}
$$
For a single periodic block this ratio is one. From (H)–(J), upper bounding the total number of blocks by $N$, the error in replacing $p(t)-p(0)$ by an **upper bound** from the Gaussian free blocks is
$$
 p(t)-p(0)\ \le\ N^{-1}\sum_*\log
   \frac{{\cal Z}(Q^-_*-tQ_{D_*})}{{\cal Z}(Q^-_*)}
              +2\beta^{-1/10}+\frac{K^3(1+\log\beta)}{R}.           \tag{K}
$$

**Comparing quadratic expectations, including the soft wall field.** Write $\mathbb E_*$ for covariance from $e^{-Q^-_*}$ at unit Gaussian coupling. By (F) the absolute generalized eigenvalues of $Q_{D_*}$ relative to $Q^-_*$ are bounded by $2K$. The log ratio in (K) is $-\frac12\sum_j\log(1-t\lambda_j)$. The scalar inequality $-\log(1-z)\le z+2z^2$ for $|z|\le1/2$, obtained by integrating its geometric series, gives
$$
 \frac1{Nt}\sum_*\log
  \frac{{\cal Z}(Q^-_*-tQ_{D_*})}{{\cal Z}(Q^-_*)}
 \ \le\ N^{-1}\sum_*\mathbb E_* Q_{D_*}+4K^3 t.                  \tag{L}
$$
Here $\mathbb E_*Q_{D_*}=\frac12\sum_j\lambda_j$ and $\sum_*k\le9rN\le KN$.

To compare this trace with the **periodic** Gaussian trace in (D), root the latter at one spatial site which is a block root. In both the global tangent space and the direct sum of rooted block tangent spaces impose zero values on every collar variable. The resulting spaces identify by the original site coordinates because every block root is in the collar when the torus is tiled. The energy forms and the observable forms agree on this subspace. Indeed every discarded-centre term, crossing plaquette and changed plaquette weight has all its variables within the enlarged collars, and the other terms are identical. The codimension in either space is at most $KN/R$ (zero for the small single block). If $Q$ is positive and $|P|\le bQ$, the Gaussian mean of $P$ changes by at most $bj/2$ on restriction to a codimension-$j$ subspace. Whitening $Q$ expresses the restricted mean as half the trace on the transformed subspace. The trace on its orthogonal complement has absolute value at most $bj$. Apply this in the two spaces with $b=2K$ and (F). Therefore
$$
 \left|N^{-1}\sum_*\mathbb E_*Q_{D_*}
          -N^{-1}\mathbb E_G\sum_x Q_{D_x}\right|\le 2K^2/R .      \tag{M}
$$
This rank argument is independent of the smallest eigenvalue of the **full** spatial wall Laplacian. An estimate of the individual inverse wall covariances using their operator norm would grow with $n$. Finally $N^{-1}|\mathbb E_G\sum_x Q_{q_x}|/\beta\le K^2/\beta$ by (F) and the same trace bound.

Combining (C), (D), (K)–(M) bounds the signed remainder by
$$
 4K^3t+\frac{2K^2}{R}+\frac{K^2}{\beta}
       +\frac{2\beta^{-1/10}+K^3(1+\log\beta)/R}{t}
 \ \le\ \frac{20}{K}<1.                                           \tag{N}
$$
For the last inequality use $R\ge\beta^{1/1000}/2$, $K\le\beta^{1/10^6}$, and $1+\log\beta\le\beta^{1/10000}$ on this range. The logarithm bound follows from $\log x\le 20000 x^{1/20000}$ for $x\ge1$ and the stated $\beta_0$. For example the last collar term divided by $t$ is at most $2K^7\beta^{-9/10000}\le 2/K$. The estimate for $-\sum_xD_x$ follows by making this sign change in the pressure tilt, since (F), (G), the baseline lower bound and all the quadratic comparisons have identical constants. Thus (N) even bounds the **absolute value** of the local remainder by $20/K$. This proves (A). No finite numerical comparison of Wilson, matrix, or momentum data occurs in this argument.

## F4 and the proposed decrement

**F4, PROVED (closure of the measures).** Write $K_j(a,b)=T_\beta^j(a,b)$ as a density with respect to product Haar measure on intermediate spatial links. For exterior pins $a,b$, a cut after $j$ of $j+k$ layers has law
$$
 \frac{K_j(a,z)K_k(z,b)}{K_{j+k}(a,b)}\,dz.
$$
The cut density is finite, strictly positive and integrates to one by integrating the original Wilson product in the two interiors. Each side supplies half the cut's magnetic weight. Given $z$, the two interiors independently have the same Wilson specification with endpoints $(a,z)$ and $(z,b)$. The formula iterates for any ordered set of cuts, including with previously sampled endpoints. For two successive ratio-64 steps the joint numerator at $d,64d$ inside $4096d$ is
$K_d(a,z_1)K_{63d}(z_1,z_2)K_{4032d}(z_2,b)$. Integrating $z_1$ recovers $K_{64d}(a,z_2)$ with its full normalization. This proves reproduction of the time-kernel specification and its conditional laws, even at rough cuts. No scalar numerical upper bound is recycled with $z$ held fixed. Flat exterior stiffness remains a derivative of the total mass, including the integration over cut links. The free and tethered measures of (H) serve only to bound that law's local expectations. [LANE/library/gap-p4-band-carbon.md, lines 131–156](gap-p4-band-carbon.md) · [LANE/library/gap-p4-band-carbon-check-astra62.md, lines 18–29](gap-p4-band-carbon-check-astra62.md)

**PROVED (what the pressure estimate leaves).** At height $r$, let
$$
 \begin{split}
 b_r&=U_\beta(r,V_r)-\beta-F_r-E_r,\\
 \sigma_r&=\frac rN\,\mathbb E_\beta
       (J_r-\mathbb E_\beta J_r+\delta_\beta V_r)^2,\qquad
 \xi_r=\sigma_r-E_r,\qquad E_r=E_{r,n,4r}.
 \end{split}
$$
All quantities are on the same torus and at the same coupling. By completing the square in (20), $H_r=\beta+F_r+b_r-\xi_r$ and $\sigma_r\ge0$. In the Gaussian calculation $\sigma_r=E_r$, which explains why the F1 comparison of the two **actual** curvatures counts both determinants in full. Using the local ceiling alone on the parent would instead give the Gaussian gain $F_d-F_{64d}-E_{64d}$. At interacting coupling (A) already gives $H_r\le\beta+F_r+E_r+20/K_r$ with $K_r=[10^8(r+1)]^{1000}$.

**CITED consequence.** With $C_{\rm W}=\sup_{n\ge r\ge1}|F_r(n)+g_1\log r|$, the Gaussian estimates (6)–(7) of row 2212 give $C_{\rm W}<\infty$ and $E_{r,n,4r}\le15600/4^3+52/4+1/2$ on $n\ge r$. Using those author estimates in (A) gives an absolute interacting ceiling $\beta-g_1\log r+C_{\rm W}+15600/4^3+52/4+3/2$ on its stated range. The finite-sum bound before this substitution is independent of the large-height asymptotic (7). [LANE/library/cmte-slabkernel-astra62.md, lines 95–116 and 147–174](cmte-slabkernel-astra62.md)

Set $G_{d,n}=F_d(n)-F_{64d}(n)$. For $2\le d$ and $64d\le\beta^\gamma$, the first open interacting estimate sufficient for a decrement of the **actual** stiffness is
$$
 \boxed{\quad
 \xi_d-\xi_{64d}
 \ \le\ G_{d,n}-\kappa\log64-\frac{20}{K_d}-\frac{20}{K_{64d}},
 \qquad n\ge64d .\quad}                                             \tag{O}
$$
To verify the sign, the exact gain is $G_{d,n}+b_d-b_{64d}-(\xi_d-\xi_{64d})$. For the implication with an arbitrary ceiling $h\ge H_d$, the available budget increases by $h-H_d$. If discarding the parent slack, it would suffice to upper-bound $\sigma_d-E_d$ by the right side of (O) **minus** $E_{64d}$. Positivity of $\sigma_d$ only bounds this term in the other direction. No proof for (O) is claimed. F1 gives no rigorous all-box lower bound on $G_{d,n}$ for the named ratio 64 either. [LANE/library/cmte-slabkernel-astra62.md, lines 433–450](cmte-slabkernel-astra62.md)

**Why the local proof stops here.** Write the centred residual score as a sum $\sum_x A_x$ of site terms. Spatial translation invariance gives $\sigma_r=r\sum_y\operatorname{Cov}(A_0,A_y)$ with the axes treated as above. The derivatives in (B) are local because integration by parts removed a square of a *divergence*. In this covariance there is also the square of the original source score. If one divides the torus into the blocks of (H), the missing part includes $2(r/N)\sum_{B<C}\operatorname{Cov}(\sum_{x\in B}A_x,\sum_{y\in C}A_y)$. Pairs in this sum can both be far from all cut faces. The collar domination (F) and the rank comparison (M) give no bound on this sum. Replacing it by zero is the first unjustified use of the block argument for a stiffness decrement.

There is a second way to see the limitation of trying a pressure difference directly in the physical wall angle. Changing the boundary gauge by $g_x=\exp(2\pi x_1X/n)$ on the twisted wall and by 1 on the other slices shifts $\theta$ by $-2\pi/n$. Haar change of the incident free links therefore gives the exact periodicity $Z_r(\theta-2\pi/n)=Z_r(\theta)$. A pressure comparison at fixed real-angle displacement can encompass many such periods as $n$ grows. Convexity in the auxiliary tilt in (C) estimates a *first* derivative. Bounds for that tilt cannot be differentiated once more to estimate the physical curvature without an additional susceptibility estimate. The result above supplies a controlled local part on a weak-coupling interval. Iteration to $h_1$ would also require an estimate beyond that interval and the initial height $d=1$ for the first actual decrement.

**Coupling window.** The argument works pointwise for every real $\beta\ge\beta_0$. For example, when $\beta_K-1\ge\beta_0$, a common height interval for every $\beta\in[\beta_K-1,\beta_K+1]$ is $2\le r\le(\beta_K-1)^\gamma$. No step uses equality with the calibrated coupling or a choice of coupling independent of the volume. Calibration enters only when locating this interval on a trajectory. The scalar gap-chain consumer requires its own cubic inequality. [LANE/lean/gapchain/GapChain/PurIo.lean, lines 350–371](../lean/gapchain/GapChain/PurIo.lean) · [LANE/ym4d-term/GapChain/CubicSeed.lean, lines 169–219](../ym4d-term/GapChain/CubicSeed.lean)

**Verification record.** The proof of (A) is an author proof. No other provider has checked it. No finite computation is a premise of (A), (F4) or the residual identity. No Lean job was run, no theorem was kernel-checked and there is no axiom output. The numerical tests use the single-threaded C++ finite sum under inherited niceness 15 with the BLAS and OpenMP thread counts set to one. The determinant runner uses storage linear in the side plus the height. The largest reported child peak RSS on the repeated run was 1,703,936 bytes. The initial timing wrapper could not read a system clock-rate counter after the run. Both parts of the plain driver completed with exit code zero on replay. To reproduce, compile the C++ source with C++17 and optimization in private scratch, run the driver on that executable, then add its `--extend` rows. Use `--plain-poles` for the pre-proof form and `--check` for the smaller comparisons and the limiting shape. The primary file for (21) leaves the choice of smooth extension open. The theorem applies to the extension specified above (B). [Guide driver](../ym4d-cmteg-longstep/run_guide.py) · [Finite results](../ym4d-cmteg-longstep/finite-guide.csv)

RESULT: PROVED the interacting signed remainder bound (21) for the row 2212 polynomial response with $m=4r$ and the specified smooth extension, with $C_0=1$, $\epsilon=0$, $\gamma=1/(2\cdot10^9)$, $\beta_0=(2\cdot10^8)^{2\cdot10^9}$, $2\le r\le\beta^\gamma$ and every $n\ge r$. F1–F3 pass as guides and F4 holds for the kernel specification. No decrement of the actual interacting stiffness or iteration to $h_1$ was proved. The first open interacting step is (O), control of the difference of the two centred residual-score susceptibilities after subtracting their known Gaussian values.
