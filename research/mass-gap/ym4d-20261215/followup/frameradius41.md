# AF41R. The last frame change at a radius larger than the singleton core

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, limits41. Conditional on [AF41](averagedframe41.md), [AF41+](frameplus41.md), [TB41](tree41.md), the local inputs there and the indicated Wilson score estimates of [SF40](suffix40.md), [SP40](seamphase40.md) and [CR40](cubicroot40.md). For the full-volume first moment below the CR40 range use also the path estimate of [CR41 §4](cr41.md). Same-family argument, no independent or formal verification.

Use the same isotropic four-dimensional pure Wilson SU(2) law with probability Haar, plaquette action $\lambda^2(1-\operatorname{Re}U_p)$, real part the half trace. On even tori with minimum side divided by the open dyadic chart side $M$ tending to infinity, or in the Perron order sending the time period to infinity first, take
$$
                   M^{40/37+\delta}\le\lambda=\sqrt\beta\le M^{10}
$$
for fixed $\delta>0$. Put $L\asymp M^{9/10}$ dyadic. For deterministic scalar weights $|w_x|\le r^{-2}$ supported on internal face bases in a ball of radius $1\le r\le CM$, in the AF41 notation,
$$
 \begin{aligned}
   \Big\|\sum_x w_x(Y_x-F^T_x)\Big\|_1 &= o(1),\\
   \Big\|\sum_x w_x Y_x\Big\|_2 &\le C(1+r/L)^2+
              O_{\log}(r^2/\lambda^{7/4}+r^2M/\lambda^{5/2})+o(1).
 \end{aligned}                                                     \tag{1}
$$
In particular the full-volume first norm of the $Y$ sum is bounded by an ordinary constant by CR41’s extension of SF40 (10). If the lower bound is strengthened to $M^{12/11+\delta}$, CR40 suffices in place of CR41. This is the only use of CR41. The second norm is bounded for $r\le M^{.85}$. For the Hodge convolution $K(Y,\eta)$ of SH40 §4b the tail beyond $s$ in second norm per coordinate costs at most
$$
 C/s+C M/L^2+O_{\log}(M/\lambda^{7/4}+M^2/\lambda^{5/2})
              \le C/s+o(M^{-.70})                                 \tag{2}
$$
by dyadic summation as in AF41+. Here and below $\lesssim$ allows fixed powers of $\log M$. The estimates concern one true law with the independent projected normals. We make no claim on a pointwise exterior condition or a spectrum from (1) alone.

Use chart radius $M^{1.01}$, inner cutoff $M^{1.005}$, $\epsilon=M^{-.07}$. The radius divided by $\lambda$ is at most $M^{-.071}$. Thus all the deterministic chart estimates still hold, taking $\rho\le M^{-.07}$ and sixteen iterations in [OA40 §1](annulus40.md), since $\rho^{16}=o(M^{-1})$. The negligible-event convention is exactly that of AF41, the simultaneous good bounds are used only after differentiations. For the reference in RL40 §1 use maximum threshold $M^{.002}$, and $30$ couplings still suffice in SH40 §6. When using the higher-power cases of AF41 and AF41+, their proofs apply with these smaller chart cutoffs by the same supremum estimate and uniqueness.

## 1. Choose different final cell sides for the two norms

For the second norm use AF41+ §2 unchanged with singleton side $\asymp\min(\sqrt\lambda,M)$ and the new $L$. TB41 applies on the side-$L$ cells since $(9/10)(6/5)=27/25<40/37$ (for $\lambda>M^2$ use TB41 on the full cube). The fixed-tree cost is $C(1+r/L)^2$. At levels $l\ge L$ the additional rotation costs at most $C_{\log}(1+r/L)^2 a(M)/\lambda$ in sum, absorbed in the first term since $a(M)/\lambda$ has power slack. At lower levels keep both terms of AF41+ (3), even when they grow. This proves the second inequality of (1). At $\lambda=M^{40/37}$ the powers of the last error term for $r=M^{.85}$ and in (2) are $-1/370$ and $-26/37$ respectively.

For the first norm it suffices to handle $\lambda\le M^{6/5}$ by AF41+. Use AF41+ §1 here just for its estimate (2). Its proof in this range only uses the MV40 lift margin with $\sqrt\lambda\le M$, the good-event bounds of AF41 and absorption with $M/\lambda$ tending to zero with power slack. The full AF41+ conclusion at the smaller power is not invoked. Stop the dyadic telescope at side
$$
 d\asymp\lambda^{3/5},\qquad
 b=a_2(d)/\lambda,\qquad B=a(d)/\lambda.
