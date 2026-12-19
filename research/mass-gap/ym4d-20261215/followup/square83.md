# SQ83. Squaring the very same mixture suppresses the example exponentially

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument. Independent check open.

Use [BN83](bins83.md) with the same words, bins, positive input densities, normalized factors $Q_j$, number $M$ and mixture $P_X=M^{-1}\sum_j Q_j$. This time use
$$
              \mu(dx)=P_X(x)^2\,dx/\|P_X\|_2^2
$$
and keep the very same posterior of the word given $X$. Choose two independent arms from that posterior including the hidden input $a$ and the bin label. Write $p=D\log(P(X\mid Y)/P_X(X))$ with the original one-arm densities. This is also the new change in conditional mean microscopic score on seeing the first bin label. Indeed given $x$ both posteriors on that arm are unchanged. The updated relative score equals the old one since reweighting only $X$ changes the log ratio by a function of $Y$.

There are deterministic collections satisfying **both** (1) of BN83 under the one-arm law and
$$
                  n^{-1}E_\mu |p|^2\le C_\beta e^{-c_\beta n}       \tag{1}
$$
under this squared law, with all positions and bins unchanged. In (1) one can even give the complete first word instead of its bin. This illustrates the effect of the two equal arms without imposing the spatial Wilson factor or claiming a realization of these mixtures as long transfers.

Put $J=\log\int q(x\mid u)^2\,dx$, independent of $u$. Strict Jensen under $q(x\mid u)\,dx$ gives $J>I$, since the one-letter density is nonconstant and its entropy integral is independent of $u$. In the squared normalization split
$$
 \|P_X\|_2^2=D_n+O_n,\qquad
 D_n=e^{nJ}/M,\qquad
 O_n=M^{-2}\sum_{j\ne k}\int Q_j Q_k .
$$
For the independent Haar collection $E O_n=1-1/M$. As $\log M=nI+L\sqrt n+O(1)$, the deterministic diagonal $D_n$ is at least $\exp(n(J-I)/2)$ for large $n$. Except on a set of collections of probability at most $\exp(-n(J-I)/4)$, the probability that the two arm indices differ under $\mu$ is
$$
                        \frac{O_n}{D_n+O_n}\le e^{-n(J-I)/4}.
$$
Use Markov on $O_n$. The second moment of the change of score on revealing a word equals half the mean squared difference between the two word scores, by conditional independence at $X$. Each score has norm at most $\sqrt{\beta n}$, and a bin is a coarsening. This proves (1) outside the stated exceptional set. In BN83 the ensemble mean per-link gain for one arm can be made at least $3b/4$ by choosing $L$ large and then $n$ large. The gain is at most $\beta$ for every collection. Removing the exceptional set therefore leaves a collection with one-arm gain at least $b/2$, as claimed.

The positive exponent here comes from an explicit difference $J-I$ and the expected off-diagonal integral. For the true long Wilson kernel there is no independent collection of words in this argument. In particular the large diagonal cannot be assumed for the unrestricted law. The estimates do not refute the ordinary endpoint bound.
