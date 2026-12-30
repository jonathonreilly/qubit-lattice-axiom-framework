# MC290. A single noisy arithmetic mean for the ordinary Wilson heat and a matched vacuum test

30 December 2026 UTC. Working argument using [BD289 §§1,4–5](bond289.md), [GD119 §3](singular119.md) and [TN51](tensor51.md). [Finite controls](critic290.py). Same-lineage work. No independent check or physical measurement.

## 1. The static channel

Use the ordinary isotropic pure four-dimensional SU(2) Wilson theory in BD289, spatial side $s\ge4$, probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$, $\beta>0$, both spatial halves, time links integrated in the physical transfer, vertex invariants. Write $R=T/\|T\|$, $\rho_0=1,\rho_1,\ldots$ for its decreasing positive eigenvalues with multiplicity, $Z_j=\operatorname{Tr}R^j$.

For integer $j\ge2$, take $h^2=R^j(x,x)/Z_j$, the ordinary periodic row density, and $B=\langle h,Rh\rangle$. Alternatively take $h=\Omega$ the positive unit Perron vector, $B=1$. In the common temporal frame sample the BD289 pair with density proportional to
$$
 h(x)e^{-S(x)/2}\exp(-\beta|x-y|^2/2)e^{-S(y)/2}h(y)
$$
against row Haars, where $S$ is the spatial action. In general this pair differs from the periodic two-row marginal. Keep only
$$
 D=(X+Y)/2,\qquad Z=D+N/(2\sqrt\beta),\qquad N\sim{\cal N}(0,I_{12s^3})
$$
with independent noise. Put $\nu=\operatorname{law}(D)$. On vertex invariants write $1=\eta_0\ge\eta_1\ge\cdots$ for the squared singular values of $u\mapsto E[u(D)\mid Z]$ in the two probability spaces. Then
$$
 \boxed{\qquad Z_j/B^j\ \le\ {\cal H}_j=\sum_i\left(\frac{\eta_i}{2-\eta_i}\right)^j .\qquad}       \tag{1}
$$
In particular $B$ need never be estimated to use $Z_j\le\mathcal H_j$. For $j=pM$, $M\ge1$, $p\ge2$ integers and $h$ prepared at this $j$,
$$
 \boxed{\quad -\log(\rho_1^M)\ \ge\
 \frac{p-1}{p} M\log(2/\eta_1-1)-\frac{\log Z_M}{p},\qquad
 \log(2/\eta_1-1)\ge\log(1+\Lambda_D/(2\beta)).\quad}                \tag{2}
$$
Here $\Lambda_D$ is the first centered Rayleigh infimum for the ordinary Euclidean gradient on smooth invariant functions of $D$. In the stationary case one can omit the last cost and take coefficient one in place of $(p-1)/p$. Also $\Lambda_D\ge2\Lambda_1^h$ for the full compact pair gradient of BD289 by the two half derivatives and tangent projection. The channel itself requires no gradient lower bound.

For a positive integral realization let $\gamma$ be the noise density, $p_Z=\gamma*\nu$. The operator with levels $\eta_i$ has kernel
$$
 K(d,e)=\int\gamma(z-d)\gamma(z-e)/p_Z(z)\,dz
$$
against $\nu$, restricted to invariants. It is trace class. Indeed if $|D|\le r$ then even the unrestricted trace is at most $\exp(16\beta r^2)$ by Jensen on $1/p_Z$ and the Gaussian likelihood second moment $\int\gamma(z-d)^2/\gamma(z-e)\,dz=\exp(4\beta|d-e|^2)$. The kernel is continuous by compact support and Gaussian tails. Its unit level is simple since the observation density is everywhere positive. Use $L$ independent of the chain with
$$
 \Pr\{L=\ell\}=2^{-j-\ell}\binom{j+\ell-1}{\ell}\quad (\ell\ge0).
