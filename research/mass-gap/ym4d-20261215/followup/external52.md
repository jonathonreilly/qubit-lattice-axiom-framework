# EX52. A posterior mean test along the normalized Wilson bridge

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, external52. Same-family exploratory argument at [the starting revision](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/f96f146adb2bbbb2c3506da9adfefc0f22f9f360). No empirical input, independent verification or claim of a physical gap.

**Claim.** The heat comparison [HS51 (3)](static51.md) can use an integrated directional response of a *single orbit observable* under the true two-ended tilt. This bypasses a logarithmic Sobolev inequality for all invariant functions. On the actual Wilson law the exceptionally large local fields in [EC45](elcheck45.md) can be deleted at a cost exponentially small in $\beta$ per link, including on the tilted path. The response on the remaining links is open.

## 1. Conditional observation

Keep all the normalization, symmetries, and notation of [HS51 §§1–3](static51.md), with $\tau=0$, $N_0=3n^3$ and $\beta>0$. In particular $P$ uses the stationary pair $q$ at its own Perron normalization. Its reweighting $\mathcal R$ has density $K_N(X_0,Y)K_s(X_k,Y)/B_{2N}$. At each of the $2k$ Gaussian edges use the observation orientation even on the reversed edge,
$$
 U=W_0=\sqrt\beta(X+X'),\quad V=W_1=U+G,\quad Z_t=tU+B_t,\quad 0\le t\le1,\quad B_1=G .
$$
Here $X'$ on a private completion need not be the next integer slice. Under $P$ the edge noise is independent of $U,Y$. To augment either law given $U,V,Y$, use a fresh Brownian bridge from zero to $V$. Let $A$ be the orbit of $U$ under the compact common symmetry group used for $\Pi$ (or a closed subgroup). Draw an optional standard Borel label $D$ from $A$ with private randomness. In particular the label kernel is orbit invariant.

Write $p_t$ and $q_t$ for the conditional laws of $A$ given $(Z_t=z,D,Y)$ under $P$ and $\mathcal R$. The reference conditional $p_t$ ignores $Y$. Put
$$
 b_t(A,z)=E_P[U\mid A,Z_t=z],\qquad
 \Delta_t=E_{q_t} b_t-E_{p_t} b_t,\qquad
 F_t=\tfrac12 E_{\mathcal R}|\Delta_t|^2,\quad
 J_t=E_{\mathcal R} D_{\rm KL}(q_t\Vert p_t).
$$
The common-orbit integral giving $b_t$ weights its invariant probability by $e^{z\cdot U}$ and divides by the integral of that weight. In particular it vanishes at $z=0$ for vertex gauges and is perpendicular to every orbit tangent at $z$ by differentiation in $z$. One must use the **reference** orbit mean inside both expectations. The tilted conditional mean of $U$ generally differs from the first one.

For $M>0$ and fixed $\delta>0$ use
$$
 r=1+\frac1{(1+\delta)(1+M)-1},\qquad
 C_i=\int_0^1 [(1+Mt)F_t-MJ_t]_+\,dt .
$$
Here $i$ indexes the occurrence. The positive part follows averaging over the actual tilted $(z,D,Y)$. Then
$$
 \boxed{ h_{2N}\le \theta h_{2s}+(1-\theta)\max_i
       \{ I_{\mathcal R}(D_i;Y)+(1+1/\delta)^2 C_i\},\qquad
       \theta=\frac2{1+r^{2k}} . }                                      \tag{1}
$$
If every $C_i=0$, take $\delta=0$ and zero response charge by continuity. The label information retains its true tilted weighting even when it dwarfs the stationary one.

## 2. The cost of the future end

For this edge denote the joint divergence relative to $P$ by $D_{UVY}$ and likewise for marginals. Set $e_U=D_{UVY}-D_{UY}$ and $e_V=D_{UVY}-D_{VY}$. The two-end marginal density relative to $P$ has the form $f(U,Y)g(V,Y)$ by splitting the path at this edge. Both factors are invariant in their state separately for fixed $Y$ by equivariance and the projected long columns. They are bounded above and away from zero at fixed cutoff. Thus $D_{AY}=D_{UY}$ and
$$
 J_0=D_{UY}-D_{DY},\qquad J_1\le e_V.                                \tag{2}
$$
For the second inequality decompose $D_{AVDY}-D_{VY}$ first over $D$ given $V,Y$ and then over $A$ given $D,V,Y$. Use data processing and the unchanged conditional label kernel.

Here is a direct likelihood argument for the intermediate times. For initial data $H=(A,D,Y)$ or $H=(D,Y)$, conditional on $H$ the density of $Z_t$ against the centered $N(0,tI)$ under either law is a positive backward heat solution $L_t(z)$. Indeed take the terminal density relative to $N(0,I)$ and convolve with $N(0,(1-t)I)$ by the Brownian bridge construction. The $P$ logarithmic gradients for the two choices are $b_t$ and $E_{p_t}b_t$. This follows by integrating $e^{z\cdot U-t|U|^2/2}$ at fixed initial data. Let $u_t$ denote the difference of the $\mathcal R$ and $P$ logarithmic gradients for the finer data. For the coarser data this difference is $\Delta_t+\bar u_t$ where $\bar u_t=E_{\mathcal R}[u_t\mid z,D,Y]$, by differentiating the mixture.

For either choice, the derivative of $D_{HZ_t}$ is half the tilted expectation of the squared difference of those gradients. To see it, integrate the two heat solutions in $L^R\log(L^R/L^P)$ against the forward Gaussian. Applying $\partial_t+\tfrac12\nabla^2$ (Laplacian convention) leaves $\tfrac12 L^R|\nabla\log(L^R/L^P)|^2$. Average against the tilted initial data and add their constant divergence. On interior time intervals differentiation is justified by bounded $U$ and smoothing of the bounded endpoint density ratio, with Gaussian tails dominating exponential growth. At 0 and 1 use convergence of conditional likelihood ratios along the continuous Brownian filtration and their uniform upper and lower bounds. In particular
$$
 c_t=\tfrac12 E_{\mathcal R}|u_t|^2,\quad
 \int_0^1 c_t\,dt=D_{AVDY}-D_{ADY}\le e_U,\qquad
 J'_t=c_t-\tfrac12 E_{\mathcal R}|\Delta_t+\bar u_t|^2
      \ge-F_t-2\sqrt{F_tc_t}.                                      \tag{3}
$$
Discarding $u_t$ at the outset would treat a two-ended tilt as an input-only likelihood.

For conjugate $p'=p/(p-1)$, $p>1$, let $q-1=r(p-1)$, $\alpha=1/p-1/q$, $a=1/(\alpha p')=p(1+\delta)(1+M)-1$. Write $l=1+Mt$, $w=al/(a+1-l)$, so $w(0)=1$, $w(1)\le1/(\alpha p)$ and $w'=w(1+w/a)M/l$. Young's inequality in (3) gives
$$
 (wJ)'\ge -a c_t - \frac{w(1+w/a)}l[lF_t-MJ_t]_+,
 \qquad \frac{w(1+w/a)}l=\frac{a(a+1)}{(a+1-l)^2}\le(1+1/\delta)^2 .
