# DP75. The ordinary doubled-period force at a specified noise time

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on the supplied Wilson action. No framework axiom, empirical input, independent check or standing claim.

Use [CP75](period75.md) with heat on all four rows. The relative entropy is in the direction from the ordinary doubled display to the two independent shorter displays. Let $p$ be the full pair law on the short circle, $m$ the adjacent-pair marginal on the doubled circle, and set
$$
     \delta=N^{-1}D_{\rm KL}(m\Vert p)\le \xi .
$$
The last inequality is Jensen and CP75 (3). For a uniform spatial link in row zero, the actual posterior force difference of [CI62 (1)](circle62.md) satisfies, for $0<\beta$ and $x=\beta t\le c$,
$$
 \boxed{j_{\rm CI}(t)\le 2 j_{\rm CI}(0)+
                 C\beta\big[x+\sqrt\delta+\delta\big].}           \tag{1}
$$
In particular, in the spatial-first and then long-period limit the limsup at each such $t$ is at most $C\beta^2 t$. For this use either [FL64 (1)](flow64.md) or CP75 (1) divided by duration and sent to zero, together with the pressure difference limit in CP75 (2). Equation (1) is pointwise for the ordinary experiment after smoothing. Subtracting two upper bounds on integrated losses would not prove it.

## 1. A pair with two independent completions

Write $v$ for the whole pair of short pins, $y$ for their two noisy readings, and $\Lambda$ for the joint law of $(v,y)$ starting at $p$. Let $b(v)$ be the vector of all row-zero scores of $\log p$ in invariant frames. Write $b_t(y)$ for the same scores after noise on both rows. In particular $b_t(y)=E_\Lambda[b(v)\mid y]$ by translation of the heat kernel as in FR62. We prove for **every** probability $\Gamma$ on these pairs with $D_{\rm KL}(\Gamma\Vert\Lambda)\le N h$, $h\ge0$,
$$
        E_\Gamma |b(v)-b(y)|^2
                 \le C N\beta(x+\sqrt h+h).                       \tag{2}
$$
Importantly $b(y)$ evaluates the **clean** score function at the new pins.

Retain the two arcs $A,C$ of the ordinary short circle, reflecting one to read them in the same direction. They are independent with identical conditional law given the pair. Write $Q$ for the resulting full short path law. Use [PR75 §1](predict75.md) with the heat generator on just the first row. Its one-arc gradient $a(v,A)$ uses only that endpoint and its first step. Its conditional mean $m_a(v)$ equals $b(v)/2$ by differentiation of the two path factors. The same double centering gives
$$
 K(v,A,C)=2(a(v,A)-m_a(v))\cdot(a(v,C)-m_a(v)),
 \qquad
 \log E_Q e^{\lambda K}\le C N\beta^2\lambda^2
                   \quad (|\lambda|\beta\le c_0).               \tag{3}
$$
The estimate uses the generator of the original full Wilson law as in [NS75 (2)](noise75.md). It is independent of arc length.

Extend $\Gamma$ by sampling both arcs at the **old** pins $v$ according to $Q$. Let $\nu$ be the resulting law of $(y,A,C)$, using $y$ in place of the pins. Doing this to $\Lambda$ gives the full law $Q_t$ with independent heat on both pins. Thus $D_{\rm KL}(\nu\Vert Q_t)\le Nh$, and splitting the log as in NS75 (4) gives
$$
 D_{\rm KL}(\nu\Vert Q)\le 2Nh+ C N x^2
$$
by NS75 (1) for $2N$ heated links. Use entropy duality with (3) at $\lambda=c_2\min(1,\sqrt h+x)/\beta$ with sufficiently small absolute $c_2>0$. When $h=x=0$ take a limit. Since the two arcs remain iid given $(v,y)$ under the extension,
$$
 2 E_\Gamma |E_Q[a(y,A)\mid v]-m_a(y)|^2
        = E_\nu K\le C N\beta(x+\sqrt h+h).                        \tag{4}
$$
Here $y$ is a parameter inside the conditional expectation.

To substitute $m_a(v)$ for the first term in (4), the squared change is bounded by $C\beta^2$ times the sum of squared link chord displacements. Indeed the touching half traces are multilinear in quaternion coordinates and the invariant frames are linear in the varied link. Each entry sees a bounded number of links, each used a bounded number of times. Under $\Lambda$ the log moment of this sum divided by $t$, at a small absolute positive exponent, is at most $CN$ for $0<t\le1$. To check this on one sphere, for a coordinate $f$ one has $\Delta e^{z f}\le(3|z|+z^2)e^{z f}$. Semigroup comparison bounds the moment of the coordinate increment by $e^{t(3|z|+z^2)}$, uniformly over the start. Optimizing both signs gives Gaussian tails beyond $3t$ and hence the squared exponential moment at scale $t$ by integrating and summing over the four coordinates. The link noises are conditionally independent. For $t>1$ bounded displacements suffice. Entropy duality now gives expected squared displacement sum at most $CN t(1+h)$ under $\Gamma$. At $t=0$ the changes vanish by absolute continuity. Since $x\le c\le1$, this proves (2).

## 2. Return to the correct posterior

First apply (2) with input $m$ followed by ordinary noise. This has $h=\delta$. Then apply (2) to the law drawing $y$ with the resulting marginal $m_t$ and drawing $v$ with the **short** posterior $\Lambda(dv\mid y)$. Its divergence from $\Lambda$ is exactly $D_{\rm KL}(m_t\Vert p_t)\le N\delta$. By conditional Jensen this bounds $E_{m_t}|b_t(y)-b(y)|^2$ by the same right side as (2). Consequently under the noisy doubled path
$$
            E|b(v)-b_t(y)|^2\le C N\beta(x+\sqrt\delta+\delta).
$$
Call $b_4$ the vector of row-zero scores given the four clean pins on that path. Its conditional mean given all four displays is the required long score. Subtract $b_t(y)$ inside this last conditioning and apply Jensen and the squared triangle inequality at $b(v)$. The term $E|b_4-b(v)|^2$ is $N j_{\rm CI}(0)$. Division by $N$ proves (1).

The error linear in $t$ in (1) permits a loss at a fixed positive time as $B$ grows. Optimal continuation would have to use further properties of the conditional laws on the actual long and short circles. The argument gives neither exponential decay at such a time nor the full noisy-period estimate.
