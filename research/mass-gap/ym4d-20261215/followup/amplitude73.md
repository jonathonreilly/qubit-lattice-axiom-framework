# EA73. Exterior conditioning and the spectrum of the square-root density

19 December 2026 UTC. OpenAI Codex, owner-specified identifier GPT-6.3-Astra/max gap-20261215-mini63. Input aca6ed536. Working argument, pending independent review. Use the ordinary infinite Wilson measure and the indicated inputs from the [two-slab draft][two]. Its (751) and (752) already give the first line of (1) and the likelihood convergence in (5), respectively. We include their derivations for comparison with the operator estimate and the sharper seam costs below in the series. No continuum identification is made.

## 1. Finite estimates

Fix $0<\beta<\infty$ and any translation-invariant SU(2) Wilson Gibbs probability $\eta$ in four dimensions. Use the spatial links of a single time plane, assigned by positive base, with $x$ those in $D=[0,L)^3$, $V=L^3$, and $b$ **all the remaining spatial links on that plane**. Write $\mu$ for the exterior law, $dx$ for product probability Haar, $\pi_b(x)$ for the conditional density and $\pi$ for the marginal density. Put
$$
 C:L^2(\mu)\longrightarrow L^2(dx),\qquad C(x,b)=\sqrt{\pi_b(x)},
 \qquad \rho_D=CC^* .
$$
In particular $\operatorname{Tr}\rho_D=1$. Let $P$ be the time transfer on the **periodic** spatial cube divided by its Perron value, $G_n=\log\operatorname{Tr}P^n$. For $L\ge4$ and integers $1\le j\le L$, with a finite constant depending on the fixed coupling,
$$
 \begin{split}
 \mathop{\rm ess\,sup}_{b\sim\mu}\pi_b(x)
     &\le e^{c_\beta V\sqrt{j/L}}P^{2j}(x,x),\\
 2\log\|C\|_1 &\le G_{2j}+c_\beta V\sqrt{j/L}.
 \end{split}                                                     \tag{1}
$$
The norm is the sum of the singular values. Both estimates hold also after reweighting $\mu$ by **any** probability density, keeping the same conditional kernel. The constant is independent of the Gibbs state and of this density. The first bound by itself does not prove the second. For instance the two-by-two all-ones matrix has trace norm two, which increases to $\sqrt5$ on setting one corner to zero.

### The full seam before integration

Use (708) and the single-ended Gibbs rule at (742). For clarity the upper field beyond the plane given $x,b$ has conditional law $R_x^b$. Under $\sqrt{\pi_b(x)}\,dx\,R_x^b$, retain the initial $x$, normal links in $D$ on steps $0,\ldots,K-1$ and interior spatial records in $D$ at $1,\ldots,K-1$. Condition on **all** remaining upper variables $\theta$, including $z=X_{K,D}$. The rule uses half spatial log weights at zero. This is where conditional independence of identical reflected halves matters. With both halves given, the weight depending on $x$ factors into the two identical one-sided functions, one on each half. Dividing each copy by its one-sided function leaves two copies of a positive finite measure whose tensor square is independent of $x$, hence so is the measure. This gives the $x$ rule. The other retained variables given $x,\theta,b$ have the usual Wilson rule. Together these positive conditional densities determine the joint rule by taking their density ratio with the proposed weight in each group.

Use the periodic strip weight $dW_K^D(\cdot\,;z)$ including Haar at all retained links and half spatial weights at its ends, normalized by the Perron value to the power $K$. Its entrance density is $P^K(x,z)$. Before projecting away $\theta$, the preceding finite measure is exactly
$$
                 e^{U}\, dW_K^D(\cdot\,;z)\,S_b(d\theta).       \tag{2}
$$
Here $U$ is the difference of the actual and periodic log weights on the retained data. Discard terms constant on these data. The positive measure $S_b$ is the $\theta$ marginal of the finite measure divided by the conditional normalizer $\int e^U dW_K^D(\cdot\,;z)$. This choice can differ from the marginal comparison measure in (743). All normalizers are finite, positive and measurable, with uniform positive lower bounds at fixed sizes. We may use regular conditional probabilities on the countable products of compact metric spaces.

