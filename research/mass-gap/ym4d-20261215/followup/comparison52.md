# QC52. How seldom may a posterior inequality hold?

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, comparison52. Exploratory argument from [round 51](sources51.md) at [f96f146a](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/f96f146adb2bbbb2c3506da9adfefc0f22f9f360). The posterior test below can use a **different rare set of labels for each function**. There is no price for the worst constants on the discarded labels. Near-exact direction observations are possible on a whole axis. One common frame on three axes changes the price.

## 1. A comparison uniform in the field and in how a test reweights it

Use the actual isotropic four-dimensional pure Wilson SU(2) setting of [HS51 §§1–3](static51.md), half trace, probability Haar, even spatial side $n\ge4$, raw stationary consecutive pair at its Perron normalization, stationary time first. Let $\mu=\rho_\tau$ be the law of the sum $W_\tau=\sqrt\beta(X+X')+G_\tau$, $0\le\tau<1$. We use the same labels also under $\mathcal R$, the HS51 path with both independent completions, reweighted by $K_N(X_0,Y)K_s(X_k,Y)/B_{2N}$. At either occurrence of $W_\tau$ on any edge, its law **given $Y$** is invariant under common vertex gauges. This follows by rotating every variable of the expanded path except $Y$, using equivariance and the separate invariance of the two long columns. The conditional law of a label given that occurrence and $Y$ is its specified private kernel. The result applies to any HS51 projection including vertex invariance. In [BP51](bridge51.md) use the full gauge projection.

Let $H$ be a product reference for a label $D$, and $R_x(d)>0$ its density relative to $H$ when the input has fixed vertex-gauge orbit $x$ and is Haar on it. Suppose, uniformly in $x$, that changing just coordinate $i$ changes $\log R_x$ by at most $c_i$. Coordinates can be groups of links. Set $v=\sum c_i^2/8$. Every mixture $R=\int R_x\,d\xi(x)$ has the same oscillation bounds by integrating the two multiplicative comparisons. For $Z=\log R$ we have
$$
 -v\le E_H Z\le0,\qquad
 \log E_H e^{q(Z-E_H Z)}\le q^2v\quad(q\in\mathbb R),\qquad
 H\{|Z|>v+t\}\le 2e^{-t^2/(4v)}.                              \tag{1}
$$
These are McDiarmid's bounded differences. Expose coordinates in order. Each martingale increment has conditional range of length $\le c_i$. The second derivative of its log moment is a tilted variance $\le c_i^2/4$, giving (1) by integration, iteration and $E_H e^Z=1$. At $v=0$ every row equals one. In particular
$$
 I_{\mathcal R}(D;Y)\le E_{\mathcal R_Y}D_{\rm KL}(\mathcal R_{D|Y}\Vert H)
 \le \sup_\xi \log E_H R^2\le4v .                               \tag{2}
$$
The first inequality discards the divergence of the true label marginal. This works even with arbitrary mixtures depending on $Y$, provided the orbit conditioning is Haar. It does not assume stationarity of the tilted marginal.

## 2. Exceptional components and a converse test

Write $\mu_d$ for the **stationary** posterior of $W_\tau$ given $D=d$. For each smooth bounded invariant $f$ as in HS51, suppose
$$
 \operatorname{Ent}_{\mu_d} f^2\le 2A E_{\mu_d}|\nabla f|^2+b E_{\mu_d}f^2       \tag{3}
$$
holds on some set of $H$-mass at least $p>0$. Use common $A,b,p$ but allow the set to depend on $f$. There is no assumption outside the set. Put
$$
 z=v+2\sqrt{v\log(12/p)},\qquad
 F(z)=\frac{e^{2z}}{e^{-2z}-(e^{2z}-1)^2/2}
$$
when the denominator is positive. Then **the unlabelled stationary law satisfies (3) with constants $F(z)(A,b)$**. In particular $F=1+O(z)$ near zero. This is a transfer of an inequality with no additive error when $b=0$.

Normalize $\mu f^2=1$, discarding the trivial case, and put $r=f^2$, $B(t)=t\log t-t+1$. Use the five nonnegative weights
$$
          1,\quad B(r),\quad|\nabla f|^2,\quad (r-1)_+,\quad (1-r)_+ .
$$
Their normalized reweightings of $\mu$ are gauge invariant. Omit zero weights. Each resulting label density therefore satisfies (1). Except on a set of $H$-mass at most $10p/12$, all five densities lie in $[e^{-z},e^z]$. Choose a label there also passing (3) and all the a.e. disintegrations. For each weight the posterior mean is within factors $e^{\pm2z}$ of its original mean by division by the first density. To bound the change in the centering, write $u=\mu(r-1)_+=\mu(1-r)_+$. Before division the two weighted numerators differ by at most $(e^z-e^{-z})u$. Thus
$$
 |\mu_d r-1|\le(e^{2z}-1)u,\qquad
 u\le1,\qquad u^2\le\tfrac12\mu B(r).
$$
The last inequality is Pinsker, obtained by collapsing to $\{r>1\}$ and using second derivative at least four for binary entropy divergence. Since $B(t)\le(t-1)^2$,
$$
 \operatorname{Ent}_{\mu_d} r
 =\mu_d B(r)-B(\mu_d r)
 \ge \left[e^{-2z}-(e^{2z}-1)^2/2\right]\mu B(r).
$$
Use $\mu_d r\le e^{2z}$ and the gradient comparison in (3). This proves the claim. For a variance test use $\mu f=0$ and the weights $1,f^2,|\nabla f|^2,f_+,f_-$. The same reasoning gives a denominator $e^{-2z}-(e^{2z}-1)^2/4$ since $(\mu f_+)^2\le\mu f^2/4$. An additive term $\epsilon\,\operatorname{osc}(f)^2$ in that posterior test is divided by the denominator, with oscillation on the common ambient space.

This comparison can also be read adversely. Failure of the enlarged stationary test for a single $f$ forces failure of its posterior test except on mass less than $p$. A good set specified under the stationary or tilted label law with probability $p_0$ has $H$-mass at least $p_0^2e^{-4v}$ by (1) and Cauchy. With $v\to0$, even $\log(1/p)=o(1/v)$ suffices for factor $1+o(1)$. A simultaneous selection for $h$ specified tests on a **joint** good set of mass $p$ costs $\log(12h/p)$ in place of $\log(12/p)$. Marginal successes need not intersect. For a joint field using independent label channels on independent replicas, or fresh independent frame averages of a fixed input, the conditional densities multiply, so the proxies add. For a repeated output of one draw use the original coordinates once. Repeated readings in a shared unknown frame need a new bound. At product-Haar success probability $p$ the mean number of independent reference trials to first success is $1/p$, assuming a success oracle. The argument is existential.

## 3. Two actual channels

**Weak probes in one common frame.** At every spatial link observe a unit quaternion $d_e$ independently with density $1+\lambda d_e\cdot u_e$ against probability Haar, where $u_e$ is the direction of $W_{\tau,e}$, taken as zero at zero. One can use any gauge-covariant quaternion of norm at most one. For $0<\lambda\le\lambda_0$ with absolute small $\lambda_0$,
$$
                       v\le C n^3\lambda^8 .                       \tag{4}
$$
To see this, remove edge $e=(a,b)$ from the orbit integral. On the vertex gauges the remaining factors form a positive nearest-neighbor Gibbs density. Relative to this cavity integral the full one is
$1+\lambda d_e\cdot E[g_a u_e g_b^{-1}]$.
The expectation has norm $\le C\lambda^3$ uniformly in the other labels.

Here are details of the Dobrushin comparison used for that assertion. Changing a neighbor changes a conditional one-vertex density by ratios between $((1-\lambda)/(1+\lambda))^2$ and its reciprocal, so the variation distance is at most $C_0\lambda$. Compare two Gibbs laws at different fixed values of $g_b$ by random single-site updates elsewhere, maximally coupling each update. Start with the correct marginals, which are preserved. Time-average disagreement probabilities for $T$ updates and pass to a converging subsequence as $T\to\infty$. The update equation gives
$q_j\le C_0\lambda\sum_{l\sim j}q_l$ for $j\ne b$, $q_b\le1$, since the time boundary term vanishes. These numbers bound the marginal variation distances. Iterating from $a$ costs at most $\sum_{r\ge3}(6 C_0\lambda)^r$ by the distance in the edge-deleted graph. In the unpinned law each vertex has zero mean since simultaneous negation leaves all factors unchanged. Comparing with the mixture over $g_b$ now bounds $|E[g_a\mid g_b]|$ by twice that sum. This proves the expectation bound and $\operatorname{osc}_e\log R_x\le C\lambda^4$. In contrast, bounding sensitivity before the orbit integral would lose six powers in (4).

**Strong observations along whole coordinate lines.** Fix one axis. On its $n^3$ links independently observe directions with density
$$
 k_b(d_e u_e^{-1})\propto(1+\operatorname{Re}(d_e u_e^{-1}))^b,\qquad
 b\in\mathbb N,\quad b\ge1 .
$$
Use a blank Haar draw on a zero vector. In this paragraph $b$ is a kernel parameter, separate from the defect. Each nonzero input has mean squared chordal error $6/(b+3)$. For $\rho=(b/(b+3))^n$ sufficiently small one has
$$
                         v\le C n^2\rho^2 .                        \tag{5}
$$
One may include all three axes with a factor three **if each axis first uses a fresh independent Haar vertex frame**, obtained by private randomization at $W_\tau$. Each frame rotates that entire axis, preserving its winding loops. A single axis needs no added frame.

In detail, the normalized convolution eigenvalues of $k_b$ in irreducible dimension $j+1$ are
$$
 c_j=\prod_{i=0}^{j-1}\frac{b-i}{b+3+i}\quad(0\le j\le b),\qquad c_j=0\quad(j>b).
$$
Indeed the SU(2) character is $\sin((j+1)\theta)/\sin\theta$ and the angle weight is proportional to $\sin^2\theta$. The coefficient before dimension division is the ratio of $\binom{2b}{b-j}-\binom{2b}{b-j-2}$ to the same difference at zero, by the cosine expansion. This also proves the error formula from $c_1$. Integrating vertex gauges along a line of length $n$ gives the $n$-fold convolution evaluated at the discrepancy between observed and true ordered products, with a Haar conjugation average of the true product. This follows by changing variables at successive internal vertices, using centrality, then integrating the remaining root gauge. A blank makes the line density one. Otherwise its difference from one is at most $\sum_{j\ge1}(j+1)^2\rho^j\le C\rho$ by character orthogonality and the trace bound. Lines of one axis are vertex-disjoint. Group each whole line into one coordinate in (1). This proves (5). At $b=\lfloor2n/\log n\rfloor$, $\rho=(1+o(1))n^{-3/2}$ and $v=O(n^{-1})$. A direct product of the linewise worst ratios would allow an exponential in $\sqrt n$.

## 4. What fails in one strong common frame

At $\tau=0$, $1\le\beta=o(b)$, use the strong kernel on **all** links in a single frame. Let $\mathcal O$ be the common vertex-gauge orbit of the actual private sum. On the HS51 tilt,
$$
                I_{\mathcal R}(D;\mathcal O)
                   \ \ge\ c n^3\log(b/\beta)                       \tag{6}
$$
for sufficiently large $n,b/\beta$. This does **not** lower-bound $I_{\mathcal R}(D;Y)$. It rules out using a small price uniform over all orbit information in this regime.

Use the disjoint grid of $J=\lfloor n/4\rfloor^3$ squares of [LB51 §§2–3](labels51.md), with one fixed selected link per square. Condition on the integer slices and $W_1$. At least $3J/4$ squares have $|W_{1,e}|\le C\sqrt\beta$ on all four links with probability at least $1-e^{-cJ}$. As there, condition further on the extra Perron slice and the nonselected private links. The selected private links are independent spherical exponential tilts of field norm $\le C'\beta$ on these regular squares. For each regular square the conjugacy angle of the product of the four normalized sums has conditional density $\le C''\sqrt\beta$, including near antipodal sums, by [FC52 §4](forest52.md). Thus the conditional joint differential entropy of those angles is at least $-\#\mathrm{regular}\,\log(C''\sqrt\beta)$.

The corresponding product of the four labels predicts each angle with mean squared error $\le C/b$, by the chordal error, telescoping, and comparison to spherical distance. This holds at every conditioning value before the label noise. Subtracting the entropy upper of the errors (Gaussian maximal entropy, subadditivity) gives a conditional information of at least $\#\mathrm{regular}\,(\tfrac12\log(b/\beta)-C)$. The angles are orbit functions. To justify the conditioning in an **unconditional** lower bound, replace $D$ first by the entire list of observed product angles. Its distribution given the field and all auxiliary variables depends only on $\mathcal O$ by equivariance of the link noises. The chain rule therefore bounds the average conditional information by the original orbit information. The choice of regular subset is made using the conditioning variables. This proves (6). The proof works with any integer-slice-only reweighting as in LB51.


## 5. Thresholds and adverse controls

At fixed physical $t,L$, $n=L/a$ on the logarithmic schedule $\beta=O(\log(1/a))$, $\lambda^2=\beta a/t$ in (4) gives $v=O(L^3\beta^4 a/t^4)$, tending to zero. For (5) at the displayed $b$, any $\log(1/p)=o(n)$ works. If for **each** invariant HS51 test the posterior bound (3) holds with zero defect, $A/(1-\tau)\le t/(6a)$ and $v\log(12/p)\to0$ on the relevant refining cubes, §2 gives the unlabelled HS51 input with $A_0/(1-\tau)\le(1+o(1))t/(6a)$. Thus BP51 (1) has the same limiting strict contraction with zero charge. With a defect carry $F(z)b$ at that same volume and time. Retain BP51's initial estimate and ordered limits separately for the seed or the pressure, together with their external construction and identification hypotheses. No conversion of the MC35 coupling into logarithmic running is used. The probability of success for (3) has **not** been shown. Equation (2) alone never pays for a bad gradient constant.

The logarithm in §2 has a real threshold. In a comparison, use $J$ vertex-disjoint plaquettes with equal prior on the two orbits with all true plaquette products $+1$ or all $-1$. Use the weak channel there and blank elsewhere. The two densities are
$\prod_{j=1}^J(1\pm r Z_j)$, $r=\lambda^4/64$, $Z_j$ the real part of the observed plaquette product. This is the four-step convolution of the lone nonconstant character, of eigenvalue $\lambda/4$. Under $H$ the $Z_j$ are independent Haar real parts. Put $J=k^3$, $r=k^{-2}$ for large even $k$, so $Jr^2=1/k$. Condition on $\sum\operatorname{sgn}Z_j=k^2$. Its reference probability has log $-k/2+O(\log k)$ by the binomial formula and Stirling. On this event the log likelihood ratio tends in probability to $2E_H|Z_1|>0$. Indeed its linear term is $2r\sum Z_j$ with that conditional mean and variance $O(Jr^2)$, and its uniform remainder is $O(Jr^3)$. The posterior variance of the sign differs by a fixed factor from its prior value on almost all of this rare event. This is a sharpness test for transferring moments via small distortion, outside Wilson dynamics.

For a fixed-mass hidden sign with two stationary atoms and transition $hI+(1-h)\Pi_1$, $h=\exp(-a e^{-L^2})$, the near-invariant persists. For the sign crossing of [TN51 §4](tensor51.md) at zero noise, a smooth function locally constant with different values at the separated atoms has zero gradient there. A small-oscillation-error variance estimate fails on that function. Thus the rare-label comparison cannot certify simplicity from such components. A disappearing stationary weight can evade a weak variance bound and still contribute thermally. The zero-mode-removed massless gas of [BP51 §3](bridge51.md) has strictly positive constant scaled limiting pressure, incompatible with iteration of the strict zero-charge recurrence. These controls are comparisons. Neither replaces Wilson matching.

## 6. Extension to the actual Gaussian direction label of FC52

The rare-success argument also applies to [FC52 (1)](forest52.md) with uniform strength $s\to0$. Here $M=3n^3$, $H$ is product of the laws of $G+\sqrt s\,U$ for independent standard four-normal $G$ and Haar unit $U$. A sufficient regime for transfer with factor $1+o(1)$ is
$$
 s^4 M\log(12/p)\to0,\qquad
 \log(12/p)=o(M^{1/3}),\qquad s\log(M/p)\to0.                    \tag{7}
$$
In particular at $s=\beta a/t$, fixed $L,t$ and logarithmic running, $\log(12/p)=o(1/(a\log^4(1/a)))$ suffices. Use the fresh gauge average of FC52. Only the stationary posterior is used for transfer.

Here are details for unbounded outputs. Write $d=(d_e)$ for the Gaussian labels and $t_e=\sqrt s\,|d_e|$. Work on the convex set
$$
       \mathcal G=\{\max t_e\le c,\ \sum_e|d_e|^6\le C M\}
$$
for absolute small $c$ and large $C$. Its complement has $H$-mass $\delta\le C M e^{-c'/s}+C e^{-c'M^{1/3}}$, also its mass under every orbit density. Indeed the radii are independent with unchanged laws at every input. With probability at least $1-Ce^{-u}$ their decreasing rearrangement obeys $|d|_{(j)}^2\le C_1(\log(e M/j)+u/j)$ for all $j$, by the Gaussian tail and a union bound over subsets of size $j$. Cube and sum with $u=M^{1/3}$, and apply the single-coordinate bound for the maximum.

On $\mathcal G$, $\log R_x$ has squared Euclidean Lipschitz constant at most $C s^4 M$. To see this, the cavity factors in §3 now read $\exp(\sqrt s\,d_e\cdot g_a u_e g_b^{-1})$ up to radial divisors. Remove the target edge $e=(a,b)$ and pin $g_b$. We first compare the law of $g_a$ in this cavity to Haar.

For any subgraph and any fixed pins, let $D_i$ bound the maximum variation of the marginal at unpinned $i$ from Haar. Restore the incident edges at $i$ successively. At a restoration $(i,j)$ the conditional expectation of the factor given $g_i$ differs from its single-Haar integral by at most $C t_{ij}D_j$ in the smaller graph with $i$ added to the pins, by subtracting one from the factor. Use $D_j=1$ for a pin. The single-Haar integral is independent of $g_i$ and bounded below. Normalizing the tilt thus changes the marginal at $i$ in variation by at most $C' t_{ij} D_j$. Iteration terminates since each call adds a pin. Accordingly the cavity bound at $a$ is a sum of products along paths ending at $b$ or at an already visited vertex. The first step of a return cannot be retraced immediately because the restored edge is absent during the recursive call. Every contributing length is at least three, by deletion of $e$ and the girth. Hence the bound is at most $C$ times the sum over three-edge initial walks from $a$ of the products of their $t_l$, summing longer tails geometrically for small $c$.

After restoring $e$, the derivative in $d_e$ of the log density relative to $H$ is $\sqrt s$ times the difference between the tilted mean direction and the corresponding tilted single-Haar mean. Given $g_b$, the cavity error just proved controls this difference up to an absolute factor by bounded tilting. Squaring and summing gives $C s\sum_l t_l^6$ by the arithmetic-geometric mean inequality and bounded multiplicity of the three-edge walks. This proves the Lipschitz assertion by convexity of the set. Mixtures inherit it by integration of ratios.

Extend $Z=\log R$ from $\mathcal G$ to the whole space with the same Lipschitz constant $K$ by the infimum of $Z(y)+K|d-y|$ over $y\in\mathcal G$. Its extension $F$ satisfies $\log E_H e^{q(F-E_H F)}\le C q^2 K^2$. Indeed use the Gaussian log-Sobolev inequality on $G$ and on a separate independent four-normal per link generating $U$ by normalization. For a function of $d$ the latter derivative costs at most $s E|G|^{-2}=s/2$ times its squared gradient after radius integration. Cutting off near zero costs $O(\epsilon^2)$ per four-normal at fixed volume by the ball volume, first for bounded smooth functions. Tensorizing gives constant $1+s/2$ on $H$. Apply to $e^{qF/2}$ and integrate the derivative of $q^{-1}\log E_H e^{qF}$ from zero, using truncation and smoothing of Lipschitz functions. Gaussian tails justify removal. Since $E_H[e^F\mathbf1_{\mathcal G}]=1-\delta$, one has $E_H F\ge\log(1-\delta)-C K^2$. Conditional Jensen gives $E_H[F\mid\mathcal G]\le0$, hence $E_H F\le C K\sqrt{\delta/(1-\delta)}$ by the variance bound. Therefore except on $\mathcal G^c$ and a further set of mass at most $p/10$ per weight, $|Z|\le C(\delta+K^2+K\sqrt{\log(20/p)})=o(1)$ under (7). Since $\delta=o(p)$, the five-weight selection in §2 follows with this new bound. For success probability $p_0$ under an actual orbit mixture, the reference probability is at least $(p_0-\delta)_+^2\exp(-O(K^2+K\sqrt\delta))$ by Cauchy on $\mathcal G$ and the second exponential moment of $F$. No posterior success estimate is assumed in deriving this concentration.

## Primary proof readings and scope

Reused [the prior OpenAI record](reading-openai.md), [EL45 §3](external45.md) on small-precision directional information, [TN51](tensor51.md) and [LB51](labels51.md). EL45 bounds a different observation under the original pair law. Here (1) allows every positive invariant reweighting of one occurrence. A targeted main code search for “Wilson entropy factorization”, “Wilson stochastic localization”, “Wilson information label” returned no matches. The open PR search “Wilson information” returned #10124 and #10172. A literature screen on bounded differences, localization and Gibbs comparison informed the finite coupling proof above (Dobrushin, see also [Dror Weitz's block coupling](https://web.stanford.edu/~montanar/TEACHING/Stat375/papers/weitz1.pdf#page=17)). No infinite-volume comparison theorem is needed.

The following are new targeted readings of **OpenAI's original LaTeX** at d8a83e95. The arguments here reconstruct probability estimates from scratch. None imports a modular flat, an arithmetic assertion or a theorem about the Riemann hypothesis.

* [Euclidean, 161–201][eu] copies a leg in the convex hull without charge. In the repeated segment argument it subtracts the overlap before dividing by the number of copies. [Arithmetic, 2381–2447][ar] kills inconsistent tuples with shared random signs, then uses independent samples of the tensor power with count proportional to $\gamma^{-2b}$. It pays each test's own support width before taking a product and invoking separation for one averaged functional. Our (1) treats the five reweightings on one label field, with no permission to regard copies as independent.
* [Adelic, 16326–16430][ad] fixes a common sample across dyadic replica counts, selects a point of support with infinitely many successes by decreasing unions, and recovers finite cylinders before calibration. The quantifier in §2 is deliberately weaker. A test can be fixed first because we return to an unlabelled inequality before using it on the path.
* [Simultaneous, 11797–11859][si] counts jet heights on a set meeting dilation orbits at most once. A meet with the old height gives the exact increment before telescoping. [Dedekind application, 11227–11282][de] splits through degree $2k$, pays $n\exp(O(k\log m))$ branch multiplicity and passes to a module quotient to get commuting actions. The class of a letter can vanish while its action survives. Here one axis may be integrated exactly, yet the same raw directions used together in one frame create plaquette observations. No cost for three independent frames is assigned to that experiment.

[eu]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L161-L201
[ar]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2381-L2447
[ad]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L16326-L16430
[si]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L11797-L11859
[de]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11227-L11282

[Finite diagnostics](comparison52.py) · [output](COMPARISON52.txt). Exact rational and elementary rounded controls only. No Monte Carlo, independent review, formal certificate or claim of a physical gap. The next test is an actual lower bound on the success mass of (3) for each normalized invariant function, including rare phase separators, at the stated common constant.
