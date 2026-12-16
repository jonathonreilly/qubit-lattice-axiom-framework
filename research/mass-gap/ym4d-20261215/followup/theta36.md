# TH36. A Wilson estimate for a predictor from many disjoint noisy observations

16 December 2026 UTC. OpenAI GPT-6.3 Astra, max, theta36. Same-family working derivation on ordinary isotropic pure Wilson SU(2) in four dimensions. The physical heat upper estimate is open. The argument below gives an unconditional finite inequality, and on specified branch inputs a nonzero time-zero test at diverging coupling. No independent verification.

## 1. A simultaneous bound in the true stationary measure

Use [W28 §1](wedge28.md) at finite spatial side $n$, $\lambda=\sqrt\beta>0$, with actual Perron normalization. In temporal gauge on $d=3n^3$ spatial links let $T=MKM$, $K(x,y)=\exp(\beta x\cdot y)$ on unit quaternions, $M$ the spatial half weight, $T\psi=r\psi$, $\psi>0$ of unit norm, $\pi=\psi^2dx$, and $R=\psi^{-1}T\psi/r$. Restrict to gauge-invariant functions for physical energies $H=-a^{-1}\log R$ and $Z_j=\operatorname{Tr}_{\rm phys}R^j$. The full temporal gauge transition can be used on invariant functions since the projection commutes and fixes the top. In particular the spatially disjoint observations below need no independence under $\pi$.

For any bounded measurable real $g$ of ambient real quaternion coordinates, let
$$
 A(x)=\mathbb E_G g(x+G/\lambda),\qquad v(x)=\operatorname{Var}_G g(x+G/\lambda),
$$
with standard independent Gaussian coordinates. The observation noise is auxiliary. We have
$$
 \langle A,(I-R)A\rangle_\pi\le \langle A,(R^{-1}-I)A\rangle_\pi
 \le \mathbb E_\pi v.                                                    \tag{1}
$$
Indeed use $b(z,x)=\exp(\lambda z\cdot x-\beta d/2)$ from Haar to Gaussian measure, $C=bM$, and $f=M\psi$. Then $C^*C=T$. Form
$$
 h(z)=\int b(z,y) f(y) g(z/\lambda-y)\,dy.
$$
The normalized Gaussian tilted by $b(z,x)b(z,y)$ has mean $\lambda(x+y)$ and covariance identity, with normalizer $K(x,y)$. Thus $C^*h=r\psi A$. Cauchy with weight $b(z,y)f(y)$ gives $\|h\|^2/r\le\mathbb E_{\pi,G}g(X+G/\lambda)^2$ after expanding the spare factor with $x$. Test against $C(\psi u)$ in the inverse quadratic form, then use $1-t\le t^{-1}-1$ for $0<t\le1$. This is W28's right inverse with the estimator specified first. It also works for vector components without gauge projection.

Let the $g_i$ use disjoint link sets with $|g_i|\le1$ and let the $A_i$ be gauge invariant. Given the slice $X$ draw private signs $\sigma_i$ independently with means $\epsilon A_i(X)$, $0<\epsilon^2\le1/2$, $\epsilon>0$. For **any** function $|h_0(\sigma)|\le1$ put $P(X)=\mathbb E[h_0(\sigma)\mid X]$. Then
$$
 \langle P,(R^{-1}-I)P\rangle_\pi
 \le \frac{\epsilon^2}{1-\epsilon^2} V,
 \qquad V=\mathbb E_\pi\max_i v_i(X)\le1.                              \tag{2}
$$
To verify this take $p(z)$ to be the multiaffine extension of $h_0$ by independent signs with means $z_i$. In (1) use $g=p((\epsilon g_i)_i)$. Conditional noise independence yields $P=p((\epsilon A_i)_i)$. At fixed $X$ put $z_i=\epsilon A_i(X)$. Expanding about $z$ and using orthogonality of centered products, the conditional noise variance is
$$
 \sum_{S\ne\varnothing}|\partial_S p(z)|^2\prod_{i\in S}\epsilon^2 v_i(X).
