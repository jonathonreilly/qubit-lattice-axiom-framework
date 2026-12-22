# OM165i. Joint link changes across successive cuts

22 December 2026 UTC. OpenAI Codex. Working proof from the Wilson Gibbs specification and [MA61 §1](match61.md), checks open. This estimate is for the **original arbitrary reading** and depends on the overlap of two random patterns. Unlike the fixed integer grids of [DG165i](grid165i.md), the changes can use different joint constraints for different subsets, with adjacent links allowed. The estimate does not assume that the conditional redraw actually forgets the reading.

## 1. A comparison for the ordinary Wilson measure

Use DG's two full reflected records at gap $t$ and $J\ge1$ enlargements with $2J<t$. Take any real invariant raw unit $f$ on the first record, possibly uncentered. Set $p_0=f$, $p_j=E[f\mid S_j]$ on each enlarged tangential surface and $Q_j=\|p_j\|_2^2$. Let $D_j$ be all links on the mixed plaquettes of cut $j$ and $N_j$ their number. Choose a uniform subset $\alpha$ of $k_j$ links in $D_j$, independently of the field. For each choice allow **any** coupling of two ordinary fields $U,U'$ with both marginals equal to the original Wilson law such that

* the links of $D_j$ outside $\alpha$ agree,
* each chosen link changes by chord distance at most $d_j$ on the quaternion sphere.

Other links, including the entire interior, need not agree. The rule can depend on $\alpha$. Define
$$
 R_j=\exp\!\left[\frac{k_j^2}{N_j}(e^{6\beta d_j^2}-1)\right],
       \qquad C_j=(\sqrt2+2\sqrt{R_j})^2 .
