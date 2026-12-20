# SB98. Which spin degrees carry the connected Wilson seam?

20 December 2026 UTC. Same-family working proof on the ordinary isotropic four-dimensional Wilson SU(2) lattice. Independent verification open. No empirical or framework input.

The order-four connected term of [MS97c](mixed97c.md) is useful at weak seam coupling. At the original coupling all assignments of total degree $o(V\sqrt\beta)$ together have exponentially small share, **even relative to arbitrarily small excited heat**. We give a local estimate on the full transfer, locate the relevant order of its connected remainder and test direct reuse of weak-seam samples.

## 1. A bound on arbitrary selected links of one direction

Use probability Haar, half traces, even $s\ge8$, $V=s^3$, $N=3V$, $2\le\beta\le V$. The spacing $a$ is arbitrary. Write $h(g)=1-\operatorname{ReTr}(g)/2$, $Y$ for its spatial sum and $M=\exp(-\beta Y/2)$ for a function and its multiplication operator. Divide each temporal plaquette weight by $a_t=\int e^{-t h}dg\asymp(1+t)^{-3/2}$ at coupling $t$. The comparison follows by integrating against the spherical angle density $2\sin^2\theta/\pi$. Denote the one-link convolution by $K_t$. Its degree-$n$ eigenvalue and a probability law are
$$
 q_n(t)=I_{n+1}(t)/I_1(t),\qquad
 \mu_t(n)=a_t(n+1)^2 q_n(t),\qquad n=0,1,\ldots .
$$
Here degree means twice the spin. Use continuity at zero. The eigenvalue follows by character integration as in [CT20 §1](continuous20.md). The sum of the weights is the character series at identity times $a_t$. For clarity, $q_0=1$, $q_n$ decreases in $n$ at positive $t$ by the axial mean formula there, and
$$
 q_{n+2}\le q_n/(1+2(n+2)/t),\qquad
 q_n(t)\le C\exp[-c n^2/(1+t+n)] .                               \tag{1}
$$
Use the three-term recurrence in CT20, then multiply at every other index in the upper half of the range and use $\log(1+x)\ge x/(1+x)$. This also justifies absolute convergence.

Let $P$ be spatial vertex gauge averaging, $C_t=P K_t^{\otimes N}$, $T=M C_\beta M$, $\lambda=\|T\|$ and $R=T/\lambda$. All link degree projections commute with $P,C_t$. The scalar division above leaves $R$ and all normalized seam ratios unchanged. For a degree event $E$ let $P_E$ be the corresponding spectral projection and
$$
 R_E=\lambda^{-1} M C_\beta P_E M,\qquad 0\le R_E\le R .
$$
If $E$ requires $n_e\in S_e$ on any set $A$ of links **parallel to one axis**, with arbitrary subsets of nonnegative integers, then for an absolute constant
$$
 \boxed{\displaystyle \|R_E\|\le \prod_{e\in A} C\mu_\beta(S_e).}    \tag{2}
$$
In particular for every unit $v$ with $r=\langle v,Rv\rangle>0$ the same product divided by $r$ bounds the probability of $E$ in the squared Fourier masses of $C_\beta^{1/2}M v$. These are the seam degrees. Omitting either half of the kinetic sandwich, or using the raw degrees of $v$, would change the test. This holds for whole spectral subspaces and signed superpositions, without an initial overlap assumption. A normalized survivor with $r$ small already loses at least $1-r$ on every positive integral lag by $0\le R\le1$.

**Spatial replication.** Replace the normalized temporal plaquette factor on each marked link by its partial series
$$
 k_S(g)=\sum_{n\in S}(n+1)q_n(\beta)\chi_n(g).
$$
This is an ordinary kernel identity including temporal gauge integration. The mark can take negative values. Place the same pattern at every step in $\operatorname{Tr}R_E^j/\operatorname{Tr}R^j$ for integers $j\ge4$. Read each spatial direction successively as transfer time, starting with the marked direction. In that direction the markings are on crossings. The modified convolutions are positive semidefinite by their nonnegative Fourier eigenvalues. With identical tangential halves, each slice operator is self-adjoint. In a transverse direction every mark is tangential. Relative to the unmodified positive transfer $D$, a slice uses $D^{1/2} U D^{1/2}$, with $U$ multiplication by the product of the real ratios of marked to original factors on it. These operators are self-adjoint too, with no positivity assumption on $U$. The cyclic trace gives exactly the integral. At fixed parameters the ratios are bounded and all Schatten powers used are finite.

