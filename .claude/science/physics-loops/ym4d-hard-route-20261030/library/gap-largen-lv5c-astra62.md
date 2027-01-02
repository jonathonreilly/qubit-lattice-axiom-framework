# Repo search

Row 1761, LANGEVIN LV5c. Source checkout `1c2f946bb`. Research text, author check only.

- **CITED.** Row 1746 gives the bridge marginal, the classical Wilson maximisers and the filling-number test (MC). Its threshold is labelled ARGUED and uses a line approximation. Its Monte Carlo run uses Wilson weights. The ladder assigns the open bridge question to row 1761. [Row 1746, §§4.5–4.6 and 7.3](gap-largen-lv5-fable.md) · [LANGEVIN, LV5c](ladders/LANGEVIN.md)
- The target-specific prior file is absent. The lead's 8 November digest finds spatial winding carriers. I checked PR 10114's `CODEX_REVIEW_C2.md:140` and PR 10141's registry row GEOH-O6 for that distinction. Outside this lane, a search for the frustrated ring, filling number, SU(N) bridge and affine Weyl alcove on main (`8b11ae2bb`) and PRs 10114, 10133, 10134, 10141 and 10144 returned a matter-sector half-filling mutation check. The local open registry, open-core list, L17C and port map gave no competing assignment. [Lead digest, §4](prior/repo-search-2026-11-08.md)
- **CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the Wilson bond conditional at outline lines 2094–2110. Their heat kernel at 1946–1960 is on the space-time torus. CA-I 42724–42760 fixes group and lattice conventions. The outline chunks, obligations and CA index gave no entry for this central bridge. [Outline, pinned source](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2094-L2110) · [CA-I, pinned source](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L42724-L42760)
- **CITED.** The repository rebuilds the Prékopa–Leindler marginal inequality and the Bobkov–Ledoux proof of the Poincaré inequality. We use both on the ordered bridge angles. [Upper chain by hand, §2, Lemmas PL and P](upper-chain-by-hand.md)

**Result.** The proposed filling mechanism fails for the exact heat kernel. For $t=T/4$ and $0<T\le\pi^2/2^{16}$ there are exactly two limiting arcs. The upper semicircle contains exactly $N/2$ eigenvalues except on an event of probability at most $8e^{-5N}$. More generally, (4) excludes a positive variance floor whenever eigenvalues enter fixed collars in the gaps with exponentially small probability.

## Proof plan

Lift the ordered angles to the trace-zero affine Weyl alcove. Identify their bridge with a killed Euclidean bridge, including its affine wall. Prove a variance bound for fillings using convexity of that domain. Test time reversal separately. Evaluate the constants for the two heat-kernel matches at block side two, then identify the four-dimensional marginal that the test needs.

## The bridge on the affine Weyl alcove

**PROVED.** Take even $N=2m$, $0<t=\tau<T$ and $v=t(T-t)/T$. Use the generator $\Delta_{SU(N)}/2$ for the metric $-N\operatorname{Tr}(XY)$. Its Gaussian in angle coordinates has exponent $-N|z|^2/(2t)$, as in row 1746. Set

$$
 H=\{z\in\mathbb R^N:\ \textstyle\sum_j z_j=0\},\qquad
 A=\{z\in H:\ z_1<\cdots<z_N<z_1+2\pi\}.
$$

Use Euclidean measure and gradient in $H$. Write $D_z=\operatorname{diag}(e^{iz_j})$. Sorting trace-zero lifts modulo permutations and $2\pi\{k\in\mathbb Z^N:\sum k_j=0\}$ gives one point of $\overline A$ for each conjugacy class. Indeed, take angles in $[0,2\pi)$ with sum $2\pi l$. Subtract $2\pi$ from the largest $l$ and sort again. A lift of width at most $2\pi$ and trace zero must make that same cut, up to ties. The two endpoints are $a=0$ and $b=(-\pi,\ldots,-\pi,\pi,\ldots,\pi)$ with $m$ of each sign. This fixes the lift even at the central endpoint.

Let $p_s^A$ be the heat kernel for $\Delta_H/(2N)$ with absorption at every wall of $A$. For regular endpoints $x,y\in A$ the density of the ordered angles at time $t$ of the radial bridge, relative to $dz$, is

