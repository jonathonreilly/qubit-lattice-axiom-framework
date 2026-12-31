# PC312. One positive Wilson rule survives every exterior pair and unbounded waits

31 December 2026 UTC. Same-family working argument with [rational controls](positive312.py). Compare [CT216 §1](cubature216.md), [UC310 §§3–7](short310.md) and [MP311 §§1–2](metric311.md). We use [FT291 §2](finite291.md), including its crude one-step bound. No empirical or framework input. No independent verification.

## 1. Statement

Take the ordinary normalized four-dimensional isotropic pure Wilson SU(2) transfer of [KS292 §1](slabs292.md). Use probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, both spatial half actions, integrated temporal links, spatial periodic side $s\ge4$ and $R=T/\|T\|$. Use the full invariant row space. Let $\Omega$ be the positive unit vacuum, $p_j$ the **Haar** kernel of $R^j$ and $Z_j=\operatorname{Tr}R^j$. Set $n=3s^3,\ x=\beta n,\ \beta\ge1$. Assume along a sequence
$$
 x\to\infty,\quad B\ge2\text{ even},\quad
 \log Z_B\le h\le n,\qquad h/B\to\infty.
$$
Put $b=\lceil100xB/h\rceil+2,\ d=2b,\ N=\lceil e^{4h}\rceil+1$.
The integer parameters suffice for the finite search below. For all sufficiently late members there is a passing list of at most $N$ dyadic rows $y_i$ with **positive** dyadic amplitudes $a_i$. Use the polynomial transfer $F$ of MP311 §2. The following stored matrices have strictly positive rational entries and are positive semidefinite, with polynomial bit length in $x$ per entry after common scaling to integers:
$$
             D_r(i,j)=a_i F^{d+r}(y_i,y_j)a_j,\qquad 0\le r<d.      \tag{1}
$$
For every passing list there is a normalized positive kernel $Q$ in the true row space whose nonzero levels agree with $D_0/\|D_0\|$, such that for **all** integers $k\ge1$
$$
\begin{split}
 \sup_{u,v}\left|\log\frac{Q^k(u,v)}{p_{dk}(u,v)}\right|
 &\le e^{-12x},\\
 \sup_{0\ne f\perp\Omega}
 \left|\frac{\|f\|^2-\|Q^k f\|^2}{\|f\|^2-\|R^{dk}f\|^2}-1\right|
 &\le e^{-12x}.                                                     \tag{2}
\end{split}
$$
The first bound holds also with $Q^k W^r$ and $p_{dk+r}$ for $0\le r<d$, $W=F/\|F\|$. This kernel may then be nonsymmetric. The second bound uses the same true survivor on both sides, e.g. $f=R^w f_0$ at an arbitrary earlier wait $w$ with $f_0\perp\Omega$, even when the resulting norm is very small. Such a read requires overlaps.

For $t=kd+r$ the ordinary purity obeys
$$
 \left|\log \frac{Z_{2t}}{Z_t^2}
   -\log\frac{\operatorname{tr}[(D_0^{k-1}D_r)^2]}
                  {(\operatorname{tr}[D_0^{k-1}D_r])^2}\right|
                    \le 4e^{-12x}.                                 \tag{3}
$$
This uses one common product for both traces. Neither its Perron value nor a determinant, generalized inverse or choice of a nearly optimal sector is needed.

## 2. Rational selection

Use $L=\lceil1024x\rceil$ and the coupling, polynomial and dyadic grid of MP311 §2. Allow amplitudes $a_i\in 2^{-L}\mathbb Z\cap(0,1]$ with $\sum_i a_i^2\le1$. Set
$$
 G=\sum_i a_i^2 F^{b-1}(\cdot,y_i)\otimes F^{b-1}(\cdot,y_i),
 \qquad
 \boxed{\ \operatorname{Tr}(G-F^{2b-2})^2
       \le 2^{-\lceil160x\rceil}\operatorname{Tr} F^{4b-4}.\ }        \tag{4}
