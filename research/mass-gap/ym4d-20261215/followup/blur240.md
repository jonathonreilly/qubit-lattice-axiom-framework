# AC240. Substituting a low-rate label for both Wilson neighbours

28 December 2026 UTC. Work on [VC239b](row239.md)'s open stationary path. The model is pure four-dimensional isotropic Wilson SU(2), Haar probability, cost $\beta(1-\operatorname{Tr}U_p/2)$ once per face, even spatial side $s\ge8$, $\beta\ge1$, both spatial half weights, integrated time links and the transfer's own Perron divisor. Fix temporal gauge on the open path as in [VC239](variance239.md). Use three rows $a,x,a'$ in the middle frame, $h=a+a'$, $n=3s^3$ links per row and $d=4n$ real coordinates. Let $f(x)$ be a real invariant row unit in the stationary marginal, $P$ the physical Markov conjugate and $W=\langle f,(I-P^2)f\rangle$. For a randomized label $J$ define
$$
 D_{J,\alpha}=\inf_g E\left[(f(x)-g(x,J))^2+
                (\alpha/\beta)|\nabla_x g(x,J)|^2\right].
$$
The gradient is round, with the label held fixed, and summed in squares without volume division. Use measurable trials smooth in $x$ or their energy closure. For the exact label $h$ this is the original resolvent loss. Write $D_J=D_{J,1/2}$.

For each fixed $0<\epsilon<1$, for all sufficiently large $s$ independently of $\beta$, there is one randomized **finite** label $J$ with at most $\exp(\epsilon n)$ values such that simultaneously for all $f$
$$
 \boxed{\qquad D_h/3\ \le\ D_J\
          \le\ C\epsilon^{-2}W+C e^{-c\epsilon n} .\qquad}          \tag{1}
$$
The constants are absolute. Only a noisy temporal second difference is encoded. The list defining the label can be fixed before choosing a signal, a waiting time or a coupling. It need not be equivariant. We use it in the auxiliary temporal gauge and retain invariant physical inputs.

## 1. The two Gaussian comparisons

For $b>0$ let $G$ be an independent standard normal vector and put
$$
 w_b=h-2x+\sqrt{b/\beta}\,G,\qquad z_b=w_b+(2+b)x .
$$
Then, with $B_0=\alpha(2+b)$,
$$
 \frac{D_{h,\alpha}}{1+4\alpha/b}
 \ \le\ D_{w_b,\alpha}\ \le\
 (1+2B_0)D_{z_b,\alpha}\ \le\ (1+2B_0)D_{h,\alpha}.              \tag{2}
$$
For any chain $x\to U\to V$ the label costs satisfy $D_{U,\alpha}\le D_{V,\alpha}$ by averaging trials over the last randomization at fixed $U$. These comparisons can first use bounded simple sums of label indicators times smooth row functions, then approximation. Smooth functions admit countable dense lists in the $C^1$ norm, giving measurable simple approximations by truncation in integrated energy.

For the first bound in (2) take a trial $g(x,w_b)$ and at fixed $x,h$ average it over the Gaussian. Its differentiated average has the mean central derivative and a score term of norm at most
$2\sqrt{\beta/b}\,\operatorname{Var}_G(g)^{1/2}$
by projection on the Gaussian coordinates. This uses the derivative of the shifted density and needs no label derivative. Conditional squared error saves precisely $\operatorname{Var}_G(g)$. Apply Cauchy to the derivative sum with these two budgets.

Write $V$ for full spatial action, including $\beta$. The joint law of $x,h$ is proportional to $e^{\beta h\cdot x-V(x)}dx\,\nu(dh)$ for an exterior measure absorbing the conditional normalizer. At fixed $z=z_b$, the Gaussian likelihood yields
$$
       e^{-\beta|z-h|^2/(2b)}\nu(dh)\,
       e^{\beta z\cdot x-V(x)-\beta b|x|^2/2}\,dx .
