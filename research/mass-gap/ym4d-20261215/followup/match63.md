# MA63. A uniform infrared bound and a simple vacuum for normalized Wilson readings

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-match63. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/8bcde9fa). Same-family working proof, self-check only. No framework axiom, empirical input, independent verification or formal standing.

The pressure premise of [MA62 (6)](match62.md) and the last crossing of [MA57](match57.md) can both be dropped for simplicity on the completion below. At fixed cutoff take **one jointly translation-ergodic law with all the reflection tests**. No ergodicity after refinement is assumed. The argument gives a power two at low energy, consistent with a gapless theory.

## 1. Claim

Use pure isotropic Wilson SU(2) in four dimensions, probability Haar, exponent $\beta$ times the sum of plaquette half traces, $0<\beta<\infty$. Use the volume-first law of [MA54 §§1–4](match54.md) with its final ergodic selection at each cutoff. I import existence, stationarity, the reflection symmetries, positive axial transfers and the six swap tests there, hence [MA53 (2)](match53.md) for every ordered pair of distinct axes. These remain proof inputs. In particular this argument does not transfer the swaps to a finite stationary cube.

Take a centered complex local gauge-invariant reading $F$ of finite raw second norm $b$, with link endpoints in a box of widths at most an even integer $w\ge2$. Write $\mu_F$ for its **raw** translation spectral measure at stride $w$ in all four coordinates, with principal angles $q=(q_0,\ldots,q_3)$ and Fourier coefficients $\langle F,\tau_{wn}F\rangle_{\rm raw}$. Write $dq$ for probability Haar in the appropriate dimension. With an absolute constant,
$$
       d\mu_F(q)\le \frac{C b^2}{\max_j \sin^2(q_j/2)}\,dq .        \tag{1}
$$
For $F$ in the future, write $[F]$ for its reflected vector, $R$ for the normalized positive time transfer, $R[1]=[1]$, and $e=-\log R$, allowing $+\infty$. Then for lattice energy $h\ge0$ and integer $n\ge0$,
$$
 \|1_{[0,h]}(e)[F]\|^2\le C b^2\min(1,(wh)^2),\qquad
 \langle[F],R^n[F]\rangle\le C b^2(1+n/w)^{-2}.                    \tag{2}
$$
There is no cutoff-dependent amplitude factor. In particular $F$ can be a centered indicator divided by its standard deviation at arbitrarily small probability.

## 2. Conditional Fourier laws

Translate the support into $[0,w]^4$. For (1) split into simultaneous parities of the four commuting reflections $J_j=\tau_{we_j}\theta_j$ at the midplanes, where $\theta_j$ reflects coordinate $j$ about zero. These are linear unitary involutions in raw space. They preserve the box, centering and gauge invariance. The sixteen pieces are orthogonal. It suffices to prove (1) on each piece. Indeed the spectral projection of any set invariant under all coordinate sign changes commutes with these reflections, so masses add on these sets. For an arbitrary set use its union under the sixteen signs, at most multiplying the bound by sixteen. Alternatively Cauchy on the sixteen projected vectors gives the same loss.

Fix one parity piece, again called $F$, and one axis $j$ with $J_j F=sF$, $s=\pm1$. Denote the other coarse angles by $p$ and the raw marginal there by $\sigma$. Disintegrate $\mu_F=\sigma(dp)\,\kappa_p(dq_j)$. In the reflected space for axis $j$ let the positive joint spectral measure of $[F]_j$ for $\lambda=R_j^w$ and the three coarse tangential translations be $\sigma(dp)\,\nu_p(d\lambda)$. Here $\nu_p$ has mass at most one. Indeed the reflected norm of any trigonometric polynomial in these three translations applied to $F$ is at most its raw norm. Approximation of square roots of continuous nonnegative functions proves the marginal domination. All these statements extend from bounded readings by raw norm approximation.

For almost every $p$ and all integers $n\ge1$,
$$
   \int e^{inq_j}\,d\kappa_p=s\int \lambda^{n-1}\,d\nu_p,
   \qquad
   |\sin(p_k/2)|\le \sinh\big((-\log\lambda)/2\big)\quad(k\ne j)       \tag{3}
$$
on the indicated conditional transfer support, with the second bound automatic at zero eigenvalue. The first identity follows on testing all tangential translates since $\theta_j F=s\tau_{-we_j} F$. The reflected shift is $(n-1)w$, including zero at $n=1$. For the second, if $a_k$ is the one-step momentum and $E$ the one-step energy in axis $j$, then $|\sin(wa_k/2)|\le w|\sin(a_k/2)|\le w\sinh(E/2)\le\sinh(wE/2)$ by MA53. No change of half-space or locality is involved.

