# WD38. How a neutral gap would constrain the actual Wilson windings

16 December 2026 UTC. Lead37, archeck38, wcheck38 and losscheck38, OpenAI GPT-6.3 Astra at max. Same-family working argument. Inputs are the normalized isotropic four-dimensional SU(2) Wilson model and the cited branch estimates. These statements use no empirical premise.

## 1. Separation in a physical interval

Use [CW36](charge36.md) with $\beta\ge10^4 n$, $n\ge4$, $R$ the stationary Perron transfer. Take $P=R^b$ for **any** positive integer $b$. Use $\Gamma$ of [AR38](artin38.md), $D$ the maximum of all seven first charged losses, $d^{\rm all}_9$ the ninth ordered loss of $P$ counting the constant first. For one axis let $f_i$ be its based straight winding half-trace, $F_i$ its average over parallel lines. Put
$$
 x=\beta n\Gamma/b,\qquad \delta=n/\beta,\qquad r=\mathbb E(1-|f_i|).
$$
For $x\ge1$ we obtain
$$
 \frac{D}{\Gamma}\le C e^{-c\sqrt x},\qquad
 (1-C/x)\Gamma\le d^{\rm all}_9\le\max(\Gamma,D),\qquad
 c\delta\le r\le C(\delta+x^{-1}).                               \tag{1}
$$
For $x\ge C_0$ with $C_0$ a sufficiently large absolute constant, the ninth loss is therefore between $(1-C/x)\Gamma$ and $\Gamma$. In the separated regime the same exponential estimate, with adjusted constants, holds for the probability that any winding sign changes between any two of the first $b\lceil1/\Gamma\rceil+1$ consecutive slices. The signs and their products approximate the corresponding first normalized eigenvectors up to orientation in second norm to exponential accuracy. The lower bound on loss applies after **every** wait on the complement of the exact first eight eigenvectors, whenever the ratio is defined.

If $ab\to\tau>0$ and $an=L\to\infty$, then $x\sim\beta L\Gamma/\tau$. Thus a positive uniform *neutral cutoff* loss would impose a very stringent upper bound on $D$. Conversely, a polynomial-sized lower bound on even one $d_\chi$ in $\beta L$ along such sequences forces $\Gamma\to0$. More quantitatively, with $y=b/(\beta n)$, $\Gamma\le C y\log^2(Cy/D)$ by (1), absorbing $x$ into the exponential and using CW36 (1) when $x\le1$. The unknown is a lower bound on $D$ with a tolerable exponent. Another test is $r/\delta\to\infty$, which forces $\Gamma/b\le C/(\beta n r)=o(1/n^2)$. For $x<1$ this implication follows directly. In each case a cutoff obstruction may disappear under local continuum matching.