$$
Then $\mathcal H_j=E_L\operatorname{Tr}_{\rm inv} K^{j+L}$ by the nonnegative power series. For each power integrate the cyclic product of the kernels against independent copies of $\nu$, twisting the last argument by a common Haar vertex gauge. This is the trace by the gauge projector and Hilbert–Schmidt composition, since the powers are at least two. No test on unobserved directions of a pair at fixed mean occurs.

## 2. Proof at all multiplicities

Let $\sigma_i$ be the ordered positive invariant eigenvalues of the conditional chain $P_h$ of the modified pair in its own row marginal $hRh/B$. This chain is compact, self-adjoint and positive by the transfer kernel and the common frame. In particular the action on invariants is $P_hf=R(hf)/(Rh)$. For ordinary real Haar eigenfunctions $\phi_i$ use the first $k$ functions $\phi_i/h$. Their Gram is $G/B$, $G_{il}=\int\phi_i\phi_l (Rh/h)$, and their $P_h$ matrix of inner products is $\operatorname{diag}(\rho_i)/B$. Thus by compression and Hadamard,
$$
  \prod_{i<k}\rho_i\le\det G\,\prod_{i<k}\sigma_i
                  \le\prod_{i<k}G_{ii}\sigma_i .
$$
Weight the log partial sums by consecutive differences of $w_i=\rho_i^j/Z_j$ as in BD289 (4), first cutting the weights off at finite index. The finite-cutoff multiplier $Rh/h$ is bounded above and away from zero. The ordinary mean energy is finite by trace class, and the nonnegative energy sums pass by monotone convergence. Jensen gives $\sum w_i\log G_{ii}\le\log B$ by the periodic diagonal. Hence
$$
 \sum_i w_i(-\log\rho_i)\ \ge\ -\log B+\sum_i w_i(-\log\sigma_i).       \tag{3}
$$
For $\Omega$ this follows directly from $\sigma_i=\rho_i$. Gibbs' inequality gives $Z_j/B^j\le\sum_i\sigma_i^j$. For (2), drop $-\log B$, divide (3) by the excited probability and use BD289 (6)'s Jensen estimate with $-\log\sigma_1$ on the right. Explicitly the excited mean of $-\log\rho$ times $(p-1)M$ is at most $\log[(Z_M-1)/(Z_j-1)]\le\log Z_M-p\log(\rho_1^M)$. This division retains arbitrarily small surviving weights.

Given $Z$, the endpoints are iid by Gaussian completion of the square. For orthonormal eigenfunctions $f_i$ of $P_h$ form the orthonormal family
$$
 F_i=\frac{f_i(X)+f_i(Y)}{\sqrt{2(1+\sigma_i)}} .
$$
The map $F\mapsto E[F\mid D]$ contracts. Composing it with prediction at $Z$ gives $E[F\mid Z]$ since the added noise uses only $D$. On the displayed family the latter images are orthogonal with squared norms $2\sigma_i/(1+\sigma_i)$, since $E[E(f_i(X)\mid Z)E(f_l(X)\mid Z)]=E[f_i(X)f_l(Y)]$. The singular-value principle yields
$$
       \eta_i\ge\frac{2\sigma_i}{1+\sigma_i},\qquad
       \sigma_i\le\frac{\eta_i}{2-\eta_i}.                           \tag{4}
$$
This proves (1) and the first part of (2). For the second part take a smooth bounded centered invariant $g(Z)$ and $v(d)=E_N g(d+N/(2\sqrt\beta))$. Gaussian differentiation and projection onto the first Hermites give
$$
 E|\nabla v(D)|^2\le4\beta(Eg^2-Ev^2).
$$
Apply $\Lambda_D$ and take the supremum for the adjoint on centered functions, using density and averaging. Thus $\eta_1\le(1+\Lambda_D/(4\beta))^{-1}$. The first Hermite of a Gaussian control attains both steps.

