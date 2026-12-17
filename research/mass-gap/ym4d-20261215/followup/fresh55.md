# FR55. Two estimates for fresh conditioning on a Wilson cube

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-fresh55. Exploratory work on [68d80243](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/68d8024363fa2fbcffff56325a72e8c7a716a4b7), same family, no independent or formal verification. No framework or empirical premise. The estimates below do not establish the missing uniform physical lower bound.

## 1. A correction from two separate walks

Use four-dimensional pure isotropic Wilson SU(2), half trace, probability Haar, periodic spatial side $n\ge4$, $N=3n^3$ spatial links, $\beta\ge2$. Take stationary time first. Put $K=k_\beta^{\otimes N}$ with $k_\beta$ the row-normalized $e^{\beta x\cdot y}$ on unit quaternions. Write $M^2$ for the spatial Wilson weight, $\phi$ for the positive Haar-unit Perron vector of $MKM$, $\lambda$ for its eigenvalue, $h=M\phi$. The actual Markov operator on **all vertex-gauge invariants** is
$$
 Pf=K(hf)/(Kh),\qquad \pi=\phi^2\,dx,\qquad h=M^2(Kh)/\lambda .
$$
The stationary adjacent pair has density $h(x)K(x,y)h(y)/\lambda$. No spatial center projection is taken.

Use [RT54 §§1–3](root54.md). Its positive square root on each link allows fixing all intermediate forest labels to identity by common gauge rotation. This has unit mass on invariant readings. With $E$ the chords, $d(x_F)$ the product of root densities to identity on the forest, $H(u)=\int h(x)d(x_F)dx_F$ at chords $u$, use
$$
 Cv=\int hvd\,dx_F/H,\quad Lb=K_E(Hb)/(K_EH),\quad
 \nu(du)=H(K_EH)\,du/\lambda,\quad P=C^*LC .
$$
Here $C^*$ samples the chords of a gauge transform of $x$ with density $d((gx)_F)(K_EH)((gx)_E)/(Kh)(x)$ against vertex Haar. It acts on the invariant domain by duality. Both $L$ and $CC^*$ are positive reversible Markov operators for $\nu$. The former holds the conditioning, the latter redraws the gauges through a fresh conditional endpoint. Neither uses a vacuum on a smaller graph.

For $0<\rho<1$, $\epsilon=1-\rho$, let $r(t)=\epsilon t/(1-\rho t)$, $\ell=1-r$, $g(t)=t\ell(t)$. Set
$$
 z=r(L)Cv,\quad Y=\ell(CC^*),\quad
 J=\langle z,Yz\rangle_\nu,\quad H_1=\langle Yz,\ell(L)Yz\rangle_\nu .
$$
For arbitrary invariant $v$ including after every wait,
$$
 \boxed{\displaystyle
 g(P)[v]\ \ge\ g(L)[Cv]+\frac{J^2}{J-\rho H_1}.}                   \tag{1}
$$
Square brackets denote forms in their own measures. Set the fraction to zero for $J=0$. Always $0\le H_1\le J$. This lower uses only geometric walks of the two separate kinds. The denominator recovers a possibly large effect from their alternation.

**Proof.** Put $B=L^{1/2}$ in operator sense on the chord space, $A=BC$, $Q=I-CC^*$, $T=BQ^{1/2}$. Then $A^*A=P$, $AA^*=L-TT^*$. Subtract $\ell(L)$ from $\ell(AA^*)$ on $Av$. With $R=(I-\rho L)^{-1}$, the difference of the two forms in (1) before the fraction equals
$$
 \epsilon\langle T^*RAv,(I+\rho T^*RT)^{-1}T^*RAv\rangle
 =\langle Q^{1/2}z,(\epsilon I+\rho Q^{1/2}r(L)Q^{1/2})^{-1}Q^{1/2}z\rangle .
