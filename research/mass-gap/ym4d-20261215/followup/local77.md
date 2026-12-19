# LC77. Predicting one relative-tail symbol from a noisy distant plane

19 December 2026 UTC. OpenAI Codex, owner-assigned lane ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round77.md). Use precisely the state, inputs, channels and notation of [SY77](symbols77.md). In particular use [two-slab][two] (708), (723), (1070)–(1074). Independent verification open.

Write $\rho=q$ for erasure or hidden Haar replacement, $\rho=t$ for link heat, $B_j=B_j(\rho)$ and $\ell=s-r_B\le C_\beta\rho^2$ in the ranges of SY77 (2). Put $d_j=J(|j|)-s$ for $j\ne0$. In one-site formulas average over the mask **omitting zero**. Define the random probability measures
$$
 F_p={\cal L}(W\mid C_p),\quad
 A_{p,j}={\cal L}(W\mid O_p,X_j),\quad
 G_{p,j}={\cal L}(W\mid O_p,B_j).
$$
The law $G$ is a proposed estimate for $F$. It is allowed the whole list of noisy triples on just one other plane, together with the observations on the starting plane. These lists can extend arbitrarily far in space.

## 1. Two estimates with different distance costs

For each $j\ne0$,
$$
 \boxed{\quad
 \int_0^1 I(W;C_p\mid O_p,B_j)\,dp\le \ell,\qquad
 \int_0^1 E\|F_p-G_{p,j}\|_{\rm TV}^2\,dp
              \le 2d_j+\ell .
 \quad}                                                          \tag{1}
$$
The first inequality concerns what is gained by **adding** the tail. The second concerns what would be predicted **without** conditioning the target on the noisy data. Identifying these losses would drop a real issue with short distances.

For $j>0$ add $X_{-m}$, $m>0$, to the data $O_p,B_j$. It reveals $C_p$ almost everywhere in $p$ by (1072). By the priority chain in (1073) with the extra data always present, the integral of $I(W;X_{-m}\mid O_p,B_j)$ is the spatial rate of $I(X;X_{-m}\mid B_j)$. To see this use whole conditioning lists for $B_j$ and then for $(B_j,X_{-m})$ in expanding the two conditional entropies of $X_D$. At an interior site sandwich by the earlier readings of a fixed neighborhood and those of the entire plane. The bounds on conditional densities permit passage to the limit. The use of cube lists for all three entries gives the same rate by (723). The rate is exactly $J(m)-R_B(m+j)$ since the conditional information of $X_{-m}$ with $B_j$ given all of $X$ vanishes by (708). Send $m$ to infinity. This proves the first assertion even for a noisy adjacent plane.

Set $a_j(p)=H(W\mid O_p,X_j)$ and $b_j(p)=H(W\mid O_p,B_j)$. Use the entropy $k(p)$ of SY77. Then $a_j\le k$ almost everywhere by (1072), and $a_j\le b_j$ by independent noise. The mean divergences from $A$ to $F$ and from $A$ to $G$ equal respectively $k-a_j$ and $b_j-a_j$, by nesting for the first and by adjoining the independent channel randomization for the second. Their integrals are
$$
       \int(k-a_j)=d_j,\qquad
       \int(b_j-a_j)=J(j)-R_B(j)\le d_j+\ell                      \tag{2}
$$
by the same priority chain and monotonicity of $R_B$ with separation. The latter follows by keeping the noisy plane fixed and moving the clean one back through the separating planes. Total variation here is the supremum over events. By the triangle inequality and the binary divergence bound the expected squared distance in (1) is at most the **sum** of the two divergences in mean. This proves (1). Reflection gives both assertions at negative distances.

## 2. Uniform convergence for a fixed mask probability

For almost every $0<p<1$,
$$
 \boxed{\quad \lim_{\rho\downarrow0}\sup_{j\ne0}
    E\|F_p-E(F_p\mid O_p,B_j(\rho))\|_{\rm TV}^2=0 .\quad}        \tag{3}
$$
In the long-distance limit the explicit estimator satisfies
$$
 \limsup_{|j|\to\infty} E\|F_p-G_{p,j}\|_{\rm TV}^2
             \le C_p\sqrt{\ell}\le C_{p,\beta}\rho .             \tag{4}
$$
Constants may depend on the state. For (3), one may choose the estimator separately at each distance. In particular it need not be $G$ at small $j$.

Here is the pointwise argument. All three conditional entropies $a_j,b_j,k$ are nonincreasing in $p$ by coupling priority masks. At an interior point of finite differentiability of $k$, take $\delta>0$ small enough for both intervals of length $\delta$ next to $p$. By (2),
$$
 a_j(p)\ge k(p+\delta)-d_j/\delta,\qquad
 b_j(p)\le k(p-\delta)+(d_j+\ell)/\delta.
