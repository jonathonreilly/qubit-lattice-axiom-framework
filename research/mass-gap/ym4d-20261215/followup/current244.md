# PC244. Average the Wilson current inside the two pins before squaring

28 December 2026 UTC. Use [SG34 §1](score34.md), [ND54 §1](new54.md) and [PB241](pin241.md)'s stationary temporal-gauge chain. Supplied four-dimensional isotropic pure Wilson SU(2), probability Haar, $\beta(1-\operatorname{Tr}U_p/2)$ on each square, both spatial half weights, even spatial side at least eight. Use the actual stationary three-row law on $L,X,R$ with the two Perron ends divided by $\lambda^2$. All spatial links are unit quaternions. In this note $P$ is the unprojected Markov conjugate on $L^2(\pi)$. It agrees with the time-link integrated physical transfer on invariant functions. Write $A_{\rm sp}$ for the full spatial action. Same-family working argument, without empirical inputs.

## 1. A signed upper on the actual integrated return

Let $f$ be any real smooth centered invariant row reading, and $b$ any smooth tangent vector field on the row with weighted divergence $\nabla_\pi^* b=f$. For instance take $b=\nabla L_\pi^{-1} f$ at this finite cutoff. Equivariance may be imposed by averaging. Write $h=L+R$, $d=L-R$ in ambient coordinates and set
$$
 p_h(x)=\frac{\exp(\beta h\cdot x-A_{\rm sp}(x))}
                {\int \exp(\beta h\cdot u-A_{\rm sp}(u))\,du},
 \qquad B(h)=\int b(x)p_h(x)\,dx,\qquad
 U(b)=\beta^2 E |d\cdot B(h)|^2.
$$
The middle density is exact by multiplication of the two transfers. For the conditional transition score covariance $H(x)$ of SG34,
$$
 \boxed{\quad
 2\langle f,P^2(I-P^2)^{-1} f\rangle
 \ \le\ U(b)
 =2 E\, b(X)^t H(X)b(X)-
  \beta^2 E\operatorname{Var}_{p_h}(d\cdot b)
 \quad} .                                                       \tag{1}
$$
This removes a positive cost **inside** the usual score bound. It never asks for the middle-row inverse in a frozen background. An exact further subtraction is possible by conditioning the signed reading on the gauge orbits of the two pins, or even just their two $f$ values when testing a single eigenunit.

Indeed set $Y=\beta d\cdot B(h)$. For any smooth row test $g$,
$$
 E[Yg(L)]= E[b(X)\cdot\nabla Pg(X)]=\langle Pf,g\rangle .
$$
To see this, undo the conditional expectation and use independent neighbors given $X$. The subtracted $R$ supplies the conditional mean in differentiating the normalized transition. Its score is $\beta\Pi_X(L-E[L\mid X])$. Reversing time negates $Y$. Consequently
$$
  2|\langle Pf,g\rangle|^2
  \le U(b)\langle g,(I-P^2)g\rangle .
$$
Optimize over centered $g$ or project $Y$ on differences $g(L)-g(R)$. The squared norm of that projection is the left side of (1), since $g=(I-P^2)^{-1}Pf$ gives its representative. The other equality is total variance applied to $\beta d\cdot b(X)$. In particular $U$ minus the lower bound is precisely the squared residual of the difference projection. Conditioning on pin orbits keeps every invariant pair test. Conditioning just on $f(L),f(R)$ keeps the optimizing test when $Pf=rf$.

For further comparison SG34 prices $\langle f,(1+P)(1-P)^{-1} f\rangle$ at
$\|f\|^2+2E b^t H b+2\beta E b(L)\cdot b(X)$. Equation (1) gives the upper
$$
 \|f\|^2+2U(b)+2\langle f,P(1+P)^{-1}f\rangle ,
$$
by the scalar identity on each ratio. Neither upper must be chosen in advance. One may take their minimum. Flat linear Gaussian inputs can saturate the lower in (1) already before averaging.