$$
Consequently $\alpha J_0\le e_U/p'+e_V/p+\alpha(1+1/\delta)^2 C_i$. By (2) this is precisely
$$
 D_{UVY}\ge D_{UY}/q'+D_{VY}/p
        -\alpha\{D_{DY}+(1+1/\delta)^2 C_i\}.                      \tag{4}
$$
On the reversed occurrence substitute $(p,q)\gets(q',p')$, preserving $r$ and $\alpha$. This proves [HS51 (6)](static51.md) with the new charge. Its adjacent unmarked-edge slacks pay $(D_D-D_*)_+$ once, its endpoint estimate cancels the two remaining marginal costs, and $\sum\alpha=1/(1+r^{-2k})-1/2$. This gives (1) without an extra factor of $k$.

## 3. A directional covariance test and an actual deletion estimate

Choose any measurable set $B$ of link indices given $(z,D,Y)$, write $G=B^c$, $\kappa=M/(1+Mt)$ and $v=1_G\Delta_t/\kappa$. At fixed data tilt the **posterior orbit distribution** $p_t$ by $e^{s v\cdot b_t}$, with its own normalizer, to get $p_{t,s}$. The entropy variational inequality and the integral Taylor formula for the log normalizer give
$$
 (1+Mt)F_t-MJ_t\le \tfrac12(1+Mt)E_{\mathcal R}|1_B\Delta_t|^2
 + M E_{\mathcal R}\!\int_0^1(1-s)
       \big(\operatorname{Var}_{p_{t,s}}(v\cdot b_t)-\kappa|v|^2\big)\,ds . \tag{5}
