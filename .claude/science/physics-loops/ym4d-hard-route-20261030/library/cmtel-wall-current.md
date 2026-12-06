# Row 2314 · The signed current on the height-two Wilson slab

Source revision `f4e2ffe6073d91725e02ced87e06dc52772c7bc4`. The source abbreviations below use the repository-relative directory `.claude/science/physics-loops/ym4d-hard-route-20261030/library/`.

**CITED.** [W] is `cmtei-widestiffness-astra62.md`, [J] is `cmtej-signed-stiffness.md`, [T] is `cmtek-wall-tail.md`, [C] is `cmtek-checkwalltail-opus.md` and [H] is `cmte-slabkernel-astra62.md`. The operative measure, Ward field and Gaussian comparison are [W] lines 14–41, 153–183. The block-pressure transfer cited from [W] lines 185–219 is an author proof. Claude Opus 5.5 checked the alignment argument of [T] lines 123–142, 157–164 in [C] lines 64–84.

**PROVED.** In the zero-source $SU(2)$ slab of height two, put $n=\lceil e^{\sqrt\beta}\rceil$ and $V=n^3$. Equation (14) bounds the full iterated limsup by $2(\sqrt{14+9\pi^2/2}+\sqrt{32})^2$. Equation (5) bounds the normalized variance of all middle-link fluctuations conditional on the wall by $C(1+m)^{-3/2}+o_{\beta;m}(1)$. For the remaining wall variance, (10) controls the compact bilinear current in a transverse soft band, including the transverse constant line. The first unpaid term is the variance in (15). The upper bound leaves the $1/50$ threshold open.

## The signed sum

**PROVED.** Use Haar probability for all free links. In the frame based at the moving wall keep the common right factor of the wall spins. Spatial translation then preserves the coordinates, the field $Y_m$ and the law. Assign each score summand to its translated base site and assign each divergence summand to the base of its differentiated variable. With $A_{m,x}$ the sum of both contributions, translation invariance gives
$$
 \frac{2}{V}\operatorname{Var} W_m
 =\frac{2}{V}\sum_{x,z}\operatorname{Cov}(A_{m,x},A_{m,z})
 =2\sum_y\operatorname{Cov}(A_{m,0},A_{m,y}).
$$
Here $W_m=-\beta S'_0+\operatorname{div}_{\rm Haar}Y_m-\beta Y_m S$. Both action derivatives carry a minus sign. Integration by parts gives $\mathbb E[(\delta_\beta Y_m)F]=-\mathbb E[Y_m F]$. At zero source global colour conjugation reversing the generator gives $\mathbb E J=0$, hence $\mathbb E W_m=0$. In particular the mixed covariances of $j$ and $\delta_\beta Y_m$ enter with plus signs before integration by parts. Writing $K=\beta S''_0$, expand the square and use the Ward identity first with $F=J$ and then with $F=\delta_\beta Y_m$. The two extra terms in $\operatorname{Var}W_m-\operatorname{Var}J$ are $2\beta\mathbb E Y_mS'_0$ and $\mathbb E[\beta Y_m^2 S-Y_m\operatorname{div}Y_m]$. Thus $H_2=U_2(Y_m)-\sigma_{2,m}$ with $H_2=2(\mathbb EK-\operatorname{Var}J)/V$ and exactly the local $U_2$ of [W] lines 155–163. All identities are under the physical zero-source slab law.

## A low-momentum falsifier

**PROVED.** Write $A$ for the zero-source precision, $B=A'_0$, and use the tangent slots $(a,\phi)$ of [W] before rooting. Fix the $L$ of that note and set $R=(I-A/L)^m$, $T=L^{-1}\sum_{k=0}^{m-1}(I-A/L)^k$, $M=-TB/2$. For this $M$ use $\operatorname{Im} b$ for each middle input and $\operatorname{Im}(w_yw_x^{-1})$ for a wall input at $y$ with output based at $x$. The left velocities, periodization and ordering of $T B$ are as in [W] lines 165–170. Let $D_m$ be the Hessian at the flat configuration of $P_m=S'_0+Y_m S$. Then
$$
 D_m=B+AM+M^*A=(RB+BR)/2,\qquad
 Q_m=A^{-1/2}D_m A^{-1/2}=(R\widehat B+\widehat B R)/2 .
$$
Here $\widehat B=A^{-1/2}BA^{-1/2}$ and the inverse acts on the quotient. Indeed $Y_m$ vanishes at flat, its linearization is $M$, and $S$ is stationary there. At unit Gaussian coupling $z=A^{1/2}(a,\phi)$ is standard normal on this quotient. The centred jet is $-(z^*Q_mz-\operatorname{Tr}Q_m)/2$ by Gaussian divergence. Pairing its four real factors gives $E^G_{2,n,m}=V^{-1}\|Q_m\|_{\rm HS}^2$. This recovers the factor $h/(2V)$ of [W] (14) at $h=2$.

**PROVED (lowest waves at fixed $m$).** Write $u(p)=4\sum_i\sin^2(p_i/2)$. Take $p=(2\pi/n,0,0)$, $d=1-e^{ip_1}$, so $u=|d|^2$. In either charged colour, on $(a_1,\phi)$, the raw precision has diagonal $2,u$ and upper off-diagonal $-d$. This follows by expanding $|a|^2+|d\phi-a|^2$, since the curl vanishes on this subspace. Its small eigenvalue and an eigenvector are
$$
 \lambda=\tfrac12(2+u-\sqrt{4+u^2}),\qquad t=(d/(2-\lambda),1).
$$
For $D_X=\operatorname{ad}X$ of eigenvalue $iq$, $q=\pm2$, the real quadratic form of $B$ on $t$ equals $q\sin(p_1)/2$. In the endpoint term this is the real part of $(-iq)e^{ip_1}/2$. The other electric bracket pairs $D_X d\phi$ with a real multiple of $d\phi$ and has zero real part. The magnetic derivative contains a curl of this field and vanishes. These are the three terms obtained by differentiating [H] lines 21–42. Therefore the Rayleigh quotient of $Q_m$ on the unit soft eigenvector equals
$$
 (1-\lambda/L)^m\,
 \frac{q\sin p_1}{2\lambda(1+u/(2-\lambda)^2)}
 =\frac{q\sin p_1}{u}\,[1+O_m(u)] .
