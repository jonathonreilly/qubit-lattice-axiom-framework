# DC271. A square of Gaussian precisions on a single Wilson circle

29 December 2026 UTC. Same-family working argument. [Finite controls](critic271.py). Use ordinary isotropic four-dimensional pure SU(2), probability Haar, action $H_p=\beta(1-\operatorname{Tr}U_p/2)$ per positive square, $\beta\ge2$, spatial cube of side $s$, $V=s^3$, $8\mid s,M$, $\log\beta\le V$. The transfer $T$ includes both half actions and integration of temporal links. Write $R=T/\|T\|$, $Z_j=\operatorname{Tr}R^j$. No matching or empirical assumption.

## 1. The comparison

On the ordinary period-$M$ field take opposite temporal crossings separated by $d=M/2$ steps. Write $X,U$ for the spatial rows on the first crossing in temporal gauge and $Y,W$ for the second. Gauge fixing only the two crossing layers is possible by independent changes of the neighboring frames, since they have disjoint endpoints. Equivalently carry the second row of each pair into the first frame by its own temporal links. Write
$$
 A=X+U,\qquad B=Y+W,\qquad D_t=\sqrt t A+N,\qquad E_u=\sqrt u B+N',
$$
using the $12V$ real quaternion components and independent standard Gaussian noises, also independent of the field. The precisions are observation parameters. Define
$$
 J(a)=\tfrac12\int_a^\beta\int_a^\beta
    \mathbb E\|\operatorname{Cov}(A,B\mid D_t,E_u)\|_{\rm HS}^2\,dt\,du .
$$
There are absolute $a_0>0,C$ such that for $0\le a\le a_0$,
$$
 \boxed{\quad
 \log Z_M\le J(0)=I(D_\beta;E_\beta)\le 2\log Z_{M/2}-\log Z_M,
 \qquad 0\le J(0)-J(a)\le CV(a^2/\beta^2+a^4).
 \quad}                                                          \tag{1}
$$
Here $I$ is mutual information in nats. The covariance includes all ordered pairs of links, including different positions and directions, after conditioning on both entire displays. A small individual entry does not suffice. The upper on $J(0)$ is $O(V\log(1+\beta)s^{-p})$ at $s=2M$ on [SH170i §4](heat170i.md), $p>0.215$. No power of $V$ is allowed in the needed final bound.

## 2. Why the observations still see the full heat

Let $n=3V$, $S$ the spatial action, $dx$ product Haar, $d\gamma$ standard normal probability and $G$ the projection averaging the spatial vertex gauges in $L^2(dx)$. Use the positive kernel
$$
 C(x,z)=e^{-S(x)/2}\exp(\sqrt\beta x\cdot z-\beta n),\qquad L=GC.
$$
The unprojected Gaussian integral gives
$$
 (CC^*)(x,y)= e^{-(S(x)+S(y))/2}\exp(\beta x\cdot y-\beta n).
$$
It commutes with simultaneous gauges, so $LL^*=T$. Indeed one of the two gauge integrals can be absorbed in the other. These operators are Hilbert–Schmidt where needed by compactness of the spatial group and Gaussian exponential moments at fixed size. Consequently $Q=L^*L/\|T\|$ has exactly the nonzero eigenvalues of $R$ with multiplicity. The polar isometry from the nonzero support of $R$ takes every unit there to a unit, intertwining all powers, including after an arbitrary wait and renormalization inside any positive band.

At an individual cut the output density relative to $\gamma$ is $\exp(\sqrt\beta (X+U)\cdot z-\beta|X+U|^2/2)$. Multiplying by the crossing weight cancels $X\cdot U$ and gives the two factors of $C$ including the spatial halves. The other steps between the two cuts include the full gauge projection. Thus each intervening arc contributes $C^*T^{d-1}C=L^*T^{d-1}L$. This proves that the output pair at $t=u=\beta$ has density
$$
                q(z,w)=Q^d(z,w)^2/Z_M
$$
against $\gamma\otimes\gamma$. Keeping the projection on the intervening steps is essential. No identification of the angularly averaged signal with the actual output before this contraction is used.

As in [HL268 (1)](hell268.md), the affinity to the product of the output marginals is at most $1/\sqrt{Z_M}$ by testing the positive square-root kernel on unit vectors. Jensen bounds it below by $e^{-I/2}$. Conversely, by the kernel Gram inequality, $q$ is at most $Z_d^2/Z_M$ times the product of the densities $Q^d(z,z)/Z_d$. Information is the minimum divergence to any product, proving both comparisons to heat.

## 3. Mixed derivatives

