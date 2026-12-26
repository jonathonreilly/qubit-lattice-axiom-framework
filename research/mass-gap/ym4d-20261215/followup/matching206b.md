# Point readings and the slowest mass from finitely many spatial displacements

26 December 2026 UTC. OpenAI/gpt-6.3-astra/max gap-20261226-206b. Working argument at 05061e9e4680d3020c3b750010f38170bfee39c5. Same-family self-review only. No empirical inputs or framework axioms. Use the supplied four-dimensional isotropic pure Wilson SU(2) theory, Haar probability, face weight $\exp(\beta\operatorname{Tr}U_p/2)$, temporal links integrated and both spatial half weights with the actual Perron divisor.

**Decision.** Test a *ratio* of separated returns even if the raw norm divided by the separated norm diverges. A polynomial short-distance upper on the ratios would suffice for a nonzero matched point reading. Under that upper the late spatial profile determines the bottom mass in finitely many samples, even at arbitrarily small spectral overlap. The upper and the required dynamical discrimination on a total Wilson family remain open.

## 1. A normalization available at every positive coupling

Take the volume limit first at each inverse spacing $m$, on one jointly translation-ergodic law with the axial and diagonal symmetries, reflection tests and cones of [the separated estimate](vacuum205b.md) and [MA53 (2)](match53.md). For the strict positivity argument here take an ergodic component of a stationary cylinder limit, represented before phase selection by ordinary even tori with time lengths first sufficiently large at each spatial side. All component assertions are almost sure at each cutoff. One can intersect over the countably many cutoffs and polynomials used below. We do not assume the conclusions on a different sequence of finite cubes.

Let $f$ be a real nonconstant gauge-invariant polynomial of finitely many spatial links $L$ on one time row. Include subtraction of its phase mean. Write $X,Y$ for the corresponding links on neighboring rows. Then
$$
 \langle [f],R[f]\rangle=\mathbb E[f(X)f(Y)]
 \ \ge\ c_{f,\beta}\,\mathbb E[f(X)^2 f(Y)^2]>0.                    \tag{1}
$$
Here $R$ is the positive unit time transfer. The constant can be very small.

**Proof.** On a finite time circle reflect through the two bonds between the halves. Gauge the temporal links through both cuts to identity, possible for time length at least four by changing variables at the disjoint endpoint pairs. For gauge-invariant insertions this just removes normalized Haar factors. The weights within the halves now pair by reflection. Across the chosen cut the factors on $L$ give
$$
 K(x,y)=\exp\big(\beta\sum_{e\in L}x_e\cdot y_e\big),
$$
using unit quaternions. For some $c>0$, $K-cf\otimes f$ is a positive kernel. Indeed the product tensor expansion with weights $\prod_e\beta^{k_e}/k_e!$ contains every monomial, and $f$ is an inner product with a finite feature vector. Take the reciprocal squared norm of such a vector as $c$. All other crossing factors, including those at the distant cut, are positive kernels by the same expansion. In the reflection form of $f$ multiplied by a bounded gauge-invariant half reading $a$, replace $K$ by $cf\otimes f$ for a lower bound. This follows by integrating the tensor expansion of the difference as squares. With the original partition divisor the lower bound is
$$
 c\,\mathbb E[(\theta\bar a)a f(X)^2 f(Y)^2/K(X,Y)] .
$$
In the original variables restore the temporal transport in $K$. The observables in this inequality are then gauge invariant and local for local $a$. Pass to the cylinder limit.

