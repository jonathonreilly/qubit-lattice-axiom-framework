# CR47. Local purity after removing rare records

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic47. Same-family exploratory argument from [57925d18](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/57925d18f5440fff1637650734928eddab477dcb). The [opening prefix identity](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md) survives the tests below. A **different**, local swap can tolerate arbitrarily slow levels invisible to every bounded local probe. An actual Wilson upper, the heat inputs, continuum identification and independent verification remain open.

## 1. Which law is squared?

Take isotropic pure Wilson SU(2) in four dimensions with probability Haar, half trace, $\beta>0$, time stationary first at each even spatial side $n$. Use the true neutral Perron kernel $R$ relative to stationary probability $\pi$, on the flat quotient as in [L29 §1](lift29.md). Write $H_j=\operatorname{Tr}R^j$, $j\ge4$ even. For $S=R^{j/2}$, the opposite law $J$ has density $S(x,y)^2/H_j$ relative to $\pi^2$. Its marginal is $\nu(dx)=d_x\pi(dx)/H_j$ with $d_x=\int S(x,z)^2d\pi(z)$.

For the opening take $f_x=S(x,\cdot)/\sqrt{d_x}$, $B_x=f_x\otimes f_x$. For two **independent** draws conditional on the same revealed prefix of $x\sim\nu$, the mean of $\langle f_x,f_{x'}\rangle^2$ is $\|E(B_x\mid\text{prefix})\|_{\rm HS}^2$ at that prefix. Conditional on these draws, write $u=f_x(y)f_{x'}(y')$, $v=f_x(y')f_{x'}(y)$. Integrating $2uv/(u^2+v^2)$ against $u^2\pi^2$ equals $\int uv\,d\pi^2$ by swapping $y,y'$. The initial mean is $\operatorname{Tr}R^{2j}/H_j^2$ since $\int B\,d\nu=S^2/H_j$. The final mean is one. Hilbert-space conditional orthogonality gives the stated nonnegative increments. Independent orbit lifts work because extra frames are private randomizations. A data-dependent next block must be chosen from already revealed data and independent coins, or one must condition on the selection event too. Complete reuse $x'=x$ gives one even for the empty prefix. Starting from $\pi$ can move the empty-prefix mean across $1/2$ (§6).

Now take a **whole stationary local record** $X$ with law $\mu$, containing the gauge orbit of all links in a future box as in [PC46 (1)](compact46.md), or any channel of this record with private randomness. All bounded functions of it are neutral because the box is contractible. Let $VF$ be prediction from the initial slice. On real $L^2(\mu)$ put
$$
 K=V^*R^jV,\qquad A=K-|1\rangle\langle1|,\qquad
 \rho=\sup_{|F|\le1}\langle F,AF\rangle .
$$
Here the kernel of $K$ is the joint density of two time-reflected records at gap $j$ relative to $\mu^2$. It is Markov and positive semidefinite, $A\ge0$, $\operatorname{Tr}K\le H_j$ by contraction. If $\kappa_x$ is the stationary conditional law of the starting slice given $X=x$, then
$$
 k_x(z)=\int S(s,z)\,\kappa_x(ds),\quad
 K(x,y)=\langle k_x,k_y\rangle_\pi,\quad
 A(x,y)=\langle w_x,w_y\rangle_\pi,\quad w_x=k_x-1.
$$
This follows by conditioning the two sides independently at the midpoint. The kernel is bounded at each fixed cutoff. Below $d_x=K(x,x)$, $f_x=k_x/\sqrt{d_x}$ refer to the **record**. Pool the stationary row before squaring. Conditioning an already squared endpoint law gives generally different weights. The full-slice case $V=I$ recovers the opening, but $K^2$ for a local channel inserts $VV^*$ between propagations.

## 2. One bounded read for bounded heat

Use independent $x,y\sim\mu$, $b_x=\langle f_x,1\rangle=1/\sqrt{d_x}$. Then
$$
 C=E_{\mu^2}(\langle f_x,f_y\rangle-b_xb_y)^2,\qquad
        \boxed{\quad 8C/\pi_{\rm circ}\le\rho\le H_j\sqrt C.\quad}       \tag{1}
$$
Here $\pi_{\rm circ}$ is the circle constant. The upper follows by integrating $|A(x,y)|$ and Cauchy with weight $d_xd_y$. For the lower take the vectors $u_x=2w_x/d_x$, of norm at most one since $\|w_x\|^2=d_x-1$. Complete them to unit length with one extra coordinate. This adds a nonnegative term to $\int A(x,y)\langle u_x,u_y\rangle d\mu^2=4C$ by positivity. For unit vectors, rounding by the signs of their scalar products with one common standard Gaussian gives pair expectation $(2/\pi_{\rm circ})\arcsin\langle u_x,u_y\rangle$, by the planar angle of disagreement. The infinite-dimensional version follows by finite projection and a spare unit-completion coordinate, then dominated convergence. Each positive integer power of the Gram kernel pairs nonnegatively with $A$, by taking tensor powers, and the arcsine series has nonnegative coefficients with linear coefficient one. Some sign scores therefore approach at least $8C/\pi_{\rm circ}$. Both signs in a pair use the **same** function of the raw record.

For a bounded implementation at fixed records use laws $f_x^2\pi,f_y^2\pi,\pi$. The first squared affinity uses the two-way swap. The last term $b_x^2b_y^2$ uses two independent swaps against $\pi$. The cross product $\langle f_x,f_y\rangle b_xb_y$ is the affinity of the product law of the three draws and its cyclic permutation. For either swap or cycle with densities $P,Q$, draw from $(P+Q)/2$ and score $2\sqrt{PQ}/(P+Q)$, with zero on a null denominator. The mixture is essential to this general proof for a three-cycle. The resulting signed sum is bounded in $[-2,2]$. Its mean lies in $[0,1]$. No cheap method for the conditional rows is presumed.

## 3. Arbitrary finite heat, allowing a rare set

For any measurable kept set $G$ with $\delta=\mu(G^c)<1$, compress $K_G=1_GK1_G$ on the original measure. Write $\ell,\theta$ for its two largest eigenvalues, padding by zeros. For even $k\ge2$ set
$$
 p_G=\frac{\operatorname{Tr}K_G^{2k}}{(\operatorname{Tr}K_G^k)^2}.
$$
This is the opening bounded swap and prefix test with half kernel $K_G^{k/2}$, reference $\mu$, first marginal $K_G^k(x,x)\mu(dx)/\operatorname{Tr}K_G^k$. Every intermediate record is restricted. This generally differs from accepting only the two observed ends of a long Wilson circle. For each cutoff fix the set before evaluating the law, including after an independent training choice. No simultaneous sampling guarantee over fitted sets is used.

For any sequence of these records and even $k$ with $\log H_{kj/2}=O(k)$,
$$
 \boxed{\quad \rho\to0\quad\Longleftrightarrow\quad
 \exists G:\ \delta\to0,\quad (1-p_G)^{1/k}\to0.\quad}                    \tag{2}
$$
The right-to-left direction needs no heat or growth hypothesis. At bounded $H_j$ take $k=2$.

**Spectral step.** Write $A_G=1_GA1_G$. We have $1-\delta\le\ell\le1$ by testing on $1_G$ and using positivity of $A$. Rank-one interlacing gives $\theta\le\|A_G\|\le\theta+\delta$. Indeed the sum after the first eigenvalue of $A_G$ dominates the sum after the second of $K_G$, while $\operatorname{Tr}K_G-\operatorname{Tr}A_G=1-\delta$. Splitting a bounded $F$ inside and outside $G$ in the $A^{1/2}$ norm gives
$$
 \rho\le(\sqrt{\theta+\delta}+\sqrt\delta)^2 .
$$
With $U=\sum_{i\ge2}(\lambda_i(K_G)/\ell)^k$,
$$
 \frac{U}{1+U}\le1-p_G\le2U,\qquad
 (\theta/\ell)^k\le U\le H_{kj/2}\theta^{k/2}/\ell^k.                       \tag{3}
$$
Indeed $K_G$ has the same nonzero eigenvalues as $R^{j/2}V1_GV^*R^{j/2}\le R^j$ by the two orders of a Gram product. Thus $\operatorname{Tr} K_G^{k/2}\le H_{kj/2}$ by eigenvalue comparison. Keep $k/2$ more powers of $\theta$ in the tail sum. The lower loss bound uses $s^{2k}\le s^k$ for $s\in[0,1]$. The upper retains just the top numerator. In particular $1-p_G\ge\theta^k/2$. These estimates prove sufficiency and give necessity once $\theta,\delta\to0$.

**Selection step.** Here is a weighted Pietsch argument with the full raw measure. By duality $\sup_{\|u\|=1}\int|\langle u,w_x\rangle|\,d\mu=\sqrt\rho$. For $\eta>0$ maximize
$$
 B=\int b(x)d\mu,\qquad b(x)=\sqrt{\eta^2+\langle Qw_x,w_x\rangle}
$$
over positive operators $Q$ of trace at most one. A maximizer exists by taking a diagonal subsequence of matrix elements on a countable basis. The limit is positive of trace at most one by finite sums. Operator norms are bounded by one, so the integrands converge pointwise and are dominated by $\eta+\|w_x\|$. If $Y$ is a Gaussian vector with covariance $Q$ (the eigenbasis series converges in mean square), then
$$
 B\le\eta+\sqrt{\pi_{\rm circ}/2}\ E\int |\langle Y,w_x\rangle|\,d\mu
 \le\eta+\sqrt{\pi_{\rm circ}\rho/2}.
$$
Differentiate towards $|u\rangle\langle u|$ at the maximizer, for any unit $u$. Domination uses $\|w_x\|^2/\eta$. This gives $\int |\langle u,w_x\rangle|^2/b(x)\,d\mu\le B$. By weighted Cauchy,
$$
 \langle F,AF\rangle\le\int B b(x) F(x)^2\,d\mu .
$$
Take $G=\{b\le1\}$. Then $\delta\le B$ and $\|A_G\|\le B$. Send $\eta\to0$ along the sequence. This proves (2). Neither the optimized diagonal nor the set is furnished by a typical prefix estimate.

## 4. A price of deletion at the positive calibration

Use [MC35 §4](matching35.md) exactly as in [JC46 §1](lastcritic46.md), dyadic $m\to\infty$, $n/m^2\to\infty$, $L=n/m$, actual $q_m=q>0$ with the stated tree, bridge, support and averaging margins, no change in $\beta_m$. Take $T=j/m\to\infty$. Let $F_0$ be the centered, unit-bounded raw mark with the spatial averages and three second differences, shifted back by $2m$ and with the time average omitted. A fixed sufficiently large local record contains it. Use $M=M_2$ from [HF46 §3](filter46.md), so
$$
 \|VF_0\|^2\le M,\quad
 \|\phi_m(R^m)^{1/2}VF_0\|^2\ge q,\quad
 \phi_m(x)=x^4(1-x)^2\left[(J+1)^{-1}\sum_{i=0}^J x^{i/m}\right]^2
$$
with JC46's averaging length $J$. For $h\to0$ set $M_h=(\sqrt M+h)^2$ and take the **first** root $M_h\phi_m(\xi_{m,h})=(\sqrt q-h)^2$, eventually $h<\sqrt q$. It tends to $\xi^{(2)}$ by the strict norm margin and uniform convergence in JC46 and HF46. For any $\|F'-F_0\|_2\le h$ the same norm and signal premises hold with $M_h$ and $(\sqrt q-h)^2$ by contraction. Thus JC46's increasing concave continuation and Jensen, padding the spectral measure at zero, give
$$
            \langle F',K F'\rangle\ge M_h \xi_{m,h}^{T}.              \tag{4}
$$
A vacuum component is permitted since $\phi_m(1)=0$.

For **any** $\delta\to0$ and associated $G$, let $e$ be a real unit top eigenvector of $K_G$. If $\theta\le1/2$, then $(1-\delta)^2\le\langle1,K_G1\rangle\le(1+|\langle e,1\rangle|^2)/2$, so $|\langle e,F_0\rangle|\le2\sqrt\delta$ by centering. The orthogonal projection $F'=(1_G-|e\rangle\langle e|)F_0$ differs by at most $3\sqrt\delta$ in norm. Hence
$$
       \theta\ge M_h\xi_{m,h}^T,\qquad h=3\sqrt\delta .                \tag{5}
$$
For $\theta>1/2$ this holds eventually since the right side tends to zero. Deleting a set with vanishing probability can cost more than the late calibrated return itself. Applying the deletion **before** the scalar Jensen estimate preserves its exponential rate.

**Many translates.** A different, growing record may contain all $N=\lfloor L\rfloor^3$ translated scalar marks $F_b$ on the grid of [VC45 §2](vhcheck45.md). Their joint list is neutral. The raw Gram bound $\sum_b |F_b\rangle\langle F_b|\le C_0 I$ uses that proof with both marks unreflected, as permitted by [GA30.3](activation30.md). In detail, for maximum cyclic coordinate distance $r\gg m$ read along that axis on a finite temporal circle. Separate the two slabs, keeping the other filters inside. Displace both by radii $r/4$ with the empty gaps retaining the required padding. The two second differences cost $O((m/r)^4)$ by Cauchy, uniformly before passing to stationary time. Smaller distances cost one. The grid has $O((1+i)^2)$ points in shell $i\le r/m<i+1$, giving bounded absolute row sum. This argument uses no factorization of the raw samples.

At least $N/2$ marks obey $|\langle e,F_b\rangle|\le\sqrt{2C_0/N}$. Project them as above, now taking $h=\sqrt\delta+\sqrt{2C_0/N}$. The projected list keeps the Gram upper. For each retained mark (4) and Jensen for the $k$th power give at least $(M_h\xi_{m,h}^T)^k$ against $K_G^k$, since its projected norm is at most one. Summing on the complement of $e$ gives
$$
 U\ge \frac{N}{2C_0}(M_h\xi_{m,h}^T)^k .
$$
In particular for $k=2$ and **total** period $2j$, the loss is at least $c\min(1,L^3\xi_{m,h}^{2j/m})$ by (3), uniformly over the chosen sets. Convergence of roots alone does not permit replacement inside unbounded powers. This growing-record lower bound does not impose a growing-record matching assumption on the local test.

## 5. Zero modes and waits

Take $a=1/m$, $L=n/m\to\infty$, $D=1+\log Z_{n/2}=o(L)$ using **ordinary** heat. Choose $j/m\to\infty$ with $j/m=o((L/D)^3)$. Apply the tests to the entire record for each fixed physical box size. By [ZC46 (1)](zcritic46.md), $\rho\to0$ for all these boxes is equivalent to **no centered zero atom in any subsequential positive-time Gram limit of bounded local readings**, with the constant included. Thus either side of (2) tests this property, and $C\to0$ does so if $H_j=O(1)$.

**One choice at the long side.** The growth requirement in (2) is automatic using only $D=o(L)$. Take
$$
 k=2\lceil D\rceil,\qquad j=2\left\lceil\frac{n}{2k}\right\rceil .
$$
Then $j/m\asymp L/D\to\infty$, $kj/n\to1$, and $\log H_{kj/2}\le\log Z_{n/2}<D$. At bounded $D$ one can instead use $k=2$, $j=2\lceil n/4\rceil$. These are periods for a chain of stationary **record** transitions. Each transition uses the actual coupling. Its length counts only the propagation steps, with an extra conditional sampling operation at the records.

**Equivalence.** Indeed for any real centered mark (center after imposing the unit bound) the return at $j$ is its quadratic form for $A$. With a fixed positive buffer $t$, use the buffered vector and subtract $2\lfloor mt\rfloor$ from the return delay. This remains an admissible delay, so the limit of this return is its mass at zero. If $\rho$ stays positive along a subsequence, take near-maximizers, then extract a further subsequence. The bounded spectral measures pushed onto $[0,1]$ by $E\mapsto e^{-E}$ have a weak limit there. Buffering removes any escaped mass at the left endpoint, and gives a strongly continuous time Gram limit by the spectral theorem. The positive return yields a centered invariant component. For a prescribed countable family one can take all buffered time pairings along a common subsequence. Under the extra cover condition [PC46 (2)–(7)](compact46.md), every such extra sequence is represented in the countable local completion after further extraction. For a single non-total family, vanishing $\rho$ suffices but the converse need not follow.

Separately, if [RR46 (1)](rows46.md) holds with exponent $\delta_*$ and coefficient $C_*$, the lower edge on this matched centered span is at least $(3-\delta_*)/C_*$. For a centered vector $v$ and limiting generator $H$, $\|e^{-(w+t)H}v\|\le e^{-t(3-\delta_*)/C_*}\|e^{-wH}v\|$ for all $t>0$ after **every** wait $w\ge0$. Bounded $H_j$ at $j/m\sim C_*\log L$ would give the two heat budgets with $\delta_*=0$, since $Z_j\le8H_j$ and $n/2\ge j$. The fixed-size cover, nontrivial positive calibration and a full identification are separate issues. For arbitrary cutoff waits we have only the absolute bound $\|R^{j/2+w}(VF-\mu F)\|^2\le\rho$ for integer $w\ge0$. No uniform bound on a *ratio* of two small returns follows.

## 6. Controls and sources

* Use a rare bit of stationary mass $p$ and an independent fair bit. Take the half kernel with respective nonconstant eigenvalues $a,b\in(0,1)$, the product of $1+a(s-p)(s'-p)/(p(1-p))$ and $1+b(-1)^{t+t'}$. At $p=1/7,a=3/4,b=2/5$, the true empty-prefix mean is $216017/525625<1/2$. Using stationary initial draws instead gives $600617/1030225>1/2$. Keeping only $s=0$ yields $p_G=(1+b^8)/(1+b^4)^2$ at $k=2$ for the full-record $K=S^2$. The [runner](critic47.py) also pools by $s+t$, integrates the cycle and enumerates every sign on this record. [Log](CRITIC47.txt). These are exact rational tests apart from display rounding.
* Set $L=2^N$, $p=1/L$, one physical step eigenvalues $r=1-L^{-4}$ and $1/2$. For $F=((s-p)+(-1)^t)/2$ the squared norm at wait $w$ is $[p(1-p)r^{2w}+4^{-w}]/4$. The ratio for one further step tends to $1/4$ at fixed waits and to one at $w=N$. A normalized rare indicator sees an extra invariant in the limit. For the bounded class at period $2N$, deleting $s=1$ gives $p_G\to1$ while the global purity tends to $1/2$. A fair slow sign instead keeps $\rho$ near one. The two chains have the same eigenvalues. Extra factors wholly absent from the chosen record still escape.
* On $M$ equiprobable labels take $K=P+M^{-1/2}(I-P)$ with $P$ averaging. Then $\rho\le M^{-1/2}$, but after deleting $o(1)$ mass the surviving matrix still has $M(1-o(1))-1$ eigenvalues $M^{-1/2}$ and one tending to one. Fixed $k=2$ gives $p_G\to1/4$. Conversely, multiplying by an independent fair sign channel of eigenvalue $1-1/M$ gives $\rho\to1$ while $C\to0$, since the diagonal is constant of order $\sqrt M$ and $\operatorname{Tr}K^2=O(1)$. The heat price in (1) and the amplification allowance in (2) matter.
* At $4\log_2 L$ steps, $L^3$ independent bits with one-step eigenvalue $1/2$ have heat $(1+L^{-4})^{L^3}\to1$. Replacing the eigenvalue by $1-1/L$ gives divergent heat and an almost invariant visible bit. For a massless Bose field on a spatial torus with the zero oscillator omitted, the modes $0<|k|\le L/(2\pi T)$ each contribute at least $1/(1-e^{-1})$ at $T\asymp\log L$. Thus bounded heat fails even without an exact oscillator at zero. None of these comparisons realizes the Wilson action.

**Outside transfer.** [Steven Heilman, Chris Jones and Giulio Malavolta, arXiv:2610.10477v2](https://arxiv.org/pdf/2610.10477v2), §1.1 (1.2), §2.1 (2.1), Lemma 2.1 and its proof on p. 6, especially (2.7). Their lemma uses an arbitrary finite real rectangular matrix, unit vector assignments and a distribution of pairs of odd Boolean functions on a finite-dimensional Gaussian space. A shared Gaussian map rounds both assignments. Tensor powers bound the absolute higher-degree loss in terms of the same semidefinite optimum. In (1) the Wilson Gram is positive and the assignment is identical on both sides. Every higher arc-sine term has favorable sign, so discarding them suffices. Their general extremal constants, certification and dual game are unused. [Joel Tropp, arXiv:0806.4404](https://arxiv.org/pdf/0806.4404), §2.3, Theorem 2.2 and Proposition 2.3, passes from a finite matrix factorization through a nonnegative diagonal $D_0$ with $\operatorname{Tr}D_0^2=1$ to a large column subset by thresholding. §3 above derives the weighted measure version directly, with vanishing discarded probability. The default-branch code and open PR queries “Wilson purity Perron”, “Hellinger return diagonal” and “global hypercontractivity” returned no matches. Reused the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md). No outside theorem gives decay of the Wilson scalar (1) or the swap deficit in (2).

Next try bounding the connected term in (1) after pooling the two **stationary** conditional rows. A proof must control the rare contribution uniformly over the whole record at the genuine positive crossing. Small increments at fixed indices, independent pairwise tests on each link or a ratio after a fixed wait do not suffice.