$$
 f_{x,y}(z)=\frac{p_t^A(x,z)\,p_{T-t}^A(z,y)}{p_T^A(x,y)}. \tag{1}
$$

To see this, put $h(z)=\prod_{i<j}2\sin((z_j-z_i)/2)$. Haar volume in these coordinates has factor $h^2$. Conjugation in each off-diagonal complex $ij$ direction contributes the real Jacobian $|e^{iz_j}-e^{iz_i}|^2$. The diagonal tangent metric is $N$ times the Euclidean metric. Integration by parts on class functions therefore gives radial generator $(2N h^2)^{-1}\operatorname{div}_H(h^2\nabla_H)$. The Vandermonde determinant writes $h$, up to a constant, as the alternating sum of exponentials with frequencies the permutations of $\rho_j=j-(N+1)/2$. Thus $\Delta_Hh=-|\rho|^2h$. Multiplication by $h$ converts the radial heat equation to the Euclidean one with additive constant $|\rho|^2/(2N)$. The product of $h$ with a bounded smooth radial heat solution vanishes on each wall. Uniqueness for the Dirichlet heat equation gives the radial transition density $e^{s|\rho|^2/(2N)}h(y)p_s^A(x,y)/h(x)$. In the bridge ratio the factors cancel. This proves (1).

The affine wall is essential. For $s>0$ put $g_s(u)=(N/(2\pi s))^{(N-1)/2}\exp[-N|u|^2/(2s)]$. The same kernel is

$$
 p_s^A(x,y)=
 \sum_{\substack{k\in\mathbb Z^N\\ \sum k_j=0}}
 \sum_{\sigma\in S_N}\operatorname{sgn}(\sigma)\,
 g_s(x-\sigma y-2\pi k). \tag{2}
$$

The affine images of the closed alcove cover $H$ and have disjoint interiors by the ordering and lift rule above. The Gaussian series converges with its derivatives locally for $s>0$. Reflection in a wall pairs terms of opposite sign, including the reflection that exchanges the extreme angles and shifts them by $2\pi$ in opposite directions. Only the identity image supplies the interior initial delta. Dirichlet uniqueness proves (2). Thus (1) includes every winding image of $SU(N)$.

To take the endpoint limit, write $q_s(x,z)$ for the group transition density averaged over the conjugacy class of $D_z$,
$$
 q_s(x,z)=\int_{SU(N)}K_s(D_x^{-1}UD_zU^*)\,dU .
$$
It is continuous and strictly positive on the closed alcove for $s>0$. Relative to $dz$ the radial transition density is $c_N h(z)^2q_s(x,z)$, by the Haar Jacobian above. Equation (1) thus also reads $c_N h(z)^2q_t(x,z)q_{T-t}(z,y)/q_T(x,y)$. This expression converges uniformly in $z$ as $x\to a$, $y\to b$ at fixed $N$. Since both endpoint matrices are central, the limit is precisely Haar measure in radial coordinates times $K_t(D_z)K_{T-t}(-D_z^{-1})/K_T(-I)$. In particular one must take a limit of the *ratio* in (1) at the vertices. The individual Dirichlet kernels vanish there.

## The two filling requirements exclude each other

**PROVED.** Let $Z\in\overline A$ have the central bridge law above. For every $C^1$ function $F$ on a neighbourhood of $\overline A$,
$$
 \operatorname{Var} F(Z)\ \le\ \frac{v}{N}\,\mathbb E|\nabla_H F(Z)|^2. \tag{3}
$$
The coefficient refers to Euclidean angle coordinates. In the group metric the lower bound for the Poincaré constant on class functions is $1/v$.

For interior $x,z$, $p_s^A(x,z)/g_s(z-x)$ is the probability that a Euclidean Brownian bridge from $x$ to $z$ stays in $A$. At dyadic times the path is the linear interpolation of its endpoints plus a centered Gaussian vector whose covariance is independent of the endpoints. The indicator that all sampled positions lie in $\overline A$ is the indicator of a convex set in the endpoints and that vector. Its product with the Gaussian density is log-concave. Integrating out the vector preserves midpoint log-concavity by Lemma PL in `upper-chain-by-hand.md`, §2. The dyadic probabilities decrease to the probability of staying in $\overline A$, by path continuity. For interior endpoints, a bridge that touches a wall before the final time crosses its supporting plane immediately with probability one. Up to each time strictly before the endpoint its law is absolutely continuous with respect to Brownian motion, whose normal coordinate started at zero crosses zero immediately. Thus the limit is the Dirichlet survival probability. It is positive for interior endpoints. The midpoint inequality passes to the limit.