**Proof of the first bound.** Write $q=1/32$ and $A_i=\{|F_i|\le q/2\}$, $B_i=\{|F_i|\ge q\}$. Both events are neutral and $\pi(B_i)\ge3/1024$ by CW36 (6). At $k=\lceil\sqrt x/\Gamma\rceil$, neutral mixing and CW36 (8) give
$$
 \pi(A_i)\pi(B_i)\le \Pr(A_i(0),B_i(bk))+e^{-k\Gamma}
 \le C e^{-c\beta n/(bk)}+e^{-k\Gamma}\le C e^{-c'\sqrt x}.
$$
Here the spatial average uses $V\le C/(\beta n)$ in that exponential estimate. At $j=\lceil1/\Gamma\rceil$ the same excursion estimate and the bound on $\pi(A_i)$ give the stated probability for all intermediate sign changes. Ties are null by absolute continuity of the finite Perron density and the nonzero analytic trace average. The three signs have an exactly uniform joint law by the center flips. Each sign product $h_\chi$ has the correct character, so
$$
 1-(1-d_\chi)^j\le1-\langle h_\chi,P^j h_\chi\rangle\le C e^{-c\sqrt x}.
$$
This gives the result at large $x$. Use $D/\Gamma\le513/x$ from CW36 (1) at bounded $x$. By ES36 (1) the loss for $P^j$ away from the first eigenvector in each such sector is at least $1-e^{-1/4}$, proving the eigenvector approximation. An arbitrarily small residual at lower energy can dominate a normalized late signal, which is why the all-wait assertion uses the exact eigendirections.

**Proof for the next loss.** Take a real unit charged $g\perp h_\chi$, write $h=h_\chi$, $t=\min_i|F_i|$, and choose nonnegative Lipschitz $\eta_0,\eta_1$ on $t$ with $\eta_0^2+\eta_1^2=1$, $\eta_0=1$ below $q/4$ and zero above $q/2$. A sine and cosine of a clipped linear interpolation suffice. Writing $\mathcal E(v)=\langle v,(I-P)v\rangle$, the exact difference
$$
 \sum_{\nu=0,1}\mathcal E(\eta_\nu g)-\mathcal E(g)
 =\tfrac12\mathbb E[g(X_0)g(X_b)\sum_\nu(\eta_\nu(X_0)-\eta_\nu(X_b))^2]
$$
is bounded in absolute value by $C b/(\beta n)$. Indeed integrate the **operator** excursion bound CW36 (8) against $2s\,ds$ for each squared increment. Replace $\eta_0g$ by its absolute value, lowering the energy. Replace $\eta_1g$ by $h\eta_1g$. The latter energy can increase by at most $C e^{-c\beta n/b}$ since a sign difference on that support requires some absolute increment at least $q/2$. Both replacements are neutral. Each mean has square at most $\pi(t\le q/2)$ by Cauchy, using $g\perp h$ for the second. Their squared norms sum to one. The neutral inequality therefore gives $\mathcal E(g)\ge(1-C/x)\Gamma$. Here $e^{-c\beta n/b}\le Cb/(\beta n)$. Apply min–max to each character. The first neutral excitation gives the other inequality when all seven lowest charged losses are below $\Gamma$. This proves the assertion about the ninth and all subsequent losses. Orthogonality to the sign products is used only in the variational comparison. The final uniform wait statement uses the spectral projection.

## 2. A quantitative test for concentration at the center

For the upper bound on $r$ refine CW36 (3) on ordinary circles of time period $u\ge n$. Extend each quaternion link $z$ off the unit sphere by $z(3-|z|^2)/2$ and conjugate for a reversed link. Values are unchanged on the sphere. The derivative there is orthogonal projection to the tangent space. For each link along the trace the scalar derivative has squared norm exactly $1-f_i^2$ since the other links act by orthogonal multiplication and the radial derivative of the unmodified linear functional is $f_i$. Higher derivatives are inexpensive. The squared Hilbert–Schmidt norms of the first three derivatives of the quaternion extension on the sphere are $3,18,72$, by differentiating the cubic, and the others vanish. With $s=3/\beta+9/\beta^2+12/\beta^3$, the nonempty derivative sum of [FK36 (3)](fock36.md) for one winding, averaged in the circle, is bounded by
$$
 A'_u=\delta\mathbb E_u(1-f_i^2)+n(9/\beta^2+12/\beta^3)+(1+s)^n-1-ns
 \le C\delta(r_u+\delta),\qquad r_u=\mathbb E_u(1-|f_i|).
$$
The last power expansion covers multiple differentiated links by multiplicativity of quaternion norm. The factorial denominators account for symmetric derivative indices. FK36 uses the average of the two endpoint costs by Cauchy. Nonempty derivatives on different parallel paths still cannot meet. Thus this same bound replaces $A$ in the transverse calculation CW36 (3)–(4) and $A/n^2$ becomes $A'_u/n^2$ for the one-step mean square change of $F_i$. Pass to the Perron limit at fixed cutoff and call the limiting bound $A'$. Neutral contraction on $|F_i|$, with $I-R^b\le b(I-R)$, now gives
$$
 \operatorname{Var}|f_i|\le (31/4+b/(n^2\Gamma))A'
 \le C(\delta+1/x)(r+\delta).                                    \tag{2}
$$

Let $m_0=\mathbb E|f_i|=\cos\theta$. The integer-spin character $U_{k-1}(f_i)$ for odd $k$ has nonnegative expectation by the character projector of CW36 §3 with dimension $k$ in place of three, or by AN38 (2) on even sides. Explicitly the integral over the wrap gauges with the character projects onto the corresponding type at the base vertex and singlets elsewhere divided by $k$, against a positive transfer power. Since the character is even it has the same expectation at $|f_i|$. In particular $m_0\ge\mathbb E f_i^2\ge1/4$. If $\theta>0$, choose the nearest odd $k$ to $3\pi/(2\theta)$. Then $\sin(k\theta)\le-\cos\theta\le-1/4$, $k\sin\theta\le2\pi$, and $k^2\le C/r$. The value at $m_0$ of $U_{k-1}/k$ is thus at most $-1/(8\pi)$. This polynomial has derivative bounded by $k^2$ on $[-1,1]$ by its average of cosines in the angle variable and $|\sin(l\theta)|\le l|\sin\theta|$. Comparing to its nonnegative expectation forces $r^2\le C\operatorname{Var}|f_i|$. This and (2) prove the upper bound, including $r=0$ trivially.

For the lower bound, condition on the neighboring time slices and all other links in the slice. No face contains two links on the straight winding, so these $n$ links are conditionally independent. Each spin-one multiplier has norm at most $q_0^2$ with $q_0=4\beta/(4\beta+1)$ by [SC35 §3](contraction35.md). Taking the trace of the product gives $\mathbb E(4f_i^2-1)\le3q_0^{2n}$, hence $r\ge(3/8)(1-q_0^{2n})\ge c\delta$.

On the [CE37](coexist37.md) sequence $\delta\to0$. If also $x\to\infty$, the three limiting windings have modulus one, by (1) and the transverse approximation. They are static by CE37. By the exact flip symmetry their joint law conditional on the entire neutral local algebra is the uniform law. In this case the extension of [AN38](anchors38.md) is **exactly** eight orthogonal copies of the local Hilbert space and its time evolution, even without a simple local vacuum. Indeed every winding polynomial then reduces to a sum of the eight products. Failure of this factorization would force bounded $x$ on a subsequence. This conditional conclusion concerns a nonlocal extension chosen in the construction.

## 3. Arbitrary observation times of the actual signs

For $x$ sufficiently large there is one stationary continuous-time random walk on the eight labels, with possibly unequal nonnegative rates, such that the total variation distance of any $M$-point stationary sign record from that walk at the same times is at most
$$
                       C M e^{-c\sqrt x}.                         \tag{3}
$$
Take any integer times in units of $b$ steps, of arbitrary separations. Use the lower rates in AR38 (4). For each character their total loss rate $\ell_\chi$ differs from $d_\chi$ by at most $C d_\chi\epsilon\log(e/\epsilon)$, $\epsilon=D/\Gamma$. The function $t\log(e/t)$ is increasing on $[0,1]$. Thus uniformly in integers $j\ge0$,
$$
 |(1-d_\chi)^j-e^{-j\ell_\chi}|\le C\epsilon\log(e/\epsilon)
$$
by comparing exponents relatively and maximizing $s e^{-s/2}$. The trivial character is exact. The eigenvector approximation in §1 and contraction bound $\|P^j h_\chi-e^{-j\ell_\chi}h_\chi\|_1$ by $Ce^{-c'\sqrt x}$ uniformly. Fourier inversion over eight labels gives the same order for the expected variation of each next-label law conditional on the full present slice from the walk transition out of its current label. Passing to the observed history reduces this error by conditional averaging. Telescope the successive conditional laws with the true history first and the walk thereafter. The true history is stationary, so no conditioning penalty remains after averaging. This proves (3), with no claim of a path-space approximation, uniform relative errors for rare histories or a positive gap of that walk. Repetitions on one Wilson path see correlated labels.

The gapped and gapless neutral factors in [AR38 §3](artin38.md) can have identical sign dynamics. For example take their common sign rate exponentially small in a free parameter and the gapless comparison energy inverse polynomial in it. Both then have perfectly Markov sign records and marked separation. They are controls for the inference, without the plaquette interaction. Thus (1) and (3) still require a genuine neutral estimate, or a lower bound on a winding loss or deficit contradicting the necessary conditions. [Finite tests](wind38.py) and [log](WIND38.txt) check derivative costs, character choice, time uniformity and normalization. No cutoff simulation.