$$
It changes sign on reversing the charge or the momentum. Its modulus is asymptotic to $n/\pi$, so its *square divided by $V$* is of order $1/n$. For a lowest wave normal to direction 1 the pure-wall sine vanishes. At $p=0$ remove only the constant wall slot. All three middle directions per colour remain, with precision 2. Their $B(0)$ vanishes at height two because the curl at $p=0$ and both endpoint displacements in the electric brackets vanish. In particular $Q_m(0)=0$ on the physical slots.

**PROVED (failure criterion).** A momentum estimate that removes the sine from the two-wall insertion permits $1/u^2$ in its squared trace. One lowest longitudinal mode then costs order $n^4/V=n$. At the requested side this is order $e^{\sqrt\beta}$. A bound using the largest charged eigenvalue in place of the normalized trace likewise retains a factor of order $n$ before squaring. Keeping the sine in the signed trace gives
$$
 E^G_{2,n,m}\le C(1+m)^{-1/2}.                                      \tag{1}
$$
Indeed [W] lines 35–45, 172–183 give $\|\widehat B(p)\|_{\rm HS}^2\le C(1+u^{-1})$ and $A(p)\succeq c\min(u,1)I$ for $p\ne0$. The two terms of the anticommutator are bounded in Hilbert–Schmidt norm by $\|R(p)\|_{\rm op}\|\widehat B(p)\|_{\rm HS}$. On a folded shell of radius $k=\max_i|\widetilde k_i|\ge1$, $\min(u,1)\ge c k^2/n^2$, there are $O(k^2)$ points, and $1+u^{-1}\le Cn^2/k^2$. The normalized sum is bounded by $C n^{-1}\sum_{k\ge1}\exp(-cm k^2/n^2)\le C/\sqrt m$ by a decreasing integral. The constants are independent of $m,n$. This sharpens the choice-of-band version [W] (15) for this purpose.

## Exceptional configurations of the corrected score

**PROVED.** Let $M_{\max}=C(1+\beta)V(1+m)^{5/2}$. Then $|W_m|\le M_{\max}$ pointwise. In fact $\|M\|_{\rm op}\le m\|B\|_{\rm op}/(2L)$ uniformly by bounded incidence. Each scalar row has at most $C(1+m)^3$ distinct inputs. Its $\ell^1$ norm is at most $C(1+m)^{5/2}$ by Cauchy–Schwarz, also for the periodized matrix. All quaternion input functions have norm at most one. Their derivatives in a single output variable have bounded norm, including the derivative of the common base $w_x^{-1}$ in an entire wall row. Left Haar velocities have divergence equal to the sum of the same-index invariant derivatives. Each derivative of $S$ with respect to a group slot has a uniform bound by plaquette incidence. Summing the divergence, $\beta Y_mS$ and the $O(\beta V)$ bare score gives the claim.

**CITED, CHECKED by row 2308, and applied here.** Put $\mathcal E=\{\max_x d(w_x,w_o)\le 24\pi\beta^{-1/4}\}$. With $n=\lceil e^{\sqrt\beta}\rceil$, [T] lines 157–164 and [C] lines 78–84 imply
$$
 \frac2V\mathbb E[W_m^2;\mathcal E^c]
 \le C(1+\beta)^2(1+m)^5e^{-3\sqrt\beta}.                         \tag{2}
$$
The fixed root is used in this event only. The event is colour-invariant and the unrestricted mean of $W_m$ is zero. Formula (2) bounds an unnormalized second moment. The Ward identity uses the unrestricted measure.

## Two conditional expectations

**PROVED.** Denote the original middle links by $K_e$ in this section to distinguish them from the precision $A$. Write $v_x=T_{1,x}$, $u_x=T_{0,x}^{-1}$, $w_x=v_x^{-1}u_x$, $b_{xy}=v_x^{-1}K_{xy}v_y$. At fixed $K$, $u$ and $v$ are independent copies of the spin law of density proportional to $\exp[-(\beta/2)\sum_{xy}|r_x-K_{xy}r_y|^2]$. Its normalizer $H(K)$ occurs **twice** in the true middle-link marginal $Z^{-1}W_{\rm mag}(K)H(K)^2\,dK$. At fixed $K,u$, changing $v_z$ to $v_zr$ conjugates every $b_{xy}$ and every $w_yw_x^{-1}$ by $r^{-1}$. It rotates the source axis in the score and the Ward insertion and preserves the conditional law. Averaging over $r$ therefore gives $\mathbb E[W_m\mid K,u]=\mathbb E[W_m\mid K]=0$. Thus for the original middle-link projection the variance of the conditional mean is exactly zero and $(2/V)\mathbb E_K\operatorname{Var}(W_m\mid K)=\sigma_{2,m}$. The symmetry argument is conditional. The reflection argument of [T] lines 83–98 uses the Haar projection obtained after integration over middle links. See [T] lines 16–36 and [W] lines 165–170.

**PROVED.** Now integrate the framed middle links $b$ at fixed $w$. The joint action at zero is
$$
 S(b,w)=S_{\rm mag}(b)+\tfrac12\sum_{xy}(|1-b_{xy}|^2+|w_x-b_{xy}w_y|^2).
$$
Let $\rho(w)=Z^{-1}\int e^{-\beta S(b,w)}\,db$ be the density for product wall Haar measure, and put $\bar Y^w_m(w)=\mathbb E[Y_m^w\mid w]$ in left velocity coordinates. The projected soft score is
$$
 \Psi_m(w)=\mathbb E[W_m\mid w]
  =\beta\sum_{e\parallel1}X\cdot\mathbb E[\operatorname{Im} b_e\mid w]
    +\rho(w)^{-1}\operatorname{div}_{w,\rm Haar}(\rho(w)\bar Y^w_m(w)).
                                                                    \tag{3}
