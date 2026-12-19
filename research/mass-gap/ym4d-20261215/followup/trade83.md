# TR83. Trading heat on the starting links against revelations of the next links

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Independent check open.

## 1. A second experiment on the true law

Use [AR83](area83.md) and [PS83](past83.md) with $0<\beta<\infty$. Choose a fixed subset $S$ of starting links with no spatial plaquette containing two of them. Let $B_0=(C,Z,X_{S^c})$, where $C$ is the actual first step in the backward direction, including its temporal links. Use $X_S(s)$ for the heat display of $X_S$ at scaled duration $s$ (here $s$ is a noise parameter, not the spatial side). Use $H_t$ for the list obtained by revealing each transported forward link $a_i$, $i\in S$, independently with probability $1-e^{-t}$, including the mask. Both experiments use fresh randomness.

Define
$$
 \begin{split}
 K(s,t)&=N^{-1}I(Y;X_S(s),H_t\mid B_0),\\
 F(s,t)&=N^{-1} E\left|D\log
   \frac{dP(X_S(s)\mid Y,H_t,B_0)}{dP(X_S(s)\mid H_t,B_0)}\right|^2 .
 \end{split}
$$
The derivative is in the displayed starting links. This is a relative score **after** changing the observations. At $(0,0)$ it is $p_S$ of AR83, since given $X,Z$ the backward arm is independent of the forward arm and the log likelihood of $Y$ contains $\log f_y-\log G_z$. At $s=0,t>0$ it is the difference of predicted first-step scores with both lists updated by $H_t$.

There exists a positive integrable function $b_\beta(s)$, bounded by $72\beta$, with
$$
             0\le F=-\partial_s K\le b_\beta(s)\,\partial_t K .      \tag{1}
$$
For any $\eta>0$ put $\tau(s)=(1+\eta)\int_0^s b_\beta(v)\,dv$. Then
$$
 \boxed{\quad
 \eta\int_0^\infty F(s,\tau(s))\,ds
       \le K(\infty,\tau(\infty))-K(0,0)
       \le N^{-1} I(Y;a_S\mid X,Z)\le\delta .\quad}                \tag{2}
$$
Thus with a single fixed positive probability of erasure left at the end, the partial forward reading supplies at least the initial information about $Y$ given $B_0$. The surplus pays for the true score along a curve where the starting row is getting **less** precise and the next row more precise. This uses the unshifted information loss alone. Summing over the six colors of [DG83](degree83.md) gives a curve integral at most $6\delta/\eta$ whose initial integrand is $j(0)/(2\beta)$. The colors are separate experiments. Equation (2) and [PA66 (4)](pair66.md) give a summable upper weighted by $d$ on the whole curve over dyadic periods with common spatial side.

## 2. Proof

Given $B_0,a_S$, the clean active row is a product independent of $Y$. At link $i$ the density relative to probability Haar is proportional to
$$
                   \exp(x_i\cdot(h_i+\beta a_i)),\qquad |h_i|\le5\beta .
$$
Indeed the four spatial staples and one reversed temporal face are known. Every dependence on the other forward variables drops out once the indicated transported links are given. This follows first by conditioning on all other links and then by projection. Denote each normalized density by $k_i$, its noisy version by $k_{i,s}$ and the corresponding scaled left gradient of the log by $g_{i,s}$. Two choices of the transported link give scores differing by at most $2\sqrt\beta$ at zero. For positive time the common $h_i$ term need no longer cancel.

To bound the diameter at positive times, denote the parameter of a one-link exponential density by $v$. For $|v|\le6\beta$, commutation of invariant derivatives with heat bounds the scaled score norm by $6\sqrt\beta$, since it is a conditional average. For $s/\beta\ge1$ it is also bounded by $C_\beta e^{-3s/\beta}$. Indeed the density has a positive lower bound at fixed $\beta$ and heat of its mean-zero first derivatives decays uniformly at this rate. On $S^3$ the nonconstant Laplace eigenvalues in absolute value are $k(k+2)$, multiplicity $(k+1)^2$, $k\ge1$. Apply second-norm decay followed by one unit of heat, which maps the second norm to the supremum by Cauchy and the sum of multiplicities times $e^{-2k(k+2)}$ (the diagonal is constant by rotation). Thus use
$$
              b_\beta(s)=\min(72\beta,C'_\beta e^{-6s/\beta})
$$
with $C'_\beta$ sufficiently large that the squared score diameter is at most $2b_\beta(s)$ for all $s$. At zero $2\beta$ suffices separately.

Condition on a fixed mask $M$ and the records. The score difference on link $i$ is the difference of posterior averages of $g_{i,s}$ with and without $Y$. This is zero when $i$ is revealed. Otherwise the squared difference is bounded by the squared diameter times total variation squared, hence by $b_\beta(s)$ times the conditional divergence for $a_i$. Average this bound. Differentiating the independent mask probabilities gives exactly
$$
 N\partial_t K=\sum_i E_M\!\left[
  1_{\{i\notin M\}} I(Y;a_i\mid B_0,X_S(s),a_M)\right] .
$$
In each summand the factor for an unrevealed coordinate is its survival probability $e^{-t}$ before averaging the other mask entries. No independence of the transported links themselves is used. Differentiating the two heat laws at fixed mask gives $-\partial_s K=F$ by conditional relative entropy dissipation as in AR83 (3). At every finite size the bounded positive channel densities justify these identities including right derivatives at zero. This proves (1) with the displayed $72\beta$ ceiling.

Along the stated curve the derivative of $K$ is at least $\eta F$. At its upper end the starting display tends uniformly to Haar. Also $K(\infty,\tau(\infty))\le N^{-1}I(Y;a_S\mid B_0)$ by data processing. Subtract $K(0,0)$ using the product channel property, then remove $C$ once the full $X,Z$ are given. This proves (2).

The other relevant price satisfies $K(0,0)\le\delta_-$ by the chain rule. Neither this bound nor (2) forces the relative score to remain near its initial value during a fixed interval. [The channel test](bins83.md) addresses precisely this inference. This experiment does not replace the short-circle posterior of the noisy-period obligation.