$$
Here $a(l)=\sqrt l+lM/\lambda$ and $a_2(l)=\sqrt l+lM/\lambda^{6/5}$. At levels $l\ge L$ the cost by Cauchy is at most $C_{\log}(1+M/L)^2 a_2(M)/\lambda=o(1)$. At $d\le l<L$ it costs in total
$$
      \lesssim a_2(M)/\lambda+
                  M^2/(\lambda d^{3/2})+M^3/(\lambda^{11/5}d)=o(1).
$$
Indeed $M\le\lambda^{37/40}$ gives powers at most $-1/20,-1/40$ in the last two terms. No maximum over rotations is taken in the second moment used for this estimate.

## 2. The derivative only needs the path from the cell corner

Let $c=c(x)$ be the **lower corner** of the final side-$d$ cell of $x$. The fixed tree path $T_c$ is a prefix of $T_x$. Write $S_x=T_c^{-1}T_x$ after deleting that prefix. This is monotone from $c$ to $x$, of length $O(d)$. The frozen transport is exactly $G_c S_x$.

Use the centered singleton decomposition of [H37 (5)](heat37.md) at $x$ of radius $R\asymp\lambda^{2/3}$ with a sufficiently small fixed prefactor, as in SP40. Write $P^x$ for its tree, $D_\alpha^x$ for its Haar-divergence-free insertion with potential $h_x$, and $A^x_\alpha$ for its scalar score residual, distinct from the chart link array $A$. For one output component the coefficient of the color change is the corresponding entry of
$$
             C_{x\alpha}=
     (\operatorname{Ad}_{G_x}-\operatorname{Ad}_{G_c S_x})
                          \operatorname{Ad}_{(P^x_x)^{-1}} e_\alpha .
$$
Its size costs $\lesssim B$ simultaneously and $\lesssim b$ in second norm by AF41 (1) and AF41+ (2). Its full raw gradient row norm costs $\lesssim\sqrt d+B\sqrt R$. Indeed the two chart rotation derivatives cost a constant by SH40 (8), the suffix costs $O_{\log}(\sqrt d)$, and on differentiating the inner rotation the original difference remains. The AF41 (2) derivative estimate applies at this radius: its proof uses only the good offset, $|h_x(y)|\le C k_3(y-x)$, and the short-path comparison on the embedded lift. It needs no residual estimate at radius $R$.

The product derivative satisfies
$$
             |D^x_\alpha C_{x\alpha}|
                  \lesssim \lambda^{-1}+k_2(q-x)                    \tag{3}
$$
on the good event. The inner path derivative fixes its own color. At $x$ the leading gauge derivative is parallel to $v=\operatorname{Ad}_{G_x(P^x_x)^{-1}}e_\alpha$. At $c$ it is a scalar times $v$ of size at most $C(k_2(c-x)+k_2(q-x))$. The difference of $v$ from the frozen color costs $\lesssim a(1+|c-x|)/\lambda$ by monotonicity. Multiplication by $k_2(c-x)$ leaves $\lesssim1/\lambda$. All errors obey (3) by AF41 (2). Each insertion in $S_x$ at tail $y$ has a remaining suffix of length $O(1+|y-x|)$. Its deviation from the frozen endpoint direction costs $\lesssim(1+|y-x|)/\lambda$ by comparison with the good inner path from $y$ to $x$, using the loop of SF40 (5) or AF41 (1). Its aligned bracket vanishes. Sum with $|h_x(y)|$ along the monotone suffix. This proves (3), whose cost in the product rule is $\lesssim M^2/\lambda^2+1/\lambda=o(1)$ since $\sum |w_x|k_2(q-x)\le C$.

The product rule [PC39 (3)](paths39.md) also gives a divergence with field $\sum w_x C_{x\alpha}h_x(y)\operatorname{Ad}_{(P^x_y)^{-1}} e_\alpha$. Its second norm costs
$$
 \lesssim B(1+R^{3/2}/\lambda)+BR/\sqrt\lambda
                  +R(\sqrt d+B\sqrt R)/\lambda=o(1).                \tag{4}
$$
For the frozen Hessian use the proof of [CW40 §1](carry40.md), rotating each summand into its own inner frame. SR40 gives scaled chord $\lesssim\sqrt R$ through this fixed multiple of $\lambda^{2/3}$. The ordinary curl costs $\lesssim B$ by its kernel sum, the mismatch costs $\lesssim BR^{3/2}/\lambda$, and replacing the final face by identity costs $\lesssim B^2R^2/\lambda$ in the square. The scaled full Hilbert–Schmidt gradient uses the row bound above, also for the inner generator, and $\|K_R*|w|\|_{\ell^2}\lesssim R$, $K_R=k_3{\bf1}_{|\cdot|\le CR}$. This pays for the reversed product by Cauchy. For the one-link bracket use the gradient times $BR/\lambda$, which is covered before taking square roots by the sum of squared costs. In (4), $B\lesssim\lambda^{-19/40}$ and $R\sqrt d/\lambda\lesssim\lambda^{-1/30}$. Keeping a full side-$M$ path in this gradient would lose the latter saving.