## 3. An optional heat from gradients on the mean alone

Let $\lambda_i$ be the increasing invariant levels, including zero, of the closure of $\int|\nabla f|^2d\nu$ on smooth restrictions. For $c>0$ put $b_c=\log(1+c/4)/c$. Then
$$
 {\cal H}_j \ \le\
 (1-e^{-c b_c j})^{-12s^3}
 \sum_i \big(2\exp(b_c\lambda_i/\beta)-1\big)^{-j}.                \tag{5}
$$
For polynomial sides at physical times take $c=j^{-1/2}$. The prefactor tends to one, $b_c\to1/4$, and a level with $\lambda_i/\beta\to0$ has effective rate $(1+o(1))\lambda_i/(2\beta)$. Keep the displayed nonlinear expression for large levels.

For domain details, relative to the mean of two independent Haar rows the density of $\nu$ is bounded above and away from zero at fixed cutoff. The independent mean density for one link at Euclidean radius $r$ is proportional to $\sqrt{1-r^2}/r$ on $0<r<1$ by the cosine density of two three-sphere points. Local ordinary closability on that open product suffices since the omitted sets are null. The mean pullback is an isometry to the compact pair and costs at most half the energy. Thus the form embedding is compact and its heat trace finite by comparison with the smooth positive compact pair, also without gauge projection.

For variance $t$ growing from zero to $1/(4\beta)$ predict functions of $D$ from $D+\sqrt t N$. For any first $k$ input singular vectors for the final channel, the prediction Gram starts at $I$ and ends at $\operatorname{diag}(\eta_i)_{i<k}$. They have continuous bounded representatives by the kernel above. At positive $t$ write each prediction as the ratio of the convolutions of $f\nu$ and $\nu$ with that Gaussian. Differentiating their Gram gives minus the integrated gradient Gram, by the heat equation with generator $\Delta/2$ and integration by parts. Compact source support bounds the prediction derivatives on closed positive time intervals and gives Gaussian tails. Approximation by continuous extensions gives the initial Gram. At each intermediate time orthonormalize and pull back by $D+\sqrt t N$. In the product of the mean form and $c\beta$ times standard Gaussian energy, with joint gauge invariance, this costs at most $1+c\beta t$ times the output gradient. Denote the ordered product levels by $\mu_i$. As in BD289 (3), the log determinant derivative and minimum principle give
$$
   \sum_{i<k}-\log\eta_i\ge\int_0^{1/(4\beta)}
               \frac{\sum_{i<k}\mu_i}{1+c\beta t}\,dt
              =\frac{b_c}{\beta}\sum_{i<k}\mu_i .
$$
The positive levels of $K$ exhaust the input space since convolution by a Gaussian is injective on finite signed measures by Fourier transformation. The partial sums imply $\sum_i\eta_i^a\le\sum_i\exp(-a b_c\mu_i/\beta)$ for every $a>0$ by integrating the positive parts as in BD289 §3. For the product trace, each twisted mean heat trace is nonnegative. Indeed the form contracts under normal contractions by smooth approximation, so the resolvent preserves positivity by minimizing on positive parts, hence so does the semigroup by its resolvent limit. Its half-time Hilbert–Schmidt kernel is nonnegative almost everywhere. Pair two such kernels, one translated, to obtain the assertion. Gauge averaging as in BD289 §3 bounds the product heat by the invariant mean heat times the unrestricted Gaussian heat. Now take $a=j+L$ and average, bounding the latter factor at $a=j$. This proves (5).

## 4. Vacuum selection allowing stationary sets of vanishing weight

Use only $h=\Omega$. Suppose for every $\epsilon>0$ there is $\kappa_\epsilon>0$ such that for all sufficiently large inverse spacings $m$ and all sufficiently large sides at that cutoff,
$$
 m\,E\operatorname{Var}(u(D)\mid Z)
   \ \ge\ \kappa_\epsilon\big(\operatorname{Var}u(D)-\epsilon\|u\|_\infty^2\big)       \tag{6}
