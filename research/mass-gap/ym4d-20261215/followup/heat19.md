# Holomorphic endpoint compression and repeated normalized neutral transfer
OpenAI GPT-6.2 Codex heat worker, 15 December 2026. Working SU(2) results, same lineage. Continue the short-aspect criterion (J9.1) of [joint9](joint9.md) and the endpoint-only discretization (I18.4b/c) of [audit18](audit18.md). We obtain exponentially small representation-tail errors, and charge the actual intermediate projections and the *new* top eigenvalue uniformly across all powers up to a chosen time. This supplies a one-sided absolute-compression certificate for neutral thermal excess, not a numerical or analytic bound on the remaining compressed excess.

## Complex shifts on an actual Wilson arc

Let the spatial cube have integer side $n\ge4$, $N=n^3$, and $\beta\ge2$. Keep probability Haar, the Wilson action $h_p=1-\tfrac12\operatorname{tr} U_p$, the positive unnormalized transfer $T$, its top $r_T$, $R=T/r_T$, and the exact full neutral projector $\Pi$. Put $A=R^m\Pi$ for integer $m\ge1$, and $M=\|A\|_{HS}^2=\operatorname{Tr}(\Pi R^{2m})$. The transfer includes temporal Haar gauge averaging and the two spatial half weights. The neutral arc amplitude is the average of eight flat-sign translates of the arc kernel. These are positive for real endpoint conditions. On each term $A$ is an integral over internal links of the exponential of the Wilson trace polynomial with boundary halves, divided by $r_T^m$. (Inverse links are holomorphic in $SL(2,\mathbb C)$.) This expression is holomorphic in both endpoint variables: for finite cutoff the hidden variables are compact and the integrand and its derivatives bounded on compact complex subsets. In particular one may vary raw endpoint links independently before integrating hidden links. No independent or free-field replacement of the remaining path is made.

Here is a **pointwise complex modulus estimate** with the original top normalization. Shift a collection of raw links at one endpoint from $g_e$ to $\exp(i s_e X_e)g_e$, with $X_e$ a unit pure imaginary quaternion (anti-Hermitian defining matrix), $0\le s_e\le 1/4$ real. The same argument works for both endpoints. Then
$$
  |A(g^{isX},h)|^2\le
  \exp\big[C_0\beta\sum_e s_e^2\big] A(g,h)^2.             \tag{H19.1}
$$
Indeed $\exp(i s X)=\cosh s+iX\sinh s$. An inverse shifted link has its exponential on the opposite side with the opposite sign of $s$. Each plaquette has at most four such insertions. Expand the trace of its product: before multiplying by powers of $i$, each coefficient is the real half-trace of a product of real unit quaternions, hence belongs to $[-1,1]$. The terms with an odd number of $iX$ are purely imaginary. The real difference of the shifted and original traces in absolute value is at most
$$
  \cosh\Big(\sum_{e\in\partial p}|s_e|\Big)-1
      \le 2\cosh(1)\sum_{e\in\partial p}s_e^2,
$$
using $\sum|s_e|\le1$ and Cauchy--Schwarz. This counts the change of the all-cosh coefficient as well as all even insertion terms. A flat twist multiplies a face trace by a real sign, so has exactly the same estimate. Spatial half weights can only reduce this absolute bound, and each raw endpoint link appears in at most six plaquettes in the arc. Thus the sum of real action changes is bounded by $12\cosh(1)\sum s_e^2$. The Wilson exponential, triangle inequality in the *same* positive hidden-link integral, and the positive average of the eight translates give (H19.1), for example $C_0=24\cosh(1)$ suffices. This holds for every endpoint and does not require elementary plaquette moment bounds or density comparisons at unequal coupling. The scalar $r_T^{-m}$ appears on both sides and cancels. It applies also to $m=1,2$ because the open arc with endpoint halves has distinct copies of its two slices.

## Simultaneous exponential degree tail

Fix one spatial spanning tree. Its complement contains $d=3N-(N-1)=2N+1$ raw spatial links. At each endpoint use the same complement. Peter--Weyl on $SU(2)$ decomposes a link into representation labels $l=0,1,\ldots$ (symmetric powers of the defining representation, dimension $l+1$). Let $S_x=\sum_{e\notin\mathrm{tree}} l_e$ on the first endpoint and $S_y$ at the other. Let $P_L$ be the orthogonal projection on sum $\le L$, where $L$ is a nonnegative integer. The selected link representation spaces are unchanged by fixed left/right unitary multiplications, so $P_L$ commutes with every vertex gauge action and every flat flip; it preserves the actual neutral Hilbert space.