Off $q_j=0$, $\kappa_p$ therefore has density
$$
 f_p(q)=1+2s\int\frac{\cos q-\lambda}{D_\lambda(q)}\,d\nu_p,
 \qquad D_\lambda(q)=1-2\lambda\cos q+\lambda^2.                         \tag{4}
$$
Multiply the coefficients by $r^{|n|}$, $0<r<1$, and sum the geometric series. These Poisson smoothings converge weakly to the measure, and their densities converge locally uniformly away from zero by (3). In particular (4) is nonnegative there. If some $p_k$ belongs to $I=[\pi/2,2\pi/3]$, (3) gives $\lambda\le2-\sqrt3$, so convergence is uniform everywhere and $f_p\le 1+2/(1-(2-\sqrt3))=2+\sqrt3$. This assertion includes absence of any singular part on such a fiber.

For all $u\in I$ and $0<|q|\le\pi$ we have
$$
                   f_p(q)\le\frac{4}{\sin^2(q/2)} f_p(u).               \tag{5}
$$
For $s=-1$, $f_p(u)\ge1$ and $f_p(q)\le3$ since the fraction in (4) increases with $\cos q$ and has minimum $-1/(1+\lambda)$. For $s=1$ subtract the nonnegative $f_p(\pi)$. The remainder is
$$
       2\int\frac{(1-\lambda)(1+\cos q)}
                   {(1+\lambda) D_\lambda(q)}\,d\nu_p .
$$
Use $1+\cos u\ge1/2$ and $D_\lambda(u)\le(1+\lambda)^2\le D_\lambda(q)/\sin^2(q/2)$. This comparison uses a full cell stride. An arbitrary shorter stride would have uncontrolled overlapping coefficients in (3).

## 3. Passing through one large coordinate

For any $j$, the measure of the other three coordinates with $q_j\in I$ obeys
$$
       \mu_F\{q_j\in I,\ p\in dp\}\le (2+\sqrt3)^3 b^2\,dp.          \tag{6}
$$
Indeed test a product of three intervals. Condition on all but the first of these coordinates and apply the uniform part of (4), **using the transfer in that coordinate**. Remove its interval at cost $2+\sqrt3$ times its Haar length. Repeat on the original measure with one fewer restriction and then once more. Throughout, the large coordinate $q_j\in I$ stays fixed as a restriction. Rectangles give the measure bound by finite disjoint unions and approximation.

Integrate (5) over $u\in I$, of Haar length $1/12$. On $q_j\ne0$, (6) gives the joint bound $48(2+\sqrt3)^3 b^2\,dq/\sin^2(q_j/2)$. Use the largest absolute coordinate, breaking ties in order. Only the common origin remains. A raw one-step axis autocorrelation has a limit as its integer shift tends to infinity. Indeed for shifts $n\ge w$ it is a reflected pairing of the reversed and original readings with $R_j^{n-w}$ between them, and positive transfer powers converge strongly. Modulated Cesàro averaging therefore excludes every nonzero point frequency of that one-step axis. The coarse common origin comes only from the one-step common origin or finitely many such aliases. Joint ergodicity and centering remove the former. This proves (1).

Integrate (1) over time angle to get tangential density at most $C b^2/\max_k |p_k|$, since $|\sin(q/2)|\ge |q|/\pi$ on the principal interval. For the original future reading the tangential reflected marginal is dominated by this same raw marginal by the polynomial test above, without any parity decomposition. The initial translation for (1) has no effect on the raw marginal. On $e\le h$ and $wh\le1$, the cone gives $\max_k |p_k|\le Cwh$. Integrating the three-dimensional bound proves the first part of (2). For $n>0$ integrate the distribution function against $n e^{-nh}dh$ and also use raw contraction. This gives the second part, including $n=0$ by raw contraction.

## 4. What is matched

Let the inverse spacing $m\to\infty$ and choose the above volume-first laws at arbitrary couplings. Include 1 and the local future gauge-invariant families with uniformly bounded raw second norms, support in a fixed physical box and time buffer bounded below by a positive physical number. These bounds may differ between families. Include products whenever they satisfy the same requirements. Use one free ultralimit for all means and translated reflected Gram entries. Equivalently for a prescribed countable system take a common subsequence on the rational space and forward time shifts and complete that system. A statement about a countable system concerns its own closed span. The all-family space may be nonseparable.

