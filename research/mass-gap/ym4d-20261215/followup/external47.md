# EX47. The information left about the two neighboring slices

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, external47. Same-family working argument at [57925d18](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/57925d18f5440fff1637650734928eddab477dcb). No empirical premise or independent verification.

## 1. A heat difference pays for conditional information

Use [L29 §1](lift29.md) on the supplied isotropic pure four-dimensional Wilson SU(2) lattice, probability Haar, half trace, even spatial side $n\ge4$, $\beta\ge1$. Use the physical Perron normalization and the flat-neutral projection in every kernel. Write $K_l$ for the $l$-step kernel relative to the ordinary stationary $\pi$ with independent orbit lifts and $h_l=\log H_l$ for log heat including the vacuum. At each even $j=2s\ge4$ take the true circle $W_0,\ldots,W_{j-1}$ with density $\prod_i K_1(W_i,W_{i+1})/H_j$ against $\pi^j$ cyclically. Set $X=W_0$, $Y=W_s$, $Z=(W_{-1},W_1)$. In particular $(X,Y)$ has L29's squared-kernel law. Define
$$
 B_j=I(Z;Y\mid X),\qquad V_j=I(Z;Y),\qquad b_j=B_j/V_j .
$$
Omit trivial rank one. Then
$$
 \boxed{\quad B_j\le 2(h_{j-2}-h_j),\qquad
 h_j\le\left(1-\frac{b_j}{2-b_j}\right)h_{j-2}.\quad}                                      \tag{1}
$$
The first estimate bounds the **sum** of conditional prices for any successive partition of the neighboring slices, including all earlier reveals and the entire central slice. It also pays for a discrepancy from stationary dynamics below. The second turns a lower estimate on retained conditional information into a heat upper. Neither needs a comparison of the circle marginal with $\pi$.

**Proof.** Put $a_l=E\log K_{j-l}(W_0,W_l)$ for $0\le l\le j-1$. The law of the first $l+1$ consecutive slices relative to the ordinary stationary Markov path with the projected transitions has likelihood $K_{j-l}(W_0,W_l)/H_j$. Thus $d_l=a_l-a_{l-1}$ is the mean divergence of the next conditional transition from $K_1(W_{l-1},\cdot)\pi$. These differences increase. Removing the earliest condition decreases this divergence by convexity and leaves $d_{l-1}$ by cyclic stationarity. Equivalently the difference is a conditional mutual information. By reflection and the Markov property along the arc,
$$
 d_{s+1}=I(W_1;Y\mid X)+E D(\mathcal L(W_1\mid X)\Vert K_1(X,\cdot)\pi).
$$
Indeed start at $Y$ and travel $s$ steps through $W_{-1}$ to $X$, then take **one more** step to $W_1$. The remaining bridge to $Y$ has length $s-1$ and the last transition depends only on $X,Y$. The two neighbors are iid given $X,Y$, so $B_j=2I(W_1;Y\mid X)-I(W_{-1};W_1\mid X)$. The law $Q$ of $(W_0,W_{s-1})$ has density $K_{s-1} K_{s+1}/H_j$ against $\pi^2$. Relative entropy against the squared shorter kernel gives
$$
 0\le D(Q\Vert K_{s-1}^2\pi^2/H_{j-2})
    = h_{j-2}-h_j-(a_{s+1}-a_{s-1}).
$$
Here $K_{s-1}^2$ denotes a pointwise square. Consequently $B_j\le 2d_{s+1}\le 2(d_s+d_{s+1})\le 2(h_{j-2}-h_j)$. Finally $Y$ and $X$ are conditionally independent given $Z$, so $V_j-B_j=I(X;Y)\ge h_j$ by [L29 (5)](lift29.md). Use $(1-b_j) B_j=b_j I(X;Y)$ and rearrange for (1).

For any $1\le l<s$ the same conclusion holds replacing $Z$ by $(W_{-l},W_l)$ and $j-2$ by $j-2l$. Indeed record these three points with the center and $Y$. Their four successive arc lengths are $l,s-l,s-l,l$. The analogue of $d_{s+1}$ is the divergence for the length-$l$ transition from $X$ given $Y$ against $K_l(X,\cdot)\pi$. Its likelihood ratio is $K_{s-l}(W_l,Y)/K_s(X,Y)$, so its cost is $a_{s+l}-a_s$. This is at most $a_{s+l}-a_{s-l}$ by nonnegativity of the $d$'s, and the squared shorter kernel comparison applies with $s-l$. The precision argument below is unchanged by integrating all intermediate slices after the two incident crossings have been expanded.

One cannot simply replace $B_j$ by the sum $d_s+d_{s+1}$ in a proposed new lower bound without checking circularity. Changing the shorter kernel in the divergence to the longer one gives $d_s+d_{s+1}\ge h_j-h_{j+2}$. That sum already lies between successive heat drops.

## 2. A finite precision bound retaining every raw prefix