At any fixed cutoff the positive kernel gives a simple top. If $r=e^{-E_{\min}}$ is the slowest centered invariant ratio and $f$ any corresponding real eigenunit, then
$$
          \frac{2}{e^{2E_{\min}}-1}\le U(b).
$$
Thus an upper $C m$ with one finite $C>0$ along the intended large-side, large-$m$ sequence suffices for $\liminf m E_{\min}\ge 1/C$. It need only hold for one such unit if $E_{\min}\le1/m$, giving $\min(1,1/C)$ in that version. Spectral calculus gives squared retained ratio at most $e^{-2\min(1,1/C)+o(1)}$ over $m$ steps for **every** nonzero centered survivor after **any** wait. Choose $\beta\asymp\log m$ only as a running hypothesis. No leading constant or exact slope is assumed. Sending the rate to an unselected limit still requires a total strongly continuous Gram match with constants identified, and a nonzero interacting construction. An invariant zero label or arbitrarily slow unobserved direction cannot be excused on the tested finite complements.

## 2. A uniform-in-side upper for a localized flux

Suppose $b$ has components on $k$ specified spatial links. Write
$M_i=E_\pi[|b_i(X)|\mid X_{\ne i}]$. Then
$$
                     U(b)\le4\beta^2 e^{8\beta} k\sum_i\|M_i\|_2^2 .       \tag{2}
$$
For fixed $X_{\ne i}$ the conditional distribution of $X_i$ given the neighbors is the one-sphere law with fixed spatial field plus $\beta(L_i+R_i)$. Two such densities have ratio at most $e^{8\beta}$ including both normalizers, because the field difference has norm at most $4\beta$. Mixing the denominator gives the same comparison with $\pi(\cdot\mid X_{\ne i})$. Let $m_i=E[|b_i|\mid L,R,X_{\ne i}]$. Then $m_i^2\le e^{8\beta}M_i m_i$, and $E m_i^2\le e^{8\beta}E M_i^2$ by conditioning back. Apply Jensen onto the pins followed by $|d_i|\le2$ and Cauchy over links. This uses first absolute moments of the velocities along their **own** fibers even for nonlocal dependence on the other links. The link count and exponential make this estimate inadequate for arbitrary extended modes. It is no substitute for the signed quantity in (1).

More generally for any finite collection of fields, the covariance matrix of the projected currents is the raw score matrix minus the conditional covariance matrix. This is a simultaneous quadratic-form statement by applying (1) to each linear combination. To estimate an entry with exact sampling, draw the stationary pins once and two independent middle rows $X_1,X_2$ from **the same** $p_h$. The product of the two raw signed currents for fields $b,b'$ has mean $E[Y_b Y_{b'}]$. Reusing a middle row restores the subtracted covariance. With absolute raw currents bounded by $M$, the sample mean of $K$ fresh pin trials has variance at most $M^4/K$. Fresh redraws at one fixed pair address only its conditional statistic. There is no uniform sampler or moment bound in this argument. Independent paths pay $\lambda^{-2}$ each. For additive inputs on independent copies the centered $Y$ contributions add in squares.

## 3. A gapped comparison with unbounded raw price but sharp projected price

Use a scalar interval $[-1,1]$ with reflecting flux and $K(x,y)=\exp(-\beta(x-y)^2/2)$. For each fixed $m$ choose $g>0$, $\beta=\operatorname{arctanh}(e^{-g/m})$, and a smooth strictly positive symmetric probability density $q_\epsilon$ tending to equal masses at the two endpoints. Use two equal bumps within $\epsilon$ of the endpoints with total weight $1-\epsilon$, plus weight $\epsilon$ of uniform density. Put $F=K q_\epsilon$, $Z=\int Fq_\epsilon$, $\pi=Fq_\epsilon/Z$, and $P(x,dy)=K(x,y)q_\epsilon(y)\,dy/F(x)$. This has the symmetric multiplier realization of [CC242 §7](critic242.md). The stationary covariance and the score computation of (1) apply verbatim with the true conditional density.

