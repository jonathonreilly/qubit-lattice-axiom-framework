# KL269. A high-probability heat test under the stationary Wilson law

29 December 2026 UTC. Working argument on [DE269 (1)–(3)](dense269.md) and [OR263 (1)](orbit263.md), including the ordinary isotropic SU(2) measure with both spatial half actions, integrated time links and the actual Perron divisor of each transfer. [Finite controls](stationary269.py). Same-family work.

## 1. Two comparisons and a stationary sampling law

At the two endpoints of [DE269](dense269.md) use either the original rows or both retained records. Write $W$ for their true stationary pair law, $Q$ for the product of its marginals, and
$$
     Z_* = \int (dW/dQ)^2 dQ,\qquad dP=Z_*^{-1}(dW/dQ)^2dQ.
$$
For original rows, $K=R^{M/2}$, $\Omega$ the positive unit Perron function, the Haar densities are
$$
 W(x,y)=\Omega(x)K(x,y)\Omega(y),\quad
 Q(x,y)=\Omega(x)^2\Omega(y)^2,\quad
 P(x,y)=K(x,y)^2/Z(M),\quad Z_*=Z(M).
$$
For retained records $Z_*=Z_D$ and [DE269 (3)](dense269.md) gives $Z(M)\le Z_D\le Z(M-4)$. In this case $P$ means the squared likelihood above. Reusing a marginal of the original thermal circle in its place would require another identity. The ratio $dW/dQ$ is bounded above and away from zero at each fixed cutoff on the common support. For rows use strict positivity and compactness. For records use the interior rows of DE269 and take the conditional expectation of their likelihood under the product law through the two endpoint channels.

Reveal all entries in any fixed order, recording a hole by a special symbol. Blocks and decisions based on previous reveals are allowed if the same rule is used for all three laws. Use a finite horizon $n$, padding with deterministic entries if needed. With $w_i,p_i,q_i$ the conditional laws of the next entry at a common prefix, set
$$
 a_i=D(w_i\Vert p_i)+D(w_i\Vert q_i),\qquad S_j=\sum_{i\le j}a_i,
 \qquad \boxed{\ E_W S_n=\log Z_*\ }.                                \tag{1}
$$
Here $D$ denotes relative entropy in nats. Indeed $W^2=Z_*PQ$ as densities. Integrate its logarithmic ratio and use the chain rule. For rows each of the three kernels can use [LS268 §2](score268.md) by extending a stationary segment at least one slice beyond the endpoint before pinning. No six-staple formula for the lifted $P$ is assumed.

The geometric identity is the order-one-half case of Tim van Erven and Peter Harremoës, [Rényi Divergence and Kullback-Leibler Divergence](https://arxiv.org/pdf/1206.2459#page=17), Theorem 30, (51)–(53). In their proof one subtracts twice the relative entropy to the normalized geometric mean. Here that mean is the actual stationary pair. The identity alone supplies no upper bound on its cost.

## 2. Stopping before an exceptional prefix

For the revealed sigma fields $\mathcal F_j$ and their three prefix densities set
$$
 D_j=\log(Z_*P_jQ_j/W_j^2)\ge0.
$$
Cauchy on the missing suffix gives the sign. $D_n=0$ and $D_0=\log Z_*$. Under $W$, the conditional mean of $D_{i-1}-D_i$ is $a_i$, while $\exp(D_i/2)$ is a supermartingale by the same one-step Cauchy inequality. Consequently for **any** stopping time $\tau\le n$ and event $E\in\mathcal F_\tau$ with $W(E)=p$,
$$
 E_W[1_E(S_n-S_\tau)]=E_W[1_E D_\tau]
      \le p\big(\log Z_*+2\log(1/p)\big).                            \tag{2}
$$
Use Jensen on $E$, with zero cost at $p=0$. This estimate absorbs its own heat term for $p<1$. An event of vanishing stationary probability can be omitted from a bounded-cost prefix argument without multiplying that probability by the volume.

More sharply, for $x>0$ let $g=W(S_n\le x)$. Then, with $\operatorname{kl}$ the binary relative entropy,
$$
 \boxed{\quad x\ge 2\operatorname{kl}(g\Vert g/\sqrt{Z_*}).\quad}          \tag{3}
$$
Stop immediately before the first crossing of $x$, or at $n$ if none occurs. This is a stopping time since $a_i$ is known before entry $i$. On no crossing the stopped geometric density $\sqrt{P_\tau Q_\tau}$ equals $W_\tau/\sqrt{Z_*}$. Its total mass is at most one by Cauchy, so at most $1-g/\sqrt{Z_*}$ remains on crossings. The stopped chain rule gives $E_WS_\tau=2\int W_\tau\log(W_\tau/\sqrt{P_\tau Q_\tau})$. Apply the log-sum inequality on the two events and $S_\tau\le x$. The argument also works for the probability $g$ of any completed subset of no-crossing histories.

The lower bound increases with $Z_*$ and with $g$, the latter by independently thinning Bernoulli successes in both arguments. Since $2\operatorname{kl}(0.98\Vert0.98\sqrt{9/10})>0.052$, on the stated [OR263](orbit263.md) tuning it suffices that
$$
              \liminf W(S_n\le 1/20)\ge 49/50.                         \tag{4}
$$
This forces a strict limiting upper below $10/9$ on $Z_*$ by continuity. With both retained records, [DE269 (2)](dense269.md) allows requiring the stated positive density of holes on both sides at a total $O(e^{-cN})$ change in this probability. One may first expose both masks, but their costs are included in $S_n$.

## 3. What could still hide a slow direction

On a two-state chain $T=rI+(1-r)\mathbf 1\pi$, $0<r<1$, put $d=M/2$. For the original endpoints $Z_*=1+r^{2d}$ at **every** positive stationary weight $\pi(1)$. As $\pi(1)\to0$, the term $D(W\Vert Q)$ is at most the entropy of $\pi$ and vanishes even if $r^d\to1$. The other term then tends to $\log2$. Thus the thermal comparison cannot be dropped on the ground that stationary endpoints hardly share information. At each outer step use the refresh to mark a hole, hiding its fresh value and retaining the value otherwise. Both survivors are needed to correlate the records, giving $Z_D=1+r^{2d-2}$, between $1+r^{2d}$ and $1+r^{2d-4}$. For $r=e^{-1/m^2}$, $M/m\to A>0$, both tests fail. For $r=e^{-b/m}$ with $b>0$ and sufficiently large fixed $A$, both pass by (1) and Markov's inequality. A static two-state sector has $Z_*=2$ on the original rows and also fails. These are controls, not Wilson models.

For $k$ independent whole copies, $Z_*$ becomes $Z_*^k$ and the log cost adds. Repeating one sampled record gives no such power. At fixed exact conditionals, the indicator in (4) is Bernoulli, so $\lceil1/(4\epsilon^2\zeta)\rceil$ independent stationary trials suffice for additive error $\epsilon$ at failure probability $\zeta$. This excludes the cost of obtaining the conditional laws.

**Decision.** Test (4) under the stationary law with the complete ordered mask and survivor costs. The needed probability bound, nontrivial total interacting match, unselected vacuum uniqueness and physical edge remain open.
