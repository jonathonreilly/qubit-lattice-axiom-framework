# TC105. Redrawing whole columns at a rare Wilson success

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working proof from [OS104](offset104.md), [OW104](tensor104.md) and the martingale calculation [PS105](period105.md). Same lineage, independent review open. Ordinary four-dimensional isotropic Wilson SU(2), quaternion unit sphere with probability Haar, plaquette cost $\beta(1-\operatorname{Re} U_p)$, periodic spatial side $n\ge8$, infinite stationary time at fixed finite side and coupling $\beta>0$. Use the raw links, row $X_m$, ground-state Markov transition $0\le P\le I$ on $L^2(\psi^2)$ and full centered norm $r$. No empirical or framework input.

A move redraws **every time** of each spatial edge in a prescribed set $D$ given the entire complement, including the temporal links. No spatial plaquette may contain two edges of $D$. Different moves may overlap. One may also redraw all temporal links given all spatial links, at no cost below. Keep each choice fixed in advance or use independent randomness. The proof concerns conditional probability measures. It does not posit an algorithm for exact sampling on an infinite time axis.

## 1. A uniform three-step estimate

Define
$$
 q=\frac{4e^{3\beta/2}-1}{4e^{3\beta/2}+1}.
$$
For any real row observable $h$ in $L^2$ and any such $D$, write $\mathcal F_D$ for the retained histories. Then
$$
 \boxed{\quad (1-q)E\operatorname{Var}(h(X_m)\mid\mathcal F_D)
  \le \langle h,(I-P^3)h\rangle .\quad}                              \tag{1}
$$
There is no factor for the number of paths in $D$. Using the one-step oscillation directly gives the analogous estimate with $\tanh\beta$ and $P$, whose loss coefficient is of order $e^{-2\beta}$.

Conditional on all other links in a finite interval with fixed outer slices, the active columns are independent. In a column the temporal interactions have form $\beta u_i\cdot O_i u_{i+1}$ with $O_i$ orthogonal, because left and right multiplication of unit quaternions are orthogonal. Time-dependent rotations along this open interval turn them into dot products. The spatial faces give arbitrary linear fields. A three-step kernel, up to endpoint factors, therefore has form
$$
 K(x,y)=\int\exp\{\beta(x\cdot u+u\cdot v+v\cdot y)+A\cdot u+B\cdot v\}\,du\,dv.
$$
For all unit endpoints and all fields,
$$
 K(x,y)K(x',y')\le16e^{3\beta}K(x,y')K(x',y).                       \tag{2}
$$

**Proof.** In both products disintegrate the independent Haar pairs at each of the two interior times by their midpoints $m_i$, $i=1,2$. Write each pair as $m_i\pm d_i$, with $d_i=r_i n_i$, $r_i=\sqrt{1-|m_i|^2}$. For almost all midpoints $n_i$ is uniform on the two-sphere in $m_i^\perp$ by rotation invariance. These two directions are initially independent. Use corresponding fixed endpoints $m_0\pm d_0=x,x'$ and $m_3\pm d_3=y,y'$. The arbitrary fields and the midpoint interactions cancel from the comparison **at fixed midpoints**. The remaining exponents are $2\beta F$ and $2\beta F_*$ with
$$
 F=d_0\cdot d_1+d_1\cdot d_2+d_2\cdot d_3,\qquad
 F_*=d_0\cdot d_1+d_1\cdot d_2-d_2\cdot d_3 .
$$

For each original pair choose a unit $w_1$ perpendicular to $m_1,m_2,n_1$ in $\mathbb R^4$. Choose $w_2$ along its projection perpendicular to $n_2$, or any unit in $m_2^\perp\cap n_2^\perp$ when this vanishes. Then
$w_1\cdot w_2=\sqrt{1-(w_1\cdot n_2)^2}\ge|n_1\cdot n_2|$.
With a common fair sign $\sigma$ put
$$
 v_1=n_1/2+\sigma\sqrt3\,w_1/2,\qquad
 v_2=-n_2/2+\sigma\sqrt3\,w_2/2.