$$
Indeed $\ell(S)=(I-\epsilon(I-\rho S)^{-1})/\rho$ and the resolvent difference follows by multiplication. Factor out $(\epsilon I+\rho Q)^{1/2}$ on both sides inside the inverse. Since $Y=Q(\epsilon I+\rho Q)^{-1}$, the result is exactly
$$
 \langle w,(I-\rho D)^{-1}w\rangle,\qquad
 w=Y^{1/2}z,\qquad D=Y^{1/2}\ell(L)Y^{1/2}\in[0,I].
$$
Cauchy with the inverse and the direct operator gives (1). There is equality when $w$ lies in one eigenspace of $D$.

On the [RT54 §4](root54.md) kinetic $m$-cycle, $M=1$, $a=1/m$, $v=\chi_1$ of the loop, take link multiplier $b=e^{-a^2}$ or $e^{-a^3}$. On the chord character $L=b$ and $CC^*=b^{m-1}$. Thus (1) is exact. At $\epsilon=a$, dividing by $\langle v,Pv\rangle=b^m$ gives $\ell(b^m)$ tending respectively to $1/2$ and zero while the held part $\ell(b)$ always vanishes.

The denominator matters even with positive kernels. Let two fair signs $X,Y'$ have correlation $\sqrt x$, $x=e^{-aE}$, $E>0$. Take $C$ the inclusion of functions of $X$ into the pair and $L$ conditional expectation on $Y'$. Thus $CC^*$ projects onto $X$ and $P X=xX$. On $v=X$ the held cost is zero, $J=x(1-x)$, $H_1=xJ$ and $Dw=xw$. Every fixed number of terms in the expansion of the inverse vanishes at $\epsilon=a\downarrow0$. The fraction gives the full $x\ell(x)\to E/(1+E)$. These controls are outside four-dimensional Wilson dynamics.

## 2. Fresh fractional steps on all links

A second route controls a full heat trace by a family of **spatial** operators. It bypasses forest choices. Write $G=-\log K$ on Haar. By [RT54 §1](root54.md), $K^t$ is a positive convolution with mass one for every $t>0$. On each link its multipliers are $a_l^t$, $a_l=I_{l+1}(\beta)/I_1(\beta)$ for $l=0,1,\ldots$. Thus $G$ sums one-link generators. At fixed cutoff smooth functions are in its domain, with termwise differentiation of $K^t$ down to zero by rapid Fourier decay and $-\log a_l=O_\beta((l+1)\log(l+2))$ from the Bessel series.

For $0\le t\le1$ put
$$
 b_t=K^t h,\quad c_t=b_{1-t},\quad W_t=(b_tc_t/\lambda)^{1/2},\quad
 f_t=K^t(hf)/b_t,\quad u_t=W_t f_t.
$$
These are simultaneous for all $f$. The law $W_t^2dx$ has mass one. It is obtained by inserting a split $K^t K^{1-t}$ in the actual adjacent pair. Conditional on the intermediate slice, the ends are independent with their own factors $h$, and $f_t$ predicts the initial reading. In particular $u_0=\phi f$, $u_1=\phi Pf$ and $u_t\perp W_t$ for centered $f$. The intermediate law varies with $t$.

For a symmetric generator $B$ below write
$$
 A_t(B)=B-\operatorname{mult}((B W_t)/W_t).
$$
For smooth invariant $f$,
$$
 -\tfrac12\frac{d}{dt}\|u_t\|^2
 \ \ge\ \langle u_t,A_t(G)u_t\rangle
 \ \ge\ c\,\langle u_t,A_t(G_*)u_t\rangle,\qquad c=10^{-5}.           \tag{2}
$$
Here $G_*$ sums one-link Haar generators with jump density
$$
 q_\beta(g)=\mathbf1_{0<\theta\le 1/\beta}\,
       \theta^{-4}\big(1+\log(1/(\beta\theta))\big),\qquad
 \theta=d(1,g)
$$
in the round metric. Thus on one link $G_*F(x)=\int (F(x)-F(xg))q_\beta(g)dg$ with inverse jumps paired. All estimates use the same $W_t$.