$$
Indeed test $q_t$ against $v\cdot(b_t-E_{p_t} b_t)$ and subtract $\kappa|v|^2/2$ from the centered log moment. Only this one tilt segment enters. One may instead lift to a pair orbit by sampling **both** entries afresh from $q$ given $U$, independently of the rest given $U$ under both laws. Use the same signal $U$ throughout. The edge likelihood ratio then still factors through $U,V,Y$. Retaining the original adjacent integer slice in such a lift would require a different divergence calculation.

In (5) delete all links with $|z_e|\ge D_0\sqrt\beta$, $D_0>2$. Conditional on the integer slices and $Y$ under either law, $V$ is a standard Gaussian shift by $\sqrt\beta(X_{\rm left}+X_{\rm right})$, as proved in [LB51 §2](labels51.md). The new $Z_t$ therefore has independent link noises of variance $t$ and shifts of length at most $2t\sqrt\beta$ on each link. This assertion precedes conditioning on labels. Since $|\Delta_{t,e}|\le4\sqrt\beta$ and $E e^{|G_4|^2/4}=4$ for a standard four-coordinate Gaussian, the integrated first term costs at most
$$
           32(1+M)\beta N_0 e^{-(D_0-2)^2\beta/4}.                  \tag{6}
$$
A fixed neighboring stencil of deleted links multiplies this by its size. Thus the large prescribed path fields of EC45 can be omitted together with their central links, taking its constant sufficiently large and converting its observation at time $\beta t$ to $\sqrt\beta Z_t$. This does not remove arbitrary atypical configurations or their influence on other links in (5). On polynomial volumes at $\beta\gtrsim m$ and polynomial $M$, (6) vanishes. In [BP51 (3)](bridge51.md) the volume cancels after multiplication by $(T/L)^3$ at each fixed physical time $T$. Even for $\beta\ge c\log m$, $M=O_T(m)$ one can choose $D_0$ fixed so the resulting $O_T(m^4\beta e^{-(D_0-2)^2\beta/4})$ tends to zero before increasing volume. An unscaled charge on arbitrary growing volumes has no such guarantee.

## 4. A separate simplicity test, and a failure on a gapped model

