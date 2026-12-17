# WM39. A local Maxwell limit through the cubic Wilson calibration

17 December 2026 UTC. Working derivation by lead39 with heat39 and review39, OpenAI GPT-6.3 Astra at max, fresh contexts within one family. The proof uses [OP39](odd39.md), [PC39](paths39.md) and earlier local estimates, particularly [CT34 §6](collar34.md) and **only the local part** of [H37 §§1–3](heat37.md). The cited arguments are premises pending independent review. The result would obstruct a proposed calibration. It would not establish a general massless or massive Yang–Mills theory.

## 1. The test and its exterior

Use the ordinary isotropic pure Wilson SU(2) probability measure on a four-torus with even periods, minimum period divided by $m$ tending to infinity, action $\lambda^2 H_W$ in the notation of PC39. Allow the Perron cylinder by first taking the temporal length to infinity at fixed spatial cutoff. Assume
$$
                  m^{1.499}\le\lambda=\sqrt\beta\le m^{10}.        \tag{1}
$$
For any fixed number of real colored two-form tests $f$ in an embedded $O(m)$ box with $|f_x|\le C m^{-2}$, use the scaled imaginary plaquettes $F_x^G$ of PC39 and set $X_f=\sum_x f_x\cdot F_x^G$. One common frame is required. Paths are deterministic and as in PC39. Write $P=dd^*\Delta^{-1}$ on infinite-lattice two-forms, counting adjoints, acting separately on colors. Here $d$ is the cubical exterior difference. Then
$$
       \mathbb E e^{iX_f}=\exp(-\langle f,P f\rangle/2)+o(1).       \tag{2}
$$
Use real linear combinations for joint comparisons. For a stronger, local version choose a fixed large $D$. Multiply the exponential inside the expectation by **any** complex variable $B$ of modulus at most one supported outside a box of radius $C_* Dm$ about the tests. The answer on the right acquires the factor $\mathbb E B$ and error $O(D^{-2})+o_D(1)$, uniformly over $B$. The constant $C_*$ is geometric. Choose it to enclose both roots, their incident links and every varied edge. Take the cutoff limit first. This gives averaged conditional errors, with no pointwise bound for a rare exterior.

In particular choose $f_x=m^{-2}\varphi(x/m)$ for smooth compactly supported real two-forms. The limiting covariance is
$$
 \int_{\mathbb R^4}
 \sum_a\overline{\widehat\varphi^a(p)}
 \cdot\frac{p\wedge\iota_p}{|p|^2}\widehat\psi^a(p)\,
                     \frac{d^4p}{(2\pi)^4}.                        \tag{3}
$$
Here $a$ runs over three color components and $\iota_p$ denotes interior multiplication. Indeed at momentum $p/m$ the discrete symbol tends to this projection off zero. The rescaled transforms converge by Riemann sums, with arbitrary fixed inverse-polynomial tails by summation by parts in a largest coordinate. The projection has norm one. Formula (3) also holds for reflected and shifted test lists converging in the rescaled second norm by (2). Individual root changes are allowed for radial functions of vectors obtained by applying the same scalar smearing to all three colors, by adjoining a common trunk to each path family and using PC39. These give bounded local gauge-invariant neutral readings whenever the radial functions are bounded and continuous. The convergence is of finite lists, without a rate for an arbitrary growing list.

## 2. A signed bulk error

We prove the estimate that costs order $m^3/\beta$ by absolute values in the second Ward calculation. Let $G$ be the monotone dyadic tree of [W11](signed11.md) on a box of side $O(m)$ with room for all the local patches. Constants may depend on this fixed enlargement. Put $V_e=G_z U_e G_{z'}^{-1}$ for an edge $e=(z,z')$. Write $s_x$ for the smallest dyadic side containing a fixed neighborhood of $x$ large enough for the local words. All patches have an outer margin, and the neighborhood is taken inside the grid. Take $g(s)=\sqrt{s}+s^2 m^{-1.12}$ as in PC39 (2). With logarithmic powers allowed in $\lesssim$, scaled chords of these rooted links and short words have moments $\lesssim g(s_x)$, by cancelling common prefixes. At dyadic scale $s$, the number of such sites in a ball of radius $l$ is at most $C(l^4/s+l^3)$ by counting coordinate seams.

