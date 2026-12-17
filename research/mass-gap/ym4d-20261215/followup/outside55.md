# OF55. Four Wilson arcs and the transfer after any wait

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-outside55. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/68d8024363fa2fbcffff56325a72e8c7a716a4b7) · [sources54](sources54.md) · [HD54](hard54.md). Same-family exploratory argument. No empirical inputs, framework axioms, independent check or formal verification.

## 1. A bounded-duration test with no Perron data in the hypothesis

Take isotropic pure Wilson SU(2), probability Haar, half trace, finite $\beta>0$, periodic spatial side $n\ge4$. Include the gauge average in the positive symmetric transfer $T$ on the full slice, so all its nonzero modes are invariant. Use [AS53 §1](angular53.md)'s ordinary stationary law, time first. Write $R$ for $T/\|T\|$ in stationary coordinates with the actual Perron ground state. Fix an integer stride $j\ge1$. An arc has raw kernel $T^j$. A bridge of four arcs has endpoints $X_0=b,X_4=d$ and density proportional to the product of the arcs against Haar on the three free rows. These conditionals are the same in raw or stationary coordinates by cancellation. Define

$$
 c(b,d)^2=\sup_f
 \frac{\operatorname{Var}_{b,d}\big(E[f(X_2)\mid X_1,X_3]\big)}
      {\operatorname{Var}_{b,d} f(X_2)}
$$

over all square-integrable readings of positive variance. This is the squared maximal correlation between the midpoint and its two neighbors, equivalently the largest centered eigenvalue of a full refresh of the neighbors given the middle followed by the middle given the new neighbors. The two neighbors are independent **given the middle and endpoints**. The kernels are continuous and strictly positive on compact spaces. The centered norm is measurable, for example by using a countable dense family of continuous tests.

Every excited eigenvalue $x$ of $R^j$ obeys the following bounds.

If $c\le r<1/\sqrt 2$ on every bridge, then
$$
 \frac{(1-x)^2}{1+x^2}\ \ge\ \gamma=1-\sqrt2\,r .                  \tag{1}
$$

Alternatively, choose $0\le q<1/2$. For every $b,u,v$, draw $d$ as the middle of the **two** arcs from $u$ to $v$. It suffices that
$$
 E_{u,v}\frac{1}{q+5/4-c(b,d)^2}\le\frac45 .                       \tag{2}
$$
Then (1) holds with $\gamma=1/2-q$. In particular (2) can work when some bridges violate the uniform threshold.

Only five consecutive arcs are involved in (2) since $u$ represents $X_3$, and $v$ represents $X_5$. The angle at $(b,d)$ integrates its own entire interior anew. The test does not condition this interior on $u$. No heat or multiplicity budget enters the hypothesis. The estimate at the desired weak-coupling scales is open.

## 2. A projection inequality and the stationary limit

Use a thermal ring of $m\ge7$ arcs with the same raw kernels. Let $E_i$ redraw row $i$ given all others, $h_i=I-E_i$ and $H=\sum_i h_i$ on the ring probability space. These $h_i$ are orthogonal projections commuting at cyclic distance at least two, by conditional independence. For any $\psi$ write
$$
 A=\langle\psi,H\psi\rangle,\quad
 B=\sum_i\|h_{i-1}h_{i+1}\psi\|^2,\quad
 C=\sum_i E[c(X_{i-2},X_{i+2})^2 |h_i\psi|^2].
$$
Then
$$
 \|H\psi\|^2\ \ge\ A+\tfrac74 B-\sqrt{2C(A+B)}.                   \tag{3}
$$