$$
To verify the first sign, the physical top plaquette contributes $1-\operatorname{Re}(e^{\theta X}b_e^{-1})$ before the middle-link translation. The derivative of its log weight is $+\beta X\cdot\operatorname{Im}b_e$. The translation $b_e\mapsto b_e e^{\theta X/2}$ is a Haar substitution at fixed $w$ and leaves the integrated derivative unchanged. Integrating the $b$-part of $\operatorname{div}(e^{-\beta S}Y_m)$ gives zero. The $w$-part gives the divergence in (3), including differentiation of the conditional velocity. All these operations differentiate smooth compact integrals at finite $\beta,n$. Consequently
$$
 \sigma_{2,m}=\underbrace{\frac2V\mathbb E_\rho\operatorname{Var}(W_m\mid w)}_{D_{2,m}}
              +\underbrace{\frac2V\mathbb E_\rho\Psi_m^2}_{S_{2,m}} .       \tag{4}
$$
Either disintegration uses the same law. In (4) a specified wall configuration carries a colour orientation and its conditional score can survive.

## The middle-link conditional variance

**PROVED (at the requested width).** For each fixed $m$,
$$
 0\le D_{2,m}\le \min\{2E^G_{2,n,m},\,C(1+m)^{-3/2}\}+o_{\beta;m}(1),
 \qquad n=\lceil e^{\sqrt\beta}\rceil .                              \tag{5}
$$
In particular $\limsup_{m\to\infty}\limsup_{\beta\to\infty}D_{2,m}=0$. This controls the whole conditional fluctuation in (4).

**PROVED (conditional gap).** Let $\delta=\beta^{-1/8}$ and $\mathcal B=\{\max_e|\log b_e|\le\delta\}$, using the principal angle. The top electric plaquette is $1-\operatorname{Re}b_e$, so [W] lines 292–303 give $\mathbb P(\mathcal B^c)\le C V e^{-c\beta^{3/4}}$. At fixed $w\in\mathcal E$, each wall bond has angle at most $2\eta$, $\eta=24\pi\beta^{-1/4}$. Write $a_e=\log b_e$ on the convex product of Euclidean balls $\mathcal B$ and $H_b=2I+d_{\rm sp}^*d_{\rm sp}$ on middle edge fields. The Hessian of $S$ in $a$ at $a=0$ and a constant wall is precisely $H_b$ by the two electric chords and the middle magnetic curls. In each local Hessian entry the change on the product of balls is bounded by $C(\delta+\eta)$ by smoothness of its bounded-length group word, since the electric wall factor depends only on $w_xw_y^{-1}$. Bounded plaquette incidence gives a uniform row and column sum bound of the same order for the Hessian error. The negative logarithm of the Haar Jacobian is a sum of one-slot functions $-2\log(\sin|a_e|/|a_e|)$ with uniformly bounded Hessian here. Since $H_b\ge2I$, the conditional negative log density has Hessian $\succeq\beta(1-o(1))H_b$ throughout $\mathcal B$, uniformly in the aligned $w$ and in $n$. This is a one-sided bound on the middle variables.

