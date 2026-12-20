# CR114. The probability price of cheap opposite-row histories

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, same-family adverse reading of [round 113](sources113-slow.md) at 26cf3066d. Working mathematical argument. Independent and formal review remain open. No empirical or framework premise.

## 1. A trial law at the true pins

Use four-dimensional isotropic pure Wilson SU(2), half trace, probability Haar, spatial side $s\ge4$ and even time period $B\ge4$. Divide the full transfer with both magnetic halves and all temporal integrations by its actual Perron value, calling the result $R$. Write $Z_B=\operatorname{Tr}R^B$, $G_B=\log Z_B$. Let $P$ be the law of opposite rows $(X,Z)$ on this ordinary circle. Reveal the $N=3s^3$ links of $Z$ in any fixed order. A policy may choose the next unread index from the revealed $Z$ values and an independent seed. In this case include the seed in $P$. Always retain the full prefix. Let $q_i,p_i$ be the next-link densities under $P$, respectively retaining and omitting $X$. Use [HP113](history113.md)'s
$$
 \theta_i=\frac{q_i-p_i}{q_i+p_i},\qquad
 d_i=\frac12\int(q_i+p_i)\theta_i^2,\qquad D=\sum_i d_i.
$$
In sums without integrals evaluate $\theta_i$ at the realized value. Both densities are at most $b_*=C(1+\beta)^{3/2}$. Indeed at all other links fixed the conditional density has numerator $e^{a\cdot U}$ on unit quaternions with $|a|\le6\beta$. A cap of radius $(1+\beta)^{-1/2}$ at the maximum has Haar mass at least $c(1+\beta)^{-3/2}$ and loses at most three in the exponent. The desired densities are mixtures.

For **any** trial probability $Q$ with $D_{\rm KL}(Q\Vert P)\le k$ and $E_Q D\le h$, set
$$
 A=h+\frac{k}{\log(e+k/h)},\qquad
 U=5k+22 A\log(e+N b_*/A).
$$
Use $A=0$ at $h=0$, with its log product zero. Then
$$
                              G_B\le U.                             \tag{1}
$$
In particular $P(D\le h)\ge e^{-k}$ suffices by conditioning. No prediction is recomputed under $Q$. Allowing a choice of policy after seeing the pair also works if the relative entropy includes the choice. For example, if on an event of probability $e^{-k_0}$ some policy out of $r$ fixed ones has cost at most $h$, take a uniform prior on their indices and choose the first successful one under the conditioned trial. This costs $k=k_0+\log r$.

**Proof.** For the common row density $p$ put $\Lambda=\sum_i\log(q_i/p_i)$. Conditional on the independent seed, sequential factorization gives the log density of the pair against the product of its marginals, also for an adaptive policy. The next index is determined by the common prefix. The square root of the pair density is the kernel $R^{B/2}/\sqrt{Z_B}$. Hence
$$
 E_P e^{-\Lambda/2}
 =\langle\sqrt p,R^{B/2}\sqrt p\rangle/\sqrt{Z_B}\le e^{-G_B/2}.
$$
Use $E_Q f\le k+\log E_P e^f$, by Jensen on the density ratio. Thus $G_B\le2k+E_Q\Lambda$. At $h=0$, every next density agrees at $Q$-almost every reached prefix, giving $G_B\le2k$.

Take $h>0$. Under $P$ with $X$ known from the start, the conditional first and second moments of $\theta_i$ are $d_i$ and at most $2d_i$. Use $e^z\le1+z+(e-2)z^2$ for $|z|\le1$ and $e^{\lambda z^2}\le 1+(e^\lambda-1)z^2$ for $\lambda\ge0$. By successive conditioning the exponentials of
$$
 \sum_i\theta_i-(2e-3)D,\qquad
 \lambda\sum_i\theta_i^2-2(e^\lambda-1)D
$$
both have expectation at most one. Taking $\lambda=\log(e+k/h)$ yields
$$
 E_Q\sum_i\theta_i\le k+(2e-3)h,\qquad
 E_Q\sum_i\theta_i^2\le[3k+2(e-1)h]/\lambda\le4A .               \tag{2}
$$
This separate exponential tilt of the squares is where a rare history can save a logarithm.

For $L=\log(e+N b_*/A)$ put $Y_i=(\log(b_*/p_i)-L)_+$. On the ordinary marginal of $Z$ with the seed, $E_P(e^{Y_i}\mid Z_{<i},\text{seed})\le 1+b_*e^{-L}$ by integrating $\max(p_i,b_*e^{-L})$. This time omit $X$ before iterating. Therefore $E_Q\sum_iY_i\le k+N b_*e^{-L}\le k+A$. This simpler estimate needs no plaquette replication or tree order. Its price is the $b_*$ inside the logarithm.