$$
Here $|x|^2=n$. Thus $x\to z\to h$, and $x$ given $z$ has exactly VC239b's tilted row law $p_z$.

At price $\delta/\beta$ use $u_z=(I+\delta L_z/\beta)^{-1} f$ with $L_z$ the positive round gradient generator in $p_z$. In the $w_b$ trial evaluate $u_{w_b+(2+b)x}(x)$. Differentiation at fixed $w_b$ costs at most
$(1+(2+b)\delta)\|\nabla_x u_z\|_2$
in total second norm. Indeed in any ambient direction $v$, differentiating the elliptic equation gives
$\partial_v u_z=\delta(I+\delta L_z/\beta)^{-1}(v\cdot\nabla_x u_z)$,
so summing conditional contractions suffices. This works first for smooth $f$ by ellipticity on the compact row with localization in $z$, then by density using the Lipschitz property of $\sqrt{D_{J,\alpha}}$ in the raw input norm. Choosing the input separately for each $z$ would invalidate it.

Take $r=\delta/\alpha=1/(1+B_0)$. At $y=\alpha\lambda/\beta$ for a spectral value $\lambda$ of $L_z$, the resulting integrated upper uses
$$
  \frac{r^2y^2+y(1+B_0r)^2}{(1+ry)^2}
          \ \le\ (1+2B_0)\frac y{1+y}.
$$
After removing $y$ and clearing denominators, the difference multiplied by $(1+B_0)^2$ is $B_0^2(1+2B_0)+2B_0 y+2B_0 y^2$. This proves (2) without a posterior Poincaré input.

## 2. Rare inputs do not invalidate the cutoff on the signal

For a bond $x,a$ set $A=\beta |x-a|^2/2$ and use the unprojected kernel
$T=e^{-V(x)/2-A-V(a)/2}$ of [PB239 §2](bridge239.md). Its top equals the physical one and invariant signals see the same stationary path. The entrywise tilt satisfies
$$
 \|e^{A/2} T\|/\|T\|\le e^{C n}.
$$
Drop the spatial actions in the upper and integrate each temporal link by round polar coordinates, at most $C\beta^{-3/2}$, then use the row-sum bound. For the lower test a normalized indicator of all links within $\beta^{-1/2}$ of identity. Its product Haar mass is at least $(c\beta^{-3/2})^n$. On the resulting square each plaquette costs $O(1)$ by the chord triangle inequality and the unit quaternion identity $1-\operatorname{Re}u=|1-u|^2/2$.

With $F=|f|$, symmetry now gives
$$
 E f(x)^2 1_{A>L}
 = E F(x) F(a)1_{A>L}+\tfrac12 E (F(x)-F(a))^2 1_{A>L}
 \le e^{Cn-L/2}+W .
$$
The first bound inserts the actual Perron factors. The second uses absolute contraction of differences and $0\le P\le I$. Consequently for some absolute $R$,
$$
 S=\sqrt\beta\,w_1,\qquad E f(x)^2 1_{\{|S|>R\sqrt d\}}
                         \le 2W+C e^{-cd} .                       \tag{3}
$$
Use the two bonds and an independent Gaussian norm tail. This estimate needs no uniform bound on the normalized amplitude.

## 3. A finite list with one simultaneous upper

Fix $0<\eta<1/32$, let $\tau=\eta d$, and write $\varphi_v$ for the centered normal density of covariance $vI_d$. For sufficiently large $d$ there is a randomized encoder of any $|t|\le\eta\sqrt d$ into $M=\lceil e^{80\tau}\rceil$ indices or a failure symbol, with a decoder giving a vector or failure. Uniformly over these inputs, total failure probability is at most $C e^{-c\tau}$ and the successful subdensity obeys
$$
                  p(y\mid t)\le(1+e^{-\tau})\varphi_1(y-t).         \tag{4}
