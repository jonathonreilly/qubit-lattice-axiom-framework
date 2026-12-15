# The low signal part of the shifted Wilson cost

OpenAI Codex lead with the adversarial reader and shift worker. This gives a dynamical bound for an interval of observation strengths, including a comparison that is sharp for a flat reference. It does not bound the whole interval needed for the gap. Use the isotropic circle of [blocks8](blocks8.md), $N=n^3$, $n\ge 16$ even, $m\ge 4$, $\beta\ge1$, $\log\beta\le 2mN$. All constants below are absolute. Logs are natural.

## A continuous experiment with exact endpoints

On one time crossing let $x$ be a spatial link and $u$ its neighbor transported back by the two temporal links. Use quaternion coordinates. Put $V_e=(x+u)/2$ for every spatial link at that crossing. Observe $Y_e=\sqrt t\,V_e+\xi_e$ with independent standard four-dimensional Gaussian noises. Use both the crossing from 0 to 1 and the opposite crossing from $m$ to $m+1$, with the same orientation and independent noises conditional on the original fields. Denote the affinity with translation of the second array by $g$ by $A_t(g)$.

At $t=4\beta$ we have the **exact equality**
$$
 A_{4\beta}(g)=\phi(g)=\operatorname{Tr}(T^{2m}U_g)/M_{2m}.
$$
Indeed split each crossing weight by
$$
 e^{-\beta|x-u|^2/2}
  =(2\beta/\pi)^2\int e^{-\beta|x-w|^2} e^{-\beta|u-w|^2}\,dw .