Pointwise $\log(q_i/p_i)\le2\theta_i+4L\theta_i^2+Y_i$ by [HP113 (2)](history113.md). Indeed for $\theta_i\le0$ the linear part suffices, up to $1/2$ use the positive series of $2\operatorname{arctanh}$, and above $1/2$ the quadratic pays $L$. Combining the three estimates gives $G_B\le5k+(4e-6)h+A+16LA\le U$. This proof also works on finite alphabets with a strictly positive symmetric positive semidefinite transfer and the stated one-letter upper against probability reference.

## 2. Implications at the moving calibration

Use the same inputs, $s=m^{12}$, $S=s/m$, $B/m\sim C\log S$ and coupling as in [round 113 §1](sources113-slow.md). In particular $N b_*$ is polynomial in $S$. A sufficient early estimate is now
$$
                           k+A\log S=o(S).                           \tag{3}
$$
Indeed $A\log(e+Nb_*/A)\le A\log(e+Nb_*)+1/e$. For any fixed $0<\epsilon<1$, $h\le S^{1-\epsilon}$ permits **all** $k=o(S)$. Split at $k=S^{1-\epsilon/2}$. Above the split $\log(e+k/h)\ge (\epsilon/2)\log S$. Below it $A\le h+k$ suffices. This improves the probability scale of HP113.

Conversely, for the $E$ of [LM113 (1)](motion113.md) with $CE<2$, and every such $\epsilon$, at this same Wilson crossing
$$
                 P\{D\le S^{1-\epsilon}\}<e^{-c_\epsilon S}          \tag{4}
$$
eventually. Otherwise apply (1) with $k=c_\epsilon S$. The upper is $O((1+1/\epsilon)c_\epsilon S)+o(S)$, contradicting $G_B\ge c S$ when $c_\epsilon$ is small enough. This also holds for a union over $e^{o(S)}$ prespecified policies after reducing $c_\epsilon$. The improved exponential rate applies below the specified power threshold. It does not cover every $h=o(S/\log S)$.

For a sufficient late estimate take $q=(\log S+U)/S$, $L_0\to\infty$, $L_0q\to0$, $T=4\lfloor s/(4L_0)\rfloor$. With the balanced gauge-invariant bit change $\Phi_{1/16}$ at lag $m$ under that ordinary $T$ circle, it suffices that
$$
         \liminf \frac{\Phi_{1/16}}{\sqrt{L_0 q}}>
                             \frac{49\sqrt2}{17\pi}.                 \tag{5}
$$
Indeed $T\gg m\log S$ and [BH113 (3),(5)](heat113.md) give $d=Z_{T-m}/Z_T-1\le(1+o(1))L_0q$. For the common Gaussian cut there, let $\alpha=\arccos c$ for the angle between the two normalized rows. The separation probability is $\alpha/\pi$. Since $\sec\alpha\ge1+\alpha^2/2$ on $[0,\pi/2)$ by its second derivative, the mean separation on the actual pair is at most $\sqrt{2d}/\pi$. On independent rows the lower is $(1-Z_T^{-1})/2$ as in BH113. An unbalanced cut separates independent rows with probability at most $2(1/16)(15/16)$ and a balanced one with probability at most $1/2$. Thus
$$
  1-Z_T^{-1}\le \frac{15}{64}
               +\frac{49}{64}\frac{\sqrt{2d}}{\pi\Phi_{1/16}} .
$$
Under (5) the upper limit is strictly below $1/2$. Consequently $Z_{s/4}-1\le(Z_T-1)^{s/(4T)}\to0$. This argument accepts a finite ratio. With (3) the unselected bounded conclusion of [EP113](endpoint113.md) and [CR113 §5](critic113.md) applies as in the handoff, conditional on those arguments. Neither required Wilson input is proved.

**Two period checks.** On the separate [SA114 (2)](rectangles114.md) motion inputs use $M_*=m S/\log S$ instead of $S$ in (3)–(4), with $CE<21/11$ and $e^{-17E/4}<\delta$ for (4). The same proof works since $N b_*$ is still polynomial and the SA114 lower then reaches $cM_*$. In particular the probability of $D\le M_*^{1-\epsilon}$ is less than $\exp(-c_\epsilon M_*)$.