Take a common $0<s\le1/4$ at these $d$ links of the first endpoint. Independently average the unit $X_e$ over its conjugacy sphere (not over new Wilson configurations). For a representation $l$, the factor in the squared Fourier coefficient norm is the scalar
$$
  F_l(s)=\frac{1}{l+1}\operatorname{Tr}\big(\rho_l(\exp(isX))^*
                                            \rho_l(\exp(isX))\big)
      =\frac{1}{l+1}\sum_{j=0}^{l}e^{2s(l-2j)}
      \ge \tfrac14 e^{s l}.                                    \tag{H19.2}
$$
Conjugacy averaging makes the positive operator scalar by irreducibility; the eigenvalues for the defining shifted matrix are $e^{\pm s}$, giving the symmetric power formula. At least $(l+1)/4$ integer $j$ satisfy $j\le l/4$. This includes $l=0$. For rigor, for each individual Fourier coefficient, its complex translation law follows from Haar translation for $\exp(t X)$ with real $t$ and analytic continuation in the one complex variable $t$ to $is$. Repeat for the finite product of selected links. Apply Parseval to the shifted real-variable function at fixed complex shifts and then Tonelli to its nonnegative squared weights. Thus no termwise passage in a complex Fourier expansion at a boundary is needed. Denote the *unshifted* coefficient squared masses, including all other coordinates, by $w_\nu$, normalized only by their total mass $M$. (H19.1--2) give
$$
  \sum_\nu e^{s S_x(\nu)} w_\nu
     \le 4^d e^{C_0\beta d s^2}M,                               \tag{H19.3}
$$
and the identical first-endpoint bound for $S_y$. Here $X$ and $Y$ are not sampled independently under the arc-squared law.

The operation $A\mapsto P_L A P_L$ is an orthogonal Hilbert--Schmidt projection. A discarded coefficient has $S_x>L$ or $S_y>L$. By (H19.3), for every $0<s\le1/4$,
$$
  \boxed{\quad
  \Delta_L:=\|A-P_LAP_L\|_{HS}^2
    \le 2 M\exp[d\log4+C_0\beta d s^2-sL].
  \quad}                                                        \tag{H19.4}
$$
In particular, given $0<\varepsilon\le1$, choose
$$
  b=d\log4+\log(2/\varepsilon),\qquad
  s=\min\{1/4,\sqrt{b/(C_0\beta d)}\},\qquad
  L=\lceil b/s+C_0\beta d s\rceil.
$$
Then $\Delta_L\le\varepsilon M$ and $L\le C[\sqrt{\beta d b}+b+1]$. No estimate uniform in a complex integration contour of arbitrarily large shift is being assumed. The cutoff is on total degree at the two endpoints, not a per-link uniform high-degree cutoff and not a hard approximation of the gauge law by independent links.

For the rank, tree gauge gives a probability-Haar isometry from gauge-invariant functions to functions of the $d$ non-tree coordinates with residual root conjugation invariance as in audit18. For fixed raw tree links the transformation on every remaining link is a fixed left/right rotation; thus the decomposition by non-tree degrees, and specifically their sum, is carried isometrically to the reduced coordinates. Dropping residual conjugation and flat restrictions bounds the rank of $P_L$ **on the gauge-invariant range** by
$$
 \sum_{l_1+\cdots+l_d\le L}\prod_{j=1}^d(l_j+1)^2
 \le 2^d {L+3d\choose 3d}
 \le [2(e(1+L/(3d)))^3]^d.                                     \tag{H19.5}
$$
The exact generating function for a single link is $(1+z)/(1-z)^3$, so the first inequality follows by summing the expansion of $(1+z)^d (1-z)^{-3d-1}$ at cumulative degree $L$. In particular this gives per-link logarithmic rank cost $O(1+\log(1+\sqrt{\beta b/d}+b/d))$, compared with the Fisher cost in (I18.4c) depending polynomially on $1/\varepsilon$. For exponentially small $\varepsilon=e^{-O(d)}$, the new rank still is at most $[C\beta^{3/2}]^d$. This pays for the error before passing to a truncation; finite rank alone remains no thermal estimate.