Apply trace Hölder to the $s$ factors. Since $s$ is even each Schatten $s$-power is the trace of the ordinary $s$-th power. Divide by the background trace. Each resulting integral repeats one slice pattern throughout the chosen direction. Iterate on both remaining axes. Every final integral now has a single common $S_e$ at **every** link of this orientation, or no change, with exponent $1/V$ per initial spatial position. Send $j$ to infinity after taking $j$-th roots at fixed geometry. Positivity in time recovers the norms, giving the product of the homogeneous norm bounds to power $1/V$.

**Homogeneous cost.** Suppose every direction-one link is marked with $S$. Then $|k_S|\le \mu_\beta(S)/a_\beta=:D_S$. Work on the invariant subspace, where the temporal projection can be omitted. Write the other links as $z$ and the direction-one links as $x$. For a unit vector $f$ the absolute quadratic form before division by $\lambda$ is bounded by
$$
 D_S^V\|\,\int M(x,z)|f(x,z)|\,dx\,\|_{L^2(dz)}^2
 \le D_S^V\sup_z\int M(x,z)^2\,dx
 \le D_S^V a_\beta^{V-s}.
$$
The first step uses the positive, norm-one convolution in the other coordinates. For the last, in each transverse plane of direction-one links retain the $s^2-1$ faces joining pairs along a spanning tree. With $z$ fixed, integration from leaves to root costs $a_\beta$ per face. Also $\lambda\ge e^{-CV}$. In the unprojected kernel use a normalized indicator of all links within $c/\sqrt\beta$ of identity. The two magnetic halves cost $e^{-CV}$ and the cap volume of each link cancels its convolution scale up to constants. The positive top is invariant since vertex gauges commute with that kernel. Finally $a_\beta^{-s}\le e^{CV}$ under the size hypothesis. This proves (2).

## 2. Where the full connected remainder resides

Write $Z_B=\operatorname{Tr}R^B$, $D_B=Z_B-1$, $B\ge6$ integer. Put $j=B-1$. Take a rank-one orthogonal projection $L$, and set
$$
 W_L(E)=\operatorname{Tr}[(1-L)R^{j/2} R_E R^{j/2}],\qquad
 W_L(*)=\operatorname{Tr}[(1-L)R^B]\ge D_B.
$$
This is a positive measure of seam labels, including when its total is tiny. For the vacuum projection it has total $D_B$. For the projection onto $R^{j/2}M$ (here $M$ is the function), it gives the **connected open-end numerator** up to a common scalar. Indeed put $d_j=\langle M,R^j M\rangle$, $F=M R^j M/d_j$, $\nu=F1$. Cyclicity and subtraction of the one-dimensional projection give
$$
 W_L(E)=\frac{d_j}{\lambda}\operatorname{Tr}[(F-|\nu\rangle\langle\nu|) C_\beta P_E].
                                                                    \tag{3}
$$
Thus the remainder after removal of both open-end means is covered. No cancellation between different label events is being used.

For every $H>0$ there are $0<c_H<C_H$ and a sufficiently large $\beta_H$ such that uniformly for $\beta_H\le\beta\le V$, every $B$ as above and every $L$,
$$
 \frac{W_L\{\sum_e n_e\notin[c_H V\sqrt\beta,C_H V\sqrt\beta]\}}
      {W_L(*)}\le e^{-HV}.                                          \tag{4}
$$
In fact in **each** orientation at least half the links can be required to lie between $c_H\sqrt\beta$ and $C_H\sqrt\beta$, with enlarged constants and the same error. The analogous bounds hold without $L$ subtraction.

