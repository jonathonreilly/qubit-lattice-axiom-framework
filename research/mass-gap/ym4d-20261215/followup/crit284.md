# CQ284. A sharp one-unit loss and identical tails with and without a gap

30 December 2026 UTC. Working deduction on [OV283](overlap283.md), including its [BC280 §3](binary280.md) all-family inputs for Wilson. [Finite controls](crit284.py). Same family, separate contexts. No empirical input or independent review.

## 1. No logarithmic enlargement

Count physical units in $2\lceil m/2\rceil$ steps at inverse spacing $m$ as in OV283. Let $T\ge1$ be an integer. Assume a positive centered edge $g$, allowing infinity, and put $q=e^{-g}$. For any real centered raw unit reading in a fixed physical spatial box and times $[0,T]$, let $c_j$ be its limiting raw correlation at lag $j$. Then
$$
 c_1\le\cos\theta,\qquad
 (T+1)\theta+2\arctan\left(\frac{1+q}{1-q}\tan(\theta/2)\right)=\pi,
 \quad 0<\theta<\pi .                                                  \tag{1}
$$
The left side of the equation increases strictly from zero. In particular
$$
 V_r\ge 1-\cos\theta
 =\frac{\pi^2}{2(T+1+(1+q)/(1-q))^2}+O_q(T^{-4}),\qquad T=2r .
$$
Expand the arctangent at zero. This replaces [OV283 (4)](overlap283.md)'s logarithmic cutoff by a bounded shift. The same argument applies in ordinary reflection-positive reconstructions with the indicated positive spectral representation.

Split the reading under time reversal about $T/2$. The two cross terms cancel in every autocorrelation by reversal and stationarity. For a component of parity $\sigma=\pm1$ we have
$$
 c_{T+j}=\sigma\int_{[0,q]} x^j\,d\nu(x),\qquad j\ge0,                    \tag{2}
$$
using its own correlations without renormalizing. Indeed before the limit reflection at the touching faces gives the moments of the positive transfer across one physical unit, with mass at most the raw squared norm. Take the weak ultralimit on $[0,1]$. For $j\ge1$ the absolute value is at most $c_0 q^j$ by inserting arbitrarily small physical buffers as in OV283. Thus the measure is supported as claimed, retaining any atom at zero. The Fourier series $C(t)=\sum_{j\in\mathbb Z}c_j e^{ijt}$ is absolutely convergent and nonnegative by stationarity and Fejér summation.

Set $N=T+1$. For positive parity take $B(z)=z^N(z-q)/(1-qz)$ and $A=\cos\theta$. For negative parity take $B(z)=z^N$ and $A=\cos(\pi/N)$. Use the probability $\rho$ placing mass $1/|B'(\zeta)|$ at each root $B(\zeta)=-1$. Indeed the boundary argument increases strictly, with derivative $N+(1-q^2)/|e^{it}-q|^2$ or $N$, so all roots are simple on the circle and $\cos t\le A$ there. The first positive root in the former case gives (1) by the half-angle formula. Partial fractions give
$$
 \int \frac{\zeta+z}{\zeta-z}\,d\rho(\zeta)=\frac{1-B(z)}{1+B(z)} .
$$
The residues agree by the argument derivative. The remaining constant vanishes by adding the values at zero and infinity, giving also total mass one. Thus $d_j=\int\cos(jt)\,d\rho(e^{it})$ vanish for $1\le j<N$ and
$$
 \sum_{j\ge N}d_j x^{j-N}=
 \begin{cases}(q-x)/(1-qx+x^N(x-q)) & \sigma=+1,\\
 -1/(1+x^N) & \sigma=-1 .
 \end{cases}
$$
These series have sign $\sigma$ or vanish on $[0,q]$. Integrating $(A-\cos t)C(t)$ against $\rho$ gives
$$
 0\le A c_0-c_1-\sigma\int(1-2Ax+x^2)
           \left(\sum_{j\ge N}d_j x^{j-N}\right)d\nu(x)
 \le A c_0-c_1.
$$
The odd bound is stronger. Adding proves (1).

