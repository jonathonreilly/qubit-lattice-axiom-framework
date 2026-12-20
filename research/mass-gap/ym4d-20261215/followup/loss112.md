# FL112. Cost of fitting the moving transfer and of crossing its seam

20 December 2026 UTC. Same-family working arguments. Independent review open. Ordinary isotropic four-dimensional pure Wilson SU(2), Haar probability, plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$. Follow [FT112](fourier112.md), [CR112 §6](critic112.md) and [TS112](tensor112.md). These are adverse tests at the actual moving calibration. Neither the desired purity lower bound nor its failure follows.

## 1. The residual cannot be removed by a growing list

Use the notation and periodic sequence of FT112 with $B/m\sim C\log S$. Set $H=T^{B/2}/\sqrt{\operatorname{Tr}T^B}$, $\lambda_j=r_j^B/Z_B$, $\rho=H^2$ and $t_K=\sum_{j\ge K}\lambda_j$, starting the indices at zero. Assume the finite moving reading of CQ111 with $\liminf E_P D_m\ge d_0>0$. One can use $d_0=\delta/2$ or $d_0=2\delta-(2+2\delta)\epsilon$ as in FT112 §5. No purity assumption is made. For every fixed $E>0$ with
$$
                         e^{-17E/4}<d_0,\qquad CE>3,
$$
there exist $c,c'>0$ such that eventually, simultaneously over $1\le K\le c'\sqrt S$,
$$
 t_K\ \ge\ c K^{-2} S^3 e^{-EB/m},\qquad
 \sum_{j\ge K} r_j^B\ \ge\ c K^{-1} S^3 e^{-EB/m}.              \tag{1}
$$
For example at $C=C_*$, $d_0=\delta/2$, for every fixed $\sigma<3/170$ with $\sigma\ge0$ the trace mass outside even $K=\lfloor S^\sigma\rfloor$ directions is $\gg S^{-4/5}$ in the sense of a diverging ratio. Indeed $13/17+2\sigma<4/5$. For $CL=13/4$ replace $13/17,4/5$ by $1/17,1/8$. The same lower for $t_K$ applies to the integrated squared error of fitting the half-circle kernel by any rank-$K$ approximation, by projection onto the range and the ordered spectrum of $H^2$. Thus the obstruction applies also to nonpositive fitting schemes. It does not assert a lower bound for pure scalar quadrature of a single trace.

**Removing resonances without a gap.** For the bounded mark $F$ of FT112 §3 and $X=F-\tau_{l e_0}F$, $l=wm$, $J=s/l$, one has without any heat input
$$
                  \|\Pi_q^{\rm time}X\|_{\rm raw}^2\le C_0/J      \tag{2}
$$
at every temporal label. Indeed at distances $2\le k\le J-2$ in strides, the raw correlation of $X$ is the negative centered second difference of that of $F$. The weights $w_k=r_b^{kl-d}r_a^{s-kl-d}/Z_s$ in FT112 §2 are nonnegative convex sequences for $1\le k\le J-1$. The sum of the absolute second differences of each weight over the stated interior is at most $w_1+w_{J-1}$ by telescoping. Apply the two endpoint Cauchy bounds to the absolute coefficients, then charge the three remaining correlations by $\|X\|_{\rm raw}^2\le4$. Fourier inversion proves (2). The argument retains the two differently oriented marks even for nonsymmetric slab readings.

Put $\tau=\sum_{j\ge K}r_j^B$. Fix $0<b<CE-3$. If $\tau\ge S^{-b}$, (1) follows since $Z_B\le K+\tau$ and $S^3e^{-EB/m}=S^{3-CE+o(1)}$. Otherwise $Z_B\le K+1$ and $E_K\ge b/(2C)$ eventually. In each spatial transfer the subspace of energies at most $a=b/(4C)$ has dimension at most $K$. Delete the union of all its time-label differences in those three transfers, at cost $\le 3C_0 K^2/J$ in squared raw norm of $X$ by (2). Apply FT112 (4) with threshold $a$ in the three spatial directions on the remainder. The sup norm of every intermediate mark is at most $2(1+3K^2)$ and the two-high errors remain exponentially small. For every set $A$ of spatial triples this gives
$$
             \|\Pi_A^{\rm space}X\|_{\rm raw}^2
             \le 3C_0 K^2/J+C_1 |A|/J^3+o(1).                     \tag{3}