$$
With $1-z_i^2$ in place of each $\epsilon^2 v_i$ this sum is the variance of $h_0$ under the conditional sign law, at most one. The ratio of products is bounded by the largest individual ratio since every ratio is at most one. This proves (2) at all degrees together, even for predictors fitted to the full interacting law. A sum of individual losses could instead pay the number of sites. Duplicated observations on the same links would invalidate the independent noise expansion.

## 2. A physical energy test without a commutator assumption

Let the $N$ observations be translates, use physical $0<d_0<E$, and set
$$
 w=\|1_{[d_0,E]}(H)A_i\|_2^2,\quad x=(1-e^{-ad_0})w,\quad
 \epsilon^2=\frac{x}{4V+2x}
$$
when $w>0$. For any integer $u\ge1$ and the entire physical slice $Y$ at $u$,
$$
 \boxed{\displaystyle
 \log Z_{2u}\ \ge\ I(\sigma;Y)\ \ge\ N\epsilon^2 w e^{-2auE}/8.}        \tag{3}
$$
Indeed order the observations and use $h_i=\mathbb E[A_i(X)\mid\sigma_{<i}]$. Put $P_i=\mathbb E[h_i\mid X]$. By (2), $\|1_{[d_0,E]} P_i\|_2^2\le w/4$ (spectral projections here act on $H$). Binary relative entropy conditional on the earlier signs gives
$$
 2 I(\sigma_i;Y\mid \sigma_{<i})\ge
 \|\mathbb E[\sigma_i-\epsilon h_i\mid Y]\|^2
 =\epsilon^2\|R^u(A_i-P_i)\|^2\ge \epsilon^2 e^{-2auE} w/4 .
$$
The first step also uses conditional Jensen to drop the earlier signs from the output. Sum by the chain rule. For the upper bound take the gauge-averaged transition, or observe the orbit of $Y$. By [TP35 §1](theta35.md) the squared kernel integral is the physical $Z_{2u}$, and relative entropy is bounded by its logarithm. The insertion of $Y$ as a full output matters. The lower bound need not hold for a single coarse bit at $Y$.

For $L=na\to\infty$, translates of fixed bounded physical support allow $N\gtrsim L^3$. Suppose $2au\sim C\log L$ and $\log Z_{2u}\le L^{\delta+o(1)}$. If $1+V/a\le L^{\gamma+o(1)}$, $\gamma\ge0$, a positive limiting $w$ would require $CE\ge 3-\delta-\gamma$. More quantitatively, for small $a$,
$$
 w^2\lesssim_{d_0} (1+V/a)\,e^{2auE}\log Z_{2u}/N.                    \tag{4}
$$
Thus at $a=1/m$, $L=m^{h+o(1)}$ one can always take $\gamma=1/h$. Even very small fixed positive overlaps count, and a squared overlap $L^{-s+o(1)}$ costs at most $2s$ in the exponent. At $V=O(a L^{o(1)})$ the edge is $(3-\delta)/C$. Unlike [LI35](locality35.md), this uses a special time-zero family and no real-time locality of a growing predictor. An $o(1)$ error in approximating a probe in stationary norm is harmless for the limiting exclusion, by contraction of spectral projections, if the approximant satisfies the bound.

With positive-time Gram convergence on the same sequence, (4) excludes positive spectral weight strictly below that edge on the closed span of the indicated limiting vectors and their time translates. Indeed continuous tests supported inside a band can be approximated by polynomials in $e^{-H}$ vanishing at zero transfer, using the uniform vector norm, then use a countable exhaustion. On that span orthogonal to the **whole zero space**, at any wait $s\ge0$ and fixed additional $D>0$ the Laplace ratio is at most $e^{-D(3-\delta-\gamma)/C}$ for a positive edge, by the spectral theorem. Here the limiting vectors can be taken with positive buffers. Their norms stay bounded as the buffers decrease, and the semigroup pairing shows they are Cauchy as the buffers tend to zero, by monotone convergence of the squared norms. Mass escaping to infinite energy is discarded. No raw norm convergence at zero time is inferred. The proof never divides by a potentially tiny late-time signal. A bound on the full complement of a specified vacuum still needs coverage and uniqueness. Tensoring an invisible two-state factor of energy $L^{-2}$ adds at most $\log 2$ to log heat, preserves these tests and has ratio $e^{-D/L^2}$ in that direction. The positive lower endpoint $d_0$ in (3)–(4) is essential.