Only $O(KL^2)$ plaquettes can differ, including the two spatial seams per axis and the end corrections. Write $y=X_{j,D}$. Use variables up through the first $j$ steps including $x,y$ for one list $l$, and from $y$ through the end including $\theta,b$ for the other list $r$. The duplicated $y$ is a common integration argument. There is a **single** expansion for all exteriors
$$
 e^U=\sum_n d_n f_n(l)g_n(r),\qquad
 |f_n|,|g_n|\le1,\qquad \sum_n |d_n|\le e^{c_\beta K L^2}.       \tag{3}
$$
Indeed expand each signed plaquette half trace into products of entries of four SU(2) matrices or adjoints. Each entry has modulus at most one. Assign the entries belonging to either list to that list, assigning any shared entries just once. The total absolute coefficient sum for $U$ is at most $c_\beta K L^2$. Multiply out the exponential series. Absolute uniform convergence follows. The dependence of the initial seam on $b$ is included in this expansion.

### The two operator factors

For this paragraph also denote by $S_b$ the image of the measure in (2) on $z$ when applying $P$ to it. Integration at fixed $x$ in (2) gives $\sqrt{\pi_b(x)}$ and $|U|\le c_\beta K L^2$. Thus $\|P^K S_b\|_2\le e^{c_\beta K L^2}$. The argument of (744) applies to this choice of $S_b$. Namely the one-step kernel and its unit positive Perron vector are between $e^{-c_\beta V}$ and $e^{c_\beta V}$, by the raw Wilson bounds and the eigenvector equation. Pairing the vector with $P^K S_b$ bounds the mass of $S_b$, giving $\|P S_b\|_2\le e^{c_\beta(V+K L^2)}$. Spectral log convexity between steps $1,K$ now gives
$$
         \|P^{K-j}S_b\|_2\le
           \exp[c_\beta(KL^2+jV/(K-1))]                          \tag{4}
$$
for $K>j+1$.

Cut the periodic strip at $y$, retaining the half weights on both sides of the cut and using Haar at $y$ once. In each term of (3), integrate $f_n$ against the first piece with endpoints $x,y$ fixed, and $g_n$ against the second with $y$ fixed, integrating also against $S_b(d\theta)$. The resulting kernels satisfy
$$
 \begin{split}
 C&=\sum_n d_n A_n B_n,\\
 |A_n(x,y)|&\le P^j(x,y),\qquad
 |B_n(y,b)|\le(P^{K-j}S_b)(y).
 \end{split}
$$
The first kernel is independent of $b$. Its Hilbert–Schmidt norm is at most $\exp(G_{2j}/2)$ by symmetry. The second has Hilbert–Schmidt norm bounded by (4) for **any** stated exterior reweighting, by the uniform column estimate. The trace norm of a product is bounded by the product of these two norms, by trace duality and Hilbert–Schmidt Cauchy–Schwarz. The sum converges in trace norm and represents $C$ by (2)–(3) and absolute integration. For the pointwise bound one can instead drop $e^U$ at its upper bound in (2) and use Cauchy–Schwarz at fixed $x$ with $\int P^j(x,y)^2dy=P^{2j}(x,x)$. Taking $K=j+2+\lceil\sqrt{jL}\rceil$ proves (1), with constants enlarged. The conditional densities have continuous versions in $x$ from the finite Gibbs bounds. Almost-everywhere bounds suffice throughout.

## 2. Which quantities have exactly the residual density?

Use (721)–(722), (737) in fine units. Put $a(n)=\lim_{L\to\infty} G_n/V$, $a_\infty=\lim_{n\to\infty}a(n)$, and $s=\lim_{L\to\infty}I(x;b)/V$ in the **original** state. Then $0\le s\le a_\infty$, and ordinary torus limits in (722) attain equality. Use the sizes of those pressure limits, for example multiples of four. For $1/2\le q<1$ put $S_q(\rho)=(1-q)^{-1}\log\operatorname{Tr}\rho^q$, with $S_1$ the von Neumann entropy. Define
$$
           M_D=\log\int\mathop{\rm ess\,sup}_{b\sim\mu}\pi_b(x)\,dx.
$$
For every maximizing state and every $1/2\le q\le1$,
$$
 \boxed{\quad
       \lim_L M_D/V=\lim_L S_q(\rho_D)/V=a_\infty,\qquad
       \frac1V\log\frac{\pi_b(x)}{\pi(x)}
                \ \longrightarrow\ a_\infty\quad\text{in }L^1(\eta).
       \quad}                                                     \tag{5}
