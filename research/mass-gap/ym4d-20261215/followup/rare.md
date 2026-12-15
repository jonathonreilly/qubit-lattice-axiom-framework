# A shared slice and a logarithmic number of binary tests

Working deduction by the OpenAI Codex lead, 15 December 2026. This combines the [Gaussian cuts](harmonic.md), the [single-row translation argument](lift-test.md) and the growth comparison of the [pinned Wilson notebook, §253](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L18031-L18086). It tests an idea common to the two readings in a very limited sense. One variable is shared across many repetitions, as in a diagonal tensor. The cost of the extra readings is paid explicitly, as in a multiplicity argument. The proof below is elementary and imports no arithmetic theorem.

**Main conditional reduction.** On a sparse sequence of shapes it suffices to show that a set of predictively stable slices has probability at least a specified constant times $(\log L)^{3/8}L^{-1/8}$ asymptotically. The probability can go to zero. There is also a bounded experiment with logarithmically many conditional copies that suffices. No estimate reaching this scale on the physical Wilson trajectory is established. The powers are sufficient, with no claim of optimality.

## Stable rows force an overlap under every spatial shift

At finite cutoff use a periodic cube with spatial side arbitrary, time period $2m$ steps and the actual Wilson law. Let $X$ be the spatial slice at zero, $P_x$ the law of the opposite slice given $X=x$, and $\mu$ the common marginal. Write $h_x=\sqrt{dP_x/d\mu}$ as a unit vector in $L^2(\mu)$ and $C(x,y)=\langle h_x,h_y\rangle$. Changing the common reference measure to spatial Haar gives precisely [the vector $U$](response.md) with the same inner products. Define
$$
 s(x)=\int C(x,z)P_x(dz),\qquad
 p=\mu\{x:s(x)\ge26/27\}.                                       \tag{S1}
$$
This is the probability of conditional squared prediction loss at most $2/27$. It can be small even if all local unconditioned observables look alike.

For a spatial translation $g$ put $D_g=\|h_x-h_{gx}\|$ at the given $x$. Equivariance gives $s(gx)=s(x)$. We claim
$$
                  s(x)^2\le1-f(D_g),\qquad
                  f(t)=\tfrac14t^2(1-t^2/2)^2 .                  \tag{S2}
$$
Indeed draw $z$ from the mixture $(P_x+P_{gx})/2$ and set $a=h_x(z)$, $b=h_{gx}(z)$. Ignore the null event $a=b=0$. Then
$$
 s(x)=\mathbb E\left\langle
      \frac{a^2h_x+b^2h_{gx}}{a^2+b^2},h_z\right\rangle .
$$
Cauchy–Schwarz bounds the square by $1-D_g^2\mathbb E[(ab/(a^2+b^2))^2]$. The mean of $ab/(a^2+b^2)$ is $C(x,gx)/2=(1-D_g^2/2)/2$. This proves (S2).

Let $\mathcal D$ be the three positive unit translations. On a row counted by $p$, every $f(D_g)\le53/729$. If $\max_{d\in\mathcal D}D_d\le1/20$, the distances along a word from the identity have consecutive differences at most $1/20$. A first crossing of $t_*=\sqrt{2/3}$ would have
$$
 f(D_g)\ge 2/27-\tfrac7{20}(1/20)^2>53/729,
$$
since $f'(t_*)=0$ and $f''\ge-7/10$. Hence $C(x,gx)>2/3$ for every $g$ on these rows. For all other rows the overlap is nonnegative.

Write $\phi(g)=\operatorname{Tr}(T^{2m}U_g)/M_{2m}$, with $U_g$ spatial translation. Gluing gives $\phi(g)=\int C(x,gx)d\mu(x)$. Markov's inequality on the three generators now yields, simultaneously for every $g$,
$$
 \phi(g)\ \ge\ \tfrac23\left(p-800\sum_{d\in\mathcal D}(1-\phi(d))\right).
                                                                    \tag{S3}
$$
The absolute error vanishes at each fixed physical shape by the generator argument following (L5) in [the translation note](lift-test.md). We take that limit before making $p$ small.

## The growth budget

Import precisely the matched representative and construction assumptions used for (L6), including (1082), (1101)–(1105), the heat and momentum tightness of §408, and the physical identification behind Theorems 499 and 144. Retain common tuning choices for every shape, refining before the outer tuning limit. Use natural logarithms and the units of the representative. For large fixed integer $L_0$ take successively
$$
 \ell_i=\log L_{i-1},\qquad u_i=4\lceil\ell_i^2/4\rceil,\qquad
 q_i=\left\lfloor\left(\frac{L_{i-1}}{64 u_i\ell_i}\right)^{1/3}\right\rfloor,
 \qquad L_i=q_iL_{i-1}.                                        \tag{S4}
$$
Here $u_i$ is physical time and $L_i$ the physical spatial side. The number $m$ of lattice half-steps is taken to infinity separately at each fixed $i$. Use the spatial divisibilities of the notebook at that fixed $q_i$. For each shape let $p_i$ be an ordered lower limit of (S1) on the representative. A sufficient condition for the imported gap conclusion is
$$
                 p_i\ge 3/\sqrt{q_i}\qquad\text{eventually}.        \tag{S5}