In the late test retain $T\gg B$ as in (5). For example, use a direct sum of a product of $\lfloor S\rfloor$ symmetric signs of energy one and an extra diagonal state of energy $S^{-2}$, always taking the true top. At $B/m\sim3\log S$, $G_B\to\log2$. At $T/m\sim\log\log S$ the sign partition $(1+e^{-T/m})^{\lfloor S\rfloor}$ dominates, hiding the extra state. Every fixed-balanced bit has a change probability bounded below at lag $m$, since the sign product has maximum nonconstant correlation bounded away from one by the one-sign formula in BH113 §5 and the product Walsh basis. Yet $Z_{s/4}\to2$. One may add a sufficiently small positive rank-one matrix at each finite size and renormalize, preserving all these tests by continuity of the finite joint probabilities and traces, using a slightly smaller balance on the unperturbed product. A period chosen too short can miss a state precisely because it is rare there. This is a transfer control, not a Wilson counterexample.

## 3. Why the two costs cannot generally be added without a logarithm

Fix $n\ge2$ and $0<a\le1/2$. A row group consists of two binary words of length $n$. For each label $y$ in $1,\ldots,n$, the second word has a single one at $y$. The first has a single one at $y$ with probability $a$, otherwise only zeros. Let $u_y$ be the vector of square roots of this conditional law on counting measure. These vectors are orthonormal. Take the tensor product over $M$ groups of
$$
       T_\delta=\sum_y u_y u_y^t+\delta 2^{-2n}{\bf 1}{\bf 1}^t .
$$
For $\delta>0$ this transfer is entrywise positive and positive semidefinite. Normalization uses its true top. Binary densities against uniform probability are bounded by two.

For each fixed $M,n,B$, let $\delta\downarrow0$. Then $G_B\to M\log n$. In each group the pair has the same uniform label and two independent row words conditional on that label. Read the first word of the opposite row before the second. Consider the event that every first word of that row has a one, of probability $a^M$. Until that one appears, the ordinary predictive probability of a one at $i$ equals $a/(n-(i-1)a)\le 2a/n$. The anchored probability is zero, except at $i=y$ where it equals $a$. After the trigger, both predictors know the label and agree for the rest of the group. Since $d_i$ is at most the total variation between the two predictions, each group costs at most $3a$. The finite supported histories and their positive-mass prefix predictions converge. Thus at a sufficiently small positive $\delta$ one has simultaneously
$$
 G_B\ge M\log n/2,\qquad
 P(D\le4Ma)\ge a^M/2 .
$$
Take $h=4Ma$, $k=M\log(1/a)+\log2$. As $a\to0$, $A$ is of order $M$, so the log term in (1) is of order $M\log n$. For $a=1/\log n$ and $M=n$ even an upper of order $k+h\log(e+N/h)+1$ fails. Here $N=2Mn$. This is a counterexample under the bounded conditional density hypothesis, outside Wilson theory. It explains why pricing the observed squared scores by their conditional means after selection would fail.

## 4. Removing the logarithm by changing the sampling law

There is an exact alternative that keeps the same two predictive densities and changes how the prefixes are drawn. Now a policy can also use $X$ from the start. At the selected index compute $p_i$ by conditioning on the specified earlier values alone, ignoring both the anchor and any information encoded in the choices of indices. Compute $q_i$ by also pinning $X$. The choice uses only $X$, earlier values and independent randomness. On the ordinary circle all densities are positive. With $m_i=(q_i+p_i)/2$ and $y_i=\sqrt{1-\theta_i^2}$, define
$$
 r_i=\frac{m_i y_i^2}{1-d_i}
     =\frac{2q_i p_i}{(q_i+p_i)(1-d_i)},\qquad
 C_0=\sum_i-\log(1-d_i).
$$
Draw $X$ from the ordinary row marginal and then $Z$ by the transitions $r_i$, writing $P_r$ for this law and $P_m$ for the corresponding law with transitions $m_i$. Then
$$
              e^{-3G_B}\le E_{P_r}e^{-C_0}\le e^{-G_B/2}.        \tag{6}
$$
Indeed $1-d_i=\int m_i y_i^2$. Under $P_m$ put $Y=\prod_i y_i$. Its second moment is exactly the middle of (6). Its first moment equals $\langle\sqrt p,H\sqrt p\rangle$ for $H=R^{B/2}/\sqrt{Z_B}$, since $m_i y_i=\sqrt{q_i p_i}$. Even at anchor-dependent index choices, for each fixed anchor and seed the successive $p_i$ factors telescope to $p(Z)$ as the pinned set grows. The $q_i$ factors telescope to the conditional density of $Z$ given $X$. Write $\tau=e^{-G_B/2}$ and take the positive unit Perron function $\psi$. Row Cauchy in $H\psi=\tau\psi$ gives $\sqrt p\ge\tau\psi$. The positive semidefinite operator $H$ dominates $\tau|\psi\rangle\langle\psi|$, so $\tau^3\le E_{P_m} Y\le\tau$. Use $(E Y)^2\le E Y^2\le E Y$.

