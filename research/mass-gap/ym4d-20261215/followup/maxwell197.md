# MW197. The single agreement count in a Wilson weak-coupling window

26 December 2026 UTC. Working deduction on the [SQ160i](pressure160i.md) and [LS160i](signal160i.md) short-scale inputs, including their chart and comparison hypotheses. This tests [TS196](stack196.md) on the actual isotropic pure SU(2) Wilson tori, probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$. The calibration here has a massless local sector. It is not identified with interacting Yang–Mills theory.

## 1. One trajectory and the two pressure estimates

Let $m\to\infty$, $m^{2+\epsilon}\le\beta\le m^5$ for fixed $0<\epsilon\le3$, $J=\log\beta$, $b=b_m\to\infty$ with $b\le C J^2$. Choose even $s$, $L=s/m$ with $\log L\sim J^6$. Use $H=2j$, $j/m\sim C_*\log L$, $C_*>0$. Keep this coupling on all comparison volumes. In TS196 take
$$
 D\sim mb\text{ even},\qquad u\sim m b^{1/3},\qquad W\sim H b^{-1/3}.
$$
Round to integers. Then
$$
 \theta=mD^3[p(H,D,D,D)-p(H,s,s,s)]\sim\frac{3Z}{\pi^2 b},\qquad
 N\sim\frac{C_*}{16}\frac{L^3 J^6}{b^{11/3}}.                      \tag{1}
$$
Here $Z=\sum_{0\ne n\in\mathbb Z^3}|n|^{-4}$. Use [CP197 (2)](pressure197.md) at $H/D=O(J^6)$ with $mJ/H=O(J^{-5})=o(1/b)$. The simpler sixteen-corner error $O(Jm/D)$ would not suffice for $b=\log J$. We have $u/W\to0$, $W/H\to0$ and $(\theta u/m)H/W=O(b^{-1/3})$. The count of centers is $\lfloor s/(2D)\rfloor^3(1+\lfloor W/(4u)\rfloor)$, proving (1).

For [PA197](pairs197.md) take $h=2\lfloor g/4\rfloor$, $g=\lfloor j/2\rfloor$. The **same** spatial torus at both times has
$$
 R=\log Z_h-\log Z_H
   \sim \frac{\pi^2}{15}(8^3-1)\frac{s^3}{H^3}.                    \tag{2}
$$
Indeed $h/H\to1/8$. For $t=h,H$ take $M=\lceil tJ^3\rceil$ in [AX158i (6)](extend158i.md) with [SQ160i §5](pressure160i.md)'s improved coupling range. Both $2M\le\beta^{1/(2+\epsilon')}$ for fixed $0<\epsilon'<\epsilon$ eventually, and $s\ge M$. At the eight spatial corners with time fixed and the sixteen four-dimensional corners the same $\kappa/\beta$ cancels in the pressure difference with the infinite time side. AX158i (4) extends each error to the large spatial sides. Thus $\log Z_t=6s^3 I(t)+O(s^3 J/M^3)$ for the transfer divided by its own Perron value. Here $t^3 I(t)\to\pi^2/90$ by the radial integral of [TP65 §5](pressure65.md). This proves (2). No large-aspect chart is applied directly at spatial side $s$.

## 2. One fixed bounded word

Use the first slot in [LS160i (1)](signal160i.md), with [LC158i §1](local158i.md)'s profile $\phi$, a nonzero nonnegative smooth compactly supported product with identical factors in $(0,A)^4$ for fixed $A$. On that free box of physical width $A$ take the principal link logs $\mathcal A$ in a frame with $d^*\mathcal A=0$ including the boundary and $\|\mathcal A\|_4\le\exp[-(\log\log(m+10))^2]$. Use the invariant reading
$$
 J_m=\exp(-|X_m|^2/2),\qquad
 X_m=\sqrt\beta\sum_x m^{-2}\phi(x/m)(d\mathcal A)_{12}(x).
$$
Take zero when infeasible, equivalently the maximum over feasible frames and zero by [LR159i §1](reading159i.md) and its small-frame uniqueness input. Anchor the box so $\phi$ measures time inward from the final face, using time reversal of the whole reading when needed. The spatial curl is even under time reflection. Use $F=(J_m-\tau_{-a}J_m)/2$ with $a=\lceil m\rceil$.

Here is the rectangular step for fixed-time products. For each fixed finite placement rescale its bounded Lipschitz product to $0\le f\le1$ and take $\ell=\lceil C_f m\rceil$ large enough to enclose it with spare margins. Set $K=2\lceil J^4\rceil$, $M=K\ell$, $k=K^4$. The sparse tilt estimate in [LS160i §4](signal160i.md), using its first slot only, gives on the $M$ cube
$$
        \log E_M e^{\eta S_f}\le\eta k b_f+o(J^2),
        \qquad \eta=\pm J^2/k ,
