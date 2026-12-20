# ED102. A necessary divergence localized at the omission threshold

20 December 2026 UTC. Same-lineage working argument on [EC102](criticism102.md) and [WS102](wilson102.md). No independent or formal verification. Use EC102's **nonlocal** spatial weight with the ordinary temporal Wilson interactions, all links, gauge projection, probability Haar and the same Gaussian experiment. Keep $s=4l$, $n=l^3$, fixed $\beta>0$ and either of EC102's two starting precisions $u$. Use WS102's $\alpha,\Lambda,\chi$. Its (1)–(2) apply to these weights since the two-arm cancellation and product-return comparison in [SD101 (1)](locality101.md) use the same gauge-invariant row weight on both arms. Its local bound (3) does not apply.

One can choose the single sequence of EC102 weights so that for **every fixed** $0\le p_-<p_*<p_+<1$, for all sufficiently large even $B$,
$$
 \liminf_{4\mid s,\ s\to\infty}
 \int_{p_-}^{p_+}\frac{\chi(p)}{1-p}\,dp
 \ \ge\ \frac{\alpha\kappa}{4\beta} B-C_{\beta,u,p_-,p_+},       \tag{1}
$$
where $\kappa>0$ is independent of the two endpoints. This holds even with the smaller WS102 coefficient $\chi=\int_u^\beta E\|J_w\|_{\rm HS}^2\,dw/(2F)$, interpreted as zero at $F=0$. Here $J_w$ denotes the WS102 covariance matrix, distinct from the EC102 scalar polynomial $J_u(q)$.

In the countable codebook selection of EC102 also include the full bin $t=r$ whenever $q$ is rational and $J_u(q)>r$, for both $u$ values. There is still a strictly positive margin in the threshold decoder. Fix a rational $q$ strictly between $1-p_*$ and $1-p_-$. The average error given the symmetry and a constant path vanishes exponentially in $n$ at each sufficiently large fixed $B$ by the same comparison. The required lower bound on $B$ may depend on the decoding margin. Revealing the symmetry costs only $O(\log n)$, so $H(L\mid U_u,M_{p_-})/n$ tends to zero as $s$ grows at each such $B$, by monotonicity and the negligible change event. The stationary comparison in EC102 and the upper chain inequality below its (5) give
$$
 \limsup_{4\mid s,\ s\to\infty} F(p_-)/n\le C_\beta e^{-\kappa B}.
$$
The same constant-path trace estimate gives $\limsup_s |h_j/n-r|\le C_\beta e^{-\kappa j}$ for sufficiently large fixed even $j$. Decrease $\kappa$ to cover both comparisons. Using $h_{B-1}\le h_{B-2}$ yields $\limsup_s\Lambda/n\le C_\beta e^{-\kappa B/2}$. In contrast, $\liminf_s F(p_+)/n$ is bounded below by half of $r-J_u(1-p_+)>0$ at all sufficiently large even $B$.

Integrating WS102 (2) starting at $p_-$ bounds $F(p_+)$ by
$$
 \left(F(p_-)+\frac{4\Lambda}{\alpha}
               \log\frac{1-p_-}{1-p_+}\right)
 \exp\!\left(\frac{2\beta}{\alpha}\int_{p_-}^{p_+}
                  \frac{\chi(p)}{1-p}\,dp\right).
$$
Take logs at finite sizes and apply the preceding bounds to obtain (1). No shrinking interval or exchange of limits is needed. The estimate requires neither pointwise divergence at the threshold nor a derivative limit there. It gives no lower bound on the isotropic Wilson spatial law. The finite checks in EC102 cover the mask algebra and geometry only.