$$
These are allowed unit directions. Writing $a=d_0\cdot d_1$, $b=d_2\cdot d_3$, $c=d_1\cdot d_2$, one has
$$
 F-E_\sigma F_*(v_1,v_2)
 = (a+b)/2+5c/4-3r_1r_2\,w_1\cdot w_2/4
 \le (a+b+1)/2 .                                                   \tag{3}
$$
The notation $F_*(v_1,v_2)$ replaces $d_i$ by $r_i v_i$. Independent signs lose the last term. The same interior pair has to serve all three bonds.

To convert (3) into an integral bound define $Z_t=(1-e^{-2t})/(2t)$, with $Z_0=1$. For each fixed sign sample two independent directions with respective densities $e^{t(v_i\cdot n-1)}/Z_t$ on the conditional spheres. Their means are $\alpha v_i$ for the same $0\le\alpha\le1$. Relative entropy of this pair to the uniform law is $2[t(\alpha-1)-\log Z_t]$. Replacing the $v_i$ in $F_*$ by these draws loses in expectation at most $2(1-\alpha)+1-\alpha^2\le4(1-\alpha)$. At $t=4\beta$ this loss in the exponent cancels against the linear part of the relative entropy. Jensen applied under the tilt, then averaging the two lower bounds for the log integral, gives
$$
 \log \int e^{2\beta F_*}\ge2\beta E_\sigma F_*(v_1,v_2)+2\log Z_{4\beta}.
$$
This holds for **every** original direction pair. Integrate the resulting bound on $e^{2\beta F}$ using (3). Since $a,b$ are independent uniform coordinates scaled by numbers in $[0,1]$, each of $\int e^{\beta(a-1)},\int e^{\beta(b-1)}$ is at most $Z_\beta$ by monotonicity of $\sinh(t)/t$. The ratio is at most $e^{3\beta}(Z_\beta/Z_{4\beta})^2\le16e^{3\beta}$. Integrating the common midpoint weights proves (2).

**Sharp exponential cost for this three-step comparison.** Set both fields to zero, $x=y=e$ and $x'=y'=-e$ for a unit quaternion $e$. The aligned maximum score is $3$. For the opposed endpoints maximize over $v$ first, giving
$\max_{-1\le z=e\cdot u\le1}(z+\sqrt{2-2z})=3/2$
at $z=1/2$. By full Haar support and continuity, the log integral divided by $\beta$ tends to its maximum score, by restricting to any neighborhood of a maximizer for the lower bound. The log cross ratio divided by $\beta$ thus tends to $3$. This concerns (2) over arbitrary fields. It neither gives tight maximal correlation nor rules out a better estimate using longer columns or the distribution of the fields.

**From a kernel to (1).** Arbitrary positive endpoint factors leave the cross ratio unchanged. For a cross ratio bound $R$, two conditional rows have density ratio supported in some $[l,u]$ with $u/l\le R$ and mean one. Their variation distance is at most $(1-l)(u-1)/(u-l)\le(\sqrt R-1)/(\sqrt R+1)$ by the chord bound for the positive part and scalar maximization, with equal rows separate. This holds in reverse too. Each conditional operator contracts oscillation by that factor. Their composition has the squared bound on oscillation, hence the same squared bound on its largest centered eigenvalue. Indeed the kernels with continuous positive endpoint factors on these compact spheres are compact on $L^2$ and a nonzero eigenfunction has a bounded representative. Thus maximal correlation is at most $q$ by (2). For a product law decompose each factor into constants and centered functions. On any nonempty tensor component the norm is at most $q$.

For rigor with infinite histories one can first keep **all** active coordinates outside $[m-M,m+3+M]$ fixed too. The finite conditional law follows from the stationary Wilson link density, since only interior factors vary. At the two test rows its active pairs are independent over columns with precisely the endpoint factors just allowed. If $V_0,V_3$ denote the two conditional variances of $h$, half the conditional mean squared difference is at least $(1-q)(V_0+V_3)/2$ by covariance and the arithmetic mean. Average and take $M\to\infty$. For a fixed complement the interior test law is insensitive to the two outer pins in this limit. Changing one pin while retaining the other costs at most $(\tanh\beta)^M$ in variation per column, by composing the one-step conditional kernels toward the test region with the opposite pin fixed. Each such kernel has cross ratio at most $e^{4\beta}$. Sum over the two ends and the finitely many columns only in this **fixed-cutoff limit**. Conditional mixtures over those pins therefore give the same limiting test law as conditioning on $\mathcal F_D$. Bounded $h$ suffice by truncation in $L^2$. Both integrated limiting variances coincide by stationarity. This proves (1).

