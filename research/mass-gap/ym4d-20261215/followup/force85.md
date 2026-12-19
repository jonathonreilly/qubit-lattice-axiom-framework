# FP85. The paired score at long-law displays

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof pending independent review.

Use [QL85](lower85.md) and [QU85](upper85.md), $B=2d$ fixed, $s\ge\lceil\log^2\beta\rceil$. Write $M_R=G_R(I+2hG_R)^{-1}$ for $R=U,P$. For each fixed $h\ge0$ on the actual four-row experiment of [CI62](circle62.md),
$$
 \boxed{\quad \lim_{\beta\to\infty}\frac{j(h/\beta)}{\beta}
  =\frac12\int\operatorname{tr}\left[(M_P-M_U)\Sigma_U(h)(M_P-M_U)^*\right].
 \quad}                                                            \tag{1}
$$
This is pointwise. The densities in QU85 (2) in fact converge in $L^1(dh)$. Weak convergence alone would allow spikes. Here the upper bound on the divergence also limits what the wrong-period posterior can do on the true displays.

## 1. Score insertion in the exponential comparison

Fix $h>0$. Put $\mathbb P$ as in QU85, and let $\mathbb S$ have displays of law $U_h$ with all hidden variables drawn from the **actual paired posterior** given these displays. Thus $D(\mathbb S\Vert\mathbb P)=L_h$. Write $\mathcal D$ for all displayed links. In §§1–2 only, at each pin link write $b$ for the gradient of the log heat density in its displayed endpoint divided by $\sqrt\beta$, in left multiplication frames. Then $E_{\mathbb S}(b\mid\mathcal D)$ is the scaled paired score evaluated at the long displays. This follows by differentiating the finite marginal. Use displayed tree frames within boxes throughout, rotating score components at their tails. For links across cuts keep the original frames.

Use the good event of QL85 §1 **per box**, and its retained band $\lambda\ge\epsilon^2$, $0<\epsilon<1$. Let $D_+$ project onto that band and the full longitudinal space on internal edges, $D_-$ onto the omitted transverse modes. For the actual roots in the box use the high-band rotated pair precision $G$ of QL85 §2, and $M=G(I+2hG)^{-1}$, zero elsewhere. Denote the weighted high-band density at these same rotations by $p_O$ and write
$$
              \Gamma=\log(p(y)/p_O(y))\ge0
$$
with $p$ the maximum in QL85. Here $y$ is the retained transverse display in the box. The box test $T$ is as there. Take arbitrary bounded vectors $v$ in the range of $D_+$, one per box, measurable in **all** displays. The bounds below do not depend on their suprema. Form the sum of the following terms, adding $c_h |b_{\rm cut}|^2$ on all omitted links once, and call it $Z$:
$$
 T+
 \begin{cases}
  \Gamma+v\cdot(D_+ b+M y)-C_h|v|^2+c_h|D_- b|^2,
                         &\text{good box},\\
  V+c_h|b|^2,            &\text{bad box}.
 \end{cases}
$$
Here $V$ is box volume, with $c_h>0$ small and $C_h$ large. Then
$$
             \limsup s^{-3}\log E_{\mathbb P} e^Z
                      \le C_h\epsilon^3 .                         \tag{2}
$$

**Bad boxes and cuts.** A single heat score has $E\exp(2c_h |b|^2)\le C_h'$ conditionally on the clean link by [HK85 (3)](heat85.md) applied to the heat kernel alone. Indeed in that calculation with fixed initial point the Brownian vector projects to the endpoint log kernel gradient by Haar integration by parts in the endpoint. Take conditional Jensen and the Gaussian integral. These factors multiply for independent noises. Discard the crossing actions. An unused display link thus costs a bounded factor. On a bad box Cauchy–Schwarz using this exponential moment and the bad integral of QL85 still gives an exponentially negligible term after the bounded clipping cost and $V$. One can use the original unnormalized action in both factors since its exponential is at most one.

