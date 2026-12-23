# CW181i. A common coordinate frame for the two walks

23 December 2026 UTC. OpenAI Codex. Working argument extending the finite-torus range of [FT175i](finite175i.md). This note proves the local estimates needed for the signed period change. Use the ordinary four-dimensional isotropic pure Wilson SU(2) tori, probability Haar, half trace and large $\beta$. The exponents below concern the input stencil, not a physical gap. Independent verification open.

## 1. Two uses of a coordinate path

Use [CU173i](curl173i.md) for scaled imaginary faces $F_p$, the fixed-order moment estimate $\|1-U_p\|_q\le C_q\epsilon$ and the first-order contact calculation. Set
$$
 \epsilon=\beta^{-1/2},\quad A=19/2,\quad K=\lfloor\epsilon^{-1/A}\rfloor,
 \quad L=K^2,\quad H=\lceil K^{51/25}\rceil,\quad M=\lceil K^{14/5}\rceil .
$$
Take even sides at least $64/\epsilon$. Use one prescribed coordinate order throughout a box. Paths go from a common base to each point in that order on its embedded lift. Two gains over charging the full area of the box are used here.

* For vertices a unit distance apart the two paths differ, after the final bond, by at most $C R$ elementary swaps in a box of radius $R$. Move the final bond backwards through the later runs, then cancel or extend its own run. Either orientation works. Consequently the discrepancy in every fixed finite norm is $O(\epsilon R)$. The same applies to bounded offsets with their local comparison paths. Each fixed bond occurs at most once on a given coordinate route.
* In the moment comparison below, choose **those same paths for every slot of every scalar filter**, including translates. There will be no path alteration charged against the product of four absolute coefficient sums. Path alteration back to the physical field belongs to a single factor in the action estimate.

For the first-order equations with one face variable and the other one or three fixed, take the product moment $C$ in this frame. Let $P_0$ denote the sum of free projection columns contracted with each other slot and multiplied by the remaining moment as in [DS174i (3)](stencils174i.md). In the box with unit margins
$$
             d(C-P_0)=O(\epsilon R),\qquad
             d^*(C-P_0)=O(\epsilon R).                                 \tag{1}
$$
Indeed the unit cube identity and link variation require only the neighboring comparisons above. For the latter use speed $\epsilon$ along the input color transported to the source in the same coordinate convention. Its divergence and the derivatives of each fixed-slot route have cost $O(\epsilon)$ by the occurrence count. Incidences of the varied link in a fixed face give the signed unit contact, up to the neighboring path errors and the elementary chord error. Products use the bounded face moments. Since $P=dd^*/\Delta$ on two-forms, $dP=0$ and $d^*P=d^*$ in this formula. No estimate on a macroscopic Wilson line conditional on another observable is needed.

## 2. Short rectangles on every such torus

For every fixed $C_*$ and coordinate rectangle of longer side $1\le R\le C_*K^2$,
$$
                      \|1-U_{\rm rect}\|_4\le C\epsilon\sqrt R.        \tag{2}
$$
Here are the changes to [LC175i §§2–3](local175i.md). Use $H_0=\lceil K^{5/2}\rceil$, $M_0=\lceil K^{49/10}\rceil$ **only here**. In the common coordinate frame take one color, the tiled face indicator $f$ and $Y=\langle f,F\rangle$, $u=\|Y\|_4$. Extend the scalar lists by zero as in LC. Its two summations by parts on endpoint probabilities give
$$
 \|(Q^{M_0}F)_p\|_4
 \le C M_0^{-1}\{H_0^{3/4}\sqrt{\log(2H_0)}+\epsilon H_0^4\}
                 +O(K^{-100})\le C K^{-3}
$$
at every original face. Here $Q=I-\tau\Delta$, $0<\tau<1/16$, on the four-dimensional lattice. Indeed $H_0^2/M_0$ grows as a positive power, the mixed weight difference has first norm $O(M_0^{-1})$, and [FH173i (4)](four173i.md) supplies the rectangle chord before improvement. The first exponent is $1.875-4.9=-3.025$. Multiplication by $R^2$ leaves at most $C\sqrt R$.

Use LC (3)–(4), including $\|a\|_1+\|b\|_1\le C R^2\sqrt{M_0}$ and the perimeter pairing $\langle a,d^* f\rangle\le C R$. In LC (5) the comparison in §1 costs $C\epsilon H_0 u^3$ in either first-order equation. When differentiating $Y$, its incident faces give error $C\epsilon H_0$ in second norm. The measurement routes cost $C\epsilon R^2$ since the specified varying link occurs at most once per route. The latter two errors multiply $u^2$. With the same walk tail outside the box this gives
$$
 u^4\le C\sqrt R\,u^3+C R u^2+
 C\epsilon R^2\sqrt{M_0}\{H_0 u^3+(H_0+R^2)u^2\}.
$$
The coefficient with $H_0$ has power at most $-9.5+4+2.45+2.5=-0.55$. Divide the last coefficient with $R^4$ by $R$ **before** using the upper on $R$. Its power is at most $-9.5+6+2.45=-1.05$. Thus $u\le C\sqrt R$. Recover all three colors and telescope the full quaternion as in LC. The scaled real linear part costs $C\epsilon R^2$, the product and route remainder $C\epsilon(R^4+R^2H_0^2)$ in fourth norm. Both are bounded. This proves (2), including the possible negative real part.