List the $N=3n^3$ central links in any fixed order, $C_i=X_{<i}$. Independently add a four-dimensional Brownian channel to the current unit quaternion only, $W(t)=tX_i+\mathcal B(t)$. Put
$$
 V_i(t)=I(Z;Y\mid C_i,W(t)),\qquad
 D_i(t)=\tfrac12 E|E[X_i\mid C_i,W(t),Y]-E[X_i\mid C_i,W(t)]|^2.
$$
The period is suppressed in this notation. Then $V_i(0)-V_i(\infty)=I(X_i;Y\mid C_i)$ and
$$
 \boxed{\quad
 0\le -\log b_j-\sum_{i=1}^N\int_0^T\frac{D_i(t)}{V_i(t)}\,dt
       \le C N\beta^2/T,\qquad T\ge C_0\beta^2.\quad}              \tag{2}
$$
In particular precision $\beta^2 N$ times a sufficiently large constant costs only a constant in the log ratio, even for very small signals. Unlike an absolute approximation to $I(X;Y)$, this preserves a retained fraction of order $1/m$.

**Entropy identity.** Since $Y$ is independent of $X$ given $Z$, each $V_i(t)$ is $I(Z;Y\mid C_i)-I(W(t);Y\mid C_i)$. The Gaussian likelihood of a channel path depends only on its endpoint. The density of $Y$ relative to its law given $C_i$ is a martingale whose stochastic differential is that density times the difference of the two displayed means dotted into the innovation $dW-E[X_i\mid C_i,W]\,dt$. This follows by differentiating the normalized likelihood using $\exp(W\cdot X_i-t/2)$. The innovation has zero conditional drift and unit quadratic variation. Applying Itô to $x\log x$ and integrating over the base law of $Y$ gives $-V_i'=D_i$. At fixed cutoff the positive continuous arc kernels bound the likelihood ratios for $Y$ above and below. As $W(t)/t\to X_i$ almost surely, bounded martingale convergence gives $V_i(\infty)=I(Z;Y\mid C_i,X_i)$. Hence the full log ratios telescope from $V_j$ to $B_j$.

**Uniform last-channel estimate.** Conditional on $Z=z,C_i=c$, let $k_z$ be the density of $X_i$ against probability Haar. Its log is $6\beta$-Lipschitz in chord distance. Indeed the conditional central-slice density is proportional to $K_1(W_{-1},X)K_1(X,W_1)\pi(dX)$. The Perron factors cancel. Expand both gauge and flat averages as positive mixtures. Each fixed choice contains four spatial plaquettes with full coefficient and two temporal terms at this link. Each half trace changes by at most the chord. Integration over remaining links and normalization preserve the ratio estimate. This argument keeps raw prefix values and both projected crossings. In particular $k_z\ge e^{-12\beta}$, so splitting off an independent Haar draw and revealing its mixture flag gives
$$
 V_i(\infty)\ge e^{-12\beta}V_i(0).
$$
This bound alone would lose an exponential per link.

Instead fix the field $w=W(T)$, $|w|\ge T/2$, and write $u=w/|w|$. Given $z,c,w$, the channel to $X_i$ has density $f_z=k_z/\int k_z\,d\rho$ against $\rho(dx)\propto e^{w\cdot x}dx$. For $T\ge C_0\beta^2$ and $r=|x-u|$,
$$
 |\log f_z(x)|\le g(x)=6\beta r+C\beta/\sqrt T,\qquad
 \int g^2 e^{3g}\,d\rho\le C\beta^2/T.
$$
Indeed the radial weight is proportional to $r^2\sqrt{1-r^2/4}\exp(-|w|r^2/2)$ on $[0,2]$. Rescaling by $\sqrt{|w|}$ gives uniform exponential moments of the rescaled radius at any fixed parameter. Compare the normalizer with $k_z(u)$ using Jensen below and $e^x-1\le xe^x$ above.

For any input laws $q,p$ on $z$, write $f_q=\int f_z\,dq$. Subtracting one inside the signed integral shows
$$
 D(f_q\rho\Vert f_p\rho)\le\int (f_q-f_p)^2/f_p\,d\rho
 \le 4\|q-p\|_{\rm TV}^2\int g^2 e^{3g}d\rho
 \le (C\beta^2/T)D(q\Vert p)
$$
by Pinsker, TV in the event convention. Take the inputs conditional on $c,w,Y$ and on $c,w$. This bounds the good-field part of $V_i(T)-V_i(\infty)=I(X_i;Y\mid C_i,W(T))$ by $(C\beta^2/T)V_i(T)$. For the remaining fields, the conditional probability of $|w|<T/2$ given the entire latent record is constant by rotational symmetry and at most $C e^{-c_0 T}$ by the Gaussian tail. On that event $I(Z;Y\mid C_i,W)$ averaged over the restricted fields is at most $V_i(0)$ by the same conditional independence and constancy. Thus the bad contribution is at most $Ce^{-c_0T+12\beta}V_i(\infty)$. Absorb both errors for sufficiently large $C_0$, take logarithms and sum. This proves (2). In particular no uniform posterior convexity or absolute smallness of an extensive information was used.

## 3. Physical test and attempted lower bound

