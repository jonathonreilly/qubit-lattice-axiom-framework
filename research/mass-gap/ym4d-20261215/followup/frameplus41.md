# AF41+. Second moments for the frame, first moments for the volume average

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, limits41. Working extension of [AF41](averagedframe41.md). Uses the preceding Wilson estimates, plus [MV40](margin40.md), [TB41](tree41.md) and the first-moment packet estimate [SF40 (10)](suffix40.md) with [CR40](cubicroot40.md). No independent or formal verification.

Use AF41 notation, ordinary isotropic pure Wilson SU(2) in four dimensions with action $\lambda^2\sum_p(1-\operatorname{Re}U_p)$, probability Haar and half trace. Take the dyadic open cube of side $M$ on even tori of minimum side divided by $M$ tending to infinity, also in the stationary Perron order. Suppose
$$
                 M^{8/7+\delta}\le\lambda=\sqrt\beta\le M^{10}
$$
for fixed $\delta>0$. Take $L$ dyadic comparable with $M^{47/50}$. Then for every ball of radius $1\le r\le CM$ and deterministic weights $|w|\le r^{-2}$ on its internal face bases,
$$
\begin{split}
 \Big\|\sum_x w_x(Y_x-F_x^T)\Big\|_1&=o(1),\\
 \Big\|\sum_x w_x Y_x\Big\|_2
   &\le C(1+r/L)^2+O_{\log}(r^2 M/\lambda^{5/2})+o(1).             \tag{1}
\end{split}
$$
The errors are uniform in these choices. In particular the second norm is bounded by an ordinary constant for $r\le M^{.92}$. For $r=M$ the first norm of the $Y$ sum is bounded by an ordinary constant using SF40 (10) at the CR40 powers, as the dyadic tree is monotone. This last application concerns the actual full-scale deterministic weights without smoothness, as in the path-change argument. The smaller physical volumes use the same gauge and action throughout.

For $\lambda>M^2$ use AF41 and TB41 directly. Otherwise the AF41 proof of chart existence and derivatives works with chart radius $M^{1.03}$, inner cutoff $M^{1.015}$ and $\epsilon=M^{-.08}$ since $M^{1.03}/\lambda\le M^{-.112}$, so also $\rho\le M^{-.1}$ in [OA40 §1](annulus40.md) eventually. We improve only some of the moment estimates. As there, $\lesssim$ allows fixed powers of $\log M$.

## 1. The second moment before telescoping

Put $g_2(r)=\sqrt r+r^2/\lambda^{6/5}$ and $a_2(r)=\sqrt r+rM/\lambda^{6/5}$. For each prescribed path $P:x\to y$ as in AF41 (1) we have
$$
                      \lambda\|G_x U_P-G_y\|_2\lesssim a_2(r).     \tag{2}
$$
No supremum over the paths is taken inside this norm. In the proof work with second norms multiplied by the indicator of the simultaneous good event of AF41, denoted by $\|\cdot\|_{2,*}$. All paths used are polynomially many. The discarded cost for bounded rotations is negligible. Do not use MV40 as a simultaneous high-order estimate.

Use MV40 and sorting for $g_2$ on each loop in the shifted construction. Minkowski over shifts and the same deterministic tail $Cr/l$ give $\lambda\|B_x^0U_P-B_y^0\|_{2,*}\lesssim a_2(r)$. For straight segments we need the same estimate on the sum of the scaled imaginary parts $B_e$. Write $V_i$ for the successive links in that gauge and $W_i=V_1\cdots V_i$, $W_0=1$. Then
$$
   W_n-1-\sum_{i=1}^n(V_i-1)
                 =\sum_{i=1}^n(W_{i-1}-1)(V_i-1).
$$
Each prefix has second norm of its deviation $\lesssim a_2(r)/\lambda$ on this event, and each edge has uniform deviation $\lesssim1/\lambda$. Thus the scaled error costs $\lesssim r a_2(r)/\lambda$. This proves the partial sum estimate, avoiding the crude $r^2/\lambda$ at the largest scales.

The row summation by parts of AF41 §1, with Minkowski for each deterministic interval, gives bounds $\lesssim a_2(M)$ for each value of $G_0d^*B$ and $\lesssim a_2(r)$ for differences. Put $D=\sup_z\|u_z\|_{2,*}$ for the anchored correction in AF41, taking the supremum **after** the norm. On the good event $\|B\|_\infty+\|du\|_\infty\lesssim1$. Thus $\sup_e\|R_e\|_{2,*}\lesssim (1+D)/\lambda$. The fixed point equation gives
$$
    D\lesssim a_2(M)+(M/\lambda)(1+D),\qquad
    \|u_x-u_y\|_{2,*}\lesssim a_2(r)+(r/\lambda)(1+D).