## 3. The contact comparison on a block

Take $Z$ among $F,a_L,U_K$ in [SW175i §2](split175i.md), any fixed unit translates and differences, or their scalar averages over displacements of size $O(L)$. Thus $a_L=G_{3,L} d_\perp^* B$, $U_K=(T_1-T_1^{-1})G_{4,K}G_{3,K}d_\perp^* B$ on the transverse faces $B$, with $G_{d,k}=\tau\sum_{j<k}(I-\tau\Delta_d)^j$. These are scalar filters of absolute coefficient sums $O(K)$, by putting each difference on a walk. Use §1's coordinate paths on **all input faces** of a block of radius a fixed multiple of $H$, with room for all central positions and deterministic stencils. Compare to the centered free Gaussian projection covariance of DS. Then
$$
 \boxed{\quad
 |E Z_1 Z_2-E_0 Z_1 Z_2|\le C K^{-2},\qquad
 |E\prod_{i=1}^4 Z_i-E_0\prod_{i=1}^4 Z_i|\le C K^{-2}\log(2K).
 \quad}                                                               \tag{3}
$$

For the first-order remainder move one difference onto the walk as in FT §3. The norm of the difference of the $j$-step weight in counting first norm is at most $C(1+j)^{-1/2}$. Thus $I-Q^M$ applied to the error via (1) costs $C\sqrt M\epsilon H$. Multiplying even by all four coefficient sums costs
$$
                 C K^4\sqrt M\epsilon H=O(K^{-2.06}).
$$
The contribution from near the artificial boundary is smaller than any fixed inverse power. Use larger fixed multiples of $H$ for the zero extension, with the observation points a distance at least $H$ from its edge. The bounded-step tail applies for each $j\le M$ since $H^2/M$ grows polynomially. The projection columns and raw moments stay bounded outside. Use the same tail for any earlier averaged slots as in FT. Charging arbitrary path changes at this stage by $K^4\epsilon H^2$ would give only $K^{-1.42}$.

For the final smoothed slot switch to a **smaller summation box**, retaining the original routes. For $l$ between fixed positive fractions of $M$ and $M$, restrict endpoint displacements to radius $D=\lceil K^{3/2}\rceil$. The omitted mass is exponentially small in a power. In each face plane the cumulative rectangle of side at most $2D+2$ has fourth norm at most
$$
              C(\sqrt D+\epsilon D^4+\epsilon D^2 H^2).
$$
Indeed (2) applies to its holonomy. Replacing paths from the common base by the path to the rectangle corner followed by the tiling routes costs at most $C\epsilon H^2$ per scaled face in fourth norm by the area comparison with higher face moments. The nonlinear product costs $C\epsilon D^4$ after scaling. Sum by parts in both face directions as in LC, giving
$$
             \|(Q^l F)_p\|_4\le C K^{3/4-14/5}=C K^{-2.05}.
$$
For $a_L$ put the difference on half the final walk at cost $C L/\sqrt M=O(K^{0.6})$. For $U_K$ put the two differences on separate thirds at cost $C K^2/M$. The remaining fraction suffices for the preceding display. These operations commute on the zero-extended scalar list. Contributions from displacements outside the larger block are negligible even after polynomial coefficient sums, by expanding differences into shifts there. The free version has at least the same smoothing by the bounded covariance multiplier, or by the fourth norm of a scalar smoothed Gaussian. Hence each final averaged slot has fourth norm $O(K^{-1})$. Telescope first pairs then quadruples as in DS (4). In the latter the pair error multiplies at most $C\log(2K)$ by the free integral of [JM173i §5](adapt173i.md). This proves (3).

In particular SW (3) holds, since in its free estimate the transverse walk has length comparable to $L$, and (3) applies to each averaged list. Likewise the fourth norms of $a_L,U_K$ are at most $C,C\sqrt{\log(2K)}$. The coefficient of a raw face in $U_K$ also has **squared sum at most $C\log(2K)$ over all offsets and input types in a row**. Indeed its squared Fourier symbol is bounded by
$$
              C\,\frac{\min(1,K\lambda)^2}{\lambda\omega},
 \qquad \lambda=\omega+2-2\cos k,\quad
 \omega=4\sum_{\nu=2}^4\sin^2(q_\nu/2).
$$
Above $|q|=K^{-1/2}$ integrate in $k$ first to get $C\omega^{-3/2}$. Below that radius the $k$ integral before $1/\omega$ is at most $C\sqrt K$ by splitting at $K^{-1/2}$. This proves the squared sum by Parseval, with the same bound after bounded incidence at an input link. This last argument uses the raw coefficient multiplier, not just its value on projected free faces.

This estimate and (3) have different path conventions. The squared coefficient sum permits arbitrary orthogonal transports at the individual inputs when bounding a derivative row by incidence. The moment estimate uses precisely (1)'s common frame. Returning to actual transports before using (3) requires the separate comparisons in the score calculation.