$$

**Motion gives a fixed lower on the left for a specified set.** Keep outer energies at most $S^{-1/2}$ in FT112 (6). The rest cost $O(Z_B e^{-\sqrt S/2})$ at the two delays. On retained indices all outer weights can be replaced by $r_a^s/Z_s$ up to uniform relative $o(1)$. The corresponding column bounds for $K_F$ and the unpadded mark are one. Thus inner energies below a fixed $\eta>0$ contribute at most $4\eta+o(1)$ to $E_PD_m$, and those above $E$ contribute at most $e^{-17E/4}+o(1)$ by the original buffer. Choose $\eta<E$ small enough that these leave a fixed positive remainder. The sum of the zero-delay reflected weights for the retained pairs with $\eta\le E_b\le E$ is therefore bounded below by a fixed positive constant (the delay multiplier is at most $1+o(1)$). Passing to $X$ keeps a fixed fraction since $|r_a^l-r_b^l|\ge 1-e^{-w\eta}-o(1)$.

Take $A$ to be **all** spatial triples of those pairs. Their reflected sum for the projected $X$ is nonnegative and at most the left side of (3) by raw Cauchy. There are at most $K$ retained outer indices. There are at most $K+\tau e^{EB/m}$ inner indices, so $|A|\le K(K+\tau e^{EB/m})$. Fix $c'$ small enough that $3 C_0(c')^2w$ costs less than half the fixed positive remainder for $X$. Then (3) requires $K(K+\tau e^{EB/m})\gtrsim S^3$, proving the second assertion of (1). Divide by $Z_B\le K+1$ to finish. In particular no growing low-dimensional fit with the above precision can be justified merely by allowing an unknown mixture of hidden labels.

**Which unbalanced test still survives.** For $K=2$ the actual purity is at most $\frac12[(1-t_2)^2+(\lambda_0-\lambda_1)^2]+t_2^2$. Thus $P_B\ge1/2-\epsilon'$ requires
$$
          (\lambda_0-\lambda_1)^2\ge2t_2-3t_2^2-2\epsilon'.
$$
For the two diagonal captures $c_i$ of CR112 (3), write $t=1-c_1-c_2\ge t_2$. Certifying the same lower just with their squares requires $(c_1-c_2)^2\ge2t-t^2-2\epsilon'$. In particular at the stated power tolerances a balanced split of the captured weight is ruled out. The one-cell criterion or an unbalanced test with the tail retained is still possible. The sign alone has $t_2=0$ and violates (1) because it lacks the required simultaneous moving return and spatial transfer identities.

## 2. A cost lower for the actual interpolating ensembles

Use [TS112 (2)–(7)](tensor112.md) for the integrated two-anchor experiment at the moving crossing, $V=s^3$, with $F(t)$ now the log partition, $\mathbb P_t$ the law, $D$ its affine score. For this part the key Wilson inputs are
$$
 c V\le F''(t)=\operatorname{Var}_t D,\quad 0\le t\le1,\qquad
 F'(1)-F'(0)\le CV .
$$
In particular the endpoint ensembles have exponentially small affinity even if $P_B\to1$. For $0\le a<b\le1$,
$$
 \operatorname{Aff}(\mathbb P_a,\mathbb P_b)=
 e^{F((a+b)/2)-(F(a)+F(b))/2}
 \le e^{-cV(b-a)^2/8}.                                          \tag{4}