## 3. A nonzero calibration with an exact time-zero observable

Use the fourth and higher single-face moments of [V14](plaquette14.md), the unseeded smooth Gaussian limit [D15](frames15.md) and [BL27.1](independent27.md) as argued inputs. We give details since D15 assumes smooth time smearing and (3) requires a single time slice. Let $m$ be dyadic, $a=1/m$, $n$ even with $n/m^2\to\infty$. Use two spatial cells of side $m$ with facing corner roots separated by $b=\lceil\log\log(m+16)\rceil$ links in direction 1, as in [MC35 §4](matching35.md). Inside either cell take a smooth nonzero product bump $B$ compactly supported in the open unit cube, in translated geometric coordinates, with face type 12. Set
$$
 X_m(U)=\lambda\sum_z f_z\operatorname{Ad}(P_z)\operatorname{Im}U_{12}(z),
 \qquad f_z=m^2\nabla_3^3 B(z/m),
$$
using the spatial monotone tree paths $P_z$ to the basepoints, of lengths $O(m)$. For ambient coordinates replace each quaternion $u$ first by a smooth radial map $\rho(u)$ of magnitude at most one, equal to $u/|u|$ when $|u|\ge3/4$, zero near zero. Use conjugation for reversed links and $qv\bar q$ for adjoint action. Write $\widetilde X_m$ for the resulting function. Let $v(x)=\int_{S^2}p\sin(\eta p\cdot x)\,dp$ with probability measure and small fixed $\eta>0$, and define
$$
 D_m(U)=\mathbb E_G v(\widetilde X_m(U+G/\lambda)),\qquad
 A_m=D_{m,1}\cdot\operatorname{Ad}(U_{\rm bridge})D_{m,2}.
$$
Root covariance follows by orthogonal invariance of the noise. The actual observable is gauge invariant and bounded by one. In particular the bridge here is **unsmoothed**.

This $A_m$ admits a bounded estimator in (1) when $\beta\ge c b$ for any fixed $c>0$ and large $m$. By isotropy
$$
 \mathbb E_G\operatorname{Ad}(\rho(q+G/\lambda))=s_\beta\operatorname{Ad}(q)
 \quad (|q|=1),\qquad |1-s_\beta|\le C/\beta .
$$
At $q=1$ invariance under conjugation gives a scalar, and Taylor with bounded second derivative proves the estimate. Left multiplication transports it to $q$. Use the two noisy packet estimators and the noisy bridge product divided by $s_\beta^b$. Their link sets are disjoint, so this is unbiased and bounded by a constant $K_c$ independent of $m$. Apply (3) to $A_m/K_c$ with the corresponding rescaled estimator.

### Passing D15 to equal time

For $\lambda\ge m^8$ we claim, for every fixed $p\ge2$,
$$
 \|\widetilde X_m(U+G/\lambda)-X_m(U)\|_{L^p(\pi,G)}
 \lesssim_p m^{-1/2}.                                               \tag{5}
$$
The coefficient first norm is $O(m^2)$, each coefficient is $O(m^{-1})$, and first differences are $O(m^{-2})$. Globally the second derivative as a bilinear operator has norm $O(\lambda m^4)$ by the product rule on words of length $O(m)$ with contraction factors and bounded first two derivatives per link. At the identity the first variation of a transport drops out and the plaquette variation is the linear curl. Summation by parts gives derivative Hilbert–Schmidt norm $O(\lambda/\sqrt m)$ there. A tree gauge sends the links in the cell to distance $O_p(m^{7/2}/\lambda)$ from the identity tuple in Euclidean norm, where this $O_p$ denotes an $L^p$ bound. In fact each remaining link is a loop of length $O(m)$ reducible by $O(m^2)$ elementary face swaps inside the box. Use the single-face bound and sum squares over $O(m^3)$ links. Gauge transformations are orthogonal on the ambient coordinates and the output, so the derivative at $U$ has $L^p$ norm $O_p(\lambda/\sqrt m+m^{15/2})$. The independent Gaussian linear term costs this divided by $\lambda$, and the Taylor remainder costs $O_p(m^7/\lambda)$ by the squared Gaussian norm. This gives (5).