Consequently $G_B=o(S)$ **if and only if** $P_r(C_0\le h)\ge e^{-k}$ for some $h+k=o(S)$, $h,k\ge0$. One direction gives $G_B\le 2(h+k)$. For the other use $h=k=3G_B+\log2$ and bound the expectation outside the indicated event by $e^{-h}$. In the short-period window of (4), (6) gives $P_r(C_0\le h)\le e^{h-cS/2}$ using $G_B\ge cS$. These are claims about the changed law. Replacing its probability by the true-pair probability in this logarithm-free test has no justification from (6). In §3 the realized trigger costs little under the true pair, but the harmonic mass of its position before normalization is at most $4a/n$.

At each link propose from $m_i$ and take two independent signs at that proposal, each with plus probability $q_i/(p_i+q_i)$ by the restricted-circle race in [RP113 §3](period113.md). Accept when they differ. The conditional chance is $y_i^2/2$, so the success probability is $(1-d_i)/2$ and the accepted value has density $r_i$. Repeating just that proposal until success has expected cost $O((1+b_*)/(1-d_i))$ restricted draws at the current prefix. Indeed each sign averages $b_*$ draws over $m_i$, and a failed trial restarts independently. Censoring a long run would require accounting for its bias. The method gives no efficient implementation of the microscopic pinned draws, no uniform bound on $1/(1-d_i)$ and no estimate making the required event frequent. The comparison uses the product mechanism of RP113 (3) with the ordinary marginal in place of a second anchor.

**A nonnegative direct read.** The middle quantity of (6), denoted $W$, can be measured under $P_m$ without the $r_i$ rejection loop. At each proposal draw two independent batches of $l=\lceil\sqrt N\rceil$ accepted race signs and let $a_i,b_i$ be their means. Keep all race randomness separate from the policy and future proposals. Use
$$
 D_* = \prod_i(1-a_i b_i),\qquad E D_*=W,\qquad E D_*^2\le eW .     \tag{7}
$$
At a fixed proposal put $x=\theta_i^2$. Each nonnegative factor has mean $1-x$ and second moment
$$
 (1-x)^2+2x(1-x)/l+(1-x)^2/l^2
       \le(1+l^{-2})(1-x)
$$
since $2/l\le1+l^{-2}$. Multiply conditionally on the full path and integrate. This costs $O((1+b_*)N^{3/2})$ expected restricted draws per attempt, plus the initial anchor. For $W\ge w>0$, independent repetition $\lceil e/(w\varepsilon^2\eta)\rceil$ times controls relative error $\varepsilon$ at failure probability $\eta$ by Chebyshev. The lower $w$ can be exponentially small. Reusing the first batch as the second replaces the factor mean by $(1-x)(1-1/l)$ and undercounts by a factor $(1-1/l)^N$.

## 5. Checks and limits

The actual order of conditioning matters in (2) and in the $Y_i$ bound. Nor does an existence argument under a trial law give cheap sampling. In the example a fresh ordinary pair sees all triggers only with probability approaching $a^M$. Under the original Wilson model the cost of an exact conditional draw is a separate question. A fixed massive free gas with mass $>3/C$ passes the early heat consequence and the late bit test of [BH113 §5](heat113.md). The massless Bose control with its zero oscillator removed violates the early consequence by [GA30](activation30.md). A symmetric sign of energy $S^{-2}$ can have bounded $D$ and bounded $G_B$ while failing (5), so one cannot drop the late test by this reasoning.

The search of the default branch for triangular discrimination and Bennett returned no hit. The open mass-gap PR screen included #10133 and #10114. Compare Steven R. Howard, Aaditya Ramdas, Jon McAuliffe and Jasjeet Sekhon, [Time-uniform Chernoff bounds via nonnegative supermartingales](https://arxiv.org/abs/1808.03204), abstract, for the exponential method. All estimates used here are derived above or in the linked branch notes. No claim of priority or interacting continuum identification. [Finite checks](critic114.py) test the prefix arithmetic and the cost of the counterexample. [Output](CRITIC114.txt).