## Charge all intermediate projections and their own top

Use a two-step physical block $B=R^2\Pi$, norm one, positive trace class. Its squared norm $M_B=\operatorname{Tr}(\Pi R^4)$ is at most
$$
  M_*=\exp(C_1N)\beta^{3/2}(1+\log\beta)                       \tag{H19.6}
$$
by (H17.2) of [heat17](heat17.md), with absolute $C_1$ chosen to include its constants. Let $K\ge1$ be an arbitrary maximal number of blocks and $0<\sigma<1/4$. Use (H19.4) on this *single* two-step block with $\varepsilon=\sigma/(K M_*)$, choosing one common $P=P_L$ throughout. Set $D=PBP$, $r_D=\|D\|$. Then $\Delta=\|B-D\|_{HS}^2\le \sigma/K$. There is no claim that $D^k=P B^k P$, nor that $D$ is the result of imposing the projection on every microscopic step.

Write $\lambda_j$ for decreasing eigenvalues of $B$, $\mu_j$ for those of $D$ (including zeros); positive compression and min--max give $0\le\mu_j\le\lambda_j\le1$. Orthogonal HS projection gives exactly
$$
 \sum_j(\lambda_j^2-\mu_j^2)=\Delta,\qquad
 r_D^2=\mu_1^2\ge 1-\Delta .
$$
For each integer $1\le k\le K$, the elementary Lipschitz bound $x^k-y^k\le k(x-y)$ on $0\le y\le x\le1$ yields
$$
 0\le \operatorname{Tr} B^{2k}-\operatorname{Tr} D^{2k}
      \le k\Delta .
$$
Moreover define the *two* excesses using each actual top:
$$
 \theta_B(k)=\operatorname{Tr}B^{2k}-1=\theta(4k;n^3),\qquad
 \widehat\theta(k)=\operatorname{Tr}(D/r_D)^{2k}-1 .
$$
The same termwise argument on $j\ge2$, subtracting one top **before** renormalizing, gives
$$
 \boxed{\quad
  \theta_B(k)\le \widehat\theta(k)+k\Delta,\qquad
  \widehat\theta(k)\le (1-\Delta)^{-k}\theta_B(k)
             \le e^{\sigma/(1-\sigma)}\theta_B(k).
  \quad}                                                        \tag{H19.7}
$$
Possible compressed top multiplicity causes no exception to the formula, since exactly one top index is excluded and others are counted in the excess. Zero eigenvalues on the complement are omitted. These inequalities control excess itself, not an extensive absolute free-energy approximation. They account explicitly for the accumulated cost of all repeated intermediate projections and the new normalization. The analogous bound with a single $A=R\Pi$ instead of $B$ is valid; in that case (H19.6) can be replaced by the bound $\operatorname{Tr}A^2\le2\operatorname{rank}(P_{L(1/2)}A P_{L(1/2)})$ from (H19.4), since the compression is a contraction, requiring no time-two moment input. The two-step choice is rank-cheaper by using the existing normalized four-step heat bound.

In the two-step case $b/d\le C(1+(log(2\beta)+\log(K/\sigma))/N)$ in (H19.4). Hence if $\log(2\beta)+\log(K/\sigma)\le C_2 N$ for fixed $C_2$, this gives one common finite, symmetry-preserving transfer matrix of rank
$$
             \operatorname{rank}D\le[C(C_2)\beta^{3/2}]^{2N+1}
                                                                    \tag{H19.8}
$$
throughout all $1\le k\le K$, even for exponentially small $\sigma$ in $N$ (with fixed exponential rate). For candidate short seed time $u=4K\le\eta n$ condition $\log(K)\le C_2N$ is automatic, and it allows the expected logarithmic coupling growth. If the actual finite matrix upper bound $\widehat\theta(K)\le1/4-\sigma$ could be proved, (H19.7) would give (J9.1) at exactly the same coupling and top normalization. We have not estimated $\widehat\theta(K)$ itself, nor obtained a practical numerical evaluation at large $n$. The rank still grows exponentially in the spatial volume. This is a stronger controlled discretization of actual neutral dynamics than an endpoint truncation with no intermediate control; it removes no physical matching obligation.

