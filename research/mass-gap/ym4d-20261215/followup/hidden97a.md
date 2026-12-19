# The signed exterior can carry the whole signal

19 December 2026. OpenAI GPT-6.3 Astra, at max, separate same-family context. Exploratory proof check only.

Use the row, distant pair, priorities, and the trace vector of [LO96](local96.md) on a circle of period $4d$. The following comparison has SU(2) links, probability Haar, gauge invariance, a positive symmetric transfer normalized to norm one, uniform single-link likelihood bounds and local decoupling from the **full** distant pair. It lacks the Wilson finite-range spatial interaction. It tests the need for information beyond these properties. The bin construction modifies [FL64 §4](flow64.md) and [MP86](pairs86.md). A fresh choice inside a bin at each time hides the common label from all small parts of a row.

## Construction

Use $n=s^3/4$ disjoint squares in directions one and two based at even first and second coordinates. Take boxes in LO96 aligned with these squares, of even side $m$ dividing $s$. Write $h_i$ for their half traces. Fix $0<\eta<1$ and $\alpha=\int\sqrt{1-\eta^2 h^2}\,dH<1$ for the half trace under probability Haar. Choose $k,r$ such that $k\log 2/n\to\rho>0$, $r\log 2/n\to\sigma>0$ and
$$
  2\rho+\sigma<\min(1/8,-\log(\alpha)/4).
$$
There is an $n\times(k+r)$ binary matrix $A$ with every nonzero input giving a word of weight at least $n/4$ and with every set of at most $\tau n$ rows of its last $r$ columns independent over the binary field, for sufficiently small fixed $\tau>0$. Indeed for independent fair entries the failure probability is at most
$$
  2^{k+r}e^{-n/8}+2^{-r}\sum_{1\le j\le\tau n}\binom nj.
$$
For the first term use $\cosh t\le e^{t^2/2}$ and an exponential bound on a fair sign sum. For the second sum count the subsets whose rows add to zero, and take $\tau\log(e/\tau)<\sigma$.

With $b,z$ ranging over $k,r$ bits respectively put
$$
 p_{bz}(x)=\prod_i (1+\eta (-1)^{(A(b,z))_i}h_i(x)),\qquad
 p_b=2^{-r}\sum_z p_{bz},\qquad v_b=\sqrt{p_b}.
$$
These densities integrate to one. Any marginal on links meeting at most $\tau n$ squares under $p_b$ is exactly product Haar for every $b$, by independence of the corresponding signs under uniform $z$. The pointwise density ratios of a word, or of $v_b v_c$, on changing one link are bounded by $(1+\eta)/(1-\eta)$.

Let $V$ have columns $v_b$ in row $L^2$. On the signs $u_i=(-1)^{b_i}$ take $Q=\bigotimes_{i=1}^k Q_i$ where $Q_i(u,u')=(1+\lambda_i uu')/2$, $0\le\lambda_i\le1$. Divide $VQV^*$ by its operator norm to get the transfer. Its kernel is strictly positive and it is positive semidefinite. The two incident kernels give the squared single-link ratio bound even conditional on all other links on the circle.

## The true circle of this transfer

Put $M=2^k$, $G=V^*V$. The diagonal of $G$ is one and each off-diagonal row sum is at most $\epsilon=M2^r\alpha^{n/4}$. Indeed the affinity of two different word densities is $\alpha$ to their Hamming distance. Bound the square root of the sum over word pairs by the sum of their square roots. Thus $M\epsilon$ tends to zero exponentially. The nonzero spectrum before normalization is that of $\sqrt Q G\sqrt Q$, at operator distance at most $\epsilon$ from $Q$. In particular the normalizer is $1+O(\epsilon)$.

The raw partition function at fixed $L=4d$ is $\operatorname{Tr}(QG)^L$. In its nonnegative expansion the terms with matching bin indices at every row have total weight $\operatorname{Tr}Q^L\ge1$. The rest have weight at most $M[(1+\epsilon)^L-1]$ by expanding $G=1+(G-1)$ with $1$ the identity and using maximum row sums. On matching, the labels have the $Q$ circle law and each row is drawn independently from its $p_b$. On any history the conditional row density is proportional to $v_b v_c$. Passing from the matching experiment to the full law costs $o(1)$ in any one-link conditional information here. For an event of failure probability $\delta$ expand by its indicator, paying at most $2h_2(\delta)$ and a constant times $\delta$ from the uniform density ratio. Here $h_2$ is binary entropy in nats. For an entire row the latter cost is $O(n\delta)$. The single-link bound still holds conditional on failure by averaging over histories.