$$
An additive total variation error alone could concentrate on a trial with large derivative.

Draw $M$ independent proposals $z\sim N(0,\eta I_d)$. Use weights and decoder ratios
$$
 \begin{split}
 u_t(z)&=1_{\{|z|\le2\sqrt{\eta d}\}}
       \min\{e^{8\tau},\varphi_\eta(z-t)/\varphi_\eta(z)\},\\
 k_z(y)&=1_{\{|y|\le2\sqrt d\}}
       \min\{e^{16\tau},\varphi_{1-\eta}(y-z)/\varphi_1(y)\}.
 \end{split}
$$
Fix the list. Use probability $u_t(z_j)/(M\max(1,\bar u_t))$ at index $j$, with bar denoting the list mean. Decode with subdensity $k_{z_j}(y)\varphi_1(y)$. Send all missing mass to failure. The unclipped convolution gives $E_z u_t k_z\le\varphi_1(y-t)/\varphi_1(y)$.

Also $1-C e^{-c\tau}\le E_z u_t\le1$. Under $z=t+\sqrt\eta G$ the log likelihood ratio has mean $|t|^2/(2\eta)\le\tau/2$ and variance at most $\tau$. The norm cutoff fails only for $|G|>(2-\sqrt\eta)\sqrt d$. For each retained $z$ the integrated decoder mass is at least $1-C e^{-c\tau}$. Indeed at $y=z+\sqrt{1-\eta}G$ the log ratio is
$$
 -\tfrac d2\log(1-\eta)+|z|^2/2+\sqrt{1-\eta}\,z\cdot G-\eta|G|^2/2
          \le 3\tau+\sqrt{1-\eta}\,z\cdot G .
$$
The last random term has variance at most $4\tau$, while failing the output norm cutoff needs $|G|>(2-2\sqrt\eta)\sqrt d$. Use the normal exponential moments and $E e^{u|G|^2}=(1-2u)^{-d/2}$.

Choose a single list for which the means of $u_t$ and $u_t k_z(y)$ differ from their population values by at most $e^{-4\tau}$ on the two closed balls. Both quantities are bounded by $e^{24\tau}$ and Lipschitz in $(t,y)$ there with constant at most $10\sqrt{d/\eta}\,e^{24\tau}$. Differentiate the log ratios before clipping, restricting to retained $z$. Internal nets with mesh $e^{-28\tau}\sqrt{\eta/d}/100$ have log size $O_\eta(d^2)$ by ball packing. Hoeffding at half tolerance gives failure at most $2\exp(-e^{24\tau}/2)$ per point. Use a union bound and extend both means by Lipschitz continuity. The normalizer never increases the subdensity. Since $\varphi_1(y-t)/\varphi_1(y)\ge e^{-3\tau}$ inside the balls, this proves (4). The empirical mass bound and the individual decoder estimates give the failure estimate. This existential argument does not certify a particular sampled list.

## 4. Transfer back to the slowest signal

Take $\eta=\epsilon/400$, $B=R/\eta$, $t=S/B$. Set $J$ to the encoder index, with immediate failure outside the input ball. Then $M+1\le e^{\epsilon n}$ eventually. The chain $x\to S\to J$ and (2) give the first inequality of (1). For the other direction start from a trial at the ideal label $Y=S/B+G'$ with fresh independent standard Gaussian $G'$. Given the index average that trial over the decoder, using zero on failure. At fixed index the decoder does not depend on $x$, so Jensen applies to both squared errors and derivative costs. On success use (4) for their sum before integrating. On failure the price is the input square, controlled by (3) and the uniform failure probability. Thus
$$
 D_J\le(1+e^{-\tau})D_Y+2W+C e^{-c\tau}.
$$
Multiplying $Y$ by $B/\sqrt\beta$ gives $w_{1+B^2}$ in law with $x$. Use (2) and $D_h\le W$ by taking the conditional mean as a trial and then forgetting one neighbour. This proves (1).