**CITED and applied.** Strong convexity on a convex domain gives the Poincaré bound with inverse of the constant lower Hessian as gradient metric. Equivalently, rescale by $H_b^{1/2}$ and apply the scalar strongly log-concave variance inequality. One proof on a smooth convex domain integrates the Neumann Bochner identity for the mean-zero Poisson solution. The boundary term is the nonnegative second fundamental form on the tangential gradient. Cauchy–Schwarz gives the bound. Smooth inner convex approximations and convergence of the integrals give the product-of-balls version. See [W] lines 118–125, 343–347 and [Brascamp and Lieb, §4](https://doi.org/10.1016/0022-1236(76)90004-5).

**PROVED (return to the original law).** For each good $w$ use $\mathbb E[W_m\mid w,\mathcal B]$ as a trial constant in $\operatorname{Var}(W_m\mid w)$. On $\mathcal B$ this costs the truncated conditional variance times $\mathbb P(\mathcal B\mid w)$. On $\mathcal B^c$ the squared deviation is at most $4M_{\max}^2$. On bad $w$ use zero as trial constant. After integration the total normalized exceptional cost is bounded by
$$
 C(1+\beta)^2(1+m)^5
     \big(e^{-3\sqrt\beta}+V^2 e^{-c\beta^{3/4}}\big).               \tag{6}
$$
The exceptional probability in (6) is under the full Wilson law. For $a\in\mathcal B$, the differential of $\exp(a_e)$ in left velocities is $I+O(\delta)$ in each slot. The spectra of $H_b$ and $H_b^{-1}$ are uniformly bounded above and away from zero by the curl incidence bound. Hence passing from log gradients to left gradients in the $H_b^{-1}$ metric costs a factor $1+O(\delta)$. Put $g=\nabla^L_b P_m$, $P_m=S'_0+Y_mS$. The components of $\nabla^L_b\operatorname{div}Y_m$ are bounded by a constant depending only on $m$, since each is a sum of derivatives of smooth quaternion products over a fixed stencil. Using $W_m=\operatorname{div}Y_m-\beta P_m$ and $|s+t|^2\le(1+\beta^{-1/4})|s|^2+(1+\beta^{1/4})|t|^2$ in this gradient metric gives
$$
 D_{2,m}\le (1+o(1))\,\frac{2\beta}{V}\mathbb E\,g^*H_b^{-1}g
             +o_{\beta;m}(1).                                      \tag{7}
$$
The expectation is now unrestricted. Only a nonnegative gradient square has been extended to the whole law.

**PROVED (local comparison in (7), using the block estimate of [W]).** Choose a constant $\Lambda>\|H_b\|$ independent of $n$, put $r=1-2/\Lambda$, and, for a fixed integer $k\ge1$, set
$$
 p_k(H_b)=\Lambda^{-1}\sum_{j=0}^{k-1}(I-H_b/\Lambda)^j
                       +\tfrac12 r^k I .
$$
The scalar geometric series on $[2,\Lambda]$ gives $0\le p_k(H_b)-H_b^{-1}\le r^k I/2$. This polynomial is finite range. The density at $x$ of $g^*p_k(H_b)g$ is a fixed finite sum of products of smooth local gradient components. Every component vanishes at the flat orbit because the total $S'_0$ is stationary there and both $Y_m$ and $dS$ vanish there. This statement concerns the derivative of the *entire* $P_m$ with respect to a specified middle link, including every incidence at that link. The density and its first derivatives consequently vanish at flat. Right-translate a local wall base to 1. Taylor's formula and the electric columns and paths of [W] lines 194–200 bound the absolute value of this density by $C_{m,k}$ times the sum of nearby plaquette actions. Explicitly, each factor of $g$ is bounded by the sum of the local link and relative-wall chord lengths by smoothness, each relative chord is bounded by a fixed path of electric chords, and the product of two such sums is bounded by the sum of their squares times a fixed path count. The quadratic term inherits the same domination by the quadratic energy.

For these densities the block-pressure argument in [W] lines 202–215 applies with $q_x=0$ and with either sign of the density. Its input is precisely the just-verified local domination and fixed range. Tilt the action by $-t\sum_x f_x$ for this density $f$. Across blocks of sides comparable to $R=\lceil\log^2(2+\beta)\rceil$, discard collar tilts, paying their absolute value by the reserved collar energies for small fixed $|t|$. Bound the untilted pressure from below by tethering the collar. The block Gaussian replacement costs $o_{\beta;m,k,t}(1)$ per site, since the dimension is $O(R^3)$, the exponent Taylor error is $O_{m,k,t}(R^3\beta^{-1/5})$ and the chart exterior beats the block normalization. The Gaussian collar changes cost $O_{m,k,t}((\log R)/R+(\log\beta)/R^3)$ per site. The Gaussian tilt has a bounded energy-relative Hessian by the quadratic domination, so its log determinant divided by $tV$ differs from the Gaussian mean per site by $O_{m,k}(|t|)$. Convexity sandwiches the first derivative between the two resulting difference quotients. Taking $\beta\to\infty$ at fixed $t$, then $|t|\downarrow0$, compares this *local expectation* to its unit-coupling Gaussian quadratic jet, uniformly in $n$.

Write $P_b$ for projection onto the middle tangent slots. The linearization of $g$ is $P_bD_m x$ at $x=(a,\phi)$. Thus the Gaussian expectation per site just obtained is $V^{-1}\|p_k(H_b)^{1/2}P_b A^{1/2}Q_m\|_{\rm HS}^2$. Since $P_b A P_b^*=H_b$, the operator $H_b^{-1/2}P_b A^{1/2}$ has orthonormal rows on the physical tangent space. Its operator norm is one. Replacing $p_k$ by $H_b^{-1}$ costs at most $r^k\|H_b\|\|Q_m\|_{\rm HS}^2/(2V)$ in this trace. Combine with (7), take $\beta\to\infty$ at fixed $m,k$ and then send $k\to\infty$, using (1). This proves the $2E^G$ bound in (5). The comparison acts on a middle-link gradient in a massive inverse metric. The whole-chart Haar defect $\|\nabla^2U(0)-I\|\ge hn^2/(2\pi^2\beta)$ in rooted logarithms, [J] lines 116–122, is compatible with this partial estimate.

For the second bound in (5), the same squared norm after $k\to\infty$ is $V^{-1}\|H_b^{-1/2}P_b D_m A^{-1/2}\|_{\rm HS}^2$. At height two $B(0)=0$ even before the constant-wall quotient, and the bounded-range symbol satisfies $\|B(p)\|\le C\sqrt{u(p)}$ by the mean-value theorem. Write $v(p)=\min(u(p),1)$. The formula for $D_m$ bounds its norm at $p\ne0$ by $C\sqrt{u(p)}\,e^{-cmv(p)}$, whereas $\|A(p)^{-1/2}\|\le C/\sqrt{v(p)}$. The quotient $u/v$ is bounded on the Brillouin zone. Thus the squared norm per momentum is at most $C e^{-cmv(p)}$ in fixed dimension and is zero at $p=0$. On the folded shells its average is bounded by $C n^{-3}\sum_{j\ge1}j^2e^{-cmj^2/n^2}\le C m^{-3/2}$. The last step uses $j^2e^{-a j^2}\le C a^{-1}e^{-a j^2/2}$ and a decreasing Gaussian integral. This proves (5).

## A transfer bound for a signed insertion

**PROVED.** Slice in direction 1. A slice has $n^2$ sites $z$ with $p_z=(v_z,u_z)\in S^3\times S^3$ and tangential middle links. Across the next slice with data $p'$, the electric packet centres are $p$ and $q=kp'$, where $k_z$ are the original normal middle links. Their Haar integral also transports the tangential magnetic packets. The undeformed crossing is the inner product of two projected packet vectors $P_{\rm g}\Phi$, where $P_{\rm g}$ averages the local middle-site gauge representation. Multiply each slice vector by the square root of the within-slice weight. Denote the operator taking a slice amplitude to its integral against these vectors by $C$. Finiteness of the physical measure and bounded packet norms make $C$ Hilbert–Schmidt. The partition function is $\operatorname{Tr}[(C^*C)^n]$. These are precisely the crossing and projection of [T] lines 83–98, checked in [C] lines 30–38.

We will insert a real polynomial $j(p,q)=-j(q,p)$, invariant under simultaneous local left gauges and a sum of terms of bidegree $(1,1)$ or $(2,2)$. All polynomials below use these ambient real coordinates. On the electric Gaussian packet Hilbert space put $a_i=\xi_i+(2\beta)^{-1}\partial_i$ and $a_i^*=\xi_i-(2\beta)^{-1}\partial_i$. The packet centred at $p$ satisfies $a_i\psi_p=p_i\psi_p$. Also $[a_i,a_j^*]=\delta_{ij}/\beta$. Form $\mathcal K$ by replacing $p$ by $a^*$ and $q$ by $a$ in each monomial, placing all creation operators on the left. Antisymmetry makes it skew on the real Hermite basis. Equal numbers of creations and annihilations preserve each finite-dimensional total Hermite degree. The direct-sum skew-adjoint realization generates an orthogonal group. The packets belong to the domain of $\mathcal K^2$. The translated Gaussian ground state's generating exponential gives squared norm $e^{-\lambda}\lambda^l/l!$ in total degree $l$, with $\lambda=\beta\sum_z|p_z|^2$. The restrictions of $\mathcal K^2$ to these degrees have polynomially bounded norms. This bound is uniform on the compact set of centres at any fixed $n,\beta$. Act by the identity group on the magnetic factors. Gauge invariance of $j$ gives commutation with $P_{\rm g}$ by orthogonal covariance of the creation and annihilation operators.

The kernels with endpoint parameters $r,s$ are Gram kernels of $e^{r\mathcal K}P_{\rm g}\Phi$ and $e^{s\mathcal K}P_{\rm g}\Phi$. For a twist $t$ on each directed crossing the full trace obeys the Schatten Hölder bound
$$
 |Z(t)|=\left|\operatorname{Tr}[(C^*e^{t\mathcal K}C)^n]\right|
 \le\|C^*e^{t\mathcal K}C\|_n^n
 \le\|C\|_{2n}^{2n}=Z(0).
$$
The trace is real, equality holds at zero, and the domain bounds allow two derivatives there under the finite-volume integrals. In particular $Z''(0)\le0$. Positivity at zero and unitarity establish the direction for the twist under the integrated middle-link kernel.

For each crossing **before integration over its $k$**, the first kernel derivative divided by the undeformed kernel is exactly $j(p,kp')$. This follows by applying $a$ to the ket and $a^*$ to the bra. Commuting annihilators past creators in $\mathcal K^2$ gives its symbol
$$
 j^2+\beta^{-1}\langle D_qj,D_pj\rangle+
 (2\beta^2)^{-1}\langle D_q^2j,D_p^2j\rangle_{\rm HS}.
$$
Indeed a contraction of one indexed pair differentiates each monomial once and supplies $\delta_{ij}/\beta$. The second-order Taylor sum with the factor $1/2!$ counts the unordered double contractions, and higher derivatives vanish. Thus for the *original* joint Wilson probability, with $d$ running over the $n$ crossings,
$$
 \operatorname{Var}\!\left(\sum_d j(p_d,k_dp_{d+1})\right)
 \le\mathbb E\sum_d\left[-\frac1\beta\langle D_qj,D_pj\rangle
       -\frac1{2\beta^2}\langle D_q^2j,D_p^2j\rangle_{\rm HS}\right].       \tag{8}
$$
The square of the sum comes from differentiating the product. The $j^2$ on a single crossing is part of that square. $Z'(0)=0$ supplies centring. All derivatives on the right are ambient derivatives of the specified symbol.

### The compact wall current in a transverse band

**PROVED.** For a real symmetric transverse Fourier projection $P$ define
$$
 O_P=\beta\sum_{d,z,y}P_{zy}\langle w_{d,z},Xw_{d+1,y}\rangle ,
 \qquad w_{d,z}=\bar v_{d,z}u_{d,z}.
$$
This is invariant under the common right wall rotation. For a real unit quaternion $a$ set $F_a(p)=a\cdot w$. It is the quadratic polynomial $p\cdot M_a p/2$ of [T] lines 38–48, with $\|M_a\|=1$. For two orthogonal directions $a,b$ use in (8) the skew symbol
$$
 j=\beta\{\langle F_a(p),P F_b(q)\rangle-
                 \langle F_b(p),P F_a(q)\rangle\}.
$$
Since $F_a(kp')=F_a(p')$, this insertion involves the physical wall spins. Write $s(v)=\|P F_a(v)\|^2+\|P F_b(v)\|^2$. The first derivative in $p$ has squared norm at most $4\beta^2 s(q)$ by $|M_a p_z|=\sqrt2$. The second derivative in $p$ is block diagonal in the slice sites, with squared Hilbert–Schmidt norm at most $16\beta^2 s(q)$ by $\|M_a\|_{\rm HS}=\sqrt8$. The same bounds apply interchanging $p,q$. Cauchy–Schwarz in (8) therefore gives at most $(2\beta+4)\sum_d\mathbb E[s(p_d)+s(p_{d+1})]$ for the variance.

**CITED and applied.** For every real mean-zero spatial test $f$, [T] lines 112–126 give the full linear moment bound
$$
 \log\mathbb E e^{t(f,F_a)}\le
 2(\beta+1)t^2(f,\mathcal L^+f)/\beta^2,\qquad \mathcal L=\nabla^*\nabla.
$$
Substitute $g=t\mathcal L^+f/\beta$ in [T] (9). This step uses more information than the pairwise distance tail. In particular if $P$ removes the transverse constant, each row of $P$ on a single slice is an allowed test, and
$$
 V^{-1}\sum_d\mathbb E\|PF_a(p_d)\|^2
 \le \frac{4(\beta+1)}{\beta^2}\,\mathcal I(P),\qquad
 \mathcal I(P)=\frac1V\sum_{p\ne0}\frac{|\widehat P(p_\perp)|^2}{u(p)} .
$$
Left multiplication by $X$ is skew and is a direct sum of two plane rotations on $\mathbb R^4$ (take the basis $1,X,Y,XY$ with $Y\perp X$ imaginary unit). Hence $O_P$ is the sum with signs of two of the preceding component insertions. The triangle inequality in $L^2$ and the equal per-pair bounds give
$$
 V^{-1}\operatorname{Var}O_P
 \le128\,\frac{(\beta+2)(\beta+1)}{\beta^2}\,\mathcal I(P)
 \qquad (\widehat P(0)=0).                                         \tag{9}
$$
For $P=I-P_0$, where $P_0$ projects on the transverse constant, $\mathcal I(P)\le1$ by [T] lines 128–134. For $0<|p_\perp|\le q_0\le1$ the folded transverse shell estimate gives $\mathcal I(P)\le Cq_0$. At radius $j\ge1$ there are $O(j)$ points, $u(p)\ge c(j^2+k_1^2)/n^2$, and $\sum_{k_1}(j^2+k_1^2)^{-1}\le C/j$. There are $O(n q_0)$ nonempty shells.

**PROVED (the transverse constant line).** With unitary spatial Fourier transform, reality and skewness replace $e^{ip_1}$ by $i\sin p_1$ in $O_{P_0}$. Its $p=0$ summand vanishes identically, for every unrooted configuration. For each remaining $p=(p_1,0,0)$ the real and imaginary parts of a component $\widehat F_a(p)$ are mean-zero linear tests. The preceding exponential bound, integrated against the fourth-moment tail, gives $\|\widehat F_a(p)\|_4\le C(\beta u(p))^{-1/2}$ for $\beta\ge1$. Thus
$$
 \|O_{P_0}\|_2\le C\sum_{p_1\ne0}|\sin p_1|/u(p_1,0,0)
 \le C n\log(2n).
$$
The last bound uses the folded harmonic series. It costs $C\log^2(2n)/n$ in variance per site. Combining with (9) shows
$$
 \begin{split}
 \limsup_{\beta\to\infty}\operatorname{Var} O_I/V&\le128,\\
 \operatorname{Var} O_{|p_\perp|\le q_0}/V
    &\le C\{q_0+\log^2(2n)/n\},\qquad \beta\ge1,\ n\ge3 .          \tag{10}
 \end{split}
$$
Here and below the single limit uses the specified $n(\beta)$. The collective line estimate retains its $n$ dependence.

## An order-one bound for the full corrected variance

**PROVED.** Let $J_{\rm top}=\beta\sum_{e\parallel1}X\cdot\operatorname{Im} b_e$ be the physical score before the prescribed harmonic lift. Write $O=O_I$ and $j=\beta\sum_z f(p_z,q_z)$ on a crossing, with
$$
 f(p,q)=\langle vX,q_v\rangle-\tfrac12\langle\bar vu,X\bar q_v q_u\rangle,
 \qquad p=(v,u).
$$
It is a skew polynomial of precisely the two bidegrees in (8). For $q=kp'$ the sum of its insertions is $J_{\rm top}-O/2$, with the sign of (3). Its contact is site diagonal. The coefficient of $\beta$ per bond is
$c(p,q)=-\langle D_q f,D_p f\rangle$. It equals $1/2$ on the entire physical diagonal $p=q$. Indeed simultaneous left rotation and a common right rotation of the $u$ slot take such a pair to $v=u=1$ without changing $f$ or its gradient norms. There $D_q f=(X/2,X/2)$ in the ambient quaternion slots and $D_p f=-D_q f$. Also $c$ is symmetric under $p\leftrightarrow q$. Its derivative in $q$ along the product of spheres vanishes at $q=p$, since its diagonal value is constant and both partial derivatives there agree. This cancellation excludes an $O(\sqrt\beta)$ contact error.

For an explicit bound put $F(v,u)=\bar vu$. On physical centres $\|DF\|\le\sqrt2$ and $\|D^2F\|\le1$ by the product rule and quaternion norm multiplicativity. The latter is the bilinear operator norm. Consequently
$$
 |D_p f|,\ |D_q f|\le2,\quad
 \|D_{qq}f\|,\ \|D_{pp}f\|\le\tfrac12,\quad \|D_{pq}f\|\le2,\quad
 \|D_{pqq}f\|\le1,\quad D_{qqq}f=0.
$$
The product rule gives $|D_q c|\le5$, $\|D_q^2c\|\le4$. A product geodesic from $p$ to $q$ on the unit spheres has speed $\ell\le\pi|p-q|/2$ and ambient acceleration of norm at most $\ell^2$ with time parameter in $[0,1]$. Taylor expansion along it now gives $c(p,q)\le\tfrac12+(9\pi^2/8)|p-q|^2$. The double-contraction contact is at most one in absolute value, because each same-side Hessian has Hilbert–Schmidt norm at most $\sqrt8/2$. Equation (8) therefore gives
$$
 \frac1V\operatorname{Var}(J_{\rm top}-O/2)
 \le \frac\beta2+1+\frac{9\pi^2}{8}\,\frac{\beta}{V}
                \mathbb E\sum_{e\parallel1}|p_x-k_ep_y|^2 .         \tag{11}
$$

**PROVED (paying and cancelling the leading contact).** Set $t_\beta=\beta\mathbb E(1-\operatorname{Re}b_e)$ for any top electric plaquette. Spatial symmetries and exchange of the two identity walls give equal expectations on all six electric plaquettes per site. Applying the local expectation comparison proved above to the density of $S$ itself gives $\beta\mathbb E S/V=(12V-3)/(2V)+o(1)$. There are $9V$ real middle-link slots and $3(V-1)$ real wall slots after the quotient. The Gaussian energy is half their whitened squared norm. The requirements on this tilt follow directly from $s_p\ge0$ and the fixed plaquette range. Thus $\limsup t_\beta\le1$ and the last expectation in (11), including $\beta/V$, equals $4t_\beta$ by the two electric chords.

The lift has velocity $Z_b$ given by $b_eX/2$ on the direction-1 links and zero elsewhere. Exactly $J=J_{\rm top}+\delta_\beta Z_b$. Since $O$ depends only on $w$, $\mathbb E[O\,\delta_\beta Z_b]=0$. Also the two representations give the same partition function at every source by Haar translation. Twice differentiating this **equality** gives
$$
 \operatorname{Var}(J-O/2)-\operatorname{Var}(J_{\rm top}-O/2)
   =\operatorname{Var}J-\operatorname{Var}J_{\rm top}
   =\mathbb E(K-K_{\rm top}),\qquad
 K_{\rm top}=\beta\sum_{e\parallel1}\operatorname{Re} b_e .         \tag{12}
$$
For the lifted contact, each of the two direction-1 electric terms has second derivative at most $1/4$ in the unscaled action, since its moving factor has speed $1/2$. A middle magnetic $(1,i)$ plaquette has second derivative $-\operatorname{Re}(L'[X,[X,T']])/4$ with $L'=b_1(x+e_i)^{-1}b_i(x)^{-1}b_1(x)$ and $T'=b_i(x+e_1)$, as follows by differentiating [W] lines 381–386. Its absolute value is at most $|\operatorname{Im}L'||\operatorname{Im}T'|$. Telescope the three factors of $L'$ and use Cauchy–Schwarz against $|T'-1|$. Each of the three expectations is at most $\mathbb E|b_e-1|^2=2t_\beta/\beta$ by spatial symmetries. There are two such magnetic plaquettes per site. We obtain
$$
 \mathbb E(K-K_{\rm top})/V\le-\beta/2+13t_\beta.
