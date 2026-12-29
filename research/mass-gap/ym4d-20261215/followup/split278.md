# CE278. Subtracting conditional Wilson information and testing the reciprocal power

29 December 2026 UTC. Finite working estimate on [RP278 (1)–(3)](reciprocal278.md), with [DC271 §3](critic271.md) for the Gaussian derivative identity. [Controls](split278.py). Same-family review only. Use ordinary isotropic four-dimensional SU(2), probability Haar, face cost $\beta(1-\operatorname{Tr}U_p/2)$, integrated time links, both spatial halves and $R=T/\|T\|$. Keep the period, marked path, positive kernels and notation of RP278.

## 1. A hierarchy on one genuine circle

Starting with the two opposite displays at distance $d=j/2$, repeatedly subdivide an arc by a single new mark in its interior, retaining all previous marks, with the allowed lengths of RP278. At each split of $(X,Y)$ by $B$, use the **true** three-mark law to compute $I(X;Y\mid B)$ in nats. Put $I_0=I(z;w)$ at the opposite ends. Then
$$
  \boxed{\quad I_0-2\sum_{\rm splits} I(X;Y\mid B)
      =\log Z+2\sum_{\rm final\ arcs} E_\omega\log\ell_i
      \ \ge\ \log Z.\quad}                                             \tag{1}
$$
In particular the conditional terms may all be subtracted at once. They are strictly beneficial whenever the complementary arc has rank greater than one. Indeed the conditional density of $X,Y$ given $B$ is a positive one-variable factor at each end times the complementary kernel. Conditional independence would force this kernel to have rank one.

For one arc, $\ell=h/\sqrt Z$ gives equality. On splitting an arc, the ratio of the true triple density to the product of the two edge laws divided by the central marginal is exactly $\ell_{\rm old}/(\ell_{\rm left}\ell_{\rm right})$ by cancellation of the two short kernels. Its expected log is the conditional information. Telescope, then use Jensen and $E_\omega\ell_i^{-1}\le1$ from RP278 (2). Equivalently the sum of conditional terms is $D(\omega\Vert\mu)$, since $h/\sqrt Z$ is the first long factor. No independence across the splits is used.

For example, take $2^l$ equal final arcs of length $d/2^l\ge2$ integral, all marks full displays. Write $C(a)$ for the information at endpoints separated by $2a$ conditional on the middle display. Then
$$
            2\sum_{i=1}^l 2^{i-1} C(d/2^i)\le I_0-\log Z .             \tag{2}
$$
On this **same** period the last conditional information is bounded by $2^{-l}(I_0-\log Z)$. With $j=M$, $s=2M$, dyadic $M$, last length two, the [DC271 (1)](critic271.md) and SH170i inputs there give $C(2)=O(V\log(1+\beta)s^{-1-p})$ with $V=s^3$, $p>0.215$. This is a full additional inverse side from the simultaneous split count. It is not a bounded physical heat estimate.