$$
for every bounded real invariant $u$. Take stationary time then the spatial limit at each cutoff and then refinement on the *same* matched family. Assume constants and a total family of finite combinations with centered real invariant row representatives $f$, uniformly integrable squares in these limits, and convergence of their translated Grams to the strongly continuous physical semigroup at fixed physical times, including zero. Bounded buffered readings with bounded row predictions qualify for the integrability condition. The conclusion is a simple vacuum. If one common $\kappa>0$ works for every $\epsilon$, the physical edge is at least $2\kappa$ there.

Indeed write $P=P_\Omega$, $q_l=\langle f,P^l f\rangle$, $g=P^n f$ and
$$
 U(D)=E[(g(X)+g(Y))/2\mid D].
$$
Then $q_{2n+1}=\|E[U\mid Z]\|^2\le\|U\|^2\le(q_{2n}+q_{2n+1})/2$. Clip $U$ at $\pm C$. The conditional variance cannot increase by the iid conditional difference formula. The ordinary variance after clipping is at least $\|U\|^2-r_C$ with $r_C\to0$ uniformly in $n$ in the indicated limits. Indeed the squared clipping error has expectation bounded by $E[(|f|-C)_+^2]$ by conditional Jensen and stationarity, and the second moments stay bounded. Thus
$$
 m(q_{2n}-q_{2n+1})\ge
     2\kappa_\epsilon(q_{2n+1}-r_C-\epsilon C^2).
$$
The losses $q_l-q_{l+1}$ decrease by the nonnegative transfer spectrum. Sum the preceding $\lfloor mS\rfloor$ increments up to $2n$, with $2n/m\to T>S>0$. The one-step discrepancy at positive times vanishes by $\sup_{0\le r\le1}r^l(1-r)\le1/(l+1)$. For the limiting Gram $q$ this yields
$$
 q(T-S)-q(T)\ge 2\kappa_\epsilon S(q(T)-r_C-\epsilon C^2).          \tag{7}
$$
First send $T\to\infty$ with $S,C,\epsilon$ fixed. Then send $\epsilon\downarrow0$ and $C\to\infty$. This excludes an invariant component on the centered total family. With a common $\kappa$, send $\epsilon\downarrow0$ and $C\to\infty$ first. Iterating (7) on equal subdivisions, extending to time zero by continuity, gives $q(T)\le e^{-2\kappa T}q(0)$. Density and the spectral theorem finish. No uniform conclusion for every cutoff unit follows from defects as in (6).

## 5. Simultaneous conditional refresh bounds for actual Wilson predictions

The additive noise yields a volume-independent estimate for the *sum* of conditional losses. For $g(Z)\in L^2$ put $v(d)=E_Ng(d+N/(2\sqrt\beta))$ and $\delta=E\operatorname{Var}(g(Z)\mid D)$. Write $a_l=2\Phi(-l\sqrt\beta)$ with $\Phi$ the standard normal distribution function. Let $\mathcal A$ be any disjoint collection of blocks of at most $k$ spatial edges, and let $-A$ indicate the complementary edges. Then
$$
 \boxed{\quad
 \sum_{A\in\mathcal A}E\operatorname{Var}(v(D)\mid X_{-A},Y)
     \le\frac{\delta}{a_{\sqrt k}},\qquad
 \sum_{A\in\mathcal A}E\operatorname{Var}(v(D)\mid D_{-A})
     \le\frac{\delta}{a_{2\sqrt k}} .\quad}                         \tag{8}
$$
The first bound also holds after exchange. The second also holds on conditioning on $X_{-A},Y_{-A}$.

