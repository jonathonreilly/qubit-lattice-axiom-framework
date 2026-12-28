# CC242. A positive transfer edge can miss the whole interior gradient test

28 December 2026 UTC. Same-family exploratory argument. We test [BC241 (5)](cut241.md) and the weaker lower restricted to its own predictions $g_t$. Both can fail in the presence of a positive physical edge on the entire centered invariant space, even with the marked estimate (3) and the same cut. The second example below keeps the Gaussian crossing, SU(2) links, common gauge invariance and arbitrarily large spatial tori. It replaces the Wilson endpoint weight by two orbit measures with a designated region. Sections 7–8 give one family of smooth positive spatial multipliers that misses the bound on every fixed interior time window. No Wilson lower or disproof follows.

## 1. A compact calculation

Set $M=4m$, $\beta=4\log M$, $a=e^{-2\beta}=M^{-8}$, $b=M^{-7}$. Take the BC241 pair construction with endpoint measure $\delta_{+1}+b\delta_{-1}$ in one dimension. The masses of $++$, $--$, $+-$ and $-+$ are proportional to $1,b^2,ab,ab$. Its stationary chain is the conditional law of the second sign given the first. The exit probabilities from minus and plus are $1/(M+1)$ and $M^{-15}/(1+M^{-15})$. The only centered eigenvalue $\lambda$ is one minus their sum. Thus $-m\log\lambda\to1/4$ and $W=1-\lambda^2\sim 1/(2m)$. Every normalized wait leaves the sign unit unchanged. The unscaled probability $p$ of minus is asymptotic to $M^{-14}$.

Use $I=[1/4,3/4]$, $\tau=t(1-t)$ and $x=(z+1)/2$. Conditional on the pair, $x$ is Gaussian of variance $\tau/(4\beta)$ at $1,0,1-t,t$, respectively. Let $w_{ij}$ be the four **joint** densities of the pair label and the intermediate observation, so $\nu_t=\sum w_{ij}$. Uniformly on $I$, with $u=1/5$,
$$
 \int_{x\ge u} w_{--}\le M^{-14-32u^2},\qquad
 \int_{x\le u} (w_{+-}+w_{-+})\le 2M^{-15-32(1/4-u)^2}.       \tag{1}
$$
The Gaussian tail exponent in units of $\log M$ is $8(x-\text{mean})^2/\tau$, and $\tau\le1/4$. Thus the overlap integral of the minimum of either mixed density and $w_{--}$ is $O(M^{-15-.08})$. Also $\int_{x\le .21}w_{++}\le M^{-32(.79)^2}$. A step going from one to zero on $[.20,.21]$ has variance $\sim p$ and gradient cost divided by $\beta$ at most $C M^{-15-.0512}/\beta$, since $32(.25-.21)^2=.0512$. The pointwise infimum at every $t\in I$ misses order $1/m$.

## 2. The actual moving predictions also miss the rate