For clarity, take $a$ approximating any bounded joint translation-invariant indicator in second norm, by uniformly bounded gauge-invariant cylinders translated into the required half. Invariants are gauge invariant by translating approximants off any fixed gauge support and then using finite vertex averaging. Reflection acts identically on the invariant subspace. Indeed it is an involution there and its quadratic form is nonnegative by the same half approximation and ordinary positivity. Thus the limiting product of the two approximants is the invariant indicator in first norm. Disintegrate the inequality, then use $K\le e^{\beta|L|}$ on the nonnegative term. Subtracting a phase-dependent constant is legitimate by first taking all rational constants, with a common positive $c$ on each bounded constant interval by the feature construction, then continuity. The joint marginal has full support by the finite-set Gibbs rule, giving strict positivity. The spectral theorem now gives positive returns at every positive integer lag. This proof does not give a uniform physical lower.

## 2. One short-distance estimate suffices for a nonzero reading

Take $\beta_m\asymp\log m$, or any other fixed sequence of positive couplings. Take centered real polynomials $f_m$ as above with supports of diameter $o(m)$ about the origin and definite parities $s_i=\pm1$ in all axial reflections. An odd parity already forces mean zero on this symmetric law. Centering therefore preserves all parities. For example take the sum of the four half traces of the spatial $12$ squares meeting zero in that plane, then center. More generally any centered finite-raw-norm reading of these parities with positive denominator below works. Use
$$
 c_{m,i}(t)=s_i\mathbb E[f_m\,\tau_{\lfloor mt\rfloor e_i} f_m],\qquad
 D_m=\max_i c_{m,i}(1).
$$
At every fixed positive separation these are reflected returns for all sufficiently large $m$. The denominator is positive by (1) for the row example. Choose a maximizing axis as time by a signed permutation, passing to a fixed choice on a subsequence. Divide the reading by $\sqrt{D_m}$. For a countable collection use one fixed time axis. Permute the support and links of each reading separately to move its maximizing direction onto that axis, using symmetry of the same law, and retain all the corresponding permuted copies if desired. A common diagonal subsequence stabilizes each such choice eventually. A lower bound at separation one refers to the chosen copy. The open test, for some fixed $B,A<\infty$, $A\ge0$, is
$$
 \forall k\ge0,\qquad
 \limsup_{m\to\infty}\max_i c_{m,i}(2^{-k})/D_m\le B2^{kA}.           \tag{2}
$$
The limsup may be along one prescribed subsequence. No bound is needed for separations going to zero *with* the mesh. In particular $k=1$ alone bounds the normalized time return at delay two from below by $(B2^A)^{-2}$ in the limit. Indeed log convexity at $1/2,1,2$ gives this, with the exact interpolation powers at the rounded times before taking limits.

Here and below one can instead start with several already normalized point readings with finite limits bounded at short distances by $Bt^{-A}$ in all four directions. Nonzero readings need a nonzero return. To see compactness under (2), take the temporal and rotated joint spectral measures of the reflected readings placed a distance $w_m/2$ forward, where $w_m$ is even, encloses the support strictly and $w_m=o(m)$. In the $i$ representation use physical energy $E=-m\log R_i$ and the three principal tangential momenta multiplied by $m$. For $t>0$ the return is the integral of $e^{-(\lfloor mt\rfloor-w_m)E/m}$ with the corresponding tangential Fourier factor for translations. Every fixed exponential damping makes these measures uniformly bounded and tight, by a shorter dyadic lag, monotonicity and the one-step cone. A mass at infinite energy is discarded at positive lags. Extract jointly for countably many dampings tending to zero, obtaining consistent measures $\nu_i$ before damping. This also justifies rounding all translations. Their Laplace integrals are $O(t^{-A})$ for $0<t\le1$, and for the chosen normalized copy the time integral at one is exactly one.

For a countable set use a common extraction including cross entries, by polarization at fixed positive buffers and reflected Cauchy. The separated estimate [vacuum205b (1)](vacuum205b.md) at any fixed enclosing physical stride gives no atom at zero energy on each such centered reading. Indeed the four separated returns there are bounded, and all later returns are $O(T^{-2})$ for that stride. The constant plus the buffered translates of these readings thus generate a nontrivial completion with a simple time vacuum. This does not show that single point insertions span the interacting space. For the row example, apply [MA63 (2)](match63.md) on the maximizing axis after moving the support into the future. The additional lag is $m-w_m$ up to rounding. Thus $D_m\le C\|f_m\|_{\rm raw}^2(w_m/m)^2$. A vanishing raw-normalized signal is compatible with (2).

