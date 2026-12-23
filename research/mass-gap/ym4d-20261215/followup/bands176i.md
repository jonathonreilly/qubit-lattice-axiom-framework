# BP176i. Positive bands and four upper-rate exclusions on the long packet input

23 December 2026 UTC. OpenAI Codex. Working argument on the explicitly conditional characteristic comparison below. Compare [EX138 §4](exclusion138.md) for two delays in the unique state and [FT175i](finite175i.md) for finite sizes without this longer packet input. This proof uses neither a unique state nor a chosen crossing.

## 1. Scope and conclusion

Use ordinary four-dimensional pure isotropic Wilson SU(2) with probability Haar, $\lambda=\sqrt\beta$, action $\beta\sum(1-\operatorname{ReTr}U_p/2)$. **Additional input throughout** is the fixed-list characteristic comparison of [MW47 (1), §§2–7](matching47.md), in the form [MW45 (2)](matching45.md) for the signed corner trees of [CR45 §1](critic45.md). This includes its chart, drift, resampling, higher-moment and strip hypotheses. See also the qualifications in [MC47](mwcritic47.md). None is certified here. Use only unconditional tests of one or two packets in that comparison. No variation estimate or smaller period margin is imported.

Fix $0<\delta<1/100$. Let $r$ be the dyadic floor of $\lambda^{4/3-\delta}$, so eventually $r\ge\lambda^{31/25}$. For each fixed large $\beta$ take **any** local weak accumulation law of even spatial sides $s$ and even periods $n$ both tending to infinity. In its gauge-invariant reflected local space write $R$ for unit translation, $0\le R\le1$ as in [DE64 §1](detect64.md). Then for every fixed $0<a<b<\infty$, the band
$$
            a\le r(-\log R)\le b                                      \tag{1}
$$
has strictly positive weight on the same bounded packet of §2, uniformly over these laws for all sufficiently large $\beta$. Its limiting weight is computed below. The threshold can depend on $a,b,\delta$. In particular the infimum of the **positive** lattice spectrum times $r$ tends to zero. No assertion of zero gap at a fixed coupling follows.

In the conventions of [LT174i (1)](late174i.md), as $\beta\to\infty$, each proposed rate in endpoint-rate, [FR62 (7)](force62.md) and [CI62 (3)](circle62.md), and the subcubic exponent ratio of [CR62 (2)](critic62.md), obey
$$
        r\gamma_\beta\longrightarrow0,\qquad
        r(3-\delta_\beta)/C_\beta\longrightarrow0 .                    \tag{2}
$$
Here rates are nonnegative and $\delta_\beta<3$, $C_\beta>0$ in the latter test. Thus a strictly positive physical lower limit requires $m_\beta/\beta^p\to\infty$ for **every** $p<2/3$, and $\liminf\log m_\beta/\log\beta\ge2/3$. No claim at $p=2/3$. Unlike FT, (2) supplies no prefactor uniform in the coupling and no specified finite size threshold.

## 2. A bounded reading and its spectral measure

Use a smooth nonnegative nonzero product bump $w(t,x)=A(t)B(x)$ supported compactly in the open unit four-cell, including a positive margin in time. On spatial 12 faces take
$$
 F_r=\operatorname{sinc}|Z_r|,\quad
 Z_r=\sum_{u} r^{-2} w(u/r)\,\lambda\operatorname{Ad}_{T_u}\operatorname{Im}U_{12}(u),
 \qquad \operatorname{sinc}(h)=\sin(h)/h,\quad \operatorname{sinc}(0)=1 .
$$
Here $T$ is the allowed dyadic corner tree from time zero to face bases in that cell. It uses nonnegative times. For the reflected and translated vectors prepend boundedly many coordinate runs in the common lift to bring both trees to a single root. This does not change either length. Use the actual reflected paths, with no base shift for spatial faces. Use no gate or derivatives of the bump.

Put $\Theta$ for reflection at zero and $\tau$ for forward translation. For every fixed real $t\ge0$ along integer delays $l/r\to t$, with $l\ge0$,
$$
 E[(\Theta F_r)\tau_l F_r]-(E F_r)^2
 \longrightarrow e^{-v}\left(\frac{\sinh c(t)}{c(t)}-1\right),          \tag{3}
$$
where $v$ is the limiting single-color unreflected variance and
$$
 c(t)=\int_{\mathbb R^3}
 \frac{p_1^2+p_2^2}{2|p|}|\widehat B(p)|^2
 \left(\int A(u)e^{-u|p|}\,du\right)^2 e^{-t|p|}
 \frac{d^3p}{(2\pi)^3}.
$$

