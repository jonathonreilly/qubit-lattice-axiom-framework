# EO111. A scalar integral operator for the normalized Wilson spectrum

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Exploratory argument, independent checks open. Continue [OP110](tensor110.md) and [SH110](shear110.md). Allow large integer coefficients. One scalar remains after the simultaneous measurements. The conditional operator at every fixed output retains essentially the *entire* spectrum, including any slowly decaying state. A second, positive quadrature gives a smaller coefficient bound. Neither result supplies decay in physical time.

## 1. The actual row with every output prescribed

Use probability Haar and the ordinary isotropic four-dimensional Wilson SU(2) action $\beta\sum_p(1-\operatorname{ReTr}U_p/2)$, $\beta\ge 2$, spatial torus of side $n\ge4$, $N=3n^3$. As in OP110 write $T$ for the positive symmetric transfer with half spatial weights and temporal integrations, $R=T/\|T\|$. For any integer $h\ge1$ put $H=T^h$, $A=H^2$, $B=2h$. Integrals and operator norms on full rows use the original Haar space. Fix $0<\epsilon\le1/4$.

Gauge-fix a spanning tree on the row being integrated, with root gauge the identity. The $N-n^3+1$ other links are independent Haar under the reference integral, by conditioning on the tree. Both adjacent kernels are invariant under these endpoint gauges. No conjugation frame is needed. Put $d=3(N-n^3+1)$. Use three uniform unit-circle coordinates per remaining link. In spherical coordinates use inverse distribution functions for the first two angles, with densities proportional to $\sin^2\theta,\sin\varphi$ on $[0,\pi]$, applied to $2\operatorname{dist}(x,\mathbb Z)$ for each respective coordinate. Use $2\pi x$ for the azimuth. This is an exact Haar lift, with independent fair choices of the two inverse branches given a physical link off the null polar sets. The geodesic change per coordinate is bounded by $C|\delta x|_{\mathbb T}^{1/3}$, since on an interval of length $b$ the two sine integrals have lower bounds $cb^3,cb^2$. The folding avoids a polar jump.

For an integer $K\ge2$ take $t=x_0$ and the outputs $y_i=x_i-K^it\bmod 1$, $1\le i<d$. Set $y_0=0$. This change preserves Haar. Write $X_y(t)$ for the tree representative at the resulting angles. On the **original** row space define
$$
 A_y(z,w)=\int_0^1 H(z,X_y(t))H(X_y(t),w)\,dt .
$$
Then uniformly in $h,y,z,w$,
$$
       e^{-\epsilon}A(z,w)\le A_y(z,w)\le e^\epsilon A(z,w),
       \qquad K\ge(C\beta d/\epsilon)^3.                              \tag{1}
$$
Indeed the first $d$ base-$K$ digits $b_i$ of uniform $t$ are independent uniform digits. Couple $x_i=y_i+K^i t$ to $\widetilde x_i=y_i+(b_i+U_i)/K\bmod 1$ with independent fresh uniforms $U_i$. The latter list is product uniform, each distance at most $1/K$. The period-two case $h=1$ retains the two distinct temporal transitions in $T^2$. The product in the integrand changes in log by at most $6\beta$ per unit of motion of one link, by the four half spatial faces and one temporal face per arc endpoint, with positive integration. This proves (1). It also gives the same comparison conditional on *any nonempty set of digit strings*, on both sides imposing that set on the coupled digits. Thus the unresolved digits carry essentially the original row at the corresponding shifted grid resolution. No distribution of independent digits is asserted for the Wilson posterior.

In OP110 notation $\rho_y=A_y/\operatorname{Tr} A_y$ is the exact ordinary mean projector given all outputs. Their density relative to uniform measure is $\operatorname{Tr} A_y/\operatorname{Tr} A$. For deterministic quarter rows $z,w$ the density of $y$ in one bridge is $A_y(z,w)/A(z,w)$. For any output event of positive measure, including any prefix, replace $A_y$ by its uniform average over that event. For both opposite midpoints restricted to it the quarter-row tilt uses the **square** of this averaged density. The initial and conditional log purities differ by at most $4\epsilon$, by integrating the square of the kernel and dividing by the squared trace.