This argument allows arbitrary compact endpoint orbits carrying the two labels. Use the exact centered unit $f=(1_{-}-p)/\sqrt{p(1-p)}$. Write $r,s'$ for the respective posterior probabilities of a minus endpoint given $z$, $A(r)=p+(1-2p)r$. By conditional independence $\nu_t r s'=w_{--}$, $\nu_t(1-r)s'=w_{+-}$. For $G=\sqrt{p(1-p)}\,g_t$ the BC241 formula gives
$$
 G+p=\frac{A(s')r+A(r)s'}{A(r)+A(s')},\qquad
 \partial_r G=\frac{2 A(s')^2}{(A(r)+A(s'))^2},
 \qquad |\partial_r G|^2\le C(s'+p)/r .                       \tag{2}
$$
Use $p<1/4$ and $0<r,s'<1$. The other derivative is obtained by interchanging the arguments.

For $\Phi(r)=-r\log r$, the heat equations of BC241 give
$$
  \partial_t E_{\nu_t}[(s'+p)\Phi(r)]
   = E_{\nu_t}[(s'+p)|\nabla r|^2/r]/(2\beta).                \tag{3}
$$
Indeed the factor $F_{1-t}(s'+p)$ solves the backward heat equation, while $(\partial_t-\Delta/(2\beta))(F_t\Phi(r))=-F_t\Phi''(r)|\nabla r|^2/(2\beta)$. Integrate by parts in the common coordinates. Compact nonempty endpoint supports give Gaussian tails and at most exponential growth of inverse posteriors on this window at each fixed cutoff. The reversed identity uses time $1-t$.

Suppose $p=M^{-14+o(1)}$, each mixed mass is $O(p/M)$ and both overlaps in (1) are $O(p M^{-1-\eta})$ for some fixed $\eta>0$. Then $E_{\nu_t} p\Phi(r)\le p^2\log(1/p)$ by concavity. For the other term put $X=w_{+-}/w_{--}$ under normalized $w_{--}$, of total mass $p(1-O(1/M))$ before normalization. Then
$$
 E_{\nu_t}s'\Phi(r)=\int w_{--}\log(1+X),\quad
 E X=O(M^{-1}),\quad E\min(1,X)=O(M^{-1-\eta}).
$$
On $X\le1$ use $\log(1+X)\le X$. On $X>1$ with probability $d$, Jensen costs $d\log(1+E X/d)=O(M^{-1-\eta}\log M)$, by monotonicity in $d$ and continuity at zero. Apply (2)–(3) and the reverse estimates to get
$$
 \int_I E_{\nu_t}|\nabla g_t|^2\,dt/\beta
     \le C\big[p\log(1/p)+M^{-1-\eta}\log M\big]=o(1/m).     \tag{4}
$$
The variance is $1+o(1)$ uniformly by BC241 (1). Thus the conclusion holds even on the predictions of one common physical eigenunit. The factor $s'$ in (3) keeps all coordinates on a single joint law and avoids a dimension payment.

## 3. An SU(2) control at arbitrary volume

Use the same $M,\beta$ and $L=\lceil\beta^{1/5}\rceil$ on any spatial torus of side $s\in8\mathbb N$, $s\ge4L$. Use one box of side $L$ and its internal edges $D_0$. Take endpoint measures $\mu_+$ and $\mu_-$ uniform on the vertex gauge orbits of $1$ and $A$ respectively, by pushforward of independent vertex probability Haar. Use the BC241 Gaussian kernel on all links. We specify $A$ and the coefficient $b$ of $\mu_-$ below.

Write $A_e=\sqrt{1-u_e^2}+\mathbf i u_e$. Take real $u$ supported strictly inside the box, divergence free, with
$$
 \sum_e|A_e-1|^2=4,\qquad
 \max|u_e|\le C L^{-3/2},\qquad \max|\nabla_{\rm lat}u_e|\le C L^{-5/2}.
$$
For a fixed smooth nonzero bump compactly inside the unit cube, sample $L^{-1/2}\varphi(x/L)$ on the box. Take backward differences in direction two and minus direction one for the first two components and zero for the third. The differences commute, giving zero divergence. The squared norm tends by Riemann summation to $\int((\partial_1\varphi)^2+(\partial_2\varphi)^2)>0$. Rescale by a bounded positive constant depending on $L$ to enforce the chord sum exactly, using continuity and $2-2\sqrt{1-u^2}=u^2+O(u^4)$. The Abelian plaquette chords are $O(L^{-5/2})=O(\beta^{-1/2})$ by taking the scalar curl of $\arcsin u$.

The restrictions of the orbits to $D_0$ have Euclidean distance exactly two for all sufficiently large $L$. Fix the minus array at $A$ by a common gauge rotation and write the plus array as $g_i g_j^{-1}$ on $e=ij$. Half the squared distance to the second is
$$
 \tfrac12\sum_{e=ij\in D_0}|g_i-A_e g_j|^2
 =2+\tfrac12\sum_e\sqrt{1-u_e^2}|g_i-g_j|^2
       -\sum_e u_e\langle g_i-g_j,\mathbf i g_j\rangle .
$$
In the last sum subtract the box mean from $g_j$ by zero divergence. Cauchy and the box inequality $\sum|g_j-\bar g|^2\le C L^2\sum|g_i-g_j|^2$ bound the absolute value by $C L^{-1/2}\sum|g_i-g_j|^2$. The box inequality follows on a line by telescoping between all pairs and in the product by successive variance decomposition. Constant $g$ attains the minimum. This estimates the full orbit distance including all common rotations.

### Spin integrals and the normalization

Let $H_e=\beta|X_e-Y_e|^2/2$, and $Z_{ij}$ be the integral of $\exp(-\sum H_e)$ against the two orbit measures with indices $i,j$. Drop only the identical Gaussian normalizing factor. Gauging the second array to its representative leaves a spin integral over relative $g$ with edge costs $\beta|g_x-R_e g_y|^2/2$ for orthogonal quaternion maps $R_e$ given by left and right multiplication. For $++$ these are the identity. For $--$ they are conjugations by $A_e$. Use $Z_0=Z_{++}$, $E_0$ for its normalized law. We need
$$
 \begin{split}
 &\int e^{-\sum H_e+\theta\sum_{D}H_e}\,d\mu_i d\mu_j
           \le Z_0 e^{C_\theta |D|}\quad(0<\theta<1),\\
 & Z_{--}\ge Z_0\exp[-C(L^2+\log\beta)],\qquad
 Z_{+-}=Z_0\exp[-2\beta+o(\beta)].                             \tag{5}
 \end{split}
$$
These estimates are uniform in $s$ for all sets of distinct edges $D$.

For the first, arbitrary orthogonal edge rotations can only decrease the integral at nonnegative couplings. Expand each exponential of a spin inner product in powers, keeping its constant prefactor. The integrals of odd tensors at a vertex vanish. Even tensors are positive constants times sums of pairings by writing a standard normal as independent radius times uniform direction and using Gaussian moments. Each closed line thus contributes a trace of a product of orthogonal maps or transposes, bounded above in absolute value by four, attained by identity maps. Absolute convergence follows by expanding at finite volume with bounded spin components.

For identity rotations repeat the [ST227 §1](tilt227.md) reflection proof in three dimensions. Use unit cubes marked by the exponential of $\theta/4$ times the sum of their edge costs. Mark all cubes touching $D$, at most $4|D|$. Each edge belongs to four cubes. The log moment is at most the marked fraction times the fully marked log moment. Indeed maximize the difference over patterns and minimize the number of nearest-neighbor disagreements among maximizers. Cut between a disagreement and on the opposite plane. Conditional on the spins on both planes, the open halves are independent mirrors. Cauchy on the plane law gives the average upper for the two reflected doubles, retaining each boundary charge on its cube. Both doubles must maximize, but on average disagreements strictly decrease. A constant pattern has zero difference. For $V=s^3$ the full log ratio is $O_\theta(V)$, by the spanning-tree upper $(C_\theta\beta^{-3/2})^{V-1}$ at reduced coupling and the lower $(c\beta^{-3/2})^{V-1}e^{-CV}$ at original coupling restricting all spins to a $\beta^{-1/2}$ cap about one free spin. The tree estimate integrates leaves using the spherical cap volume bound. This proves the first line.

For $--$ restrict the reference spin at one box vertex to a $\beta^{-2}$ cap at $1$, of probability at least $c\beta^{-6}$. Conditional on that spin being $q$, write $g_x=h_x q$. The $h$ law is the reference law pinned at one, independently of $q$. Replacing $q$ by $1$ in the action difference changes it by at most $C\beta |D_0|\beta^{-2}=o(1)$. The first line of (5) bounds the reference mean squared spin increment by $C/\beta$, also on the pinned law by global rotation invariance. Paths to the pin give $E|\operatorname{Im} h_x|^2\le C L^2/\beta$ throughout the box. The imaginary cross moment of neighbors is scalar by simultaneous conjugation invariance. Conjugation by $A_e$ fixes the real axis and has trace $3-4u_e^2$ on the imaginary space. Hence the expected increment of the action costs at most $C L^2 u_e^2$ per edge. Jensen after restriction gives the second bound in (5), since $\sum u_e^2\le4$. This accounts for global rotations without assuming the two orbit stabilizers have equal size.

For $+-$ use the distance expansion on the box and the unchanged exterior. Relative to the reference action the difference is $2\beta$ up to $C L^{-1/2}\sum_{D_0} H_e^0$ with $H_e^0$ the identity-rotation costs. The upper follows by the first line of (5) and the lower by Jensen. Both errors in the logarithm are $o(\beta)$ since $|D_0|=O(L^3)$. This proves (5).

Take $\mu=\mu_++b\mu_-$ with $b=M Z_{+-}/Z_{--}=M^{-7+o(1)}$. These are deterministic integral ratios. The invariant Markov operator has just two states, by transitivity on each orbit and invariance under common rotations. Pair masses are proportional to $Z_0,b^2 Z_{--},b Z_{+-},b Z_{+-}$. The minus exit probability is exactly $1/(M+1)$, the other $M^{-15+o(1)}$. Thus $p=M^{-14+o(1)}$, $W\sim1/(2m)$ and the full centered invariant edge in physical units again tends to $1/4$.

## 4. The overlap estimate survives arbitrary rotations

Set $x=\operatorname{dist}(z|_{D_0},\mathcal O_-|_{D_0})/2$ for the minus orbit $\mathcal O_-$. The plus distance is at least $2(1-x)$ for $x\le1$. For the same Gaussian $G_e^0$ as in BC241 define
$$
 B_D=\sum_{e\in D}(H_e+|G_e^0|^2/2)
   =\frac\beta2\sum_{e\in D}\left(\frac{|z_e-X_e|^2}{t}
                       +\frac{|z_e-Y_e|^2}{1-t}\right).
$$
By (5) and Gaussian integration, for every fixed $\theta<1$ positive, the unnormalized two-orbit integral with insertion $e^{\theta B_{D_0}}$ is at most $Z_0 e^{O_\theta(L^3)}$. Divide by the **common** pair normalizer, at least $Z_0$, and include $b$ per minus label. For $--$ on $x\ge .20$ we have $B_{D_0}\ge 2\beta(.20)^2/\tau$. For $++$ on $x\le .21$ the lower is $2\beta(.79)^2/\tau$. For a mixed pair on $x\le .21$, putting $v=t$ or $1-t$ according to which endpoint is minus gives
$$
 B_{D_0}\ge2\beta[x^2/v+(1-x)^2/(1-v)]
        =2\beta[1+(x-v)^2/\tau]
        \ge 2\beta[1+4(.04)^2].
$$
With $\theta=.999$, the three probability exponents in units of $\log M$ are bounded below up to $o(1)$ by
$$
 14+.999\cdot32(.20)^2,\quad
 .999\cdot32(.79)^2,\quad
 7+.999\cdot[8+32(.04)^2].
$$
Each exceeds $15.04$. This proves the hypotheses of §2 with $\eta=.02$, and bounds the cost of the uncut static step on $[.20,.21]$. The extraction of the mixed action $2\beta$ and the additional distance cost used the same vertices and noise. Charging the mixed partition ratio a second time would give a spurious exponent.

## 5. The full BC241 marked estimate holds in this control

Keep the notation of BC241 (3) for link and face sets, here denoted $B,\mathcal A$, and $D=B\cup\partial\mathcal A$. Let $Q$ be the sum of the two scaled squared defects inside its parentheses. Put $d=18$ or $d=1$ when $\mathcal A$ is empty. We show
$$
 E\big[|f(X) f(Y)| e^{\theta Q/d}\big]
     \le \exp(C_\theta(|B|+|\mathcal A|)),\qquad 0<\theta<1,         \tag{6}
$$
on the actual pair of this control for every invariant unit, all $0<t<1$. This is exactly the $UV_1$ estimate by conditional independence. The empty mark needs only Cauchy. For a nonempty mark write $H_D=\sum_{e\in D}H_e$ and $N_D=\sum_{e\in D}|G_e^0|^2/2$.

First suppose $H_D>\beta^{9/20}$. The deterministic inequality of BC241 §2 gives $Q/d\le C|\mathcal A|+H_D+N_D$ by the endpoint face bounds. Choose $\theta<\theta'<1$ and increase the coefficient of $H_D$ to $\theta'$, gaining $e^{-(\theta'-\theta)\beta^{9/20}}$. In each label pair $i,j$, the coefficient multiplying the two-orbit integral, including the amplitudes and the common normalizer, is at most $1/\sqrt{Z_{ii}Z_{jj}}$ because $|f_i|\le1/\sqrt{\pi_i}$ for a stationary unit and each $\pi_i$ contains the same-label mass. Now (5) and Gaussian integration cost at most $\exp(C_{\theta'}|D|+C(L^2+\log\beta))$. The gain absorbs the second term, also after summing the four labels.

If $H_D\le\beta^{9/20}$, we can avoid the partition comparison entirely. Write $c_e=(1-t)X_e+tY_e$. For the radial defect,
$$
 \sqrt{\beta/(2\tau)}\, b_e(z)\le |G_e^0|/\sqrt2 + C H_e/\sqrt\beta ,
$$
since $1-|c_e|\le \tau |X_e-Y_e|^2$. On a face $p$,
$$
 \sqrt{\beta/2}\, b_p(z)
 \le C+C\sum_{e\in p}H_e/\sqrt\beta
              + 2\sqrt\tau\sum_{e\in p}|G_e^0|/\sqrt2 .
$$
Indeed the ordered product of the $c_e$ differs from the interpolation of the endpoint products by at most $C\tau\sum_{e\in p}|X_e-Y_e|^2$, by the second derivative bound on a product of four linear paths in the unit ball. Reversals are linear conjugations. Replacing $c_e$ by the BC241 $R(c_e)$ costs at most $1-|c_e|$ per edge, and $R$ is 2-Lipschitz for the subsequent noise. In the combined Euclidean norm of the charges the noise terms cost at most $\sqrt{17 N_D}$ by the incidence row and column bounds four and $2\sqrt\tau\le1$, or $\sqrt{N_D}$ without faces. The remaining norm is at most $C(\sqrt{|\mathcal A|}+\beta^{-1/20})$. Hence $\theta Q/d\le \theta' N_D+C_\theta(1+|\mathcal A|)$ by the quadratic inequality with slack. Integrate the independent Gaussian and use $E|f(X)f(Y)|\le1$. This proves (6), including the radial coefficient for every fixed fraction below one.

Use BC241's bounded-degree graph, $\delta$, $k$ and cut $\chi$. The counting proof there applies verbatim for sufficiently large $\beta$ since the constant in (6) is uniform in volume. In particular $E_{\nu_t}g_t^2 1_{M_k\ge\delta/2}\le m^{-3}$. Thus $\chi g_t$ retains variance $1+o(1)$ uniformly and has integrated cost over $I$ of order $o(1/m)$ by (4) and the product rule. Even pointwise, the step in §4 times $\chi$ gives $\Lambda_k(t)=o(1/m)$ uniformly there. To see the relative cost, (6) with $f=1_-/\sqrt p$ bounds the removed $--$ mass by $p m^{-3}$. The other labels on the step's support have total mass at most $O(p M^{-1-.02})$ by §4. Both the variance loss and the cut gradient are charged at this relative scale. In particular no factor of the spatial volume or of $1/p$ was suppressed.

## 6. Which cost is actually lost

The pointwise obstruction in both examples extends to **all** $0<t<1$. Outside $I$ use the step on $[.32,.33]$ instead. Now $\tau\le3/16$, and $|x-v|\ge .07$ on this strip for either $v=t,1-t$. To bound the mixed mass on the entire support **when $v<1/4$**, one must allow the mixed peak there. Its full mass is $O(p/M)$, which suffices for variance but is too large to discard for the overlap estimate (1). The step gradient uses only the strip. The lower bounds up to $o(1)$ for the mixed, rare upper-tail and plus exponents are $7+.999[8+32(.07)^2]$, $14+.999\cdot32(.32)^2$ and $.999\cdot8(.67)^2/(3/16)$, each above $15.04$. The remaining cut cost for the mixed labels is at most $C_\delta p/(\beta M)=o(p/m)$ by the factor $1/\beta$ in the form. Thus even integrating the infima over the full time interval gives $o(1/m)$. The step may change with $t$.

The **common** scalar $g_t$ spends order $1/m$ on the full interval. To see the missing cost, the log odds of $s'$ and $r$ at $x$ are $[-7+8(1-2x)/v]\log M$ with $v=1-t$ and $t$, respectively. Use $|t-1/9|\le c/\sqrt\beta$, $|x-(1+7t)/16|\le c/\beta$ for fixed small $c>0$. Here $s'$ stays bounded away from zero and one while $r\to1$. Both derivatives in $x$ have the same sign, so by (2) $|\partial_z g_t|\ge c'\beta/\sqrt p$. The mixed component with mean $t$ has density at least $c'M^{-15}\sqrt\beta$ there, since $|(1+7t)/16-t|=O(\beta^{-1/2})$. The area is of order $\beta^{-3/2}$. Integrating gives cost at least $c''/M$ after division by $\beta$. BC241 (1) supplies the matching upper. This calculation concerns the scalar example only.

### A bounded signal if the multiplicity is paid

In $N=\lfloor1/p\rfloor=M^{14+o(1)}$ independent copies of either control use the indicator of no minus labels. The full centered invariant edge is unchanged by tensor products. At lag $j=\lfloor m T\rfloor$ this bounded reading has limiting centered covariance
$$
 \left[(1-p)^2+p(1-p)\lambda^j\right]^N-(1-p)^{2N}
       \longrightarrow e^{-2}\big(\exp(e^{-T/4})-1\big).
$$
This follows from the two-state spectral decomposition in each copy. Thus the price in copies produces an order-one signal. The static gradient obstruction persists. Take the product of one minus the selected step in each copy before cutting. A single step and its square each have expectation $p(1+o(1))$ uniformly in $t$, by the same-label concentration and the $O(p/M)$ mixed mass. Hence both product moments tend to $e^{-1}$ and the variance to $e^{-1}-e^{-2}$. The summed gradient cost is at most $N$ times one step's cost $o(p/m)$. For the gauge example use the single global cut with $Nn$ in the count. The unweighted version of (6) multiplies, so the additional variance loss tends to zero and the additional cut energy is $O_\delta(m^{-3}/\beta)$ because the product is bounded by one. This is a static trial. Equation (4) concerns the original rare unit, without an assertion for the moving predictions of this product.

## 7. Smooth strictly positive spatial multipliers also allow this loss

The two orbits make the calculation transparent. Singularity of the endpoint measure is dispensable for the interior obstruction, including for the **slowest** invariant eigenunit. Here choose a regularization separately at each fixed $(m,s)$, with no rate or locality claimed. Normalize $\mu$ to a probability and approximate it weakly by invariant laws $\rho_j(dx)=q_j(x)\,dx$ with smooth strictly positive densities on the full compact SU(2) row and product probability Haar $dx$. For instance convolve each link with independent central densities proportional to $\exp(j\operatorname{Re}U)$. Centrality ensures gauge invariance, and the strict maximum at identity gives convergence by the cap bound.

Write $K(x,y)=K_1(x-y)$ as in BC241, $F_j(x)=\int K(x,y)\rho_j(dy)$ and $Z_j=\int F_j\,d\rho_j$. A symmetric transfer on Haar space with kernel
$$
 T_j(x,y)=\sqrt{q_j(x)/F_j(x)}\,K(x,y)\,\sqrt{q_j(y)/F_j(y)}
$$
has unit positive eigenvector $\sqrt{q_j F_j/Z_j}$ of eigenvalue one. The Markov conjugate is row stochastic and self-adjoint in $\pi_j=F_j\rho_j/Z_j$. Strict positivity gives a simple fixed space by the pair Dirichlet form. Gaussian convolution gives a nonnegative spectrum. Averaging the second argument over all vertex rotations gives precisely the invariant transfer. The multiplier in this construction is an unrestricted smooth spatial weight.

Let $\bar K$ denote that gauge average. On $L^2(\rho_j)$ the invariant kernel is $\bar K(x,y)/\sqrt{F_j(x)F_j(y)}$, zero on the orthogonal complement of the invariant subspace. Its Hilbert–Schmidt norm squared tends to $1+\lambda^2$ by compactness, uniform convergence of $F_j$ to a strictly positive function, and weak convergence of the product measures. Here $\lambda$ is the nonconstant two-orbit eigenvalue. The centered top eigenvalue $\lambda_j$ has $\liminf\lambda_j\ge\lambda$ by centering and normalizing any continuous invariant extension of the sign unit, for instance using the two orbit distances. By the squared-norm bound $\lambda_j\to\lambda$ and the remaining invariant eigenvalues tend uniformly to zero.

For a real centered top unit $f_j$ in $L^2(\pi_j)$ use the representative
$$
 f_j(x)=\frac{1}{\lambda_j F_j(x)}\int\bar K(x,y)f_j(y)\,\rho_j(dy).
$$
It is uniformly bounded and equicontinuous in $j$ for fixed $(m,s)$, by the positive denominator and Cauchy. Every uniformly convergent subsequence limits on the two orbits to the sign unit up to sign, by centering and normalization. Thus on $I$ the integrated gradient energies of these harmonic predictions converge to (4)'s left side. In detail the Gaussian convolutions of $\rho_j,f_j\rho_j,|f_j|\rho_j$ and their first derivatives converge on compact subsets along each such subsequence. The limiting positive denominators are bounded away from zero on those sets. The derivative estimate of BC241 (1), the fixed dimension and the uniform amplitude bound give an integrable Gaussian majorant after multiplication by $\nu_t$. The subsequential energy limit is independent of sign.

For (6) at fixed $\theta$ use the same invariant kernel, inserting $E_G e^{\theta Q/d}$ into $K$ **before** gauge averaging and symmetrizing in the endpoints, keeping the original $F_j$ in both denominators. Symmetrization averages $t$ with $1-t$ and preserves the quadratic form against identical absolute amplitudes. At an asymmetric split the unsymmetrized kernel need not be symmetric. This insertion extends continuously to $0\le t\le1$ jointly with the compact endpoints. At $t=0$ the radial variable $\sqrt{\beta/\tau}\,b_e(z)$ tends to $|X_e\cdot G_e^0|$, similarly at one. The deterministic BC241 estimate bounds the integrand by $C_{m,s,\theta}\exp(\theta N_D)$, integrable for $\theta<1$. Thus the Hilbert–Schmidt norms converge uniformly in $t$ by compactness. At the limit the invariant operator has rank at most two and its kernel is pointwise nonnegative. Its norm is at most the bound in (6) by applying the quadratic form to the absolute value of each unit. Its Hilbert–Schmidt norm is at most $\sqrt2$ times this, so for $j$ large (6) holds after increasing $C_\theta$ by an absolute amount for nonempty marks.

Choose $j=j(m,s)$ large enough for eigenvalue and integrated energy errors $\le m^{-3}$, and the marked bounds simultaneously for all nonempty marks and $\theta=1-1/l$, $2\le l\le m$ integer. There are finitely many marks at this stage. Monotonicity gives every fixed $\theta<1$ eventually. The empty mark uses Cauchy. The BC241 cut proof again gives retained variance $1+o(1)$ and interior integrated cost $o(1/m)$ for the actual centered top eigenunit, while $-m\log\lambda_j\to1/4$. This argument supplies no quantitative smoothness bound, translation symmetry or Wilson spatial action. It uses no comparison of singular measures in total variation.

## 8. One smooth family defeats every fixed interior window

The window need not be chosen in advance. For the same logarithmic tuning there is one family of smooth positive gauge-invariant spatial multipliers such that, on the actual centered top invariant unit after any normalized wait, for **each fixed** $0<\alpha<1/2$,
$$
 -m\log\lambda_j\longrightarrow1/4,\qquad
 \int_{\alpha}^{1-\alpha} E_{\nu_t}|\nabla(\chi g_t)|^2\,dt/\beta=o(1/m),
 \qquad \inf_{\alpha\le t\le1-\alpha}\operatorname{Var}_{\nu_t}(\chi g_t)
       \longrightarrow1.                                          \tag{7}
$$
Use any fixed BC241 cut parameter $\delta$ and uniformly bounded graph degree. The estimates are uniform in $s\in8\mathbb N$ with $s\ge4L$ as specified below. They give no uniform rate as $\alpha\downarrow0$.

Modify the two orbits in §3 by taking
$$
 L=\lceil\beta^{21/100}\rceil,\qquad D=2\beta^{1/100},\qquad
 A_*=\beta D^2/2=2\beta^{51/50}.
$$
Here $D$ denotes a distance. In the stream-function construction rescale the sampled differences to enforce $\sum|A_e-1|^2=D^2$. The rescaling is of order $D$ by the same Taylor bound, since $D L^{-3/2}=o(1)$. The plaquette chords are $O(D L^{-5/2})=O(\beta^{-103/200})$. The distance expansion has constant $D^2/2$ and relative gradient error $O(D L^{-1/2})=o(1)$ by zero divergence. Thus the orbit distance on the box is exactly $D$ eventually. The first line of (5) is unchanged, while
$$
 Z_{--}\ge Z_0 \exp[-C(D^2L^2+\log\beta)],\qquad
 Z_{+-}=Z_0 \exp[-A_*+O(L^3)].
$$
Indeed the cap replacement error is still $O(L^3/\beta)=o(1)$, the imaginary cross moment costs $O(L^2\sum u_e^2)=O(D^2 L^2)$, and the mixed gradient error is absorbed in a fixed-fraction moment on the box. In (6) the large-action gain at $\beta^{9/20}$ still absorbs $D^2L^2=O(\beta^{11/25})$. The small-action proof is unchanged because the endpoint face costs are bounded uniformly.

Take $b=M Z_{+-}/Z_{--}$ again. Since $L^3=o(\beta)$, the ratio of each mixed-pair mass to the rare-pair mass is exactly $1/M$, while
$$
 b=M e^{-A_*+o(\beta)},\qquad p=M^2 e^{-2A_*+o(\beta)} .
$$
Hence the exit probability from minus remains $1/(M+1)$, the other is $o(1/M)$, and $W\sim1/(2m)$. The probability of minus is now smaller than every inverse power of $M$.

On $[\alpha,1-\alpha]$ set $x=\operatorname{dist}(z|_{D_0},\mathcal O_-|_{D_0})/D$. Repeat §4 with $A_*$ replacing $2\beta$. On $x\ge\alpha/3$ for the rare pair, $x\le\alpha/2$ for the plus pair, and $x\le\alpha/2$ for either mixed pair, the lower probability exponents in units of $A_*$ up to $o(1)$ are respectively
$$
 2+4\theta\alpha^2/9,\qquad
 4\theta(1-\alpha/2)^2,\qquad 1+\theta(1+\alpha^2).
$$
For the mixed term use $v\ge\alpha$, $\tau\le1/4$. All three exceed two for a fixed $\theta<1$ close enough to one depending on $\alpha$, for example $\theta=1-\alpha^2/4$. The $O_\theta(L^3)$ log cost is $o(A_*)$. Thus each overlap of $w_{--}$ with a mixed density is at most $p e^{-c_\alpha A_*}$ for some $c_\alpha>0$. This uses a common trial strip only to bound the overlaps.

The proof of (4) uses the size of $p$ only through normalization and the two error terms there. More explicitly, $E X=1/M$ under normalized $w_{--}$, and $E\min(1,X)\le C e^{-c_\alpha A_*}$. Applying (2)–(3) on the new interval gives the uncut bound
$$
 C_\alpha\big[p\log(1/p)+(1+A_*)e^{-c_\alpha A_*}\big]=o(1/m).
$$
The same holds for the reverse derivative. Use (6) and the BC241 cut as before.

Finally in §7 at each $(m,s)$ require the integrated **uncut** gradient energy to be within $m^{-3}$ of its two-orbit value on every $[1/l,1-1/l]$ for integers $3\le l\le m$, in addition to the eigenvalue and marked requirements there. This is a finite list at each regularization. For any fixed $\alpha$, choose one fixed $l$ with $1/l\le\alpha$, then take $m\to\infty$. Nonnegativity bounds the shorter interval's cost by the cost on that fixed larger interval. The marked estimate controls the cut and the variance at all times, proving (7). Neither the orbits nor the smooth multipliers are chosen anew for $\alpha$. The diagonal choice gives no conclusion for a prescribed cutoff-dependent window tending to all of $(0,1)$.

**Decision.** The interior estimate remains sufficient on Wilson by BC241. It is stronger than the physical edge on the tested class, even on the same moving harmonic predictions. A full-time estimate keeping the predictions linked survives this particular scalar test. The infimum over general supported functions fails even for full time. The base SU(2) example uses two invariant orbits, a spatially inhomogeneous prior and a rare mode. Sections 7–8 remove singularity for the interior test, including any fixed enlargement that stays away from the two endpoints. It neither implements the Wilson spatial half weights and Perron law nor provides a nontrivial interacting continuum identification. At fixed cutoff the two-orbit sign can be read from the box, while bounded readings lose this normalized mode if the probability vanishes. The estimates are uniform in $s$ but do not assume interchange of cutoff and volume limits. In independent products, eigenvalues multiply and a single-copy trial remains available. If the same cut is used with the total number of links, (6) tensorizes for product amplitudes by independent labels. No claim of independent data from repeated noise on one pair is needed.

**Sources and verification.** Bo'az Klartag and Or Ordentlich, [Proposition 1.5, Lemma 4.1 and (69), pp. 18–19](https://arxiv.org/pdf/2406.03427), differentiate a relative entropy with both measures smoothed forward, under finite relative entropy and a fourth moment of the reference. The rare component against the compact mixture satisfies these requirements after normalization. The extra backward density in (3) changes the integration by parts, so we gave the weighted proof directly. No second derivative conjecture enters. Compared [CC241](critic241.md), [BC241](cut241.md), [ST227](tilt227.md), [SM241](match241.md) and [GA30](activation30.md). Main and open PR searches for Wilson latent Gaussian crossing, integrated gradient spectral mass gap and Wilson bottleneck phase capacity gave no matches in the returned material. [Exact finite controls](critic242.py) test the exponents, posterior differentiation, moving interface, gauge distance expansion, the effect of dropping the divergence constraint, a finite rank perturbation and the nested-window exponents. Same-family work only.