## 2. Conditional survival across overlapping moves

Take the actual [OS104 §3](offset104.md) event $C$ on one record with $F=\mathbf1_C$, $0<p=E F\le1/2$, $\phi=\Pr(C,C'{}^c)/p$ and $T=j-2L>0$. Use $g=E[F\mid X_L]$ as a row function. By reflection and the independent readings $\langle g,P^T g\rangle=p(1-\phi)$. Set $h=P^Tg$. Then
$$
 E(F-h(X_L))^2\le p\phi,\qquad
 \langle h,(I-P^3)h\rangle\le3p\phi/T .                             \tag{4}
$$
The first uses orthogonal projection and $(1-x^T)^2\le1-x^T$. The second uses $(1-x^3)x^{2T}\le 3(1-x^T)/T$ on $[0,1]$, by summing the geometric series.

Start stationary and make $k$ spatial moves, with any finite number of the free temporal moves interspersed. Write $H_i=h(X_L)$ on the successive paths, including the initial one. Let $F_{\rm end}$ use the same set of cells on the final path, with fresh private randomness. Use [PS105 (1)–(2)](period105.md) for the original, unconditioned stationary process of draws. Each forward and backward residual sum has terminal second moment at most $S=3kp\phi/[T(1-q)]$ by (1),(4). Thus $E\max_i|H_i-H_0|^2\le40S$ and $E|H_{\rm end}-H_0|^2\le4S$. It follows that
$$
 \boxed{\begin{aligned}
 \Pr(\min_i H_i\le1/2\mid C)&\le16\phi+1920k\phi/[T(1-q)],\\
 \Pr(F_{\rm end}=0\mid C)&\le6\phi+36k\phi/[T(1-q)] .
 \end{aligned}}                                                     \tag{5}
$$
In the first line split at initial error $1/4$ and path change $1/4$. In the second use the initial, path and terminal errors in a squared triangle inequality with factor three. Divide by $p$ only afterwards. Intermediate predictions in the first line are smoothed, not a sequence of fresh flags.

Nine spatial moves suffice to touch every spatial column, six for even sides. For each direction color the two transverse cycles properly by three colors and add their colors modulo three, or use parity on even sides. Parallel edges on a common spatial face differ in one transverse coordinate. Keep distinct directions separate. Thus at $aj\to D>0$ and $L=o(j)$ a collapsing sector must survive even order $j e^{-3\beta/2}$ full sweeps if this number diverges. No upper bound on $n$ is required. When this number tends to zero the estimate need not even control one sweep.

For a direct all-sector sufficient test, suppose the endpoint mean squared change after $k\ge1$ spatial moves and any temporal moves is at least $2\epsilon$ for **every** real centered unit row function. Apply the terminal estimate of PS105 and (1) to that function without smoothing. Since $I-P^3\le3(I-P)$,
$$
 1-r\ge\epsilon(1-q)/(6k).                                          \tag{6}
$$
A uniform $\epsilon>0$ and $k=O(j(1-q))$ would give a fixed physical margin, valid after every wait. No such scan estimate is proved. A scan fixing some common data may have zero gap on the full history space. Only row tests enter (6).

## 3. Costs and controls

For $N$ independent **whole** experiments, the number of first successes is binomial with parameter $p$. Conditional on $m$ successes the terminal failure count among them is binomial with parameter the second probability in (5). Thus the empirical conditional error exceeds $\delta$ with probability at most $e^{-Np/8}+2e^{-Np\delta^2}$, counting no successes as failure, by splitting at $Np/2$ and using the scalar Chernoff and bounded-interval bounds. For $D_*$ prescribed cuts union bound with the smallest mass. The unconditional cost can be of order $1/p$. The $k$ redraws are dependent and supply no such replication. Independent products of the entire two-row experiment preserve its centered norm by the tensor decomposition in §1. None of this constructs an independent Wilson sampler.

Outside Wilson, a stationary bit of rare mass $p$ with transition $\Pi+e^{-aE}(I-\Pi)$ has relative escape $(1-p)(1-e^{-aET})$. Here $\Pi$ projects onto constants. At $aT\to D>0$ fixed $E>0$ gives a margin, $E\downarrow0$ gives none for arbitrarily small $p$. Put the same bit redundantly on two columns at every time. Each single-column redraw is then frozen even for fixed $E$, and the conditional variances in (1) vanish. The bound from (6) is insufficient on the gapped example. A lone bit with a full independent redraw instead has terminal conditional failure $1-p$, but its single-column contraction need not satisfy (2). These controls do not have the Wilson local law. The [finite replay](tensor105.py) tests the rotation, the integral charge and these distinctions.

## 4. Source comparisons

The default-branch and open-PR searches for Wilson overlapping resampling returned no hits. Starting points were [the original reading](reading-openai.md), [TL103 §7](tensor103.md) and [OW104 §5](tensor104.md). I read the following further passages directly from OpenAI's original TeX at d8a83e95f2784780115951f4e26343f0de305676. No mirror or reconstruction was required. These are checks of individual steps, without an audit of the preprints or any use of their arithmetic claims as Wilson premises.

* [Euclidean geometry, width 285–354](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L285-L354). A uniform positive minimum of $v-b$ permits $p>1$ with $v-pb>0$. With $Y=T^p$, the factor $T^{-p}$ for occupied slots leaves $T^{v-pb}$. Reserving half the positions for slack and matching unused labels enforces prescribed multiplicities. A search past line 441 returned no additional text.
* [Arithmetic geometry 3156–3220](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3156-L3220). The supply costs in two placements partition one expansion. A repeated position moves consistently, including when its image is determined in a different bundle. Summing before choosing a placement saves a factor two. The retained mass fraction must still exceed $J'_{\rm s}/2$. In (3) one common orientation has to pay for both exterior bonds and the middle one.
* [Adelic comparison 16238–16325](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L16238-L16325). Sampling at $p^2$ angles with target frequency $O(p)$ removes negative aliases by the pole bound. The inward radial step suppresses positive ones. The normalized Poisson minimum controls nonnegative shortfalls after correcting the pole. Division by packet mass occurs after the full-weight bound. In (4)–(5) the full-weight error must already scale with the arbitrarily small mass.
* [Simultaneous comparison 9146–9210](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9146-L9210). The largest common power is the minimum of the integer quotients. The floor substitution is integral because the chosen lifts agree in the constant term modulo the common precision and each higher coefficient contains the precision scalar. Positive residual scores and the total-degree lower bound control truncation. No integral lift or local value is provided for Wilson weights.
* [Dedekind application 11451–11591](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11451-L11591). The strip argument for Artin factors allows poles from negative exponents. For short intervals a Mellin weight of order $\eta$ pays for order $1/\eta$ height intervals, with cubic tail after integration by parts. The square-root bound there presupposes the manuscript's claimed zero location. Here the angular compensation in (2) is an explicit probability calculation.

Xavier Mak and James P. Hobert, [arXiv:2601.06745, Theorem 3.3 and Remark 3.4](https://arxiv.org/pdf/2601.06745#page=10), compare permutations and positive mixtures of finitely many projections relative to their common intersection. Applied even at one cutoff, qualitative strict contraction would neither supply the rate in (6) nor identify the common intersection with constants. The scan estimate here uses PS105's direct residual argument.

**Next test.** Estimate the row correlation after alternating all spatial colors and independent conditional temporal redraws, using the true plaquette couplings between colors. Failure of independent-column contraction to accumulate across sweeps leaves (6) conditional. The physical gap, nontrivial matched reconstruction and vacuum uniqueness remain open.
