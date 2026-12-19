# HK85. Exact loss of the pinned score under scaled heat

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Independent review open.

Use [LP85](local85.md), $w=a_{2d}-a_d$, $P=P_d$. For independent starting-link heat at time $h$ with generator $\Delta/\beta$, display $U=X(h),Y,Z$. Denote this information by $\mathcal D$. Recall [NW84](window84.md) (2),(4) and [DP84](display84.md) (1). The score $S=m_Y+m$ of the clean conditional starting law has prediction $S_h=E(S\mid\mathcal D)$ and energy per link $\mathcal E_h=E|S_h|^2/N$. Write $J_*(h)=E|E(p\mid\mathcal D)|^2/N$, $p=m_Y-m$.

For every fixed $d\ge2$, as $\beta,s\to\infty$ jointly without a rate condition,
$$
 \boxed{\begin{aligned}
 \mathcal E_h &\longrightarrow 2\int\frac{P}{1+2hP},\\
 K(h)&\longrightarrow 2\int\frac{2hP^2}{1+2hP},\\
 J_*(h)&\longrightarrow 2\int\left(w-\frac{2h w^2}{1+2hP}\right).
 \end{aligned}}                                                 \tag{1}
$$
These convergences are uniform on compact intervals $0\le h\le T$. In particular
$$
 \boxed{\qquad \lim_{h\downarrow0}\limsup_{\beta\to\infty}
          \sup_{s,d}K(h)=0 .\qquad}                                \tag{2}
$$
The supremum in (2) includes bounded spatial sides. For the two-arm difference $r=m_Y-m_W$, if $W$ is displayed too, the prediction loss per link tends to **zero at every fixed scaled time**, at fixed $d$ in the joint limit.

## 1. Two representatives of the same prediction

For $h>0$ drive each displayed link from $X_e$ by independent real three-dimensional Brownian motions $W_e(t)$, written here with a time argument to distinguish them from the row $W$. In a fixed imaginary basis $e_i$ use the Itô equation
$$
 dU_e=\sqrt{2/\beta}\sum_i e_i U_e\,dW_{ei}-(3/\beta)U_e\,dt .
$$
This preserves norm and has generator $\Delta/\beta$ because the three multiplication fields are orthonormal and their own integral curves geodesic. Put $\eta_e=\sqrt2 W_e(h)$ in that imaginary basis and $B_e=-\eta_e/(2h)$. The expansion of LP85 §2 holds with $\sigma^2=2h$ and remainder $O_{a,h}(\beta^{-1})$. Indeed the bounded diffusion coefficient gives $\|U(t)-X\|_a=O_{a,h}(\beta^{-1/2})$ per link on the interval by the stochastic integral moment bound. Replacing $U(t)$ in the integrand by $X$ then costs $O_{a,h}(\beta^{-1})$, as does the drift. Equivalently the moment bound for a real integral follows for even $a$ by differentiating its $a$th moment by Itô and applying Hölder, then interpolating.

In the left multiplication frames we have the exact identity
$$
                     E(B\mid\mathcal D)=S_h .                       \tag{3}
$$
For a smooth test $f(U,Y,Z)$ hold $X,Y,Z$ fixed. The martingale $H_{h-t} f(U(t),Y,Z)$ for the heat semigroup has Brownian coefficient $\sqrt{2/\beta}\,\nabla_i H_{h-t} f$ in the specified field. Its expectation is $\sqrt{2/\beta}\,H_h\nabla_i f(X,Y,Z)$ since the field commutes with heat. Taking the cross moment with $W_{ei}(h)$ gives $E[B_{ei} f]=-E[D_{ei} f]$. Integration by parts in the initial conditional law and the same commutation give $E[S_{ei} f]$ for this last expression. This proves (3). The auxiliary representative has independent centered Gaussian coordinates of variance $1/(2h)$ independent of the clean field.

## 2. Recovering the noisy projections