## 3. Residual against the chart coefficient

Set $j\asymp\lambda^{1/3}$ dyadic. Use the split $\lambda A^x_\alpha=U^x_\alpha(j)+V^x_\alpha(j)+E^x_\alpha(j)$ of SF40 (6)–(7) at the radius of SP40 (14). In this range the last two terms together have second norm $\lesssim\lambda^{-1/3}$ by the H37 shell estimates. Since $b\lesssim\lambda^{-27/40}$, their first norm after multiplying by $w C/\lambda$ and summing is $\lesssim M^2 b/\lambda^{4/3}=o(1)$.

In $U$ the terms at $z$ carry weights bounded by $C k_3(z-x){\bf1}_{1+|z-x|\le j}$ times a scaled word in the $P^x$ frame against the rooted face at $z$. Write $t=t_{xz}$ for its local common side. The word and its scaled gradient cost $\lesssim\sqrt t$ in the required moments, $t\le C(1+|z-x|)$, and $\sum_{z:\,1+|z-x|\le j} k_3(z-x)\sqrt t\lesssim j$ by the centered seam count of SF40 (7). Apply the third integration of SP40 §4 at $z$ with centered singleton radius $u\asymp\sqrt\lambda$ and $u^2\le\lambda$.

* The divergence is bounded in second norm by $\lesssim u j^{5/4}/\lambda$. Indeed the positive majorant $\sum_x |w_x| K_j(z-x)\sqrt{t_{xz}}$ has mass $\lesssim r^2 j$ and maximum $\lesssim r^{-2}j^{3/2}$, hence second norm $\lesssim j^{5/4}$. The same majorant up to logs works for the field and scaled gradients before convolution by $K_u$, by the preceding row estimates and the product rule. Apply DA33.2 and restore $1/\lambda$.
* The singleton residual at $z$ and the product derivatives on factors other than $C_{x\alpha}$ cost $\lesssim M^2 B j/\lambda^2$ in first norm. Use the simultaneous $B$ estimate, Cauchy with the CT34 §6 residual of second norm $\lesssim1/\lambda$, and the same-color calculation in SF40 §4 on the inner scaled word. There the leading derivative at identity contracted with the inserted color vanishes. Its errors cost $\lesssim\sqrt t$ before division by $\lambda$. Derivatives on the remaining transports have log-bounded path sums. Here no enhanced moment on $C$ is needed.
* For a derivative on $C_{x\alpha}$ the two deterministic paths $S_x,P^x_x$ cost at most $C\sum_{y\text{ on paths}} k_3(z-y)$ per insertion, counting occurrences. The weighted sum over $z$ of this bound times $K_j(z-x)\sqrt t$ is $\lesssim1$. Indeed $k_{5/2}*k_3\le Ck_{3/2}$ by four-dimensional shells and $k_{3/2}$ sums on each straight run. For the two chart rotations, AF41 (2) including the leading scalar gives
$$
       |\xi_x^z|+|\xi_c^z|\lesssim
                     k_2(x-z)+k_2(c-z)+k_2(q-z).
$$
All arguments lie at distance $O(M)$, where $k_1/\lambda+\lambda^{-2}\lesssim k_2$. For a singleton centered outside $Q$ no aligned chart color there need be chosen. In SH40 (8) restrict the source to $Q$. Its direct term is bounded by $C(k_2(y-z)+k_2(q-z))$ at $y$ by $k_3*k_3\le C k_2$. Feedback on this majorant costs a factor $O_{\log}(M/\lambda)$ since $k_3*k_2\le C k_1$, $k_1\le CMk_2$ on this lift, and $k_3$ has row sum $O(M)$. This proves the same bound by absorption. Each kernel again has bounded weighted sum since $k_{5/2}*k_2\le C k_{1/2}$. Thus this part costs $\lesssim M^2/\lambda^2$ in first norm.

All costs vanish, since $j^{5/4}/\sqrt\lambda\lesssim\lambda^{-1/12}$ and $Bj=o(1)$. This completes (1). The residual was integrated with the chart cutoff as in SH40. The derivative of that cutoff has negligible contribution even with all polynomially many factors and no restriction was imposed on the tested Wilson history.

**Scope and adverse tests.** At $\lambda=M^{40/37}$ the displayed frame errors themselves still have power slack. The full-volume first moment of the fixed tree is a separate input from CR41, whose proof has critical prices there. This calculation does not put a crossing at a definite power or establish any rate on the vacuum complement. The [diagnostic](frameradius41.py) checks the individual prices and the loss from a full path in the gradient. Source searches as in AF41, TB41 and SP40.