At [MC35 §4](matching35.md), use the unretuned $\beta_m$, $L=n/m$, $n/m^2\to\infty$, and the same $n$ at all periods. From even $j_0\asymp m$ to even $j_1/m\sim C_*\log L$ one has
$$
 h_{j_1}\le h_{j_0}\exp\left(-\sum_{j=j_0+2,\,\mathrm{step}\ 2}^{j_1} \frac{b_j}{2-b_j}\right).
$$
Even the crude $h_{j_0}\le C\beta n^3$ follows from the trace at two steps, bounding every transfer kernel between $e^{\pm C\beta n^3}$ in Haar coordinates and using the constant trial vector. One may start instead from [HP40 (2)](heat40.md) on its inputs. For example if the finite sum of integrals in (2) with $T=C_0\beta^2 N$ were at most $\log m+C_1$ on a fixed positive fraction of these even periods, then $b_j\ge c/m$ there. With this property through a sufficiently large fixed $C_*$ and polynomial $\beta_m$ in $m$, the resulting $h_{j_1}=o(1)$ would exceed the saving required in [GA30](activation30.md) and [PC46](compact46.md). Indeed $m\le L$ eventually, and the exponent gained is at least $c'$ times $C_*\log L$ for $c'$ independent of $C_*$. The fraction and $C_1$ must allow this comparison. This supplies no fixed-size heat for compactness or continuum identification.

Two failures locate the missing estimate. The single-link Haar splitting gives only $b_j\ge e^{-12\beta N}$. A uniform contraction for arbitrary input laws on $Z$ can be much stronger than needed. In the repeated-sign comparison of [XC46 §2](excritic46.md), the two identical neighboring signs $++$ or $--$ induce opposite central fields of size $2\operatorname{arctanh}r$ on the common sign, $r=e^{-E/m}$. The sign error is $(1-r)^2/[2(1+r^2)]$. For equally likely such inputs the lost information is their binary error entropy, $O(m^{-2}\log m)$ for fixed $E>0$. Thus an all-input $c/m$ loss fails even in this gapped comparison. The true circle retains the mixed neighboring signs.

Indeed set $k=r^{s-1}$ and $J(v)=((1+v)\log(1+v)+(1-v)\log(1-v))/2$. On the true sign circle,
$$
 I(X;Y)=J(2rk/(1+r^2k^2)),\qquad
 V_j=\frac{(1+r^2)(1+k^2)}{2(1+r^2k^2)}J(2k/(1+k^2)).
$$
Sum the joint weights $(1+r^2 z_-z_+)(1+k y z_-)(1+k y z_+)/8$ and divide by $1+r^2k^2$. For fixed $E>0$ and $j/m\to\infty$, $m b_j\to E$. Indeed $1-I/V$ is analytic in $(r,k)$ near $(1,0)$ after canceling $k^2$, vanishes at $r=1$, and equals $(1-r^2)/(1+r^2)$ at $k=0$. A hidden sign with $E=L^{-2}$ has $V_j\to\log 2$ and $m b_j=O(E)$ by (1) through logarithmic times. In an independent product the $V$ and $B$ add, so a small slow sector can dominate at long times. For the free massless oscillator gas of GA30 without the zero mode, $h_j\gtrsim(L/T')^3$ at $T'=j/m\asymp\log L$. Also $h_{j-2}-h_j\lesssim(L/T')^3/j$ by differentiating $-\log(1-e^{-T'\omega})$ and summing $T'\omega/(e^{T'\omega}-1)\le C e^{-T'\omega/2}$ on the momentum grid. Thus $m b_j=O(1/T')$ (apply (1) to finite mode products and pass by summation). The finite-window drift upper on the actual Wilson law remains open. Alternatively take $l=m$ and step $2m$, starting above $2m$. A bounded sum in (2) on a fixed positive fraction of these $O(\log L)$ periods would give constant fractional log-heat reduction per successful step, subject to the same total exponent test.

**Outside method.** Pietro Caputo, Zongchen Chen and Daniel Parisi, [Factorizations of relative entropy using stochastic localization](https://arxiv.org/pdf/2503.19419), Definition 2.1 (2.4), §2.3 (2.7), §3 Lemma 3.2 (3.9)–(3.10), Lemma 3.4 (3.11)–(3.15). The moment condition in Lemma 3.2 covers “all $v$” in the tilt space. The proof applies Itô to the mean likelihood times its logarithm. Their uniform bound in Lemma 3.4 uses the positive interaction matrix with top eigenvalue at most one and the single-site finite alphabet covariance estimate. Here the prior is a projected continuous Wilson circle, with four-link plaquettes and the actual opposite read. We use the entropy drift calculation directly and control only its high-precision remainder. The uniform tilted estimate is unavailable. Compared [P34 §§1–2](period34.md), [TE26 §1](tensor26.md), [EX46](external46.md), HP40, the [round prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md) and [previous search](sources46.md). P34 already treats adjoining tiles at smaller scales. Here the heat difference is for the two neighbors at the original period. The first finite replay exposed a mistaken use of $d_s$ for the final transition. The formula and coefficient in (1) use $d_{s+1}$. The Gaussian terminal check also needed a longer precision interval to meet its truncation tolerance. [Finite replay](external47.py) · [output](EXTERNAL47.txt).