**First inequality.** Differentiate $\int c_t|K^t(hf)|^2/b_t\,dx$ using $b_t'=-Gb_t$, $c_t'=Gc_t$. Replacing $G$ in the resulting expression by $(I-K^\delta)/\delta$ gives for the negative half derivative the limit as $\delta\downarrow0$ of
$$
 \frac{1}{2\delta\lambda}\int dx\,K^\delta(x,dy)c_t(x)b_t(y)|f_t(y)-f_t(x)|^2 .
$$
Interchange $x,y$ and average. The arithmetic mean of the weights is at least $\lambda W_t(x)W_t(y)$. Expanding this last squared difference gives precisely the first operator bound in (2). The same ground-state identity yields nonnegative operators with null vector $W_t$.

**Second inequality.** Here is a quantitative use of the hitting argument behind the root. For one link and every smooth $F\ge0$ vanishing at identity,
$$
 -(G F)(1)\ge c\int F(g)q_\beta(g)dg .                            \tag{3}
$$
Indeed, for $u\ge\log\beta$ use the probability convolution $R_{u,d}$ with multipliers $a_l(e^u)/a_l(e^{u+d})$ in RT54, $d>0$. Its value on $F$ at identity is the mean of $(e^{s\Delta/2}F)(1)$ at the time $s$ of a standard real Brownian first passage from $u$ to $u+d$, tilted by
$\exp[-\frac12\int_0^s(1+e^{2B_r})dr]$ and divided by the mean tilt. That representation follows by applying Itô to $I_j(e^{B_r})$ with killing $(j^2+e^{2B_r})/2$ for $j=l+1$ and $1$, as in RT54. The reflection principle gives passage density $d e^{-d^2/(2s)}/\sqrt{2\pi s^3}$. The tilt is at least $e^{-(1+e^{2(u+d)})s/2}$ and its mean at most one.

Integrate $R_{u,d}F(1)/d$ in $u$ and let $d\downarrow0$. The result is $-GF(1)$, since one can subtract $F(1)=0$ and the multiplier difference quotient integrates to $\log a_l(\beta)$ in the limit. Explicitly $0\le 1-a_l(e^u)/a_l(e^{u+d})\le\log a_l(e^{u+d})-\log a_l(e^u)$ by the probability representation. Integration of the upper bound divided by $d$ costs at most $-\log a_l(\beta)$, and on compact $u$ intervals the quotients converge to the log derivative. This justifies the limit and summation for smooth $F$.

Apply Fatou to the passage bound. For each $0<\theta\le1/\beta$, keep $\log\beta\le u\le\log(2/\theta)$, $\theta^2\le s\le2\theta^2$. The limiting tilt lower is at least $e^{-5}$. The spherical heat density against probability Haar is at least $\tfrac12s^{-3/2}$ there. Indeed Poisson summation of the character series gives
$$
 \frac{\sqrt{2\pi}e^{s/2}}{2s^{3/2}\sin\theta}
 \sum_{k\in\mathbb Z}(\theta+2\pi k)e^{-(\theta+2\pi k)^2/(2s)} .
$$
The main term in the sum is at least $\theta e^{-1/2}$ and the other absolute terms sum to at most $0.01\theta$ by bounding them by $2\sum_{k\ge1}(2\pi k+1/2)e^{-(2\pi k-1/2)^2/(4\theta^2)}$ for $\theta\le1/2$. The $s^{-3}$ integral is $3/(8\theta^4)$ and the $u$ interval has length $\log(2/(\beta\theta))$. This proves (3) with the stated slack. Apply it at each $x$ to $W_t(xg)|f_t(xg)-f_t(x)|^2$ in each link and integrate against $W_t(x)/2$. This proves (2) without a short-clock deletion or a loss per link in the normalization.

## 3. A heat comparison including multiplicities