**Good boxes, keeping the test vector fixed.** The dependence of $v$ on the entire experiment makes it essential to preserve the actual displays in the integration. Use the noisy rows themselves as Haar variables and replace their clean partners by the scaled log increments $\eta=\sqrt\beta\log(\text{noisy}\cdot\text{clean}^{-1})$ rotated into the displayed frames. At fixed display $U$, the map $X\mapsto U X^{-1}$ preserves Haar. Its logarithm chart contributes the sine factor already included in the increment density of QL85. Both trees have identity frame at the root. For each displayed row use its own spatial tree coordinates and frames. For the remaining rows use clean trees. Given the pin variables, use the **clean** tree gauges on all temporal links, so the same temporal roots and deviations as in WT85 are integrated with unchanged Haar measure. These changes are triangular.

In the action the clean transverse pin variables are now the full transverse displayed coordinates minus $\Pi\eta$ up to the uniform errors of QL85 §1. More explicitly the change between the two trees contributes the gradient of vertex potentials, and each scaled remainder is bounded by $C_d l^4\beta^{2\nu-1/2}$ on the good event. The same bound holds for the full extended tree logs compared to the linear expression with that gradient retained. Replace each clean pin tree vector before projection by the unique tree representative of this linear expression (choose the potentials making tree entries zero). These estimates follow by Taylor expansion along the same tree paths, now starting at the display. Thus the quadratic action incurs $o(1)$ error per box. Equivalently integrate the longitudinal temporal variables by translation after this substitution. The change from displayed tree logs to displayed transverse variables has the same constant determinant as for clean pins. For fixed increments the translation of the transverse pins has unit Jacobian. Hence after the sine upper bounds and Euclidean extension of the hidden coordinates the resulting integral divided by $J_I^2$ is precisely the Gaussian pin experiment with its root determinant weights, extra independent longitudinal noise and the unchanged displayed tree frames. In particular it is a bound **at fixed displayed coordinates** before integration over them.

By differentiating the paired-image heat formula of QL85 §1 near zero, $b=-\eta/(2h)+O_h(\beta^{\nu-1})$ per link on this set. The extra radial log derivative is $1/r-\cot r=O(r)$ and the nonzero images and their derivatives are exponentially small. Replacing $b$ in the test thus costs $o(1)$ per box plus at most $|v|^2$ by Young's inequality. In the Gaussian integral given all displays and roots, the high-band part of $-\eta/(2h)$ has mean $-M y$ by Gaussian conditioning. Its conditional covariance is at most $(2h)^{-1}I$. The longitudinal part stays centered independent with that covariance. Therefore the linear exponential term is absorbed by the negative quadratic penalty, pointwise in all displays. The low transverse modes are separate, so only now extend and integrate their displays as well. Their squared noise exponential costs at most $\exp(C_h\,\mathrm{rank}\,D_-)$ by the Gaussian integral, with root weights at most one. The rank is $O(V\epsilon^3)+o(V)$ by the mode count.

The retained marginal weight $p_O$ times $e^\Gamma$ is exactly $p$. On $|y|\le\beta$, which includes the good region, $e^T p\le n+e^{-CV}p$. Both maxima integrate at polynomial cost by the nets of QL85 §2, since the determinant weights are at most one. This proves (2) by summing over good and bad choices and restoring the normalizers. In detail, for each choice integrate the good hidden coordinates first holding **all** displayed coordinates and bad variables fixed. The bound after absorbing $v$ is independent of the bad and crossing data. Only at that point factor the remaining integrals. No continuity of $v$ is needed.

## 2. Exhausting the entropy budget

Apply entropy duality to $Z$ under $\mathbb S$. By QU85 (1) and the long-law test expectation of QL85 §3 the available margin per site is at most
$$
                  a_\epsilon=6\int_{\lambda<\epsilon^2} f_h
                                     +C_h\epsilon^3\to0 .           \tag{3}
$$
Optimize $v$ after conditioning on $\mathcal D$. For example choose $v=(2C_h)^{-1}E_{\mathbb S}[1_{\rm good}(D_+ b+M y)\mid\mathcal D]$ box by box, bounding the negative penalty by the full one. This is bounded at each finite size. Thus the sum of the following nonnegative costs divided by $s^3$ has upper limit at most $C_h' a_\epsilon$:
$$
 \begin{aligned}
 &\sum_{\rm boxes} E_{\mathbb S}\left|
        E_{\mathbb S}[1_{\rm good}(D_+ b+M y)\mid\mathcal D]\right|^2,\\
 &\sum_{\rm boxes} E_{\mathbb S}\left[
        1_{\rm good}(\Gamma+|D_-b|^2)+1_{\rm bad}(V+|b|^2)\right]
                   +E_{\mathbb S}|b_{\rm cut}|^2 .
 \end{aligned}                                                     \tag{4}
