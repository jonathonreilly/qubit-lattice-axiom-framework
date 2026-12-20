# FA97b. Three directions exclude static additions. Two can miss one.

19 December 2026 UTC. Same-family author argument at d055f73fe14b7c01db420f705ab38d7bf120ee89. No independent verification. Ordinary isotropic four-dimensional Wilson SU(2), probability Haar and exponent $\beta$ times the sum of plaquette half traces, $0<\beta<\infty$. Use one jointly translation-ergodic volume-first phase per cutoff, with the reflection and positive transfer inputs of [PH70 §1](phase70.md), [MA53 (2)](match53.md) and [MA63 §§1–4](match63.md). Only the example also reads [MF70 §§1,3–4](field70.md) and [GX71 (1), §3](gibbs71.md).

## 1. A power bound from separated pairings

Choose $k=3$ or $4$ coordinate axes including time. For centered local gauge-invariant $F$ of finite raw second moment put the support inside $[0,w]$ in each chosen axis, $w\ge2$ even. Write $Q_{j,-}$ and $Q_{j,+}$ for its squared reflected norms at the lower and upper faces normal to $j$. Thus $Q_{j,\pm}=\langle\theta_{j,\pm} F,F\rangle_{\rm raw}$ with the corresponding face reflection. Set $B=\sum_j (Q_{j,-}+Q_{j,+})/2$. In the time space at the lower face, with $e=-\log R$ for the positive normalized transfer and $h\ge0$ in lattice units,
$$
 \|1_{[0,h]}(e)[F]\|^2\le C B \min(1,(wh)^{k-2}),\qquad
 \langle[F],R^n[F]\rangle \le C B (1+n/w)^{2-k}.                     \tag{1}
$$
There is no charge for the coincident raw variance. The faces can lie a positive physical distance from the reading.

Split into simultaneous parities under $J_j$, the midplane reflections of the chosen intervals. For the lower-face norm in direction $j$, all the other reflections are isometries. Splitting by $J_j$ itself costs exactly $(Q_{j,-}+Q_{j,+})/2$ summed over its two parts, by the parallelogram identity and $J_j\theta_{j,-}J_j=\theta_{j,+}$. Thus summing the lower-face norms squared of all parity pieces over the chosen axes gives exactly $B$. Cauchy costs at most $2^k$ in recombining for (1).

For a single piece $f$ with signs $s_j$, let $g$ be its raw translation spectral density at stride $w$ on the $k$ chosen axes, with Haar of mass one. Existence at each cutoff follows from MA63 (1) by projection, increasing the *unused* support widths to fit the cube if needed. More precisely one may take $w$ to cover all four widths. For a larger unused width, first take an even multiple $Lw$ covering the support. The pushed-forward stride-$w$ measure under angle multiplication by $L$ is absolutely continuous at stride $Lw$ by MA63, hence the original is too, since multiplication sends Haar-null sets to null sets. Let $b^2=\|f\|_{\rm raw}^2$, $B_f=\sum_j Q_{j,-}(f)$, and $V=g-b^2$. We prove
$$
              |V(q)|\le C B_f/\max_j\sin^2(q_j/2) \quad\text{a.e.}     \tag{2}
$$

On a fiber in coordinate $j$, denoting the remaining chosen coordinates by $p$, MA63 (3)–(4) give
$$
 g(q,p)=\bar g_j(p)+2s_j\int K_\lambda(q)\,d\nu_{j,p}(\lambda),\quad
 K_\lambda(q)=\frac{\cos q-\lambda}{D_\lambda(q)},\quad
 D_\lambda(q)=1-2\lambda\cos q+\lambda^2 .
$$
Here $\bar g_j$ averages in $q$. The joint reflected measure of $[f]_j$ for $\lambda=R_j^w$ and the remaining translations is $dp\,d\nu_{j,p}$, by raw marginal domination, with total mass $Q_{j,-}(f)$. The formula follows also by summing the nonzero coefficients $s_j\int\lambda^{n-1}d\nu_{j,p}$ for $n\ge1$. The cone $|\sin(p_l/2)|\le\sinh((-\log\lambda)/2)$ excludes $\lambda=1$ almost everywhere. For $\lambda\ge1/2$, $2\lambda K_\lambda$ is the Poisson kernel minus one, and for $\lambda<1/2$ the denominator is bounded below. Thus $\|K_\lambda\|_1\le C$ uniformly. Telescoping the $k$ commuting coordinate averages on $g$, each a first-norm contraction, gives $\|V\|_1\le C B_f$.

Fix two subintervals of $I=[\pi/2,\pi]$ of positive length with separated cosine ranges. For a.e. pair of angles,
$$
 |V(q,p)-V(u,p)|=2|\cos q-\cos u|
 \int\frac{1-\lambda^2}{D_\lambda(q)D_\lambda(u)}\,d\nu_{j,p} .