By (1), $f_{x,y}$ is a Gaussian times a product of two such log-concave factors. Completing the square gives the Gaussian exponent $-N|z-((1-t/T)x+(t/T)y)|^2/(2v)$. Lemma P of the same §2 now gives (3) for regular endpoints with $c=N/v$. The endpoint limit after (2) gives (3) at the vertices for bounded continuous $F$ and gradient as above. Both functions are bounded on the closed alcove. This uses the written Prékopa–Leindler and Bobkov–Ledoux arguments in the repository.

Choose two cuts on the circle, one in each proposed empty gap. Let $J$ be the oriented arc between them and $K=\#\{j:e^{iZ_j}\in J\}$. For row 1746 take $J$ to be the upper semicircle. Choose $\delta>0$ so the two angular $\delta$-neighbourhoods of the cuts are disjoint. Denote their union by $G$, the count in it by $n_G$, and $\Pr(n_G>0)$ by $p$. For the upper semicircle the bridge is invariant under inversion, so $\mathbb E K=N/2$. The cuts themselves have zero mass by the Haar density.

Let $g$ equal $1_J$ off $G$ and interpolate linearly across each transition of width $2\delta$. Put $S=\sum_j g(e^{iZ_j})$. Then $|K-S|\le n_G/2$. Each angular derivative of $S$ is zero off $G$ and has magnitude $1/(2\delta)$ in $G$. Orthogonal projection onto $H$ can only decrease its norm. For this piecewise linear function, smooth the angular function on the circle and pass to the limit in (3). The derivatives are uniformly bounded and the finitely many corner angles have zero mass. Consequently
$$
 \operatorname{Var}S\le \frac{v}{4\delta^2}\,\mathbb E\frac{n_G}{N},
 \qquad
 \sqrt{\operatorname{Var}K}
 \le \left(\frac{\sqrt v}{2\delta}+\frac N2\right)\sqrt p . \tag{4}
$$
The last step uses the triangle inequality for centered variables in $L^2$, $n_G\le N1_{\{n_G>0\}}$, and $\operatorname{Var}(K-S)\le\mathbb E(K-S)^2$.

For fixed $T,t,\delta$ an estimate $p\le e^{-\kappa N}$ with $\kappa>0$ gives $\operatorname{Var}K\le (N+\sqrt v/\delta)^2e^{-\kappa N}/4$. It excludes every rank-independent positive variance floor. Even weak convergence of the empirical measure to a deterministic two-arc law makes $\operatorname{Var}S\to0$ if the closed collars lie inside the open gaps. Indeed the limiting mass on $G$ is zero, so the bounded expectations of $n_G/N$ tend to zero. These fixed interior collars suffice for (MC). The rate asserted for an entire open gap, up to its spectral edges, would imply the same bound for the collars. A bound for just one of two transitions would leave the energy cost of the other transition in (MC) to estimate.

## Fixed total time

**PROVED.** The Haar-preserving involution $R\mapsto -R^{-1}$ exchanges the two heat kernels. It takes the time-$t$ law exactly to the time-$(T-t)$ law. The map on the circle, $\theta\mapsto\pi-\theta$ modulo $2\pi$, preserves the number of connected components of a support. Thus at fixed $T$ the set of two-arc times must be symmetric about $T/2$, whenever the limits exist. No proper initial interval $(0,\tau_2(T))$ with $0<\tau_2(T)<T$ has this property. This argument concerns variation of $t$ at fixed $T$. Along an equal-bond ring $T=4t$ the parameters vary together. Bound (4) applies along that ray as well.

## An explicit weak-coupling test on the four-bond ray

Take $t=T/4$ with $0<T\le\pi^2/2^{16}$. We enclose $m$ eigenvalues near each of $-\pi/4$ and $\pi/4$, then count the support components inside those enclosures. All constants refer to heat time.

### Comparison with two Hermitian matrices