The aggregate output charge is even smaller. With $u_y=A_y/\|A_y\|_{HS}$ and $u=A/\|A\|_{HS}$, (1) gives $\|u_y-u\|_{HS}\le e^{2\epsilon}-1$. Hence
$$
 0\le \frac{\int\|A_y\|_{HS}\,dy}{\|A\|_{HS}}-1
   =\frac{\int \|A_y\|_{HS}\|u_y-u\|_{HS}^2\,dy}{2\|A\|_{HS}}
   \le \tfrac12 e^\epsilon(e^{2\epsilon}-1)^2 .                         \tag{2}
$$
Here $\int A_y\,dy=A$. For a partition of outputs the same calculation uses averages. In the square-root martingale of [round 110 (6)](sources110-slow.md), the ordinary expected square root of purity after all outputs is $\int\|A_y\|_{HS}\,dy/\operatorname{Tr}A$. The improvement stays small regardless of the number of splits.

## 2. A faster radix for positive quadrature

In this section the integrated row uses a different measure. This is a cubature for Wilson kernels, **not** disintegration of the true measured outputs in §1. There is a uniform version of (1) with
$$
 K=O(\beta+\log(N/\epsilon)),\qquad
 A_y(z,w)=\int H(z,X_y(t))H(X_y(t),w)\,d\mu_y(t).                     \tag{3}
$$
Here and below the tree representative is used. Put the three standard spherical angles on full circles $2\pi x$. Their exact Haar weight relative to uniform circles is $2\sin^2\theta\cdot(\pi/2)|\sin\varphi|$. Reflection symmetries of the two extra half circles preserve that law after integrating the azimuth. Replace the second factor by
$$
        p_L(\varphi)=1-\sum_{j=1}^L\frac{2\cos(2j\varphi)}{4j^2-1}.
$$
It is at least $1/(2L+1)$ by telescoping and integrates to one. Direct integration on $[0,\pi]$ gives the exact Fourier moments of $(\pi/2)|\sin\varphi|$ through degree $2L$. The measure $\mu_y$ is the product of the modified weights evaluated on $x_i=y_i+K^it$, times $dt$.

To choose $L,K$, fix all other links in the two arcs. At most $3N$ plaquette factors involving the integrated row occur after the spatial halves are combined. Each factor has form $e^{-2\beta}e^v$ with $v=\beta(1+\operatorname{ReTr}U_p/2)\in[0,2\beta]$. Replace $e^v$ by $\sum_{j=0}^m v^j/j!$. The relative loss is at most $2^{-m-1}e^{2\beta}$ by weighting the tail by $2^{j-m-1}$. Choose $m\ge1$ so this is at most $\epsilon/(6N)$. Then the truncated product is between $e^{-\epsilon}$ times the original and the original. Its degree in any one circular coordinate is at most $6m$ since a link enters at most six incident faces linearly. Take $L=3m$, $K=12m+1$. The modified product weight integrates this polynomial exactly against full Haar by the moment identities. The integrand including weight has coordinate degrees strictly below $K$. Its integral on every translate of the scalar curve equals the full torus integral, since $\sum_i k_iK^i=0$, $|k_i|<K$, forces all $k_i=0$ successively modulo $K$. The same holds on the $K^d$ equally spaced $t$ values by reducing modulo $K^d$. This also proves unit mass of either version of $\mu_y$. Positivity sandwiches both true integrals by the same truncated one, proving (3) after integrating all remaining variables. It is enough to evaluate the original kernels in (3). No quadrature over their interior paths was assumed.

In particular this compares the exteriors before integrating the other variables **in the tree-fixed coordinates**. Arbitrary additional weights on those exterior variables are permitted when nonnegative and common in those coordinates. A signed insertion instead costs the same error against its absolute weight. A restriction on the integrated row can spoil polynomial exactness.

## 3. What the scalar transfer tests