$$
The $\beta/2$ in (11) cancels. In particular $\limsup V^{-1}\operatorname{Var}(J-O/2)\le14+9\pi^2/2$. With (10), the triangle inequality gives the explicit height-two bound
$$
 \limsup_{\beta\to\infty}\frac2V\operatorname{Var}J
 \le B_*:=2\left(\sqrt{14+9\pi^2/2}+\sqrt{32}\right)^2 .           \tag{13}
$$

**PROVED (return to exactly $Y_m$).** Denote the uncorrected Gaussian variance by $E^G_{2,n,0}$, equivalently (14) of [W] with $R=I$. In the exact Ward identity $H_2$ cancels when the two choices $Y_m$ and zero are subtracted. The local expectation comparison for $U_2$ of [W] lines 185–217 thus gives at fixed $m$
$$
 \sigma_{2,m}-\frac2V\operatorname{Var}J
   =U_2(Y_m)-U_2(0)
   =E^G_{2,n,m}-E^G_{2,n,0}+o_{\beta;m}(1).
$$
All terms here use the same height and the same law. By (1), (13), and $E^G_{2,n,0}\ge0$, the full interacting variance satisfies
$$
 0\le\limsup_{m\to\infty}\limsup_{\beta\to\infty}
       \sigma_{2,m}(\beta,\lceil e^{\sqrt\beta}\rceil)\le B_* .     \tag{14}