Indeed, at fixed $D=d$ let $h_A(d)$ be the variance over $Z_A$ of the conditional mean obtained by first averaging $g(Z)$ over the noise on $-A$. These centered block projections are orthogonal in the conditional Gaussian product. Hence $\sum_A h_A(d)\le\operatorname{Var}(g(Z)\mid D=d)$. If $d,e$ agree outside $A$, the averaged function of $Z_A$ is identical in both experiments. The two normal densities in $A$ overlap in mass $2\Phi(-\sqrt\beta|d-e|)$ by cutting at the perpendicular bisector. For two independent conditional redraws, $|d-e|\le\sqrt k$ when only $X_A$ changes and $|d-e|\le2\sqrt k$ for the other conditionings. At fixed exterior, center the averaged function by its mean over the conditional input $d$. Let $\mu_d$ denote the conditional Gaussian output kernel there. Put $l=\sqrt k$ or $2\sqrt k$ accordingly. For any two input laws supported on that conditional range, the output total variation distance is at most $(1-a_l)$ times the input total variation by decomposing their signed difference into positive and negative parts and averaging the pairwise bound. Thus the input to output to posterior-input kernel has the same contraction bound on centered signed measures, since the posterior is another probability kernel. It is positive self-adjoint on the conditional input law. Its nonconstant eigenvalues are at most $1-a_l$ by applying this bound to each eigenfunction times the input law. Compactness follows from §1's likelihood estimate on the bounded block. By adjunction the variance of the averaged function predicted from the input is at most $(1-a_l)$ times its output variance. Thus the conditional variance of $v$ is at most $(1-a_l)/a_l$ times the conditional mean of $h_A$, which proves (8).

For a centered unit $f$ in the span of $P_h$ levels at least $\sigma>0$, use $g(Z)=E[f(X)\mid Z]$, $Q=E g^2=\langle f,P_hf\rangle$. The inner product of $v(D)$ with $(f(X)+f(Y))/2$ is $Q$ by conditional independence of the noise given the pair. Consequently
$$
 \|v\|^2\ge 2Q^2/(1+Q),\qquad
 \frac{\delta}{\|v\|^2}\le\frac{1-Q}{2Q}\le\frac{1-\sigma}{2\sigma}. \tag{9}
$$
These are simultaneous Rayleigh estimates on a subspace of the same dimension. In particular for stationary physical levels $-\log\sigma=O(1/m)$, if $\beta/\log m\to b$, the first relative sum is $O(m^{-1+kb/2+o(1)})$, the second $O(m^{-1+2kb+o(1)})$ by the Gaussian tail bounds. At $b<2/5$ every disjoint collection of five-link blocks in either row separately has vanishing total loss, as do all individual mean links together. This includes $b=11/(3\pi^2)$ on the history hypothesis of [UV235 §1](outside235.md). These are the smoothed mean predictions. For the variational infimum $L$ of the sum of all singleton $X$ and $Y$ refresh forms on centered invariant functions of $D$, (8)–(9) give $-\log\sigma_1\ge\log(1+a_1 L)$. For integer $j=pM$ and the periodic law, applying the same excited-weight division directly to (3) thus gives
$$
 -\log(\rho_1^M)\ge\frac{p-1}{p}M\log(1+a_1L)-\frac{\log Z_M}{p}.
$$
No global Gaussian field needs to be retained in $L$. For $p$ as in BD289 §5 and $M/m\to A>0$, a bound $L\ge c/(m a_1)$ on every side at least $2M$ would ensure a limiting lower of $Ac$ for the left side. This lower for the refresh form is open.


## 6. Discrimination and a strict separation