$$
where $S_f$ sums the reflected cells and $b_f$ is the infinite Maxwell expectation. To pass to lengths $n=(H,s,s,s)$ all $\ge M$, use [TP158i §3](tile158i.md) with $q_i=\lfloor n_i/(2\ell)\rfloor$ in each axis. Write $\alpha=\prod_i(2q_i\ell/n_i)\ge1/16$. The reflected kernel and its adjoint alternate on marked cells. In axis $i$ use
$$
 \operatorname{Tr}[(W_0 W_0^*)^{q_i}T_0^{n_i-2q_i\ell}]
 \le (\operatorname{Tr}(W_0 W_0^*)^{K/2})^{2q_i/K}
       (\operatorname{Tr}T_0^M)^{(n_i-2q_i\ell)/M}
$$
by operator norm on the blank portion and trace power monotonicity, $2q_i\ge K$. The blank term is wholly unmarked. Iteration and Jensen on the original rectangle yield
$$
 \eta k E_n f\le \log E_M e^{\eta S_f}
                  + M^4[p_0(M)-p_0(n)]/\alpha.
$$
The last term is $O(J)$ by the sixteen $M,2M$ corners in SQ160i and AX158i (4)–(5). Both signs give the specified convergence. Only fixed placements were passed to Maxwell. No comparison was needed for the growing list or the law conditioned on its prefix.

Let $v=\int\phi^2/2$. From the limiting covariance in LS160i, the centered radial return is [LC158i (1), §4](local158i.md)
$$
 B(t)=[(1+v)^2-c(t)^2]^{-3/2}-(1+v)^{-3},
 \qquad
 c(t)=\iint\phi(x)\phi(y)
 \left[-(\partial_1^2+\partial_2^2)\frac{1}{4\pi^2|z|^2}\right]_
 {z=(x_{\rm sp}-y_{\rm sp},t+x_4+y_4)}dx\,dy .
$$
For large $t$, $c(t)=t^{-4}G(1/t)$ with $G$ analytic near zero and $G(0)=(\int\phi)^2/\pi^2$. Indeed after factoring out $t$, the squared denominator in the Green function is bounded away from zero on a common small complex disk in $1/t$ by compact support. Thus $B(t)=t^{-8}G_1(1/t)$ with $G_1(0)=3(\int\phi)^4/[2(1+v)^5\pi^4]>0$ and analytic $G_1$. Using the second derivative integrated over two unit intervals gives, for fixed $t$ first,
$$
 \lim_m B_F(\lfloor mt\rfloor)=
 \tfrac14[B(t)-2B(t+1)+B(t+2)]\sim 18G_1(0)t^{-10}.               \tag{3}
$$
This step uses differentiability of the expansion, beyond the leading equivalent.

## 3. Both sides of the single-copy estimate

For this list let $P_2,M_N,\mathcal D$ be the summed pairs, second moment per sign and count divergence in PA197 and TS196. Then
$$
 \begin{split}
 L^{6-o(1)}&\le P_2\le O(L^6 J^{-36}),\\
 L^{3-o(1)}&\le M_N,\ \mathcal D\le O(L^3 J^{-42} b^{11/3}),
 \end{split}                                                        \tag{4}
$$
where both bounds on the second line apply to each quantity separately. For the upper bounds apply PA197 (1), (1)–(2) above and TS196 (9). The additive $O(\log N)$ is negligible.

For the lower bounds, [TS196 (5)–(6)](stack196.md) gives $e^2=O(b^{-1/3})$ on the original circle with all earlier signs. By the direct sum triangle inequality at $l=\lfloor mt\rfloor$,
$$
 \left[N^{-1}\sum_i B_{D_i}(l)\right]^{1/2}\ge\sqrt{B_F(l)}-e .
$$
For each $\nu>0$ choose $t$ sufficiently large but fixed using (3). The average is then $>e^{-\nu t}$ eventually. Each nonnegative residual return is log convex with $B_{D_i}(0)\le1$. Put $d=g+2W$. For any $l_i=g+2(r-r_i)\in[g,d]$, one has $B_{D_i}(l_i)\ge B_{D_i}(l)^{d/l}$ using also $B_{D_i}(l)\le1$. All gaps fit on the circle. Jensen lower bounds their average by $e^{-\nu td/l}$. Since $d/m\sim(C_*/2)\log L$ and $\nu$ is arbitrary, the exact mean identity of TS196 §3 yields $\mathcal D\ge N L^{-o(1)}/32$. TS196 (9) gives both remaining lower bounds. This uses neither a uniform-in-time Maxwell approximation nor independent spatial samples.

The same lower logarithmic exponents follow for every other admissible TS196 grid on this trajectory with (6) tending to zero. The explicit upper powers in (4) used the displayed family of grids. In particular $b=\log J$ gives the upper $O(L^3 J^{-42}(\log J)^{11/3})$ for $M_N$ and $\mathcal D$. The weak-coupling family therefore passes the spatial pressure test and fails every strict subcubic exponent for this one-copy count. This is a counterexample to inferring that saving from the pressure test on general weak-coupling sequences. No claim about totality, vacuum multiplicity of a larger reconstruction or an interacting calibration follows. [Finite controls](maxwell197.py) test the blank rectangular strip, scaling and second-difference factor. No independent or formal verification.
