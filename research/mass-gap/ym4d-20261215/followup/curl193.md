# CS193. Negative pointwise curvature on every slow state

26 December 2026 UTC. Working extension of [HC193](curvature193.md) and [BG193](bochner193.md) by a compactly supported circulation and the **two** neighboring transfers. The test function can be chosen separately at each configuration. No negative integrated inequality follows.

## 1. Result and scales

Use the same product round metric and half-trace action as HC193. On a spatial three-torus $s^3=N$ in the stationary four-dimensional Wilson SU(2) law let $P$ be the true ground-state Markov transfer of [AG193 §4](green193.md), $\pi$ its stationary law, $\Pi_\lambda=1_{[\lambda,1]}(P)$. Assume
$$
 \beta\to\infty,\qquad b_*=\limsup\beta/\log N<1/6,\qquad
                   0<\delta<1-6b_* .
$$
There is a gauge-invariant row set $\mathcal A$ of exceptions such that
$$
 \boxed{\quad
  \|1_{\mathcal A}\Pi_\lambda\|^2
       \le \lambda^{-2} \exp(-cN^\delta),\qquad 0<\lambda\le1 .
 \quad}                                                        \tag{1}
$$
On its complement, the adjoint color operator has inverse diagonal traces bounded by a constant. There is a horizontal space of dimension at least $\lfloor N^\delta\rfloor$ such that for **every** nonzero $v$ there one has a smooth gauge-invariant $F$ with $\nabla F=v$ and
$$
          \Gamma_2(F)\le-c'\beta\,\Gamma(F)                       \tag{2}
$$
at that point for the spatial generator of BG193. This generator uses $H_3$, **not** the negative log stationary row density. The space and functions may depend on the point. Constants may depend on the margin and $\delta$.

This tests concentration in entire spectral subspaces, with no sum over multiplicities. For any inverse spacing $m\to\infty$ and $s/m\to\infty$ under the stated running, one can take $\lambda=e^{-E/m}$ at any fixed $E>0$, and take any prior wait within this subspace. Even for an arbitrary centered unit survivor $f$ after any wait,
$$
 \|1_{\mathcal A} f\|_\pi
 \le e^{-cN^\delta/2}+\sqrt{1-\|P^l f\|_\pi^2},\qquad l\ge1 .       \tag{3}
$$
In particular a failure of uniform physical loss witnessed by a sequence with $\|P^{\lceil mh\rceil}f\|\to1$ cannot be explained by concentration where this pointwise obstruction disappears. A rare stationary probability alone could not give (1) or (3).

## 2. A horizontal witness for every fixed negative half trace

Work in dimension $d=3$ or $4$ for the local action $H_d$. In a sufficiently large fixed box take a positive link $e$ with value $w$, $\operatorname{Re}w=-a$ for **any** fixed $0<a<1$, and all other links identity. Put $n=\operatorname{Im}w/|\operatorname{Im}w|$. For a finitely supported real edge array $X$ use velocities $X_j n$ in the left frames. All factors commute. Write $d_0,d_1$ for the oriented scalar gradient and curl on the infinite cubic lattice, and $d_i^*$ for their counting adjoints. The Hessian on this field is
$$
            -a\sum_{p\ni e}|(d_1 X)_p|^2
                        +\sum_{p\not\ni e}|(d_1 X)_p|^2 .         \tag{4}
$$
Indeed each plaquette gets the extra exponential of its signed velocity sum. The sign of the central link in the chosen orientation does not affect the cosine. Horizontality here follows from $d_0^*X=0$.

Let $\Delta_0$ be the positive scalar lattice Laplacian applied componentwise, $T=I-\Delta_0/(4d)$ and use
$$
 X_M=d_1^*d_1(4d)^{-1}\sum_{j=0}^M T^j\delta_e .
$$
This is a finite real linear combination of elementary plaquette circuits. The identity $d_1^*d_1+d_0d_0^*=\Delta_0$ on edges follows in Fourier variables from exterior multiplication by $(e^{ik_j}-1)_j$ and its adjoint contraction, whose anticommutator is the squared length. Thus
$$
             d_1X_M=(I-T^{M+1})d_1\delta_e .
$$
Here $T$ on faces is the same componentwise convolution. Its multiplier is in $[0,1]$ and strictly below one almost everywhere. Plancherel and dominated convergence give convergence in squared sum to the curl of the single link. Consequently (4) tends to $-2(d-1)a$. Fix $M$ large enough that the Hessian is strictly negative. This choice precedes the volume and coupling limits.

**Deforming the tangent.** Exact horizontality must be retained for noncommuting neighboring fields. For a based closed walk with noncentral holonomy use the normalized imaginary axis of the product and successively transport it by inverse adjoints along the walk as in HC193. The final axis equals the initial one. Add velocities with the reversal convention of HC193, including repetitions. Each passage cancels at its vertex, so the sum is horizontal. These velocities vary continuously near the model field if its walk holonomy has nonzero imaginary part.

For circuits containing $e$ orient them to start with $e$ positively, correcting coefficients for orientation. For every other circuit $c$, start at the source of $e$, use one fixed such central circuit $\ell$, then a path $p$ avoiding $e$ to the base of $c$, go around $c$ and return by $p^{-1}$. Take the difference of the velocities for $\ell p c p^{-1}$ and $\ell$. Both holonomies at the model field equal $w$. There all transported axes equal $n$, and cancellations leave exactly $c$ with coefficient $n$. This realizes the full $X_M n$ by finitely many continuous horizontal velocities. Include all walks, neighboring faces and a spanning tree avoiding $e$ in a fixed enlarged box. By continuity the quotient remains bounded strictly below zero in a neighborhood in tree gauge. Changing frames rotates the velocities and preserves the quotient. The norm is bounded above and away from zero there. Orthogonal disjoint translates with no shared incident face give the same upper on their span.

