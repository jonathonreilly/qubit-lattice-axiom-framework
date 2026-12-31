# PH316. A shared Wilson comparison after integrating a positive fraction of the links

31 December 2026 UTC. Same-lineage working argument and [finite controls](phase316.py). Use [SW316](switch316.md) §§1–4. The improvement from local integration is exponentially large. A further exponential loss persists for **every** linear combination of the two densities in the coordinates below, including the influence of their ratio. This is a bound on a class of comparisons, without a physical gap conclusion.

## 1. Exact blocking

Use even $b\ge4$, even $s\ge6$, $V=2bs^3$, $z=x+iy$, $0<y_0\le|y|\le Y$ fixed and $x$ sufficiently large. Write the sites as two copies of $(\mathbf r,t)$ with $0\le t<b$. At $t=b-1$ the time arrows land at time zero in the same copy for $A$ and the other copy for $C$. Identify the four positive link variables by their **source** and direction in the two descriptions. The action $S_L$ uses the target and resulting faces of sewing $L\in\{A,C\}$. Thus $L(z)=\int e^{-z S_L}\,dU$ under probability product Haar.

Take $I$ and $B$ to be direction-1 links for which $(r_2,r_3,t)$ are respectively all even and all odd. Each set has $V/8$ links and no face meets two members of their union, including across the seam. For the remaining coordinates $v=U_{I^c}$ let
$$
 g_L(v)=\int e^{-zS_L}\,dU_I,\qquad M_L=\int |g_L(v)|\,dv .
$$
There are constants $c,C_0>0$ depending only on the fixed frequency window such that
$$
 e^{-C_0 V/x^2}\le {M_L\over L(x)}\le e^{-c V/x^2},
 \qquad {|L(z)|\over M_L}\le e^{-c V/x^2}.                         \tag{1}
$$

Indeed write the incident cost at link $i$ as $6-a_i u_i$ as in SW316 §3. With the other links fixed the conditional phase modulus is
$$
 d_i=\left|E_x\exp(-iyh_i/x)\right|,\qquad h_i=xa_i(1-u_i).
$$
For $xa_i\le1$ we have $0\le h_i\le2$. Otherwise the density in SW316 §3 has normalizing integral bounded below by its integral on $[1/4,1/2]$, and the second moment numerator bounded by $\sqrt 2\int_0^\infty e^{-h}h^{5/2}\,dh$. Hence $d_i\ge 1-C_Y/x^2$ by the real part. For $a_i\ge3$, $d_i\le e^{-c/x^2}$ by the two separated intervals there.

Let $P_{L,x}$ be the ordinary real Gibbs probability. The law with density $|g_L|/M_L$ is the $v$ marginal of the full law
$$
 dQ_L={D_I\,dP_{L,x}\over E_{L,x}D_I},\qquad
 D_H=\prod_{i\in H} d_i,\qquad E_{L,x}D_I=M_L/L(x).
$$
For either $H=I,B$ the probability of fewer than half good staples $a_i\ge3$ is at most $e^{-c_1 xV}$ under $P_{L,x}$ by SW316 §3, hence at most $e^{-c_1 xV/2}$ under $Q_L$ by the product lower bound. This gives both bounds on $M_L/L(x)$. Also $|L(z)|/M_L\le E_{Q_L}D_B$ by integrating $I\cup B$ before taking the modulus. This proves (1), absorbing the exceptional terms by decreasing $c$ as in SW316.

## 2. Can the two complex densities cancel before sampling?

Uniformly over $\alpha,\gamma\in\mathbb C$,
$$
 \int|\alpha g_A+\gamma g_C|\,dv
 \ \ge\ (1-\epsilon_x)(|\alpha|M_A+|\gamma|M_C),
 \qquad \epsilon_x=O((\log x/x)^{3/5}).                              \tag{2}
$$

The seam provides a common test. From (1) and the Haar ball lower bound in SW316,
$$
 Q_L\{S_L>u\}\le\min(1,\exp(C_1 V\log x-xu)).
$$
Integrating this tail gives $E_{Q_L}S_L/V=O(\log x/x)$. The weight $D_I$ is gauge invariant for its own sewing since each staple length is invariant. It is translation invariant under shifts by two in every coordinate for $A$ within either periodic component, with identical laws in both components. In particular the expected cost of **each** direction-2/time seam face of $A$ under $Q_A$ is $O(\log x/x)$ by translation to its parity class of positive density in the volume.