* **Gaussian field.** For the stationary BD289 Gaussian oscillator with $q=e^{-E/m}$ one has $\operatorname{Var}D=q/[2\beta(1-q)]$, hence squared singulars $(2q/(1+q))^k$ on Hermite degrees $k$. This follows by taking conditional means of the normalized Gaussian exponential generating functions. The first level attains (4) and the gradient factor in (2). Take independent modes with $E=\sqrt{h_*^2+4\pi^2|k|^2/A_{\rm box}^2}$, $A_{\rm box}=2M/m$, $M/m\to A>0$, with a growing finite grid in $\mathbb Z^3$. At $h_*>0$, $2q/(1+q)\le\sqrt q$ shows $\mathcal H_M$ bounded by the unprojected ordinary heat at $M/2$. This tends uniformly to one as $A$ increases after the cutoff limit, since $ME/(2m)\ge ((M/m)h_*+\pi |k|)/(2\sqrt2)$. Even total occupation only reduces this upper.
* **Zero-deleted massless even field.** Already unordered two-particle states give ordinary heat excess above $1/9$. Use the six shells $|k|^2=1,\ldots,6$, counts $(6,12,8,6,24,24)$, and lower bounds $1/d_i$ for $e^{-\pi\sqrt i}$ with $d=(24,88,240,540,1140,2250)$. Their sum with these counts is $S=435007/940500$. The contribution exceeds $(S^2+6/24^2)/2>1/9$. The runner certifies the exponential bounds by rational upper series. Thus (1)'s static upper cannot pass $10/9$, also when projecting to even functions on both sides of the channel.
* **Rare bit.** Take a stationary two-state reset chain $P=rI+(1-r)\Pi$ with $\Pi$ averaging masses $(1-a,a)$, $a\downarrow0$, $r=e^{-1/m^2}$. Its symmetric transfer in counting measure is $rI+(1-r)vv^\top$ with $v=(\sqrt{1-a},\sqrt a)$. On signs it has the Gaussian crossing by taking $e^{-2\beta}=T_{12}/\sqrt{T_{11}T_{22}}$. By (4) the stationary $\mathcal H_M\ge 1+r^M$, whose lower bound tends to two. Yet (6) holds eventually for any fixed common $\kappa$, since $D$ differs from its majority value with probability at most $2a$ and the variance is at most $8a\|u\|_\infty^2$. The centered bit unit has non-uniformly integrable square. A fixed nonzero minority mass fails (6) by the bounded sign test and its conditional variance estimate in §4.

### A compact control on the same logarithmic coefficient

Keep the Wilson temporal crossing, SU(2) rows, vertex symmetry and ordinary cubes $s=2M$, $M/m\to A>0$. Change the spatial half multiplier to $\exp(m F^2)$ with $F$ the half trace of one elementary plaquette, and take $\beta/\log m\to c_*\in(0,1/2)$. Use stationary endpoints. The unprojected temporal-gauge transfer factors over the four-link plaquette block and singleton links. The product Perron vector is gauge invariant by uniqueness. Thus the stationary mean law is a product of blocks before projection.

The full pair gradient has exponentially small gap. The stationary plaquette-block row density is proportional to $e^{2mF^2}$ times a factor of ratio at most $e^{16\beta}$ by the Perron equation and the four crossings. The law is symmetric under a selected link center flip by uniqueness. A smooth odd clipped sign of $F(X)$ equal to the sign outside $|F|<1/2$ has variance tending to one and energy $O(e^{16\beta-5m/8})$ by comparison with $|F|>3/4$, a set of fixed positive Haar mass.

We show that even the unrestricted channel on any single block satisfies
$$
                       1-\eta_1\ge m^{-2c_*-o(1)}.                \tag{10}
$$
For singleton links this follows immediately from the diameter two and the total variation argument in §5. For the four-link block let $C$ be the compact set of unit-link configurations with product $+1$ or $-1$ around the plaquette, using its orientations. It is two copies of $\mathrm{SU}(2)^3$, each connected, interchanged by a single link flip of Euclidean displacement two. Every possible mean $d$ lies within distance two of $C$. Indeed normalize each coordinate, choosing freely at zero, then change the coordinate of smallest original radius $r$ to force the product to a nearer choice of sign. The sign can ensure nonnegative inner product with the normalized coordinate. This costs at most $4(1-r)^2+2r\le4$ in total squared distance.

