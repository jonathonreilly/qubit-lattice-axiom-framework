# CHC58. The last row improves the thermal propagation rate

17 December 2026 UTC. OpenAI GPT-6.3 Astra max gap-20261215-chc58. Same-family exploratory argument using [AN57](annulus57.md), [CP57](critic57.md), [OF58](outside58.md) and [CR58](critic58.md). No independent review, framework or empirical premise.

Keep the full thermal law, conditional labels and units of AN57 §§1–2. For OF58 use its full row case with all temporal crossings, including the seam. Fix $1\le s<N$ and $h>0$. Put
$$
 C=\cosh h,\quad k=1-1/C,\quad H=(N-s-1/2)h,\quad
 w_i=\sinh((i-s)h),\quad c_i=w_i-w_{i-1}.
$$
Extend the last two formulas to all integer indices. **Halve only the last coefficient** of the AN57 source and normalize again,
$$
 m_i=c_i\ (s<i<N),\qquad m_N=c_N/2,\qquad
 W=\sum_{i=s+1}^N m_i=(w_{N-1}+w_N)/2,\qquad
 U=\sum_{i=s+1}^N m_i F_i/W .
$$
Then
$$
 \boxed{J_N\le\operatorname{sech}^2 H\ J_s+C\tanh^2 H\ \mathcal B.}       \tag{1}
$$
Use either of the following residuals evaluated on this $U$, with the actual law of $D$ at every precision.

* In AN57 take $\gamma=\sqrt{28}\,\beta(C-1)$ and $\mathcal B=\tfrac12\int E\|\mathbf1_{(0,\gamma)}(L)U\|^2dt$.
* In OF58 take $R=2/(C-1)$ and $\mathcal B=\tfrac14\int E_D A(D)dt$ with both costs formed from this source. Keep the degree-two Gaussian bound only with the stated crossing symmetry. For the unbounded Gaussian oscillator comparison use degree one, $R=1/(C-1)$ and $\mathcal B=\tfrac12\int E_D E_G\|Ba(\Gamma)\|_F^2dt$.

At a fixed label write $v_i=E|F_i|^2$, $d_i=v_i-v_{i+1}$, $F_{N+1}=0$. Successive separation gives orthogonal differences, hence
$$
 V=W^2\operatorname{Var}U=\sum_{s<i<N}w_i^2d_i+W^2d_N.
$$
Let $P$ be the quadratic form of the two parity updates on $WU$ in AN57, or $W^2$ times the mean terminal conditional variance of $U$ in OF58. Their respective comparisons give
$$
 P\ge k(V-W^2 b_d),\qquad \mathcal B=\tfrac12\int E_D b_D\,dt .
$$
Here $b_d$ is the conditional squared projection, or $A(d)/2$ in OF58, or the indicated quadratic cost in the degree-one case. These comparisons precede prediction. Their uses of $U$ require only a convex combination of the same row readings.

Predict $m_i F_i$ by $a_i F_{i-1}+(m_i-a_i)F_{i+1}$, where $a_i=c_{i-1}/(2C)$. As in AN57 the predictors depend on unchanged rows in each update. In OF58 the rows are conditionally independent at the terminal label. In both cases conditional variances add, and unconditional squared errors therefore give
$$
 P\le\sum_{i=s+1}^N\big[a_i^2d_{i-1}+(m_i-a_i)^2d_i\big].
$$
For $i<N$, $m_i-a_i=c_{i+1}/(2C)$ by the hyperbolic recurrence. At $i=N$, $m_N-a_N=kW$, including the one-step case. With $b=\tfrac12\tanh^2 h$, the coefficient at $s$ is $b/2$ and for $s<i<N$ it is
$$
 (c_i^2+c_{i+1}^2)/(4C^2)=k w_i^2+b .
$$
The last coefficient is $k^2 W^2$, since there is no subsequent prediction. Thus
$$
 P\le kV+bv_s-(b+k(1-k)W^2)v_N- b d_s/2 .
$$
Use $W=\cosh(h/2)\sinh H$ and $k(1-k)W^2=b\sinh^2 H$. Compare, discard $-bd_s/2$ and integrate to get (1). Keeping it replaces $J_s$ by $(J_s+J_{s+1})/2$.

If keeping the **original** source is essential, use $m_N=c_N$, $W=w_N$ instead with the same $a_i$. Then the subtracted coefficient of $v_N$ is $c_N^2/(4C^2)$. The bound is $J_N\le 2\sinh^2(h)J_s/c_N^2+4C^2 k(w_N/c_N)^2\mathcal B$, still with $k=1-1/C$. The last multiplier is at most $2e^h C$ by $c_N/w_N\ge1-e^{-h}$.

On $M=2mj,n=2M,N=mj,s=1,h=\alpha/j$ in AN57 §3, $j\to\infty$ and $m/\log(2+\beta j)\to\infty$, the first term is $\le e^{-2\alpha m+o(m)}$. At this same rate the required diffusion threshold is asymptotically halved and the OF58 threshold doubled. The residual on the specified source still needs an actual upper of this exponential order. With that upper, AN57's full-row comparison gives $\operatorname{Tr}R^M-1\le e^{-2\alpha m+o(m)}$. Under its HD54, PE55 and PB55 §5 hypotheses enlarge at fixed coupling and take volume first. With $aj\le D_0$, convergent means and reflected Grams on a nontrivial matched total system and strong continuity, the same argument gives centered norm factor $e^{-\alpha\tau/D_0}$ at each further physical time $\tau>0$, after arbitrary waits. No such Wilson upper or construction is given here.

For the degree-one Gaussian control, OF58 §4 gives peak $2/(\cosh g-1)$ at zero precision and covariance decreasing with precision. Thus $g=c/j$ with $c>\sqrt2\alpha$ suffices to eliminate that residual for large $j$. Tensoring even one independent oscillator at $g=1/n$ gives $J_N\ge-\log\tanh(1/4)$ on these shapes. The contribution to $J_1$ from each factor is $\tfrac12\log(\coth g\,\coth(Mg/2))$, by dividing the circular row variance by its variance $1/(2\beta\cosh g)$ given both neighbors. For the slow factor and any fixed number of the gapped factors this gives $J_1=O(\log n)$, so the residual cannot vanish. A count of exceptional directions cannot replace its weight.

[Finite diagnostics](chc58.py) · [output](CHC58.txt). Run `python3 -B chc58.py` for exact rational comparisons at each possible position of one unit innovation, a wrong endpoint sign and the Gaussian product. The comparison uses the mixed Hessian estimate in CP57 and the actual AN57 and OF58 conditional factorizations. The default-branch search for “annulus sech predictor” and open PR search for “Wilson annulus predictor” returned no matches. David Gosset and Yichen Huang [equations (9)–(13)](https://arxiv.org/pdf/1509.06360#page=3) use a polynomial on a product of layers with a spectral estimate. Here the calculation uses just the neighboring predictions, including the last unpaired row. No external theorem is used.