## 3. Probability in the true two-step kernel

Choose $a,\epsilon>0$ sufficiently small that $6(1+a+\epsilon)b_*<1-\delta$. Pack at least $c_0N$ disjoint enlarged boxes with extra buffers in the middle row, $d=3$. Denote the two neighbor rows by $Y,Z$. Work first with their symmetric Haar transfer kernel, normalized by its actual top $\Lambda$ for the convention with costs $1-\operatorname{Re}U_p$. The two-step kernel uses one full middle spatial action, both whole temporal steps and two nonnegative outside half actions. Retain both sets of temporal links. Reveal everything except the selected central links of the middle row. In each spatial tree gauge require all noncentral links of the box close to identity and all six return staples $A_i$ in $U_e A_i$ close to identity in these frames, including the two temporal staples. This readiness uses only revealed data. Each tree avoids the central link.

A box failing readiness costs at least a constant $c_1>0$ in the unweighted action **for every** choice of its central link. Indeed include all spatial faces of this contractible box and the two temporal faces through $e$. At zero cost the spatial connection in tree gauge is identity, by plaquette flatness and path independence on the box. The two temporal staples in that gauge then equal identity as well. Compactness gives a positive minimum on failure of fixed open tolerances. Distinct boxes use disjoint face sets.

* If fewer than half are ready, the contribution to the two-step kernel, even with any further restriction of the paths, is bounded by $\Lambda^{-2}e^{-c_2\beta N}$ pointwise. Probability Haar has total mass one. The Rayleigh test on the constant with all links in the one-step integral in identity caps of angular radius $\beta^{-1/2}$ gives $\Lambda\ge e^{-CN\log(2+\beta)}$ as in HC193. This part has operator norm at most $e^{-c_3\beta N}$ for large $\beta$.
* Otherwise the central links have conditionally independent six-face laws. Require each ready center to be in a sufficiently small cap about $w$ in tree gauge. All six half traces then exceed $-a-\epsilon$ and the witness of §2 applies. Each success probability is at least $c_\epsilon e^{-6\beta(1+a+\epsilon)}$. Thus the conditional mean count $\mu$ exceeds $N^{\delta'}$ eventually for some $\delta'>\delta$. The probability of fewer than $N^\delta$ successes is at most $\exp[N^\delta-(1-e^{-1})\mu]$, by multiplying the conditional expectations of the exponential of minus each success indicator. This part of the failure kernel is bounded entrywise by $e^{-c_4N^{\delta'}}$ times the original two-step kernel.

For the **row event** count the spatial witnesses alone, requiring the noncentral spatial box tolerances and the central cap. In a fixed tree gauge the cap direction can be replaced by the union over global conjugations of the cap, so the event is gauge invariant. A fixed cap in the conditional calculation suffices. The preceding two pieces bound failure of this row count. The split by readiness itself is made only inside the bridge. Also require $\lambda_{\min}(L_{\rm ad})\ge c/(s^2+B)$, $B=1+6\beta$. By [CL193 (1)](laplacian193.md) with tile width $\lfloor s/2\rfloor$ and $r^2=1/(2048B)$ failure costs $e^{-c_5N}$ conditionally even given the other rows. Apply this estimate to the original bridge separately, with no additional conditioning on success. The union of the two row failures defines $\mathcal A$. Positivity and domination on absolute values give
$$
                      \|P1_{\mathcal A}P\|\le e^{-cN^\delta} .
$$
Conjugation by the Perron function commutes with the row multiplier. Taking the square root and inverting $P$ on the band proves (1). For (3) use $f=Pf+(1-P)f$ and $(1-r)^2\le1-r^{2l}$ on $[0,1]$. By BG193 (2) the diagonal trace is bounded by $C(1+(s^2+B)/s^3)=O(1)$. Equations (2)–(3) of that note give an invariant function for each direction with Hessian-square cost $O(|v|^2)$. This proves (2) here.

**Spacetime version.** On four-dimensional periodic rectangles, take $N$ to be the spacetime vertex count, the same running bound, and shortest side at least a sufficiently large multiple of $(\log N)^{1/4}$. The same local construction with $d=4$ gives (2) for the full Wilson generator on a space of the stated dimension with probability tending to one. Use disjoint spacetime boxes, all six staples now internal. A positive fraction of unready boxes would force total action at least $cN$. The probability is at most $e^{-c\beta N+CN\log(2+\beta)}$ by the cap lower for the partition function. Otherwise use the same conditional count. Use CL193 at tile width of order $(\log N)^{1/4}$ and BG193 for the color requirement. This last assertion concerns the ordinary thermal probability, without a stationary spectral tilt.

**What survives.** The six-face cost limits this one-link argument. No physical running constant is assumed. A high-probability positive pointwise curvature proof on all invariant functions fails in this range. The selected gradients need not be those of a single global slow scalar. Integrated estimates can charge the second derivatives where a chosen function must change tangent. A next test is to bound the *integrated* negative contribution for the stationary sums in [GD119 (7)](singular119.md), without selecting the worst tangent independently at each field. A further step is needed for the correct interval law and boundary factors. [Finite curl checks](curl193.py), [horizontal controls](curvature193.py), [invariant jets](bochner193.py) and [spectral tests](green193.py) do not confer independent verification.