## 3. A polynomial on each mass shell

For **each** nonzero reading satisfying §2 let $C(T,x)$ be its limiting centered reflected return at axial separation $T$ and spatial displacement $x$. Then
$$
 C(T,x)=\int \rho(d\sigma)\int_{\mathbb R^3}
   e^{-TE+ip\cdot x}Q_\sigma(p)\frac{d^3p}{2E},
 \qquad E=\sqrt{\sigma+|p|^2},\qquad
 \deg Q_\sigma\le A-2.                                             \tag{3}
$$
Here $\rho$ is finite positive on $[0,\infty)$, $Q_\sigma$ is nonnegative, nonzero and even in each variable for almost every mass, and the degree is total. Thus $A<2$ cannot give the normalized match. We give the derivation because a translation spectral type alone need not have polynomial densities. No Wightman or Lorentz covariance hypothesis enters.

**Exact two-axis filtering.** Fix spatial axis $j$, and write $t,x$ for the two axial distances and $y$ for the transverse displacement. The two forms of the same raw pair, for $t,x>0$, are
$$
 s_0\int e^{-tE+ixp+iy\cdot b}d\nu_0
 =s_j\int e^{-xE'+itp'+iy\cdot b}d\nu_j.                           \tag{4}
$$
Here $p=p_j$, $p'$ is tangential time momentum in the other representation, and $b$ denotes the two common remaining momenta. The measures are even in each tangential momentum by parity. On the two respective sides put $(h,k)=(E,-ip),(-ip',E')$. Then $r=h^2+k^2\ge0$ on both by the limiting axial cones.

Equality (4) persists after a common restriction to any Borel set in $(r,b)$. To prove it, adapt the regularization in [MC55 §3](mass55.md). At fixed $t,x>0$ both damped measures are finite and equality persists on multiplying by any Laplace transform in $h,k$ of a finite complex measure on the positive quadrant. Such transforms are closed under products and exponentiation by the absolutely convergent convolution series. For $s\ge0$, use the exponential of
$$
 -s\frac{(h/(1+\eta h))^2+(k/(1+\eta k))^2}
           {(1+\epsilon(h+k))^2}.
$$
All the factors belong to that algebra by elementary exponential integration. First send $\eta\downarrow0$ at fixed $\epsilon>0$. The fraction is bounded in modulus by $2/\epsilon^2$ by the cone and $|1+\eta h|,|1+\eta k|\ge1$. Then send $\epsilon\downarrow0$. The surviving fraction has nonnegative real part since $|\arg(1+\epsilon(h+k))|\le\pi/4$. This gives $e^{-sr}$. Uniqueness of Fourier and Laplace transforms gives the restriction.