$$
In particular this estimate improves the order-$\beta$ upper bound in [W] lines 233–240 on this sequence of widths. Its constant exceeds $1/50$.

## The remaining signed covariance and the order of limits

**PROVED (identification on the Gaussian quotient).** Conditional on $\phi$, the Gaussian middle field is $a=\nabla\phi/2+v$ with independent centred $v$ of precision $H_b$. Here $\nabla_i=1-T_i$. This follows by completing the square, as in [T] lines 148–155. Write $L_\partial\phi=(\nabla\phi/2,\phi)$. The conditional mean of the centred Gaussian score has quadratic matrix $-L_\partial^*D_m L_\partial/2$. Integrating $v$ adds a constant independent of $\phi$. For a charged component at $p\ne0$ the whitened signed Hessian of this quadratic (with the factor $-1/2$ outside) is
$$
 \frac{2}{u}L_\partial^*D_m L_\partial
       =\frac{q\sin p_1}{u}+O(m\sqrt u)\quad (p\to0).
$$
Indeed $A L_\partial=(0,u/2)$ at each momentum and
$\|(R-I)L_\partial\|\le m\|A L_\partial\|/L$. Also $B(0)=0$ and $B(p)$ is a finite trigonometric polynomial, hence $\|B(p)\|\le C\sqrt u$. In $L_\partial^*B L_\partial$ the magnetic curl and the interior electric bracket vanish. The endpoint term is $q\sin p_1/2$. In $O_P/2$ the linear wall term sums to zero on the torus. The quadratic term in unit-coupling Gaussian variables is
$-\tfrac12\sum_x X\cdot(\phi_x\times(P T_1\phi)_x)$. Thus $+O_P/2$ has exactly the leading sign and coefficient of the projected Wilson score jet on the modes retained by $P$. This checks what (10) controls. At finite momenta the stencil filter and the averaged middle-link and wall-divergence terms in (3) still matter.