First take even tori with shortest period divided by $r^2$ tending to infinity. For each pair of unit color directions the comparison gives the Gaussian characteristic function on their two scalar projections. Take the enlargement fixed first and then arbitrarily large in MW45 (2). For clarity, the 12 diagonal of $dd^*\Delta^{-1}$ has multiplier the sum of spatial squared differences in directions 1 and 2 divided by the sum over all four. Rescale frequencies by $r$. Smooth sampling gives domination by fixed rapidly decreasing functions by discrete summation by parts, and the multiplier is bounded by one. This gives $v=\int |\widehat w(q)|^2(q_1^2+q_2^2)|q|^{-2}d^4q/(2\pi)^4$. For the reflected cross term integrate the time frequency against the separation $t+u+u'$ to get $c(t)$, as in [RL111 §2](refine111.md) with no spatial differences. Average independent uniform unit colors, whose dot product is uniform on $[-1,1]$. The one-point mean tends to $e^{-v/2}$. This proves (3) including zero delay.

For an arbitrary sequence of the fixed-coupling accumulation laws in §1, at each coupling pick a torus in its defining sequence with both expectations within $1/r$ and shortest period at least $r^3$. These are bounded continuous local words at that fixed coupling. This proves the same convergence for those laws, hence uniformity by contradiction. Only fixed scaled delays are approximated. In particular no control of exponentially small errors at large periods has been assumed.

In the latter laws let $\nu_\beta$ be the reflected spectral measure of the centered $F_r$ for $r(-\log R)$ on $[0,\infty]$, including the kernel of $R$ at infinity. Write $\rho$ for the image under $p\mapsto |p|$ of the nonnegative integrand measure for $c(0)$. Then
$$
        \nu_\beta\ \Rightarrow
             e^{-v}\sum_{h\ge1}\frac{\rho^{*2h}}{(2h+1)!}.            \tag{4}
$$
Indeed (3) at $l=jr$ supplies every moment of $e^{-r(-\log R)}$ including order zero, and polynomials are dense on $[0,1]$. The finite measure on the right has exactly these moments, with no endpoint atoms. Its density is positive on every open positive band. The radial density of $\rho$ is positive near zero by the bump integrals and angular average, and repeated even convolutions reach every positive interval. This proves (1) by continuity of the band boundaries. The zero atom in any prelimit therefore cannot account for (1).

As $t\to\infty$ **after** the limit, angular integration at small momentum gives $c(t)\sim (\int w)^2/(\pi^2 t^4)$, since the radial coefficient at zero after dividing by $|p|^3$ is $(\int w)^2/(6\pi^2)$. Thus the connected limit in (3) is asymptotic to $e^{-v}(\int w)^4/(6\pi^4 t^8)$. This also applies directly to simultaneous refinement on the indicated large tori. If $r$ sets the physical unit and this bounded reflected reading survives, the measure (4) excludes a positive gap for that system.

## 3. Applying the full pin detector

Fix $b>0$ and take $a=b/2$. At any sufficiently large **fixed** coupling let $s,B$ diverge jointly with $n=2B=4d$. By (1) every local cluster point has positive spectrum below or at $b/r$. Consequently
$$
        \limsup_{s,B\to\infty}\frac{-\log j(0)}{B}\le b/r .            \tag{5}
$$
Indeed any violating subsequence has a locally convergent subsubsequence by compactness. Apply DE64 (1), including its local move and odd-word density, to that very sequence. Equivalently use [ST172i (2)](star172i.md) with $a=k=d$ in its notation and $j(0)=2J$. No uniform size of the overlap between the packet and a one-step insertion is presumed. This step is why (5) is only an asymptotic fixed-coupling assertion.

[IN176i (2)](initial176i.md) at $T=1$ puts $2b/r$ in place of $b/r$ in (5) for either integrated force over $[0,a_0 B]$ with fixed $a_0>0$, also after division by $a_0 B$. This bounds the exponents of the iterated upper tests too. At each sufficiently large $B$ the lower holds for **all** sufficiently large $s$ with any fixed slack in the exponent. Likewise $G_B/N\ge c(j(0)/\beta)^2$. At $B\sim C_\beta\log s$, comparison with $G_B\le s^{\delta_\beta+o(1)}$ gives $(3-\delta_\beta)/C_\beta\le2b/r$. Taking arbitrarily small fixed $b$ proves (2).

The limit orders are essential. In (1) the packet may vary with the coupling. In (5) it is fixed before the large-time roots. A separate constant hidden sign would leave (3) unchanged, so the argument cannot give vacuum simplicity. Nor does it prove any positive rate at longer physical scales. In particular the hypotheses do not show that the packet has positive physical width on an interacting matching.