Take arbitrary deterministic weights $|w_x|\le C/m$, bounded multiplicity, and either coefficient $b_x$ from W11.4. Thus $b$ is a smooth vector function of boundedly many local $V_e$, zero at identity, with first variation perpendicular to the varying color when all link variations there are parallel. The assertion needed is
$$
         \Big\|\sum_x w_x b_x\cdot F_x^G\Big\|_1=o(1).            \tag{4}
$$
Here $x$ includes orientation. Set $C_x=\lambda b_x$. At each $x$ take a centered good inner tree $P^x$ and scalar potential $h_x$ of radius
$$
 T\asymp m^{.9}\quad(\lambda\le m^{1.61}),\qquad
 T\asymp\min(m^{.9},\sqrt\lambda)\quad(\lambda>m^{1.61})
$$
rounded down dyadically with sufficiently small fixed prefactor. Use $d^x_{\alpha,y}$, $D^x_\alpha$, $A^x_\alpha$ of PC39, now at radius $T$. For a tail $z$ use $R_z=\operatorname{Ad}_{G_z(P_z^x)^{-1}}$, with $x$ fixed in this notation. Put
$$
 c_{x\alpha}=C_x\cdot R_x e_\alpha,\qquad
 a_y=\sum_{x,\alpha} w_x c_{x\alpha}d^x_{\alpha,y}.
$$
The product rule of PC39 (3), here with $c,a$ scaled up by $\lambda$, gives **exactly**
$$
 \sum_x w_x b_x\cdot F_x^G
 =\frac{\delta a}{\lambda}
 +\sum_{x,\alpha}\frac{w_x}{\lambda^2}
       (c_{x\alpha}\lambda A^x_\alpha+D^x_\alpha c_{x\alpha}).     \tag{5}
$$
All fields are evaluated on the same configuration. Superscript $x$ changes the deterministic geometry only.

### 2a. The first term in (5)

Here is the adaptation of H37 (8)–(10). With $K_T(y)=(1+|y|)^{-3}1_{|y|\le C T}$, the seam counts give
$$
 \sup_y(K_T*(|w|g(s)))(y)\lesssim m^{-1}(T+m^{.88})
 \lesssim m^{-.1},\qquad
 \|K_T*(|w|g(s))\|_{\ell^2}\lesssim m^{1.9}.                      \tag{6}
$$
Indeed on a ball of radius $l$ the sum of $g(s_x)$ is $\lesssim l^4+m^{.88}l^3$. Sum dyadic shells against $l^{-3}$ and use the $O(m^4)$ support. This bounds $a$ in the spatial square sum of entrywise fourth norms. It bounds the same norm using second moments for the full scaled gradient $M_{yz}=X_z a_y/\lambda$ in raw invariant derivatives, including the square sum over $z$. To see this, derivatives of $b$ on short suffixes cost $O(\sqrt{s_x})$ in aggregate. Those on the common prefix act by simultaneous conjugation and hence cost $\lesssim \sqrt m\,g(s_x)/\lambda$ in second norm. The rotations and the inner generator give this latter cost as well. Call all the latter terms long. Their combined Hilbert–Schmidt second norm is $\lesssim m^{1.9}\sqrt m/\lambda$.

In the exact square [DA33.2 and its proof](divergence33.md), the long terms in the reversed product $\mathbb E\operatorname{Tr}M^2$ thus cost $\lesssim m^{3.8}\sqrt m/\lambda$. For the short terms let $P_x'(z)$ count suffix occurrences, including the adjacent links themselves. These paths do not depend on $y$. Bound each entry by $C\sum_x |w_x| K_T(y-x)P_x'(z)$. The short-short reversed product costs at most
$$
 C\sum_{x,x'} |w_x w_{x'}|\,(K_T*P_x')(x')^2
 \lesssim \|w\|_\infty\sum_x |w_x| s_x\lesssim m^2 .
$$
Interchange $x,x'$ and use twice the product bounded by the sum of squares. The convolution square kernel is bounded by $C(1+|z|)^{-2}$ by splitting into the two near balls and dyadic exterior. Its sum on each monotone path is bounded. The one-link bracket costs $\lesssim m^{3.8}/\lambda$.

For the Hessian use the frozen calculation of [UT34H §2](tensor34-high.md). The error in replacing the final plaquette by identity costs $\lesssim m^{3.8}/\lambda$ in the square. For the transported curl, rotate each summand into its own inner frame before estimating the four-edge sum. The ordinary curl kernel has first norm at most logarithmic. Remaining face transports in that frame cost $\lesssim m^{.88}/\lambda$ by PC39 (2). Hence
$$
 \|d_U a\|_{L^2(\ell^2)}
 \lesssim \||w|g(s)\|_{\ell^2}+m^{1.9+.88}/\lambda
 \lesssim m^{1.38}+m^{2.78}/\lambda .