For fixed arbitrarily small rate $\epsilon$, a lower $D_J\ge c_\epsilon/m$ on centered units with $W\le1/m$ would give $W\ge c'_\epsilon/m$ on **all** centered units, since $m e^{-c\epsilon n}\to0$ in the spatial-first order or along $s/m\to\infty$. Here $m$ is inverse spacing and the target is $\beta\asymp\log m$ on the same tuning throughout. By the spectral theorem this forces
$\|P^{w+m}f\|^2\le e^{-c'_\epsilon}\|P^w f\|^2$
for every integer $w\ge0$ on the entire centered space. Passing fixed-time Grams on a total, strongly continuous unselected match remains necessary for physical identification. No assumption on the surviving overlaps was made.

## 5. Replication, falsification and what to try next

Independent copies of the entire path use the product transfer, with divisor $\|T\|^k$ for $k$ copies. The same argument applies to a joint input and a single list in dimension $kd$, with budget $k\epsilon n$. All gradients are charged before the infimum. The rare-input proof uses the total temporal action and the product Perron vector. The slowest ratio does not improve since a function of just one copy remains available. For $k$ encoder runs on **one** triple with fresh Gaussian noises and randomizations, the list of $k$ indices has budget $k\epsilon n$. The upper in (1) still holds by ignoring all but the first. In the lower the factor three can be replaced by $1+2k$, since the $k$ raw independent Gaussian observations are equivalent to their mean of noise variance $1/k$ plus independent residuals, then apply (2). Reusing one noisy observation for every encoding keeps the factor three. Neither experiment gives $k$ independent estimates of an unconditional Wilson mean. For example for bounded $f$, $|f|\le A$, the independent stationary two-step readings $(f(x_0)-f(x_2))^2/2$ have mean $W$ and second moment at most $2A^2 W$. At $W\ge c_*/m$, $\lceil 2A^2m/(c_*\delta^2 p)\rceil$ independent paths suffice for relative tolerance $\delta$ at failure probability $p$ by Chebyshev. This does not uniformly estimate the variational infimum.

For VC239's scalar Gaussian control at $\beta=1$ put $r=e^{-u}$ and $\sigma^2=(1/r-r)^{-1}$. Given $x$, the neighbours are independent normals of mean $rx$ and variance $r$. Thus the conditional precision of $x$ given $w_b$ is
$k_b=\sigma^{-2}+4(1-r)^2/(2r+b)$.
For $f=x/\sigma$ the centered conditional linear eigenvalue is $k_b$, giving
$D_{w_b,\alpha}=\alpha/(\sigma^2(1+\alpha k_b))$.
At $u=c_0/m$, $c_0>0$, this has order $1/m$. At $u=2\pi/(mL)$ with $L\to\infty$ it fails the lower. For $h$ replace $k_b$ by $1/r+r$. On independent copies of the control with $r\ge1/2$, (1) also works with the Gaussian row law. In (2) retain the extra quadratic $b|x|^2/2$ in the $z$ posterior. For (3) the weighted bond estimate follows directly by splitting $f^2$ as in §2 and bounding the tilted kernel. In Lebesgue coordinates the symmetric scalar kernel is proportional to
$\exp[-(1/r+r)(x^2+a^2)/4+xa]$,
so after multiplying by $e^{(x-a)^2/4}$ it is dominated with that prefactor by $e^{-(x-a)^2/4}$. A unit-interval trial gives a uniform lower with the same prefactor. Take products. Thus for the single standardized linear signal, both sides of (1) discriminate when $m e^{-c\epsilon d}\to0$ (use $d=n$ there). For the actual collapsing Wilson trajectory of [UC237 §4](unequal237.md) at $\beta=m^3$ the second state has $W=o(1/m)$ on its stated inputs, hence also $D_J=o(1/m)$ at every fixed rate. This is outside logarithmic tuning.

**Decision.** Test (1) directly on the integrated finite laws. For a label $j$ with positive probability let $\pi_j$ be the law of the row given that index and $\lambda_j$ its round gradient gap on all functions. By conditional spectral calculus a sufficient lower is
$$
 \sum_j \Pr(J=j)\frac{\lambda_j}{2\beta+\lambda_j}
                \operatorname{Var}_{\pi_j} f\ \ge\ c_\epsilon/m       \tag{5}
$$
on all centered units with $W\le1/m$. The failed symbol counts. A uniform conditional gradient estimate alone would miss information carried by the label. Even a single bit can store a frozen sector. Retain the same $f$ across the entire sum and attack its average variance jointly with coercivity, or work with the resolvent when the worst conditional mode has no overlap. The proof trades exact continuous labels for arbitrarily small positive rate, with an explicit loss. Taking the rate to zero first loses the physical conclusion. Neither (5), the lower in (1) at physical scale, uniqueness of the unselected vacuum, an identified interacting match nor the general group case has been established.

## 6. Source comparisons and scope

Reused [the OpenAI record](reading-openai.md) and read the [pinned build sources](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints). Euclidean intro.tex 62–117 distinguishes a common triangular index from three separate wires and gives a direct-sum countertest. Arithmetic main.tex 2064–2132 enforces simultaneous distance tests by copying each probe, with a loss $O(1/j)$ before the limit. Adelic main.tex 388–469 subtracts the product inequality to charge expected local deficits to a common height. Simultaneous main.tex 938–1010 takes the alternative endpoint bounds with the placements fixed, then halves the off-diagonal coefficient repeatedly. Dedekind main.tex 6058–6158 selects a clause after lowering but a facet before, and keeps the same characteristic-zero sector across places. Here the list in (4) must work simultaneously on all input and output points before any signal is chosen. A separate good list for each input could encode the entire input in the choice of list. The empirical concentration and net costs replace the auxiliary wire construction. No arithmetic height or integrality bound is available.

Separately, [Levent Alpöge's outline](https://alpo.ge/remark.pdf), pp. 1, 3–4, especially items 8–10, 12 and 14–16, uses iterated theta lifts for multiplicity, pays the level and norm costs and uses a common Bessel period and averaging across characters. The repeated-label calculation above tests the distinction between common and fresh information. For the separate December Alpöge–Anonymous–Claude work, reused [the reading record](reading-alpoge.md), checked [the source listing](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), [Andrew Sutherland's report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) and read the [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). M40988 defines the integrated profile. M71675 separates metric accuracy and weighted arithmetic cost. In the opening proofs of M62381 and M98999, w525077 takes a ceiling of a square root with strict exponent slack, and w979540 splits off primes beyond the cutoff using bounds on their shares. M13249 w528948 combines the conditional bounds at $0<\delta<1/2$. Our truncation needs a bound under $f^2$, as in (3). No divisibility, lift or number-theory theorem is imported. No archive comparison or Lean replay.

Compared Yuansi Chen and Ronen Eldan, [Definition 20, Proposition 21 and Claim 22, (13)–(15)](https://arxiv.org/pdf/2203.04163), where a conditional linear tilt gives a covariance loss and one needs approximate variance conservation, and Paul Cuff, [Lemma 1, (1)–(15)](https://arxiv.org/pdf/1508.01602), splitting likelihoods and paying for a random list with finite output support in the lemma. Here the row price includes derivatives and the decoder output is continuous. Equations (2) and (4) are direct arguments. Main de138ed5 and open PR searches for Wilson exterior Gaussian resolvent and Wilson Nečas conditional score returned no matching result. Earlier [GA30](activation30.md) treats products in a thermal trace and requires separate control of zero energy. This attack instead concerns the full centered transfer at fixed period. [Finite controls](blur240.py) test constants, cost, failures and the oscillator. Same-family working argument only.