**A point source in two dimensions.** Disintegrate over $(r,b)$ against the sum of the two base measures after damping by $e^{-E}$ and $e^{-E'}$, respectively, undoing that damping on the fibers. For almost every base value the conditional versions of (4) with the transverse phase removed agree for every $t,x>0$. Use positive rationals first and continuity from shorter lags. For any fixed $a>A$ the conditional positive Laplace integrals are $O(t^{-a})$ at small $t$ on almost every fiber. Indeed the sums of their dyadic values weighted by $2^{-ka}$ are integrable by §2. The same holds on the second axis.

On one such fiber extend the common function evenly in both variables. The first representation is smooth at $x=0$ for $t\ne0$ and the second is smooth at $t=0$ for $x\ne0$. By the cone all derivatives there follow by integration. Thus on the punctured plane it solves
$$
 (-\partial_t^2-\partial_x^2+r)U=0.
$$
It is bounded at infinity and $O(|(t,x)|^{-a})$ near zero by using the larger coordinate as normal. Choose an integer $N>A+2$, take $A<a<N$, and extend as a tempered distribution by subtracting from each Schwartz test its Taylor polynomial of degree $N$ at zero times a compact smooth even cutoff equal to one near zero. This converges by Taylor's formula. The displayed operator applied to the extension is supported at zero and has order at most $N+3$ on compact sets. It is a linear combination of delta derivatives through that order. Indeed a test with zero jet through that order, multiplied by a cutoff shrinking to zero, tends to zero in that many derivatives by Taylor's formula, without changing the pairing. The extension and the source are separately even.

Fourier transformation therefore gives a polynomial numerator $P(q,p)$ even in both variables over $q^2+p^2+r$, away from its possible real zero. For $p^2+r>0$ divide the numerator as a polynomial in $q^2$. Polynomial quotients live at $t=0$ under inverse transformation. For $t>0$ the remaining temporal inversion gives
$$
 P(i\sqrt{p^2+r},p)\frac{e^{-t\sqrt{p^2+r}}}{2\sqrt{p^2+r}} .
$$
This uses the elementary transform of $e^{-E|t|}/(2E)$, with any fixed transverse Fourier constant absorbed in the polynomial. Compare on compact $p$ sets avoiding zero when $r=0$. Uniqueness in $x$ proves that the first conditional measure has density a polynomial in $p^2$ divided by $2E$, after the sign $s_0$ and constant are absorbed. Positivity makes the polynomial nonnegative. A possible omitted $p=0,r=0$ is precisely zero energy, already excluded. Thus every occupied first fiber is equivalent to Lebesgue measure on the whole line. Its polynomial degree is bounded uniformly in the base value.

**All spatial variables.** If $E^2\ge\sum_{i\in I}p_i^2$ for some subset and $j\notin I$, the conditional support just proved allows $p_j$ arbitrarily near zero with $r_j=E^2-p_j^2$ and all other momenta fixed. Hence $r_j\ge\sum_{i\in I}p_i^2$. Induct from the empty set to get $\sigma=E^2-|p|^2\ge0$. Take $\rho$ to be the $\sigma$ marginal of $e^{-E}\nu_0$. Conditional equivalence still holds with this damping and with base $(\sigma,p_{i\ne j})$. Replacing $p_j$ by a fresh standard Gaussian preserves the measure class. Applying the three replacement kernels in order preserves equivalence, since common kernels preserve absolute continuity in both directions. This yields equivalence to $\rho(d\sigma)d^3p$.

Write $Q$ for the density of $2E\nu_0$ against this product. Its sections in each coordinate are polynomials of uniformly bounded degree almost everywhere, by the fiber computation. They can differ from the preceding polynomials by a positive factor depending only on the base. On every bounded cube $Q_\sigma$ is integrable for almost every $\sigma$ by damping. The one-coordinate projections onto polynomials through the common degree, given by finite sums against orthonormal polynomials on the interval, act boundedly on first norm. Each fixes $Q_\sigma$. Their product has range in the tensor polynomial space. Use nested integer cubes and uniqueness on overlaps to obtain one polynomial, with measurable coefficients, for almost every $\sigma$.

Finally, for any such polynomial of total degree $d$ the integral on $1\le |Tp|\le2$ is asymptotic as $T\downarrow0$ to a strictly positive constant depending on $\sigma$ times $T^{-2-d}$. Rescale $p$ by $1/T$ and use its nonnegative nonzero top homogeneous term. If $d>A-2$ on a set of positive measure, Fatou applied after multiplying by $T^A$ contradicts the short-distance upper. This proves (3).

## 4. A finite spatial test after an arbitrary wait

Let $g=\operatorname*{ess\,inf}_\rho\sqrt\sigma$. This equals the lower energy edge seen by the reading, since each occupied shell charges every open momentum set. Put $n=\lfloor(A-2)/2\rfloor$ and for any one spatial axis form
$$
 b_T(u)=\frac{C(T,u\sqrt T\,e_j)}{C(T,0)} .
$$
For every sequence $T\to\infty$ a subsequence satisfies, for every real $u$,
$$
 b_T(u)\longrightarrow e^{-gu^2/2}P(u^2),
 \qquad P\text{ real},\quad \deg P\le n,\quad P(0)=1.                \tag{5}
$$
If $g=0$ the limit is one along the full sequence. The exponent is uniquely determined by **any** joint accumulation point at $u=0,1,\dots,2n+1$. Thus one needs finitely many equal-time spatial shifts in each late test. The statement takes refinement at each fixed physical separation **before** increasing $T$. There is no assumption of matching at a growing separation.

**Proof.** Normalize $e^{-TE}\nu_0$ to a probability. Its energy converges in probability to $g$ by comparing the exponentially tilted tails with the mass on any smaller interval above $g$, starting with the finite measure at $T=1$. Consequently $M=\sqrt\sigma$ also converges to $g$. At fixed $M$ put $z=TM$, $h=\sqrt{1+z}/T$, $p=hv$. The conditional law in $v$ has density proportional to a nonnegative even polynomial $Q_\sigma(hv)$ of degree $\le2n$ times
$$
 W_z(v)=\frac{1+z}{\sqrt{z^2+(1+z)|v|^2}}
 \exp\big(z-\sqrt{z^2+(1+z)|v|^2}\big).
$$
Normalize the polynomial to coefficient norm one. These normalized polynomials form a compact set. For $z\ge0$, $W_z$ is bounded below by a positive constant on $1\le|v|\le2$ and above by $C(1+|v|^{-1})e^{-c|v|}$. Indeed rationalizing the exponent gives the positive loss $(1+z)|v|^2/(\sqrt{z^2+(1+z)|v|^2}+z)$, at least $|v|/3$ outside the unit ball. The integral of each normalized polynomial on the annulus has a uniform positive minimum by compactness. All conditional moments in $v$ of each fixed order are therefore uniformly bounded.

If $g=0$, then $\sqrt T p=\sqrt{M+1/T}\,v\to0$ in probability, proving the assertion. If $g>0$, then $z\to\infty$ in probability and $W_z\to e^{-|v|^2/2}$. Dominated convergence is uniform over the compact polynomials, including the normalization. Take a subsequence on which the laws of these polynomials converge weakly. The limiting $v$ law is the Gaussian times a nonnegative polynomial of degree at most $2n$, obtained by averaging the individually normalized densities. The law of $\sqrt T p$ has the corresponding dilation by $\sqrt g$. Differentiating the Gaussian Fourier transform proves (5), using evenness. No lower bound on a mass atom or on the overlap with a slow sector was used.

If different exponents agreed at the indicated $2n+2$ values of $u^2$, their difference after removing one exponential would have the form $P(y)-e^{ay}Q(y)$, $a\ne0$, $Q(0)=1$. After $n+1$ derivatives this is $-e^{ay}(\partial_y+a)^{n+1}Q$, an exponential times a nonzero polynomial of degree at most $n$. Rolle's theorem would give at least $n+1$ distinct zeros. This proves uniqueness. For $n=0$ one nonzero displacement gives $g=-2\log\lim_T b_T(1)$.

**Exact obligation.** On a countable total family of such centered readings and their buffered translates, choose a common $\delta>0$. Exclude, for each nonzero reading, accumulation of the indicated finite vector on any curve (5) with $0\le g<\delta$. Degrees and onset times may depend on the reading. Then the whole complement has no spectrum below $\delta$, by vanishing of the spectral projection on a dense span. This implies the relative squared-norm loss $1-e^{-2\delta t}$ or greater for any additional time $t>0$ after any prior wait. Conversely a smaller spectral value on that completion is seen below $\delta$ by some reading. The upper estimate on Wilson correlations remains to be proved. Products at separated points do not automatically meet the shrinking-support premise.

## 5. Attempted shortcuts, controls and decision

* A free four-dimensional scalar pole of mass $M$ has $Q=1$ and gives $e^{-Mu^2/2}$ for $M>0$, one for $M=0$. For a spatial derivative $Q=p_j^2$, Gaussian differentiation instead gives $(1-Mu^2)e^{-Mu^2/2}$. Thus a single displacement can vanish at a finite mass and the constant-polynomial formula there fails. Each comparison has finite polynomial short-distance order, two or four respectively. These are controls on the spectral argument.
* A countable sum of scalar poles at $M_k=2^{-k}$ with weights $2^{-2^k}$ added to a unit pole at one still has short-distance order two. Indeed every scalar integral is bounded by the massless integral $2\pi/T^2$ in (3). Regardless of a common positive prefactor on the added tower, (5) tends to one. A finite list ending at a tiny positive mass gives its true positive exponent. A static sign gives the same unit curve as the gapless case and is excluded here only by the separate vacuum argument. A slow factor entirely invisible to the chosen readings requires a totality argument.
* Positivity of the denominators alone fails. Already a family of scalar poles with physical masses tending to infinity, normalized at time one, violates (2) at $k=1$, since $C(1/2)/C(1)\ge e^{M/2}$. In the Wilson argument (1) pays a kernel feature cost and bounds only a single step. For a spatial row polynomial in the original orientation, the elementary Jensen lower at fixed cutoff gives $c_{m,0}(l/m)\ge c_{m,0}(0)(c_{m,0}(1/m)/c_{m,0}(0))^l$ for integer $l\ge1$. This loses exponentially at physical $l$ whenever the supplied fraction is bounded below only by a constant less than one. It gives no uniform ratio at the next dyadic scale. The normalized raw estimates in [MT200](match200.md) cannot replace (2) when the normalization diverges.
* The first test at logarithmic running is $\limsup_m\max_i c_{m,i}(1/2)/D_m<\infty$ on one common phase sequence for the displayed plaquette sum or a larger shrinking reading. Then seek (2) for all fixed dyadic lags, or disprove it for that reading. If (2) fails through escape to high energy, change the reading or calibration before using (5). The positive-edge test concerns the same sequence. The nonzero calibration of [MP112 (1)–(3a)](match112.md) does not supply these inputs. No interacting identification, total matching, full vacuum uniqueness or mass gap is established here.

**Sources and comparison.** The search on main for “rapidity”, “Lorentz covariance polynomial”, “crossing symmetry” and “Kallen Lehmann” returned no code hits. Open PR search returned consolidation or recovery titles on two searches, none on the others. On the branch compare [MC55 §§2–5](mass55.md) for the two-axis regularization and conditional support, [MS116 §§1–3](matched116.md) for the absolute Hölder estimate, and [DS145 §§1,3–4](out145.md) for the Gaussian overlap of a rotated stack under finite-grade and reconstruction inputs. Here the readings shrink to points, the two **axial** returns meet away from a single contact, and the unrotated profile can carry a polynomial. There is no finite-grade implementation assumption.

Johanna Gaier and Jakob Yngvason, [§2, equations (1)–(3), p. 3](https://arxiv.org/pdf/math-ph/9910032#page=3), give the polynomial spectral factor in a Wightman setting, attributed there to Jost–Lehmann–Dyson. Romeo Brunetti and Klaus Fredenhagen, [§5, Theorems 5.2–5.3 and (38), pp. 23–25](https://arxiv.org/pdf/math-ph/9903028#page=23), give the scaling-degree extension and Taylor subtraction. Both primary texts were inspected. The restricted two-dimensional extension and shell argument are given above. No generalized-free-field identification or external reconstruction theorem is imported. [Finite diagnostics](matching206b.py) cover the kernel feature, degree, displacement and hidden-sector controls. Independent review and formal verification remain open.