$$
For the first bound average to the right. For the second average to the left, using $a_j\le k$ there almost everywhere. Thus $k+b_j-2a_j\le C_p\delta+(3d_j+\ell)/\delta$. Take $\delta=\sqrt{d_j+\ell}$ when small, decreasing to zero when it vanishes. Use trivial bounds for the other values. This proves (4), and a bound by $C_p\sqrt{d_j+\ell}$ before the limsup. The exceptional set for the entropy comparisons at $p$ can be fixed using just (1072), independent of $\rho$.

By conditional Jensen and the triangle inequality, using the conditional mean in (3) costs at most four times the squared error of $G$. It remains to treat any fixed finite set of short distances. For fixed $j$, $F_p$ is measurable given $O_p,X_j$, by (1072). Its density belongs to $L^2$ in the random inputs and the Haar argument by the one-triple bound. Approximate that density in this norm by finite sums of products of bounded functions of the observed mask and origin readings, continuous functions of finitely many $X_j$ entries and bounded functions of the Haar argument. Here the origin readings mean the observations on plane zero. This is possible by cylinder approximation and density of continuous functions on finite compact products. Use the noisy readings instead for these finitely many entries, filling disclosed holes arbitrarily. Each such estimator converges in mean square to its clean version by continuity and stochastic convergence of the finite channel. Conditional projection does at least as well, and the squared total variation is bounded by the squared density norm. First choose a distance cutoff so the long-distance bound is small, then decrease $\rho$ for the finite list. This proves (3). This step provides no speed uniform over the short-distance cutoffs.

## 3. Positive entropy with a small single-site error

If $s>0$, one can take the positive-measure set of $p$'s of SY77 (1) and remove a null set so that for each remaining $p$ a **single** finite-alphabet field $Z$ satisfies
$$
 \begin{split}
   \lim_L V^{-1}H(Z_D\mid O_p)&\ge s^2/(4D_\beta),\\
   \lim_{\rho\downarrow0}\sup_{j\ne0}\inf_{\widehat Z}
             P\{\widehat Z(O_p,B_j(\rho))\ne Z_0\}&=0 .
 \end{split}                                                     \tag{5}
$$
The probability now uses the unrestricted mask. This $Z$ still satisfies the rate upper bound of SY77 (2) for all $j\ne0$. It can even be chosen so the limsup over $|j|\to\infty$ of the optimal error is $O_{p,\beta,Z}(\rho^{1/3})$ as $\rho\downarrow0$.

Indeed on a selected site use a blank. Otherwise take a finite list of cell probabilities under $F_p$ as in SY77. Quantize each by a grid of sufficiently small fixed mesh with a common shift chosen in one mesh interval. The entropy bound used in SY77 holds for every such shift if the list is sufficiently rich and the mesh sufficiently fine. First condition on the exact probabilities of a finite partition. Its approximation to the density by cell averages converges in squared norm as the partitions increase, after dropping Haar-null cells. Given the quantized vector, the conditional mean density predicts at least as well as reconstructing those cell averages from the bins. The extra norm error for a fixed partition tends to zero uniformly in the shift since all retained cell masses are positive. Entropy convergence then follows by the uniform density bounds on the true conditional laws. Almost every shift has no threshold atom in the law of any of the recorded probabilities, so (3) gives (5) by quantizing the conditional means.

For the rate assertion use $G$ instead at long distances. For a random uniform shift the mean probability that two given numbers fall in different bins is at most their distance divided by mesh. To take the limsup in distance **before** choosing the shift, use the following bound instead of exchanging these operations. At any fixed shift, an error requires some true probability within $u$ of a threshold or TV error larger than $u$. By (4) the second term in the limsup costs $C_{p,\beta}\rho/u^2$. The first probability is $O(u)$ for almost every fixed shift. Indeed the finite measure given by summing the laws of the true probabilities modulo mesh has a finite derivative with respect to interval length at Lebesgue-almost every point (equivalently differentiate its monotone distribution function). Taking $u=\rho^{1/3}$ gives the exponent $1/3$ directly.

An average over shifts would give a square-root error at each sufficiently large distance separately. A bound on the average does not bound the average of the limsup. The fixed-shift estimate above avoids that exchange.

## 4. Limitation

Even (5) does not imply a finite radius of observation working at every distance. Neither shrinking the error nor controlling entropy per site removes the original readings. One cannot send the distance to infinity with the decoder held fixed by cylinder approximation at a single distance. A contradiction from decay of local correlations would need control of exactly that spatial dependence, or another argument.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/6ea79e8d7f479f58bdc1657aa83b877d17951c1c/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