Indeed, freeze the exterior of $i-1,i,i+1$ and work in that bridge. Put $P=E_{i-1}E_{i+1}$, $Q=E_i$, $D=I-P$, $V=h_{i-1}h_{i+1}$. Thus $P$ retains the midpoint and $Q$ the two neighbors. Set $s=h_i\psi$. Let $z$ be its projection onto $\operatorname{ran}h_i\cap\operatorname{ran}D$. Then $\|D(s-z)\|\le c\|s-z\|$. In fact $s-z$ is in the closure of $h_i\operatorname{ran}P$ by taking orthogonal complements within $\operatorname{ran}h_i$. For centered $p=Pp$ and $w=h_i p$, the angle gives $\|w\|^2\ge(1-c^2)\|p\|^2$. Since $\langle p,w\rangle=\|w\|^2$, one has $\|Pw\|\ge\sqrt{1-c^2}\|w\|$. Constants disappear under $h_i$.

Now $h_{i-1}+h_{i+1}=D+V$ and $DV=V$. The real pairing of $s$ with $(D+V)\psi$ is at least
$$
 \|z\|^2-\|z\|\|V\psi\|-c\|s\|\|(D+V)\psi\|
 \ \ge\ -\tfrac14\|V\psi\|^2-c\|s\|\|(D+V)\psi\|.
$$
Here $\langle z,D\psi\rangle=\|z\|^2$. Integrate and sum. The adjacent cross terms are exactly these real pairings in aggregate. The squared norms of $(D+V)\psi$ sum to $2A+2B$ since $(D+V)^2=D+3V$. Distance-two products supply $2B$, and all farther pairs are nonnegative. Cauchy proves (3).

Under the uniform hypothesis $C\le r^2 A$. Use $\sqrt{A(A+B)}\le A+B/2$ in (3). Under (2) instead, apply weighted Cauchy to the conditional integral of any $g$ in row $i+2$ with weight $q+5/4-c^2$. It gives
$$
 E[c^2|g|^2]\le q\|g\|^2+\tfrac54\|h_{i+2}g\|^2.
$$
Use $g=h_i\psi$ and sum, giving $C\le qA+5B/4$. Since $\sqrt{2C(A+B)}\le C+(A+B)/2$, this proves $H^2\ge\gamma H$ in both cases. For $3/8<q<1/2$ the same argument permits a simultaneous refresh of both exterior rows in (2), each between its own two fixed neighbors, replacing $5/4$ by $5/8$ and $4/5$ by $8/5$. This range keeps the new weight positive. The cost of $I-E_{i-2}E_{i+2}$ is bounded by the sum of the two individual costs, charging $B$ twice.

The common kernel consists of constants by strict equivalence of the ring law to product Haar. Hence $\gamma\operatorname{Var}(F)\le\langle F,HF\rangle$ by spectral calculus. Use $F=\sum_{i=1}^N f(X_i)$ for a real stationary unit centered eigenfunction $R^jf=xf$, $x>0$. Such functions are continuous by smoothing. First take $m\to\infty$ at fixed $N$ by simple Perron convergence at fixed regulator. The right side becomes $N E\operatorname{Var}(f(X_0)\mid X_{-1},X_1)$, at most $N(1-x^2)/(1+x^2)$ by the linear predictor $x(f(X_{-1})+f(X_1))/(1+x^2)$. Divide by $N$ and send $N\to\infty$. The stationary covariances $x^{|k|}$ give limiting variance per term $(1+x)/(1-x)$, proving (1). Zero modes obey (1) directly.

Thus with $h=\operatorname{arcosh}((1-\gamma)^{-1})$ for $0<\gamma<1$, the centered norm ratio after **any** wait and any further $k$ lattice steps is at most $e^{-hk/j}$ when defined. At $\gamma=1$ all centered modes vanish. A common positive $\gamma$ at $aj\le D_0<\infty$ would give rate at least $h/D_0$ on the same matched sequence. Pass squared norms first at fixed positive physical times on a dense family, then extend by continuity, as in [HD54 §3](hard54.md). This also excludes a second invariant there. Matching, nontriviality, identification as Yang–Mills and comparison with the volume-first law are separate. This test neither requires nor implies the small total excited trace of HD54.

## 3. A direct Wilson bound and its breakdown

For $0<\beta<1/9$ choose $\alpha>0$ by
$$
 \beta(6+\cosh\alpha+2\cosh(\alpha/2))=1.