$$
The trace on the left is of the square. Its three terms are the double sum with entries $a_i^2a_j^2 F^{2b-2}(y_i,y_j)^2$, minus twice the sum of $a_i^2 F^{4b-4}(y_i,y_i)$, plus the full trace on the right before scaling. This is a finite rational test by the Haar moments in MP311 §2 and [PC310 (5)](count310.md). All lengths are at most $4b=O(x)$, so the degree and common-denominator bounds there give the bit assertion, including the two dyadic amplitudes. Multiplying the denominators for $O(x)$ lengths adds only polynomially many bits. Neither the search nor the integrals are claimed efficient.

For existence take a real orthonormal eigenbasis on the subspace projected onto by
$$
              H=1_{[e^{-h},1]}(R^B),\qquad
              m_H=\dim\operatorname{ran} H\le e^h Z_B\le e^{2h}.
$$
Use continuous versions of the positive-level functions by their eigen-equations. Take as features all $m_H(m_H+1)/2$ pairwise products, including squares. Their Haar mean is in the convex hull of the feature vectors by compactness. Indeed finite means approximate the integral and an affine dependence reduces any finite combination to at most one more than the number of features by moving along it until a coefficient vanishes. The resulting set of combinations is compact. This gives a weighted probability on at most $N$ true rows $z_i$, with weights $w_i$, integrating these products **exactly**.

For $j=b-1$ let $v_z=R^j(\cdot,z)$. Since $e^{-4x}\le p_1\le e^{4x}$,
$$
 \sup_z\|v_z\|\le e^{4x},\qquad
 \sup_z\|(1-H)v_z\|\le e^{4x-(b-2)h/B}\le e^{-96x}.
$$
The discrete mean of $(Hv_z)\otimes(Hv_z)$ equals its Haar mean by the product conditions. Replacing both projected integrals by the unprojected ones costs at most $4e^{-92x}$ in Hilbert–Schmidt norm by the two rank-one differences. The true Haar integral is $R^{2j}$.

Round each $z_i$ to the grid and $\sqrt{w_i}$ down to a dyadic amplitude, omitting zeros. The total lost weight is at most $2N2^{-L}$. By the proof of MP311 (4), which telescopes $O(x)$ powers, the $W^j$ column at the rounded row differs in norm from $v_{z_i}$ by at most $e^{-100x}$. The same estimate holds on the true Haar rows. Thus with $\widetilde G=G/\|F\|^{2b-2}$,
$$
                \|\widetilde G-W^{2b-2}\|_{\rm HS}\le e^{-90x}.
