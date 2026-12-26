# LP206b. What a single ordinary Wilson history must retain

26 December 2026 UTC. Working argument with the exact action, normalization, notation and deterministic spatial-link order of [FC206b](cap206b.md). In particular $N=3s^3$. We remove the requirement of a small **mean** conditional signal on the ordinary period-$B$ row. A sufficiently probable lower tail suffices. The converse on that same law is the main point. The conditioning of the long paths is still exact.

## 1. A two-sided estimate without square-root sampling

Draw the entire short row $X$ with law $\nu$. Write
$$
 C_i(X)=\langle f,Q_{X_{<i}}f\rangle,\quad
 S=\sum_i C_i,\quad F=-\log E_\nu e^{-S},\qquad
 f(u)=1_{\{\operatorname{Tr} u/2\ge1/2\}} .
$$
Each $C_i$ lies in $[0,1/4]$. Use the actual two opposite links conditioned on the **one** prefix $X_{<i}$ displayed on both lifts. Put $u=F/N$. For the same $k,\eta_k$ as in FC206b,
$$
 c u\le \frac{D_B}{N}
 \le C\min\{ e^{12\beta}(k^4u+\eta_k),\
                  k^2\sqrt u+\sqrt{\eta_k}+u\}.                     \tag{1}
$$
This is a statement on the single-circle law $\nu$, not the generally different law $\omega_i$. It is uniform in the spatial order fixed before sampling.

**Proof.** Put $H=\sum_i\log g_{X_{<i}}$ with $g$ from FC206b §2. Multiplying the normalized transition densities $r_z=\sqrt{P_z(\cdot,\cdot)_{\rm diag}}/g_z$ yields a probability on full rows. Relative to $\nu$ its density is $e^{D_B/2-H}$ by cancellation of successive prefix weights. Consequently
$$
                     E_\nu e^{-H}=e^{-D_B/2}.                     \tag{2}
$$
The lower follows since $\log g_z\ge c C_i$ by FC206b and $E[(e^{-S})^c]\le (E e^{-S})^c$ for $0<c\le1$, with the power inside the expectation on the left.

Let $\alpha_i(X)$ be the cap covariance averaged over all centers for the indicated prefix and put $A=\sum_i\alpha_i$. At fixed $X$ average over independent vertex gauges $h_x$ on the row. By equivariance at every prefix, $C_i(hX)$ is the original cap covariance with center $h_x^{-1}h_y$ for link $i=xy$. Even though the common gauge acts on all the earlier observations, **only these two gauges** enter. For any forest these centers are independent Haar, by integration from its leaves.

Fix a spanning tree. Its translates and axis permutations give a list $\mathcal T$ of trees covering each edge with the same frequency $r_*=(V-1)/(3V)$. Reversals, if used, preserve Haar. Write $S$ as $r_*^{-1}$ times the list average of its tree sums. Convexity and the forest calculation give at fixed $X$
$$
 E_h e^{-S(hX)}
 \le |\mathcal T|^{-1}\sum_{T\in\mathcal T}
       \prod_{i\in T} E_h e^{-C_i(hX)/r_*}.
$$
A stronger estimate follows by Hölder on this same product of fractional powers, which gives the **geometric** instead of the arithmetic mean. Using $1-e^{-v/r_*}\ge 4(1-e^{-1/(4r_*)})v$ on $[0,1/4]$, it yields
$$
 E_h e^{-S(hX)}\le e^{-c_*A(X)},\qquad
 c_*=4r_*(1-e^{-1/(4r_*)})>c>0 .                                   \tag{3}
$$
Thus $F_*=-\log E_\nu e^{-c_* A}\le F$ by gauge invariance of $\nu$. Independently rotating *every* edge without a tree decomposition would require a false independence statement on cycles.

Take the law $\xi$ with density $e^{-c_* A+F_*}$ against $\nu$. Then
$$
 D(\xi\Vert\nu)+c_* E_\xi A=F_*,\qquad
 D_B/2\le D(\xi\Vert\nu)+E_\xi H
$$
by (2) and Jensen. At **each fixed path** the trace bound in FC206b (3) gives
$$
 \sum_i t_{X_{<i}}\le C k^4 A+N\eta_k,\quad
 H\le\min\{ e^{12\beta}\sum_i t_{X_{<i}}/2,\
                 \sqrt{N\sum_i t_{X_{<i}}}\}.
$$
Substitute and use concavity of the square root. This proves (1). The tilt pays for selecting a favorable history once. It never replaces the long conditioned circle inside $C_i$.

## 2. Event cost and an actual Wilson lower tail

For all $a\ge0$,
$$
 \Pr_\nu(S\le a)\le e^{a-F},\qquad
 \Pr_\nu(S\le 2F+\log2)\ge\tfrac12 e^{-F}.                           \tag{4}