Write $d(z)=\prod_{i<j}(z_j-z_i)$ on the ordered trace-zero chamber $B=\{z_1<\cdots<z_N\}\subset H$. There is a constant $c_{N,s}>0$ such that, on $A$,
$$
 K_s(D_z)=c_{N,s}\,e^{-N|z|^2/(2s)}\,\frac{d(z)}{h(z)}\,w_s(z),
 \qquad 0\le w_s(z)\le1. \tag{5}
$$
The factor $w_s$ is the survival factor for the affine wall.

Use Brownian motion on traceless Hermitian matrices with generator $\Delta_{\rm HS}/(2N)$ and squared tangent length $\operatorname{Tr}((dX)^2)$. The eigenvalue Jacobian is $d(z)^2$, by the same off-diagonal change of variables as for $h$. The polynomial $d$ is harmonic. Its Laplacian is alternating of smaller degree, and every alternating polynomial is divisible by all $z_j-z_i$. Translation invariance in the common scalar direction gives the same Laplacian on $H$. The radial transition density in $B$ is therefore $d(z)p_s^B(x,z)/d(x)$, by the heat-equation argument for (1). On this unbounded chamber one can first stop at radius $R$. The polynomial growth of $d$ times the Gaussian exit tail makes the added boundary term tend to zero as $R\to\infty$.

For regular $x,z$, $p_s^A(x,z)/p_s^B(x,z)$ is the probability that this chamber bridge stays below spectral diameter $2\pi$. The $d$ factors cancel from its conditional path law, by the same bridge ratio. It is also the eigenvalue path of a Hermitian matrix bridge from $\operatorname{diag}x$ to a conjugate of $\operatorname{diag}z$, mixed over the endpoint eigenbasis. Given that basis the matrix path is the straight interpolation plus a centered traceless Gaussian matrix bridge. The Gaussian covariance does not depend on the basis.

Let $x\to0$. The group radial density tends to a constant times $h(z)^2K_s(D_z)$. The flat matrix radial density tends to a constant times $d(z)^2e^{-N|z|^2/(2s)}$ by its Gaussian density. Also $d(x)/h(x)\to1$. The ratio of the two radial formulas thus gives (5), with $w_s(z)$ the limit of the survival probabilities above. This proves both existence of the factor and its upper bound. Any lower bound uniform for $x$ near zero passes to $w_s$.

For the four-bond ray set $d_0=\pi/2$, $m=N/2$ and split the ordered angles into two lists,
$$
 z_i=-\pi/4+x_i,\qquad z_{m+j}=\pi/4+y_j\quad(1\le i,j\le m).
$$
The ordered lift for $-D_z$ is $z'=(z_{m+1}-\pi,\ldots,z_N-\pi,z_1+\pi,\ldots,z_m+\pi)$. It has $h(z')=h(z)$ by the chord lengths in the Haar factor. Inversion invariance lets us use $K_{T-t}(-D_z)$ in the original law. Insert (5) twice. The within-list differences give $d(x)^2d(y)^2$, where $d$ on a shorter list means its Vandermonde. Each cross pair gives $(d_0+y_j-x_i)(2\pi-d_0-y_j+x_i)$. The exponent after completing the square is $-N(\sum x_i^2+\sum y_j^2)/(2v)$ plus a constant.

In particular, take the real Euclidean space of two $m\times m$ Hermitian matrices $X,Y$ with $\operatorname{Tr}(X+Y)=0$, with the sum of the two Hilbert–Schmidt metrics. Put $D=I_m\otimes Y-X\otimes I_m$. Define a reference probability $Q$ there by the density proportional to
$$
 e^{-\frac{N}{2v}\operatorname{Tr}(X^2+Y^2)}
 \det(d_0 I+D)\det((2\pi-d_0)I-D),\qquad
        -d_0 I<D<(2\pi-d_0)I . \tag{6}
