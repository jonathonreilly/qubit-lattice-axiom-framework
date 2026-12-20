# WH114. Balanced Wilson cuts from a single averaged three-row reading

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, same-family working proof from 26cf3066da. No empirical input, framework premise, independent check or interacting identification. The estimates below apply to actual Wilson probabilities. The required uniform lower on weighted boundary area remains open.

## 1. Two alternatives to a dynamical test

Use the ordinary isotropic pure SU(2) Wilson law, probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, $\beta>0$, spatial side $s\ge8$ even, time circle $T\ge8$ divisible by four. In $R$ retain all temporal integrations, both spatial halves and division by the actual Perron value. Let $Z_t=\operatorname{Tr}R^t$, $G_t=\log Z_t$, $X_j$ the spatial row at $j$. Use the product round metric (unit quaternions) on **all** links, with no normalization by their number.

Write $Y_-,Y_+$ for the rows at $-1,1$ transported link by link to the frame of $X_0$ by the actual temporal links. Take $M=(Y_-+Y_+)/2$ in ambient quaternion coordinates. Consider smooth real gauge-invariant readings $U=U(X_0,M)$. Let $I_n(b)$ be the infimum of the Wilson-weighted boundary areas of regular superlevels of
$$
                W_n=\frac1n\sum_{j=0}^{n-1}\tau_{2j}U ,
$$
whose probabilities lie in $[b,1-b]$. Here $\tau$ is time translation by lattice steps. Weight area by the full normalized Wilson density relative to Riemannian volume. Equivalently use ordinary coarea, $\int \operatorname{Per}(W_n>r)\,dr=E|\nabla W_n|$. These cuts use one function repeatedly. Their spatial extent can be the whole torus.

**Wilson lower for bits.** For every $0<b<1/2$ and every $1\le h<T$, the change probability of any gauge-invariant $\{0,1\}$ row reading of balance $b$ obeys
$$
             P(a(X_0)\ne a(X_h))\ \ge              \min\{ b/32,\ I_1(b/2)/(8\sqrt{10\beta})\}.             \tag{1}
$$
No weak-coupling comparison, spectral assumption or conditioning on typical environments enters.

**Longer averages.** Let $H\ge1+G_{T/2}-G_T$ and $1\le n\le T/(2^{18}H)$. Then
$$
     Z_T\ge 3/2 \quad\Longrightarrow\quad
      I_n(1/256)\le 500\sqrt{\frac{\beta H}{nT}}.                     \tag{2}
$$
The long window allows a test at order $\sqrt\beta H/T$. This conclusion uses the slow thermal **vectors** before binary rounding.

For the original [CQ111 (5)](calibrate111.md) dyadic calibration, $s=m^{12}$, $S=s/m$, spacing $1/m$, suppose $B$ is even, $B/m\sim C\log S$ and $G_B=o(S)$ on one subsequence. Use $H=1+G_B$ unless a smaller admissible bound is available. Choose $L\to\infty$ so slowly that $L(H+\log S)=o(S)$, $T=4\lfloor s/(4L)\rfloor$. This ensures $T/2\ge B$ eventually so that $H=1+G_B$ is admissible even at bounded $G_B$. It suffices that $I_n(1/256)$ strictly exceed the right of (2) eventually for **one** admissible $n$ at each size. Then $Z_{s/4}-1\le (Z_T-1)^{s/(4T)}\to0$ by the excited spectral sum. In particular for $n=\lfloor T/(2^{18}H)\rfloor$ the threshold is $O(\sqrt\beta LH/s)$. At $n=1$ the corresponding threshold is $O(\sqrt{\beta LH/s})$. The latter avoids the physical lag factor $m$ in the square of the threshold when using (1) at $h=m$ with [BH113 (5)](heat113.md).

With the other [round 113](sources113-slow.md) inputs, use [EP113](endpoint113.md) and [CR113 §5](critic113.md) on the original four-cube. This would give matching on the interior half-cell to stationary volume-first laws at the same couplings before refinement, and on the bounded buffered local completion a simple vacuum and norm ratio at most $e^{-2D/C}$ over each further physical time $D>0$ after any wait on its complement. The exponent is $(3-\gamma)/C$ if $G_B\le S^{\gamma+o(1)}$ with $0\le\gamma\le1$. The nonstatic reading requires its original endpoint inputs. Neither thermal upper is established. This does not cover all unbounded readings, disappearing cutoff levels or a construction of interacting fields.

## 2. A Euclidean bridge with a return weight

For a bounded real or finite-dimensional vector row reading $f$ let
$$
 X=X_0,\qquad \delta_f=E\operatorname{Var}(f(X)\mid\text{all links except }X).