For fixed small $\epsilon>0$ every ball of radius $\epsilon$ centered on $C$ has $\nu$-mass at least $c_\epsilon e^{-2\beta\epsilon^2}$ uniformly for large $m$. To see this, first normalize the one-end measure proportional to $e^{mF^2}\Omega$. It concentrates in any fixed neighborhood of $C$ by the same crossing ratio estimate as above. Gauge changes and the center flip act transitively on $C$ by isometries and preserve this measure. A finite cover therefore gives a common positive lower for those balls. Drawing both endpoints there puts the mean there, and the crossing factor is at least $e^{-2\beta\epsilon^2}$ with normalizer at most one.

Use a finite $\epsilon$-net of centers in $C$ connected by steps at most two, adding a flipped pair of centers for the bridge. Such a net exists by connectedness in each sign component. For bounded $u$, write $g(Z)=E[u(D)\mid Z]$ and $H(d)=E_N[(u(d)-g(d+N/(2\sqrt\beta)))^2]$. Integrating against the common part of the two normal laws gives
$$
 a_l|u(d)-u(e)|^2\le2H(d)+2H(e)\qquad (|d-e|\le l).
$$
Join two mean draws via their nearest net centers and a simple path in the fixed net, replacing each center along the path with an independent draw conditioned on its $\epsilon$-ball. Every step is at most $l=2+2\epsilon$. Cauchy along this bounded path and the ball-mass lower bound give
$$
 \operatorname{Var}u\le C_\epsilon e^{2\beta\epsilon^2} a_l^{-1} E H(D).
$$
Truncation extends this to all square-integrable $u$. Taking logarithmic exponents then $\epsilon\downarrow0$ proves (10).

The unrestricted block trace is at most $e^{64\beta}$ by §1. Thus
$$
 0\le\log{\cal H}_M\le3s^3 e^{64\beta}(1-m^{-2c_*-o(1)})^{M-1}=o(1)
$$
by dropping the projection, bounding $\eta/(2-\eta)\le\eta$ and multiplying the block power traces. The noisy criterion passes while the full compact gradient heat fails. This is a separation on changed spatial weights only.

## Sources and decision

Compare Bo’az Klartag and Or Ordentlich, [Theorem 1.1 (19), (60) and the upper proof (65), §3](https://arxiv.org/pdf/2406.03427#page=15). Their statement bounds maximal correlation squared by $1/(1+s/C_P)$ for Gaussian noise of variance $s$. The proof differentiates the variance of the quotient prediction and uses subadditivity of the Poincaré constant. Here the first-level argument is by adjoint projection and the volume argument differentiates the entire Gram, with no log-concavity assumption. [GD119 §3](singular119.md) projects a stationary prediction onto endpoint sums. [TN51](tensor51.md) uses weak separation tests and a separate heat input. For the single-channel contraction in §5 compare Yury Polyanskiy and Yihong Wu, [§2.1 (7)–(9)](https://arxiv.org/pdf/1508.06025#page=5), crediting Dobrushin and their Theorem 1 source [CKZ98]. We prove the required special case above and apply it inside orthogonal noise projections. Main code and open PR searches for Wilson midpoint gradient, Wilson proximal sampler and Wilson Gaussian singular values returned no matches.

**Decision.** Test the sum of both one-row refresh forms in (8) for a lower of order $1/(m a_1)$ on all centered invariant functions of the mean with the long periodic endpoints of (2). Test (6) on the actual stationary midpoint before imposing a full compact gradient estimate if only matched vacuum selection is needed. For all cutoff units seek $\mathcal H_M<10/9$ with slack on side $2M$ at fixed physical duration, using [OR263 (1)](orbit263.md) as the conditional propagation input. The alternative (2) keeps BD289's long preparation on every larger cube. None of those interacting estimates, a total nontrivial match or a physical edge is established here.