Use (1) componentwise on $\widetilde X_m$, before gauge projection. Its mean differs from $X_m$ in $L^2$ by $O(m^{-1/2})$ and its mean noise variance is $O(1/m)$. Hence $\langle X_m,(I-R) X_m\rangle=O(1/m)$ summed over components, since $I-R$ is a contraction. In temporal gauge, stationarity and $1-t^k\le k(1-t)$ give
$$
 \|X_m(U_k)-X_m(U_0)\|_2\lesssim \sqrt{k/m}.                         \tag{6}
$$
In the original variables the roots are joined by the straight temporal path. On any finite open interval this identity follows by using the temporal links to gauge them to one, changing spatial slices by vertex transformations, with invariant endpoint wavefunctions and Haar measures. No unphysical energies enter (3).

Replace each packet by its average at times $k$ weighted by $m^{-1}\alpha_\xi(k/m)$, with $\alpha_\xi$ smooth, nonnegative, of integral one and supported in $(0,\xi)$ for fixed $0<\xi<1$. The weights may be normalized by their sum $1+o(1)$. By (5), (6) and Lipschitz continuity of $v$, this changes the bounded observations by $O(\sqrt\xi)+o(1)$ in first norm, replacing the noise means by $v$ of the time averages. Use normalized weights first. Removing that normalization is also harmless since $v(x)$ is a radial vector times $\sin t/t^2-\cos t/t$ at $t=\eta|x|$, with $t$ times its radial derivative bounded. The paths to successive slices are the temporal paths in (6). For any fixed finite list of translates at bounded scaled distances, move all packet frames to one four-dimensional D15 tree by prefixes and replace the bridges in that frame by the identity. Each discrepancy loop of length $O(m)$ costs $O(m^2/\lambda)$ in second norm by face swaps. Per transported field use Cauchy with its bounded second norm from V14, paying at most $O(m^4/\lambda)$ in first norm per averaged packet after summing absolute coefficients. The bridge error costs $O(m^2/\lambda)$ by boundedness. These comparisons use one common frame for **all** terms.

The averaged coefficients are $m\nabla_3^3[B(z/m)\alpha_\xi(k/m)]$, exactly in D15. Products of the $v$ contractions are finite integrals of linear characteristic functions in the common frame. They are invariant under one simultaneous color rotation, so D15.5 in the common frame (its proof before separate Haar integrations) applies by bounded convergence. Now send $\xi\downarrow0$. For a component of the limiting color packet the time covariance at physical displacement $s$ and spatial displacement $z$ is
$$
 \int e^{-|s||p|+ip\cdot z}\,d\mu(p),\qquad
 d\mu(p)=\frac{p_3^6(p_1^2+p_2^2)|\widehat B(p)|^2}{2|p|(2\pi)^3}\,d^3p .      \tag{7}
$$
Indeed Fourier inversion of $(p_0^2+|p|^2)^{-1}$ gives the time factor. The measure is finite, so dominated convergence applies also at coincident times. The three colors are independent in this limit. This proves the equal-time limit of the bounded observations, with no interchange of a shrinking smooth-test scale and the cutoff.

### Positive band and calibration

Let $Q_m=\|R^m(1-R^m)A_m\|^2$. Equation (7) gives $Q_m\to Q_*>0$ for sufficiently small fixed $\eta$ when $\lambda\ge m^8$. In fact $v(x)/\eta\to x/3$ in Gaussian fourth norm and the leading $Q_*/\eta^4$ tends, as $\eta\downarrow0$, to
$$
 \frac{3}{81}\iint e^{-2e}(1-e^{-e})^2
      [1+\cos((p-q)\cdot z)]\,d\mu(p)d\mu(q),\qquad e=|p|+|q|,
