# Repo search

> **Prompt for this scan, imagined for Sourav Chatterjee.** Match inequalities first. Build a table of the law, observable, scale and loss in each new theorem. Try to break each match on a single block before trusting it at many scales. Subject feeds miss transfers. AI announcements miss hypotheses. Even a list of all abstracts cannot price a change of measure. Teach the argument on a small example, write the first missing inequality for Wilson SU(2), and give a cheap way to tell if it fails.

**CHECKED · 20 December 2026.** Research reading at `b1a4f2553e09`. No audit or change of standing. Paths below start in `.claude/science/physics-loops/ym4d-hard-route-20261030` unless identified as paths in another tree.

I searched Markdown and TeX on `origin/main` (8b11ae2bb95e), `pr/10114` (f76f6c649cff), `pr/10133` (89faef229ff6), `pr/10134` (1e70c7211a2c) and `pr/10141` (c73ad7b177d9). `arxiv.scan.2026.12.20|daily new.mathematics scan|3932084a9b82|openai.dec.methods|BRIEF.2483` returned no lines. The unsuffixed scan was absent. No competing daily entry appeared in `library/open-registry.md`.

**CITED.** `FINISH.md` rows 2510–12 already assign the December OpenAI corpus through `25d68c071b48` and the reopened F attempt. The check leaves W(45), A, B and S(21) open. I excluded that corpus and the ongoing proof task. The [method searches and Sussman–Alpöge source checks](#method-searches-and-source-checks) give the further hits and empty searches.

**CHECKED.** A second pass on those five refs found no lines for `OneFoldSA|SeedSA|Phi_2\(D|link.covariance estimate|neutral excited trace|physical.scale (seed|purity)|signed worldsheets`. Adding Dobrushin near SU(2) or Yang–Mills reached 18 lines. Here are the relevant hits and their limits. The brief contained no separate list of prior hits.

| Source | CITED result and distance |
|---|---|
| Main, `research/mass-gap/ROWS.md` rows 661, 686–91, 693, 697, 708, 711–14 and `research/mass-gap/library/gap-ac-lat.md` L190–192 | The rows point to searches and a **proposed** inference. If all boundary conditions change the central half-cube law by at most $\delta_4$ in total variation, seek exponential covariance decay on periods $\ge 2R$ including locally equivalent twists. |
| Main, `research/mass-gap/library/gap-ds-gauge.md` L19–36, 208–212 | A weighted coupling criterion gives decay. The central test alone misses a collar of volume fraction $15/16$. A hard, inhomogeneous binary example passes with zero error and has two states. Positive Wilson weights escape that counterexample. |
| Main, `.claude/science/physics-loops/su2-gauge-aligned-response-20261108/sources/marginal-regional-chart-prior-art-20261109.md` L27 | The Dorlas–Savoie and Rebeschini–van Handel comparison methods require influence bounds. That note does not supply them for its SU(2) posterior. |
| [November search](repo-search-2026-11-08.md) §§2, 9, pointing to `pr/10114` and `pr/10133`, `CODEX_REVIEW_SEAM.md` L21–46, and `pr/10141`, `research/ym4d/library/in1.md` L175–195 | The seam example has zero conditional covariance and total covariance $70/27$. Also, a bound on $\sup_p\int G_p$ need not control $\int\sup_pG_p$. Keep coarse conditional means. Take averages before a worst-case exterior whenever the consumer permits. |
| `library/cmtey-crux-neon.md` §3.1, [check](../cmtey-crux-neon-check.md) C6, §10 and `library/cmtey-crux-fable.md` Theorem 3.3, [check](../cmtey-crux-fable-check.md) §8 | The exact coupling integral is $h=6(2D)^4\int_0^\beta\Delta_p(D;b)\,db$ with the oriented plaquette average difference between periods. This still needs cancellation. Constant two-sided translations have Jensen cost at least $\beta\bar x_{mn} L_rL_s$ for nonnegative means. That restriction concerns one twist certificate. |

## The comparison to make

**CITED.** [Brief 2483](../../committee-Y/BRIEF-2483.txt) L16–35 and [the one-direction criterion](../cmtew-crux-fable-5-2.md) §§2.1, 4 use the untwisted Wilson integral with Haar probability on links. Fix the common Sussman–Alpöge parameters and one integer $r\ge1$. For infinitely many $k$ take $D=rL^k\ge3$ and the prescribed $\beta_k$. For spatial side $2D$ write $Z_t=Z_{\beta_k}(t\times(2D)^3)$, with transfer $T$ and largest eigenvalue $\lambda_0$.

$$
h=2\log Z_D-\log Z_{2D}=-\log\operatorname{Tr}\big[(T^D/Z_D)^2\big]\le 1/100.
$$

By cubic symmetry the target gives $\Phi_2(2D)\le68h^2\le1/100$. A sufficient bound is $\theta=\operatorname{Tr}[(T/\lambda_0)^D]-1\le1/200$. It counts **every** excitation. Another sufficient pair at $3\le u\le D/16$ is neutral excited trace $\le1/2$ and mean of the eight twist ratios $\ge3/4$. The [yardstick](../../FINISH.md#L73-L75) records signed bare Kotecký–Preiss through $0.816009490$ on even periods at least 26. The weak end is existential. There is no proved connection across the intervening couplings. A fixed-coupling example, a local decay rate or a Markov chain gap alone leaves the physical estimate open.

**Reading key.** **PROVED** means the authors give an argument for the stated result under the stated inputs. It carries no verification here. **CITED** reports a source, including claims in abstracts and code. **CHECKED** means direct inspection or hand algebra here. **ARGUED** marks a transfer, priority judgment or proposed test. No test below closes a route.

## What to read first

**ARGUED.** Start with [§1, inequality (1b)](#the-bounded-version-of-the-first-test). How well can an observer match cubes from two independent histories after receiving the earlier cubes on both sides? An average of at most $1/250000$ nat of pairing information per cube pair suffices. Only the fluctuations both sides detect can transmit the signal. [The three tests](#which-tests-are-worth-trying) also include §2 on one electric layer and §17 on the invariant sector. Each still needs an estimate under its specified Wilson law.

**CHECKED.** 322 papers screened, 19 methods taught, three tests selected. The counted records came from Hexagon and GitHub. The next scheduled arXiv announcement falls later today.

**CHECKED · Release window.** This is the Sunday morning scan in New York. [arXiv's schedule](https://info.arxiv.org/help/availability.html) puts the Thursday–Friday intake at 20:00 EST on Sunday, outside the two-hour window. [The local clock](https://arxiv.org/localtime) showed 07:28 EST. I checked all 21 list headers and new counts in [Friday's table](arxiv-scan-2026-12-18-astra63.md#fridays-evidence), including [math](https://arxiv.org/list/math/new), [lattice](https://arxiv.org/list/hep-lat/new), [mathematical physics](https://arxiv.org/list/math-ph/new), [statistical mechanics](https://arxiv.org/list/cond-mat.stat-mech/new) and [quantum physics](https://arxiv.org/list/quant-ph/new). All still matched Friday. I did not rescreen them. A deposit date is distinct from public availability.

**CHECKED.** [OpenAI](https://github.com/openai/math/compare/25d68c071b4859f800ddbe07a3d51f37830104d2...main) and [Sussman–Alpöge](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/compare/3932084a9b82...main) each returned zero commits ahead or behind the pins. [Alpöge](https://alpo.ge/) still lists Hilbert's tenth problem over number fields as his latest paper. The December 20 [AI watch](https://djalil.chafai.net/aim/) leads back to row 2510. [Saturday](arxiv-scan-2026-12-19-astra63.md) already covers the earlier pairing and redraw arguments. For Hexagon I use the date of the listing, even if the PDF is older.

## 1. Compare the two pieces left outside overlapping blocks

**PROVED · Conditional on a cited input.** [Dave Goel, §§1.2–2.3, especially Lemma 2.1 and Proposition 2.2](https://hexagonmath.org/pdf/2612.04548v1#page=3), posted here on the 20th, PDF dated the 18th. For ferromagnetic nearest-neighbour Ising in three dimensions up to criticality, Goel uses Huang's Corollary 14.7. It bounds the log density of two separated blocks relative to independent marginals in absolute value by $K$. The smaller diameter must be at most a fixed multiple of the separation. The bound survives arbitrary fields, pins and weakened couplings. This last uniformity is the costly input.

Let $U,W$ be distant end quarters. Average a nonnegative $f$ over the middle $R$ first. Conditional entropy is an infimum over predictors $a$ of the mean of
$$
f\log(f/a)-f+a\ge0.
$$
The joint law can therefore be replaced by the product at cost $e^K$. Tensorize there, then return at cost $e^K$. Restoring the middle entropy by the chain rule gives a sum of the two child entropies times $e^{2K}$. The children are $R\cup U$ and $R\cup W$. On a torus Goel reveals one patch at a time. A shell about the patch fits in a lifted box and misses the far region. Condition on this shell, compare any two shell assignments, then average. Each depth costs at most $2e^{2K}$. Logarithmic depth gives polynomial loss for the heat bath. This explains why the paper needs bounded ratios, even at criticality, and why its conclusion alone does not imply a physical gap.

### A test using the actual Wilson measure

**CITED · Starting points.** [Two-cut information](../gap-seed2-astra62.md#L46-L60) already bounds thermal weight by mutual information. [Prefix affinities](../gap-seed3-astra62.md#L26-L46) account for successive single links. [Plan A](../plan-A-astra63.md#L722) and [plan B](../plan-B-astra63.md#L689) use patchwise information with a remote region. The following test exposes both sides and keeps the directions they share on the separating slices. It does not assume Huang's inequality for gauge fields.

**CHECKED · Hand derivation.** Choose $r$ divisible by four for this test. Take spatial slices $X,Y$ at $0,D/2$ of the single periodic $D$-law. In the symmetric positive Wilson kernel convention their density is $K(x,y)^2/Z_D$ with $K=T^{D/2}$. If $l$ is the common marginal density, affinity with the independent law is
$\langle\sqrt l,K\sqrt l\rangle/\sqrt{Z_D}\le\sqrt{\lambda_0^D/Z_D}$.
Jensen gives $I(X;Y)\ge\log(Z_D/\lambda_0^D)$ in nats. Also $Z_{2D}\ge\lambda_0^{2D}$. Hence
$$
h\le 2I(X;Y).
$$

Split each slice into eight cubes of side $D$, assigning every spatial link by its starting vertex. Expose the cubes in fixed orders. For each $i,j$ put $H=(X_{<i},Y_{<j})$. Work conditionally on $H$ under the true law. Take $S$ to be **both** slices at $D/4,3D/4$. The two halves of the circle are independent given $S$, and stay so after pinning their respective prefixes. Write $\nu$ for the law of $S$ given $H$, $p,q$ for the conditional marginals of $X_i,Y_j$ given $H$. Define
$$
a_x(s)=\frac{dp(X_i\in\cdot\mid s,H)}{dp}(x)-1,\qquad
b_y(s)=\frac{dp(Y_j\in\cdot\mid s,H)}{dq}(y)-1 .
$$
Here the numerator means the regular conditional law. On $L^2(\nu)$ put
$A=\int a_x\otimes a_x\,dp(x)$ and $B=\int b_y\otimes b_y\,dq(y)$.
All densities at a fixed cutoff come from positive continuous functions on compact products. The joint density relative to $p\otimes q$ is $1+\langle a_x,b_y\rangle_\nu$. Squaring the excess and integrating gives $\operatorname{Tr}(AB)$. Jensen under the joint law bounds relative entropy by $\log(1+\operatorname{Tr}(AB))$. Apply the chain rule first in $X$, then in $Y$, to get
$$
\boxed{\quad h\le 2\sum_{i,j=1}^{8}E_H\log(1+\operatorname{Tr}(AB)).\quad} \tag{1}
$$

**ARGUED · Try this.** Use one pair of physical cubes to test the required size. An average over the 64 terms of at most $1/12800$ suffices. The next estimate is on two *one-sided* conditional laws, evaluated against the **same** law of $S$. Preserve directions on the separator until the trace is taken. Scalar bounds $\operatorname{Tr}A,\operatorname{Tr}B\le1/120$ for every prefix would suffice since $64/120^2=1/225$. The spare allowance in the sum before doubling is $1/1800$. It can pay for exceptional prefixes if their expected logarithmic cost fits. No such bound is established. A bounded cost per cube with an unspecified constant is insufficient.

**CHECKED · A worked test and a falsifier.** Let $S$ contain two independent fair signs $s,t$. Given them draw conditionally independent signs with means $a s$ and $b t$. Then $A,B$ have traces $a^2,b^2$ yet $\operatorname{Tr}(AB)=0$. Change the second mean to $b s$ and the overlap becomes $a^2 b^2$. On real data, any two conditionally standardized scalar probes $f(X_i),g(Y_j)$ give
$$
\operatorname{Tr}(AB)\ge|\operatorname{Cov}(f,g\mid H)|^2
$$
by Cauchy–Schwarz against the excess density. Start with plaquette sums and loops closed using the pinned links. If their summed expected log lower bound exceeds $1/200$ along the proposed subsequence, (1) cannot certify it. A small probe value is inconclusive. The criterion is sufficient. I have no strict reduction of the open problem.

### The bounded version of the first test

**CITED.** The [one-sided chain inequality, Wu's notes after Jayram, Theorem 1](https://www.stat.yale.edu/~yw562/teaching/SDS677/chainrule-H2.pdf#page=2), also [Lemma F.2](https://openreview.net/pdf?id=sks7x4I8Bh#page=28), controls squared Hellinger distance by four times the sum of conditional distances averaged on the first law. Using it twice costs 16. We can spend less by changing the intermediate divergence. The geometric prefix weights in the [earlier exact chain](../gap-seed3-astra62.md#L26-L46) are unnecessary here.

**CHECKED · Composition.** For two positive laws $P,Q$ write $d(P,Q)=1-\int\sqrt{dP\,dQ}$, $D_f=E_Q f(dP/dQ)$ and
$$
G(t)=(\sqrt t-1)^2,\qquad F_a(t)=(t-1)^2/(a+t).
$$
Thus $D_G=2d$ and $G\le F_1$. If $x$ is a prefix likelihood ratio and $y$ the next conditional ratio, the increment after subtracting its tangent is
$$
F_a(xy)-F_a(x)-x(y-1)F_a'(x)
=\frac{(1+a)^2 x^2(y-1)^2}{(x+a)^2(xy+a)} .
$$
The tangent has conditional mean zero under $Q$. For $a=1$ the right side is at most $4x F_4(y)$ since
$(1+x)^2(1+xy)-x(y+4)=(1-x)^2+x^2(2+x)y$.
For $a=4$ it is at most $(25/16)xG(y)$ since
$(\sqrt y+1)^2\le(xy+4)(1/x+1/4)$.
The extra $x$ converts the average of each conditional divergence to the **true** prefix law.

Start with joint versus product for $(X,Y)$. Reveal $Y$ first, then $X_i$ in order, using the first bound. Given $X_{<i}$, the resulting $F_4$ cost averaged over $Y$ is exactly the joint-versus-product divergence of $(X_i,Y)$ conditional on $X_{<i}$. Now reveal $X_i$ first and then $Y_j$ for that comparison, using the second bound. These first reveals each cost zero. With $P_{ij}$ the conditional law of the cube pair given $H$ as above, this gives
$$
1-e^{-h/4}\le d(P_{XY},P_XP_Y)
\le \frac{25}{4}\sum_{i,j}E_H d(P_{ij},p\otimes q)
\le \frac{25}{4\log2}\sum_{i,j}E_H s_{ij}. \tag{1b}
$$
Here $s_{ij}$ is information in nats about a fair bit. At the **same** fixed $H$ draw two independent samples of $P_{ij}$, then either keep the pairings or exchange the two $Y_j$'s. Show both pairs and hide the bit. See §9 for the cost of keeping more labels. Samples drawn under different prefixes do not realize this experiment.

**CHECKED · Last step.** For a joint law with conditional rows $p_x$, the affinity $B$ between the authentic and exchanged pair laws is $E_{x,x'}\operatorname{Aff}(p_x,p_{x'})^2$. By concavity of the square root, the joint-versus-product affinity is at least $E_{x,x'}\operatorname{Aff}(p_x,p_{x'})\ge B$. For the two pairing densities $u,v$ put $z=|u-v|/(u+v)$. Under their equal mixture the integrands for $s$ and $1-B$ are
$$
j(z)=\tfrac12[(1+z)\log(1+z)+(1-z)\log(1-z)],\quad
k(z)=1-\sqrt{1-z^2}.
$$
The derivative ratio is $w/\sinh w$ at $z=\tanh w$. It decreases, so the ratio of integrals from zero, $j/k$, decreases to $\log2$. This proves (1b). With 64 terms of average at most $1/250000$, the right side is at most $3/1250<1/401\le1-e^{-1/400}$ by $\log2\ge2/3$.

**ARGUED · First experiment on paper.** Estimate the middle cost directly from §1. For $t=\langle a_x,b_y\rangle$ its exact integrand against $p\otimes q$ is $t^2/[2(1+\sqrt{1+t})^2]$, at most $\tfrac12\min(t^2,|t|)$. Pay quadratically near independence and linearly on rare large overlaps. Alternatively, upper-bound the information in a single conditional swap. A decision rule with success probability $1/2+\eta$ gives a **lower** bound $s\ge 2\eta^2$ by binary entropy, since $j(2\eta)\ge 2\eta^2$. Beat the allocated average by this lower test to abandon that allocation. Failure of the sufficient budget is not a counterexample to the seed. The full-slice bounded divergence is already equivalent to purity in the sense of the cited lane work. The extra content here is the conditional price with only actual-prefix averages.

**CHECKED · A budget for exceptional configurations.** Let $G$ be a good set that can depend on the prefix and on both current cubes. Write $\mathrm{Av}$ for the mean over the 64 pairs and their true prefixes. With $R=1+t$ and $Q=p\otimes q$, two sufficient estimates are
$$
\mathrm{Av}\int_G t^2\,dQ\le10^{-5},\qquad
\mathrm{Av}\left[\frac{P_{ij}+Q}{2}(G^c)\right]\le10^{-6}.
$$
Indeed $(\sqrt R-1)^2\le R+1$ on the exceptional set. The mean local $d$ is at most $6\cdot10^{-6}$, so the middle bound in (1b) is at most $3/1250$. No upper bound on the likelihood ratio is needed on $G^c$. Counting only its product probability would miss the configurations that are rare under independence but frequent under the joint law. This is one concrete way to use a typical-field estimate if one becomes available.

## 2. Differentiate the Wilson weight into positive heat tests

**CITED · What changes.** [C164 §3](https://github.com/nihilist-narwhal/yang-mills/blob/2d9152849d423b6e8b1a22110fe5345db424dfd5/codex/research/164-electric.md#L74-L155) and [C167 §§1–3](https://github.com/nihilist-narwhal/yang-mills/blob/2d9152849d423b6e8b1a22110fe5345db424dfd5/codex/research/167-lift.md) are research notes. The lane already has a Hartman–Watson mixture at **fixed** coupling in [B8](../gap-sepinput-max.md#L146) and the [one-layer positive mixture](../gap-solve4-astra62.md#L19-L38) for **variable** electric couplings. The useful additional move is a positive integral for the **logarithmic derivative** of each multiplier. [Outline GL3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2197-L2231), via chunk 02 L88–92, justifies the SU(2) normalization. Remove the common $e^{-b}$.

**CITED · How it works.** A label $j\ge1$ is a dimension. Set $z_j=j^2-1$, $\kappa_j(b)=2I_j(b)/b$ and $g_j=(\log(\kappa_j/\kappa_1))'$. On the half-line take
$A=-\partial_x^2+1+b^2 e^{-2x}$ with Dirichlet boundary. The decaying solution with boundary value one is $y_z(x)=I_{\sqrt{1+z}}(be^{-x})/I_{\sqrt{1+z}}(b)$. It solves $(A+z)y_z=0$ in the interior. The difference $y_z-y_0$ has zero boundary values, so $y_z=y_0-z(A+z)^{-1}y_0$. Integrating the Wronskian gives
$$
b\,g_j=z_j\langle y_{z_j},y_0\rangle
=m_b E\frac{\Lambda z_j}{\Lambda+z_j}
=m_b E\frac{1-e^{-u z_j}}u .
$$
Here $m_b=\|y_0\|^2$, $\Lambda$ has the spectral law of $A$ in the normalized $y_0$, and $u\mid\Lambda$ has density $\Lambda^2u e^{-\Lambda u}$. Integrating this density verifies the last equality. In particular $g_1=0$ and every $g_j$ is nonnegative. Keep the actual distribution. A weak limit of rescaled heat times gives no error at the required precision.

### Keep the two period laws separate

**CHECKED · Application of C167(3).** Put electric coupling $b$ on one time step and keep every other coupling at $\beta=\beta_k$. Let $Z(b)$ be its period-$D$ integral and $\widehat Z(b)$ the doubled integral repeating the marked step. Put $M=3(2D)^3$. For one marked edge let $p_b(j)$ be its spectral label law in $Z(b)$ and $\hat p_b(j)$ the corresponding law at the first mark in $\widehat Z(b)$. All other labels are summed. These are positive laws by the single-layer formula. For the double period the remaining operator is a positive sandwich, since the second marked transfer is positive. At $b=0$ the marked transfer is rank one. Hence $\widehat Z(0)=Z(0)^2$. Differentiation, spatial symmetry and exchange of the two marks give
$$
h=2M\int_0^\beta\sum_{j\ge1}g_j(b)[p_b(j)-\hat p_b(j)]\,db. \tag{2}
$$
The inner sum equals $(m_b/b)E[(\widehat H_b(u)-H_b(u))/u]$ with $H_b(u)=\sum_j p_b(j)e^{-uz_j}$. Both period laws use the same heat time. There is no derivative of the magnetic weight along this path. C164 itself compares two isotropic cubes. The mark in (2) follows C167 and the lane's single-layer convention.

**CHECKED · A uniform error for cutting off only the marked label.** Hold all other marks fixed, including the opposite mark if present. Change only this edge to $c$. Its partition function, dropping the elementary $e^{-c}$ scalar, has two forms
$$
F(c)=\sum_{j\ge1}w_j\kappa_j(c)=\int e^{cx}\,d\eta(x),\quad w_j\ge0,\quad |x|\le1 .
$$
The first uses positive compressed projections. The second leaves the actual plaquette half-trace in the integral. The weights are independent of $c$. Thus $p_b(j)=w_j\kappa_j(b)/F(b)$ for the corresponding short law. For integer $J\ge1$ and $j>J$, all powers in $\kappa_j'$ have degree at least $J-1$ with nonnegative coefficients. For $b>0$,
$$
0\le\sum_{j>J}p_b(j)g_j(b)
\le\frac{\sum_{j>J}w_j\kappa'_j(b)}{F(b)}
\le 2^{1-J}\frac{F'(2b)}{F(b)}
\le 2^{1-J}e^b .
$$
The first upper bound drops $\kappa'_1/\kappa_1\ge0$. The last uses $x\le1$. Positivity of the power series and finiteness at every positive $c$ justify differentiation. The same interval bounds the long-law tail. Subtract the intervals before taking absolute values. Retaining $j\le J$ in (2) gives $h_J$ with
$$
|h-h_J|\le 2M\,2^{1-J}(e^\beta-1)=:\epsilon_J. \tag{3}
$$

**CITED · Prior cutoff.** [C164 §§3, 5](https://github.com/nihilist-narwhal/yang-mills/blob/2d9152849d423b6e8b1a22110fe5345db424dfd5/codex/research/164-electric.md#L203-L222) already uses Poisson domination for labels above $C\beta$ at $\beta\asymp\log s$ and positive adjacent score increments. [Row on retained paths](../gap-solve40-astra62.md#L19-L34) already uses $|\chi_j|\le j$ to control a convolution. The point here is an explicit error for integrating along a changing seam, including the second mark.

**CHECKED · An alternative price, with no integral left.** GL3 gives $w_j=j\int\chi_j\,d\eta$ viewing $\eta$ as a law of the holonomy before taking the half-trace. Hence $0\le w_j\le j^2 w_1$ and $F(b)\ge w_1\kappa_1(b)$. With $r_j=I_j/I_1$, one gets $p_b(j)g_j\le j^2r_j'(b)$ since $r_j'=r_j g_j$. The same estimate holds at the other period even though its weights vary with $b$. For $j>1$, $r_j(0+)=0$. Thus another upper bound on the error in (3) is
$$
2M\sum_{j>J} j^2r_j(\beta)
\le 2M\frac{\beta\cosh t+\beta^2\sinh^2t}{I_1(\beta)}
\exp\{\beta\cosh t-(J+1)t\},\quad t>0.
$$
Differentiate $\sum_{j\in\mathbb Z}I_j(\beta)e^{jt}=e^{\beta\cosh t}$ twice in $t$ and retain the positive tail. The series follows by multiplying the two exponential power series. The bound uses the exact $\beta$, with no limiting argument.

**CHECKED · Keep total probability fixed.** Both error prices still hold if one caps $g_j$ at $g_J$ in place of dropping labels above $J$. The removed terms lie between zero and the same omitted tail. The capped difference of expectations is precisely
$$
\sum_{j=1}^{J-1}(g_{j+1}-g_j)\,[p_b(>j)-\hat p_b(>j)] .
$$
All coefficients are positive by the resolvent formula. At $J=2$ the integrand before $2M$ in the *dropped* version is $g_2(p_b(2)-\hat p_b(2))$. The *capped* version is $g_2(\hat p_b(1)-p_b(1))$. Confusing them could reverse a marginal test.

**ARGUED · Try this.** Choose $J$ so $\epsilon_J\le1/200$. This takes $O(1+\beta+\log D)$ dimensions **at the one edge**, without approximating the rest of the lattice. Seek a capped integral including $2M$ of at most $1/200$. The required signed area per edge is of order $D^{-3}$. A finite list of marginals still requires the full interacting law. This is a precision bound, with no improvement of the physical endpoint.

**CHECKED · What fails fast.** A pointwise sign argument from positivity alone fails. Take two orthogonal pure states of unnormalized weights $1,t$. Purity is $(1+t^2)/(1+t)^2$. The negative logarithm of purity has derivative $2(1-t)/[(1+t)(1+t^2)]$. Even an increasing multiplier can reverse the sign, as in C167. For the actual test a lower bound $h_J-\epsilon_J>1/100$ excludes that box. A sign reversal alone leaves the integral open.

## 3. Test a full update by squaring it on one plaquette

**CITED.** [Bo Chen, §§1–6](https://github.com/bochencs/pc141-ym-c1-4d-su2-uniform-mixing-poincare-055/blob/03f3450005a481f00cd7e16c4c9eda6271d48453/mixing.tex#L45-L83) reports a rate-one-per-link heat-bath gap at least $1/100$ for real $|t_p|\le11/20$, with $t_p$ multiplying the half-trace. The rectangular tori have minimum period three. The manuscript also treats free boxes and pinning. Its [finite certificate](https://github.com/bochencs/pc141-ym-c1-4d-su2-uniform-mixing-poincare-055/blob/03f3450005a481f00cd7e16c4c9eda6271d48453/mixing.tex#L264-L351) uses external arithmetic. **Gap for lane use.** No kernel check of those matrix inequalities is supplied here.

**PROVED · Algebraic step in the manuscript.** Write $D_i=1-E_i$ for removal of the conditional mean at link $i$. Put $L=\sum_i D_i$ and $L_p=\sum_{i\in p}D_i$. A pair sharing no face commutes. All other pairs share at most one face. Thus $L_p^2\ge k L_p$ implies $L^2\ge[1-6(1-k)]L$ for $k\le1$. The claimed $k=167/200$ barely clears $5/6$. The local improvement comes from [§3](https://github.com/bochencs/pc141-ym-c1-4d-su2-uniform-mixing-poincare-055/blob/03f3450005a481f00cd7e16c4c9eda6271d48453/mixing.tex#L141-L184). Split the function into its additive part $A$ and orthogonal remainder $B$. The cross term pairs $B$ with $V=\sum_i E_i h_i$ for $A=\sum_i h_i(x_i)$. Replace $V$ by $V-A\langle A,V\rangle/\|A\|^2$ when $A\ne0$. The removed square can decide the sign of the resulting two by two determinant.

**CHECKED · A fast limit on extension.** Use the paper's local family (2), with zero exterior fields and strength $t$. Let $x=x_1$, $y=(x_2x_3x_4)^{-1}$. Their interaction is $e^{t x\cdot y}$. For any fixed real coordinate take $f=x^{(1)}$, $g=y^{(1)}$. They are centered and linearly independent by positive density. On redrawing any one of links 2–4, the changed product $y$ has tilted Haar law about $x$. The reverse holds for link 1. Hence
$$
L_p f=f-a g,\qquad L_p g=3(g-a f),\qquad a=I_2(t)/I_1(t).
$$
The smaller eigenvalue is $2-\sqrt{1+3a^2}$. Clearing $5/6$ needs $a^2<13/108$. At $t=8/5$ the [existing staple trial and Bessel bound](../redo-2022-4.md#L61-L79) give $a>30/83$ and $900\cdot108>13\cdot6889$. This excludes that extension of the *local certificate*. It leaves larger blocks, projected tests and Wilson mixing untouched. The two functions carry endpoint colour. They need not survive gauge projection.

**ARGUED.** For a bridge with fixed slice data, try the orthogonal subtraction before taking a worst case over the exterior. Test the projected local gap against the same incidence threshold. An auxiliary rate would still need a separate passage to (1) or to physical time.

## 4. Average a chord derivative before taking a supremum

**CITED.** [Zonglin Di, with Codex, §§1, 9](https://github.com/ElegantLin/pc-141-ym-c1/blob/481a8a29c19922e2d8c65b30511c572c42e46883/PC-141-YM-C1.tex#L564-L621) gives a full-link Poincaré proposal. On even tori of periods at least four the paper gives Hilbert–Schmidt constant 18 for $0\le\beta_W\le1/2$. The extension to $17/25$ with constant 5700 needs periods at least 18 and finite counts. The paper also needs control of the marginal after integrating the spins.

**PROVED · The conditional step.** [The split](https://github.com/ElegantLin/pc-141-ym-c1/blob/481a8a29c19922e2d8c65b30511c572c42e46883/PC-141-YM-C1.tex#L107-L154) pairs axes $(0,3)$ and $(1,2)$. Pick one active axis per pair using the parity sum of the other pair. In a plane within a pair the active edges are parallel. In a mixed plane they meet. Fix the inactive links. The active spins have a bipartite interaction graph of degree six. A one-colour update is a product of tilted sphere laws.

Measure the Lipschitz constant in one spin **after** integrating its companions against arbitrary products of such tilts with fields at most $6\lambda$, $\lambda=\beta_W$. Differentiate the next update along a chord. Its local response at field length $s$ is bounded by $1/4-s^2/198$ in the stated range. Each of five untouched inputs has mean length below $7/10$. Their independent variations give $E s^2\ge5(51/100)\lambda^2$, even if the means cancel. The resulting multiplier is
$$
6\lambda\left(\tfrac14-\tfrac{5(51/100)}{198}\lambda^2\right).
$$
At $17/25$ the pointwise multiplier $6\lambda/4$ exceeds one. The paper's averaged multiplier is below $249/250$. If the seminorm vanishes the next update is constant. Thus no nonconstant eigenfunction with positive squared-update eigenvalue is lost.

**ARGUED.** Use this distinction where earlier ordered redraws took the worst possible field at every step. First condition on the proposed separator pins. Count how many of the five random neighbours still fluctuate independently. If they are all pinned and their fields cancel, the advertised gain disappears. This concerns one conditional half of the system.

## 5. Follow one derivative through a ball instead of a sphere

**CITED.** [Jinbo Zhang, §§3–4 and Appendix A](https://github.com/powerofjinbo/su2-wilson-inequalities/blob/d367744c4048d58e2340927e223a508d4dc94a5d/submission/full_space_su2.tex#L452-L525) credits Di and Rajabu. The [table](https://github.com/powerofjinbo/su2-wilson-inequalities/blob/d367744c4048d58e2340927e223a508d4dc94a5d/submission/full_space_su2.tex#L96-L120) gives Hilbert–Schmidt Poincaré constants $8,60,3500$ at signed half-trace caps $1/2,3/5,7/10$ on even periods at least four. The last uses an integer recurrence. §7 also treats log-Sobolev bounds. These full-space conclusions require a second argument for the marginal.

**PROVED · How to iterate the response bound.** For a tilted unit sphere in dimension $d$, write $q_d(r)$ for the mean along the field divided by its length $r$. Then $q_d=1/(d+r^2 q_{d+2})$. A tilted $d$-ball is the projection of the tilted sphere in dimension $d+2$ when the last two field components vanish. The weighted flux estimate places the differentiated output spin in this ball and leaves all others on their spheres. For $g_j(f)=|\nabla_j f|^2$ in the extended variables, $Q_i=4q_4(|h_i|)$ and edge couplings $a_{ij}$, the paper gets
$$
g_j(Tf)\le(6/16)\sum_{i\sim j} a_{ij}^2 Q_i^2\,\Pi_i g_i(f).
$$
Here $T$ is a colour update, and $\Pi_i$ makes exactly that one replacement. Expand along a walk, bound the final derivative, and integrate backwards. Each later $Q_i^2$ is averaged against a preceding product with at most one ball variable. Only the first factor needs its pointwise ceiling. There is no independence assumption between successive updates.

**CHECKED · Scale test.** For six equal strengths $a$, one needs an upper bound $U$ on this conditional mean square with $U<4/(9a^2)$. At $a=1$ a value exceeding $4/9$ in any required preceding product defeats that sufficient test. **ARGUED** For a pinned layer look first at zero input fields and then oppositely aligned fields. Do not count growth of the fixed-spacing mixing range as control of the thermal trace.

## 6. Size a covariant endpoint by its change in one step

**CITED.** [Zhang's perimeter manuscript](https://github.com/powerofjinbo/wilson-perimeter/blob/38a7c57fc115c9e8701e7adc8912a5fde8c98c05/submission/wilson_perimeter.tex#L84-L151) treats compact connected groups with a faithful action representation and a centre-trivial loop representation. In $d\ge3$ it selects an infinite-volume Gibbs state with a rectangle **lower** bound $\exp[-C b^{-1/(d+2)}(R+T)]$ at $b\ge1$. Here $b$ multiplies the raw real trace. For defining SU(2) action this means $b=\beta_W/2$ and includes adjoint probes. The fundamental loop fails centre triviality.

**PROVED · Mechanism in the manuscript.** [Frame estimate](https://github.com/powerofjinbo/wilson-perimeter/blob/38a7c57fc115c9e8701e7adc8912a5fde8c98c05/submission/wilson_perimeter.tex#L218-L238). Average parallel-transported curvature into columns over length $L$ with squared signal scale $s^2=1/(b L^d)$. The two costs for the squared step are $1/(b L^{d+1})$ and $L/b^2$. Dividing by $s^2$ gives $1/L+L^{d+1}/b$. Balance at $L\asymp b^{1/(d+2)}$. A regularized polar factor retains a bounded covariant frame after a lower singular-value test. A nonzero norm and step loss $O(1/L)$ give a lower bound on all later correlations by log convexity. Two diagonal reflections close the loop, following Nissim.

**CITED · A second implementation.** [Chen's Supplement E](https://github.com/bochencs/pc141-ym-c7-so3-perimeter-bound-slice-exponents/blob/2b1bc91438e31e8df2881c4996d8448f3a98eb3e/PROOF.md#L978-L993) treats the defining **SO(3)** action. It reports exponent $1/3$ in dimensions three and four. [The last step](https://github.com/bochencs/pc141-ym-c7-so3-perimeter-bound-slice-exponents/blob/2b1bc91438e31e8df2881c4996d8448f3a98eb3e/PROOF.md#L1144-L1163) clips a trial vector $Z$ to $Z/\max(h,|Z|)$. The projection is $1/h$-Lipschitz. A lower probability of $|Z|\ge h$ prevents the normalization from consuming the gain. The larger scale uses previous strip estimates and $(2b)^{-1/2}R^{3/2}\lesssim1$.

**ARGUED.** Use such a field as a probe for the lower test under (1), closing colour indices within each observation. A straight transporter across the missing time interval is unavailable to either observer separately. Check this support requirement first. Neither perimeter lower bound controls the full neutral excited trace from above.

## 7. Get a sign by exchanging two partners

**PROVED · [Chan Tin Ping, Lemma 1, §§3.1–3.3](https://hexagonmath.org/pdf/2612.04728v1#page=6).** Tilt any probability on the Euclidean unit ball by $\exp(\lambda X\cdot u)$, normalizing separately at every standard Gaussian $X$. Draw $u,v$ independently at fields $X,Y$ with cross-covariance $rI$. Write $F(a,r)=E\log\langle e^{-a u\cdot v}\rangle$ for $a\ge0$. The bound is $F(a,1)\le12a^2/\lambda$ for $\lambda>0$, independent of dimension. This is a signed log estimate. Positive values may cancel negative ones.

Give a pair the extra weight inside the logarithm and denote the new law by a star. For two independent starred pairs put $\Delta=(u-u')\cdot(v-v')$. Interchanging $v,v'$ reverses $\Delta$ and reduces the sum of overlaps by $\Delta$. The larger overlap sum has the smaller weight. Thus $\langle\Delta\rangle_*\le0$, and the sign survives multiplication inside the expectation by $2-u\cdot v-u'\cdot v'$. Gaussian differentiation gives
$$
F_r=\tfrac12\lambda^2 E\langle\Delta\rangle_*\le0,\qquad
F_{aa}=E\operatorname{Var}_*(u\cdot v).
$$
Why spend a derivative in $r$? Move to $0\le r\le1/2$, where there is independent Gaussian noise. The paper shifts the residual field in the direction of the opposite sample. Log convexity of its partition function dominates the different shifted densities by one normalized density. Together with the second sign this gives $F_{aa}\le-4F_r/\lambda^2+16\sqrt e/(3\lambda)$ for $a\le\lambda/2$. Average in $r$ to pay the derivative by endpoint values bounded by $a$. At $a=0$ the first derivative is nonpositive by conditioning on the shared noise. Integrate twice. For larger $a$ use $F\le a$.

**CHECKED · Failure under Wilson pins.** A Gaussian introduction on a bond is exact,
$e^{b x\cdot y}=e^{-b}E_G e^{\sqrt b G\cdot(x+y)}$ for unit vectors. But the field in the resulting probability is reweighted by the two normalizers. Also the priors at the ends differ. Use the [existing side-four geometry](../gap-seed1b-astra62.md#L49-L59) with spatial links equal to the identity, adjacent temporal links free, their five remaining neighbours each set to $e=I$ on one side and $-e$ on the other. The conditional exponent divided by $b$ is
$$
5x\cdot e-5y\cdot e+x\cdot y
\le9-\tfrac32(\|x-e\|^2+\|y+e\|^2).
$$
Indeed $1+x\cdot y=\|x+y\|^2/2\le\|x-e\|^2+\|y+e\|^2$. The maximum is achieved at $(e,-e)$ only. Compactness and full Haar support imply concentration there as $b$ grows. At fixed $a>0$ the log moment of the bond under these pins tends to $a$, whereas $12a^2/\sqrt b$ vanishes. The proposed uniform version fails even on this pair. This also rules out the analogous average of conditional logs under the reweighted fields. The conditional exponential moments converge in mean to $e^a$ because the integrand is bounded above by $e^a$ and its mean tends there. Log is Lipschitz on $[e^{-a},e^a]$.

**ARGUED.** Keep the exchange sign for computations at *fixed* fields. An averaged transfer to (1) would have to pay for the two different exterior laws and the changed field law. A failure on an exceptional pinned pair need not survive that average.

## 8. Make many symmetries share one gradient budget

**PROVED · [Yan Ru Pei, Lemma 4](https://hexagonmath.org/pdf/2612.04747v1#page=3).** To select among finitely many labels $v$ in the unit ball, attach to each a closed nonempty set $S_v$ of Gaussian environments $z$. Maximize
$$
F_g(z)=\max_v\{g\cdot v-\lambda\,\mathrm{dist}(z,S_v)\}
$$
using independent standard Gaussian $g$. Suppose disjoint block negations in $z$ permute these sets by diagonal sign changes on labels. Each label coordinate changes sign for at least $k$ blocks. Let $H$ be the maximizing label averaged over $g$. Integration by parts gives $H_i=E_g[g_iF_g]$. Bessel's inequality for the functions $g_i$ and the distance penalty give $\sum_i\|\nabla H_i\|^2\le\lambda^2$ after smoothing. Rotate each negated Gaussian block to its opposite through an independent copy. Its speed projected on the gradient has second moment the block gradient energy. Cauchy–Schwarz over angle $\pi$ bounds four times the mean square of an odd component by $\pi^2$ times that energy. Sum over blocks to get
$E\|H\|^2\le\pi^2\lambda^2/(4k)$.
The useful choice is to smooth the maximum *before* deciding which coordinate to test.

**CHECKED · Why disjoint cuts are insufficient.** In the periodic Wilson law, multiplying by $-I$ all links crossing a fixed coordinate cut leaves every plaquette invariant. A loop winding once changes sign. Two parallel cuts together are a gauge transformation on the slab. Thus these actions coincide on gauge-invariant observations, even with disjoint supports. For a winding trace $H$, $\sum_B E|H-H\circ R_B|^2=4kE|H|^2$ over $k$ such cuts. A neutral contractible loop has zero difference for every cut.

**ARGUED.** For a twisted-sector trial, first find a random environment with an independent block representation and an equivariant distance of bounded Lipschitz cost. Test the cost after taking the gauge quotient. Counting copies of a single symmetry earns no factor of $k$ on its own.

## 9. Merge colours in the order chosen by the function

**PROVED · [Siyuan Li, Theorem 1 and Lemma 2](https://hexagonmath.org/pdf/2612.04627v1#page=1).** On words with fixed positive colour counts and uniform law $\mu$, let $\psi(s,t)$ be the Jensen gap of $x\log x$ for equal weights. Sum $\mu\psi(f,f^{ij})$ over position swaps $i<j$ for nonnegative $f$. The sharp lower multiple of $\operatorname{Ent}_\mu f$ is
$$
(\log 2)\min_{\mathcal P}\frac{d(\mathcal P)}{L(\mathcal P)},\qquad
d=\sum_{A<B}R_AR_B,\quad L=\log\frac{n!}{\prod_A R_A!}.
$$
Here $\mathcal P$ groups colours into at least two classes of sizes $R_A$ counting occurrences. For counts $(4,4,1)$ the singleton ratio is $24/\log630$. Merging the two fours gives $8/\log9$, strictly smaller. A rare colour can decide the constant.

Keep the swap costs of the **original** function, grouped by the two colours exchanged. Merge the two classes with smallest cost per unlike pair, $x=W(A,B)/(R_AR_B)$. Later costs per pair are weighted averages, so the selected $x$ never falls. On the binary refinement over a merger, conditional expectation commutes with swapping. Joint convexity of $\psi$ and the binary inequality bound entropy lost by $x\,\Delta L/\log2$. Sum by parts with $L\le d\max L/d$ and use $x\Delta d=W$. The equality test holds a coarse word fixed and admits all its refinements. Li credits the binary and permutation constants to Bristiel and Caputo.

### Distinguish a common weak signal from rare perfect matches

**CHECKED · Hand transfer.** Use any of the *conditional* pair laws $P$ in (1) at a fixed prefix. Let $R=dP/d(P_X P_Y)$ and $C=E_P R-1=\operatorname{Tr}(AB)$. Let $s$ be the Jensen–Shannon divergence in nats of two independent pairs versus the same observations with the $Y$ partners exchanged. [Saturday §12](arxiv-scan-2026-12-19-astra63.md#L299-L315) already uses the two possible pairings for complete windows. The additional question is how many matches are detectable after a larger shuffle.

Take $n$ independent pairs and secretly apply a uniform permutation to the $Y$ list. Call the displayed lists $O$. Write $J_n=I(\text{permutation};O)$, so $J_1=0$ and $J_2=s$. Revealing just which $Y$ indices belong to the first $a$ of the $n$ positions has information
$J_n-J_a-J_{n-a}$, because the two internal matchings then separate. For the posterior density on permutations relative to uniform, averaging its entropy over $O$ gives $J_n$. For each position swap the averaged Jensen gap is $s$. Indeed the display density cancels by homogeneity, leaving the Jensen gap of two likelihoods which differ in just two pairs. The binary merger above gives
$$
J_n-J_a-J_{n-a}\le\frac{\log\binom na}{\log2}\,s .
$$
There are $a(n-a)$ cross pairs and each has the same expected cost. Iteration gives $J_n\le s\log(n!)/\log2$.

**CHECKED · Cost of forgetting the matching.** The secret permutation is independent of either list separately. By the chain rule,
$n I_P(X;Y)=J_n+I(X^n;Y^n_{\rm shuffled})$.
Expose $X_i$ in order. In its information with the displayed $Y$ list, also reveal the assignments of the past $X$'s, which can only increase this information. Among the $m=n-i+1$ unused $Y$ entries its partner is now uniform before observing $X_i$. The likelihood ratio for $X_i$ is the average of $m$ ratios $R$. One entry is its true partner. Conditional on this pair the other $m-1$ ratios each have mean one. Jensen, first over those entries, then over the true pair, bounds this increment by
$E_P\log(1+(R-1)/m)\le\log(1+C/m)$.
For $m=1$ keep the exact $I_P$ and move it to the left. For any $n\ge2$ this gives
$$
I_P(X;Y)\le
\frac{s\log(n!)/\log2+\sum_{m=2}^{n}\log(1+C/m)}{n-1}. \tag{4}
$$
One may minimize this and the direct $\log(1+C)$ separately at every prefix. A known ceiling on $C$ now costs less if a good swap estimate is available. For example $C\le1$ at $n=2^{20}$ costs less than $15/(2^{20}-1)$ in the second term by the harmonic sum, and the multiplier of $s$ is at most $20\,2^{20}/(2^{20}-1)$. Thus $s\le1/400000$ there would clear $1/12800$. This is a sufficient pair of targets, with no claim either holds.

**CHECKED · Falsifier for a cheaper version.** Let $X$ be uniform on $M$ symbols. Reveal it as $Y$ with probability $\alpha$, otherwise display an erasure. Then $C=\alpha(M-1)$, $I=\alpha\log M$, while $s=(1-1/M)(2\alpha-\alpha^2)\log2$. Indeed one unerased answer identifies the pairing whenever the two symbols differ. A small swap signal alone cannot control information uniformly in the alphabet. This example concerns a conditional information bound. For the two *complete* opposite slices, the exact crossed affinity already gives $e^{-h}$.

**ARGUED.** Use (4) when an application needs mutual information itself and the direct estimate of $C$ is too costly. For the mass-gap test alone (1b) bypasses this price. Check first whether $C$ can at least be bounded on a logarithmic scale cheaply enough for the measured or bounded $s$. Applying a large shuffle directly to the full-slice affinity would add an avoidable loss.

**CHECKED.** In the erasure example the joint-versus-product defect is exactly $\alpha(1-1/\sqrt M)$. On erasure the conditional density of the symbol is unchanged, and when revealed its affinity with the uniform law is $1/\sqrt M$. This explains why the bounded comparison can still work when the information bound in (4) becomes expensive.

## 10. Price adjacent swaps before localizing an entropy bound

**PROVED · [Siyuan Li, Theorems 1 and 3, Lemma 6](https://hexagonmath.org/pdf/2612.04649v1#page=6).** For a density on uniform permutations write $A_i$ for the conditional relative entropy of the next label given the prefix, $B_i$ for the expected Jensen gap on swapping positions $i,i+1$. For an ordered pair from $m$ remaining labels relative to sampling without replacement, write $\delta$ for the entropy in its order given its unordered set. The key comparison is $D_A-D_{B\mid A}\le(m-1)\delta$. Li gets it by the entropy variational formula. The scalar input is
$$
\left((x^{2/m}+y^{2/m})/2\right)^m\le xy+(x-y)^2/(2m).
$$
Divide by $xy$ and set $u=\tfrac12\log(x/y)$. The left becomes $E\cosh(2uT)$ for $T$ the average of $m$ fair independent signs. Each positive even moment is at most $1/m$. This yields the inequality term by term. Averaging over distinct pairs and using Hölder gives the variational test for the two marginals. Revealing the suffix only increases information about order. Thus $A_i-A_{i+1}\le(n-i)B_i$ and $A_n=0$. Multiply by $i$ and sum. The sharp weights are $i(n-i)$ with constant one.

**CHECKED · Cost on a box.** On the four-vertex square a point mass on one permutation has entropy $\log24$ and four active edges each costing $\log2$. Its ratio $\log16/\log24$ is below the one-label constant one. On a path the maximum weight is $\lfloor n^2/4\rfloor$. **ARGUED** If localizing the matching test, first try the point mass and a single slowly varying label. Equating permutation and one-particle costs already fails on a square. Also, a swap of two spatial patches in one history changes boundary plaquettes. It lacks the independent-history likelihood calculation of §9.

## 11. Count two arms inside a box even when they join outside

**PROVED · [Yan Ru Pei, Theorem 1.6, Lemma 3.1 and §4](https://hexagonmath.org/pdf/2612.04749v1#page=10).** Under infinite-volume free FK–Ising in $d\ge2$, $\beta>0$, the probability that adjacent vertices belong to distinct clusters reaching the boundary *in the restriction to the radius-$m$ box* is at most $C(d,p)\sqrt{(\log m)/m}$ for $m\ge2$, $p=1-e^{-2\beta}$. This is one tool in the critical three-dimensional result. It applies at other temperatures too.

Freeze part of a finite graph, leaving independent $p$-coins on edges $E_0$. Count closed coin edges $H$ between different boundary clusters. In each boundary cluster $C$ let $k$ count incident coins and $o$ the open ones. Then
$$
p E|H|=E\sum_C(pk(C)-o(C)).
$$
For an edge, first ask whether either endpoint reaches the boundary without that edge. This question is independent of its coin. An open edge then counts once, a closed one twice precisely when in $H$. Explore each cluster by fresh coins, union bound the possible stopping lengths, and bound the deviations by $O(\sqrt{k\log m})$ outside a small tail. The total $k$ is at most twice the volume in edge units. The number of clusters is at most the boundary size. Cauchy–Schwarz gives the half-power saving. In a larger box colour free clusters by fair signs. Given colours, equal-colour edges are the coin edges. Given the bonds, the two inner clusters have equal colours with probability at least $1/2$, **including** when joined outside. Translation and restriction convert the count to a single-edge bound.

**CHECKED · Obstruction.** Choose lifts of projected $\mathrm{SO}(3)$ links. The remaining signs $s_e$ have plaquette interactions $t_p\prod_{e\in p}s_e$ in the exponent, with $t_p$ given by the lifted half-trace times the coupling. Already on one isolated square at $t>0$ all pair correlations vanish while the fourfold product has mean $\tanh t$. If all signs came from independent fair colouring of ordinary connected components, each pair would have zero connection probability, forcing four independent signs. Pinning two opposite signs also leaves an antiferromagnetic pair. **ARGUED** A use for neutral leakage would need a different random environment, retaining the parity constraint, together with fresh variables and a lower chance of detecting the relevant connection. Check these on one square first.

## 12. Resolve a known line by reflecting a function across a slit

**PROVED · [Lin Tao, Theorem 1, §§2–5](https://hexagonmath.org/pdf/2612.04572v1#page=2).** PDF dated the 16th. Unlike [Saturday §15](arxiv-scan-2026-12-19-astra63.md#L438-L450), the question here is the absolute error of the **unknown mass at a known isolated site** $a=b+g<1$. The remaining positive measure lies on $[0,b]$, with $0<b<1$ fixed and total including the atom at most one. Each raw moment from zero through $N$ has absolute error at most $\delta$. Put $L=\log(1/\delta)$. If $N\ge\kappa L$ with fixed $\kappa>1/\log(1/b)$ and $gL^2\to u<\infty$, minimax risk tends to
$$
\frac1{1+\cosh(c_b\sqrt u)} .
$$
Here $c_b$ is the coefficient of $\sqrt{a-b}$ in the probability of reaching the unit circle before the slit.

The best polynomial error on the support plus $\delta$ times the coefficient one-norm gives an upper bound $Q$. Duality gives a signed witness of variation at most one with moments bounded by $\delta$. Its two Jordan parts have mass at most $(1+\delta)/2$ because the zeroth moment is included. Rescale both by $2/(1+\delta)$. They admit common data and force risk at least $Q/(1+\delta)$. Thus the approximation problem also prices nonlinear estimators.

For the upper bound map the slit disk to $\rho<|w|<1$. Use $(w^n+\rho^{2n}w^{-n})/2$. The two values on the slit agree, giving a holomorphic function on the disk, of size at most $\rho^n$ on the slit and one on the outer boundary. On the gap the value is $\rho^n\cosh(n\log(w/\rho))$. Take $n\log(1/\rho)=L-O(\log L)$ with logarithmic slack. Taylor truncation strictly inside the degree budget costs little by the square sum of coefficients. The lower bound applies the Green function of $[-1,1]$ to a scaled polynomial. Straightening the slit by a square root explains the $L^{-2}$ transition.

**CHECKED · Spectral use and its price.** With normalized eigenvalues $t_i=\lambda_i/\lambda_0$, the probability assigning weights $\lambda_i^D/Z_D$ at $a t_i$ has moments $a^j Z_{D+j}/(\lambda_0^j Z_D)$. For a simple top eigenvalue its atom at $a$ has mass $w=\lambda_0^D/Z_D$. A certified $w\ge e^{-1/200}$ suffices since $h\le-2\log w$. But applying this support theorem requires $a t_1\le b$ for the first excitation, and one must price the normalization errors too. **ARGUED** Use the curve to reject under-resolved moment proposals when spectral exclusion is already available. With no exclusion at all, unit atoms at $1$ and $1-\epsilon$ differ in each of their first $N$ moments by at most $N\epsilon$ and in their mass at one by unity. This example concerns general positive measures. It does not assert that both spectra occur in Wilson theory.

## 13. Specify the theorem separately from the certificate

**CITED · [Josef Urban, §§3–5, especially Fig. 3](https://hexagonmath.org/pdf/2612.04538v1#page=5), [implementation](https://github.com/JUrban/verified-holtrace).** The HOL Light machine theorem assumes a specified initial memory layout. Every input then returns. Success implies a derivation with no hypotheses for the caller's goal, axioms and pinned declarations. Failure can reject a valid proof. The reference function checks typed terms and primitive inferences. A simulation invariant relates tables, registers and memory to that function one record at a time. For application congruence, for example, check *both* inclusions in the equality between the claimed assumptions and the union of those on the premises. One inclusion alone could admit the loss of a necessary hypothesis. A theorem name alone cannot fix the meaning of exponentiation.

**CITED · Trust boundary.** The paper identifies the HOL Light kernel and OCaml runtime, the machine model, launcher, operating system and hardware. Its claim about derivability is distinct from the optional model-theoretic corollary. No local replay.

**ARGUED · Wilson use.** Apply the separation of task and evidence to the [550 field intervals in Chen §6](https://github.com/bochencs/pc141-ym-c1-4d-su2-uniform-mixing-poincare-055/blob/03f3450005a481f00cd7e16c4c9eda6271d48453/mixing.tex#L264-L289). Pin the exact real inequality, every domain endpoint, the series remainder and the implication to the local determinant in Lean. Make an untrusted generator supply rational witnesses. Require the kernel to check the coverage, each comparison and the link to the real statement. Try dropping one interval or changing a strict endpoint. Acceptance of either without a proof covering the change defeats the design. For lane use the intended base is the Lean kernel, the precise encoded theorem, its imported definitions and audited axioms, plus the system executing the kernel. [Owner computation rule](../../GOAL.md#computation-only-as-a-formal-proof). No computation is offered here as a proof step.

## 14. Retain the symmetric power when averaging two matchings

**PROVED · [Tom He, §2.1, (6)–(7)](https://hexagonmath.org/pdf/2612.04775v1#page=3).** Delete the last row of an $n$ by $n$ independent standard complex Gaussian matrix $G$, leaving $X$. Conditionally on $X$, $|\operatorname{per}G|^2/n!$ equals $V$ times an independent mean-one exponential in law, where $V$ is the sum of squared absolute permanents of the $n$ maximal minors of $X$, divided by $n!$. Expanding in the missing row proves it. For the mean of $V$ conditional on the eigenvalues $\lambda$ of $XX^*/n$, take $m=n-1$. On normalized occupation vectors with distinct labels, entries of $\operatorname{Sym}^m X$ are permanents. Haar averaging the two singular bases replaces each vector projector by identity divided by dimension. The surviving trace is the complete homogeneous polynomial $h_m(\lambda)$, including repetitions. Thus $E(V\mid\lambda)=h_m(\lambda)/E h_m(\lambda)$. The fluctuation claim also requires control of conditional variance. This calculation alone gives a conditional mean.

**CITED · A closer precedent.** [Paslev and Huleihel, Lemma 1, (67)–(73)](https://arxiv.org/pdf/2311.05874#page=17) already integrate two random database matchings by cycles. The Wilson likelihood matrix in §9 has dependent entries, so a Gaussian permanent law would be unjustified. Use the cycle calculation with the symmetric-power trace instead.

**CHECKED · A second price for (4).** At the same prefix let $K:L^2(P_Y)\to L^2(P_X)$ have kernel $R$. Conditional expectation is a contraction. List the eigenvalues of $K^*K$ as $1,\tau_1,\tau_2,\ldots$ with the constant first. Then $\sum_i\tau_i=C$. Under independent lists the shuffled likelihood is $\mathcal L=\operatorname{per}(R(x_i,y_j))/n!$. In the square, fix the first permutation by relabelling. A cycle of length $k$ of the second integrates to $\operatorname{Tr}((K^*K)^k)$, since each $x$ joins two $y$'s. Counting permutations with $m_k$ cycles of each length divides by $\prod_k k^{m_k}m_k!$. Hence
$$
E_0\mathcal L^2
=[z^n]\exp\left(\sum_{k\ge1}\frac{z^k}k\operatorname{Tr}((K^*K)^k)\right)
=[z^n]\frac1{1-z}\prod_i\frac1{1-z\tau_i}
=h_n(1,\tau_1,\ldots).
$$
All the displayed traces are finite at fixed cutoff. Jensen under the displayed law gives $I(X^n;Y^n_{\rm shuffled})\le\log E_0\mathcal L^2$. Thus
$$
I_P\le\frac{s\log(n!)/\log2+\log h_n(1,\tau_1,\ldots)}n .
$$
If $\tau_i\le q<1$, the logarithmic cost is at most $\sum_i-\log(1-\tau_i)\le C/(1-q)$. One can take $q=C$ if $C<1$. This version has denominator $n$, since it did not subtract the last reveal.

**ARGUED · When to use this bound.** For $C$ moderate and a known gap to one, this eliminates harmonic growth in the residual price. A nearly deterministic common bit drives one $\tau$ to one and the infinite-product estimate diverges. The finite coefficient remains usable. For one perfect bit it is $n+1$. If the needed $q$ is itself a difficult mixing estimate, stay with (4).

## 15. Exhibit a lost channel without choosing eigenvectors

**PROVED · [Luka Buttigan, Theorem 4, (4.2)–(4.4)](https://hexagonmath.org/pdf/2612.04596v1#page=6).** In the paper's finite three-colour Wilson fermion setting, a continuous covariant blocking matrix $Q$ sends more fine sites to fewer coarse ones and acts separately on a chosen spin and flavour. Set $D_0=Q^*Q$ and let $r$ be its maximum rank. With $e_j$ the elementary symmetric functions form
$$
P_0=\sum_{j=0}^r(-1)^j e_{r-j}(D_0)D_0^j .
$$
At maximal rank this is $e_r$ times projection onto the kernel. At smaller rank it vanishes, by padding the eigenvalues with zeros. The polynomial is continuous and covariant everywhere. The paper constructs three independent covariant columns $K$ in this kernel on an open set, using two loop holonomies to span the colour matrices there. Contract a top exterior form in those three directions and pair with the product of the three corresponding linear forms. The joint top coefficient is $\det(K^*K)$, positive on an open set. The blocked contraction alone vanishes since $QK=0$. The insertions can be nonlocal. The argument does not estimate a local baryon error or a pure-gauge mass.

**CHECKED · The price of a coarse separator.** In (1) take any orthogonal projection $P$ on $L^2(\nu)$, for example conditional expectation onto retained loop data. Set $Q=1-P$. Then
$$
\sqrt{\operatorname{Tr}(AB)}
\le \sqrt{\operatorname{Tr}((PAP)(PBP))}
 +\min\{\sqrt{\|QAQ\|_{\rm op}\operatorname{Tr}(QBQ)},
          \sqrt{\|QBQ\|_{\rm op}\operatorname{Tr}(QAQ)}\}.
$$
Split the excess kernel as $\langle Pa_x,Pb_y\rangle+\langle Qa_x,Qb_y\rangle$, take its $L^2(p\otimes q)$ norm, and use positivity on the second trace. The triangle inequality matters. The two kernels need not be orthogonal as functions of $(x,y)$.

**ARGUED · Falsifier.** For the common-sign example in §1 retain only the irrelevant sign $t$. The first term vanishes and the entire overlap is in the second. In a Wilson application search for a centred loop orthogonal to the retained data, detectable on both sides, before paying to improve the low modes. For a single finite test matrix, the polynomial above avoids a discontinuous basis choice at rank changes.

## 16. Pair a character with its inverse to control the smaller cost

**CITED · [Shutao Bi, §1, Theorem 1.2](https://hexagonmath.org/pdf/2612.04600v1#page=3).** The manuscript on log flips states a valuation bound on a Gorenstein variety with Kawamata log terminal singularities, in dimensions two through five. For an order-$r$ automorphism generating an action free in codimension one and a component of its fixed locus, there are two positive integral multiples of divisorial valuations centred there. On an eigenfunction of weight $j$ they take values congruent to $j$ and $-j$ modulo $r$. Their two log discrepancies sum to at most $r$ times the codimension. This is a claim from a preprint. The singular case and the termination theorem have not been checked here.

**CHECKED · Learn it in the smooth example.** On five coordinates with weights $(1,-1,1,-1,1)$ use positive residues in $\{1,\ldots,r-1\}$ for the action and its inverse, $r\ge3$. The two costs for a monomial are the dot products of its exponent vector with the two residue vectors. Every term of an eigenpolynomial has the same residue for either test, so taking the minimum preserves it. On each coordinate the two weights sum to $r$. The sums of weights for the two tests are $2r+1$ and $3r-1$. Dividing by $r$ gives a smaller value $2+1/r$. Excluding $(2,2+s]$ therefore bounds $r<1/s$ in this example. The important input is a uniform **one-sided** exclusion interval.

**ARGUED · Fast rejection for the obvious twist.** The centre of SU(2) has order two. Its one nontrivial character equals its inverse. Centre parity distinguishes odd and even representations but leaves the even dimensions unbounded within the odd central sector. The calculation has no growing order parameter there. A more general torus-weight construction would first need an analogue of the one-sided exclusion uniform in cutoff. There is no such input in this scan.

## 17. Count slow modes without a fourth moment

**CITED · Late repository update.** [C170 §§1–2](https://github.com/nihilist-narwhal/yang-mills/blob/0e3da767e7b085119cc94bd7a95fd07c924ae4c7/codex/research/170-collision.md) and [C171 §§1–3](https://github.com/nihilist-narwhal/yang-mills/blob/0e3da767e7b085119cc94bd7a95fd07c924ae4c7/codex/research/171-neutral.md) are notes. [The lane's fold (6)](../gap-owner-tiling3-astra62.md#L138-L148) already identifies the sum of squared sector traces with the mean squared twist trace for four characters. [Earlier neutral route](../gap-mini-neutral2-fable.md#L126-L143) already distinguishes the short neutral bound from its downstream application. On the eight electric sectors C170 uses the conditional probability of a common state given a common character. C171's additional move is to bound the ninth eigenvalue using just invariant modes. Its further continuum argument has separate hypotheses. I use only the finite-box calculation.

**CHECKED · Why the normalization matters.** Divide $T$ by $\lambda_0$ and conjugate with its positive ground state to get a stationary reversible Markov operator. The ordinary eigenvalues are $1=t_1\ge t_2\ge\cdots$, the invariant ones $1=\nu_1\ge\nu_2\ge\cdots$. For the commuting group of three centre flips at least two of the top nine real eigenfunctions have the same character, choosing a simultaneous eigenbasis. Put these orthonormal functions in a column $v$. The matrix
$$
H(x)=v(x)v(x)^*/|v(x)|,\qquad H=0\text{ at }v=0
$$
is invariant, with $E\|H\|_F^2=2$ and $\|EH\|_F^2\le1$. For the second claim diagonalize $EH$. In each unit direction $w$ bound $(E[(w\cdot v)^2/|v|])^2$ by $E[(w\cdot v)^2] E[(w\cdot v)^2/|v|^2]$ and sum over the basis. There is no cost for localization of the modes.

For a stationary pair one step apart, write $a,b$ for the two lengths and $z$ for the cosine, set to zero when undefined. Then
$$
4t_9^2\le(Eabz)^2\le E(ab)E(abz^2)
\le 2 E\operatorname{Tr}(H(X)H(Y))\le 2(1+\nu_2).
$$
The last bound applies the invariant spectral estimate to the centred entries. This is the abelian argument in C171.

**CHECKED · Explicit comparison to the brief.** Write $Z_0^*(u)=\sum_i\nu_i^u$ for the normalized invariant trace. If $Z_0^*(u)-1\le1/2$, then by convexity $t_9^{2u}\le(1+\nu_2^u)/2\le3/4$. Each twisted trace is nonnegative by the positive kernel, so $\sum_i t_i^u\le8Z_0^*(u)\le12$. Consequently
$$
\sum_{i\ge9} t_i^{57u}\le12(3/4)^{28}<12/7^4<1/200.
$$
Here $(3/4)^7<1/7$. This bounds the contribution of **all but the first eight** at a later time on the same spatial box. The seven other leaders may still be present. For example, on eight points with the translation action of $(\mathbb Z/2)^3$ take the transition matrix $(1-\epsilon)I+\epsilon{\bf1}{\bf1}^*/8$. It is strictly positive with invariant trace one. As $\epsilon\downarrow0$ at fixed period, the full defect tends to $\log8$. Thus a rank-eight estimate cannot be substituted for the rank-one target.

**ARGUED · Try with §1.** On spatial side $2D$ take $u=D/16$ on a subsequence with $4\mid u$ (choose $64\mid r$). Average the positive transfer kernel over the eight centre shifts at one endpoint, obtaining $P_0T^{u/2}$ with $P_0$ the invariant projection. It is symmetric, and its square is $P_0T^u$. Use the normalized **pointwise** square of this half-time kernel as the joint slice density. This is a different experiment from conditioning untwisted samples on a label. Its top eigenvalue before squaring is $\lambda_0^{u/2}$. The affinity calculation of §1 gives $Z_0^*(u)\le (1-d)^{-2}$ for the joint-versus-product defect $d$ of these slices. The two-prefix calculation needs no independence through a separator.

An average conditional pairing information of at most $1/3600$ nat for these 64 pairs now gives $d\le1/6$, hence $Z_0^*(u)\le36/25$. If the mean twist ratio at $u$ is at least $3/4$, the charged weight at $u$ is at most $(36/25)/3=12/25$ and the excited neutral weight at most $11/25$. Raising weights to the sixteenth power then gives $\theta(D)\le2/2^{16}$, enough. The [original two-number test](../cmtew-crux-fable-5-2.md#L183-L205) already suffices with weaker numbers. The point is to compare an explicit **bounded** local information requirement at two aspect ratios. A failure of the mean twist test kills this particular rank-one inference. The factor of sixteen in distance could easily cost more than the extra information allowance saves.

## 18. Turn a sign-changing Gaussian correction into a square

**PROVED · [Alin Galatan, Theorem 1.2 and Lemma 2.2](https://hexagonmath.org/pdf/2612.04540v1#page=5).** For variance-one $F$ in a single real Wiener chaos of degree $d\ge1$ and standard normal $G$,
$$
E(|F|-b)_+^2\ge E(|G|-b)_+^2\quad (b>0),\qquad E|F|\le\sqrt{2/\pi}.
$$
The second direction follows at the right derivative at zero. The sign in the first inequality warns against using Gaussian upper tails for higher-degree terms.

For a finite Hermite polynomial in that chaos, the correction in Gaussian integration by parts involves $A=\sum_i(\partial_i F)^2-d$, which changes sign. Add an independent coordinate and put $H=F+iz_0$. Give $z_0$ weight $d$, the others weight one. Let $z_i$ have independent real and imaginary parts of variances $(q^{w_i}+1)/2$ and $(q^{w_i}-1)/2$, $q\ge1$. This preserves $E z_i^2=1$. Now $\sum w_i(\partial_i H)^2=A$. For smooth $g$ with polynomial growth of all derivatives let $k(s)=(s^2g(s))''$. The derivative identity is
$$
q\frac{d}{dq} E[A(q^{-d}\bar H)^2g(q^{-d}|H|^2)]
=-q^{-2d}E[|A|^2 k(q^{-d}|H|^2)] .
$$
The Hermite eigenvalue equation cancels the derivative of the explicit scales. The two derivatives in $\bar H$ supply the conjugate of $A$. The functional tends to zero at infinity. Choosing $k$ by averaging a nonnegative threshold test against a normal square lets the real endpoint recover the comparison in §3 of the paper.

**CITED · Application in this lane.** [Noise vertex, Theorems 2–3](../cmtei-noisevertex-opus.md#L118-L143) splits a fixed Gaussian shell into three pure degrees conditional on coarser variables. It also isolates a fourth-chaos obstruction after the first-order shift. **ARGUED** Test a single centred degree at a time under that reference. The first absolute moment bound can price a linear error there. It cannot give an upper bound on the high moments the obstruction concerns.

**CHECKED · A mixed-degree counterexample.** For standard normal $X$ put $F=X-\epsilon(X^3-3X)$. Its variance is $1+6\epsilon^2$. At zero the derivative of $E|F|$ is $3E|X|-E|X|^3=E|X|$, while that of the standard deviation is zero. Dominated convergence applies since the absolute difference quotient is bounded by $|X^3-3X|$. The proposed bound fails for small positive $\epsilon$ after normalization, even before Wilson reweighting.

## 19. Match every low-order observation exactly while varying the response

**PROVED · [Dave Goel, §2.2 and §3, especially (4)](https://hexagonmath.org/pdf/2612.04549v1#page=7).** PDF dated the 17th. Choose two distributions of $p\in[0,1]$ with equal moments through $K$. Put independent draws in parallel bands and use independent Bernoulli$(p)$ strip labels within each period of a band. Randomize the offsets. For any $K$ query sites, group by bands, then count distinct strips hit. The probability all are one is a product of moments of order at most $K$. This equality is exact at each finite scale. Decorating the visible grains of a common random mosaic by independent copies preserves it by conditioning on the grains.

The through-strip conductivity responds to $F_\kappa(p)=1/[1-(1-\kappa^{-1})p]$, for contrast $\kappa>1$. A current constant in each band gives the lower bound $E F_\kappa(\hat p)$ with $\hat p$ the observed fraction in a period. The matching potential has a periodic corrector of size $O_\kappa(\delta)$ for period $\delta$. Cut it off near band walls in thickness $\delta$ to lose just $O_\kappa(\delta)$ in energy. Increasing the strip count recovers $E F_\kappa(p)$. Thus the exact finite observations coexist with a response difference in the limit. The paper distinguishes its formal analytic portion from the homogenization arguments.

**CHECKED · A gauge-invariant test for retained probes.** Take $n=K+1$ disjoint plaquettes in each of two Haar slices. Write $z_i$ for their half-traces. Given a common $p$, use the joint density
$$
\prod_{i=1}^n(1+p\,z_i(X)z_i(Y)).
$$
The marginals are Haar. Each $z_i$ has mean zero and second moment $1/4$. Use $p=j/(2n)$ with $j$ binomial $(n,1/2)$ conditioned on even versus odd parity. The alternating binomial sum is the $n$th finite difference, so moments match below $n$ and differ at $n$. Every observation restricted to at most $K$ paired plaquettes agrees. But the full $\chi^2$ against independent slices is
$\sum_{k=1}^n\binom nk(Ep^k)^2/16^k$
by orthogonality, and differs at its last term. This is a strictly positive gauge-invariant comparison law. It is not the Wilson action.

**ARGUED.** Before relying on a basis of short loops to bound (1), ask which Wilson identity excludes this hidden common parameter or bounds the total omitted weight. Merely taking all translates of low-order tests leaves the example intact.

## Which tests are worth trying

**ARGUED.** I would try three. These are alternate ways to bound the finite-volume defect. All three still require estimates under the specified law. I would begin on paper with the first row.

| Tool | First quantity worth bounding | Fast adverse result |
|---|---|---|
| §1, bounded conditional comparisons | At distance $D/2$ on the ordinary time circle, try $\frac1{64}\sum E_H s_{ij}\le1/250000$. Keep the conditional laws of the two separating slices. | A classifier lower bound ruling out that allocation. If it fails, compare the middle term of (1b) directly before dropping the comparison. |
| §2, one electric layer | Cap the score with integrated error at most $1/200$. Compare the signed cumulative tails down to per-edge area $1/(400M)$. | A rigorous lower bound on the capped answer above $1/100$ plus its error excludes the tested box. Comparing only the two unconditional score sizes loses the required precision. |
| §17, invariant sector | On the projected law at time $D/16$, try the larger pairing budget $1/3600$ together with mean twist ratio $\ge3/4$. | A twist deficit that survives at this aspect defeats this route to rank one. A small discarded tail after eight states leaves the other leaders unpriced. |

**ARGUED.** The distinction between the first and third experiments is measurable. The projected experiment allows about 69 times as much pairing information at one sixteenth the separation on the same spatial box. It also needs the twists. For either experiment, detecting a small number of modes is useful mainly for refutation. For an upper bound first specify how to control the omitted term in §15, or charge its large values linearly as in (1b). An upper bound uniform in cutoff on the true measure is still missing. This scan gives no new $\beta$ interval and no Clay conclusion.

## Method searches and source checks

**CITED · Sussman and Alpöge with Claude and Codex.** I used the supplied files attributed to revision `31a47c543775`. Their local folder has no Git metadata, so I could not verify its revision independently. [Index](../sa-index/README.md) chunks 01 L68–70, 02 L99–101, 29 L75–77 and obligations L23–25, 1497–99 lead to [GL8](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2315-L2335). Gauge averaging and trace cyclicity give the cubic partition function as the trace of a positive transfer power. The [spectral example](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L31871-L31882) also at L588–599 gives decay $(1+t)^{-2}$ from $E e^{-E}\,dE$ with support down to zero. The index `ca-full/index.tsv` L1637–39 leads to [CA-III §10.7(b)](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L108223-L108263). It **assumes** a simple vacuum and a gap to infer exponential reflected decay.

**CHECKED · Method searches across the same five refs.** These are bounded searches. A capped list says nothing about later matches. The additional close hits are below. For readability the expressions in the table give the distinctive alternatives.

| Terms | CITED hit and scope |
|---|---|
| `H[ao]rtman.Watson`, `Glauber.*critical`, `plaquette.*(heat.bath gap\|external fields)`, `two.copy.*permanent`, `perimeter.*SO\(3\)` (16 lines) | Main, `docs/POSITIVE_WILSON_VILLAIN_MIXTURE_AND_WEAK_REGION_BOUNDS_BOUNDED_THEOREM_NOTE_2026-09-16.md` L45–77 represents the normalized **circle** Wilson weight by heat kernels with infinite mean mixing time. It does not give the derivative in §2. `research/mass-gap/ROWS.md` 705, 707–08 and `library/gap-form-exercise.md` L23 there point to prior searches. `research/mass-gap/library/gap-skeleton-final.md` L484 gives a conditional shape threshold with supremum one and a gapless large-coupling Ising obstruction. A group-specific decrease still needs proof. |
| `multislice`, `one.arm decay`, `spherical interpolation` (21 lines), `conditional odds`, `separator (gram\|covariance\|operator)` (12 lines) | `.claude/science/physics-loops/gauged-os-identification-20260724/REVIEW_HISTORY.md`, `worker_gauged_scout.md`, `docs/RP_COUPLED_MULTISLICE_HALFSPACE_GAUGE_STAGGERED_OS_GRAM_NARROW_THEOREM_NOTE_2026-07-11.md` and the archived two-seam Gram work concern time slices in reflection positivity. §9 uses uniform words with fixed colour counts. `.claude/science/physics-loops/gb1-cf-boundary-gluing-20261107/{TRACE_GATE,CLAIM_STATUS_CERTIFICATE}.md` concern conditioning records. No matching upper estimate in those hits. |
| `Rajabu`, `averaged seminorm`, `tilted ball`, `thermal units`, `overlap filters`, `weighted adjacent transposition` (11 lines) | `docs/INSTALLED_GENERATOR_PREPARATION_READINESS_BOUNDED_THEOREM_NOTE_2026-10-15.md` and the archived `CARRIED_RELATIVE_EXTENDED_GREEN_BRANCH_HUNT_NOTE_2026-07-17.md` refer to apparatus or spectral filters. |
| `known spectral line`, `harmonic measure.{1,32}slit` and its reverse, `HOL Light.{1,16}(certificate\|proof checker)`, `cofactor.{1,12}permanent`, `two.shell martingale`, `block sign flips`, `one.arm.{1,12}cluster` | Main, `research/mass-gap/library/gap-zero-transport-check.md` L214 leaves slit-strip harmonic measure open with a tube-width constraint at slit tips. There the variable is complex coupling. In §12 it is a transfer eigenvalue. |

**CHECKED · Empty narrower search.** `separator gram|separator covariance|double chain rule|conditional chi.square|pinned odds|Panchenko|quenched overlap|pair entropy|critical FK.Ising|spin glass overlap|bristiel|heat.bath plaquette|chromatic number of random regular|Gaussian permanent`. Local positive hits are credited at the steps they supply.

**CHECKED.** A further five-ref pass on `shuffl(ed|ing).{1,20}(histories|matching|mutual information|pairing)`, `hidden permutation`, `permutation posterior`, `permutation.*Jensen.Shannon`, `logarithmic derivative.{1,26}(heat|seam)`, `two.link.{1,20}opposite (field|pin)`, `label.merge`, `cumulative label tails` and `order.of.the.pair.*entropy` gave no lines. The local search on staples found the explicit geometry in `library/gap-seed1b-astra62.md` L49–59. Its ordered pair of redraws and balanced fields differ from the equilibrium test in §7.

**CHECKED.** `Bessel.{1,18}(cutoff|tail)` and `truncated (dimension|character)` among the final 16-line results returned lattice Green, finite packet, dispersive and determinant estimates. The close main hits in `docs/NATIVE_GAUGE_TRANSFER_STRONG_COUPLING_GAP_NARROW_THEOREM_NOTE_2026-06-12.md` L197–213, 244–251 and `docs/GAUGE_VACUUM_PLAQUETTE_WORD_COUNT_HILBERT_METRIC_BRACKET_NARROW_THEOREM_NOTE_2026-06-12.md` L177–189 explicitly leave the finite Bessel cutoff and spatial environment as separate residuals. The former tests a 25-state packet at mode cutoff 160. Removing the Bessel alternatives left only binary-file notices for `MATH_SECTOR_SEARCH.md` and administrative hits in `docs/audit/AUDIT_AGENT_PROMPT_TEMPLATE.md` within eight lines for `complete homogeneous symmetric (polynomial|function)`, `likelihood permanent`, `cycle index`, `permanent.{1,20}(matching|moment)`, `marked (label|plaquette).{1,20}tail`, `blocked numerator`, `gauge.invariant odd insertions` and projection terms. No content inference from the binary notices.

**CHECKED.** Searching `cyclic valuation`, `complementary (valuation|residue)`, `termination of (log )?flips`, `log discrepanc(y|ies)`, `two.shell (oscillation|pin)`, `rank.drop.{1,28}projector`, `project(or|ion).{0,20}separator` and related Ising terms gave phase separators in the archived `CHIRAL_TRIAD_TRANSVERSE_CONTEXT_CYCLE17_NOTE_2026-07-14.md` L688 and a finite-model log ratio in `outputs/mediated_complete_2026_10_17/proofs/mediated_mass_tuned_family_check__REVIEW.md` L28 (eight lines). Searching `triangular discrimination|triangular divergence|Daskalakis|Hellinger.{1,23}(chain rule|subadditiv|Bayes net|prefix)|chain.{1,23}Hellinger|likelihood.{1,12}Bregman|Bregman.{1,12}likelihood|mutual information.{1,12}triangular|conditional affinity.{1,8}prefix` gave no lines. **Locally**, [Neon, Theorem 1A, T1.3](../gap-wmix-solve-neon.md#L65-L102) already places the whole-slice affinity defect between $1-e^{-h/4}$ and $1-e^{-h}$. This precludes any claim that a change of divergence alone advances the problem.

**CHECKED.** On the five refs a late pass for `neutral (purity|thermal|excited|seed|sector)` near rank, trace, twist or powers, `one mode per character`, `invariant (thermal|discarded) mass`, `collision entropy` near flux and `one.cube.{1,20}neutral` returned ten lines. The archived `124_BRIDGE_GAP_EXHAUSTED_ROUTES_CONSOLIDATION_NOTE_2026-05-06.md` L69–79 studies a small $\mathbb Z_3$ cube. The other matches in `docs/ROTOR_GLOBAL_GAUSS_DRESSING_COULOMB_VARIATIONAL_COMPRESSION_BOUNDED_THEOREM_NOTE_2026-09-16.md` and `outputs/real_two_body_gap_mediation_2026_10_18/source_checks/real_two_body_gap_mediation_check/REVIEW.md` concern product eigenfunctions or a two-body test. Local work on the neutral trace, including the earlier four-character identity, is credited in §17.

**CHECKED.** The pass for `Galatan`, `Wiener chaos`, `imaginary Gaussian`, `homogeneous chaos`, `complex Gaussian (deformation|interpolation)`, `finite.scale matching`, `two.phase composite`, `correlation.{1,20}conductivity`, Gaussian comparison and `one.sided chain inequality` had no five-ref hit. The closer local hit in `library/cmtei-noisevertex-opus.md` L118–143 splits a first-order vertex by pure Gaussian degree and finds a fourth-degree residual at second order. The five-ref pass for `hidden parity`, `product of plaquette signs`, `high.order (parity|correlation)`, `binomial (mixture|prior)`, `moment.match.{1,16}(Bernoulli|Wilson|prior)` and finite differences returned only the archived `INCIDENT_CAR_AUXILIARY_DRESSING_CYCLE256_NOTE_2026-07-17.md` L454 in all five trees. That note separates Wilson logical operators from parity in an auxiliary construction.

## Coverage and exclusions

**CHECKED · Counting rule.** This snapshot covers Sunday morning in New York. I used New York dates for commits and displayed dates for dated catalogues. Count one record per base identifier in the Hexagon table and one per distinct new PC-141 manuscript below. Include newly listed revisions. Exclude correspondence, challenge issues, repository notes, prior papers used for comparison and unchanged arXiv lists. The **19** teaching sections group variants of a method. Sections 2 and 17 come from dated research notes that are not counted as papers. A screen means title and abstract or manuscript triage. It does not imply a full read. All mathematical checks reported here are by hand. No proof run, numerical experiment or kernel replay was started.

**CHECKED · arXiv.** The 21 headers checked under [new listings](https://arxiv.org/list/math/new) and their Friday counts follow. Subject counts can overlap. There were **zero fresh arXiv listings in the checked release**. Neither the unpublished intake nor the later Sunday announcement was screened.

`math 554 · cs 1006 · stat 50 · cond-mat 108 · gr-qc 41 · hep-lat 7 · hep-ph 45 · hep-th 55 · nlin 6 · nucl-th 4 · physics 100 · quant-ph 108 · astro-ph 121 · hep-ex 1 · nucl-ex 2 · q-bio 13 · q-fin 12 · econ 25 · eess 51 · math-ph 13 · cond-mat.stat-mech 15`

**CHECKED · GitHub and public trackers.** I screened repository and issue metadata for Yang–Mills, mass gap, PC-141, AI-assisted mathematics, Claude math, Codex math proof and Lean. The searches included repositories pushed on December 20 UTC and a bounded search for newly created Lean repositories. UTC searches straddle the local date. They served to find candidates and did not enter the paper count. I inspected recent commit records across the 20 [Yang–Mills repository hits](https://github.com/search?q=yang-mills+pushed%3A2026-12-20&type=repositories). The [Physics Commons issue board](https://github.com/OpenRSI-Foundation/physics-commons/issues/4208) explicitly separates units and states. I counted five manuscripts once each by the commits linked in §§3–6.

| PC-141 issue | Paper credited | Test |
|---|---|---|
| [4256](https://github.com/OpenRSI-Foundation/physics-commons/issues/4256) | Bo Chen | §3, heat bath |
| [4206](https://github.com/OpenRSI-Foundation/physics-commons/issues/4206) | Zonglin Di | §4, averaged response |
| [4230](https://github.com/OpenRSI-Foundation/physics-commons/issues/4230) | Jinbo Zhang | §5, sphere and ball |
| [4243](https://github.com/OpenRSI-Foundation/physics-commons/issues/4243) | Jinbo Zhang | §6, centre-trivial representations |
| [4258](https://github.com/OpenRSI-Foundation/physics-commons/issues/4258) | Bo Chen | §6, SO(3) supplement |

**CHECKED · Separating updates from results.**

- The later head check again returned `25d68c071b48` for OpenAI and `3932084a9b82` for Sussman–Alpöge. The [AI catalogue at f894ba2](https://github.com/icyklop/ai-math-catalogue/blob/f894ba2e5f566c17ee42dc2ee56c02627b31891c/README.md) had six newly linked records relative to December 19. Five bear the 19th. The sole December 20 entry was Bi, already in §16. The [Erdős 361 formalization](https://github.com/daizisheng/erdos-361/commit/5b5bfaf57d3d5776b5a2466ebcf630b7050a56e2) behind today's news was already posted on the 17th.
- Checks included the [OpenAI YM group](https://github.com/yang-mills-group/OpenAI-YM-20261028), [informal series](https://github.com/yang-mills-group/OpenAI-informal-20261115), [Hairer](https://github.com/hairer/humanise-yang-mills), [Armstrong](https://github.com/scottnarmstrong/yang-mills-informalization), [Francescato](https://github.com/altair-veyr/su2-3d-lattice-gap), [constructive QFT](https://github.com/math-commons/constructive-qft), [Sutherland](https://github.com/AndrewVSutherland/alpoge-anon-claude/commit/d4095ece07abc1a29b3b774a14932f72dc158b13), [retained bridges](https://github.com/nazeeh111/yang-mills-existence-mass-gap), [Consensus Framework](https://github.com/consensusframework/yang-mills-mass-gap), [YM-001](https://github.com/tonnestate/YM-001-research), [aslone186](https://github.com/aslone186/yang-mills-mass-gap-lean), [ABC Lean](https://github.com/lsernau/abc-lean), [SAIR](https://github.com/SAIRcompetition/lean-kernel-challenge) and [DeepMind](https://github.com/google-deepmind/formal-conjectures/commit/ecc6eb8fff91580c0a16ad135adae1d1323b2c35). No additional paper supplying the estimate surfaced in those head checks. The [single-phase bridge](https://github.com/JoseClaudioSJr/yang-mills-mass-gap-lean/commit/b07d311bf5a5aa2ef08d9308cee1829aaca2ab5f) starts with a seed. [Li's multislice](https://github.com/SatoriYoukai/multislice-pair-entropy/tree/ef2aa5eed3a695a4d44452721cb43dfddb46dcfa) and [path](https://github.com/SatoriYoukai/entropy-constants-paths-boxes/tree/bc4a71f35d14c680f126763409683f0bfd8bbec8) materials are companions to §§9–10.
- [Chan's verification record](https://github.com/ChanTinPing/QRS/blob/b094e0aa2f20115b3b416acfb4daa7f3ff7c385d/papers/spin-glass/attachments/VERIFICATION.md) is linked in the §7 deposit. **CITED** The paper reports a Lean replay. That report gives no check of its proposed Wilson use. [PC-141 D12](https://github.com/OpenRSI-Foundation/physics-commons/issues/4275) concerns a finite part in perturbation theory. [WR-039T](https://github.com/Raver720/WR039T-Triangular-Yang-Mills/blob/40077320656f49d7ccfec5f091d09c67d2baead6/README.md) prescribes a spectral edge and identifies its reconstruction hypothesis in Theorem 18. I could read the description only. The raw combined PDF did not load.
- **CITED · Boundary of the date.** [Goel's massive Ising preprint](https://doi.org/10.5281/zenodo.25438018) was [released](https://github.com/david44hello/paper_3d-ising-massive-continuum-limit/commit/fe088b6ffcd04e4637c71cd42ef837b868b92711) at 04:09 UTC, still Saturday locally. The subsequent timestamp commits add no paper. [The two shells](https://github.com/david44hello/paper_3d-ising-massive-continuum-limit/blob/de5346b6d852a691efe39d15ae8434f05f2be5a4/paper/3d_ising_massive_continuum_limit_v1.tex#L3866-L3955) are instructive about direction. A known limiting exponential rate $m_*$ and controlled odds yield a lattice iteration with coefficient $C s^6e^{-m_*s}$ at one large fixed separation. It uses increasing functions and extremal spin pins. Those inputs and the positive limiting rate are missing here.
- **CITED · Other close records.** [C168](https://github.com/nihilist-narwhal/yang-mills/blob/2d9152849d423b6e8b1a22110fe5345db424dfd5/codex/research/168-shift.md) needs a positive response in a band. [C169](https://github.com/nihilist-narwhal/yang-mills/blob/0e3da767e7b085119cc94bd7a95fd07c924ae4c7/codex/research/169-flat.md) allows constants depending on fixed periods. [Buttigan 4599](https://hexagonmath.org/pdf/2612.04599v1) tests a free-field identification using stress uniqueness. [Pei 4751](https://hexagonmath.org/pdf/2612.04751v1) needs convergence of planar loops. [Banica and GPT 4776](https://hexagonmath.org/pdf/2612.04776v1) average independent Haar bases in growing dimension. These hypotheses do not price the Wilson marginal in §1. [4529](https://hexagonmath.org/2612.04529v1) and [4613](https://hexagonmath.org/2612.04613v1) were abstract-only screens after unsuccessful PDF requests.

## Hexagon screen manifest

**CHECKED.** I combined the [front page](https://hexagonmath.org/), [global list](https://hexagonmath.org/search), 50- and 100-entry pages and 41 subject views. I followed links from individual manuscripts to recover probability, quantum physics, analysis, operator algebras and spectral theory when direct subject requests failed. The third global pages at both page sizes, some specialist searches including the lattice and high-energy labels, and the API listing did not load. Different views showed different latest records. Cross-links and subject pages helped fill the gaps. The list below fixes the screened set. Coverage of all AI-assisted work anywhere, including private, unindexed or undisclosed work, cannot be established.

I checked titles and searched the listing text for methods as well as models. A broad text filter matched 235 of the 317 records. It included entropy, Markov dynamics, permanents, concentration, heat, operators, spectra, transport, moments, kernels, Gaussian laws and verification. I also looked across titles outside those matches and read selected proof passages. I counted **317** distinct listed works across **32** primary labels, **300** at v1 and **17** at later versions. No base identifier matched the explicit versioned IDs in the December 18 and 19 reports. The site classified 234 texts as primarily AI-generated, 81 as mixed and two as primarily human-written. Of these records 154 report no part understood by a human. These are disclosures, never evidence of correctness. Of 323 deduplicated records with that listing date in the collected views, six were excluded before the transfer screen. I did not count unresolved search snippets. Each suffix takes the prefix `2612.0`, as in [4548v1](https://hexagonmath.org/2612.04548v1). The suffixes are Hexagon identifiers, distinct from arXiv identifiers.

| Primary subject | Count | Suffix and version |
|---|---:|---|
| [cs.CC](https://hexagonmath.org/search?subject=cs.CC) | 13 | `4195v3` `4512v1` `4515v1` `4516v1` `4531v1` `4535v1` `4595v1` `4669v1` `4673v1` `4674v1` `4680v1` `4753v1` `4765v1` |
| [cs.DM](https://hexagonmath.org/search?subject=cs.DM) | 1 | `4807v1` |
| [cs.DS](https://hexagonmath.org/search?subject=cs.DS) | 9 | `4575v1` `4591v1` `4605v1` `4606v1` `4612v1` `4614v1` `4675v2` `4808v1` `4817v1` |
| [cs.FL](https://hexagonmath.org/search?subject=cs.FL) | 1 | `4521v1` |
| [cs.GT](https://hexagonmath.org/search?subject=cs.GT) | 3 | `3522v2` `4609v1` `4693v3` |
| [cs.IT](https://hexagonmath.org/search?subject=cs.IT) | 2 | `4518v1` `4610v1` |
| [cs.LO](https://hexagonmath.org/search?subject=cs.LO) | 1 | `4538v1` |
| [math-ph](https://hexagonmath.org/search?subject=math-ph) | 9 | `4528v1` `4532v1` `4547v1` `4596v1` `4599v1` `4725v2` `4740v1` `4747v1` `4802v1` |
| [math.AC](https://hexagonmath.org/search?subject=math.AC) | 1 | `4004v2` |
| [math.AG](https://hexagonmath.org/search?subject=math.AG) | 19 | `4220v2` `4513v1` `4517v1` `4541v1` `4600v1` `4603v1` `4655v1` `4660v1` `4662v1` `4681v1` `4710v1` `4758v1` `4763v1` `4781v1` `4785v1` `4786v1` `4795v1` `4800v1` `4831v1` |
| [math.AP](https://hexagonmath.org/search?subject=math.AP) | 7 | `4546v1` `4549v1` `4757v1` `4774v1` `4784v1` `4788v1` `4839v1` |
| [math.CA](https://hexagonmath.org/search?subject=math.CA) | 13 | `4529v1` `4572v1` `4588v1` `4611v1` `4617v1` `4654v1` `4688v1` `4700v1` `4702v1` `4705v1` `4718v1` `4803v1` `4824v1` |
| [math.CO](https://hexagonmath.org/search?subject=math.CO) | 57 | `4511v1` `4525v1` `4526v1` `4542v1` `4552v1` `4554v1` `4555v1` `4558v1` `4565v1` `4568v1` `4571v1` `4573v1` `4574v1` `4576v1` `4578v1` `4580v1` `4581v1` `4582v1` `4585v1` `4586v1` `4593v1` `4602v1` `4604v1` `4608v1` `4613v1` `4620v1` `4626v1` `4646v1` `4665v1` `4676v1` `4689v2` `4692v2` `4695v1` `4713v1` `4716v1` `4729v1` `4730v1` `4754v1` `4755v1` `4768v1` `4773v1` `4778v1` `4782v1` `4783v1` `4791v1` `4793v1` `4794v1` `4810v1` `4811v1` `4815v1` `4819v1` `4823v1` `4825v1` `4829v1` `4837v1` `4838v1` `4841v1` |
| [math.DG](https://hexagonmath.org/search?subject=math.DG) | 4 | `4668v2` `4698v1` `4759v1` `4822v1` |
| [math.DS](https://hexagonmath.org/search?subject=math.DS) | 7 | `4523v1` `4527v1` `4530v1` `4579v1` `4661v1` `4666v1` `4672v1` |
| [math.FA](https://hexagonmath.org/search?subject=math.FA) | 18 | `4514v1` `4544v1` `4560v1` `4563v1` `4589v2` `4615v1` `4616v1` `4618v1` `4619v1` `4623v1` `4624v1` `4641v1` `4642v1` `4652v1` `4658v1` `4711v1` `4744v1` `4792v1` |
| [math.GR](https://hexagonmath.org/search?subject=math.GR) | 6 | `4543v1` `4587v1` `4659v1` `4679v2` `4748v1` `4796v1` |
| [math.GT](https://hexagonmath.org/search?subject=math.GT) | 8 | `4690v1` `4709v1` `4717v1` `4735v1` `4739v1` `4797v1` `4801v1` `4809v1` |
| [math.IT](https://hexagonmath.org/search?subject=math.IT) | 1 | `4691v1` |
| [math.LO](https://hexagonmath.org/search?subject=math.LO) | 3 | `4667v1` `4671v1` `4820v1` |
| [math.MG](https://hexagonmath.org/search?subject=math.MG) | 8 | `4522v1` `4590v1` `4670v1` `4683v1` `4687v1` `4756v1` `4790v1` `4835v1` |
| [math.MP](https://hexagonmath.org/search?subject=math.MP) | 8 | `4632v1` `4633v1` `4634v1` `4635v1` `4637v1` `4638v1` `4639v1` `4640v1` |
| [math.NA](https://hexagonmath.org/search?subject=math.NA) | 2 | `4726v1` `4804v1` |
| [math.NT](https://hexagonmath.org/search?subject=math.NT) | 63 | `3207v2` `3212v2` `4232v2` `4519v1` `4533v1` `4534v1` `4536v1` `4537v1` `4545v1` `4553v1` `4556v1` `4557v1` `4559v1` `4561v1` `4564v1` `4566v1` `4567v1` `4569v1` `4570v1` `4583v1` `4584v1` `4597v1` `4630v1` `4647v1` `4656v1` `4657v1` `4663v1` `4664v1` `4686v1` `4694v2` `4704v1` `4708v1` `4721v1` `4722v1` `4723v1` `4724v1` `4727v1` `4732v1` `4733v1` `4736v1` `4738v1` `4742v1` `4745v1` `4746v1` `4760v1` `4761v1` `4762v1` `4766v1` `4767v1` `4769v1` `4770v1` `4771v1` `4779v1` `4798v1` `4806v1` `4812v1` `4813v1` `4816v1` `4826v1` `4827v1` `4830v1` `4836v1` `4840v1` |
| [math.OA](https://hexagonmath.org/search?subject=math.OA) | 1 | `4645v1` |
| [math.OC](https://hexagonmath.org/search?subject=math.OC) | 7 | `4551v1` `4592v1` `4684v1` `4731v1` `4734v1` `4772v1` `4787v1` |
| [math.PR](https://hexagonmath.org/search?subject=math.PR) | 27 | `4539v1` `4540v1` `4548v1` `4577v1` `4621v1` `4622v1` `4625v1` `4627v1` `4643v1` `4644v1` `4648v1` `4649v1` `4653v1` `4696v1` `4697v1` `4699v1` `4706v1` `4707v1` `4712v1` `4714v1` `4715v1` `4728v1` `4749v1` `4750v1` `4751v1` `4775v1` `4776v1` |
| [math.QA](https://hexagonmath.org/search?subject=math.QA) | 1 | `4780v1` |
| [math.RT](https://hexagonmath.org/search?subject=math.RT) | 2 | `4752v1` `4777v1` |
| [math.SP](https://hexagonmath.org/search?subject=math.SP) | 2 | `4805v1` `4818v1` |
| [math.ST](https://hexagonmath.org/search?subject=math.ST) | 5 | `4629v1` `4701v1` `4703v1` `4719v1` `4743v1` |
| [quant-ph](https://hexagonmath.org/search?subject=quant-ph) | 8 | `4222v2` `4682v1` `4685v1` `4720v1` `4799v1` `4832v1` `4833v1` `4834v1` |

RESULT: 322 papers screened (317 Hexagon records and 5 additional GitHub manuscripts), 19 tools taught, 3 I would try on the SU(2) estimate (§§1, 2, 17). No cutoff-uniform Wilson upper bound obtained.