**PROVED (mode check on (5)).** Independently whiten the conditional coordinates $v,\phi$ and write the resulting blocks of $Q_m$ with indices $v,\phi$. On each real mode space, Gaussian pairing gives $V^{-1}(\|Q_{vv}\|_{\rm HS}^2+2\|Q_{v\phi}\|_{\rm HS}^2)$ for the conditional fluctuation and $V^{-1}\|Q_{\phi\phi}\|_{\rm HS}^2$ for the variance of the conditional mean, both with the factor $2/V$ already included. The sum is exactly the Gaussian residual. At a lowest longitudinal wave $Q_{vv}=O(\sqrt u)$ and $Q_{v\phi}=O(1)$, since the two normalization factors for these blocks are bounded on $v$ and of order $1/\sqrt u$ on $\phi$, and $\|D_m(p)\|\le C\sqrt u$. The $1/n$ contribution found above is in the wall block. The conditional term costs only $O(1/V)$ on that wave. At zero momentum only the middle block is present and it vanishes. This distinguishes a small conditional variance from smallness of the full signed variance.

**PROVED (unpaid term).** Choose $q_m=(1+m)^{-1/2}$ and let $P_m^\perp$ project on $|p_\perp|\le q_m$, including the transverse constant. In the actual wall marginal set
$$
 R_m^\partial(w)=\Psi_m(w)-\tfrac12 O_{P_m^\perp}(w).
$$
Since $W_m-\Psi_m$ is orthogonal in $L^2$ to every square-integrable function of $w$, the triangle inequality in that space gives
$$
 \left|\sqrt{\sigma_{2,m}}-
           \sqrt{\frac2V\operatorname{Var}_\rho R_m^\partial}\right|^2
 \le D_{2,m}+\frac1{2V}\operatorname{Var}_\rho O_{P_m^\perp}
 \le 2E^G_{2,n,m}
       +C\left((1+m)^{-1/2}+\frac{\log^2(2n)}n\right)+o_{\beta;m}(1).
                                                                    \tag{15}
$$
In particular all terms on the right vanish in the requested iterated limit. A proof that the remaining variance per site vanishes would finish height two. Equations (3) and (15) specify the variance, including its nonlinear middle-link response. The transverse Fourier estimate (10) applies to the displayed compact wall bilinear. Applying it to the entire conditional mean in (3) would assume the missing covariance comparison. A pointwise error $a_{\beta,m}$ in a covariance bound costs up to $O(a_{\beta,m}n^3)$ after summation. Even an envelope $c_{\beta,m}(1+|y|)^{-3}$ costs $O(c_{\beta,m}\log n)=O(c_{\beta,m}\sqrt\beta)$ by the cubic shell count. These are failure criteria for a proposed bound on the remainder.