$$
In particular $q_i^{-1/2}\sim (64u_i\ell_i/L_i)^{1/8}$, of the order stated above. All these inequalities use the same ordered representative.

**Proof.** The $q_i$ are eventually at least two. Further, $\log L_i/\ell_i\to4/3$ and $q_i^4u_i/L_i\le1/(64\ell_i)$. Thus $\ell_i$ grows at least geometrically and $\log\ell_i/i\to\log(4/3)$. Apply (S3) to the shift by fractions $(1/q_i,1/q_i^2,1/q_i^3)$ of the spatial side. Then the loss $\sigma_i$ of (1103) is at most $\frac12\log q_i-\log 2$ on the tail.

Write $F_i$ for the bulk-subtracted log partition function at $(u_i,L_i)$. The step conditions $u_{i-1}\le L_{i-1}/2$ and $u_{i-1}\le q_i^3u_i$ hold eventually. Equations (1104)–(1105) give
$$
 F_i\le(1+15/(64\ell_i))F_{i-1}+\tfrac12\log q_i-\log 2.
$$
The $F_i$ are nonnegative in this normalization. For each fixed late starting index, discard the subtraction and iterate. The initial value divided by $\log L_i$ tends to zero and the later half-log increments telescope, with at most the tail product of $1+15/(64\ell_j)$ as multiplier. Move the starting index out since the product tends to one. This proves $\limsup F_i/\log L_i\le1/2$.

In particular $F_{i-1}\le\ell_i$ eventually. Reinserting the subtraction gives
$$
 F_i\le\tfrac12\log L_i-i(\log 2-15/64)+O(1).
$$
Without a gap, (1101)–(1102) require $F_i\ge\tfrac12\log L_i-\tfrac12\log u_i-C_0$. But $\tfrac12\log u_i=i\log(4/3)+o(i)$ and $\log 2-15/64>\log(4/3)$. This contradicts that lower bound. The subtraction matters here. Using only an unspecified bounded distortion in the growth recurrence would not prove this endpoint estimate.

## A conditional repetition test

Take $h_i=\lceil27\log q_i\rceil$. In a single trial draw one physical $X\sim\mu$. Given $X=x$, draw $h_i$ independent opposite slices $Y_a\sim P_x$. In arm $a$ use a fresh Gaussian projection, shared by $h_x$ and $h_{Y_a}$ as in [the time-frequency test](harmonic.md). Accept if the two signs agree on **every** arm. Different arms may return different signs. The probability is
$$
 R_h=\int\left(\int \big[1-\arccos C(x,y)/\pi\big]P_x(dy)\right)^h d\mu(x).
$$
If the ordered lower limit of $R_{h_i}$ is at least $4/\sqrt{q_i}$ eventually, (S5) holds. In fact $\arccos t/\pi\ge(1-t)/2$ for $0\le t\le1$ by concavity of cosine on $[0,\pi/2]$. A row with $s(x)<26/27$ has one-arm acceptance below $53/54$. Thus
$$
 R_{h_i}\le p+(53/54)^{h_i}\le p+q_i^{-1/2}.                      \tag{S6}
$$
The draw of $X$ is common. Replacing it independently at every arm would raise the mean to a power and discard the favorable part of the distribution. Conversely the all-agree implementation can lose too much on rows near the threshold. It is only sufficient. The exact affinity moment $\int s(x)^h d\mu$ gives the same implication with $h=\lceil(27/2)\log q_i\rceil$ because $(26/27)^h\le q_i^{-1/2}$. None of these are ordinary unweighted replicated partition sums. Conditioning requires the row normalizers.

## A trial-measure route

One may instead construct any probability law $\nu_i\ll\mu$ at each cutoff, with no need to alter the underlying Wilson transfer. If the ordered upper limits satisfy
$$
 \mathbb E_{\nu_i}(1-s)\le1/54,\qquad
 D_{\rm KL}(\nu_i\Vert\mu)\le\tfrac14\log q_i-\tfrac12\log 12,       \tag{S7}
$$
eventually at the specified shapes, then (S5) holds. Indeed the event in (S1) has tilted probability $b\ge1/2$ in the limit by Markov. Grouping into that event and its complement gives $D_{\rm KL}\ge b\log(1/p)-\log2$ by the binary entropy bound. Apply these inequalities before taking limits, using a subsequence realizing the lower limit of $p$. The bound yields $p_i\ge3/\sqrt{q_i}$. This allows a logarithmic entropy cost for selecting the starting slice. The prediction and conditional laws given it must still be the original ones.

**What is open.** No Wilson estimate proving (S5), (S6)'s sufficient lower bound, or (S7) is supplied. A rare event defined by freezing a positive density of links is unlikely to meet a logarithmic entropy budget. A concrete next test is to bias only a small number of gauge-invariant coarse observables and rigorously track the conditional prediction error left in the other modes. The [finite checks](rare.py) exercise (S2), the loss from independent start slices, and the constants of the growth and entropy comparisons.