$$
Absorb the first error since $M/\lambda$ has power slack. The second is then $\lesssim a_2(r)$ since $r\sqrt M/\lambda\le C\sqrt r$ and $M/\lambda\le1$. This proves (2).

## 2. Applying the two costs at different radii

By TB41, (AF41 3) holds for every cell of side $l\le L$. One may apply TB41 to its own side-$L$ ancestor after removing the common prefix in vector norm, since $(47/50)(6/5)<8/7$ and $\lambda\le M^2\le L^{10}$. Thus a cell of side $l$ with weights bounded by $l^{-2}$ costs at most $C(1+l/L)^2$ in second norm by partition. This also gives $C(1+r/L)^2$ for a ball of radius $r$.

Telescope as in AF41 §3 down to singleton side $u\asymp\sqrt\lambda$, $u^2\le\lambda$. If $u>L$, the following estimates simply omit levels below $u$. For the first norm use Cauchy with (2) on the rotation difference and the tree second norm on each piece. For the second norm use the simultaneous bound AF41 (1) on the rotation. At level $l$ the respective costs are bounded up to logs by
$$
      \frac{a_*(l)}{\lambda}(1+r/l)^2
           (1+\min(r,l)/L)^2,\qquad a_*=a_2,\ a
$$
respectively, by counting cells and rescaling the weights. Levels $l\ge L$ cost at most $C_{\log}(1+M/L)^2 a(M)/\lambda=o(1)$ in total even in second norm, since $2(1-47/50)+2-16/7<0$. At $u\le l<L$ the total up to logs is bounded by
$$
 \frac{a(M)}{\lambda}+\frac{r^2}{\lambda^{7/4}}
       +\begin{cases}
            r^2 M/\lambda^{27/10} &\text{first norm},\\
            r^2 M/\lambda^{5/2} &\text{second norm}.
         \end{cases}                                             \tag{3}
$$
Indeed $a_*(l)/l^2$ decreases and $a_*(l)$ increases. Only the final second-norm term can grow.

For the last rotation use AF41 §3 with the same centered singleton. The divergence is still $o(1)$ in second norm by its displayed costs, since $bu\lesssim\lambda^{-1/4}+M/\lambda$, $\theta\lesssim\sqrt M/\lambda+M^2/\lambda^2$ and $\sqrt M u/\lambda\lesssim\sqrt{M/\lambda}$. In the product derivative use AF41 (5) with $b=a(u)/\lambda$ in second norm and $b_2=a_2(u)/\lambda$ in first norm. Indeed in first norm each of the insertion direction errors along the two monotone suffixes is bounded using (2) separately before summing the deterministic absolute weights. The bound on $\xi$ is unchanged, with $1/\lambda\le b_2$. For the residual in first norm use Cauchy between the coefficient of second norm $\lesssim b_2$ and the singleton residual of second norm $\lesssim u^{-2}$. In second norm retain the simultaneous coefficient bound $\lesssim b$ on the good event. As in AF41 the good event is used only for estimates. Exceptional costs remain negligible under the same cutoff convention. The total costs in these norms are at most
$$
           C_{\log}\big(r^2 b_* (u^{-2}+\lambda^{-1})
                                    +M/\lambda^2\big),
            \qquad b_*=b_2,\ b
$$
respectively, as $\sum|w|\le Cr^2$. These are covered by (3) and a vanishing term, proving (1).

For the Hodge kernel $K=(d^*G_2,dG_0)$ of SH40 §4b and truncation $K_s$ to distances $\le s$, the remaining shells against $(Y,\eta)$ therefore cost in second norm, per coordinate,
$$
 C/s + C M/L^2 + O_{\log}(M^2/\lambda^{5/2}) .
$$
Indeed the deterministic kernel is bounded by $Ck_3$, so divide (1) by $r$ and sum on dyadic shells. Use $(1+r/L)^2\le 2(1+r^2/L^2)$ and the square sum for the Gaussian source. The last two terms are $o(M^{-.8})$. A full second moment at macroscopic radius without losses is not proved here. At $\lambda=M^{8/7}$ the price $M^2/\lambda^{7/4}$ in (3) has no slack. Neither a mass nor a spectral exclusion is inferred from this calculation. Search and source context as in AF41 and TB41.

[Exact powers and ordered prefix test](frameplus41.py) and [output](FRAMEPLUS41.txt).