**Sharpness.** For a stationary sign refreshing from a fair marginal with probability $1-q$ per step, the covariance matrix at times $0,\ldots,T$ is $C_{ij}=q^{|i-j|}$. The symmetric one-shift matrix is $D_{ij}=(q^{|i-j-1|}+q^{|i-j+1|})/2$. Then $D=JC$ for path half-adjacency $J$ with additional diagonal $q/2$ at both ends. The vector $v_j=\cos((j-T/2)\theta)$ satisfies $Jv=\cos\theta\,v$ by (1), equivalently $v_{-1}=qv_0$ and $v_{T+1}=qv_T$. Thus $v^t Dv/v^t Cv=\cos\theta$. The same weights work for covariance $e^{-g|t|}$ sampled at unit stride.

## 2. The converse fails even with the full sequence of eventual values

Use ordinary four-dimensional Gaussian reconstructions, with $V_r$ defined by all centered raw unit readings of the observed fields in $[0,2r]\times[-r,r]^3$. Let $X$ be a free real scalar of mass $a=1/32$. Independently observe one real generalized free field $Y$ with Fourier covariance
$$
 K(\omega,p)=\int K_\lambda(\omega)\,d\gamma(m),\quad
 K_\lambda=(\omega^2+\lambda^2)^{-1},\quad
 \lambda=\sqrt{|p|^2+m^2},\quad d\gamma=\delta_1+1_{(0,1)}m^6\,dm .
$$
Only the single summed field $Y$ is observable in its component. The theories with observables $X$ and $(X,Y)$ have simple vacua, with respective centered edges $a$ and zero, but
$$
                 \boxed{\,V_r(X,Y)=V_r(X)\quad\text{eventually}.\,}     \tag{3}
$$

Here the Fourier convention uses $d\omega/(2\pi)$, giving the temporal kernel $e^{-\lambda|t|}/(2\lambda)$. Reflection of a future smear gives the squared norm of its time Laplace transform at $\lambda$ in $d\gamma(m)\,d^3p/((2\pi)^3\,2\lambda)$. Translation acts there by $e^{-t\lambda}$. The same holds at mass $a$ for $X$. For Wick products the reflected inner product is the sum over bijections of products of these pairings, by the Gaussian exponential formula. Thus the reconstructed closure embeds in symmetric tensors with energies sums of the one-particle energies. Wick polynomials are total by finite-dimensional Gaussian polynomial density and cylinder approximation, and raw approximation passes by reflected contraction. Constants alone have zero energy. A nonnegative smooth future time smear and spatial smear of nonzero integral have positive weight arbitrarily close to the respective edges by continuity near $p=0$. This gives the stated edges without requiring separate access to each mass. These are Euclidean invariant, reflection-positive controls. No Wilson DLR conditioning, sufficiency of boundary links, or identification with an all-family Wilson mesh limit is asserted. In particular the summed field has no ordinary slice Markov property. For $t>0$ at each spatial momentum the temporal kernel at $2t$ strictly exceeds its square at $t$ divided by its value at zero, by strict Cauchy over the masses. Conditioning on the complete time-zero Gaussian slice therefore leaves a nonzero past-future covariance.

### A uniform bound even on nonlinear uses of the gapless component

For $T=2r$ set
$$
 u_T=1-\cos(\pi/(T+33)),\qquad L_T=u_T/(1+28u_T).
$$
Every complex linear reading of $Y$ supported in times $[0,T]$, with unrestricted space, has modulus of one-unit correlation at most $1-L_T$ times its squared norm. To prove it fix any phase $\phi$ and set $t=\omega+\phi$, $w=1-\cos t$, $b=\sin\phi/[2(\cosh\lambda-\cos\phi)]$. Replace $K_\lambda$ by
$$
 K'_\lambda=K_\lambda
 \frac{\cosh\lambda-\cos\omega}{\cosh\lambda-\cos\phi}(1+b\sin t)^2.