$$
The domain is convex. It states exactly that the two angle lists are in the correct order and have combined width below $2\pi$. The two matrix Jacobians supply the within-list Vandermondes. With $x,y$ the ordered spectra of $X,Y$, the **exact** bridge angle law is their shifted law under $Q$ reweighted by
$$
 W/\mathbb E_Q W,\qquad W=w_t(z)w_{T-t}(z'). \tag{7}
$$

### An exponential enclosure at fixed positive time

**PROVED.** For this whole range of $T$, with probability at least $1-8e^{-5N}$ the two closed bands
$$
 [-5\pi/16,-3\pi/16],\qquad [3\pi/16,5\pi/16] \tag{8}
$$
each hold exactly $m$ angles. In particular $\operatorname{Var}K\le2N^2 e^{-5N}$ for the upper-half filling. The probability of an eigenvalue within $\pi/8$ of either $1$ or $-1$ in angular distance is at most $8e^{-5N}\le e^{-3N}$ for every even $N\ge2$.

Write $V$ for minus the log density in (6) up to a constant. The second derivative of $-\log\det M$ along an affine positive matrix line is $\operatorname{Tr}((M^{-1/2}M'M^{-1/2})^2)\ge0$. Hence $\nabla^2 V\ge (N/v)I$. Both the mode and mean have the form $(uI,-uI)$, by separate unitary conjugations and trace zero. The mode exists in the interior since $V$ tends to infinity at the boundary and at infinity. At zero the gradient is $m(1/d_0-1/(2\pi-d_0))(I,-I)$. Strong convexity between zero and the mode bounds the mode coefficient by $2v/(3\pi)$ in absolute value.

Let $P=(X,Y)$, with mode $P_*$. Integration by parts gives $\mathbb E_Q[(P-P_*)\cdot\nabla V(P)]=2m^2-1$, the dimension of the trace-zero pair space. The density is Gaussian times a polynomial that vanishes on the finite boundary. Extending it by zero gives the integration formula on coordinate lines, then Gaussian decay removes the outer boundary. Strong convexity gives $\mathbb E_Q|P-P_*|^2\le(2m^2-1)v/N$. For the mean scalar coefficient $\bar u$ this yields
$$
 |\bar u|\le 2v/(3\pi)+\sqrt{v/2}<\pi/128 . \tag{9}
$$
Indeed the squared norm of a scalar pair $(uI,-uI)$ is $Nu^2$.

For a real linear functional of dual norm at most one, the log moment generating function under $Q$ has second derivative at most $v/N$. It is the variance under a linear tilt, which preserves the curvature bound. Apply Lemma P of `upper-chain-by-hand.md` also to the tilt, using truncation for the linear function. Gaussian tails justify differentiation. Integration twice and the exponential Markov inequality give a two-sided tail $2e^{-Nh^2/(2v)}$ at distance $h$ from the mean.

Choose a $1/4$-net of the complex unit sphere in dimension $k$ with at most $9^{2k}$ members. Disjoint balls of radius $1/8$ about a maximal separated set fit in the ball of radius $9/8$. For Hermitian $M$, moving a unit vector to the net changes its quadratic form by at most $\|M\|/2$. Each $u^*Xu$ or $u^*Yu$ has dual norm at most one. Use (9) and the net with $k=m$. For $E=\{\max(\|X\|,\|Y\|)\le\pi/16\}$ this gives
$$
 Q(E^c)\le 4\,9^N e^{-N\pi^2/(8192v)}\le 4e^{-5N}. \tag{10}
$$
Indeed an operator norm above $\pi/16$ gives a centered norm above $\pi/32$ and thus a net vector whose centered quadratic form has magnitude above $\pi/64$. We used $v\le T\le\pi^2/2^{16}$ and $\log 9<3$.

On $E$ the spectral diameters of $z$ and $z'$ are at most $5\pi/8$ and $13\pi/8$. Use a full $N\times N$ centered Hermitian matrix bridge $B_r$ of length $s$, then remove its scalar trace part. Removing that part leaves the diameter unchanged. For each unit $u$, $u^* B_r u$ is a scalar Brownian bridge of diffusivity $1/N$. Reflection after first hitting $h>0$ gives its upper crossing probability as the ratio of the free endpoint densities at $2h$ and at $0$, namely $e^{-2Nh^2/s}$. Apply this to both signs and the $1/4$-net, now with $k=N$. For $s\le T$,
$$
 \Pr\{\sup_{r\le s}\|B_r\|\ge\pi/8\}
 \le 2\,9^{2N}e^{-N\pi^2/(128s)}\le 2e^{-6N}. \tag{11}
$$
Spectral diameter is convex by the extremal Rayleigh quotients. For the interpolated endpoints in (5), starting sufficiently near zero, its deterministic part has diameter at most $13\pi/8$. Outside the event in (11) the noise adds at most $\pi/4$. The sum stays below $2\pi$. Thus $W\ge1-4e^{-6N}$ on $E$. Equations (7) and (10) give $\mathbb E_Q W\ge(1-4e^{-5N})(1-4e^{-6N})>1/2$. They give the asserted $8e^{-5N}$ bound as well. On $E$ each list lies in its own band (8). Off $E$ one still has $|K-m|\le m$. This proves the variance bound using inversion symmetry.

### The limiting measure has exactly two arcs

**PROVED.** Fix any $0<T\le\pi^2/2^{16}$ and $t=T/4$. As $N\to\infty$ through even integers, the empirical angle measure converges in probability to a deterministic measure with a density. Its support has exactly two nondegenerate closed arcs, one inside each band (8), of mass $1/2$ each.

By (7), (10) and (11), $0\le W\le1$ and $\mathbb E_Q W\to1$. Reweighting changes probabilities by $o(1)$ uniformly in the event. To remove the common trace constraint from (6), add $CI_m$ to both matrices, where $C$ is an independent real Gaussian of variance $v/N^2$ and mean zero. The resulting law is (6) on the full two-matrix space. The quadratic exponent splits orthogonally, and the two determinants depend only on differences. The scalar tends to zero in probability. By (10), in this extended law all eigenvalues of both matrices lie in $B_1=[-\pi/8,\pi/8]$ with probability tending to one. We can therefore condition the extended law on this box. At the end we undo the common scalar. The limiting lists are supported in the smaller $B_0=[-\pi/16,\pi/16]$ by (10).

On $B_1^2$ put $C_0(y-x)=(d_0+y-x)(2\pi-d_0-y+x)$. Both factors are positive there. For probability measures $\mu,\nu$ on $B_1$, put $I(\mu)=-\iint\log|x-x'|\,d\mu(x)d\mu(x')$. The two empirical lists, each normalized by $m$, minimize in the limit the energy
$$
 \mathcal E(\mu,\nu)=v^{-1}\left(\int x^2\,d\mu+\int y^2\,d\nu\right)
       +I(\mu)+I(\nu)-\iint\log C_0(y-x)\,d\mu(x)d\nu(y). \tag{12}
$$
The density of the unordered lists in the box is (6) times their two squared Vandermondes, expressed in eigenvalues. Constants independent of the lists cancel. The Gaussian coefficient is $N/(2v)=m/v$. Divide the negative log of this weight by $m^2$. Truncating each self kernel $-\log|u|$ from above at $M$ bounds the result below by the corresponding continuous empirical energy minus $2M/m$ for the two diagonals. The box is compact. Along any sequence of lists with a weak limit, first pass to that limit and then increase $M$ to obtain a lower bound by (12). The volume of the box contributes $o(m^2)$ to its logarithm.

For the other bound on the normalizing integral, use independent samples of $m$ points from each of two bounded densities. Jensen's inequality applied to the weight divided by the sampling density gives a lower bound on its log divided by $m^2$ of $-\mathcal E+o(1)$. Each off-diagonal self sum has $m(m-1)$ ordered terms. The sampling entropies have order $m$. To approximate the infimum by bounded densities, contract any finite-energy pair into the interior and convolve each measure with the uniform law on $[-\eta,\eta]$. Contraction by a factor $c$ changes each self energy by $-\log c$. For the convolution, the averaged $-\log|u+\eta D|$, with $D$ the difference of two independent uniform $[-1,1]$ variables, is bounded above by $-\log|u|$ plus a constant independent of $\eta$. For $|u|>4\eta$ use $|u+\eta D|\ge |u|/2$. For $0<|u|\le4\eta$ scale by $\eta$ and integrate the positive part of $-\log|s|$ on $[-1,1]$ against a density bounded by one. All distances are also bounded from above. Dominated convergence for finite log energy gives convergence of the self terms, and the cross term is continuous. This proves the normalizing bound at the infimum.

A minimizer exists by compactness and lower semicontinuity and has finite energy by comparison with uniform densities. To see uniqueness, represent each list law by its increasing quantile on $(0,1)$. Between two candidate pairs interpolate their two quantile functions linearly. Ordered differences within a list are positive for almost every ordered pair of quantiles, since the laws have no atoms. The self energy is convex along the interpolation by convexity of $-\log r$ for $r>0$. The cross energy is convex since $-\log C_0$ is convex throughout the range of differences. The quadratic term is strictly convex if either quantile changes on a set of positive measure. Thus (12) has one minimizing pair. Every closed set of measure pairs away from it has a strictly higher infimum. The preceding upper bound for its weight and lower bound for the normalizer give convergence in probability to that pair. Conditioning on the box, undoing the scalar and reweighting by (7) preserve the limit.

To count the components, fix the minimizing $\nu$. The field for $\mu$ is $U(x)=x^2/v-\int\log C_0(y-x)\,d\nu(y)$. It is analytic near $B_1$ and $U''\ge2/v$ on $B_1$. Define the total potential $\Phi(x)=U(x)-2\int\log|x-u|\,d\mu(u)$ and $\ell=\int\Phi\,d\mu$. Varying $\mu$ toward its normalized restriction to any positive-mass set shows that every such restriction has average potential at least $\ell$. Since $\ell$ is the overall average, $\Phi=\ell$ almost everywhere for $\mu$. Lower semicontinuity then gives $\Phi\le\ell$ on the support. In a bounded gap between support points, variation toward uniform densities on subintervals gives $\Phi\ge\ell$, by continuity there. The limits from within that gap equal the endpoint values. For the measure on the adjacent side this follows by monotone convergence of the log kernel up to an additive constant, and the opposite side stays a positive distance away. In the gap $\Phi''=U''+2\int (x-u)^{-2}d\mu(u)>0$. Strict convexity between the endpoint values contradicts $\Phi\ge\ell$. Hence the support of $\mu$ is an interval. The same proof for $\nu$ uses $y^2/v-\int\log C_0(y-x)d\mu(x)$, also strictly convex. Finite self energy gives positive length for both intervals.

For absolute continuity, the first variation under $x\mapsto x+\epsilon\psi(x)$ gives
$$
 \int U'(x)\psi(x)\,d\mu(x)=
 \iint\frac{\psi(x)-\psi(u)}{x-u}\,d\mu(x)d\mu(u).
$$
The divided difference is bounded for $C^1$ tests. Use real and imaginary parts of $\psi(x)=1/(z-x)$ with a smooth cutoff equal to one near $B_0$, supported in the interior of $B_1$. For nonreal $z$ near $B_0$ the Cauchy transform $G(z)=\int(z-x)^{-1}d\mu(x)$ obeys
$$
 G(z)^2-U'(z)G(z)+\int\frac{U'(z)-U'(x)}{z-x}\,d\mu(x)=0 .
$$
The coefficients are bounded near $B_0$, since $U'$ is analytic there. Hence $G$ is uniformly bounded there. The Poisson densities $-\operatorname{Im}G(\cdot+i\eta)/\pi$ converge weakly to $\mu$ as $\eta\downarrow0$, so $\mu$ has a bounded density.

In fact the density is positive in the interior of its interval. The quadratic discriminant is real analytic on the interval. A positive discriminant on an open subinterval would give a real boundary value for $G$ there and zero mass. An identically zero discriminant has the same consequence. Thus an interior zero must have even order $2k$. The upper-half-plane branch of its square root then extends analytically across that zero. If $k=1$, the imaginary part of the boundary value changes sign, contrary to $\operatorname{Im}G\le0$ in the upper half-plane. If $k\ge2$, the density near the zero $x_0$ is $O(|x-x_0|^k)$ by the quadratic formula and the Poisson limit. Dominated convergence gives $G'(x_0+i0)=-\int(x_0-u)^{-2}d\mu(u)<0$. The same quadratic formula gives $G'(x_0+i0)=U''(x_0)/2>0$. This excludes every interior zero. The argument also applies to $\nu$. Translating the two intervals by $-\pi/4$ and $\pi/4$ gives the two arcs, each of mass $1/2$.

## The Wilson window at block side two

**PROVED for the heat-kernel twin.** In the quadratic match of row 1746, $t=\lambda/2$. For the hard kernel take four heat bonds of time $t$. For a soft kernel of strength $a>0$ add four bonds of time $1/a$. Equation (3) gives the following bounds for one fine plaquette at every even rank.

| Match | Total heat time $T$ | $v=t(T-t)/T$ | Lower bound $1/v$ for the class-function Poincaré constant, $1\le\lambda\le2$ |
|---|---|---|---|
| Hard | $2\lambda$ | $3\lambda/8$ | $8/(3\lambda)\ge4/3$ |
| Soft, $0<a<\infty$ | $2\lambda+4/a$ | $\displaystyle\frac{\lambda}{2}\frac{3\lambda/2+4/a}{2\lambda+4/a}$ | $1/v>2/\lambda\ge1$ |

At $a=0$ the extra Haar bond leaves the fine heat bond with law $K_t(R)\,dR$. Letting $T\to\infty$ at fixed $N,t$ in (3) gives the bound $1/t=2/\lambda$. Indeed $\min K_1>0$ gives a Haar component in every unit heat step, hence geometric convergence to Haar in total variation. One more step with bounded $K_1$ gives uniform convergence of the densities.

Thus neither match admits the pair of filling estimates in §7.3(b) anywhere in the window. The explicit two-arc example corresponds to $0<\lambda\le\pi^2/2^{17}$ in the hard match. Its small upper limit is a sufficient bound used in (10)–(11). The pure support geometry within the window is open here. In particular a change in the number of arcs, wherever it occurs, cannot supply the proposed variance floor and rare crossings together.

**Wilson weights.** The identification of times matches the quadratic term of the action. The hard two-dimensional Wilson ring itself uses $q_b(U)\propto e^{bN\operatorname{Re}\operatorname{Tr}U}$ with $b=2/\lambda$. For a fine bond its exact density is
$$
 \frac{q_b(R)\,(q_b^{*3}*\eta)(-R^{-1})}{(q_b^{*4}*\eta)(-I)},
 \qquad
 \eta=\delta_I\ \text{(hard)},\qquad \eta=q_a^{*4}\ \text{(soft)}. \tag{13}
$$
Here each $q$ is Haar-normalized and $*$ denotes group convolution. Integrate the other bonds under the central product constraint to obtain (13). The four soft bonds are the additional ring factors of row 1746, §4.6. The classical Wilson wells from §4.5 concern that action. A Wilson threshold or filling law in $[1,2]$ requires an estimate for (13). The line value and the sampled value in §4.6 have no role in the heat-kernel proof.

**First four-dimensional step.** At fixed coarse background $V$ and fine plaquette $p$, determine the spectral marginal of $U_p$ under $\mu_V$ on the full fine torus. In the soft case its matrix law is
$$
 \nu_{V,p}(dR)=\frac{1}{Z_V}\int\delta_{U_p}(dR)
 \exp\!\left[\frac{2N}{\lambda}\sum_q\operatorname{Re}\operatorname{Tr}U_q+
       aN\sum_c\operatorname{Re}\operatorname{Tr}(V_c^*W_c(U))\right]\prod_e dU_e .
$$
Here $W_c$ is the product along the straight coarse link. For the hard kernel disintegrate the Haar product at $W_c(U)=V_c$ and weight that fibre by the Wilson action. Both operations integrate the exterior fine links. Those links enter other plaquettes and carry the coarse-line constraints. One needs the large-$N$ marginal at the specified frustrated background and control of individual eigenvalues to test a filling bottleneck there. Row 1746, §3.1, defines this $\mu_V$. Its §4.6 replacement of $t$ by $\lambda/4$ in four dimensions is labelled GUESSED.

## Ladder update

**LV5c — PROVED refutation, author only.** For the exact $SU(2m)$ heat-kernel bridge, exponentially rare eigenvalues in fixed gap collars and a positive lower bound on the filling variance are incompatible by (4). On the four-bond ray, (8) and (12) exhibit two occupied arcs, exponentially small probability of occupancy in the specified collars at time $t$, and filling variance tending to zero. Time reversal excludes the proposed nontrivial one-sided threshold at fixed $T$. Classifying the support for other times is a separate open question. The first four-dimensional input is $\nu_{V,p}$ above. The fluctuation gap of the full conditioned field and the rarity of bad coarse backgrounds remain open.

All estimates are hand arguments. Independent review is pending.