$$
Vector variance means mean squared distance to the mean. In particular $\delta_f\le E|f(X)-f(X_h)|^2$ at every nonzero lag modulo $T$. There is a smooth $U_f(X,M)$ of the same convex range, meaning in the closed convex hull, satisfying
$$
 E|U_f-f(X)|^2\le\delta_f,\qquad
                  E|\nabla U_f|^2\le 10\beta\delta_f.              \tag{3}
$$
Here and below vector gradients use the sum of squared component norms. Gauge invariance is inherited from $f$.

To see this, call all other links $y$. In the joint law the two sets of incident temporal faces give
$$
          \beta\langle X,Y_-+Y_+\rangle
            =-\beta|X-M|^2+\beta|X|^2+\beta|M|^2.
$$
The last terms separate. In particular the exact joint measure has the form $c\,a(dx)k_1(x-M(y))b(dy)$ with finite positive measures on compact spaces. Here $a$ includes the spatial action on $X$, $b$ includes the $M$ term and all remaining action, $k_t$ is the ambient Gaussian density with covariance $tI/(2\beta)$. The constant $c$ normalizes the joint law. Sample
$$
 Z(t)=(1-t)X+tM+\sqrt{t(1-t)/(2\beta)}\,G,\qquad 0<t<1
$$
with independent standard Gaussian $G$. By completion of squares the augmented law has factors $k_t(x-z)k_{1-t}(z-M(y))$ in place of $k_1$, with $dz$ added. Thus $X,y$ are conditionally independent given $Z(t)$. Write
$$
 A=k_t*a,\quad F=k_t*(fa),\quad Q=F/A,\quad
 D(z)=\int k_{1-t}(z-M(y))\,b(dy).
$$
Then $Q(z)=E[f(X)\mid Z(t)=z]$, and the law of $Z(t)$ has density $cAD$. In particular $V(t)=E|f(X)-Q(Z(t))|^2\le\delta_f$ by conditional independence. Direct differentiation gives
$$
                       V'(t)=\frac1{2\beta}E|\nabla Q(Z(t))|^2.   \tag{4}
$$
Indeed $A,F$ solve $\partial_t=\Delta/(4\beta)$ and $D$ solves the backward equation. Consequently $(\partial_t-\Delta/(4\beta))(A|Q|^2)=-A|\nabla Q|^2/(2\beta)$. Integrate against $cD$ and move the Laplacian onto $D$ to cancel its time derivative. All differentiations on compact subintervals and the integrations by parts are justified by Gaussian tails, bounded endpoint supports and polynomial derivative bounds on the ratios by differentiating the normalized Gaussian weights. The return weight $D$ is essential.

Define $U_f$ by averaging $Q(Z(t))$ over $G$ and independent uniform $t\in[1/4,3/4]$ at the fixed original links. Jensen gives the error in (3). Transporting a neighboring row is isometric in its spatial links. Varying its temporal frames at speeds $v_i$ costs squared output speed at most $\sum_{e=ij}2(|v_i|^2+|v_j|^2)=12\sum_i|v_i|^2$. Thus the squared operator norm of the differential into $Z(t)$ is at most $w(t)=(1-t)^2+13t^2/2$ by Cauchy on the three independent input blocks. Weighted Cauchy over $t,G$ bounds the gradient square in expectation by
$$
 4\int_{1/4}^{3/4}w(t)\,dt\int_{1/4}^{3/4} E|\nabla Q|^2\,dt
 \le 4(5/4)\,2\beta\delta_f
$$
using (4) and $\int_0^1 w=5/2$ (the middle half contributes at most half by convexity). Gauge action on the center frame is orthogonal in ambient coordinates, and $a$ and the Gaussian are invariant. This proves (3).

For $f=a$ binary write $u=P(a(X_0)\ne a(X_h))$. On $1/4\le U_f\le3/4$ the squared error is at least $1/16$, so this region has mass at most $16u$. At every threshold in the same interval the superlevel differs from the original bit on mass at most $16u$. If $u<b/32$, coarea and (3) give $I_1(b/2)/2\le\sqrt{16u\,10\beta u}$, proving (1). Using just the global gradient norm without restricting the middle region would lose a square root.

## 3. One thermal map for all delays

Let $p(x)=R^T(x,x)/Z_T$ against row Haar and
$$
                v_j(x)=R^{j/2}(x,\cdot)/\sqrt{R^j(x,x)}
$$
for even positive $j$. These are positive unit vectors. The covariance before centering of $v_T$ under $p$ is $R^T/Z_T$, so $\operatorname{Var}_p(v_T)\ge1-1/Z_T$ by scalar Jensen in each direction. We use this **same** map throughout.