**PROVED (control for using alignment alone).** In a separate translation-invariant probability model, at fixed $m$ choose a sufficiently small $p_*>0$, and take allowed longitudinal momenta $p_n\to p_*$. Take an independent uniform spatial phase $\alpha$ and a fair helicity $\epsilon=\pm1$. With $X=e_1$ let
$$
 h_x=e_2\cos(p_nx_1+\alpha)+\epsilon e_3\sin(p_nx_1+\alpha),\qquad
 w_x=\cos t+h_x\sin t,\qquad t=\beta^{-1/2}.
$$
Set $b_{x,i}=(w_xw_{x+i}^{-1})^{1/2}$ using the short square root. One may conjugate the configuration by a common Haar rotation and append a common Haar right factor to the wall. This control has $d(w_x,w_o)\le2/\sqrt\beta$. Up to $\eta=2/\sqrt\beta$ the stated one-point upper bound is at least one, and beyond this threshold the event has probability zero. For example $X\cdot\operatorname{Im}(w_xw_{x+1}^{-1})$ before the common conjugation is $-\epsilon\sin^2t\,\sin p_n$ at *every* site.

Even the corrected score for this control has $\operatorname{Var}\sum_x A_{m,x}\ge c_m V^2$ for large $\beta$. To see this, its tangent is $tL_\partial h$. The quadratic coefficient per site in $P_m$ is the one just computed, equal to $\epsilon\sin p_n/2+O(m|p_n|^3)$ for this real helix. Choose $p_*$ small at fixed $m$ to retain a nonzero coefficient. The per-site remainder in $\beta P_m$ is $O_m(\beta t^3)$ by Taylor expansion of the fixed-range words and $\beta t^2=1$. The divergence vanishes at the flat orbit by axis reversal and has per-site total error $O_m(t)$ by smoothness. Reversing helicity reverses the limiting score per site. A common conjugation leaves a nonzero mean square since the axis has nonzero projection on a set of rotations of positive Haar measure. This is a control law for the inference from the one-point tail. In (2) and (6) the Wilson tail was used only to price an exceptional event. In (8)–(10) the signed variance uses a separate partition-function insertion.

**PROVED (one slowly growing stencil).** The fixed-$m$ proofs already give the iterated limits. One explicit choice for the bounds above is $m=\lfloor\log(2+\beta)\rfloor$, with $k=m$ in (7). Here is the uniformity check for the local pressure comparisons. All differentiated quaternion words have bounded degree independent of $m,k$. Row sums of $M$ cost $O((1+m)^{5/2})$, and those of $p_k(H_b)$ cost $O((1+k)^{3/2})$ by its bounded operator norm and range. A fixed number of differentiations, products, bounded-incidence sums and paths of length $O(m+k+1)$ gives polynomial bounds in $1+m+k$ for the local constants, support sizes and overlap costs. This also covers the local contacts in $U_2(Y_m)$, by [W] lines 189–200, 217–219. In the block proof use $R=\lceil\beta^{1/100}\rceil$ and $|t|=(\log(2+\beta))^{-M_0}$ for a sufficiently large fixed $M_0$. It may dominate all these finitely many polynomial degrees, including the square of the tilt's energy bound in the Gaussian log-determinant error. The discarded tilt is absorbed by the collar energies. The chart Taylor cost is a polynomial in $\log(2+\beta)$ times $R^3\beta^{-1/5}$. The exterior suppression $\beta^{1/5}/(R\,\operatorname{polylog}\beta)$ dominates $R^3\operatorname{polylog}\beta$ in the block normalization. The boundary costs per site times $1/|t|$ are $O(\operatorname{polylog}(\beta)/R)$, and the Taylor costs still vanish after that division. The one-slot divergence-gradient constants in (7) are polynomial for the same reason. These estimates justify the local transfers for this choice, and $r^k\to0$. Alternatively one can stay with fixed stencils until each fixed-$m$ transfer error is smaller than $1/m$.

For this $m(\beta)$, (1) gives the Gaussian residual error $O(1/\sqrt{\log(2+\beta)})$. The exceptional costs are bounded by (6) with $(1+m)^5=O(\log^5(2+\beta))$. Both the conditional variance (5) and the right side of (15) tend to zero. Equation (14) gives $\limsup_\beta\sigma_{2,m(\beta)}\le B_*$. The certified slack for the full score against $1/50$ from this upper bound is $1/50-B_*<0$. No positive margin or vanishing estimate for $\operatorname{Var}_\rho R_m^\partial/V$ follows.

**CHECKED (Codex author and mathematical reviewers for this row).** The signs in (8) also follow for the elementary rotation $j=\beta\langle vX,q_v\rangle$ directly from the packet overlap of two relatively rotated $v$ slots. Its second log derivative is $-\beta\langle v,q_v\rangle$, as given by the single-contraction term. The conditional gradient estimate and the cancellation in (11)–(12) were re-derived in read-only passes during this probe. They are author-level checks. The proof uses analytic inequalities and symbolic identities, with no finite numerical instance or computer enumeration as a premise. The SSH memory preflight for an optional Lean replay was denied before any memory reading. No Lean job or numerical simulation ran. There is no `#print axioms` output.

**CITED (scope).** The deficit in [J] lines 66–83 subtracts two curvatures evaluated under different Wilson measures at heights 2 and 128. This row bounds one term under the height-two identity-wall law. The spatial transfer trace implements its three periodic spatial directions. A growing-height pinned-wall estimate or a partition function periodic in the fourth direction would require another law and further estimates.

RESULT: PROVED at $n=\lceil e^{\sqrt\beta}\rceil$ that the full corrected variance has the finite upper bound (14), that its conditional fluctuation at fixed wall satisfies (5) with the smaller of $2E^G_{2,n,m}$ and $C(1+m)^{-3/2}$ up to $o_{\beta;m}(1)$, and that the compact signed wall current in the transverse soft band satisfies (10). The proposed zero limit and a positive $1/50$ margin remain unproved. The first unproved step is vanishing of $(2/V)\operatorname{Var}_\rho R_m^\partial$ in (15).