For comparison, Miquel Payaró and Daniel P. Palomar, [Theorem 5, (69), proof (70)–(86), pp. 11–12](https://arxiv.org/pdf/0903.1945#page=11), take additive Gaussian noise and aligned left singular vectors of the precoder and channel covariance, with at least as many signal as precoder output dimensions. The two chain-rule terms containing the first-order error matrix cancel in (80)–(82). The remaining Hadamard square in (85) gives the mixed derivatives. Here the channel and noise covariance are identity, dimensions equal, signal $(A,B)$ bounded and precoder diagonal with squared entries $t$ or $u$. For the joint input information against the displays the mixed derivative is negative. Subtracting this information from the sum of the separate channel informations gives $I(D_t;E_u)$ by conditional independence, with the opposite mixed derivative.

Here is a direct derivation. At $t>0$, conditional on any fixed side information independent of the added noise given $A$, write $p$ for the density of $D_t$ and $m$ for the posterior mean of $A$. Differentiation of the translated Gaussian gives $\partial_t p=-\operatorname{div}(pm)/(2\sqrt t)$ and $\nabla\log p=-z+\sqrt t m$. Integration by parts yields the output entropy derivative $\tfrac12(\mathbb E|A|^2-\mathbb E|m|^2)$ using $\mathbb E[m\cdot D_t]=\sqrt t\mathbb E|A|^2$. Bounded input supplies Gaussian domination on compact positive parameter intervals. Subtract the conditional version with side information $E_u$ from the unconditional version. For the $u$ derivative of $\mathbb E|\mathbb E[A\mid D_t,E_u]|^2$, use the equivalent observation process $uB+N'_u$ with independent Brownian noise. Its endpoint is sufficient by the independent Brownian bridge. Differentiating the posterior ratio with likelihood $\exp(w\cdot B-u|B|^2/2)$ gives differential $\operatorname{Cov}(A,B\mid D_t,E_u)(dw-\mathbb E[B\mid D_t,E_u]du)$ of the mean by Itô's rule. The innovation has conditional drift zero and identity bracket per unit time. Squaring and taking expectation gives the expected squared covariance norm. This proves
$$
 \partial_t\partial_u I(D_t;E_u)
     =\tfrac12\mathbb E\|\operatorname{Cov}(A,B\mid D_t,E_u)\|_{\rm HS}^2 .
$$
The displays are independent on either zero axis. The bounded signal gives continuity of the posterior expectations at zero by the Gaussian likelihood formula. Integrating proves the identity in (1). The cost omitted from the square is at most $I(D_a;E_\beta)+I(D_\beta;E_a)$.

## 4. Discarding the two initial strips

The orbit comparison in [EL45 §3](external45.md) concerned a stationary crossing. The following short argument suffices here at finite circumference. Retain the first signal $A$ and fix the opposite display. By simultaneous vertex gauge invariance on the first pair, the conditional output law of $D_a$ given the opposite display is a mixture of laws $P_A$ formed by first applying independent Haar gauges at all vertices to $A$, then adding the noise after scaling. The conditional mixing weights are the actual posterior of $A$. For any fixed product reference $Q_0$, convexity of divergence in the first argument gives
$$
                I(D_a;E_\beta)\le \mathbb E D(P_A\Vert Q_0).
$$
For one edge with vector $v$ of length at most two use density $L_v(z)=\exp(\sqrt a z\cdot v-a|v|^2/2)$ relative to the four-dimensional standard Gaussian. Let $l_b$ be its uniform directional average at $b=|v|^2$. Take $Q_0$ to have independent edge densities $l_4$. For $a\le1$,
$$
 l_4\ge e^{-2},\qquad
 \|l_b-l_4\|_{2,\gamma}\le Ca(4-b),\qquad
 \|L_v-1\|_{2,\gamma}^2=e^{ab}-1\le Ca.
$$
Indeed the first follows by Jensen. For the second pair opposite directions and differentiate $e^{-ab/2}\cosh(\sqrt{ab}\,z\cdot u)$ in $b$, with $u$ unit. The derivative is at most $Ca(1+|z|^2)e^{2|z|}$ in magnitude including the limit at zero.

Take two independent gauge families $g,g'$. The second moment of $dP_A/dQ_0$ under $Q_0$ is the average of the product over edges of
$$
 \int L_{g v} L_{g'v}/l_4\,d\gamma=c_e+w_e,\qquad
 c_e=1+\int(l_b-l_4)^2/l_4\,d\gamma .
$$
The action $gv$ uses both endpoints. Cross terms with $L_{g v}-l_b$ and a radial factor vanish by spherical integration. Thus $|w_e|\le Ca$ and integrating even a single free endpoint gauge in the first family gives zero for $w_e$. Factor out all $c_e\ge1$ and expand. Every surviving set of selected edges has no degree-one vertex, so each nonempty connected component has at least four edges. At most $V6^{2j}$ connected $j$-edge sets occur by walking over each edge twice. Dropping disjointness and charging unordered collections by the exponential series bounds the remaining expectation above by $\exp(CVa^4)$ for small fixed $a_0$. Jensen therefore gives
$$
 D(P_A\Vert Q_0)\le C a^2\sum_e(4-|A_e|^2)^2+CVa^4.
$$
Here $4-|A_e|^2=|X_e-U_e|^2=2H_p/\beta$ for the actual crossing face. Its second cost moment is uniformly bounded by the replicated single-face estimate of [CP110 §2](period110.md), with axes relabeled to put that face in the indicated plane. The proof there replicates in the two in-plane axes first, then the other axes, and uses the four-dimensional tree bound on $Z(\beta/2)/Z(\beta)$ for the raw partitions. The residual factor $\beta^{6/(MV)}$ is bounded here. Interchanging the two cuts proves (1).

## 5. Physical test, costs and scope

On [UV235](outside235.md) take $8\mid M$, $s=2M$, $M/m\to A_0>0$ and $a=\sqrt{\beta/V}$. The omission is $O(1/\beta+\beta^2/V)=o(1)$. Thus a strict limiting upper below $\log(10/9)$ on $J(a)$ suffices for [OR263 (1)](orbit263.md), including the complement after arbitrary waits on all larger cubes on its inputs. This does not discard spin channels of [EX270 (6)](swap270.md) or insert an intermediate transfer. An inference about energy here uses the original transfer, not an observation clock.

For a direct sample choose $t,u$ independently uniformly on $[a,\beta]$ and draw one pair of displays. Draw four conditionally independent copies $(A_i,B_i)$ from their common posterior. With $L=\beta-a$, the read
$$
 \tfrac{L^2}{8}\langle A_1-A_2,A_3-A_4\rangle
                     \langle B_1-B_2,B_3-B_4\rangle
$$
has mean $J(a)$ by two independent difference pairs. Its absolute value is at most $32L^2 n^2$. For error $\epsilon$ at failure probability $\zeta$, $\lceil1024L^4 n^4/(\zeta\epsilon^2)\rceil$ independent trials suffice by Chebyshev. In fact $\lceil64n^3L^3/(\zeta\epsilon^2)\rceil$ suffice. Bound the squared $B$ inner product by $256 n^2$. Conditional on the displays, the expectation of the squared $A$ inner product is $4\operatorname{Tr}[\operatorname{Cov}(A\mid D_t,E_u)^2]$. The innovation computation of §3 for $A$ itself gives an integral of this trace in $t$ at fixed $u$ at most $E|A|^2\le4n$. The resulting second moment is bounded by $64n^3L^3$. This gives no posterior sampling algorithm. Independent copies of the whole model add costs and log heats. Reusing a display does not create an independent outer trial.

A positive transfer extended by an independent two-state kernel of eigenratios $1,r$ adds $\log(1+r^M)$ to log heat. To use the comparison one must keep that factor in the dual output, for instance using its positive-kernel square root for the half step of a reversible refresh chain. The comparison with only the old covariance square would be false. For $r=e^{-1/m^2}$ this costs asymptotically $\log2$ at every fixed aspect even at vanishing positive stationary weight. For $r=e^{-b/m}$ with $b>0$, the information of this factor is at most $2\log(1+r^{M/2})$ and vanishes on increasing the aspect after the limit. Likewise the six lowest nonzero oscillators of [CR266 §1](crit266.md) force log heat at least $-6\log(1-e^{-\pi})+o(1)>\log(10/9)$ in the massless limit. These are comparisons on the complete output. No SU(2) gauge-noise estimate is assumed on auxiliary factors.

Default branch and open PR searches for Wilson heat localization, exchange MMSE, conditional cumulant, mixed Hessian and gauge stochastic interpolation returned no corresponding hit. Compared EL45, [NR118](net118.md), [KL269](stationary269.md), [HL268](hell268.md) and [GA30](activation30.md). Here the two displays lie on different crossings of a single thermal circle. The posterior places each Gaussian likelihood once and includes the squared signal norm terms. No independence across links or ring replicas is inferred from separate component noises.

**Decision.** Test the mixed covariance square in (1) on the stated physical trajectory. At zero precision on one side even the entire posterior cross covariance vanishes by the free gauges there. This gives no estimate through the retained square. Neither that sufficient upper, total interacting matching, unselected vacuum simplicity nor the physical edge has been established.