$$
On every bridge at every $j$,
$$
 c^2\le\frac1{2\cosh^2(j\alpha)},\qquad
 \|R^j|_{\mathbf1^\perp}\|\le e^{-j\alpha}.                         \tag{4}
$$
This calibrates the test at strong coupling. The equation no longer admits positive $\alpha$ at $\beta\ge1/9$.

Keep the temporal links of the original Wilson slab. The one-link conditional on unit quaternions has density proportional to $e^{h\cdot z}$, with one vector of length $\beta$ per staple. Its covariance is bounded by $I/4$ in every field. Indeed, write $r=|h|$ and $m(r)$ for the mean axial coordinate. Integrating the derivative of $\sin^3 t\,e^{r\cos t}$ in the polar angle gives $m'=1-3m/r-m^2$. The transverse variance is $u=m/r$, the axial variance $m'$. Expansion at zero gives $u=1/4-r^2/96+O(r^4)$. From $ru'=1-4u-r^2u^2$, any positive stationary point has $u''=-2u^2<0$. So $u$ decreases and $m'\le u\le1/4$. Differentiating an event probability along a straight line of fields and using Cauchy bounds total variation by $|\Delta h|/4$. One changed neighboring link costs at most $\beta/2$ per shared plaquette.

Let $W_{ef}$ be this bound summed over shared plaquettes for distinct links, zero on the diagonal. Every row sum is at most $9\beta<1$. For a single changed boundary link $f$ and interior $I$, the mismatch probabilities at free links are bounded in the limit of random single-link maximal coupling by
$$
 B_{\cdot f}=(I_{\rm id}-W_{II})^{-1} W_{I f}.
$$
To see the comparison without any convergence premise, initialize each marginal from its specified Gibbs law. A uniform single-link update preserves each marginal. The mismatch vector obeys the affine upper recursion with linear part $(1-1/|I|)I_{\rm id}+W_{II}/|I|$, strictly contracting in sup norm. Iteration gives the displayed limsup bound. Consequently conditional expectation from a target set of links to a source boundary contracts the **sum of individual oscillations** by at most $\max_e\sum_{f\ {\rm source}} B_{ef}$ over target links $e$. This follows by telescoping mismatches and summing over changed source links.

For this last row sum a nonnegative supersolution dominating one at the source and zero at other boundaries suffices by the positive inverse. Measure time $y$ from the midpoint, using half-integers for temporal links. At free spatial links the action of $W$ on either exponential $e^{\pm\alpha y}$ has multiplier $\beta(6+\cosh\alpha+2\cosh(\alpha/2))$, from twelve same-time neighbors, one at each unit shift and two at each half shift. At free temporal links the multiplier is $\beta(3+6\cosh(\alpha/2))$, smaller by $2\beta(\cosh(\alpha/2)-1)^2$. On an interval between fixed rows the same equalities hold for the hyperbolic combinations below using the respective multiplier at each link.

* With sources at $\pm j$, use $\cosh(\alpha y)/\cosh(j\alpha)$ on the central interval. The midpoint target costs at most $1/\cosh(j\alpha)$.
* With source zero and outer boundaries at $\pm2j$, use $\sinh(\alpha(2j-|y|))/\sinh(2j\alpha)$ separately on both halves. The targets at $\pm j$ cost at most $1/(2\cosh(j\alpha))$.

Compose the two conditional expectations. A nonconstant eigenfunction of this midpoint refresh with nonzero eigenvalue is bounded and continuous, hence has finite positive summed oscillation. The product contraction proves (4) by compactness and (1). This computation uses all plaquette interactions and makes no weak-field or independent-link replacement. It loses sign cancellations, and increasing $j$ does not repair the row-sum condition at large $\beta$.

## 4. Discrimination and replication