For the absolute operator bound first fix an orientation. Estimate a single assignment by (2) and sum. From (1) the $\mu_\beta$-mass outside $[\epsilon\sqrt\beta,A\sqrt\beta]$ becomes arbitrarily small for small $\epsilon$, large $A$ and large enough $\beta$. Also $E_{\mu_\beta}\exp(c n/\sqrt\beta)\le C$ for some fixed $c>0$ by splitting at $\beta$. A union over subsets of size $\lceil V/2\rceil$ costs at most $2^V$. Exponential Markov on the total in one orientation costs at most $C^V e^{-c A V}$ at threshold $A V\sqrt\beta$. Combine the three exceptional events by addition, using positivity. This makes $\|R_{\rm bad}\|\le e^{-H' V}$ for any prescribed $H'$.

To obtain (4), bound the numerator by this norm times $\operatorname{Tr}[(1-L)R^{B-1}]$. In the eigenbasis, the vacuum coefficient is unchanged with time. The excited contribution is at most $D_{B-1}$. Thus the ratio of this last trace to $W_L(*)$ is at most $1+D_{B-1}/D_B$. By [CP97c §4](capture97c.md), $Z_2\le e^{CV}$ and $r_1\ge c>0$ at large coupling. Log convexity gives
$$
 D_{B-1}/D_B\le(D_2/D_B)^{1/(B-2)}\le e^{CV}.
$$
Absorb this by increasing $H'$. The argument with no subtraction uses $Z_{B-1}\le Z_2$. This proves a relative localization uniform even at arbitrarily long periods. In the normalized character expansion the first possible power of $t$ for a configuration is $\sum n_e$. Truncating by this order at $o(V\sqrt\beta)$ therefore discards almost the entire connected numerator at $\beta$. This assertion concerns positive representation weights, not the sum of an analytically continued scalar Taylor series.

## 3. The price of direct replication from a weak seam

Let $p_t$ be the probability law on the labels of **one orientation** in a $B$ circle with one entire temporal seam changed to $0\le t\le\beta$. That is, insert the joint degree projection into $C_t$ and divide the resulting trace by the trace without the projection. For $r=(1+t)/(1+\beta)$,
$$
 \boxed{\displaystyle
 \sum_{\boldsymbol n} p_t(\boldsymbol n)^{1/6}p_\beta(\boldsymbol n)^{5/6}
       \le [C r^{3/4}]^V .}                                         \tag{5}
$$
Indeed the denominator divided by the ordinary one is at least $(a_\beta/a_t)^N$ by pointwise comparison before integrating. In the numerator discard all *unselected* kinetic factors by contraction in the homogeneous cost proof (use $K_t$ in place of $K_\beta$). Different fixed labels cost the product of their individual kernel sup bounds. With $Z_{B-1}/Z_B\le e^{CV}$ this gives
$$
 p_t(\boldsymbol n)\le e^{CV} r^{-9V/2}
          \prod_{e=1}^{V} a_\beta(n_e+1)^2 q_{n_e}(t).
$$
Multiply the two fractional powers and use $q_n(\beta)\le1$ and $\sum(n+1)^2 q_n(t)^{1/6}\le C(1+t)^{3/2}$ from (1). This proves (5).

For $0<t\le\beta$ the positive supports coincide since every kinetic factor is strictly positive in degree space and the nonnegative contracted block coefficients are the same. With $w=p_\beta/p_t$, Hölder interpolation between $E_{p_t}w^{5/6}$ and $E_{p_t}w^2$ bounds the second moment below by $[C r^{3/4}]^{-6V}$ since $E_{p_t}w=1$. Thus a direct importance estimate of a normalizer ratio by averaging independent exact spin weights has relative variance at least $([C r^{3/4}]^{-6V}-1)/m$ for $m$ samples. More information in a joint spin sample cannot reduce this raw likelihood variance, by conditional Jensen. Reusing one draw gives no factor $1/m$. This obstruction when $r$ is small does not apply to a sequence of newly equilibrated intermediate laws. Nor is the signed character expansion a positive sampling rule for the unintegrated links.

**Decision.** Retire low-degree continuation and direct weak-to-full spin reweighting. Test the connected correlations on the retained labels at the original coupling. Localization alone survives adjoining a two-state factor of transfer ratios $1,e^{-a m}$ with no change to the spin measurement. Both fixed $m>0$ and $m=(as)^{-2}$ are possible in this comparison. At $aB\sim C_*\log(as)$ the latter fails exponential decay, and $\lfloor(as/(aB))^3\rfloor$ such slow independent factors violate [GA30.5](activation30.md#limits-and-discrimination). This is a falsifier of the inference from localization alone, not a Wilson counterexample. No bound on the size of the surviving numerator, matching or simplicity follows.

**Prior and checks.** [H19](heat19.md) bounds high raw endpoint degrees on neutral arcs. [LC97c](tiles97c.md) repeats spatial marks through all indicated times. Here the marks act inside the kinetic convolution, with signed spatial weights, and the low-degree obstruction applies to a connected difference. Searched main and open PRs for Wilson transfer and spin truncation, the branch for degree tails and seam comparisons, and the literature for Wilson reflection positivity and electric truncation. The [Hamiltonian basis paper](https://arxiv.org/abs/2307.11829) addresses a different transfer question. No imported truncation theorem. [Finite checks](band98.py) and [output](BAND98.txt).