$$
This passes (4) since $\operatorname{Tr}W^{4b-4}\ge1$. Positivity for exterior dyadic rows follows by comparison to their radial projections as in MP311 §2. More explicitly $W(y_i,u)$ differs uniformly from $p_1(z_i',u)$ by at most $e^{-100x}$ for $z_i'$ the radial projection. The polynomial derivative estimate there is pointwise and applies on the entire grid. Thus these single columns are positive and all products in (1) are positive. Positive semidefiniteness follows by splitting off the two exterior evaluations and using $F^{d+r-2}\ge0$ on actual rows.

## 3. Restore all endpoints, powers and periods

Conversely (4) and $\operatorname{Tr}W^{4b-4}\le\operatorname{Tr}W^B\le2e^h$ give Hilbert–Schmidt error at most $e^{-54x}$. Set
$$
 U_i=a_i W^b(\cdot,y_i),\qquad C=UU^*=W\widetilde G W,\qquad Q=C/\|C\|.
$$
The columns of $W$ have norm at most $2e^{4x}$. Testing the error on a pair of them gives $|C(u,v)-W^d(u,v)|\le4e^{-46x}$, uniformly even on rare pins. For every $j\ge2$,
$$
 e^{-16x}\le e^{-8x}\langle1,R^{j-2}1\rangle\le p_j(u,v)\le e^{8x}.
$$
Here $\langle1,\Omega\rangle\ge e^{-4x}$ by the positive Perron equation and the bound on $p_1$. The lower uses positivity of the intervening kernel and then the nonnegative spectrum. The upper uses the two single columns. The pointwise relative comparison of $W$ and $R$ in MP311 §2 costs $O(d e^{-500x})$ through $d$ factors. Hence $|C-p_d|\le e^{-45x}$ pointwise and in operator norm. Normalizing gives
$$
       \|Q-R^d\|\le e^{-44x},\qquad
       \sup_{u,v}|Q(u,v)-p_d(u,v)|\le e^{-36x}.                      \tag{5}
$$

Write $P=R^d,\ g=e^{-x}$, $\delta=e^{-44x}$. The true centered gap of $P$ is at least $g$ by FT291. For a centered input telescoping with the true powers first gives $\|(Q^k-P^k)f\|\le(\delta/g)\|f\|$ by the geometric sum. Its squared loss for $P^k$ is at least $g\|f\|^2$. Taking the quadratic form at exponent $2k$ gives the second line of (2), and min-max followed by the geometric sum gives relative error at most $2\delta/g^2$ for the ordered excited deficits $1-\rho_i^{dk}$ as well.

To handle **unbounded** powers on the vacuum, let $\omega$ be the positive unit top of $Q$. It is unique by (5) and min-max. Project $(1-P)\omega=(Q-P)\omega$ off $\Omega$ to get $\|\omega-\Omega\|\le2\delta/g$. Consequently $\|(Q^k-P^k)\Omega\|\le4\delta/g$ by inserting $\omega$ twice, so $\sup_k\|Q^k-P^k\|\le5\delta/g$. For $k\ge2$ test the middle power at $k-2$ between the two end columns. Since $\|p_d(\cdot,u)\|\le e^{4x}$ by contraction from $p_1$, changing the columns and then the middle costs at most $3e^{4x}e^{-36x}+5e^{8x}\delta/g\le e^{-31x}$. For $k=1$ use (5). Division by $p_{dk}\ge e^{-16x}$ and taking logs gives the first line of (2) with slack.

Multiplication by the positive kernels $W^r$ adds $O(d e^{-500x})$ in log error by composition. This proves the claimed bound also with a residual period. In the trace of $Q^k W^r$ and of its square, cyclic exchange of factors gives $D_0^{k-1}D_r$ and its square up to a common per-period scalar, since $U^*W^rU=D_r/\|F\|^{d+r}$. Integrate the positive diagonal and the product around the doubled circle. The two log errors are at most $e^{-12x}$ and $2e^{-12x}$ respectively. The scalar cancels, proving (3).

## 4. A Wilson bound after arbitrary separate conditioning

At **every** duration $t\ge d$, let $\alpha,\gamma$ be arbitrary probability measures on rows, even atomic. Normalize $p_t(u,v)\,\alpha(du)\gamma(dv)$ to a probability $J$ and write $J_1,J_2$ for its marginals. For the full conditional expectation from the second end to the first, let $\sigma_i$ be the singular values including $\sigma_0=1$. Then
$$
 \boxed{\quad
   \sum_i\sigma_i^2=1+\chi^2(J\mid J_1\otimes J_2)
             \le N\exp(8e^{-12x}).\quad}                             \tag{6}
$$
In fact the same upper with $N$ replaced by one holds **after conditioning on a single label** specified below. The measures at the two ends can depend on the entire selected list. They must be separate factors, so an imposed equality of the endpoints is outside the assertion.

Let $J'$ use $Q^k W^r$ instead, with the same measures and its own normalization. The factorization $U(U^*U)^{k-1}U^*W^r$ has nonnegative entries in every factor. Thus $J'$ is a probability mixture of at most $N$ product laws by summing over the first interior index $I$. Its conditional operator has rank at most $N$ and norm at most one by Jensen. Its squared Hilbert–Schmidt norm is the integral of the squared relative joint density against the product of its marginals. This proves the bound $N$ for $J'$. The log density ratio between $J$ and $J'$ and between their respective marginals is at most $2e^{-12x}$ in absolute value. In the integral of the squared joint density divided by both marginals this costs $8e^{-12x}$, proving (6).

More precisely, attach to $J$ the posterior of $I$ given the endpoints under $J'$. For every positive-mass value of $I$ the log ratio of the true conditional endpoint law to the product law of $J'$ given $I$ is at most $2e^{-12x}$ in absolute value, by renormalizing (2) on that component. The same integral argument now gives (6) with $N=1$ for **each** such conditional law. Equivalently after one label, the sum of **all** centered squared singular values within that component is at most $\exp(8e^{-12x})-1$. A rare label need not have a small norm before conditioning.

With $\alpha=\gamma$ proportional to $\Omega$ against Haar, $J$ is the stationary pair, $\sigma_i=\rho_i^t$, and the left side is $Z_{2t}$. On [SH170i §4](heat170i.md) and [UV235 §1](outside235.md), take inverse spacing $m$, even $B\sim m^{4/5}$, $h=nm^{-0.17}$, even $s\ge2M$, $M/m\to A_0>0$. The even-cube heat estimate there gives $\log Z_B\le h$ eventually. Then $d=O(m^{.97}\log m)=o(M)$ and the log stored bit count is $O(h)=o(n)$. At $t=M/2$ for even $M$, (6) costs at most $4h+o(1)$ in log **uniformly in the two boundary laws**. This uses no short-time worst-pin comparison from PC301. It improves on using an extensive log price for rare exteriors, but a known bound on ordinary heat alone does not assert (6) for arbitrary conditioning.

## 5. What remains after lifting

For the stationary pair at $t=M/2$ write $p_i$ for the label probabilities of $J'$ and $u_i,v_i$ for its two conditional densities given $i$ relative to its own first and second marginals. For $J'$ the excess in (6) is exactly
$$
  \sum_{i,j}p_i p_j
     \langle u_i-1,u_j-1\rangle_{J'_1}
     \langle v_i-1,v_j-1\rangle_{J'_2}.                              \tag{7}
$$
Expand the centered density $\sum_i p_i (u_i-1)\otimes(v_i-1)$. In particular controlling all labels **internally** leaves this entire term. At $s=2M$, a uniform upper on (7) strictly below $10/\sqrt{79}-1$ with fixed slack gives the ordinary [SD311 (1)](drift311.md) test by the multiplicative comparison, hence its all-side, all-wait bound and [UD311](unique311.md) conditionally on those arguments. Alternatively test (3) directly above $.79$ with fixed slack. These require the actual interacting weights.

For a two-state reversible chain with stationary weights $(1-\epsilon,\epsilon)$ and eigenratio $\rho$, use the true intermediate state as the label. Conditional independence is exact. The excess in (7) is $\rho^{2t}$ for **every** $0<\epsilon<1$. Erasing the rare label loses the entire excess even as $\epsilon\downarrow0$, while both full marginal laws remain correct if the joint law is replaced by their product. Taking $\rho=e^{-1/m^2}$ makes that excess tend to one and the purity tend to $1/2$. Taking $\rho=e^{-\mu/m}$ with $\mu>0$ gives a passing test at sufficiently large fixed $M/m$. A massless even oscillator grid at the prescribed aspect has $Z_M-1>.126>10/\sqrt{79}-1$ by [SD311 §6](drift311.md), and fails the ordinary purity there too. At logarithmically growing aspect the full massless grid violates [GA30.5](activation30.md#limits-and-discrimination). These controls are comparisons, with no Wilson hypotheses attached.

**Decision.** A common positive rule with the surviving metric encoded in its weights is possible. Stop trying to remove the metric by ordinary integral equivalence or to infer mixing from small conditional costs alone. Test the across-label term (7), including small $p_i$, or work directly on the interacting spectrum. The ordinary physical margin, a total interacting match, vacuum uniqueness on the limiting construction and the gap are open. See [source and replication tests](sources312.md).