For even $2\le h\le2n$ write $j=T-h$, $d=Z_j/Z_T-1$. The two-row density is $R^h(x,y)R^j(x,y)/Z_T$. The mean reciprocal overlap of $v_j$ at those rows is at most $1+d$, by cancellation followed by the norm bound on $R^h$ applied to $\sqrt{R^j(x,x)}$. Hence the mean squared difference is at most $2d$ as in [BH113 (3)](heat113.md). Also
$$
 E_p\|v_T-v_j\|^2
 \le \frac{2}{Z_T}\|R^{T/2}-R^{j/2}\|_{\rm HS}^2\le2d.
$$
Indeed for two vectors with nonnegative inner product, multiplying the squared distance of their unit directions by the first squared norm costs at most twice their squared distance, by minimizing over the second length. On each eigenvalue $0\le r\le1$, $(r^{j/2}-r^{T/2})^2\le r^j-r^T$. Three-term Cauchy and convexity of $G$ now give
$$
 E\|v_T(X_h)-v_T(X)\|^2\le18d\le72hH/T,                            \tag{5}
$$
since $\log(1+d)\le(2h/T)(G_{T/2}-G_T)\le2hH/T$ and the latter is below one.

If $Z_T\ge3/2$, project $v_T$ onto a sufficiently large real finite-dimensional subspace so its projected variance is at least $3/10$. Call the projected function $f$. It has norm at most one and (5) still holds. In (3), $\delta_f\le144H/T$. Let $W$ average the $n$ translates of $U_f$ specified in §1. Jensen, stationarity and (5) give
$$
 E|W-f(X)|^2\le576 n H/T,\qquad E|\nabla W|^2\le2880\beta H/(nT).  \tag{6}
$$
For the second bound each raw link occurs in at most two translated triples. In the first use the two errors of smoothing and translating, each at most $144 n H/T$ in square mean. Thus $|W|\le1$ and $\operatorname{Var}W\ge1/5$ by the reverse triangle inequality after centering and the assumed window length.

Take a common standard Gaussian vector $g$ and project $W$ to $w=g\cdot W$. For two independent field draws, priming the second, the expected difference $E|w-w'|=\sqrt{2/\pi} E|W-W'|\ge\sqrt{2/\pi}/5$. By integrating thresholds this is the averaged integral of $2p_r(1-p_r)$ with $p_r=P(w>r\mid g)$. Outside $[-4,4]$ the cost is at most $4e^{-8}/\sqrt{2\pi}$ by the Gaussian first tail moment and $|W|\le1$. Unbalanced thresholds inside cost at most $16/256$. Since $2p_r(1-p_r)\le1/2$, the expected length of balanced thresholds is at least $1/8$. Sard's theorem removes the nonregular levels. Coarea then gives
$$
       I_n(1/256)/8\le E|\nabla w|\le\sqrt{2880\beta H/(nT)}.
$$
This proves (2). No net over the thermal vectors, spatial volume or output rank enters.

## 4. Tests of rate, mass and hidden states

Use a comparison on ordinary real fields with one scalar per oscillator and per time step. For frequency $\omega>0$, put $x=\omega/m$ and use the action
$$
 \frac\beta2\sum_j[(z_{j+1}-z_j)^2+2(\cosh x-1)z_j^2].
$$
The one-step kernel up to its constant is $\exp(-\beta[\cosh(x)(z^2+y^2)-2zy]/2)$. Its Perron function is proportional to $\exp(-\beta\sinh(x)z^2/2)$ by completing the square. Perron conjugation gives a Gaussian transition with mean $e^{-x}z$ and variance $e^{-x}/\beta$. After dividing by the actual Perron eigenvalue, integrating the $v$-step transition density on the diagonal gives $Z_v=(1-e^{-vx})^{-1}$. For the periodic law the precision at time angle $q$ is $2\beta(\cosh x-\cos q)$ and the row variance is $\coth(Tx/2)/(2\beta\sinh x)$ by summing the periodized covariance $e^{-x|k|}/(2\beta\sinh x)$. The scalar model has the same Euclidean two-neighbor factorization, with identity transport. The metric is Euclidean.

A Gaussian weighted perimeter on a collection of coordinates of covariance $\Sigma$ at balance $b$ is at least $2b(1-b)\sqrt{2/\pi}/\sqrt{\|\Sigma\|}$. Indeed interpolate two independent samples $Y,Y'$ by $Y\cos t+Y'\sin t$, $0\le t\le\pi/2$. At each parameter the derivative is an independent Gaussian of the same covariance. Integrating the absolute derivative of a smooth test gives the bound by approximating the indicator across its regular boundary. For precision one may first multiply by smooth spatial cutoffs with gradient tending uniformly to zero and then approximate the step by a ramp. On each compact set regularity gives convergence to area by the local level coordinates. Infinite area already meets the lower bound.