$$
The common sign is essential. Integrating over the two subintervals and using $D\le4$ bounds $\int (1-\lambda^2)d\nu_{j,p}\le C\int_I |V(u,p)|du$. Conversely, compare any nonzero $q$ with $u\in I$. Since $D_\lambda(q)\ge\sin^2(q/2)$ and $D_\lambda(u)\ge1$,
$$
 |V(q,p)|\le C\sin^{-2}(q/2)\int_I |V(u,p)|du .                    \tag{3}
$$
If another chosen coordinate lies in $I$, the cone gives $\lambda\le2-\sqrt3$ and the same bound holds with the sine factor replaced by one. Keep $u\in I$ in the $j$ coordinate while applying this latter estimate in each of the other $k-1$ coordinates. Hence $\int_I|V(u,p)|du\le C\|V\|_1$ a.e. This proves (2) by choosing the largest coordinate.

The time-reflected tangential marginal is $s_0\int \cos(q_0)V(q_0,p)dq_0$, by the first nonzero coefficient. The contact $b^2$ integrates to zero. Integrating (2) gives a bound $C B_f/\max_l |p_l|$. On $e\le h$ with $wh\le1$ the cone restricts $\max_l|p_l|\le C wh$. Integrating in $k-1$ dimensions gives (1) for small $h$. For larger $h$ use the lower-face norm. Integrating the distribution function against $n e^{-nh}dh$ yields the return estimate for $n>0$, and the norm covers $n=0$.

## 2. What this gives on refinement

Let $m\to\infty$ be the inverse spacing with arbitrary positive couplings. For each centered family in a fixed physical box choose $w\le Wm$ and assume $B$ bounded there, with the lower time face at least $um$ steps *later* than the reconstruction plane, $u>0$. Each product requires its own test. The physical energy is $H_m=me$. Moving the vector to the reconstruction plane applies at least $um$ forward steps. Its squared tail over $K$ is at most $2B e^{-2uK}$ and the first bound in (1) holds with $wh$ replaced by $W h$ in physical units. Thus the cone and positive buffer justify rounding, translation continuity, common subsequential Grams on a countable translated system or ultralimit Grams on an arbitrary system and completion as in MA63 §4. Taking physical delay to infinity after refinement in (1) rules out any additional static vector in that completion. This does not prove approximation in the old raw-bounded completion.

For a centered scalar symmetric under signed permutations about its center, in a phase with the same symmetries, write $C(d)$ for its raw covariance at axial separation $d$. Use concentric cubes with even sides $w$ and $D\ge w$ containing the reading, with integral center. All eight face tests coincide with $C(w)$. Equation (1) gives
$$
                         C(D)\le C_*\,(w/D)^2 C(w).                   \tag{4}
$$
If $w\asymp m$ and $C(2w)/C(w)$ stays positive uniformly with $C(w)>0$, division by $\sqrt{C(w)}$ gives a nonzero centered vector at the $2w$ face with a positive spare buffer, irrespective of raw variance. No such lower ratio at a proposed physical running is assumed. For [ST97a](separated97a.md) the two time-face tests stay bounded by symmetry of the filter and its separated time limits. Hence the sum of the opposite-face norms squared for *any two* additional spatial axes must diverge along its static limit, by (1). This statement is about reflected pairings, with no claim about unreflected spatial translates of an asymmetric reading.

## 3. Two controlled directions can leave a static Wilson vector

Use the already excluded range $m\to\infty$, $\beta\to\infty$, $m\le C\beta^{17/36}/\log^A(2\sqrt\beta)$ with $A$ sufficiently large. The following diagonal construction has bounded tests at both faces in time and axis 1. At positive physical buffer it has centered unit reflected norm and returns tending to one at every finite forward delay. A prescribed arbitrarily slowly diverging supremum allowance suffices.

On the time-zero plane use the MF70 magnetic curvature $23$ with real smear $b(s,z)=\eta(s)\kappa(z)$, $s=x_1$, $z=(x_2,x_3)$. Take $\eta$ even nonnegative smooth of integral one in $[-a,a]$, $a>0$. The real even smooth $\kappa$ will vary in a fixed disk about zero. Use $m^{-1}b$ at face bases and $\sqrt\beta\,\operatorname{Im} U_{23}$ transported to a common root as in MF70. Choose paths inside a fixed box. In the limiting three-color Gaussian law for each fixed smear, let $v$ be the one-color variance and $c_j(d)$ the one-color covariance with the reflected image at center separation $d>2a$ normal to $j=0,1$. The 23 orientation has positive sign for both reflections.