$$
In particular the volume-averaged bad probability tends to zero since its definition is independent of $\epsilon$. For **any fixed** retained subband $\lambda\ge\delta^2$, take $\epsilon<\delta$ arbitrarily small in the first estimate to remove the error there and on longitudinal components. Taking $\epsilon=\delta$ in the second bounds the entire omitted score by $O_h(a_\delta)$ in normalized squared norm by conditional Jensen.

It remains to align $M$ on a fixed subband using the displays alone. Use the measured rotations of QU85 §2 to put the four rows into common frames. They are still valid under $\mathbb S$ because the displayed law is exactly $U_h$. For a fixed $\epsilon$ the empirical log density per box volume, uniformly over all paired rotations in these common frames, differs in volume-averaged first norm from its aligned Gaussian expectation by $o(1)$, by QL85 §3 and QU85 §2. In particular the approximation holds for rotations selected by any hidden data. The expected log difference between identity and any other pair of rotations is nonnegative mode by mode. On $1\le\lambda\le2$ it has a strictly positive minimum per mode away from the identity choice. Indeed equality in the singular-value argument of QL85 §3 requires every singular value to be $2b$ since the long cross covariance is strictly positive. The two rotations must then coincide. The positive off-diagonal gain forces the common rotation to be identity. Compactness gives a positive minimum for any fixed positive separation from this optimum, uniformly on that band.

The band has positive asymptotic density. Since $\Gamma$ dominates the log difference evaluated at identity against the actual rotations, (4) followed by $\epsilon\downarrow0$ shows convergence of the actual paired root rotations to identity in the measured frames in volume-averaged probability on good boxes. The separation cost used here is independent of $\epsilon<1$. The bad fraction vanishes too. For fixed $\delta$, uniform continuity on its band and the fourth moment bound on $|y|/\sqrt V$ allow replacing $M y$ there by the **displayed** aligned $M_P y$ in normalized second norm. Consequently the actual paired score in these frames equals $-M_P y$ on this band up to $o(s^{3/2})$ in second norm, with longitudinal and cut score energies $o(s^3)$.

For the actual long score use the identical insertion argument with the long experiment itself as both measures and $T=\Gamma=0$. The good Gaussian conditional mean now uses the twisted four-cycle pin precision, obtained by integrating each of the four arcs. Its determinant weight is at most one by WT85 §1. In (3) the divergence margin is zero apart from $C_h\epsilon^3$. The measured rotations align its actual roots by QU85 §2 and WT85 (2), including the last crossing. This gives $-M_U y$ on every fixed subband and the same vanishing low-band cost as $\delta\downarrow0$.

## 3. Passing to the score

Take the difference at the same displays, use the long-law coupling of QL85 §1 on each fixed band and then let $\delta\downarrow0$. There are six transverse colour modes per site in the bulk. By CI62 symmetry the total squared difference of scaled scores is $12s^3 j(h/\beta)/\beta$. This proves (1) for $h>0$. At zero use LP85 (1). Indeed on a single Gaussian cycle the score difference in row zero is $b$ times the difference of the two adjacent pins up to sign. Its variance is $2(a_{2d}-a_d)$ by the bridge prediction calculation in LP85 §3, and there are four rows. This gives the same expression.

Finally the trace integrand equals $-\partial_h f_h$ by differentiating the covariance formula, or by Gaussian heat dissipation. It is nonnegative and its integral over all $h$ is $f_0$ at each nonzero mode. Thus the limiting density has total mass $6\int f_0$ after restoring the factor 12. The true masses converge to this value by WT85 and CI62. Pointwise convergence and dominated convergence for the minimum of the two densities imply convergence in first norm.

All estimates comparing the twist maximizers keep the period fixed. Their positive separation constants on the band $1\le\lambda\le2$ can vanish as $d$ grows. This calculation does not give the large-period rate required in FR62.