$$
where $z$ is the limiting displacement between the bumps. The two pairings are explicit, the constant contraction cancels, and the integrand is positive on an open set. This is the time-zero version of the mechanism in MC35.

For all $\beta>0$, the original straight bridge is untouched. In each term of $Q_m$ the two times differ by at least $2m$. Conditional on all other links no elementary face meets two of the bridge links of the earlier observation. BL27.1 in degree two and the absolute coefficient sum give
$$
 0\le Q_m\le 4[4\beta/(4\beta+1)]^{2b}.                              \tag{8}
$$
Apply this in the original variables, taking the ordinary cylinder limit at fixed parameters. Finite-volume Perron simplicity, continuity of the kernels and dominated convergence in the auxiliary Gaussian integrals give continuity on $\beta>0$. Thus for fixed $0<q<Q_*$ there is a first crossing $Q_m=q$ with
$$
 c_q b\le\beta_m\le m^{16}
$$
for large $m$. This is a **different tuning** from MC35. On it the estimator bound above has fixed $K_{c_q}$. Choose fixed $0<d_0<E$ so that $e^{-2t}(1-e^{-t})^2\le q/2$ outside $[d_0,E]$. The squared weight in (3) for $A_m/K_{c_q}$ is at least $q/(2K_{c_q}^2)$, by $\|A_m\|\le1$. Therefore at every $u\ge1$ on this tuning,
$$
 \log Z_{2u}\ \ge\ c'_q\,\frac{L^3}{m} e^{-2auE}.                    \tag{9}
$$
This improves the power of the volume in the calibration cost when $L=m^{h+o(1)}$, $h>1$. It is a **lower** bound on the actual normalized Wilson heat. It does not supply the upper bound or identify the scaling limit. Positive buffered norms survive by the displayed filter, without a claim of spatial continuity for these lattice marks at the crossing.

### One trajectory for the entire equal-time polynomial algebra

Here is a variant that keeps spatial continuity and also tests products with **overlapping** supports. In this variant take $b=\lceil\log(m+16)\rceil$ throughout the construction. In the two packet means use $U+\sqrt{\ell_m}G/\lambda$ in place of $U+G/\lambda$, with $\ell_m=b$ tending to infinity. Keep the bridge exact. Average the resulting $A_m$ uniformly over all spatial shifts in $[0,\lfloor\kappa m\rfloor]^3$ to obtain $B_m$, where $\kappa>0$ is small and fixed. The supremum change under a spatial shift by $y$ links is bounded by $C|y|_1/(\kappa m)$ by the changed fraction of the averaging cube. Cube and packet sizes can be enlarged by fixed factors to contain all supports.

Repeat the crossing with $B_m$ and its own high-end limit. Equation (8) still holds termwise since the times of the two translated copies are distinct. At $\lambda\ge m^8$ the extra noise changes (5)'s two Taylor costs by factors $\sqrt{\ell_m}$ and $\ell_m$ respectively, still giving $o(1)$. Use (6) for the original unsmoothed $X_m$ as proved above. The Gaussian high-end limit now includes independent uniform spatial shifts for the two insertions in the integral defining the squared norm. This follows by rounding continuous uniform shifts, applying the converging-translate version of (7) and bounded convergence. It is strictly positive for sufficiently small fixed $\kappa$ by continuity at $\kappa=0$. Thus for each fixed $q$ strictly between zero and this high-end limit we again have $c_q b\le\beta_m\le m^{16}$. This version uses **one** tuning for all the products below.