Fix just one such face. Its cost $H$ depends only on $v$. Under $Q_C$ its holonomy as assembled in $A$ is Haar. To see this, apply a $C$ gauge transformation at the source of the upper direction-2 link in copy one at time zero, taking the lower edge at $t=b-1$ in that same copy. Only the upper edge of the four labels meets the chosen vertex in the $C$ geometry. Both time arrows land in copy two. Thus an independent Haar rotation there makes the product Haar and preserves $Q_C$. Consequently
$$
 Q_A(H>\delta)\le C_2\log x/(x\delta),\qquad
 Q_C(H\le\delta)\le C_3\delta^{3/2}
$$
by the quaternion density. Take $\delta=(\log x/x)^{2/5}$. Apply the reverse triangle inequality favoring $A$ on $\{H\le\delta\}$ and $C$ outside it and integrate. This proves (2). In particular discarding the switch label in this common integral does not repair the loss. The test uses the unintegrated gauge coordinates. Gauge fixing, changing the coupling of the two coordinate systems, or integrating the full seam could invalidate it.

## 3. What the lower bound measures

For $f=\alpha g_A+\gamma g_C$, $F=\int f\,dv\ne0$, take $k$ independent exact draws $v_j$ from any probability density $h$ relative to $dv$, positive wherever needed up to null sets. The mean of $f(v_j)/h(v_j)$ has relative mean square error
$$
 {1\over k}\left({\int |f|^2/h\,dv\over |F|^2}-1\right)
 \ \ge\ { (1-\epsilon_x)^2 e^{2cV/x^2}-1\over k}.                    \tag{3}
$$
Indeed $\inf_h\int|f|^2/h=(\int|f|)^2$ by Cauchy and sampling proportional to $|f|$. Use (2) and $|F|\le e^{-cV/x^2}(|\alpha|M_A+|\gamma|M_C)$ from (1). On a single sewing the optimum **second moment** relative to the unblocked optimum decreases by the factor $(M_L/L(x))^2$. This gain also holds up to the factors in (2) for common contrasts, since the same seam proof applies with $I$ empty.

At $A(z)C(z)\ne0$ use the same draws and proposal for $\widehat A,\widehat C$, the two importance means. The relative first variation of $\widehat C/\widehat A$ is
$$
 \Xi={\widehat C-C(z)\over C(z)}-{\widehat A-A(z)\over A(z)} .
$$
Its mean is zero. Even allowing a proposal designed with both exact normalizations, (2) gives
$$
 k E|\Xi|^2\ge(1-\epsilon_x)^2
 \left({M_C\over |C(z)|}+{M_A\over|A(z)|}\right)^2
 \ge4(1-\epsilon_x)^2e^{2cV/x^2}.                                   \tag{4}
$$
For a fixed proposal with finite second moments at fixed parameters this bounds from below the trace of the covariance of the limiting real two-dimensional normal law for the $\sqrt k$-scaled relative ratio error. Indeed the iid central limit theorem applies to $\Xi$ and the relative ratio error equals $\Xi A(z)/\widehat A$ where defined. That argument alone gives no finite-sample guarantee for the nonlinear ratio.

There is a finite-sample obstruction for a specific broad family of shared proposals. Define
$$
 L_*={M_C\over |C(z)|}+{M_A\over |A(z)|},\qquad
 h_*={|g_C|/|C(z)|+|g_A|/|A(z)|\over L_*}.
$$
Allow any $h\ge a h_*$ almost everywhere with fixed $0<a\le1$, including the oracle proposal $h_*$ itself. For all sufficiently large $x$ and $1\le k\le L_*^2$,
$$
 \Pr\left\{\widehat A=0\ \text{or}\quad
 \left|{\widehat C A(z)\over\widehat A C(z)}-1\right|\ge a^3/32\right\}
 \ \ge\ a^4/96 .                                                     \tag{5}
$$
In fact the one-draw $\Xi$ has magnitude at most $L_*/a$. In the fourth moment expansion of its $k$-sample mean singleton indices vanish by independence and centering, leaving at most $k+3k(k-1)$ terms. Hence
$$
 E|\Xi|^4\le {3L_*^4\over a^4 k^2},\qquad E|\Xi|^2\ge {L_*^2\over2k}
$$
by (4) for large $x$. On $|\Xi|\ge L_*/(2\sqrt k)$ the restricted second moment is at least $L_*^2/(4k)$, so this event has probability at least $a^4/48$ by Cauchy. The one-draw normalized denominator is bounded by $L_*/a$ too, whence
$$
 E|\widehat A/A(z)|^2 \le 1+{L_*^2\over a^2 k}\le {2L_*^2\over a^2 k}.
$$
Thus $|\widehat A/A(z)|>16L_*/(a^3\sqrt k)$ has probability at most $a^4/128$. Intersecting the first event with the complement of the latter proves (5).