For fixed $m,g$, the centered top ratio tends to $r=\tanh\beta=e^{-g/m}$ and every other nonconstant ratio tends uniformly to zero. Indeed the limiting two-state kernel has diagonal entries $1/(1+e^{-2\beta})$. A continuous extension of the odd sign gives the limiting lower by its Rayleigh quotient. The Hilbert–Schmidt square $\iint K^2 q_\epsilon(x)q_\epsilon(y)/(F(x)F(y))\,dx\,dy$ tends to $1+r^2$ by weak convergence and the uniform positive lower on $F$. Therefore the top centered unit $f$ can be signed to tend to the two endpoint signs. More precisely the integral eigen-equation gives uniform boundedness and equicontinuity at fixed $m,g$. Each uniform subsequential limit restricts to the same signed unit on the endpoints and is determined everywhere by those values.

The unique no-flux solution is
$$
        b(x)\pi(x)=-\int_{-1}^x f(u)\pi(u)\,du .
$$
On the central half this converges uniformly to $1/2$ for signs $(-1,1)$, while $\pi=O_{m,g}(\epsilon)$. The one-step score variance $H(x)=\beta^2\operatorname{Var}(Y\mid x)$ is bounded below there at fixed $m,g$ by convergence to the two-point conditional law. The raw cost in (1) therefore diverges at least as $c_{m,g}/\epsilon$.