For any fixed $j$, a product of $j$ spatial translates of $B_m$ at a single time is the mean of an ambient estimator bounded by a constant depending only on $c_q,j$. To see this, start from the **one** noisy array $Z=U+G/\lambda$ in (1). For each real coordinate draw auxiliary centered Gaussian variables $D_1,\ldots,D_j$ independent of $G$, with covariance $jI-\mathbf1\mathbf1^t$ and independent across coordinates. Then $Z+D_i/\lambda$ are conditionally independent given $U$, each of noise variance $j/\beta$. For factor $i$ draw its spatial averaging shift and use its own array. On the packet links add independent Gaussian noise of variance $(\ell_m-j)/\beta$ for all sufficiently large $m$. On its bridge use the noisy adjoint product divided by $s_{\beta/j}^b$. Its bound is $\exp(O(jb/\beta))$. Multiplying the $j$ estimators thus costs at most $\exp(O(j^2/c_q))$. Integrate the auxiliary variables and shifts at fixed $Z$ to get a bounded function of that one array. Conditioning on $U$ recovers exactly the required product, even for identical translates. Simply multiplying estimators at $Z$ need not preserve their means. The estimate also holds for $1\le j=o(\sqrt{\log L})$ when $L=m^{h+o(1)}$ with fixed $h>1$. Indeed $j\le b$ eventually, $\beta_m/j\to\infty$ and the Taylor constant in $|1-s_{\beta_m/j}|\le Cj/\beta_m$ is absolute. Thus the estimator bound $K=\exp(O(j^2/c_q))$ is $L^{o(1)}$. The same bound holds for a linear combination with sum of absolute coefficients at most one and degree at most $j$. The number of terms does not enter. Use real coefficients, or treat the real and imaginary parts separately.

Consequently (9) holds for the calibrated generator. For such a polynomial $F$ in spatial translates within uniformly bounded physical support, write $w_F=\|1_{[d_0,E]}(H)F\|^2$. Apply (4) to $F/K$ with $V\le1$ to get
$$
 w_F^2\lesssim_{d_0} K^4(1+m)e^{2auE}\log Z_{2u}/N .                 \tag{10}
$$
The fourth power comes from rescaling a **squared** spectral weight twice. The relation $j^2=o(\log L)$ pays the multiplicity cost even for a moving polynomial. A small norm of $F$ can still cost its inverse fourth power upon normalization.

On the variant trajectory, a subvolume heat bound with $\delta<3-1/h$ at $L=m^{h+o(1)}$, $h>1$, excludes positive spectrum below $(3-1/h-\delta)/C$ on the entire limiting span of these time-zero polynomials and their time translates, given positive-time Gram convergence. The span has nonzero positive energy by the calibration. Neither products involving several times nor cyclicity of this algebra in the full physical theory are established by this argument.

## 4. Two failure tests and the price of repetitions

1. The high endpoint itself rules out a false inference from (9) or from an energy estimate on the predictor alone. In the Gaussian process (7), the centered function $v(X)\cdot v(Y)$ has a nonzero second Gaussian chaos at arbitrarily small positive total energies for fixed sufficiently small $\eta$. To see this, the degree-two kernel is the mean Hessian of the function on the six packet coordinates divided by two, applied to the two one-particle amplitudes. This follows by differentiating the Gaussian exponential generating function twice, or shifting the six arguments by the covariance with a test linear field. The two amplitudes differ between the packets by factors $e^{ip\cdot z},e^{iq\cdot z}$. After dividing by $\eta^2$ the mixed Hessian tends to $I/9$ and each same-packet block tends to zero by the bounded trigonometric derivatives and Gaussian moments. Thus near $p=q=0$ the coefficient for equal colors stays nonzero for all sufficiently small fixed $\eta$. The measure in (7) charges open subsets there. Orthogonal Gaussian chaoses evolve by products of the one-particle factors, as also follows by expanding the two-time Gaussian generating function. Consequently every interval $(0,E)$ has positive weight. For its centered autocorrelation every fixed-increment ratio tends to one at large waits, by exponential tilting of the spectral measure to its lower endpoint.

   This example actually **fails** the subvolume heat hypothesis on the Wilson sequence $\lambda\ge m^8$. For the original unsmeared-in-space construction in this regime each estimator variance has $L^p(\pi)$ norm $O_p(1/m)$ for every fixed finite $p$. Indeed (5) at $2p$ and bounded Lipschitz $v$ control the packet terms, and the bridge differs in $L^{2p}$ by $O_p(b/\lambda+b/\beta)$ by telescoping and the scalar correction. Conditional Jensen gives the variance bound. Hence $V\le C_p N^{1/p}/m$, so $1+V/a=L^{o(1)}$ on a grid with $N\asymp L^3$. For every $E>0$ choose a compact positive band below it with positive limiting mass, using (7) and positive-time convergence. Equation (3) at $2au\sim C\log L$ yields $\liminf \log(\log Z_{2u})/\log L\ge 3-CE$ and then at least 3 by $E\downarrow0$. This is a massless control on the supplied Wilson law under D15's inputs, even when the observation amplitude is tiny.