Use either $A_t=A_t(G)$ or $A_t=cA_t(G_*)$. Write $\alpha_i(t)$ for its increasing eigenvalues on invariant $W_t^\perp$, $\xi_i$ for the increasing energies $-\log p_i$ of $P$ on invariant $\mathbf1^\perp$, repeating multiplicities. At each finite cutoff we obtain
$$
 \sum_{i=1}^k\xi_i\ \ge\ \int_0^1\sum_{i=1}^k\alpha_i(t)dt,\qquad
 \boxed{\displaystyle
 \operatorname{Tr}P^T-1
 \le \sum_{i\ge1}e^{-T\int_0^1\alpha_i(t)dt}
 \le \exp\!\int_0^1\log\!\left(\sum_{i\ge1}e^{-T\alpha_i(t)}\right)dt}
 \quad(T>0).                                                     \tag{4}
$$
All traces of the physical transfer are on the invariant space. One can restrict the integral in the middle expression to **any** measurable subset of length $p>0$ and use a normalized log average there at time $pT$ on the right.

**Proof.** Take the first $k$ orthonormal excited eigenfunctions and evolve them by the same map $f\mapsto u_t$. They are smooth and remain independent by strict positivity of the kinetic multipliers. Their Gram matrix $D_t$ starts at identity and ends at $\operatorname{diag}(p_i^2)$. By (2), $-\tfrac12\operatorname{tr}(D_t^{-1}D_t')$ is at least the trace of $A_t$ on their orthonormalized span, hence at least the sum of its first $k$ excited energies. Integrate the log determinant. For an increasing list $d_i$, $\sum_i(y-d_i)_+=\sup_{k\ge0}(ky-\sum_{i\le k}d_i)$. Integrate against $T^2e^{-Ty}dy$ on the positive line and use convexity of log sum exp on finite lists, then increase their length. No individual ordered comparison beyond $k=1$ was assumed.

For the operator details, $G_*$ is diagonal by Schur orthogonality. Its one-link eigenvalue at $l\ge1$ is
$$
 b_l=\int q_\beta(g)(1-\chi_l(g)/(l+1))dg
 \asymp \min\{(l+1)^2/\beta,\ (l+1)(1+\log_+((l+1)/\beta))\}.
$$
Indeed use $1-\chi_l/(l+1)\le C\min(1,(l+1)^2\theta^2)$ and its quadratic lower for $\theta\le1/(l+1)$ by averaging $1-\cos((l-2j)\theta)$ for $0\le j\le l$. Integrate with Haar density $(2/\pi)\sin^2\theta$. At $l=0$ set $b_0=0$. Both kinetic operators have finite heat at every positive time, as do the bounded-potential perturbations at fixed cutoff. Smooth functions form cores by the Fourier expansions. The potentials vary continuously in uniform norm in $t$, since all the weights are smooth, bounded away from zero at fixed cutoff and continuous in every spatial derivative. The jump form vanishes only on multiples of $W_t$ by (2)–(3) and the neighborhood support in each link (or compare with the Haar form using fixed-cutoff minima). Thus the eigenvalues and sums used above are well defined. In the kinetic cycle control $h=1$, $A_t(G)=G$ and (4) is exact.

### Finite spatial matrices with an explicit error budget

For $A_t(G_*)=G_*+V_t$ one has
$$
                  -C N\le V_t(x)\le C\beta N.                       \tag{5}
$$
In fact along every unit one-link geodesic, $\log h=\log M^2+\log Kh-\log\lambda$ has first derivative bounded by $5\beta$ in absolute value and second derivative between $-5\beta$ and $5\beta+\beta^2$. Count four plaquettes and differentiate the one crossing twice, retaining its nonnegative variance. Convolution by a probability of link isometries preserves the first and lower bounds, adding at most $25\beta^2$ to the upper by conditional variance. Hence $\log W_t$ has those enlarged bounds. In the paired ratio $[W_t(xg)+W_t(xg^{-1})]/(2W_t(x))$ the lower is $e^{-5\beta\theta^2/2}$ by averaging log, and the upper is $1+C\beta^2\theta^2$ for $\theta\le1/\beta$ by Taylor. Integrating the excess uses $\int\theta^2 q_\beta dg\le C/\beta$. This proves (5).

Lift the zero mode by setting $D=G_*+V_t+|W_t\rangle\langle W_t|$, $B=1+\sup_t\|V_t\|_\infty$. For $\delta>0$ project by $Q=\mathbf1_{G_*\le R}$ in the invariant space, $R\ge2(B+B^2/\delta)$. For $s>0$,
$$
 \operatorname{Tr}e^{-s D}-e^{-s}\ \le\
 e^{s\delta}\operatorname{Tr}_{Q}e^{-s Q D Q}
 +e^{-sR/4}\left(\sum_{l\ge0}(l+1)^2e^{-s b_l/4}\right)^N-e^{-s}. \tag{6}
$$
The cross term costs at most $\delta\|Qu\|^2+(B^2/\delta)\|(1-Q)u\|^2$. The remaining high operator dominates $G_*/2$ there. Apply min-max and sum the high tail on full Haar. The left side with $s=cT$ is the static excited sum in (4). At $T\to\infty$ take $\delta=T^{-2}$ and, for instance, enlarge $R$ by $T^2(1+\beta N)^2$. Then the prefactor tends to one and the tail vanishes since the one-link sum is $O(1+\beta^3)$ for $s\ge1$. These finite matrices can be enormous. No lower bound follows by just dropping the potential in (5).

### Removing the unknown vacuum at an exponential cost

The weights in the **upper test** can even be computed from a finite open chain, with a common **multiplicative** error on all energies. Put $h_0=1$, $h_{m+1}=M^2K h_m$, $m\ge0$. Use $h_m$ in place of $h$ in $W_t$, normalizing the resulting $W_{m,t}$ to Haar norm one. Let $p=(n^3-1)/N$, $c_b=\int e^{b\operatorname{Re}g}dg$ and $R_0=c_{\beta/p}^{pN}\le e^{\beta N}$. For $0<\sigma<1$ it suffices to take
$$
 m\ \ge\ R_0(2\beta N+\log R_0+\log(1/\sigma)).
$$
Then (4) holds with the right-hand static energies replaced by $\alpha_{m,i}(t)/(1+\sigma)^2$, where $\alpha_{m,i}$ use $W_{m,t}$ throughout. The bounds (5)–(6) apply to these spatial operators before this final time rescaling.

Indeed average the **unnormalized** crossing over relative vertex gauges. The average lies between $1$ and $R_0$. Jensen gives the lower since each link has zero mean. For the upper choose a spanning tree at random by translating and rotating a fixed one so every edge has inclusion probability $p$ (orientation reversal preserves the dot product). Jensen majorizes the exponential by the tree average with coupling $\beta/p$. Each tree integral factors by Haar transitivity. Thus on invariant readings $P$ has a version minorizing the probability proportional to $h(y)dy$ by $1/R_0$. Also $\max h/\min h\le e^{2\beta N}R_0$ by the Perron equation and $N$ spatial faces. Now $h_m/(\lambda^m h)=P^m(1/h)$. The oscillation contracts by $(1-1/R_0)^m$ and the minimum never decreases, so the ratio of maximum to minimum is at most $1+\sigma$. Positive convolution gives this same bound on $\max(W_{m,t}/W_t)/\min(W_{m,t}/W_t)$ uniformly in $t$.

In the variables $u=W_t f$ the ground-state form uses the paired weight $W_t(x)W_t(y)$, and the norm uses $W_t^2$. Applying the ratio bound to both, before the generator limit, compares Rayleigh quotients within factors $(1+\sigma)^{\pm2}$. Apply min-max **including** the zero eigenvalue to avoid mismatched centering. The derivative estimates for (5) hold unchanged for $m\ge1$. This eliminates an unknown eigenfunction from the test. It still requires large integrals and accurate matrix entries. The open-chain length is an approximation cost at fixed cutoff, separate from the physical time $aT$.

## 4. Target, failures and cost

* For (1), take the matched stationary hypotheses of [TN54 §4](tensor54.md). In particular require a total family of centered bounded invariant predictions with all Gram returns at fixed positive physical times and squared norms converging on one prescribed cutoff and volume schedule. Take $v=P^{\lfloor w/a\rfloor}f_a$, $\epsilon=a/\tau$ at fixed $\tau>0$. One common $d>0$ in the limiting lower of (1) relative to $\langle v,Pv\rangle$, at arbitrarily large **fixed** waits for each member, suffices. Indeed $g(e^{-aE})\to\tau E/(1+\tau E)$ at fixed energy. Positive waits suppress the high tail. Late reweighting by $e^{-2wE}$ concentrates at the bottom of each nonzero spectral measure, giving edge at least $d/(\tau(1-d))$ for $d<1$. Totality excludes an extra invariant. A weight $10^{-12}$ at $E=10^{-4}$ or zero mixed with energy one hides the failure of a sizable loss at $w=0$ and controls the ratio after a long wait. Neither (1) nor one bounded observable enforces the uniform estimate.
* For (4) it suffices on the cube $n=2T$ at integer $T\ge1024$ to bound the static geometric heat mean by $1/44$ to use [HD54 (1)](hard54.md) under its enlargement assumptions. For a physical lower bound require $aT$ bounded above. Alternatively, the first inequality at $k=1$ seeks $\int\alpha_1\gtrsim a$ directly on the matched sequence of boxes. The local bound (3) pays for jumps in **all** directions. Slow variation across the coupled spatial density is unresolved. This stationary construction does not identify the volume-first swap-positive law, its static sector, nontriviality or a continuum Yang–Mills theory.
* The terms in (1) can be sampled as bilinear expectations of Markov words on $\nu$ starting in stationarity. Use $g(L)=(L-r(L))/\rho$ and expand each $\ell=I-r$. Each $r$ uses a fresh geometric length of mean $1/\epsilon$ on positive integers. Every $CC^*$ uses its own conditional draws. Attach independent endpoint draws for the two copies of $Cv$, even at an identical chord. If only $f_a$ is available, use independent actual $P$ walks of length $\lfloor w/a\rfloor$ from those endpoints. Sharing a draw would insert a conditional variance. For $|f_a|\le M_0$ and $\rho\ge1/2$, the resulting signed estimators are bounded by $8M_0^2$ with expected transition count $O(1/\epsilon+w/a)$ per trial. Project estimated $(J,H_1)$ to $0\le H_1\le J$. The fraction is $O(\epsilon^{-2})$-Lipschitz there by differentiation. Chebyshev thus gives sufficient independent full trials $O(M_0^4/(\epsilon^4 p_0\eta^2 B_v^2))$ for absolute error $\eta B_v$ with failure probability $p_0$, $B_v=\langle v,Pv\rangle>0$. The denominator itself can be estimated with two independent waited endpoints across one actual step. Tiny $B_v$ is expensive. For independent replicas the bridge laws tensorize, spatial energies add and full heat traces multiply. The bilinear terms for additive centered tests add before forming the fraction. Repeated labels are not replicas. Exact samplers, Perron evaluation and a quadrature for (4)–(6) are not supplied.

## 5. Sources, scope and falsification

Reused the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round55.md), [KB27](kinetic27.md), [KT28](kinetic28.md), [SG34](score34.md) and [ND54](new54.md). KB27 extracts a common deterministic heat clock with a volume-dependent omission. Here (3) keeps exact mass and prices short jumps. Default-branch search “gauge conditional variation forest” returned no files. The “fresh gauge” open PR search returned [#9868](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/9868) by title. No priority inference. For comparison, James P. Hobert and Dobrin Marchev [Theorem 3, esp. (7)](https://arxiv.org/pdf/0804.0671#page=11) compare conditional expectation variances for nested experiments. The correction in (1) tracks a particular waited vector. Philip Hartman [Theorem 1.0(a), pp. 267–268](https://www.numdam.org/article/ASNSP_1976_4_3_2_267_0.pdf#page=2) gives the infinite divisibility behind RT54. Giovanni Conforti and Christian Léonard [§5, (5.3)](https://arxiv.org/pdf/2104.10948#page=18) match reversed jump fluxes. Here the forward/backward comparison is derived by symmetric convolution before taking the generator limit.

I revisited the passages pinned in the [OpenAI record](reading-openai.md) and the following proof steps at d8a83e95. Only the methodological questions about conditioning, copies and one common comparison are used. No zeta or tensor theorem is a premise.

* OpenAI, [Euclidean geometry, ew.tex 38–118][eu]. Interpolation enforces the integer relation on the support. Two nonnegative sums of local weights after restriction force first the copied label and then agreement of the auxiliary labels. Tensor powers amortize the interpolation alphabet. A gauge label that can be copied does not supply independent endpoint draws.
* OpenAI, [Arithmetic tensor geometry, 432–520][rank] and [6991–7140][ar]. A Frobenius-small block controls kernel dimension, while the surviving minor also requires the stated divisibility and denominator. In segment extrusion the code differences remain free by a bijection on independent words, and the commuting translations admit simultaneous triangularization. The free code count does not supply that product law for Wilson weights. In (4) the determinant comes from a common real Gram matrix with its actual singular values.
* OpenAI, [Adelic comparison, 1655–1684][ad] and [1794–1838][ad2]. The short-decomposition contradiction gives an envelope. Simultaneous selection still needs separation after taking products of the tests with integer multiplicities, then compactness. Independently optimizing gauges on each vector cannot replace the simultaneous comparison in (4).
* OpenAI, [Simultaneous comparison, 683–813][si]. Restriction is compatible in the diagonal limit. Closed domination on the support avoids uncountable intersections. Only finite prime sums pass through weak convergence before nonnegativity is used. The Wilson interpolation uses one fixed cutoff throughout (4) and no arithmetic height.
* OpenAI, [Dedekind application, 444–512][digit] and [6023–6160][de]. The second digit leaves all first digits available until the pad too is specified. For a falling envelope the proof compares the minimizing clause after lowering with a maximizing facet before lowering. Place-specific certificates price the same unmodified characteristic-zero sector, then the intercept derivative is taken. Neither such certificates nor a number-field integral sector are available here. The relevant independent variation is instead quantified by $J,H_1$ in (1).

[Diagnostic](fresh55.py), Python 3 with NumPy. Two adjacent open $\mathbb Z_2$ plaquettes have a common tree edge. The loop signs give the four-state quotient. Three edges unique to each plaquette and one shared give kinetic exponents $4,4,6$ on the three nonconstant characters. Cutting one unique chord per plaquette leaves tree exponents $3,3,4$. This tests the noncommuting correction, the integrated squared loss, the Gram bound and a wrong posterior. It also tests the finite iterate energy comparison using the measured two-step weight range, the exact cycle scalars, the correlated signs and a tiny slow component. A separate SU(2) character quadrature compares the restricted jump multipliers with the full log Bessel multipliers at five degrees through 128. The first 40-node uniform-parameter quadrature missed the endpoint loss by about $4.5\,10^{-5}$ at $\beta=1.27$. Using $t=u^3$ and 96 nodes resolved the discrepancy against the independently computed transfer loss. Floating arithmetic has no certified error. These controls supply no Wilson simulation or proof of (2)–(6).

[eu]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L38-L118
[rank]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L432-L520
[ar]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7140
[ad]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1655-L1684
[ad2]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1794-L1838
[si]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L683-L813
[digit]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L444-L512
[de]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6023-L6160