$$
The first numerator kills the temporal kernel outside $[-1,1]$ by the exponential formula. Thus the new kernel vanishes outside $[-3,3]$. For $d=\cos\phi/(\cosh\lambda-\cos\phi)$ the ratio minus one equals
$$
 d w(1+b\sin t)^2-(3+2b\sin t)b^2\sin^2 t.
$$
We have $|d|\le2/m^2$, $|b|\le1/(2\sinh\lambda)\le1/(2m)$ by $(\cosh\lambda\cos\phi-1)^2\ge0$. Hence its modulus is at most $7w/m^4$ by $\sin^2t\le2w$ and $m\le1$. Since $K_\lambda/K\le m^{-2}$, the averaged $K'=\int K'_\lambda\,d\gamma$ satisfies $|K'-K|\le14wK$.

Now $K_*=(1-w/2)^{28}K'$ has temporal range at most 31 and
$$
          0\le K_*\le K,\qquad K-K_*\le28wK .                           \tag{4}
$$
Use $(1-w/2)^{28}\le e^{-14w}$ and $1-(1-w/2)^{28}\le14w$. The integer-lag correlation of a smear $f$ in this reference vanishes beyond $T+31$. By the Fejér bound in OV283, the first coefficient in modulus is at most $1-u_T$ times the zeroth. With frequency integration understood, this gives
$$
 \int wK|\widehat f|^2\ge\int wK_*|\widehat f|^2
 \ge u_T\int K_*|\widehat f|^2
 \ge u_T\int(1-28w)K|\widehat f|^2.
$$
Rearranging, varying the phase and passing to the closure proves the modulus claim. All estimates are uniform in spatial momentum.

For raw Gaussian readings decompose by Wick degrees in $X,Y$. Each degree pair is invariant under the full shift and different pairs are orthogonal even at a lag. In a term with positive $Y$ degree, distinguish one $Y$ tensor factor. For finite tensor sums fix the remaining Fourier variables. The first factor is then a complex linear combination of local $Y$ smears. Apply the modulus bound, multiply by the other unit phases, and integrate by the triangle inequality. The tensor norm and shift pairing are precisely these integrals up to the same factorials by Wick's rule. Symmetrization within each field preserves the available smears. Density extends this bound to all terms involving $Y$, so arbitrary nonlinear readings in their sum cost at least $L_T$ in one-unit loss.

### The massive field already does strictly better

Take a smooth real spatial smear $\varphi$ of unit second norm supported in $(-1,1)^3$, scaled to $r^{-3/2}\varphi(x/r)$. Its temporal spectral density for $X$ lies between $(1-C_a/r^2)K_a$ and $K_a$, uniformly in frequency. Indeed use $1/(1+s)\ge1-s$ with $s=|p|^2/(\omega^2+a^2)$ and integrate the squared Fourier transform. The same comparison holds for any linear combination of its time samples, both for variance and for the half squared shift difference. Samples at the endpoints are obtained by inward approximation by temporal smears since the covariance is continuous.

Use the weights $v$ above with $q=e^{-a}$. For this reading the loss is at most
$$
 \frac{1-\cos\theta}{1-C_a/r^2}
 =\frac{\pi^2}{2(T+1+\coth(a/2))^2}+O_a(T^{-4})
 < L_T=\frac{\pi^2}{2(T+33)^2}+O(T^{-4})
$$
eventually since $1+\coth(a/2)>33$. Terms involving $Y$ therefore cannot lower the infimum. This proves (3). By (1) for $X$, both theories even have the same displayed expansion through order $T^{-3}$. The obstruction concerns the entire tail of the one-unit test, leaving the growing-stride test in OV283 intact.

## 3. A growing stride in a much longer box

On the Wilson inputs let $h\to\infty$ through integers, integer $k=k(h)\ge1$, $\log k=o(h)$, and $w=\lfloor\sqrt h\rfloor$. Use the supremum $M_s$ of [OV283 (1)](overlap283.md) with time interval $[0,kh+w]$ and unchanged spatial box, taking the mesh limit first. Set $N=k+2$, $\alpha=\pi/N$. Then
$$
 M_s\ge\cos\alpha,\qquad
 -h^{-1}\log(M_s-\cos\alpha)\longrightarrow
 \begin{cases}g&s=+1,\\ g_+&s=-1.\end{cases}                           \tag{5}