Every term in (2) is a squared posterior covariance integral on the original Wilson law. At the two endpoint crossings let $A,A'$ be the two sums of adjacent spatial rows in their own temporal frames. Put $D_t=\sqrt t A+N$, $E_u=\sqrt u A'+N'$ with independent fresh standard normal noises. For a middle display $B$ kept at full precision,
$$
 C(a)=\tfrac12\int_0^\beta\!\!\int_0^\beta
      E\|\operatorname{Cov}(A,A'\mid D_t,E_u,B)\|_{\rm HS}^2\,dt\,du.   \tag{3}
$$
Apply the mixed derivative calculation in DC271 §3 conditional on $B$. Endpoint noises are independent of the side information given the signals, and the signals are bounded uniformly in $B$ at each cutoff. The same formula with opposite ends and no $B$ gives $I_0$. One can omit the initial strips on **all** these squares when seeking an upper on (1), charging only the omitted positive strips from $I_0$ by DC271 (1). This uses the signs after integration, without a pointwise sign claim.

For $n$ independent fair signs with $t^j=1/n$ and fixed number $k\ge2$ of equal arcs, $I_0\to2$ but (1) tends to one, attaining the limiting $\log Z$. Indeed for $v=t^{j/(2k)}$, $w=t^{j-j/(2k)}$, an arc has sign product $\sigma$ of mean $(v+w)/(1+vw)$, and $\ell=(1+w\sigma)/(1+vw)$. Taylor expansion gives $E\log\ell=O(w^2+(vw)^2)=o(1/n)$. Use $2t^{j/2}/(1+t^j)$ for the opposite correlation and expand the binary information at zero. Thus the subtraction can remove an order-one overestimate. But the rare product with $N\sim1/(u\log(1/u))$ of [CR278 (4)](critic278.md) still costs order one on the right of (1) at four equal arcs. On a rare diagonal $\log\ell=\frac18\log(1/u)+O(1)$ with probability $\sim u$, on the common diagonal it is $O(u)$, and mixed probabilities are $O(u^2)$ with logarithms $O(\log(1/u))$. Retain the reciprocal alternative for these tails.

## 2. Why a change of sampling law matters

For the full $W$ in RP278 (2), the upper $E_\omega W^{-1}\le Z^{-1/2}$ is false. For a single fair sign let the $k\ge2$ equal arcs each have ratio $s\uparrow1$. The full period has $2k$ arcs and $Z=1+s^{2k}$. Then $\ell_\pm=(1\pm s^{2k-1})/Z$. On the true half circle a specified pattern with $f$ flips has probability
$$
       ((1+s)/2)^{k-f} ((1-s)/2)^f (1+(-1)^f s^k)/Z .
$$
Hence $\sqrt Z E_\omega W^{-1}\to\sum_{f\ {\rm even}}\binom kf(2k-1)^{-f}>1$. Two flips suffice. This does not challenge the guaranteed range in RP278.

Conditioning on the endpoints removes this defect for fair signs. Put $x=t^{j/2}$ for per-step ratio $t$, $c_a=(t^a+x^2/t^a)/(1+x^2)$ and $c=\prod c_{a_i}$. Since $c_a\ge t^a$ and
$$
 c_{a+b}-c_a c_b=\frac{x^2(1-t^{2a})(1-t^{2b})}{t^{a+b}(1+x^2)^2}\ge0,
$$
one has $x\le c\le 2x/(1+x^2)$. From $r=1+c\sigma$ and $h=(1+x\sigma)/\sqrt Z$,
$$
 Z(\sqrt Z F_1-1)=\frac{(c-x)((1+x^2)c-2x)}{1-c^2}\le0.
$$
Products multiply for deterministic schedules, and mixtures work by convexity of inversion. The $b=1$ endpoint bound for the general Wilson kernel remains undecided.

One can instead use the fresh conditional chain $\mu$ on actual Wilson marks. Since $W^{-1}d\mu=d\lambda/\sqrt Z$,
$$
 E_\mu W^{-1}=\langle g,Q^d g\rangle/Z^{3/2}
             =\int h\,d(p\otimes p)\le Z^{-1/2}.                      \tag{4}
$$
This recovers the earlier opposite affinity under another sampling law. For four arcs with central display,
$$
                 Z^{-9/4}\le E_\mu W^{-1/2}\le Z^{-1/4}.              \tag{5}
$$
Indeed let $\nu$ be the open stationary path of RP278. The Markov factorizations give
$$
 D(\nu\Vert\mu)=\sum_i D(\nu_{i-1,i}\Vert\omega_{i-1,i})
                      -\sum_{i=1}^{k-1}D(\nu_i\Vert\omega_i).
$$
Each edge costs at most $D(\nu\Vert\omega)=\log Z-I_*$ and the central subtraction is $D_*=D(p_*\Vert p)$. By the density formula of RP278 (3),
$E_\nu\log W=\frac12\log Z+D_*-D(\nu\Vert\mu)$.
Jensen under $\nu$ gives the lower in (5), and (4) gives the upper. The second moment of this read is at most one for any depth. A matching lower exponent uniform in growing depth has not been shown. For independent trials, absolute error $\epsilon$ at failure probability $\zeta$ costs at most $\lceil1/(\epsilon^2\zeta)\rceil$ exact chains, each with $k$ conditional draws and the raw kernel evaluations. A product of independent trials multiplies the means.

Compare Gushchin, Selikhanovych, Kholkin, Burnaev and Korotin, [Adversarial Schrödinger Bridge Matching, Definition 3.4 and (10)](https://openreview.net/pdf/0646965ea9dea938f0b85308b5bd90c83d799515.pdf), for the discrete Markov projection on absolutely continuous finite-second-moment Euclidean processes. The formulas here follow from the densities on the Wilson spaces, without importing a minimization or Gaussian-process hypothesis. Main and open-PR searches for reciprocal Wilson resampling and conditional Markov affinity found no matching result.

**Decision.** On the UV235 trajectory of RP278 at one sufficiently large fixed physical aspect, seek an upper $\log(10/9)$ on the difference in (1) using (3) when conditioned covariances are available. Require a fixed deficit in the reciprocal tests, with (5) at least $(9/10)^{1/4}$ if using fresh lifts. All these sufficient tests imply the same ordinary heat upper, hence have the same hidden-state and even massless failures and the conditional all-waits consequence in RP278 §4. Neither the required Wilson estimate, total interacting identification, unselected vacuum simplicity nor the physical gap is established.