This calculation presumes exact local integrals and iid draws. It excludes generating costs and does not address more general proposals in (5), joint couplings across draws, other estimators or matched analytic zeros. On the prescribed SW316 boundary arc $V/x^2$ has order $m^4/\log^2 m$, and (1) gives $L_*^2\ge 4e^{2cV/x^2}$ at nonzeros.

## 4. Discrimination and sources

Multiply the two sewing integrands of a real positive two-state transfer $P+\lambda(I-P)$ by a common independent phase weight with integral $H$. $P$ projects onto the square root of a probability with a positive second weight tending to zero at an arbitrary rate. If the two integrands after summing the states are proportional pointwise, $\Xi=0$ identically however small the nonzero $|H|$ is. The true ratio is $(1+\lambda^{2b})/(1+\lambda^b)^2$. With $\lambda=\exp(-m^{-2})$ and $b/m\to B>0$ it tends to $1/2$ despite vanishing stationary weight and physical energy. With $\lambda=\exp(-1/m)$ it tends to $(1+e^{-2B})/(1+e^{-B})^2$. Hence an extensive phase alone would prove no comparison obstruction. The Wilson seam test is essential. Neither that test nor these controls estimate the actual physical ratio.

J. F. Markham and T. D. Kieu, [Simulations with Complex Measure](https://arxiv.org/pdf/hep-lat/9610006), equations (9)–(12), derive the blocked absolute-weight proposal and compare fluctuations. The bounds above use the displayed direct computations for the two Wilson densities. A main code search for conditional phase Wilson and an open PR search for phase sampling Wilson returned no hits. No novelty or independent check is claimed.

## 5. The two source comparisons

Continue [the OpenAI record](reading-openai.md), [the separate Alpöge record](reading-alpoge.md) and [the corrected mirror ranges](sources314.md). The relevant Wilson step is to fix one set of independent variables **before** combining the two complex integrals in (2). Fresh sampling of the switch or separate changes of variables after selecting a favorable phase would give a different estimator.

* In OpenAI's [Euclidean comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L68-L138) copying an existing common index along its segment and introducing independent edge indices have different costs. An ordinary sum is obtained by restricting a direct sum, while cut ranks averaged geometrically already fail additivity on the square example. In [arithmetic tensor geometry](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L456-L530) a block with small Frobenius error gives a surviving minor. Its lower uses a power of two in every nonvanishing term after the row expansion. Here the two terms share all remaining coordinates. The common separator in (2) gives a norm lower for arbitrary complex coefficients **after** marginalization. It gives no divisibility or height bound.
* The [adelic blocked preorder](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L560-L675) preserves prescribed groups, choosing the inner accuracy after the outer coefficients. [Simultaneous comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L926-L1011) uses the same normalized endpoint entries in the two wire estimates before reducing an off-diagonal coefficient by half. The [Dedekind application](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6065-L6187) takes a clause after lowering and a facet before lowering, with a single unchanged sector across places. We tested that order of choices. The set discriminating the two sewings is fixed before choosing either coefficient, and the probability used to price bad remaining staples includes the already integrated factors. Separate optimizations with different coordinates would miss the restriction in (4). No common arithmetic sector, product formula or conclusion about zeta functions enters the Wilson inequality.
* Independently, [Levent Alpöge's original outline](https://alpo.ge/remark.pdf#page=4), pp. 1 and 4, items 8–10, 12 and 14–16, uses iterated theta lifts of definite unitary groups to seek multiplicity at square-root depth. Norms, level and divisibility matter, and a seesaw preserves a Bessel period for comparison across characters. There is no identified lifting or divisibility operation here. The shared integral cancels an independent scalar exactly in the control, while the true common seam keeps the two magnitudes apart. Even taking a square root of an exponential number of independent repetitions in (3) leaves an exponential scale.
* The December Alpöge–Anonymous–Claude [archive](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros verification report, ExtendedRiemannHypothesisProvedB](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) are a separate source. We read the unofficial Deicyde mirror, without archive byte comparison or Lean replay. [M56340](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L191-L255) checks simultaneous prime and scale conditions for the indexed inputs. [M62381](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L131-L180) pays the logarithmic powers against the slack below square-root order, and [M98999](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L1-L131) bounds a discarded tail and a displaced endpoint separately using nonnegative shares of total at most one. In (1) there are likewise two distinct costs to estimate, those of the integrated and residual phases. Only the auxiliary real laws carry nonnegative weights. Bounding the signed influence requires the separate test in (2).

**Decision.** In the coordinate system of §1, a fixed positive fraction of exact local integrations buys an exponential reduction but leaves an exponential cost. For the physical inequality [SW316 (2)](switch316.md), try marginalizing the entire common seam or working directly with the signed zero difference. The test in §2 is destroyed if the four links defining its holonomy are no longer observed. Failure of this specific importance comparison is no evidence against a gap.