$$
For the first term sum $m^{-2}(m^4/s)g(s)^2$ over dyadic $s\le C m$. All estimates for the square are $o(\lambda^2)$, proving $\|\delta a/\lambda\|_2=o(1)$. Replacing the reversed product by the full squared gradient in this calculation would leave an upper estimate of order $m^{3.8}/\lambda^2$ after normalization.

### 2b. The inner residual

For $\lambda>m^{1.61}$, CT34 (8) at $T$ gives $\|A^x_\alpha\|_2\lesssim T^{-2}$. The residual sum costs $\lesssim m^3/(\lambda T^2)=o(1)$ since $\sum_x |w_x|g(s_x)\lesssim m^3$. For $\lambda\le m^{1.61}$ use H37 (5)–(7), (11) with its outer radius **equal to our $T$**. This is between fixed large multiples of $\sqrt\lambda$ and a small multiple of $\lambda^{2/3}$. Those proofs require only the embedded patches, with the auxiliary inner radius of H37 a small multiple of $\sqrt\lambda$. Put $d_0=m^{.01}$. In the inner frame,
$$
  \lambda A^x_\alpha =
   \sum_{|z-x|\le d_0} v_{xz}\,
             C^{\,x,\alpha}_z\cdot F^{P^x}_z + E^x_\alpha,\qquad
   \|E^x_\alpha\|_2\lesssim m^{-.01}.                              \tag{7}
$$
The sum may use an adjacent dyadic cutoff. The scalar Green weights and local word choices are common to all three colors, by the componentwise Green operator and the same cube expansion. The deterministic weights satisfy $|v_{xz}|\le C(1+|z-x|)^{-3}$ with bounded multiplicity. The $C_z^{\,x,\alpha}$ have the same local forms as $C_x$ in the inner tree. Indeed the outer annulus of H37 costs $\lambda T^{-2}+\lambda^{-1/3}$. The omitted local shells cost $\lesssim d_0^{-1}+\lambda^{-1/3}+T/\lambda$ by (6)–(7) there, including the real errors. The same estimates starting at radius one give $\|\lambda A^x_\alpha\|_2\lesssim1$. No statement about an action coefficient or a heat derivative is used.

Discard sites $s_x>d_0$ in this term of (5). Their cost is
$$
 \lesssim (m^3/\lambda^2)(d_0^{-1/2}+m^{-.12})=o(1),             \tag{8}
$$
by summing $g(s)/s$. The errors in (7) cost $\lesssim(m^3/\lambda^2)m^{-.01}$. To detail the remaining local reduction, enlarge the discarded set to all sites within $C d_0$ of a dyadic boundary of spacing $d_1\asymp m^{.02}$ in $G$, discarding also the edge of the patch if needed. On $s_x\le d_0$ the extra cost is $\lesssim (m^3/\lambda^2)(d_0/d_1)\sqrt{d_0}=o(1)$. Take $C$ large enough that all short inner paths after prefix cancellation stay inside this one outer cell, using the centered offset in H37 (3). The following estimates are on the remaining sites.

Transport the inner words to the outer frame at $x$. For every loop of length $O(d_1)$ in this common cell, based via its tree prefix, its scaled imaginary part equals a signed sum of $O(d_1^2)$ elementary outer colors plus error $\lesssim d_1^4/\lambda$ in any needed fixed moment. Sort by unit swaps. The quadratic product remainder is bounded by the square of the sum of chord lengths. The conjugating path of each swap differs from the outer path by another loop sortable with $O(d_1^2)$ swaps. The real part differs from one by half the squared chord. This proves the assertion also for the first-order expansion of any of the bounded smooth local words multiplied by $\lambda$, by Taylor and [H17.3](heat17.md). A transported elementary color differs from its outer version by $\lesssim d_1^2/\lambda$. For the inner words the common outer prefix is removed first. The two forms of W11.4 are rotation covariant when the test color rotates with the word and are linear in that test color. Thus after rotating the inner expression its test color is $R_x e_\alpha$. The factor $c_{x\alpha}$ in (5) contracts this color by $\sum_\alpha (R_x e_\alpha)(R_x e_\alpha)^t=I$ **before** any averaging. No random color remains in the coefficients.