Write $\xi$ for the dual of $z$, $r=|\xi|$, $\omega=(p^2+r^2)^{1/2}$, and $\widehat b$ with exponential $e^{-ipx}$. From MF70 (2),
$$
 c_j(d)=\int r^2|\widehat\kappa(\xi)|^2 H_j(d,r)\frac{d^2\xi}{(2\pi)^2},
 \quad H_j(d,r)=\int_{\mathbb R}e^{-d\omega}A_j(p,\omega)\frac{dp}{4\pi\omega},
$$
$$
 A_0=|\widehat\eta(p)|^2,\qquad
 A_1=\left(\int\eta(s)e^{\omega s}ds\right)^2 .                      \tag{5}
$$
Indeed the contraction numerator is $r^2$. For $j=0$ integrate time frequency, leaving $p$ dual to $s$. For $j=1$ leave $p$ dual to time. Two reflected positions have separation $d-s-s'>0$. Integrating frequency dual to $s$ against the resolvent gives $e^{-(d-s-s')\omega}/(2\omega)$ before both smear integrations. Evenness covers the opposite face. Thus the second multiplier grows at most as $e^{2a\omega}$. On every compact interval of $d>2a$,
$$
                  H_j(d,r)=\frac{\log(1/r)}{2\pi}+O(1)
                     \quad(0<r<1/2).
$$
On $|p|\le1$ subtract one in the numerator $e^{-d\omega}A_j$, with error $O(\omega)$, and integrate $1/\omega$ exactly. Outside this interval the exponential reserve controls the remainder. For all $d\ge d_0>2a$ and $r\ge1/2$, $H_j(d,r)\le C e^{-c r}$ for some $c>0$, since $\omega\ge(|p|+r)/\sqrt2$.

Put $W(\xi)=r^2(1+\log_+(1/r))e^{-c r}$, decreasing $c$ if needed. Fourier transforms of real even smooth tests supported in the fixed disk are dense among real even functions in $L^2(W\,d^2\xi)$. Indeed for any perpendicular $g$, $gW$ is integrable with a positive exponential moment by Cauchy. Its inverse transform is even, real analytic and vanishes on that disk by testing. Analytic continuation and Fourier uniqueness give $g=0$ almost everywhere. Choose an indicator of $e^{-n}<r<2e^{-n}$ times a positive constant $L_n$ such that
$$
 \int_{e^{-n}<r<2e^{-n}} r^2 L_n^2 \frac{\log(1/r)}{2\pi}
                                    \frac{d^2\xi}{(2\pi)^2}=1,\quad n\ge2 .
$$
These targets have uniformly bounded weighted norms. Approximate each to weighted error $1/n$ by $\widehat\kappa_n$. Since $r^2H_j\le C W$ throughout, Cauchy bounds the resulting error in (5) by $O(1/n)$. Hence $c_{j,n}(d)\to1$ for every fixed $d\ge d_0$ in both directions.

At stage $n$ use the actual centered invariant $\operatorname{sinc}(|M|)$ of the three transported colors, multiplied by $e^{v_n/2}$, where $v_n$ is the finite Gaussian one-color variance for this fixed smear. The sine quotient equals one at zero. For each fixed stage MF70 and GX71 apply to these bounded readings and their reflected copies. The limiting centered pairing is
$$
                  \frac{\sinh c_{j,n}(d)}{c_{j,n}(d)}-1 .
$$
Indeed the quotient is the sphere average of $e^{i u\cdot M}$. Two unit directions have dot product uniform on $[-1,1]$ upon independent averaging, and the two exponential rescalings cancel $e^{-v_n}$. Thus all these pairings tend at successive limits to $\sinh(1)-1>0$.

Take a common cube width in physical units large enough for the full supports and larger than $d_0$, and a later center time giving a positive spare buffer. Round widths to even lattice sizes. Include the two pairs of face tests, the reconstruction norm and the first $n$ nonnegative rational forward delays on a fixed enumeration. Choose the stage to increase sufficiently slowly that all these cutoff pairings differ from the corresponding fixed-stage Gaussian values by at most $1/n$. Divide by the actual reconstructed norm, bounded away from zero eventually. Each stage has a finite supremum bound, so its starting cutoff may also enforce any prescribed diverging allowance. Monotone transfer returns extend convergence from rational delays to all fixed delays. Unit mass and return tending to one at a positive delay force concentration in arbitrarily small physical energy intervals. The cone then gives static spatial translates as well. These vectors are orthogonal in the joint limit to every centered MA63 generator by its uniform low-energy bound and Cauchy, and orthogonal to constants by centering. No enlargement by a field algebra or new Gibbs phase is asserted.

## 4. Discriminating checks and source