Write matrices on internal links in the original tree frames. On transverse modes set $A_h=(1+2hP)^{-1}$, on longitudinal and unused links set $A_h=1$. Let $A_h(X)$ denote this operator expressed back in physical frames by the spatial trees from $X$, and $A_h(U)$ its displayed counterpart. In normalized second norm,
$$
 V=A_h(U)S+(I-A_h(U))B
   = A_h(X)S+(I-A_h(X))B+o_{2}(\sqrt N) .                           \tag{4}
$$
Here and below $o_2(\sqrt N)$ denotes ordinary second norm $o(\sqrt N)$. Indeed for each tree path the fourth norm of its rotation change is $O_h(l/\sqrt\beta)$ by summing link changes. The maximum over a box has fourth norm $O_h(l^{7/4}/\sqrt\beta)=o(1)$ since $l\le\beta^{1/7}$. This maximum times twice the operator bound controls the difference of conjugations on the box. The box sum of squares of $S,B$ has second norm $O_h(V_{\rm box})$ by H17.3, conditional Jensen and Gaussian moments. Apply Cauchy–Schwarz then sum over boxes. The same argument holds for any uniformly bounded scalar spectral multiplier extended by zero on the other modes.

By (3), $E(V\mid\mathcal D)=S_h$. In the original tree frames the right side of (4) is within $o_2(\sqrt N)$ of
$$
           A_h(S^g-P\Pi\eta),\qquad S^g=L^g_{+d}+L^g_{-2d}        \tag{5}
$$
on the Gaussian coupling, extended by zero. The noises rotated to these frames remain independent of the entire clean coupling by isotropy. LP85 (6) shows that (5) has distance $o(\sqrt N)$ to displayed vectors, with the comparison after rotating the vectors into the original tree frames. Equivalently take the inverse frame change on (5) before measuring distance to the displayed subspace. Hence $V-S_h=o_2(\sqrt N)$ by orthogonal projection. This uses a **displayed** matrix in (4) before conditioning. Conditioning a matrix formed from the clean trees as though it were observed would not prove the identity.

For $p$, the clean Gaussian copy is $p^g=L^g_{+d}-L^g_{+2d}$. Its coefficient at $q_0$ is $-w$. The same cutoff, local stencil and frame estimate of LP85 §3 therefore give distance $o(\sqrt N)$ to the displayed subspace for
$$
             p^g-w\Pi\eta .
$$
This vector agrees up to $o_2(\sqrt N)$ with $p+2h\,w(U)B$ after rotation back, with $w(U)$ the displayed tree multiplier extended by zero. Taking conditional means and using (3) gives in original tree frames
$$
 p-E(p\mid\mathcal D)
   =w\Pi\eta+2h\,w A_h(S^g-P\Pi\eta)+o_2(\sqrt N)
   =w A_h(\Pi\eta+2h S^g)+o_2(\sqrt N).                           \tag{6}
$$
For $r$ the two $q_0$ coefficients cancel exactly. With the extra pin $W$ the same spatial construction reads its Gaussian copy with no added term. It follows by contraction that the loss tends to zero as stated.

## 3. Energies and order of limits

Per transverse colour the conditional variance given the roots of $S^g$ is $P$. The independent noise variance is $2h$. Thus (5) has variance $P/(1+2hP)$ and (6) has variance $2h w^2/(1+2hP)$. Riemann summation, LP85 (1), orthogonality of prediction and the exact NW84 (4)
$$
 K(h)=\mathcal E_0-\mathcal E_h-\frac4\beta\int_0^h\mathcal E_t\,dt
$$
give (1), including $h=0$ by LP85. The last term vanishes uniformly on compact intervals by the clean energy bound. Each left side is monotone in $h$ by heat data processing or positivity of the integrand, and the limits are continuous. A fixed finite grid then proves uniformity on compacts.

If (2) failed along a sequence with $\beta\to\infty$ and $h\downarrow0$, [CT85 (2)](transport85.md) would allow passage to a fixed $d$ and $s\to\infty$. This contradicts (1). For example at $d=2$ the computation includes the spatial force on the single interior row through the diagonal $2+\lambda$ in the bridge.

Only the starting row has been heated. In particular (1) does not compute the paired-law posterior evaluated on noisy long-law data in FL64 (9). Nor does (2) give uniform vanishing at each intermediate fixed inverse coupling.