For precision, quotient by zero limiting squared norm before completing. At cutoff, above physical energy $K$, each family's squared norm costs at most $b^2 e^{-c K}$ by its time buffer, with $b$ now a uniform bound. Below $K$, each one-step momentum is at most $2K/m$ in absolute value for large $m$ by MA53. Thus rounding any fixed shift has vanishing norm cost. Spatial translations and the forward semigroup descend, extend strongly continuously and satisfy the group and semigroup laws. The positive self-adjoint semigroup has nonnegative generator $H$. This argument translates each product as a whole. Independently shifted factors require their own entries or raw continuity.

For any centered generator of support width $\le Wm$ and fixed $T>0$, (2) gives
$$
          \langle v,e^{-TH}v\rangle\le C b^2 (1+T/W)^{-2}.             \tag{7}
$$
Take $T\to\infty$ after refinement. Each such generator has zero projection onto the kernel, so by density the time vacuum is **simple on the whole indicated completion**. The same vanishing holds along any diverging physical waiting times before the limit, in absolute norm. This does not permit division by a vanishing norm. At fixed support the conclusion includes rare normalized events, with no uniform square-tail premise.

On the earlier [MA53 §3](match53.md) packet inputs alone in addition to the reflection hypotheses, its first dyadic predecessor gives a nontrivial example, with $c\beta^{1/4}/\log(2+\beta)\le m\le C(1+\beta)$. Its bounded filtered packets are centered by the differences and have a strictly positive limiting lower norm at every fixed finer dyadic. Alternatively a positive buffered centered norm for any one bounded witness suffices. A small fixed forward spacetime box average retains positive norm by the same band and buffer estimate. Its raw translates differ in supremum by at most a constant times the translated boundary fraction, so the bounded averaged witnesses, translates, reflections and products have a joint continuous raw subsequential law by compactness on rational shifts and this modulus. Averaging at widths tending to zero approximates each bounded buffered vector in reflected norm. This does not place all rare normalized vectors in the bounded algebra or identify a continuum Yang–Mills field.

In [TT62 (1)](tensor62.md) both returns now vanish by (2) for bounded physical supports. In [AR60 (1)](array60.md) the spatial price $A$ is $O((1+u/m)^{-2})$. In [CR62 §3](critic62.md), (7) supplies simplicity when its other assumptions give the compact positive-band exclusion. All these implications keep the original heat, amplitude, size and order requirements. Neither logarithmic bare running with a nonzero matched field nor a positive edge follows.

**Controls and decision.** A shared static sign contributes an atom at the common origin. Fixed-cutoff ergodicity is indispensable here. A normalized local bit of physical rate $g\downarrow0$ and fixed positive overlap would violate (7) at times of order $1/g$, regardless of its raw probability. A hidden mode of squared weight $g^2$ at rate $g$ can meet the power bound while dominating after a sufficiently long wait. Already the free massless scalar has raw lattice density proportional to $1/\sum_j\sin^2(q_j/2)$ at unit stride. Its positive transfer rate at spatial momentum $p$ satisfies $\sinh^2(E/2)=\sum_j\sin^2(p_j/2)$ by the geometric series for the time Fourier transform. Thus the singularity order is consistent with a massless pole. Test thermal decay at a surviving calibration, retaining unrestricted late waits.

**Reading and verification.** Compared MA53–54, [MA57](match57.md), [MA62](match62.md), [GA30](activation30.md), [CI62](circle62.md), and the prior searches in the [round 62 record](sources62.md). For an outside test of scale selection, Hong Wang and Joshua Zahl, [Lemma 7.8, proof (7.3)–(7.4) and Remark 7.9, pp. 63–64](https://arxiv.org/pdf/2502.17655#page=63), maximize a weighted direction count, remove enlarged balls and retain disjoint comparable scales. The mechanism needs control on a whole rescaled cap. In (1) a nonzero-frequency cap of radius $r$ centered at distance $d\ge2r$ from zero costs at most $C b^2 r^4/d^2$, while a cap at zero costs $C b^2 r^2$ by integration. Dyadic shell counts can therefore saturate the power two at every scale on the free control. Selecting a scale from this bound cannot give an energy hole. No Kakeya theorem is assumed.

[Finite self-check](match63.py) and [output](MATCH63.txt) test parity, stride, cone, conditional comparison, spatial marginal powers and hidden rates. Neither these checks nor the present derivation verify the imported reflection construction independently.