Either (1) or (3) suffices. Let $V_y$ map the scalar space $L^2(\mu_y)$ to the full row by the kernel $H(z,X_y(t))$, with $\mu_y=dt$ in (1). Thus $A_y=V_y V_y^*$ and $V_y^*V_y$ has kernel
$$
         T^{2h}(X_y(t),X_y(t')) .                                      \tag{4}
$$
The nonzero spectra agree with multiplicities, by the maps $V_y,V_y^*$ on each positive eigenspace. All operators used for spectra are compact and positive semidefinite, with finite trace for the Gram operators. The kernels in (4) are strictly positive. For $C=A_y/\|A_y\|$, $P=R^{2h}$, comparing the original and compressed operators **on full row space** gives
$$
 \begin{aligned}
 |\log\|A_y\|-\log\|A\||&\le\epsilon,\\
 e^{-2j\epsilon}P^j(z,w)&\le C^j(z,w)\le e^{2j\epsilon}P^j(z,w),\\
 |\log\operatorname{Tr} C^j-G_{2hj}|&\le 2j\epsilon,\qquad
 \|C^j-P^j\|\le e^{2j\epsilon}-1\qquad(j=1,2,\ldots).
 \end{aligned}                                                        \tag{5}
$$
Indeed a pointwise absolute kernel bound by $aP$ bounds the operator norm by $a$, by applying $P$ to the absolute input. The first line follows by kernel ordering and the second by convolution. Integrate the diagonal for the third. This is not a claim of operator order from pointwise order.

Let $\widehat r$ be the second eigenvalue of (4) divided by its first, padding by zero, and $r_1$ the second eigenvalue of $R$. By the variational characterization, for $\delta=e^{2\epsilon}-1$,
$$
     (\widehat r-\delta)_+^{u/(2h)}
      \le r_1^u\le \min(1,\widehat r+\delta)^{u/(2h)}
                           \qquad (u>0).                             \tag{6}
$$
This upper bounds every unit vector in the true Perron complement, including vectors renormalized after arbitrarily long waits. It need not approximate the *direction* of such a vector after an arbitrarily small surviving amplitude has been divided out.

For fixed unit vectors on the original row space there is also a two-sided signal test. For $0<\gamma<1$, $\|C^\gamma-P^\gamma\|\le\delta^\gamma$. To see this, the norm error now gives operator order $C\le P+\delta I$ and conversely. Powers preserve this order by the positive integral of $X(X+tI)^{-1}$ with weight $t^{\gamma-1}\sin(\pi\gamma)/\pi$, using inversion of positive definite operators and the scalar integral by spectral calculus. The scalar inequality $(x+\delta)^\gamma\le x^\gamma+\delta^\gamma$ finishes the proof. Thus at physical step $u$ and $u/(2h)=j+\gamma$ the error in each unit matrix element is at most $e^{2j\epsilon}-1+\delta^\gamma$ with the final term omitted for $\gamma=0$. This compares $C^{u/(2h)}$ and $R^u$. In scalar eigenvectors $g$ of (4) of positive eigenvalue $\lambda$, use the full vectors $V_y g/\sqrt\lambda$. Scalar eigenvalues alone do not give signal overlaps.

* With $a\downarrow0$, $S=an\to\infty$ and $2ah\sim C_*\log S$, if $\widehat r\le S^{-\alpha+o(1)}$ and $\epsilon\le S^{-\alpha}$ for $\alpha>0$, then (6) at $au\to D>0$ gives $\limsup r_1^u\le e^{-\alpha D/C_*}$. By (5) a trace cap $2+O(S^{-\alpha})$ transfers at the same tolerance, with the separate matching and phase hypotheses of [round 110](sources110-slow.md) still needed. The error $\delta^{u/(2h)}$ need not tend to zero for a fixed inverse power of $S$. For vanishing error at every fixed physical delay here as the volume grows, take $(-\log\epsilon)/\log S\to\infty$.
* Alternatively take **$h=1$** from the outset, now using $B$ for an arbitrary even observation period. One fixed normalized scalar operator then compares all even powers up to $B$ with log trace cost $B\epsilon$ and norm error $e^{B\epsilon}-1$. Odd powers cost at most another $\sqrt\delta$ in norm by the preceding proof. Hence $\epsilon=o(1/B)$ suffices for vanishing errors, and $\epsilon\le S^{-\alpha}/B$ for the even log trace target. At one lattice step the norm error bound is $\sqrt\delta$. No convergence of Perron projections in the absence of isolation is assumed.
* For example take the same full-space unit $f$ at two delays $u<v$ and use the scalar eigenvectors as above. If the computed difference for $C$ exceeds the sum of the two errors by $\eta>0$, the true difference is at least $\eta$. The true spectral mass of $f$ on $E=-a^{-1}\log r\in[L,U]$ is at least $\eta-a(v-u)L-e^{-au U}$ for $0<L<U$. Below the band use $1-e^{-a(v-u)E}\le a(v-u)L$, above use $e^{-auE}\le e^{-au U}$. A nontrivial matched reading requires the corresponding sequence of vectors in the matched space and an actual lower margin. Neither is provided by compression.

## 4. Frequency cost and the failure of repeated smoothing

For an integer linear map $x=y+Mt$ on the $d$-torus driven by $b$ circles, suppose its image with any probability weight integrates all the torus characters of nonzero coordinate degree at most $p$ in absolute value with error strictly below one against uniform measure. Then $M^t$ is injective on $\{0,\ldots,p\}^d$, since a nonzero difference in its kernel gives a constant character of modulus one. If all entries have absolute value at most $D$,
$$
                   (p+1)^d\le(1+2dpD)^b .                          \tag{7}
$$
For the full angular Haar weight of §2 the same conclusion with $p$ replaced by $\lfloor p/3\rfloor$ follows by testing three times the differences of those vectors. Every nontrivial multiple of three on a first angle or azimuth has zero mean. In a second angle the mean has modulus at most $1/35$ since the first even multiple is six. Require error below $34/35$ for this version. This obstruction concerns universal harmonic tests, not every comparison of the Wilson operator. Equally, any discrete quadrature exact for all such uniform characters needs at least $(p+1)^d$ nodes by orthogonality of the corresponding exponentials. Thus a single residual variable does not bring small bandwidth for free. Formula (3) uses $K^d$ nodes in its finite version.

### A lower bound for the actual gauge-integrated Wilson kernel

Even without imposing universal Fourier tests, uniform pointwise comparison in (1) or (3) requires many different plaquette readings. This holds already at $h=1$, **after** the temporal integrations. Here is a quantitative version.

Let $\sigma$ be any probability on rows, independent of exterior, such that for every full row $z$,
$$
 \int T(z,U)^2\,d\sigma(U)\ \ge\ e^{-1}\int T(z,U)^2\,dU.           \tag{7a}
$$
Take the $P=n\lfloor n/2\rfloor^2$ disjoint $(1,2)$ plaquettes starting at $0,2,\dots,2\lfloor n/2\rfloor-2$ in the first two coordinates. Let $F(U)\in[-1,1]^P$ list their real quaternion parts, with Euclidean distance divided by $\sqrt P$. At large $\beta$, $F(\operatorname{supp}\sigma)$ must come within
$$
     r=C\sqrt{(\log\beta)/\beta}
$$
of **every** point of $I^P$ for some fixed interval $I$ of positive length. Consequently its covering number at radius $r$ is at least $(c/r)^P$.

To prove this, write $S(U)=\sum_{p\ {\rm spatial}}|U_p-1|^2/2$. Given any row $q$ with $|q_e-1|\le\kappa$ for every link, let $g_e$ be the tangent gradient of $S$ at $q$ in link $e$. For a small absolute $\kappa>0$ and all rows $U$,
$$
 |g_e|\le C\kappa,\qquad
 S(U)-S(q)\ge \sum_e g_e\cdot(U_e-q_e)-C\kappa\sum_e|U_e-q_e|^2.
$$
Indeed expand each plaquette product in the four differences using quaternion conjugation on reversed links. The part beyond linear is bounded in norm by a constant times the sum of the four squared differences since each has norm at most two. In the squared distance expansion retain the linear pairing with $q_p-1$ of norm at most $4\kappa$ and drop the nonnegative square. Removing the radial derivative costs at most the same order since $q_e\cdot(U_e-q_e)=-|U_e-q_e|^2/2$. There are four spatial incidences per link.

Choose $z_e=\sqrt{1-|g_e|^2/4}\,q_e+g_e/2$. Thus for $D_z(U)=S(U)+2\sum_e(1-z_e\cdot U_e)$,
$$
  c\sum_e|U_e-q_e|^2 \le D_z(U)-D_z(q)
                     \le C\sum_e|U_e-q_e|^2 .
$$
The lower follows by cancellation and small $\kappa$. For the upper retain the square in the preceding expansion and bound it by the sum of squared link differences times a constant. In particular the lower is at least $cP\,\operatorname{dist}(F(U),F(q))^2$ by disjointness and the product Lipschitz bound.

Apart from the common exterior weight $e^{-\beta S(z)}$, $T(z,U)^2$ is the Haar integral of
$$
   \exp\{-\tfrac\beta2[D_z(a\cdot U)+D_z(b\cdot U)]\}
$$
over two independent vertex gauges $a,b$, by temporal link integration. The lower on the energy remains valid for both because $F$ is gauge invariant. If the support of $\sigma$ misses the radius $r$ ball around $F(q)$, the left integral in (7a) without the common factor is at most $\exp(-\beta D_z(q)-c\beta P r^2)$. In the full Haar integral restrict every $U_e$ to a ball of radius $\beta^{-1/2}$ about $q_e$, and every vertex variable of both gauges to such a ball about the identity. The upper on the energy gives an integral at least $\exp(-\beta D_z(q)-C' N\log\beta)$ by the Haar ball volumes. Since $N/P$ is bounded, this contradicts (7a) for the asserted sufficiently large constant in $r$. Varying one link per selected plaquette through a fixed small arc with all other links identity realizes $I^P$, say $I=[\cos(\kappa/2),\cos(\kappa/4)]$. A radius-$r$ cover of the image now covers the cube at radius $2r$. Such balls have ordinary Euclidean volume at most $(C''r)^P$ by the volume formula, giving the claim.

For the angular maps of §§1–2, or a map driven by $b$ circular inputs with integral coefficient entries bounded by $D\ge1$ and those same angle conventions, a mesh of width $c r^3/(bD)$ in each input covers the image at radius $r$, by the coordinate Hölder bound. Tree values in the representative are fixed. Consequently
$$
               (C bD/r^3)^b\ \ge\ (c/r)^P.                         \tag{7b}
$$
In particular a single input needs $D\ge c' r^3(c/r)^P$. This argument uses the uniformity over all exterior rows. It excludes neither an averaged comparison nor a bound only on the normalized few leading modes. A finite family of $L$ such maps can buy a factor $L$ on the left of (7b) by covering the union. This remains true for any probability mixture on them.

### Sampling, replication and adverse controls

For the exact lifted law (1), each independent restricted period $2h$ circle with prescribed $y$ can be proposed by taking $t$ uniform, tree values Haar and all other spacetime links Haar, reconstructing the row by the inverse tree gauge and accepting the Wilson weight. A restriction on a finite digit prefix just restricts the uniform proposal. At period $b'$ this costs at most $e^{12\beta b'n^3}$ proposals in expectation, since there are $6b'n^3$ plaquettes. Prescribing two outputs on opposite rows uses two distinct scalar variables, with both restrictions included before acceptance. For $k$ independent replicas the expected number of proposals from separate runs multiplies by $k$. The heat log errors in (5) multiply by $k$ as well. The second normalized eigenvalue of the tensor power is unchanged. For a signal of mean $\zeta\ne0$ estimated by a read of second moment $M_2$, the relative second moment for a product of $k$ independent reads is $(M_2/|\zeta|^2)^k$. With $m$ independent averages per factor it is $(1+(M_2/|\zeta|^2-1)/m)^k$. No use of a common exterior gives this independence in general.

For a control on a uniform torus let the transfer be $1+\lambda f(x)f(x')$ with $f=\sqrt2\cos(2\pi x_{d-1})$ and $0<\lambda<1$. It is positive semidefinite but can have negative entries for $\lambda>1/2$. For a strictly positive Markov example at all $\lambda<1$ use instead $f=\operatorname{sign}\cos(2\pi x_{d-1})$. Its mean and square are integrated exactly for every output in (1). Consequently the compressed spectrum is exactly $\{1,\lambda^{2h},0,\ldots\}$ even when $\lambda=e^{-a/S^2}$. Every output before the scalar has zero charge, yet $r_1^u\to1$ for $au\to D$. The high frequency $K^{d-1}$ carries the whole sign. For the massless free Bose heat without the zero oscillator, order $(S/(aB))^3$ momenta have energy at most $1/(aB)$ and each contributes at least $-\log(1-e^{-1})$ to $G_B$. An approximation satisfying (5) with vanishing error would still violate the heat target. These are controls outside Wilson theory.

## 5. A direct test from pairs of the remaining scalar

There is a way to test (5) and (6) at $j=1$ without evaluating a transfer kernel or its Perron state. Use §1, **not** the alternative measure in §2. Fix the entire $y$ once. On a true period-$4h$ circle prescribe $y$ on both opposite rows by disintegration. Write $Q_y$ for the joint probability density of their two remaining variables $t,t'$. Then the pointwise square root $W=\sqrt{Q_y}$ is exactly the kernel (4) divided by its Hilbert–Schmidt norm. Indeed the two independent interior arcs after fixing both endpoints give identical factors by symmetry. The two scalars are not independent draws. In particular
$$
   \operatorname{Tr}C=\frac{\int_0^1 W(t,t)\,dt}{\|W\|},
     \qquad \widehat r=\frac{s_2(W)}{s_1(W)},                       \tag{8}
$$
where $s_1\ge s_2$ are singular values and the undifferentiated norm is the operator norm. The diagonal identity follows from the continuous Gram factorization. Entrywise square root is essential.

Here is a finite sample cost in independent restricted circles. Pick $0<\xi\le1/8$, $0<\eta<1$ and use $J$ equal intervals for each scalar, with
$$
 J\ge K^{d-1}(C_0\beta d/\xi)^3 .
$$
Let $p_{ij}$ be the resulting pair probabilities. The matrix $D_{ij}=\sqrt{p_{ij}}$ represents the step kernel whose value in cell $ij$ is $J\sqrt{p_{ij}}$, in the orthonormal indicator basis. The log of (4) oscillates by at most $\xi$ on each cell by the same endpoint bound and Hölder estimate as §1 applied to both scalars. Thus this cellwise root mean square is pointwise within factors $e^{\pm\xi}$ of $W$, including on the diagonal. In particular
$$
 e^{-\xi}\le\|D\|/\|W\|\le e^\xi,\quad
 e^{-\xi}\le\operatorname{tr}D/\operatorname{Tr}W\le e^\xi,\quad
 |s_2(D)-s_2(W)|\le(e^\xi-1)\|W\| .
$$
These inequalities do not require positive semidefiniteness of $D$.

For $L$ independent restricted circles let $\widehat D_{ij}$ be the square roots of the empirical proportions. Then
$$
 E\|\widehat D-D\|_F^2\le J^2/L
$$
by $(\sqrt x-\sqrt p)^2\le(x-p)^2/p$ for positive $p$ and the binomial variances. Thus $L\ge J^3/(\eta\xi^2)$ gives Frobenius error at most $\xi/\sqrt J$ except with probability $\eta$. This suffices even when $\|W\|$ is small. Indeed $\|D\|\ge1/\sqrt J$ by its unit Frobenius norm, and $\operatorname{tr}D\ge e^{-\xi}$ because $\operatorname{Tr}W\ge1$. Trace error is bounded by $\sqrt J$ times Frobenius error. On success, therefore,
$$
 \left|\log\frac{\operatorname{tr}\widehat D}{\|\widehat D\|}-G_{2h}\right|
       \le 2\epsilon+6\xi,\qquad
 \left|\frac{s_2(\widehat D)}{s_1(\widehat D)}-r_1^{2h}\right|
       \le e^{2\epsilon}-1+6\xi .                                   \tag{9}
$$
For the last estimate the two normalized errors before (6) are bounded by $2\xi/(1-\xi)$ and $2e^\xi(e^\xi-1)$, respectively. Each sample pays the period-$4h$ price of §4. A mismatch of independent quarter rows would alter the probability table. For $h=1$ and many powers, use (6) with the enlarged error for the second eigenvalue. Formula (9) alone controls the log trace only at $2h$.

## 6. Primary proof steps, scope and choice

I continued the [earlier OpenAI record](reading-openai.md) and OP110 §5, reading the following original OpenAI LaTeX at d8a83e95f2784780115951f4e26343f0de305676. These are targeted readings, without a mirror or a verification of the arithmetic results.

* [Euclidean geometry, width 158–210](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L158-L210) uses fixed padding, stable digit sorting and exact identification of the source slots, then charges amplified groups separately. In (1) different digits give independent reference slots, and in (3) each successive residue fixes one frequency. No sorting-network gap becomes a transfer gap.
* [Arithmetic geometry 2373–2447](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2373-L2447) projects onto the shared-label line and pays $\lceil\epsilon^{-2}\gamma^{-2b}\rceil$ independent samples for $b$ copies at cosine $\gamma>0$, assuming a modular spectral flat in the theorem. [Lines 2615–2713](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2615-L2713) distinguish sharing a program instruction from counting its lanes. The acceleration theorem there assumes existence in one dimension and exclusion in the next. Our scalar description still pays for $K^d$ nodes or the samples of (9).
* [Adelic comparison 3520–3570](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L3520-L3570) reconstructs split frequencies using the inverse transpose of a jointly adapted basis. Erasing a spare tap costs at most $\lambda\log\sqrt d$ before $\lambda\to0$ at fixed $B$, insufficient by itself on their joint scaling. We retain the multiplied cost $2j\epsilon$ and the fractional power loss in (5)–(6).
* [Simultaneous comparison 3894–3955](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L3894-L3955) requires vanishing increment uniformly over extensions, and a total error estimate for growing lists. The uniformity in (1) concerns the exteriors and common digit events specified there. Testing extension to arbitrary restrictions on the entire row would fail.
* [Dedekind application 3677–3745](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L3677-L3745) projects degree lists to totals, and allows only subexponentially many local images at vanishing extra rate for a fixed placement set. A marker coefficient after multiplication can cancel even when separate coefficients survive. [Lines 5813–5876](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5813-L5876) pay for the locations of rare signal uses before passing to the pressure limit. Equation (7) quantifies the price of preserving all low harmonics simultaneously, and (9) measures the signal at finite geometry before any limit.

For the torus curve see Stefan Kunis, [Positive quadrature and mobile sampling of multivariate trigonometric polynomials](https://arxiv.org/abs/2608.11915), (4.1) and Theorem 4.1, pp. 11–12, with the weighted-length comparison of Theorem 3.10 as motivation for (7). I accessed these passages via an [indexed PDF mirror](https://zga-arxiv.unionpdf.com/pdf/2608.11915#page=11), without comparison to the original bytes. The radix calculation and the restricted lower bound (7) are proved here directly. The earlier [AL26S](alpoge26-spectrum.md) already gives positive shifted Taylor transfer cubature and spectral error bounds. Here the new target is the residual scalar after an actual simultaneous row observation. The finite version of (3) is a related alternative, with interior arcs left exact. Searches of main and open PRs for Wilson purity, tensor angular and simultaneous prefix estimates found no exact input used here. No Alpöge or mirror result enters a proof.

**Decision.** Test the physical upper in (9) by estimating the population kernel on an actual running before making a histogram. The small aggregate charge on all but one input leaves that input with the whole problem within (5). The Wilson lower (7b) suggests replacing the uniform exterior requirement by one on the actual thermal or low-energy weights. Reverse the emphasis on scalar compression if no cancellation between its high frequencies survives the limit. No bound on the required scalar singular value, nonzero matched signal, simple vacuum or physical gap follows. [Finite controls](euclid111.py) and [output](EUCLID111.txt) test the centered Wilson costs and plaquette gauges at $n=4$, a one-link six-staple integral, the radix identity, finite matrices and the hidden sign. They do not test large-volume dynamics.