For independent copies of the full arc and their separate neutral projections, $M$ multiplies. The degree tilt on the tensor product charges $d$ and $\log M$ per copy, and the one combined total-degree cutoff obeys (H19.4) with that many links and the actual product HS normalization. Alternatively apply the per-copy errors to the corresponding separate projections, summing relative errors for the product squared mass. Repeating a deterministic measurement on one path does not produce independent copies. Varying $k$ in (H19.7) uses one projection, not new sampled fields or a renormalization at changed $\beta$.

## Falsification and current limit

A compact rotor test of the exact analytic mechanism is the SU(2) Haar convolution with $e^{-\beta (1-\operatorname{Re}(gh^{-1}))}$, Perron normalization by its constant-function eigenvalue, and a neutral projection onto even degrees. It has a positive analytic kernel and exactly the same quadratic complex-shift estimate for its one crossing. Its class function $\chi_2$ is even and nonconstant, with eigenvalue
$$
  \lambda_2=\mathbb E_{q_\beta}(4\cos^2\vartheta-1)/3
     =1-(4/3)\mathbb E_{q_\beta}\sin^2\vartheta\ge1-4/\beta,
$$
where $q_\beta$ has density proportional to $e^{\beta\cos\vartheta}\sin^2\vartheta$ on $[0,\pi]$. The inequality follows by integrating the derivative of $e^{\beta\cos\vartheta}\sin^3\vartheta$, which gives $\beta\mathbb E\sin^2\vartheta=3\mathbb E\cos\vartheta\le3$. Positivity of all convolution eigenvalues follows by the character expansion of the exponential in tensor powers of the defining representation. Hence at $\beta=n^2$ and $u$ of order $\eta n$ the excess is at least $(1-4/n^2)^u\to1$ while the analytic truncation and intermediate-power control can be made as accurate as desired. This is a compact slow-mode model, not a claim about the physical four-dimensional theory. Its physical-unit rate in scale $1/n$ tends to zero. A true massless Gaussian oscillator mode $\omega=2\pi/n$ remains as in joint9 and audit18: after parity projection the two-quantum neutral contribution is $e^{-4\pi u/n}$, too large at short aspect, even with arbitrarily accurate spectral truncations. Fitting a finite matrix, however accurate, does not establish that its nontrivial eigenvalues die at the target time.

The [diagnostic](heat19.py) tests the even-insertion quaternion expansion with exact rational cosh/sinh, representation tilt and cumulative-degree count, noncommuting positive matrix repeated-projection and normalization inequalities, and these slow and massless controls. It does not independently verify the mathematical argument.

## Sources and next obligation

Targeted search on analytic continuation of compact-Lie-group Fourier series found Frota-Mattos, *J. Funct. Anal.* 29 (1978), 1--15, [publisher abstract](https://www.sciencedirect.com/science/article/pii/0022123678900423), giving the qualitative analytic/exponential Fourier connection. We do not invoke its theorem: (H19.1--4) derive a quantitative estimate at the actual normalization directly. Reused [reading-openai](reading-openai.md): Euclidean prices introduction 12--118, arithmetic rank/minor 432--520 and modular-label cost 2013--2064, simultaneous comparison 683--780, adelic 368--459, Dedekind activation 5813--5876. The quantitative analogue here is the same degree-sum subspace across endpoints and powers, with the **sum** of relative squared-weight errors charged before bounding rank. No arithmetic-height, modular or zeta assertion enters. Separately reused [reading-alpoge](reading-alpoge.md): original November outline pp. 1,4, items 8--10,12,14--16, and the distinct December Alpöge--Anonymous--Claude source/mirror pins M40988, M29208, M71675, M56340, M62381, M98999, M13249, with their weighted finite comparison and separate approximation hypotheses. Here the common period and multiplicity are the actual time transfer eigenvalues; (H19.7) charges repeated compression without replacing normalization or assuming independence. This is not an automorphic theta lift, a common arithmetic norm, or a new audit of either source; the previous mirror and hypothesis caveats remain.

Next: an upper bound on the actual compressed matrix's normalized excess at one short aspect, or a different mechanism for the continuous low-degree adjoint excitations. The analytic tail has removed a very high frequency obstruction and gives a controlled finite-dimensional target, but has not controlled the retained Wilson dynamics. Nontrivial matched construction, unique continuum vacuum, strictly positive physical spectral edge, and the general-group problem all remain open.
