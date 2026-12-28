# CR240. A two-lag test for rare Wilson states, including a hidden vacuum

28 December 2026 UTC. Use the supplied isotropic pure SU(2) law of [MC239](match239.md) and its all-family buffered space $\mathcal H$. To detect a hidden vacuum we additionally use the **selected trajectory and all the uniform inputs** of [UV235 §§1–3](outside235.md). This selects the tuning, leaving the law unselected. Take stationary time at fixed side with the two spatial half weights, integrated time links and actual Perron divisor, then local spatial limits at each cutoff, then the common free ultralimit $\omega$ in inverse spacing $m$, before enlarging physical boxes. No fit, volume rate or physical gap input.

## 1. Two times fixed in advance

Let $\mathcal H_b$ be the closed span of **all** uniformly bounded raw buffered families, with a separate bound for each family. It reduces time translations. Call $\mathcal R=\mathcal H_b^\perp$ the rare subspace. This definition does not impose separability. Fix arbitrary physical $d,t>0$. For a radius-$\lceil Km\rceil$ cube use the two reflected endpoint laws of [AP233 §2](pins233.md) at near-face gaps $n=2\lceil dm\rceil$ and $n+k$ with $k=\lceil tm\rceil$. Write $A_l$ for the normalized joint operator at gap $l$ and $\pi$ for the common one-cube law. Only the disjoint records are needed. No doubled filling boxes need fit. Put
$$
 Z_K(d,t)=\sup_{(S_m)}\lim_\omega
 \frac{\langle 1_{S_m},(A_n-A_{n+k})1_{S_m}\rangle_\pi}{\pi(S_m)},
 \qquad Z(d,t)=\sup_{K\in\mathbb N} Z_K(d,t),                    \tag{1}
$$
over gauge-invariant events with $\pi(S_m)\to_\omega0$, with zero quotient on null events. Equivalently first take the cutoff supremum over masses $\le\delta$, pass to $\omega$, then take $\delta\downarrow0$ at fixed $K$, by slow diagonal choice as in MC239 §2. The kernels in the difference are Markov. The difference $D$ is positive semidefinite by the reflected transfer, with $0\le D\le I$. It need not have nonnegative entries.

On just the MC239 inputs, $Z>0$ iff $\mathcal R$ has a nonzero positive-energy part. **On UV235 one also has**
$$
 \begin{split}
 \ker H\cap\mathcal R\ne0
 &\ \Longrightarrow\ 
 Z(d,t)\ \ge\ c_j e^{-4d/\ell_j}(1-e^{-t/\ell_j}),\\
 Z(d,t)=0&\ \Longleftrightarrow\ \mathcal H_b=\mathcal H .       \tag{2}
 \end{split}
$$
Here $j$ is any one sufficiently large fixed stage of UV235, $\ell_j$ its physical separation, and $c_j>0$ may depend on the stage, independently of $d,t$, the missed invariant and its rarity. Thus even an invariant invisible to every bounded family forces a positive-energy signal on rare events at the same two lags. The upper required for (2) remains open.

### The positive part

A family bounded in raw second norm and supported on events of vanishing probability is orthogonal after buffering to every uniformly bounded family, by Cauchy in the raw pairing. Conversely these rare families span $\mathcal R$ after closure. Indeed split any raw generator at a threshold tending to infinity sufficiently slowly that the retained second moment tends along $\omega$ to the supremum of the limiting fixed-threshold moments, as in MC239 §2. The retained part is approximable in limiting raw norm by fixed clips and the discarded part is rare. This works in any fixed physical box. Thus if $\mathcal R$ has a positive-energy vector some real rare generator has positive weight there. Embed it with its earlier buffer into a sufficiently large cube. The additional multiplier $e^{-2dH}(1-e^{-tH})$ is strictly positive on that weight. Conversely a positive quotient limit gives such a vector using the normalized indicator with buffer $d$.

Here is why events suffice in the forward direction even with the signed kernel. Inside the rare support let $z$ be the largest normalized indicator return under $D$ (use a supremum). For nonnegative raw unit $f$ there, with $F(v)=\pi(f>v)$, the absolute pairing of the levels at $0<u<v$ is at most
$$
                  \min\{F(v),z\sqrt{F(v)F(u)}\}.
$$
Each Markov probability lies between zero and $F(v)$, and positive-form Cauchy gives the second bound. Integrate twice on the triangle, splitting at $u=zv$. As $\int vF(v)\,dv=1/2$ and $\int v\sqrt{F(v)F(av)}\,dv\le1/(2a)$, this gives $\langle f,D f\rangle\le z(1-\log z)$ with value zero at zero. A real signed unit costs at most twice this by splitting signs and using the triangle inequality for $\sqrt D$. Near optimizers still have vanishing probability.

## 2. From a rare invariant to one event and one fixed mark

Suppose $\ker H\cap\mathcal R\ne0$. Some rare generator has nonzero invariant projection by the span assertion. Write $r_m$ for its raw reading. With $\Pi$ the raw projection on joint translation invariants, [MT200 (6a)](match200.md) gives $\lim_\omega\|\Pi r_m\|_2>0$. Replace it by $|r_m|$, which can only increase this norm, and divide by $\|\Pi |r_m|\|_2$ on an $\omega$-large set. Write $h_m$ for the resulting invariant projection, nonnegative with norm one.

For any $\epsilon>0$ we can obtain a rare local event $S$ and an **exact invariant** event $D_0$ with
$$
             \Pr(S\triangle D_0)\le\epsilon^2\Pr(D_0),
                         \qquad \Pr(D_0)>0 .                         \tag{3}