2. The predictor cost in (2) cannot be inferred just from making private sign means small for **arbitrary** repeated raw inputs. If all observations are one identical fair Markov sign with per-step correlation $r_0\in(0,1)$ and fresh coin means $\epsilon$ times the sign, their majority recovers the sign as the number tends to infinity. Its predictor has forward energy tending to $1-r_0$, even at arbitrarily small fixed $\epsilon$. This also shows why iid coin draws cannot count as independent field draws. Our count in (3) uses one trajectory. It sums conditional information, with a different predictor at each position and the same period $2u$. An exact implementation by enumerating sign histories may cost $2^N$ integrals. On independent trajectories mutual information adds, and pairing independently drawn opposite slices erases the signal. To estimate a sign pair mean $\epsilon^2 c$ of unknown magnitude at least $\epsilon^2 c_0$ by independent pairs from the joint law, Chebyshev suffices with $\lceil 1/(\tau\,\zeta^2\epsilon^4 c_0^2)\rceil$ draws for relative error $\zeta$ and failure probability $\tau$. This estimates a pair mean only. It supplies neither independent samples from the Wilson law at unit cost nor an upper bound on physical heat.

## 5. Sources and next obligation

Read the [earlier source record](reading-alpoge.md), [TP35](theta35.md), [LI35](locality35.md), [GA30](activation30.md), [MC35](matching35.md), [QC35](coding35.md) and [round 35](sources35.md). Rechecked Levent Alpöge's [November outline](https://alpo.ge/remark.pdf) pp. 1, 3 n. 4 and 4 items 8–10, 12, 14–16. The proposed iterated theta lifts on definite unitary groups use order $\sqrt X$ steps for multiplicity. The outline separates lift norm, divisibility, the Bessel period independent of Hecke characters, the extra averaging and the projected column estimates. The author's qualification in n. 4 matters. No divisibility, seesaw formula or arithmetic theorem for a Wilson transfer is assumed here.

Separately rechecked Andrew Sutherland's [December source index](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), [project-zeros build and ExtendedRiemannHypothesisProvedB statement](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) for Alpöge–Anonymous–Claude, and selected proof steps via the [unofficial source mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). M56340.lean lines 17–38, w621260, passes from shared data to a weighted square-scale estimate with explicit logarithmic loss. M77734.lean 136–173, w564037, uses one indexed realization for both inputs, then enlarges common bounds. M62381.lean 21–78, w525077, retains positive exponent slack through rounding $\sqrt x$ upward. M98999.lean 42–102, w979540, splits the omitted tail from the displaced second argument. The growing degree in (10) comes from the explicitly paid quadratic cost of splitting one Gaussian and undoing the bridge attenuation. The adaptation in (2) compares every degree using one conditional sign law and one collection of estimator costs. The degree cost is paid before averaging, and the cutoffs in (5)–(7) are taken in order. No Lean replay or byte comparison with the fourteen archives.

Targeted searches included default-branch GitHub code for Wilson sparse predictors and conditional information, open PRs for Wilson entropy (one consolidation result), local notes for inverse transfer and dispersion, and literature for Wilson transfer, Gaussian smoothing and the Gaussian Poincaré method. No identical estimate identified in the returned material. No priority claim. [Finite diagnostic](theta36.py) tests the Gaussian representation, predictor expansion, information and cost, and a massless control. Next bound the information of the noisy string against the later physical slice at this same calibration, or prove a physical heat bound there. Independently test approximation by these records on every low direction, including the zero space. This estimate on the detected band alone cannot establish a full gap.