**Sharp controls.** The two-state symmetric stride transition with diagonal $(1+x)/2$, $0<x<1$, has $c^2=2x^2/(1+x^2)^2$ for every pair of endpoints. For spins $\pm1$ the conditional mean at an interior site is $x/(1+x^2)$ times the neighbor sum. Predict the midpoint from the two neighbors and then each neighbor from the midpoint and its fixed endpoint. This gives slope $2x^2/(1+x^2)^2$ on the only centered direction. Thus (1) is tight. For fixed physical stride use $x=e^{-m aj}$ with fixed $m>0$ versus $m\downarrow0$. Independent copies have identical maximal correlation by tensoring the refresh operators, while the trace becomes $(1+x)^N$ for $N$ copies. Conditioning all replicas on one shared random interior need not give that product. Copying one observed row adds no independent information. A hidden independent slow bit leaves visible correlations unchanged. Squared norm after $w$ strides for initial weights $1-\eta,\eta$ is $(1-\eta)y^{2w}+\eta x^{2w}$ with $0<y<x$. The further one-stride norm ratio tends to $x$ for every $\eta>0$.

**The averaging matters.** For the symmetric positive definite raw transfer with rows $(18,5,7),(5,72,78),(7,78,178)$, the bridge $(0,0)$ has $c^2>0.54$ while (2) holds at $q=0.49$. The [diagnostic](outside55.py) uses fractions. For joint mass matrix $J$ of neighbors versus middle and marginals $p,m$, the refresh matrix is $\operatorname{diag}(m)^{-1}J^\top\operatorname{diag}(p)^{-1}J$. Centered indicators bound its second eigenvalue below. For the two nonconstant eigenvalues $a\ge b\ge0$, start at $U=\min(1,a+b)$ and iterate $U\gets\min(U,a+b-ab/U)$ for positive $U$ using trace and determinant.

An **unconditional** mean can fail. For small $e>0$ take the reversible transition
$$
 \begin{pmatrix}
 1-e-e^4&e&e^4\\
 1/2&1/2-e&e\\
 e^3/2&e&1-e-e^3/2
 \end{pmatrix}
$$
with stationary masses proportional to $(1,2e,2e)$. Its spectrum is positive by continuity at zero. The last-state indicator gives centered Rayleigh quotient $1-O(e)$. Yet the stationary endpoints both equal zero with probability tending to one and $c(0,0)^2\to7/27$. Indeed the middle mass at one is $\sim9e/8$. The mixed neighbor pairs each have probability $\sim3e/4$ with posterior probability of middle one tending to $1/3$, and $(1,1)$ has probability $\sim e/8$ with posterior tending to one. The other pairs contribute $o(e)$ to the posterior second moment. Thus the diagonal refresh entry at one tends to $(7/24)/(9/8)$. At zero it tends to one. Given middle two, the neighbors tend to $(1,1)$ where the posterior probability of two vanishes, so its diagonal tends to zero. Indicator and trace bounds agree in the limit. A rare extra state need not survive a bounded matched algebra. These controls are outside four-dimensional Wilson theory.