$$
Subtract $cVt^2/2$ before midpoint convexity. The initial and final endpoint samples cannot simply be recycled as if drawn at the midpoint.

For any increasing mesh $0=t_0<\cdots<t_k=1$ take $n_i\ge1$ fresh independent draws of $D$ at $t_i$, average $e^{h_iD}$ for $h_i=t_{i+1}-t_i$, and multiply the averages. Use independence across steps. The choices may depend on a preliminary independent pilot. Conditional on the design, the product $U$ has mean $P_B$. For $N=\sum n_i$ the relative second moment satisfies
$$
                   E U^2/P_B^2\ge \exp(cV/(2 E N)).               \tag{5}
$$
Indeed the one-draw log relative second moment is $F(t_i+2h_i)-2F(t_i+h_i)+F(t_i)$. Integrate $F''$ against its triangular weight, retaining just the ascending half of area $h_i^2/2$ in $[0,1]$ and using convexity outside. Averaging $n_i$ copies replaces a second moment ratio $x$ by $1+(x-1)/n_i\ge x^{1/n_i}$. Multiply and apply $\sum h_i^2/n_i\ge1/N$, then Jensen over designs. Thus TS112's order $V$ of exact ensemble draws is sharp for bounded relative second moment in this class, even with a pilot. This does not lower-bound arbitrary sampling strategies, nor the complexity of sampling one ensemble. With a single direct product the same estimate gives exponential noise. The physical question remains the **signed** cancellation in TS112 (6). Making both individual positive costs small is impossible.

## 3. A scale at which the long-time test fails

A further discrimination uses the distinct Wilson current inputs [SH69 (1),(7)](shear69.md) and [PA66 (3)](pair66.md). Let $L_\beta=\beta^{1/3}/\log(2\sqrt\beta)^{A_*}$ with the fixed exponent in SH69. Keep $s=m^{12}$, $B/m\sim C\log S$, $B$ even, at couplings tending to infinity. If $L_\beta\ge\eta m$ along a subsequence for some fixed $\eta>0$, then along it
$$
       \liminf\frac{\log G_B}{\log S}\ge3,\qquad G_B=\log Z_B.     \tag{6}
$$
Indeed on the auxiliary circle of length $4B$ use $d=B$, $k=B/2$ in PA66 (3). Then $G_B\ge c B s^3\delta_{\rm info}$, with $\delta_{\rm info}=I(A;Y\mid X,Z)/(3s^3)$ in its notation. The half period in SH69 is now $2B$. If $s,2B\ge C_\varepsilon L_\beta$ use SH69 (7) to get a lower $c_\varepsilon L_\beta^{-4}e^{-2\varepsilon B/L_\beta}$ for $\delta_{\rm info}$. Here $L_\beta\le C'_\varepsilon B$. Otherwise $s\gg B$ and the minimum radius in SH69 (1) is comparable to $B$ with constants depending on $\varepsilon$, so the lower is $c'_\varepsilon B^{-4}$. Hence the lower exponent in (6) is at least $3-2\varepsilon C/\eta$. Take $\varepsilon$ down to zero **after** the subsequential bound. Neither the threshold in SH69 nor its constants have to be uniform as $\varepsilon$ vanishes.

Since $G_B\le-\log P_B$, this rejects FT112 (1) and even the GA30 sublinear log-heat allowance in that regime. Any successful subsequence must have $L_\beta=o(m)$, which also puts $\beta m^3$ within the elementary FT112 budget for $p=2/5$. The moving crossing is not known to land in the excluded regime. The finite-packet inputs of MP112 (3a), if used, put it below that regime. The massless Bose comparison fails the same upper with order at least $(S/\log S)^3$ after removing the zero oscillator. A sufficiently massive free field passes. None of these observations determines the residual in the allowed Wilson regime.

[Controls](loss112.py) · [output](LOSS112.txt). These checks concern the finite inequalities, not a computation of the physical limit.