$$
The first is Markov. The second follows by splitting $E e^{-S}$ at the displayed threshold. In particular (1) and the finite even-cube upper of [SH170i §4](heat170i.md), on its stated inputs, give at $s\ge B$
$$
 \Pr_\nu\!\left(S/N\le C\log(1+\beta)B^{-p}\right)
 \ge \exp[-C N\log(1+\beta)B^{-p}],\quad p>0.21512 .                \tag{5}
$$
Here $\beta\ge1$ and constants absorb the additive $\log2$. A power bound of this kind is insufficient.

With the logarithmic running, order of limits and $k=\lceil24e\beta+B/m\rceil$ of FC206b §3, a sufficient test for an exponent $\gamma>0$ is
$$
 \Pr_\nu(S/N\le a)\ge e^{-Nb},\qquad
                  a+b\le e^{-\gamma B/m+o(B/m)} .                  \tag{6}
$$
Indeed $u\le a+b$. Conversely if $D_B/N$ has that upper, (1) and (4) give (6) up to the $O(1/N)$ terms. For $\gamma<3/C_*$ these are harmless, including at the rate capped by the elementary spatial seam. Thus all that is needed is a **single event** of the indicated cost. Unlike an expectation upper this allows the remainder to be arbitrarily bad. In particular one cannot move the event inside the product by taking a different short row for each link.

On the separate massless power diagonal of FC206b, including the chart and pressure hypotheses and $\log L\sim(\log m)^2$, we have $u\ge c B^{-6} k^{-4}$ by the second upper in (1). This gives
$$
      \Pr_\nu(S/N\le c' B^{-6} k^{-4})
            \le \exp[-c' N B^{-6} k^{-4}]                           \tag{7}
$$
for small fixed $c'>0$. This rules out **even rare** favorable paths priced as in (6) at any common physical exponential rate. It does not concern logarithmic running. Independent massive round-heat sites as in FC206b have $S/N\asymp e^{-EB/m}$ on every path. Adding one independent collapsing site changes the negative log average by at most $1/4$ yet can create a slow sector outside the indicated local completion. The phase and totality assumptions of FC206b §3 remain essential.

## 3. Finite repetition and signed products

For each prefix independently conditional on the same $X$, take the two fresh long-circle draws of FC206b §2 and form the bounded signed read $Z_i$. Its mean is $C_i$. The single product
$$
 M=\prod_i(1-Z_i),\qquad
          F\le-\log E M\le\tfrac43 F                               \tag{8}
$$
uses just two long draws per link. Conditional independence gives $\prod_i(1-C_i)$ after averaging, between $e^{-4S/3}$ and $e^{-S}$. Use Jensen for the second inequality. This operation prices the signs only after centering at each common pin. Squaring the same read in place of two independent draws would add its conditional variance. The random product can lie anywhere between $2^{-N}$ and $(3/2)^N$. No polynomial relative-cost estimate follows.

There is also a direct probability test. Repeat the independent pair $r$ times at each link and let $\widehat s$ be the mean of all $Nr$ reads. Conditional on $X$, either one-sided error of size $d>0$ has probability at most $e^{-2Nr d^2}$. For a variable in an interval of length one, the second derivative of its log moment generating function is a tilted variance at most $1/4$. Integrate twice, multiply and optimize. Consequently
$$
 \Pr_\nu(S/N\le a-d)(1-e^{-2Nr d^2})
 \le\Pr(\widehat s\le a)
 \le \Pr_\nu(S/N\le a+d)+e^{-2Nr d^2}.                             \tag{9}
$$
At a target small $\delta$, take $d=\delta$, $r=\lceil2/\delta\rceil$. If $\Pr(\widehat s\le\delta)\ge e^{-N\delta}$, then $u\le3\delta+(\log2)/N$ for $N\delta\ge1$. Conversely a path test at $a=b=\delta$ yields probability at least $\tfrac12 e^{-N\delta}$ at observed threshold $2\delta$. If a loss of a factor two in the exponent is affordable, one pair per link and $d=\sqrt{2\delta}$ suffice for the corresponding error probability. Each replicate has the exact rejection cost stated in FC206b §2. A single full batch needs one short draw and $2Nr$ conditional long draws. Resolving an event of probability $q$ at relative error $\epsilon$ and failure probability $\zeta$ costs at most $\lceil1/(q\epsilon^2\zeta)\rceil$ independent full batches by Chebyshev. These may be prohibitively expensive.

**Decision.** Attack (6) by constructing a low relative entropy change of the *short* row or by bounding (8) below on one common assignment. A product estimate at independent short rows would be sufficient only with a proved comparison. In the abstract law $S=0$ or $N/4$ with equal probabilities and every coordinate identical, $F\le\log2$ but separate short rows give order $N$ in (8). The [checks](paths206b.py) include this failure, a cyclic frame and both telescopes. No physical rate or total matching follows yet.