**A common finite count without an angle oracle.** Write $L$ for the midpoint refresh on a given bridge with kernel relative to its own midpoint law. Put $M=8\beta(3n^3)$. Uniformly in the endpoints,
$$
 0<L(z,z')\le e^M,\qquad \operatorname{Tr} L\le e^M .
$$
Indeed, changing one exterior argument of a raw one-step kernel gives a ratio whose maximum over the other argument is at most $e^{4\beta(3n^3)}$ times its minimum. The tangential weights cancel in this ratio of ratios, and the kinetic exponent is between $\pm\beta(3n^3)$ before gauge averaging. Composition preserves the ratio bound by positive averaging. Changing both neighbors of the middle costs at most $e^M$ after normalization of the midpoint conditional. Compare to the average of those conditionals and average once more to get the bound on $L$. Its trace is the squared Hilbert–Schmidt norm of the conditional expectation, the integral of the diagonal by direct kernel composition.

For an integer $l\ge2$ set $D_l=\operatorname{Tr}L^l-1$ and $d_l=\min(1,D_l^{1/l})$. The centered spectrum gives
$$
 c^2\le d_l\le c^2 + (e^{M/l}-1)+1/l .
$$
In fact $D_l\le e^M(c^2)^{l-1}$, and $s^{1-1/l}-s\le 1/l$ on $[0,1]$ by differentiation. Thus the same $l$ polynomial in $M$ and inverse angle tolerance works on every bridge. Replacing $c^2$ by $d_l$ in (2) is sufficient.

Start the refresh in its midpoint law and take $l-1$ transitions with fresh draws. Closing with the density $L(Z_{l-1},Z_0)$ has mean $1+D_l$ by the cyclic integral. At each sampled $d$, use $N$ independent such paths, subtract one from their average closure, take positive part, $l$-th root and cap at one to estimate $d_l$. The resulting reciprocal in (2) has absolute mean error relative to the read with $d_l$ at most $16(e^M/(2\sqrt N))^{1/l}$ by bounded variance, Hölder continuity of the root and the derivative of the reciprocal. Add this error to its expectation for a sufficient upper test. This budget can be exponential. At a **fixed** triple the read is bounded by four, so $\lceil4/(\epsilon^2\delta)\rceil$ independent outer trials suffice for absolute tolerance $\epsilon$ with failure probability at most $\delta$ by Chebyshev. Exact conditional draws, integrated densities and uniformity over triples are separate costs. A finite list of centered readings gives only lower angle bounds.

## 5. Provenance and next obligation

Default-branch and open-PR searches included Knabe, Gibbs bridge gap, martingale method, Wilson bridge correlation and Wilson Dobrushin. The PR returns included 10124, 10139 and [10133](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10133), the last reporting a conditional crossover reduction. No priority inference. Read [AS53 §1](angular53.md) via the connector and reused the [round prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round55.md).

* Kshiti Sneh Rai, Ilya Kull, Patrick Emonts, Jordi Tura, Norbert Schuch and Flavio Baccari, [Quantum 10, 2065 (2026), §2.1 (4)–(5)](https://arxiv.org/pdf/2411.03680#page=3), discard distant positive products and seek a local positive generator. Tyler B. Hughes, [December 2026 preprint](https://mathdiscoveries.org/results/optimal-frustration-free-gap-thresholds), [Theorem 1b](https://github.com/mathdiscoveries/optimal-frustration-free-gap-thresholds/blob/9f57b000bebbcda8adb14eb543a3a650cd6d61ae/FrustrationFreeGaps/RingDecomposition.lean#L478-L561) and [Theorem 2(1a)](https://github.com/mathdiscoveries/optimal-frustration-free-gap-thresholds/blob/9f57b000bebbcda8adb14eb543a3a650cd6d61ae/FrustrationFreeGaps/FourSiteOptimal.lean#L232-L540), keeps distance two and splits the commuting outer pair into three projections before a congruence and squares at a triple gap above $1-1/\sqrt2$. Read those steps. Their finite matrices do not cover these continuous Gibbs spaces directly. Section 2 instead proves the needed estimate by the conditional angle and leaves an explicit budget for exterior resampling. No Lean replay or imported formal conclusion.
* Pietro Caputo, Zongchen Chen and Daniel Parisi, [Theorem 2.2 and §§3.1, 3.6](https://arxiv.org/pdf/2503.19419), treat finite spins with a positive semidefinite pair interaction representation and control tilted covariance during localization. A Wilson plaquette has four continuous links and the required weak interaction bound is missing. Section 3 uses a direct Dobrushin comparison.

Replay with OPENBLAS_NUM_THREADS=1 python3 -B outside55.py. Matrix and sphere quadrature checks are floating-point diagnostics. The five-row example uses the single-exterior inequality only. Its proof also applies on five rows since the five positions of the frozen bridge are distinct, and (2) allows the two outer labels $b,v$ to coincide. The optional simultaneous exterior resampling argument needs longer rings, as assumed in §2. Next bound (2) at a common physical stride on the actual matched sequence, or control the weighted term $C$ in (3) with the same distance-two budget. Nothing here establishes that estimate at diverging coupling.