$$
In particular $k$ can grow like $\lfloor e^{\sqrt h}\rfloor$. The exact baseline is attained by combining the first $k+1$ translates of the OV283 orthogonal residual with weights $s^j v_j$, $v_j=\sin((j+1)\alpha)$, $0\le j\le k$.

For positive relevant edge $b$, use the limiting correlations of $S=s\tau_h$ on a near optimizer. For $s=-1$ remove the full invariant projection first as in OV283, which can only increase the signed first coefficient and leaves zeroth coefficient at most one. At lags $j\ge N-1$ the modulus is at most $e^{-b((j-k)h-w)}$ by reflected Cauchy. Apply the quadrature of §1 with $B=z^N$ and $A=\cos\alpha$ to the resulting nonnegative Fourier series. Only indices $j\ge N-1$ enter the error, since $d_j$ vanishes up to $N-1$. Their total charge is at most $4e^{-b(h-w)}/(1-e^{-bh})$, zero at infinity. At $b=0$ the trivial upper suffices.

Conversely for any finite $E>b$ take the fixed raw unit reading $z$ of parity $s$ in OV283's lower proof. For $\ell\ge1$ its correlations under $S^\ell$ are $\int (sx)^{\ell-1}\,d\nu_h(x)$ by reflection, with $x=e^{-hH}$ in spectral notation. The measure has mass at least $c_E e^{-Eh}$, on $x\le e^{-h\epsilon}$ for some fixed $\epsilon>0$ when $s=-1$ (only this much mass needs the restriction). Put $F=\sum_{j=0}^k v_j S^j z$. Applying the path half-adjacency to the weights leaves two equal boundary contributions. Explicitly,
$$
 \langle F,S F\rangle-\cos\alpha\,\|F\|^2
 =v_k\int\sum_{\ell=1}^{N-1}\sin(\ell\alpha)(s x)^{\ell-1}\,d\nu_h
 =\sin^2\alpha\int\frac{1+(sx)^N}{1-2sx\cos\alpha+x^2}\,d\nu_h .
$$
The geometric sum follows by taking imaginary parts. The integrand is nonnegative everywhere and at least $1/8$ on the stated mass eventually. Divide by $\|F\|^2\le(k+1)^2$ to get an excess at least $c'_E N^{-4}e^{-Eh}$. This proves (5), including zero edge.

## Sources and decision

For Clark's discrete measure compare Isabelle Chalendar, Pamela Gorkin, Jonathan R. Partington and William T. Ross, [§2, (2.4)–(2.5)](https://eprints.whiterose.ac.uk/id/eprint/116652/1/Clark_Measure_version_6.pdf#page=4). Section 1 derives the identity directly from residues and uses the sign on an entire spectral interval. For the generalized free field comparison see Michael Dütsch and Karl-Henning Rehren, [§2.1, (2.9)–(2.11)](https://arxiv.org/pdf/math-ph/0209035#page=6), on mass superposition. The Euclidean reconstruction and loss estimates here follow from the specified covariance. Compare Ivan Nourdin, Giovanni Peccati and Xiaochuan Yang, [Theorem 6 and §5, Proposition 9](https://arxiv.org/pdf/1812.08838#page=14), for Hermite expansion in Gaussian maximal correlation. Two distinct readings can correlate perfectly on an overlap. The phase-uniform estimate above concerns the same translated reading. Default code and open PR searches for Clark measure, Blaschke quadrature and Fejer extremal gave no hits. Generalized free gapless and one-unit massless gave no code hits and unrelated consolidation PRs.

**Decision.** Retain the simplicity test in OV283 (3) and the growing-stride excess (5). The exact eventual one-unit curve alone cannot decide an edge in the indicated reflection-positive class. No Wilson lower on the loss, interacting total identification, simple unselected Wilson vacuum or physical Wilson gap has been obtained.