$$
In every state the lower and upper limits of the two scalar sequences lie between $s$ and $a_\infty$. The operators $\rho_D$ are consistent under partial trace. Indeed if the larger set adds $z'$ and has exterior $c$, the two square roots in a partial trace share $z'$. Factoring out its conditional density given $c$ and averaging gives exactly the formula with $b=(z',c)$. Thus the entropy statement at $q=1$ concerns restrictions of a single stationary state on the spatial tensor factors.

Here are the lower bounds. Normalizing the essential supremum to a probability density $u$ gives
$$
 I(x;b)+D(\pi\|u)=\mathbb E\log(\pi_b/u)\le M_D .
$$
Also $I(x;b)\le S_1(\rho_D)$. For detail, label the unit vectors $\sqrt{\pi_b}$ by $b$ and measure their position with any finite partition of $x$. Project these vectors onto the first $k$ positive eigenvectors of $\rho_D$, renormalize and reweight the labels by the projected squared norm divided by its mean $t_k$. Omit zero-weight labels. The resulting average matrix is the normalized spectral truncation. Apply the finite measurement inequality of [QC35 §2](coding35.md) to the compressed partition effects and each pure state against that average. Integrating gives the upper bound $S_1(\rho_D^{(k)})$ for the information with any finite grouping of the labels. Since $t_k\to1$ and the original vectors are in the support almost surely, all such grouped probabilities converge by dominated convergence. The entropies converge by summing the spectral series, finite by (1) and $-u\log u\le C\sqrt u$. Increase the finite partitions of both variables to generate their fields. The finite Gibbs bounds at fixed $D$ bound the likelihood ratios above and away from zero, so convergence of conditional expectations gives the full information. Finally convexity of the log power sum gives
$$
           I(x;b)\le S_1(\rho_D)\le S_q(\rho_D)
                            \le S_{1/2}(\rho_D)=2\log\|C\|_1 .   \tag{6}
$$
A separate check on the two extremes of (6) uses a singular expansion $C=\sum_i \sigma_i u_i\overline{v_i}$. With $m=\sum_i\sigma_i$, the densities $\sum_i\sigma_i|u_i|^2/m$ and $\sum_i\sigma_i|v_i|^2/m$ are probabilities on the two references. Cauchy–Schwarz bounds $\pi_b(x)$ by $m^2$ times their product. Divergence to this product dominates mutual information.

Integrate (1), divide by $V$, let $L$ grow at fixed $j$, then let $j$ grow. Equivalently use any $j(L)\to\infty$, $j(L)=o(L)$, since $G_{2j(L)}$ is bounded above by $G_{2k}$ eventually for every fixed $k$. These comparisons prove the scalar claims. For the random claim write $i=\log(\pi_b/\pi)$. Then $\Pr(i>M_D+t)\le e^{-t}$ for $t\ge0$ by Markov applied to $u/\pi$ under the marginal. Hence $\mathbb E|i-M_D|\le M_D-I(x;b)+2$, proving (5).

## 3. A subspace test

In a maximizing state, if $a_\infty>0$, no subspace of dimension $\le e^{(a_\infty-\epsilon)V}$ captures even a fixed fraction of the mean squared amplitude for large $L$, for any fixed $\epsilon>0$. Subspaces of dimension $\le e^{(a_\infty+\epsilon)V}$ can capture a fraction tending to one. To see this, sample a positive eigenvalue $\lambda$ of $\rho_D$ with weight $\lambda$, counting multiplicities. Then $Z=-\log\lambda$ has mean $S_1$ and $\mathbb E e^{Z/2}=e^{S_{1/2}/2}$. The same tail argument gives $\mathbb E|Z-S_{1/2}|\le S_{1/2}-S_1+4$. Thus $Z/V$ tends to $a_\infty$ in mean. For the lower size test discard the atypical mass with $Z<(a_\infty-\epsilon/2)V$, and bound the remaining projected mass by the dimension times $e^{-(a_\infty-\epsilon/2)V}$. For the upper size test keep the eigenvectors with $Z\le(a_\infty+\epsilon)V$.

These are bounds on the actual exterior problem at fixed coupling, conditional on the indicated Wilson inputs. A positive density is still consistent with (1)–(6). Convergence of the log pressure to zero, its exponential rate at large coupling, and the construction and matching required for the physical gap are all left open.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/6fb75b7de63015f03d20abf38f9ea84b0e1c0829/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