* At $x=1/T$, $Z_T>3/2$ and $1+G_{T/2}-G_T=1+\log(1+e^{-1/2})$. The covariance norm on the $2n+1$ involved time coordinates is at most its trace $O(nT/\beta)$. Conversely take $W_n=n^{-1}\sum_{j=0}^{n-1}z_{2j}$. Its gradient norm is $n^{-1/2}$ and its variance is at least $1/[2\beta T(\cosh x-1)]$ by the constant time mode. Its zero level has perimeter $1/\sqrt{2\pi n\operatorname{Var}W_n}$. Thus $I_n(b)\asymp_b\sqrt{\beta/(nT)}$ throughout $1\le n\le T/4$. At lag one the sign flips with probability $\arccos(\cosh((T/2-1)x)/\cosh(Tx/2))/\pi\asymp T^{-1/2}$ by Gaussian polar angle. Both (1) and (2) have the right scale on this comparison.
* On the physical spatial torus use one real oscillator per label $k\in[-s/2,s/2)^3\cap\mathbb Z^3$ with $\omega=\sqrt{\mu^2+|2\pi k/S|^2}$. If $\mu>3/C$, choose $3/C<\mu_0<\mu$. Then $\omega\ge\mu_0+c|2\pi k/S|$ for $c=\sqrt{1-(\mu_0/\mu)^2}$. The sum of the log heats is $O(S^{-C\mu_0+o(1)}(1+S/\log S)^3)=o(1)$ by geometric summation. The full covariance norm is at most $m^2/(\beta\mu^2)$ by the displayed precision. Thus the maximal-window test passes whenever $LH=o(S)$.
* For $\mu=0$ delete the zero oscillator. The [GA30](activation30.md) momentum cube costs at least order $(S/\log S)^3$ in early log heat. Independently take its lowest retained frequency $2\pi/S$ and the same zero level of $W_n$. The constant time mode gives perimeter $O(\sqrt{\beta T/n}/s)$, smaller than the threshold in (2) by a factor $O(T/(s\sqrt H))$ for $T\sim s/L$. This comparison of scales applies whenever there is an admissible window.
* Tensor the massive control with **one** oscillator of energy $S^{-2}$. Its early log heat costs $O(\log S)$, but its late trace is asymptotic to $LS$. The previous perimeter upper gains another factor $O(1/S)$. This example has a continuous, strictly positive Gaussian interaction with exact quadratic crossings. It defeats any inference of the necessary perimeter lower just from early heat and those crossings. It has no claim to be the calibrated Wilson field.

## 5. Reassessment

The first attempt uses (1) on a fixed triple. Without a uniform area bound that estimate alone still admits the hidden coordinate. The second uses the common map (5) and pays the gradient of an average in (6). It permits a lower on only one class of repeated readings and the rate $\sqrt\beta H/T$ on the long window. It leaves open an estimate on the spatial action and the actual distribution of those three-row means. A concentrated distribution of a fixed scalar or a calculation of a single-link conditional cannot supply it. Test the perimeter first on balanced averages with the full time return factor kept. A violation only rules out that sufficient lower at the tested scale.

The window principle is from [KT28 §§1–2](kinetic28.md), where the law is stationary and the test uses conditional diffusion on the central slice. [KB27](kinetic27.md) used a radial clock and [SG34](score34.md) controlled projected gradients. Here the bridge is the ambient Gaussian to the average of both transported neighbors with a terminal reweighting, and the test is on the ordinary periodic law. Compare [Bo'az Klartag and Or Ordentlich, *The strong data processing inequality under the heat flow*, arXiv:2406.03427v1 §3 (57), (60), proof of Theorem 1.1, pp. 14–16](https://arxiv.org/pdf/2406.03427v1#page=14), [published 2025](https://doi.org/10.1109/TIT.2025.3548961). Their forward Gaussian posterior variance calculation motivates (4). We supply the cancellation against a backward weight here and use no external coercivity result. Main code and open PR searches for Wilson thermal flips and Wilson Gaussian bridge perimeter returned no hits. [Finite controls](heat114.py) and [output](HEAT114.txt) test normalization and the bridge, including a dropped terminal weight. The first runner used a wrong interval for the normalized sign flip. The corrected interval follows from the two hyperbolic sines in the covariance difference and the cosine chord bounds. The bridge test is symbolic, the path weights exact, and unit directions and oscillator checks use floating point. No numerical Wilson data, formal replay or independent verification.