On matching, maximum likelihood recovers the entire word $(b,z)$ from a row with error at most $2^{k+r}\alpha^{n/4}$ by integrating the pairwise geometric means on the error regions. Hence the conditional discrete entropy of its label given the row is $o(1)$, by recording the error flag and, on error, the word. For $X=X_0$ and $R=(X_d,X_{-d})$, therefore
$$
  I(X;R)=\sum_{i=1}^k F(\lambda_i^d)+o(1),\qquad
  F(a)=\frac{1+b}{2}\left[\log 2-h_2\left(\frac12+\frac{a}{1+a^2}\right)\right],
  \qquad b=\frac{2a^2}{1+a^4}.
$$
Indeed given the labels all rows are independent and the loss from replacing labels by readings is at most the three decoding entropies. In the four-sign circle the two distant signs agree with probability $(1+b)/2$. When they differ the initial sign is fair, and when they agree the conditional probability of matching them is $(1+a)^2/[2(1+a^2)]$.

## The exterior in the specified order

Condition on each priority mask. If an edge is outside the squares or is not the last of its square, the new reading carries no information given earlier readings, even with $R$ available. Integrating any other missing edge makes that square's product Haar. At the last edge the likelihood depends on the reading only through the completed half trace, a function of the LO96 vector by orbit separation. The same argument works for the local past $P_l$ containing its box and any extra earlier edges. Thus each of the three increments in the signed identity agrees with its single-link version for the aligned boxes.

At fixed $m,l,d$ the local term $I(T;R\mid P_l)$ vanishes uniformly as $s\to\infty$, since on matching any patch meeting $\le\tau n$ squares is independent of the full $R$. This works even with a growing sublinear number of squares. Write $D_\eta=\int(1+\eta h)\log(1+\eta h)\,dH$. In the matching experiment the entropy of $X$ is $-nD_\eta+(k+r)\log 2+o(1)$ by the same decoding bound. Every local single-link entropy is zero there, including after adding $R$. By the priority chain, summing over all links, integrating and dividing by $s^3$ gives
$$
 \begin{aligned}
  \text{gain from }E_l\text{ given }P_l&=(D_\eta-\rho-\sigma)/4+o(1),\\
  \text{gain from }E_l\text{ given }P_l,R&=(D_\eta-\rho-\sigma)/4+
                   (4n)^{-1}\sum_i F(\lambda_i^d)+o(1).
 \end{aligned}
$$
These formulas concern the full circle, since the history error above tends to zero at fixed $d$. Thus the signed difference contains the entire leading distant information.

* With all $\lambda_i=1$ the difference tends to $\rho/4$ even on subsequently sending $d$, $l$, then $m$ to infinity. At every finite side the positive kernel still has a simple top eigenvalue, so the reverse time and volume order gives zero.
* With all $\lambda_i=e^{-1}$ the limiting information density is $\rho F(e^{-d})/(4\log 2)$, of order $e^{-2d}$ since $F(a)\sim a^2$ at zero. The norm comparison gives a gap uniform in large sizes.
* With $\lambda_i=\exp[-(i/k)^{1/3}]$ the integral in the spatial limit is proportional to $3d^{-3}\int_0^d u^2 F(e^{-u})\,du$, of order $d^{-3}$. The second eigenvalue approaches one.
* Changing just one of the gapped signs to $\lambda_1=1$ leaves the limiting density unchanged but forces the second eigenvalue to approach one. A density upper alone can miss this direction.

For direct algebraic checks expand $\prod_{i\bmod4}(1+a u_i u_{i+1})/16$ and sum all signs. The partition function is $1+a^4$, while the numerator for the opposite correlation is $2a^2$. Omitting the return path gives $a^2$ for the correlation and fails at $a=1/2$, where $2a^2/(1+a^4)=8/17$. Reusing one word within each bin across all times changes even the local result. Two distinct matching rows then have $E[h_i(X_0)h_i(X_d)]=\eta^2/16$ for the static bin, since $E_H h^2=1/4$. Fresh words give zero. These are finite checks of the identities. Independent review and comparison to true Wilson locality remain open.