Replacing $\omega$ in (5) by $(p^2+r^2+M^2)^{1/2}$ for fixed $M>0$ removes the logarithm and makes the same normalized annuli give zero limiting covariance. Even after renormalizing the reflected norm at a fixed positive time separation, every further time delay $T$ multiplies $c_0$ by at most $e^{-MT}$, so the centered sine quotient pairing drops by at least the factor dictated by $e^{-2MT}$ from its positive even series. This is a massive spectral control. The Wilson conclusion of §3 uses exactly the gapless MF70 covariance. Conversely the ordinary fixed-smear massless example of GX71 obeys all separated tests and has no gap. The face criterion alone decides simplicity only.

For the outside argument compare Michael Aizenman and Hugo Duminil-Copin, [§5.3, (5.18), Proposition 5.4 items 1–2 and (5.31)–(5.34)](https://arxiv.org/pdf/1912.07973#page=26). The relevant proof uses the nonnegative resolvent mixture. For $x=4\sin^2(q/2)$ and $a\ge0$, $1/(x+a)$ decreases and $x/(x+a)$ increases on $x>0$. Selecting a largest coordinate then gives a square cost between scales. Here the unknown contact and parity sign prevent the direct comparison. Subtracting two angles first produces the positive-weight difference in §1. No Ising current identity, pointwise spin correlation sign or infrared theorem is imported. Searched MA63, PH70, MF70, GX71, SM97a, SF97a, ST97a, the active parts and GitHub main/open PR results for separated raw tests, contact terms and reflection positivity matching. The prior single-direction obstruction prompted the two-direction test. Verification pending, including all imported inputs.

## 5. A conditional edge without boosts on the same separated readings

Here is a use with [MP29.5](packing29.md) that also specifies a missing bridge. In §2 assume $w/m\to W>0$, with a positive physical margin on both sides of each chosen spatial interval. On **ordinary finite spatial tori** of sides $s$, $a=1/m$, $L=as\to\infty$, take stationary time first at the same couplings. Require MP29's time norm at the reconstruction plane and the corresponding two spatial face costs per chosen spatial direction to be $L^{o(1)}$ or smaller there. In addition to §2 assume that the boxes match the returns of
$$
 D F,\qquad D=\prod_{j\ne0\ {\rm chosen}}(U_j^w-I)
$$
at every fixed positive physical time to that volume-first system. This is a mixed difference. Matching each single difference separately need not give its Gram entry. All translates at the displacements in $\{-w,0,w\}^{k-1}$ suffice. There is no assertion that the selected phase is produced by the stationary boxes.

Suppose at integer periods $l$ with $al\sim C_*\log L$, $C_*>0$, the full Perron-normalized **trace** obeys $\operatorname{Tr}R^l\le L^{\kappa+o(1)}$, $\kappa<k-1$. Then on a completion generated by such families the centered spectral support is contained in
$$
                    [(k-1-\kappa)/C_*,\infty).                      \tag{6}
$$
Indeed MP29.5 bounds the squared projected norm of the differenced vector at each momentum of the chosen coordinates by $L^{-(k-1)+o(1)}$. There are at most $e^{alE}\operatorname{Tr}R^l$ such momenta occupied at physical energies $\le E$. For $0<E<(k-1-\kappa)/C_*$ this gives vanishing low mass. The total squared norm is uniformly bounded when the box time norm is bounded. Even with the allowed subpower norm, compare the return at $T$ to that at a fixed $0<T_0<T$. The part above $E$ costs at most $e^{-E(T-T_0-o(1))}$ times the latter, which has a finite limit by assumption. Pass to the limit first and then let $T$ grow. Thus the limiting differenced vector has no mass strictly below $E$.

By §1 the stride-$w$ tangential measure of the original reflected vector on the volume-first phase is bounded by $CB\,dp/\max_j|p_j|$. Use Cauchy on the parity pieces and time contraction for the extra buffer. Weak limits preserve this domination, which is integrable for $k\ge3$. By the cone and the buffer these limits give the translated spectral measure at displacement $W$. Hence the union of the coordinate subtori $p_j=0$, the zero set of the product multiplier, has mass zero. Energy projections commute with those translations and preserve the same null sets. This removes the differences on each centered vector and proves (6) by density. This step needs neither rotations nor boosts. It uses a stronger heat premise than [GA30.5](activation30.md). A free massless Bose field fails even the latter by the growing cube of modes there. The static two-direction example in §3 defeats extrapolation of the face argument alone to $k=2$.

**Decision.** Test the opposite-face costs of the proposed unbounded generators and their products, and the mixed stationary-to-phase Gram comparison. A matched low-energy direction with diverging face cost could evade this result. The logarithmic heat test for these unbounded readings remains open. [Exact finite diagnostics](faces97b.py) and [output](FACES97B.txt) check Fourier, parity, shell and smear identities, with wrong-sign and wrong-time controls. They do not test the imported Wilson limits or supply the hypotheses of (6).