On the other hand write $k(u,l)=K(u,l)Z/(F(u)F(l))$. The conditional mean in $Y$ is
$$
 \frac{\int b(u)\pi(u) k(u,l) k(u,r')\,du}
      {\int \pi(u) k(u,l) k(u,r')\,du}.
$$
The numerator uses $|b\pi|\le1$, converging almost everywhere to $1/2$ on the open interval. Both integrals converge uniformly in the pins by compactness and uniform convergence of the kernels, with denominator bounded below. Thus the projected current converges in second moment to a function on two endpoint signs. Every antisymmetric function on two signs is a difference. The residual in (1) vanishes in the limit, giving
$$
              \lim_{\epsilon\downarrow0}U(b)=\frac{2r^2}{1-r^2}.
$$
For $g$ fixed positive take a diagonal sequence with $mE_{\min}=g+o(1)$, $U/m\to1/g$ and raw cost above any prescribed sequence. With $g=1/m$ choose errors below $m^{-2}$ in $mE_{\min}$ and below one in $U$. Then $U/m\to\infty$ and an additional zero sector survives. Both schedules have logarithmic $\beta$. This comparison uses smooth non-Wilson multipliers. It disproves replacing the projected estimate by a uniform raw price on this class.

For a gapless comparison with a **simple** time vacuum, take independent copies with $g_j=1/j$, $1\le j\le m$. Make the errors in $mE_j$ below $m^{-4}$ and all other ratios below $1/m$ in each. The slowest unit is in the last factor and fails the projected test. Fixed finite products of signs generate the countable product completion, with finite-subset basis energies $\sum_{j\in S}1/j$. Only the empty set is invariant, but the positive edge is zero. In contrast rates $1+1/j$ give a positive edge and bounded slowest $U/m$ by the same diagonal choice. These are controlled comparisons of specified completions. No tightness of every triangular-array direction is inferred.

## 4. Decision and checks

Seek $U=O(m)$ on the slowest invariant unit at a specified Wilson calibration, allowing the signed cancellation and the exact middle density. First try binding the simultaneous cross terms of (2) without $k$, or evaluating the covariance removed in (1) for ND54's ordered velocities. Retire use of the unprojected cost as a necessary test. The two-well example survives that obstruction. No Wilson upper at the required scale, unselected vacuum, total interacting identification or general solution has been proved.

Compared SG34, ND54, [NT238](nodal238.md), [BL244](blocks244.md) and the spherical counterexample of CC242. Main and open-PR searches for alternating divergence Wilson slice and Wilson antisymmetric divergence score gave no matching derivation. The comparison with Zhao Song and Xinzhi Zhang, [An O(1) Bound for the KLS Constant](https://www.microsoft.com/en-us/research/wp-content/uploads/2026/10/An-O1-Bound-for-the-KLS-Constant.pdf#page=35), Lemmas 6.4–6.5, is the removal of a component by orthogonality. No log-concavity or Hessian sign from that argument is assumed. The separate source and replication distinctions of BL244 §4 apply. [Checks](current244.py) test the score cancellation, conditional normalization, divergence and the two-sign limit. No independent or formal verification.

## 5. An adverse test on homogeneous SU(2) orbits

Here is a stronger limitation of deciding from the **size** of the old $2\beta J$, even with the true temporal kernel, equal populations, spatial translation symmetry and all small plaquettes at the two centers. Only the spatial multiplier is changed. Fix any even $s\ge m$, the logarithmic schedule of BL244 and $K=\exp(-\beta\|X-Y\|^2/2)$. Take the two gauge-orbit probability laws $\mu_0,\mu_1$ of the identity array and the homogeneous array $A_j=\exp(t e_j)$ on direction $j=1,2,3$, with orthogonal imaginary quaternion units. Put $Z_{ij}=\int K\,d\mu_i d\mu_j$. At $t=\beta^{-1/4}$ all plaquette defects are $2\sin^4 t\le2/\beta$. Yet
$$
 d(t)=Z_{01}/\sqrt{Z_{00}Z_{11}}\le e^{-c\sqrt\beta s^3}.
$$
Indeed for $l$ the closest integer to $\pi/(2t)$ the real holonomy on each translated $l$-square in the first two axes is $1-2\sin^4(lt)\to-1$, compared to $1$ on the identity orbit. Telescope the products and apply Cauchy to force a sum of squared link discrepancies at least $c/l$ on each loop. Each link occurs at most $2l$ times when summing starts. Thus the squared distance is at least $cs^3/l^2$. Both diagonal integrals are at least $\exp(-Cs^3\log\beta)$ by taking each relative vertex spin within $\beta^{-1/2}$ of identity. This proves the bound.

As $d(0)=1$, choose $0<t\le\beta^{-1/4}$ with $d(t)=\tanh(g/(2m))$ for $g=1/2$ or $1/m$. Use the probability proportional to $\mu_0+\sqrt{Z_{00}/Z_{11}}\mu_1$ as the one-end law $q$ in §3. The invariant two-orbit chain has equal stationary masses and ratio $(1-d)/(1+d)=e^{-g/m}$. Smooth by the central link kernels of [CC242 §7](critic242.md), with continuous concentration parameter $j\to\infty$. Translation invariance persists. The normalized top centered invariant unit tends on the orbits to their sign by CC242's compact kernel argument, and the remaining invariant ratios tend uniformly to zero.

At each fixed $m,s$, take a smooth invariant reading $l_0$ equal to the two signs near these disjoint compact orbits (average a smooth separating cutoff). Then the row inverse $q_{\rm row}$ of PB241 §7 obeys
$$
 q_{\rm row}\ge |\langle f_j,l_0\rangle|^2/E_{\pi_j}|\nabla l_0|^2\to\infty .
$$
PB241 (9) now gives $J_j\to\infty$ since the profile and $V$ have nonzero fixed limits. This identity needs the true temporal crossing, positive smooth multipliers and the actual Perron law, all retained. For sufficiently large finite $j$ the centered invariant eigenvalue is simple, and $J_j$ varies continuously. Indeed transform the normalized kernel to fixed Haar space, use the isolated simple spectral projection, and solve the weighted path equation modulo constants. On any compact parameter neighborhood its smooth densities have a common strictly positive lower bound, so subtracting the two weak equations and using the compact-product Poincaré inequality gives continuity in energy.

Thus after requiring $|m E_{\min}-g|\le m^{-2}$ one can still match **exactly the same** $2\beta J=T_m$ between both families for every sufficiently large target at each $m,s$, by the intermediate value theorem. This concerns large values, with no specified rate for the threshold. The selected orbit centers have small plaquettes. No uniform claim on the smoothed support or locality of the multiplier follows. The controls in [BL244](blocks244.py) include the commutator and balancing calculation. They do not reproduce the Wilson spatial action.