For this test use the stationary pair itself. Take $A$ to be the simultaneous pair orbit, no label, and any real centered invariant $|f|\le1$. Put $H=(f(X)+f(X'))/2$, $V_t=\operatorname{Var}(H\mid Z_t)$ and $K_t=\operatorname{Cov}(b_t\mid Z_t)$, where both use the reference law. These $K_t$ are covariance matrices only in this section. Let $u_t$ be the unit vector in the direction $1_G\operatorname{Cov}(H,b_t\mid Z_t)$, or zero for a zero vector, with $B$ as in §3, measurable in $z$ alone, or empty. Allow any deterministic nonnegative integrable $\kappa(t)$ and $l(t)=\exp\int_0^t\kappa$, and write $R=l(1)$. Then
$$
 \begin{split}
 \tfrac12\langle f,(I+P_0)f\rangle
 &\le \tfrac R2\langle f,(I-P_0)f\rangle+\mathcal E(f),\\
 \mathcal E(f)
 &=\int_0^1 l(t)\Big[E\{ V_t(u_t^\top K_t u_t-\kappa(t))\}\Big]_+\,dt
       +4\beta\int_0^1 l(t)E|B|\,dt .                              \tag{7}
 \end{split}
$$
Indeed the derivative of $EV_t$ is $-E|\operatorname{Cov}(H,b_t\mid Z_t)|^2$ by the variance identity of [EL45 §1](external45.md), rescaling by $\beta$ and conditioning through the orbit. The squared norm on $G$ is at most $V_t u_t^\top K_t u_t$ by conditional Cauchy and each discarded link costs at most $4\beta V_t$. Integrate $(l EV_t)'$. At the terminal time the **original** slices are iid given $V$, giving $EV_1=\langle f,(I-P_0)f\rangle/2$. This also explains why a label-specific variance inequality alone cannot establish simplicity.

Under the polynomial projected heat and matching of [HS51 §4](static51.md), it suffices to obtain $\mathcal E(f)=o(1)$ with $R=o(mL^3/\log L)$ on the smoothed centered spatial averages there, scaled to $|f|\le1$. They would have positive limiting squared norm and one-step loss $O(\log L/(mL^3))$ if an extra invariant survived. With [CW51 (2)–(3)](combo51.md) one can instead use the smoothed bounded witnesses there and $\log^+(R/(mL))=o(V_*)$. These are separate from (1). One can take the lower-limit subsequence common to the two bounds in either test. The factor $R$ must be included when deciding whether the last term of (7) is cheap.

**Adverse test.** Take a symmetric stationary sign with correlation $x=e^{-E/m}$ and $\beta=\operatorname{atanh}x$. It has exactly the mixed factor $e^{\beta XX'}$, and the sign test gives $H\in\{-1,0,1\}$ with mass $(1-x)/2$ at zero. Here $K_t=4\beta V_t$. A bound replacing the averaged positive part in (7) by the expectation of the positive part with $l(t)=1+Mt$ and $M\asymp m$ fails even for fixed $E>0$. At $s=4\beta t\in[2,3]$, $Z_t/\sqrt t=\sqrt s H+G_1$. On a sufficiently small fixed interval about zero for this observation, $V_t>3/4$ uniformly for large $m$, by continuity of the three posterior weights as $x\to1$. This event has uniformly positive probability. Thus $V_t[(1+Mt)4\beta V_t-M]_+$ integrates in mean to at least $cM/\beta$. Using $\kappa=4\beta$ instead gives zero error in (7) with $B$ empty and $R=e^{4\beta}=((1+x)/(1-x))^2=O_E(m^2)$, admissible for the polynomial-heat simplicity test when $L/m\to\infty$. This schedule need not suffice for the heat estimate.

For $E=e^{-L^2}$, every schedule with $R=o(m e^{L^2})$ forces $\mathcal E(f)\ge1-o(1)$ by (7). Nevertheless the label $D=U$ costs at most $\log 3$ in (1) and has zero conditional response. A static independent sector added without any observation of it invalidates the terminal iid property. A vanishing-mass sector can be invisible to bounded predictions while still counting in the trace.

## 5. Uses, sources and remaining test

For $M=Cm$, $C>0$, (1) at $s=1$ and $2N/m\sim C_*\log L$ gives $\theta\le L^{-C_*/((1+\delta)C)+o(1)}$. Under the short heat assumptions of HS51, $C_*>6(1+\delta)C$ and total charge $O(\log L)$ suffice for polynomial heat. A charge $L^{\eta+o(1)}$, $0<\eta<1$, instead suffices for the [GA30.5](activation30.md) log heat scale on the appropriate sector, with the stated matching and simplicity still required for its full use. For [BP51](bridge51.md) take $(1+\delta)(1+M)-1\le T/(6a)$ at the physical period $T$. Its dyadic rate and separate order-of-limits requirements apply with (1)'s charge.

With an ordinary Gaussian input of variance $v$, trivial symmetry and a **constant label**, the reference posterior variance is $v/(1+tv)$ under every linear tilt, so (5) with $B$ empty gives $C_i=0$ for $M\ge v$. This control is sensitive to conditioning. Take the centered stationary scalar Gaussian pair of unit marginal variance with correlation $x\in(0,1)$, $\beta=x/(1-x^2)$ and trivial symmetry as in HS51 §5, and even period with $k=s=1$ in HS51. Its tilted $(U,Y)$ are jointly Gaussian with nonzero correlation. Indeed the expanded Gaussian chain has strictly positive adjacent correlations, with an additional positive Gaussian coupling to $Y$ from each end. Its precision has nonpositive off-diagonal entries on a connected graph. It is positive definite by the finite normalized mass $B_4$, so its inverse has strictly positive entries by a Neumann series after subtracting the precision from a sufficiently large scalar matrix. Reveal $U$ exactly on $|U|\le R_0$ and only $|U|$ outside, with the branch flagged. At $t=0$ the outer reference sign is uniform and its tilted conditional mean $\sigma$ given the label and $Y$ is nonzero almost surely. The contribution to $F_0-MJ_0$ is at least $(R_0^2/2-M\log 2) E_{\mathcal R}[\mathbf1_{|U|>R_0}\sigma^2]$ since the binary divergence is at most $\sigma^2\log 2$ by its even power series. The inner part contributes zero. For $R_0^2>2M\log 2$ the excess persists near zero by continuity. For example use $Z_t/\sqrt t$ tending to independent noise, conditional Gaussian densities on the two points, and domination by a constant times $1+U^2+Z_t^2$ for the two integrated terms, from the reference sign odds. Thus even this Gaussian test does not assert zero response for arbitrary labels. The corresponding Gaussian pair has $v=2x/(1-x)$ at $x=e^{-E/m}$, so fixed positive energies pass at order $m$. At $E=2\pi/L$ this bound pays order $mL$. The massless Bose gas without the zero oscillator has positive limiting scaled pressure by BP51 §3, contradicting the strict recurrence with vanishing scaled charges. A lone collapsing mode can have polynomial heat.

Independent replicated experiments with product symmetries, tilts and labels have additive information, $F_t$ and $J_t$ and subadditive response charge at common $M$. Repeating observations on one draw shares a latent variable. In (5) estimating a squared conditional mean by products requires independent completions given the *same* conditioning data under each specified law. Conditioning on all labels or sharing the private completion changes the comparison. No efficient access to Perron samples or the tilted completions is assumed.

Targeted searches for stochastic localization, posterior covariance and entropic stability found no matching default-branch code, and the first two phrases gave no open PR hit. Reused [the round 51 source map](sources51.md), EL45 and EC45. The following are method sources. Equations (2)–(5) above give the likelihood calculation used here.

* Bobby Shi, Kevin Tian and Matthew S. Zhang, [Perspectives on Stochastic Localization](https://arxiv.org/pdf/2510.04460), §3 Theorem 2, pp. 6–7, and Appendix B.1.2 Lemma 21, pp. 26–27. The endpoint sufficiency follows by a Brownian likelihood. The entropy differential in their proof uses a fixed nonnegative input test and almost sure entropic stability throughout the localization. Here the additional output likelihood contributes (3).
* Pietro Caputo, Zongchen Chen and Daniel Parisi, [Factorizations of relative entropy using stochastic localization](https://arxiv.org/pdf/2503.19419), v1 §3 Lemma 3.2, pp. 11–12, equations (3.9)–(3.10). Their discrete spin comparison controls the covariance for “all” external tilts with a deterministic envelope. The covariance estimate in Lemma 3.4 has a positive definite interaction with top eigenvalue at most $1-\delta$. Equation (5) uses a selected segment with the actual tilted weights.
* Kartik Venkat and Tsachy Weissman, [Pointwise Relations between Information and Estimation in Gaussian Noise](https://arxiv.org/pdf/1110.6654), Theorem 6, equation (40), and its proof at (144)–(147). Their finite-power feedback identity compares two observation likelihoods via their filtering drifts. The Gaussian heat calculation above uses the two different initial data and both terminal laws.

**Next obligation.** Bound the second term of (5), integrated with the positive part after averaging, at $M=O(m)$ on the matched sequence or at the BP51 rate on its own schedule. The remaining links still see all observations through the posterior normalizer. Replacing the response there by the maximum over every realized block loses the saving of (6). Neither this bound nor the separate estimate (7) at the required scales has been established. [Finite diagnostics](external52.py) · [output](EXTERNAL52.txt).