Consequently the retained product in (5), summed in $\alpha$, is a deterministic cubic list of outer elementary components within $O(d_1)$, with absolute coefficient sum $\lesssim d_0 d_1^4$ per site and first-norm error $\lesssim d_0d_1^6/\lambda$. Here $\sum_z |v_{xz}|\lesssim d_0$. Apply OP39 at $\eta=0$. The sum costs
$$
 \lesssim(m^3/\lambda^2)(d_0d_1^4m^{-.62}+d_0d_1^6/\lambda)
 =o(1).
$$
This is where a centered microscopic average replaces an order-one absolute estimate at the cubic scale.

### 2c. The differentiated coefficient

At every site, including large seams, $\|D^x_\alpha c_{x\alpha}\|_2\lesssim g(s_x)$ by the same-color argument of UT34H §2, retaining PC39 (2) in its path comparisons. More explicitly, define
$$
 B_v=\sum_{y\in G_v} h_x(y)R_y .
$$
Only tails where $h_x$ is supported enter. The prefix property gives, with $e=(l,r)$ and $u=e_\alpha$,
$$
 D^x_\alpha V_e=((B_l+h_x(e)R_l)u)V_e - V_e(B_r u),\qquad
 D^x_\alpha(R_xu)=[B_xu,R_xu].                                   \tag{9}
$$
A zero multiplier requires no value of the frame outside the inner patch. In the second formula the inner path derivative commutes with its own color. The $B$ have bounded norm by path summability. In the first formula a common prefix contributes a commutator with $V_e-1$. For the remaining suffix tails, $\|R_y R_x^t-I\|_p\lesssim g(s_x)/\lambda$, since inner and outer connecting paths both reduce to this scale by centered inner offset and the outer common cell. When $s_x$ exceeds $T$ the inner path is already short enough. Resetting the bounded local words to identity and the suffix rotations to $R_x$ gives zero after pairing with $R_xu$, by the perpendicularity in (4). The term differentiating $R_xu$ is multiplied by $C_x$. These facts give the claimed bound.

Use (8) and the same extra boundary deletion as in §2b for this term, now for all $\lambda$. On the remaining sites use (9) to contract the two appearances of $u$ by summing over $\alpha$. Each generator then involves only $R_y R_x^t$. For a suffix tail expand this matrix to first order in its short loop as above. For a common prefix its multiplier already vanishes at identity, so simply replacing the matrix by $I$ costs $\lesssim d_1^2 m^{.88}/\lambda$ **after** the factor $\lambda$, using the full-box bound on the rotation. The same rule applies to the last term of (9) multiplied by $C_x$. In particular this does not replace a long prefix by a short loop. The zero-order contraction vanishes, and the remaining first-order expression is a deterministic linear list of outer colors of coefficient sum $\lesssim d_1^2$ per site. Taylor remainders cost $\lesssim d_1^4/\lambda$ in first norm by the same short-loop estimates and the bounded absolute sums of $h_x$ along paths. OP39 bounds the total by
$$
 \lesssim(m^3/\lambda^2)
 \big(d_1^2m^{-.9}+(d_1^4+d_1^2m^{.88})/\lambda\big)=o(1).
$$
This proves (4). Omitting the moving-frame terms or using a different color in the second differentiation would invalidate the first-order reduction.

## 3. Maxwell projection and the remaining cube terms

It suffices to work in a common dyadic frame containing the support and the $O(Dm)$ potential box. For (2) the choice of common root in this box is immaterial even with the exterior multiplier. Average the exponential over one simultaneous color rotation at the original root by gauge invariance there. The average is unchanged if the root is moved by a common trunk. At the new root undo the rotation average by the same invariance. PC39 permits the remaining path change at fixed $D$. This argument preserves a common list of colors. It does not rotate different components independently.

Write $h_0=d^*\Delta^{-1}f$, $l_0=d\Delta^{-1}f$ and multiply the two potentials by a common cutoff one through radius $D m$, zero beyond $2D m$, of first differences $O(1/(D m))$. For the resulting $h,l$,
$$
 \|h\|_\infty+\|l\|_\infty\le C/m,\qquad
 f=dh+d^*l+q,\qquad
 |q|\le C m^2(D m)^{-4},\qquad \langle dh,f\rangle=\langle Pf,f\rangle .
$$
Indeed the first-difference Green kernel is bounded by $C(1+|z|)^{-3}$ as in [W10](ward10.md). On the annulus the two terms without a differentiated cutoff cancel. Hence PC39 at scale $m$ (box constant allowed to depend on $D$) gives
$\|\langle q,F^G\rangle\|_2\le C D^{-2}+o_D(1)$, with absolute coefficient in front of $\|q\|_{\ell^2}$.