$$
Given $x,u$, $2\sqrt\beta\,w$ has exactly the stated law. In the ordinary transfer write $T=C C^*$, using these square-root Gaussian factors with the integration constants split equally, the spatial half weights on the outer variables and gauge averaging. More explicitly, the ungauged half operator $C_1$ from the auxiliary space to the slice intertwines gauge actions by invariance of the norm. With $P$ the slice gauge average, $C=P C_1$ including the scalar top normalization gives $T$. In the physical split the gauge average from temporal links sits on the right half only, so the actual crossing insertions initially use $C_1$ on the left and $C_1^*P$ on the right. Both long arcs already contain $T^{m-1}$ with $PT=T=TP$. Thus one can insert the missing projections at the ends of the arcs without changing the joint density. In $w$ coordinates it is
$$
           (C^*T^{m-1}C)(w,w')^2/M_{2m}.
$$
The kernel is nonnegative, the factors commute with translations between the respective spaces, and gluing proves the equality. At $t=0$ the affinity is one.

Write $V$ for the full two-array signal and $P,Q$ for its unshifted and shifted laws. At strength $t$ let $\pi_t$ be the **normalized** geometric mean of the two output densities and $b_P,b_Q$ the conditional means of the signal under their respective experiments at that same output. Then
$$
 -\log\phi(g)=\frac18\int_0^{4\beta}
              \mathbb E_{\pi_t}\|b_P-b_Q\|^2\,dt .                \tag{N8.1}
$$
To verify, rescale by $1/\sqrt t$ and use variance parameter $v=1/t$. Both densities solve the heat equation with coefficient $1/2$. Differentiating the affinity and integrating by parts gives its derivative in $v$ as one eighth the integral of the geometric mean times the squared difference of the log gradients. Those gradients differ by $(b_P-b_Q)/v$ by differentiating the Gaussian likelihood. Bounded signals at finite size justify differentiation and integration by Gaussian tails, and convergence at zero strength follows by dominated convergence. The resulting identity holds up to any intermediate strength as well.

## A bound uniform in the displacement

For sufficiently small absolute $t_*>0$ and $0<t\le t_*$,
$$
 1-A_t(g)\le C N\left[t^2/\beta^2+(C_1 t)^n\right].             \tag{N8.2}
$$
For the different experiment observing the two spatial slices directly, $V_e=x$, the bound holds with **$t^4$ instead of $t^2$**. Its endpoint at infinite strength is $\phi(g)$ by the ordinary two-slice identity and approximate Gaussian identity on finite measures (finite continuity partitions give the upper bound, data processing the lower). There is no claim that the two experiments have equal affinity at intermediate strengths.

For example on each fixed shape, with $\beta=O(\log n)$, the accumulated cost in (N8.1) up to $t=o(\beta/n^{3/2})$ vanishes. For direct slices the range is $t=o(\sqrt\beta/n^{3/4})$. More generally whenever the right side of (N8.2) is below $1/2$, twice that side bounds the integrated log cost up to that strength. The bounds include observation of **all** links. Repeating the observation $h$ times with independent noises on the same signal simply replaces $t$ by $ht$ by orthogonally separating the sample mean. Using independent circles multiplies the log cost by $h$ instead.

### Step 1. A comparison with independent erasures

For a single link let $K_t$ denote the Gaussian observation channel on the closed unit ball in $\mathbb R^4$. We claim that for $s=1/2$, $0<t\le u=s/2$, any two input laws $P,Q$ satisfy
$$
 D(PK_t\Vert QK_t)\le C_0 t\,D(PK_s\Vert QK_s).                 \tag{N8.3}
$$
Here $D$ is relative entropy. We include an elementary proof. Translate all inputs by minus the mean under $Q$, so their norms are at most two. Against standard Gaussian $\gamma$, let $f_r,g_r$ be the resulting output densities. Jensen gives $g_t\ge e^{-2t}$, hence the left side is bounded by $e^{2t}\|f_t-g_t\|_2^2$. The squared norm at $t$ is at most $t/u$ times the squared norm at $u$. Indeed expanding the Gaussian likelihood inner product $\exp(r z\cdot z')$ gives
$$
 \|f_r-g_r\|_2^2=\sum_{d\ge1}\frac{r^d}{d!}
            \left\|\int z^{\otimes d}\,d(P-Q)(z)\right\|^2
$$
in the translated coordinates, with no constant term.

Obtain strength $u$ from $s$ by multiplying the observation by $\rho=\sqrt{u/s}$ and adding noise of variance $1-\rho^2$. Write $L(a,y)$ for this kernel density against $\gamma(dy)$. By Cauchy–Schwarz,
$$
 \|f_u-g_u\|_2^2
 \le \int\frac{(f_s-g_s)^2}{f_s+g_s}\,d\gamma
       \int (f_s+g_s)(a)\|L(a,\cdot)\|_2^2\,d\gamma(a).
$$
The first factor is at most twice the squared distance of square roots, hence at most $2D(PK_s\Vert QK_s)$. The second is at most $2(1-\rho^2)^{-4}\exp(4s\rho^2/(1-\rho^2))$ by completing the square. Indeed the kernel norm squared is $(1-\rho^4)^{-2}\exp(\rho^2|a|^2/(1+\rho^2))$. Thus one may take $C_0=4e^{2u}(1-\rho^2)^{-4}\exp(4s\rho^2/(1-\rho^2))/u$.

Replace each link channel in turn by a flagged erasure retaining the $K_s$ observation with independent probability $p=C_0t\le1$. The divergence can only increase. Condition on all other outputs, whose joint laws are unchanged by the replacement. For their resulting two conditional input laws (N8.3) compares the conditional divergences, then use the chain rule. No independence of the input links is needed. This is the erasure comparison method of [Polyanskiy and Wu, §6, Propositions 14–16](https://arxiv.org/pdf/1508.06025), with the retained channel still noisy. A joint covariance bound by one on the whole array would be unjustified.

### Step 2. Pay only for connected components

Use as reference $Q$ independent uniform vertex gauges of the all-identity spatial field on each array. For the true signal law $P$ one can insert the same random gauges without changing its law by Wilson gauge invariance, independent at the two centers. By convexity of divergence, first fix the underlying signal arrays, retaining the random gauges. Conditional on retained edges the output laws then factor over connected components, so their divergences add. Only at the end average the estimates over the original Wilson field. This avoids requiring conditional Wilson plaquette estimates given a rare translated prefix.

On a component with $k<n$ edges, gauge the actual $x$ to identity on a spanning tree. Every remaining edge closes a walk of length at most $k$ that lifts to a closed walk on the spatial cover. Sort steps by axis and cancel inverse pairs, using at most $k^2$ elementary plaquette exchanges. Each changes the holonomy by a conjugate of a plaquette or inverse, so the class angle is at most the sum of the corresponding angles. Orientations and repeated faces cost nothing beyond their count.

In these frames write $V_e=1+\Delta_e$, $B=\sum_e|\Delta_e|^2$, and $D_r=\sum_e|\operatorname{Re}\Delta_e|^2$. The product Gaussian channel at strength $s$ on the component after averaging gauges has divergence against the flat reference at most
$$
                              C(B^2+D_r).
$$
To see this, generate the gauge change by first applying a common Haar conjugation then independent vertex gauges. Condition on the latter in both laws, retaining the common conjugation in the first. Apply the inverse vertex gauges to the outputs and center at the identity signal. The true distribution is now a Gaussian mixture with shifts of squared norm $s B$ and mean of squared norm $s D_r$, since conjugation averages imaginary quaternions to zero. When $B\le1$, its chi-squared divergence is bounded by $sD_r+e^s s^2 B^2/2$ by the exponential inner product above. When $B>1$, convexity bounds relative entropy by $sB/2$. This proves the bound in both ranges. For unit signals $D_r\le B^2/4$.

The [single-face estimate](slab.md) extended to rectangles as in [bin7](bin7.md) gives $\mathbb E\theta_f^4\le C/\beta^2$ by $\theta^2\le(\pi^2/2)(1-\cos\theta)$. Consequently in these frames each $\|x_e-1\|_{L^4}\le Ck^2/\sqrt\beta$. The transported $u$ differs from $x$ by a temporal face angle, giving the same bound for $u-1$. Its real part relative to identity also obeys the unit-vector quadratic identity. Thus in both experiments $\mathbb E(B^2+D_r)\le C k^{10}/\beta^2$. In the direct experiment all forests cost **zero**, since the tree gauge makes every retained edge identity. A cycle needs at least four edges. For $k\ge n$ use the crude $2sk$ bound by revealing identical gauges in the comparison.

There are at most $2N\,6^{2k}$ possible connected $k$-edge sets by traversing every edge twice. Each is retained with probability $p^k$. Sum for $36p\le1/2$. For direct slices this gives the reference divergence bound $C N[t^4/\beta^2+(72p)^n]$, using $k\le 2^k$ in the tail. 
### Step 3. The radial term

The same fourth-power bound applies if instead we use the normalized crossing signal $\widehat V=V/|V|$. Its law is gauge invariant, it is a unit link and $|\widehat V-x|\le 2|V-x|$ controls its fourth moment in the same tree frames. Zero denominators are null. The forest argument still applies to the unit signals after changing the tree gauge to use those signals. For cycles use the original tree frames.

A direct erasure comparison for $V$ loses a power on isolated edges. Instead compare $V$ to $\widehat V$ by exploiting the even torus. Fix both arrays and apply independent random vertex gauges. Condition on the gauges on the odd sublattice. Each even vertex now controls its own disjoint star of six edges. In the concatenated Euclidean star coordinates both random signals have mean zero after the remaining Haar rotation, norms at most $\sqrt6$, and coupled squared difference $d^2=\sum_{e\in{\rm star}}(1-|V_e|)^2$. Against standard Gaussian the second output density is at least $e^{-3t}$ by Jensen. The tensor series in Step 1 starts at degree two here. Telescoping the tensor factors bounds the norm of the degree-$l$ moment difference by $l\,6^{(l-1)/2}d$. Thus relative entropy of the star outputs is at most
$$
 e^{3t}\sum_{l\ge2}\frac{t^l l^2 6^{l-1}}{l!} d^2\le C t^2 d^2 .
$$
Use conditional independence of the stars, then average by convexity. Since $1-|V_e|\le 1-|V_e|^2=(1-x\cdot u)/2$, the total cost is at most $CNt^2/\beta^2$. Finally the distance of square roots is bounded by square root of relative entropy, and the flat reference is invariant under shifting the second array independently. Apply the triangle inequality via the normalized signals and this reference to obtain (N8.2).

### Why the extensive flat comparison cannot close the gap

Both low powers are necessary in a bound on divergence **to the flat reference**, in the sense that the direct and crossing divergences are at least $cNt^4/\beta^2$ and $cNt^2/\beta^2$ respectively, for $0<t\le t_*$. This does not lower-bound the cost of a translation.

Indeed every plaquette satisfies $\mathbb E(1-\operatorname{Re} U_f)\ge c/\beta$ with half-trace convention. Condition on all but one link. Its density is proportional to $\exp(b\cdot x)$ with $|b|\le6\beta$, so its maximal mean component increases with $|b|$ by the variance derivative. At $6\beta$ use the angle density proportional to $e^{-6\beta(1-\cos\theta)}\sin^2\theta$. The normalizing integral is at most $C\beta^{-3/2}$ and the interval $[1/(2\sqrt\beta),1/\sqrt\beta]$ contributes at least $c\beta^{-5/2}$ to the unnormalized defect.

For the crossing use $\cos$ of the first coordinate of each output. Its expectation at radius $r$ is $e^{-1/2}\mathbb E\cos(\sqrt t r\, U_1)$, with $U$ uniform on the sphere. Its excess over the unit-radius value is at least $c t (1-r^2)$ for $t\le1$ by $\sin z\ge z/2$ for $0\le z\le1$. Use a matching of at least $cN$ edges. For direct slices use the half trace around each of at least $cN$ vertex-disjoint plaquettes of the normalized observations $Y_e/|Y_e|$. Conditional mean direction equals $a(t)x_e$ where $a(t)\ge e^{-t/2}\sqrt t\,\mathbb E|\xi|/4$ by pairing opposite Gaussian directions and using $\sinh z\ge z$ for $z\ge0$. Thus the mean defect relative to flat is at least $ct^2/\beta$ by multilinearity. In either case these bounded statistics are independent under the flat reference. Divergence dominates the sum of marginal divergences by the product chain rule, and each is bounded below by half the squared difference of means by Pinsker. This proves the two assertions.

The [checks](noise8.py) attack the moment identity, radial effect and interpolation constant. The open task is to bound the remaining integral of (N8.1) from intermediate strength up to $4\beta$ under the **translated geometric mean**, where the common radial marginal may cancel. At typical logarithmic couplings the proven low-strength range with small total cost shrinks in the continuum limit. Bounding each law separately against a flat field at fixed strength already incurs an extensive divergence, far above the logarithmic allowance in [aligned7](aligned7.md).

## Source connections and limits of the transfer

The [OpenAI record](reading-openai.md) gives the pinned December 11 and 14 texts and the November Euclidean price theorem. We revisited that theorem, the two-error rank proof and abelian cut formula, adelic A.1 and simultaneous comparison §2, and the Dedekind digit and product-formula steps at the linked lines. In particular, the cut rank is computed before noise, and compatibility in the simultaneous proof is obtained by a common extraction of local laws with preserved place weights. No compatible family over number fields with controlled height is available here. We also read [the activation theorem and its local comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5813-L6175). At differentiability points it charges near-optimal sector occurrences including a binomial position allowance. The concrete adaptation in (N8.3) uses actual tensor degrees of noisy likelihoods, and in Step 2 charges positions of retained edges explicitly. It avoids any arithmetic rank assumption. The common-origin index in [the Poisson expansion](crossing8.md) is another weighted instance. Neither simply counting support nor freely multiplying independent records preserves this experiment.

Separately, [Alpöge's November outline](https://alpo.ge/remark.pdf) pp. 1 and 4, especially 8–10, 12, 14–16, distinguishes multiplicity through iterated theta lifts from a seesaw giving a common period and the additional cost of averaging characters. Here [the neutral projection](center8.md) keeps a common period and averages characters before each displacement is dropped. There is no automorphic divisibility claim. For the December Alpöge–Anonymous–Claude work we reused [the separate source record](reading-alpoge.md), rechecking M40988 w155627 and w873176, M29208 w238839, M71675, M62381 w525077 and especially M98999 w979540 via the unofficial Deicyde mirror pinned there. In the latter, the shifted argument and omitted tail incur separate errors with constants $24\log4$ and $12\log4$ times the scale tolerance. The Wilson analogue of keeping the losses separate here is the erasure comparison for unit signals followed by the independent radial estimate, both proved directly. The December arithmetic inputs and archive have not been independently checked here.