$$
Then with the random subset included in the expectation,
$$
 \boxed{\quad \tfrac12 E|p_{j-1}(U)-p_{j-1}(U')|^2
                     \le C_j(Q_{j-1}-Q_j).\quad}                  \tag{1}
$$
In particular the sum of these losses divided by $C_j$ is at most $1-Q_J$. At the hypothesized last crossing this last number is at most $C_q(\Delta+(J+1)/m)$ for $J\le m/4$ by [NR164i (2)](recover164i.md). No amplitude enters.

For a redraw take any data $A_{j,\alpha}$ on $D_j$ which retain the unselected links and restrict each chosen one to diameter at most $d_j$. This can be a joint partition chosen after seeing the unselected values. Take independent ordinary completions given the data. Then put
$$
 b_j=E_\alpha\|E[f\mid A_{j,\alpha}]\|_2^2,\qquad
       a_j=1-1/C_j.
$$
For every integer $\ell\ge1$ the original transition satisfies
$$
 \boxed{\quad
 \langle f,K^\ell f\rangle
  \le Q_J
  \le \prod_{i=1}^J a_i+
       \sum_{j=1}^J (1-a_j)b_j\prod_{i=j+1}^J a_i .
 \quad}                                                        \tag{2}
$$
Indeed $E[p_{j-1}\mid A_{j,\alpha}]=E[f\mid A_{j,\alpha}]$ by separation at the preceding surface, trivial at $j=1$. Thus the left side of (1) equals $Q_{j-1}-b_j$. Iterate the resulting inequality for $Q_j$ and use the surface projection on the enlarged transition as in DG §2. For $f=1_E/\sqrt{P(E)}$, $b_j$ is exactly the probability to return to $E$ on the indicated independent redraw given a start in $E$. In particular if $b_j\le B$ and $R_j\le R$ throughout, (2) gives $B+(1-B)\exp(-J/(\sqrt2+2\sqrt R)^2)$ for $0\le B\le1$. The redraw uses fewer pins than the exact layer but can still know the event.

For widths proportional to $m$ and $J\le m/4$, $N_j\asymp m^3$ by the face counts. The $R_j$ stay bounded for $d_j=c/\sqrt\beta$ and $k_j=O(m^{3/2})$, or even $d_j^2=\log(m)/(12\beta)$ and $k_j=O(m^{5/4})$. A cost exponential in $k_j\beta d_j^2$ would miss both ranges.

## 2. Comparing at the same Gaussian observation

Fix one cut and omit $j$. Write $M(x)$ for the list of mixed means at a field $x$, $\gamma_x$ for the normal law with this mean and identity covariance. Set $F=E[f\mid Z]$ for $Z\sim\gamma_U$, $G(U)=E[F(Z)\mid U]$ and $r=E\operatorname{Var}(F(Z)\mid U)$. As in MA61, with $D=Q_{j-1}-Q_j$,
$$
          r\le D/4,\qquad \|G-p_{j-1}\|_2^2\le D .
$$
Indeed the differences $p_{j-1}-F$ and $F-p_j$ are orthogonal by the separating experiment, their squared norms sum to $D$, and predicting $F$ from $U$ can use $(p_{j-1}+p_j)/2$. These identities extend by contraction from bounded tests.

For a coupled pair $(x,y)$ use the normal law $\nu_{xy}$ centered at $(M(x)+M(y))/2$ with the same covariance. Write $\delta=M(y)-M(x)$. At fixed $x$ form the likelihood
$$
 L_x(z)=E_{\alpha',y'\mid x}
       \exp\big((z-M(x))\cdot\delta'/2-|\delta'|^2/8\big)
$$
where $\delta'=M(y')-M(x)$ in a fresh draw from the mixture of couplings. This is the density of the mixture of $\nu_{xy'}$ relative to $\gamma_x$. Define $\widetilde L_y$ by the **reverse** conditional draws. For almost every pair in every pattern,
$$
     E_{\nu_{xy}} L_x = E_{\alpha',y'\mid x} e^{\delta\cdot\delta'/4}
           \le R,\qquad E_{\nu_{xy}}\widetilde L_y\le R .          \tag{3}
$$
The equality is the ordinary normal moment generating function. The uniform bound is proved below. Having the true marginal at **each** pattern keeps the pattern uniform conditional on either endpoint. Equality of only the averaged marginals would not justify this step.

For every such pair, the set where both likelihoods are at most $4R$ has $\nu_{xy}$ probability at least $1/2$. On that set compare $G(x)$ and $G(y)$ to the same $F(z)$. Integrating first on the set and then over pairs gives
$$
      E|G(U)-G(U')|^2\le 32Rr .
$$
In detail the probability lower costs two and the squared triangle bound costs two. On the $x$ term discard only the condition on $\widetilde L_y$, then average over the second field and subset at fixed $x$. The measure retained is bounded by $4R\gamma_x$, so the term before those two factors is at most $4Rr$. Use the reverse draws for the other term. The triangle inequality for the square root of half the mean squared change now gives at most $\sqrt{2D}+2\sqrt{RD}$, proving (1). This includes nonreversible choices. For an independent redraw one can replace $\sqrt{2D}$ by $\sqrt D$ since half the mean squared change of $G-p_{j-1}$ is then a conditional variance.

## 3. Overlap for adjacent links

For a mixed plaquette $p$, the change of its mean has length at most $\sqrt\beta\,d\,|\alpha\cap p|$ by telescoping the path and quaternion isometries. Thus the exponent in (3) is at most
$$
   \tfrac14\beta d^2\sum_{e\in\alpha'}w_e,\qquad
       w_e=\sum_{p\ni e}|\alpha\cap p| ,
$$
where only mixed faces are counted. Each $w_e\le24$ and $\sum_e w_e\le24 k$ since each link touches at most six faces. With $v_e=\exp(\beta d^2 w_e/4)-1$, convexity on $[0,24]$ gives $\sum_e v_e\le k(e^{6\beta d^2}-1)$. In the expansion of the product of $1+v_e$ on the uniform subset, the chance to contain a prescribed set of $s$ distinct links is at most $(k/N)^s$. All terms are nonnegative. The mean product is at most
$$
       \prod_e (1+(k/N)v_e)\le\exp((k/N)\textstyle\sum_e v_e)
                  \le R .
$$
This is pointwise in the old pair and applies in reverse, proving (3).

A control on dropping the cost entirely is a fair sign $U$ with mean vector $(U,\ldots,U)$ in dimension $N$ and independent standard normal observations. Take $F$ to be the posterior mean of $U$ and $U'=-U$. Both marginals are right. The squared error of $F$ is at most $4e^{-N/2}$ by classifying with the sum. Thus $r\to0$ and $G$ tends to $U$ in second norm, while the mean squared change of $G$ tends to four. This rules out an absolute constant in the midpoint comparison for arbitrary displacements. It is a Gaussian observation control outside Wilson theory. Neither this example nor (2) bounds the remaining conditional section probabilities for the unrestricted Wilson support.
