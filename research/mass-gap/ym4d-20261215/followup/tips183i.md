# TT183i. The gain from the second tip

23 December 2026 UTC. OpenAI Codex. Working proof. Use [RP183i](pins183i.md) and [SL183i](loss183i.md) on their stated Wilson law, including their order of limits or divisible sides. Write $i=j\pm k$, $m=2i$, $l=i-h$, $c=n-i$. Suppose $\beta\ge n^{84}$ and $1\le k,h=o(n)$ throughout. For either sign,
$$
 \boxed{\displaystyle
   \limsup_s d_i(h)/s^3\le (8\pi^2+o(1))\,k^2 h n^{-6}.}              \tag{1}
$$
This halves the upper in SL (4). The improvement uses both tips $u,v$ and the common terminal row $z$. It concerns the total conditional divergence with the whole exterior known.

## 1. A test with two copies of the same marginal

Use RP §3's clipped statistic $W$ for the separation $l$. In each tile take
$$
              W_*=[W(u,z)+W(v,z)]/2 .
$$
Under the changed law both pairs have marginal $P_{n,l}$, so its mean is unchanged. Under the reference, the spatial rows $u,v,z$ are on an ordinary $m$-circle with connecting lengths $2h,l,l$. We claim the exponential moment of the sum of $W_*$ there admits the RP §4 bound with the new identity Gaussian moment
$$
               \exp(-H_*)=E_m^I\exp\{[f(u,z)+f(v,z)]/2\}.            \tag{2}
$$
Here $f$ is the **unclipped**, identity-aligned Gaussian log ratio from RP §3. By Cauchy $H_*\ge0$. By Jensen it is at most the reverse Gaussian pair divergence, $O(V k^2 n^{-5})$ by the variance ratios in RP.

To see the claim, first ignore clipping and integrate the linear Gaussian off the three retained rows as in RP. The exponent has a cross term on each $l$-arm with original coefficient $B_l$ and added coefficient $(B_{n-l}-B_{m-l})/2$. If negative for the addition, choose in RP's rotation maximum the actual rotation on that $l$-arm for an upper. The combined coefficient stays positive since $m-l\ge l$. If positive, take separate nets, costing $O(J)$ in log as in RP. The $2h$-arm has unchanged positive coefficient.

For each spatial mode the resulting precision has scalar diagonal blocks. Each negative off-diagonal block is replaced, in the identity comparison, by minus the sum of the rotation coefficients times identity. The scalar comparison is positive definite because it is the average of two positive precisions, each replacing a marginal density by the other Gaussian and leaving its conditional unchanged. Divide by the diagonal square roots. For the resulting $I-M$, each block of $M$ has norm at most the corresponding entry of the nonnegative symmetric scalar matrix $M_0$ at identity. Thus $\|M\|\le\|M_0\|<1$ by the absolute-value Rayleigh bound, and $\operatorname{Tr} M^r\le3\operatorname{Tr} M_0^r$ for all positive integers by expanding over closed paths. The log determinant series gives the desired upper on the integral.

For clipping, bound each factor by $e^{F/2}+e^{-nV/2}$ in RP notation. In the two singly marked terms the integral of $e^{F/2}$ on the chart is bounded by Cauchy between the original measure and RP (5) before clipping. Their total is negligible by the upper on $H_*$. The same chart and crossing costs in RP §4 apply since $|W_*|\le nV$. This proves the claim without normalizing by any twisted partition.

Use entropy duality for the exterior divergence with this statistic. RP (4)–(6) for the negative tilt at $n$ bound the mean from below exactly as before. Consequently
$$
 \limsup_s s^{-3} d_i(h)
    \le [C_i(i)-C_i(l)-H_*]/V+o(k^2 n^{-6}).                        \tag{3}
$$

## 2. The strictly positive correction

Work in one scalar mode at identity. Put
$$
 D=A'_{n-l}-A'_{m-l},\qquad B=B_{n-l}-B_{m-l},\quad
 X=(u-v)/\sqrt2,\quad Y=(u+v)/\sqrt2 .
$$
In the probability obtained by the tilt in (2), $X$ is independent of $(Y,z)$ and centered. The half difference of the two log ratios is $X T$ with $T=-D Y/2+Bz/\sqrt2$. Adding that half difference leaves a single full log ratio, with original exponential moment one. Therefore the contribution to $H_*$ is
$$
             -\tfrac12\log(1-\operatorname{Var} X\operatorname{Var} T),
 \qquad (\operatorname{Var} X)^{-1}=A'_l+A'_{2h}+B_{2h}+D/2.          \tag{4}
$$
Both variances are under the average tilt. This formula is by one Gaussian integral and the product is strictly below one by finiteness.

On any compact annulus $0<\delta\le n\omega\le M<\infty$, the variance of $X$ is $(1+o(1))h$ since $A'_{2h}+B_{2h}=\sinh\omega\,\coth(h\omega)$. Define the endpoint score and its mean square for the **original Gaussian pins** $x,z$ at separation $i$ on period $n$ by
$$
 S=-(A'_c-A'_i)x+(B_c-B_i)z,\qquad
 \Xi=E_n^I S^2=\rho^2(A'_c+A'_i).                                  \tag{5}
$$
Indeed $S$ differentiates the log ratio at $l=i$ in $x$. In the two orthogonal coordinates, each derivative has variance $\rho^2$ times its own precision by the variance ratios $1\pm\rho$. Take half the sum.

Uniformly on the annulus $\operatorname{Var} T=(1+o(1))\Xi/2$. Here are details of the limiting comparison. In coordinates $(Y/\sqrt2,z)$ the untilted precision has diagonals $2A'_l+2(A'_{2h}-B_{2h}),2A'_l$ and off-diagonal $-2B_l$. The tilt adds $D$ to both diagonals and $-B$ to the off-diagonal. Multiplying by $n$ gives the same limit as the pin precision with diagonals $A'_i+A'_c$ and cross entry $-B_i-B_c$. Indeed $n(A'_{2h}-B_{2h})=O(h/n)$ and $n(|D|+|B|)=O(k/n)$. The scaled limit is positive definite uniformly on this annulus. The coefficients $(D,B)$ differ from $(A'_c-A'_i,B_c-B_i)$ by $O(kh/n^3)$ by the second derivatives in length. The latter vector has norm comparable to $k/n^2$ by the derivative of $B_t$. This proves the comparison even when $k=1$.

By (4) the gain is at least $(1+o(1))h\Xi/4$ there. Sum first on the annulus, using nonnegativity elsewhere, then let $\delta\downarrow0,\ M\uparrow\infty$. The scaled factor $n^3\Xi/k^2$ tends to $2x^3\coth(x/2)/\sinh^2(x/2)$ at $n\omega\to x$. Thus by the integral in SL §2,
$$
             H_*/V\ge (8\pi^2-o(1))\,k^2 h n^{-6}.
$$
Combine with SL (4) in (3) to obtain (1). The calculation uses an ordinary Wilson moment bound for the reference and only single-arm expectations under the duplicate. The two tips are generally dependent given the terminal row. Replacing their joint moment by a product of single-tip moments would miss the correction.

Independent review and finite Gaussian controls pending. No rate conclusion at fixed coupling.