For $Y=\exp(itX_f)$, $0\le t\le1$, the exact action variation is
$\mathbb E BY\lambda D_h H_W=\lambda^{-1}\mathbb E B D_hY$ by W11.2. No varied raw edge occurs in $B$. For a bounded measurable multiplier the identity follows by integrating with the other links fixed. Expand the action variation and the cube identity as in W11.4. The signed terms of the two indicated types vanish by (4). To be explicit about the terms *discarded* in W11, the two real coefficients in its product formula are of the form
$$
 \lambda(\operatorname{Re}U-1)\operatorname{Im}Q
 \quad\text{or}\quad
 \lambda(\operatorname{Re}Q-1)\operatorname{Im}U
$$
where $U$ is a running product of at most three transported elementary faces and $Q$ one such face. In the product frame, for a face with scaled imaginary vector $F$,
$$
 \lambda^2(\operatorname{Re}Q-1)=-|F|^2/2-\lambda^2(1-\operatorname{Re}Q)^2/2 .
$$
This follows by $|Q|=1$. The last term has all fixed norms $O(\lambda^{-2})$. Multiplying finitely many factors, the real deviation of the product scaled by $\lambda^2$ is minus half the squared norm of the **signed sum** of these transported colors up to $O_{L^p}(\lambda^{-1})$, and its scaled imaginary part is their signed sum to the same accuracy. Each local transport differs from the common outer value by $\lesssim m^{.88}/\lambda$ in fixed norms by PC39 (2). Thus the real terms, multiplied by $\lambda^2$, are deterministic cubic lists up to $\lesssim m^{.88}/\lambda$ in first norm. By OP39 their weighted total before multiplication by $\lambda^2$ costs $\lesssim(m^3/\lambda^2)(m^{-.62}+m^{.88}/\lambda)=o(1)$. This step is necessary also for tests with only one nonzero orientation.

Finally
$$
 \lambda^{-1}D_h X_f=\langle dh,f\rangle+o_{L^1,D}(1).
$$
The direct face-insertion discrepancies have first-norm cost $\lesssim m^{-3}\sum_x g(s_x)/\lambda\lesssim m/\lambda$. The frame commutator has deterministic coefficients $\sum_{e\in G_x}h_e$ bounded at fixed $D$ by W11.2 and path length. Its pairing with $f_x F_x^G$ divided by $\lambda$ tends to zero by PC39 (or OP39). Combining gives
$$
 \frac{d}{dt}\mathbb E BY=-t\langle f,Pf\rangle\mathbb E BY
                              +O(D^{-2})+o_D(1).
$$
All errors are uniform on this interval and bounded sets of the fixed test constants. Integration proves the exterior version. Send $D$ to infinity **after** the limit to get (2). No Wilson samples or tilted boundary laws were substituted. At fixed cutoff pass to the Perron cylinder by ordinary convergence on finite supports. The uniform exterior assertion extends by bounded approximation in the exterior sigma field.

## 4. Where this applies

At the [PA37](pairs37.md) crossing on [CE37](coexist37.md) volumes, (1) holds for large $m$ by the cubic lower bound and the high endpoint, on their stated inputs. It also holds on replacing the test scale $m$ by any fixed multiple of $m\log L$, $L=n/m$, in this volume range. This is a comparison for **additional unsmoothed spacetime readings**, not a change of the noisy packet that sets the calibration. At slower growth of $\beta$ the estimates have explicit failure points. For example at $\lambda=m^{1.49}$ even the bound from the large seams in (8) does not vanish. This failure does not establish a different physical outcome.

[Finite diagnostics](critical39.py) and [log](CRITICAL39.txt) test the contractions, rate margins and failures. The earlier primary references for the Ward identities and the source distinctions in [AR30](array30.md) and H37 apply. A search of the branch record, main and open PRs under Wilson, Maxwell, plaquette Ward and singleton found related work, without a matching proof in the retrieved material. The related scaling result of Sourav Chatterjee, [A scaling limit of SU(2) lattice Yang–Mills–Higgs theory](https://arxiv.org/abs/2401.10507), abstract and model, uses a fundamental Higgs field. No theorem from that model is imported. The next tests are the lower heat bound at a logarithmic physical period, the invariant space and the late signal of the very same local law. There is no proof that these readings are part of the intended interacting continuum net.