$$
This holds on an $\omega$-large set, in a fixed physical cube depending on $\epsilon$ and the generator. Indeed average the normalized nonnegative reading over a sufficiently large but fixed spatial grid as in [SH229 §3](shell229.md). The average $R$ is still supported on a rare set, since the number of translates is fixed before the cutoff limit. Its raw second norm error from $h_m$ is arbitrarily small by the inverse-square grid bound, uniformly on an $\omega$-large set. Choose the error so that $E|R^2-h_m^2|<\epsilon^2$. Integrate the symmetric differences of their upper levels and use $\int_0^\infty\Pr(h_m^2>u)\,du=1$ to choose a common level giving (3). No lower bound on either mass is used.

Fix a large stage $j$ and take the **same** $0\le F_m\le1$ from UV235 §2 for every conditioning, the fine conditional mean of its bounded coarse plaquette reading. Place its center at $\ell_j/2$ from the near face of the larger cube, with the rounding and positive support margin there. The event $S$ can be translated into this cube without changing (3). On the law conditioned on $D_0$ the reflected vector of $F_m$ has squared weight at least $c_j$ on $1\le\ell_j H_m\le2$ for $m$ sufficiently large, where $H_m$ is the physical cutoff generator. To see the uniformity:

* Each invariant event is exterior measurable modulo null sets for every finite window, by translating local approximants away. The conditioned law is therefore a translation-invariant Gibbs law. Its reflections and positivity pass by the invariant multiplier argument of AP233 §1. The invariant event is fixed by reflection since MT200 kills the invariant projection of odd marks.
* UV235 §1 (2) and §2 use the same auxiliary history and the same finite list on **every** translation-invariant Gibbs law at $x_N$. The tolerance at fixed $N$ is uniform before any conditioning. Use the conditional law's own mean and separated normalization. The finite moments through $j^6$ in UV235 (5) and its polynomial argument (6) give mass bounded below on $[1,2]$ for the normalized mark on this law. Undo centering on this positive band and use the uniform lower on the separated variance in §2. This yields $c_j>0$, decreasing it if necessary. A bound only for the unconditioned law would fail here.

In the conditional law, spectral calculus gives for the difference of the two reflected products of $F_m$ a lower
$$
      a_m=c_j e^{-2n/(m\ell_j)}(1-e^{-k/(m\ell_j)}).
$$
In the unconditioned law replacing $F_m$ by $1_{D_0}F_m$ multiplies those conditional products in expectation by $\Pr(D_0)$, since the event is reflection and translation invariant. For each lag replacing the two copies of $D_0$ by the corresponding copies of $S$ changes the product expectation by at most $2\Pr(S\triangle D_0)$, since $0\le F_m\le1$. Consequently
$$
   \langle 1_S F_m,D\,1_S F_m\rangle\ge (a_m-4\epsilon^2)\Pr(D_0).
$$
Integrate the indicators of $S\cap\{F_m>v\}$ for $0<v<1$ and apply the triangle inequality for $\sqrt D$. If their largest normalized difference is $z$, the left side is at most $z\Pr(S)\le z(1+\epsilon^2)\Pr(D_0)$. These thresholds are rare. Take the cutoff limit first, then allow the box to grow with $\epsilon\downarrow0$. This proves (2). In particular a positive-energy gap confined to $\mathcal R$ alone would not exclude its kernel.

## 3. Sparse tests, controls and next estimate

A sparse collection of **fixed** time pairs includes (2) as soon as it includes one pair. Both probabilities must refer to the same normalized event and the same marginal. Vanishing with growing delay is different. For a comparison, tensor a frozen Bernoulli label of mass $p_m\to0$ with an independent symmetric sign chain of physical rate $\mu>0$. On the frozen singleton alone the two-lag difference is zero. Intersect with the positive sign and divide by the actual event mass. The result at physical lags $2d,2d+t$ tends to $e^{-2d\mu}(1-e^{-t\mu})/2$. Every bounded reading loses the rare singleton after centering its label part. Omit the sign in the rare component and the conditional lower fails, even with a good unconditional sign signal on the other component. An additional rare reset bit of rate tending to zero without a fixed positive-energy companion likewise passes the vanishing difference. For a simple-vacuum gapless comparison take MC239 §4's rare reset bits of energies $1/i$, with the first $K$ visible in box $K$. Bit $i$ alone contributes $e^{-2d/i}(1-e^{-t/i})$ in the limit. Every fixed pair sees some energy, but these readings have no lower independent of $i$. This is a totality test, with no inferred positive edge. See [finite controls](crit240.py).

**Decision.** On the UV235 run seek vanishing of (1) for every fixed box at a single pair, before attempting countable approximation of the bounded span. First try to show that tiny events cannot predict themselves more accurately at the earlier lag than at the later one. Estimating only a fixed bounded list misses the rare component in the product control. Even (2) would still require MC239's separability and candidate tests, and a vacuum and gap test inside the bounded span. No interacting field identification, simple unselected vacuum or physical gap follows.

Compared MC239, VC239b, AP233, MT200, SH229, GA30 and UV235 on c4986a58. Main and open PR searches for Wilson invariant multiplier, vacuum sector positive spectrum, static projection transfer difference and Wilson hidden vacuum returned no matching proof. For comparison read Henning Bostelmann, Claudio D'Antoni and Gerardo Morsella, [On dilation symmetries arising from scaling limits](https://arxiv.org/pdf/0812.4762), Lemma 2.2 (2.4)–(2.8) and Theorem 3.2 (3.3)–(3.5). They use clustering to identify translation invariants and approximate central multipliers in a direct integral. Here the probability may vanish along the cutoff sequence. The relative indicator estimate (3) uses raw spatial averaging and a common level, without a direct integral premise. Same-family working deduction.
