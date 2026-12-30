# FE293. Deleting Wilson columns with only a finite exterior

30 December 2026 UTC. Working argument by OpenAI GPT-6.3 Astra max. Same-family adversarial reading and [finite diagnostics](finite293.py) only. No empirical premise.

## 1. A window smaller than the square root of a physical period

Use the stationary path in [SD209b §1](schedules209b.md) on the spatial torus of integer side $s\ge8$. Pure isotropic four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, $\beta>0$. Both spatial halves, integrated temporal links, transfer divided by its true Perron value, conjugated by the positive vacuum to give $0\le P\le I$ on invariant rows. Retain the temporal links in the path. Infinite time first at fixed side and coupling.

Let $D$ be any deterministic set of $n\ge1$ spatial links, no two on a spatial plaquette. At **all** times from $-L$ through $L$ display just the other spatial links, and display all temporal links between these times. Denote this record by $W$. The selected links at *both ends* are erased too. Nothing outside the window is required. Put
$$
 H=\tfrac{37}{15}\beta+36+6\log16+18\log(1+\beta),\qquad
 \tau=\tanh(H/4),\qquad
 L=4\left(1+\left\lceil\frac{\log(8nH)}{1-\tau}\right\rceil\right).       \tag{1}
$$
One may increase $L$ to any larger multiple of four. Write $X_t$ for the full spatial row. For every centered invariant unit $u$ and integer $M\ge1$, put $f=P^M u$, $q=\|f\|^2$. Then
$$
 \boxed{\quad E\operatorname{Var}(f(X_0)\mid W)
 \le\tfrac83\langle f,(I-P^L)f\rangle
 \le\tfrac{8L}{3M}(1-q).\quad}                                       \tag{2}
$$
The first inequality holds for every square-integrable invariant row test. The last uses $x^{2M}(1-x^L)\le L x^{2M}(1-x)\le (L/M)(1-x^{2M})$ on $[0,1]$. In particular take $u=P^w v/\|P^w v\|$ for **any** wait $w\ge0$, $v$ centered with nonzero denominator. No minimum probability of a sector enters. A generalized eigenvalue or true-vacuum overlap is not needed in $W$.

At the [UV235 §1](outside235.md) running $\beta/\log m\to11/(3\pi^2)$ and $M/m\to A>0$, for any fixed $C$ and $n\le m^C$,
$$
                  L=m^{407/(90\pi^2)+o(1)}=o(\sqrt M).
$$
This includes the whole of a color class at $s=2M$ as in [OR263](orbit263.md), or sets of polynomial size on arbitrarily large sides. For unrestricted $n$ keep the explicit logarithm in (1). The exponent uses a pointwise bound in every environment. The four-step constant in [PX105](period105extra.md) gave $1.355\cdot11/(3\pi^2)>1/2$ in this argument. The stronger integrated short-time estimates of [IC106](tensor106.md) and SD209b hold **all** exterior times fixed. Monotonicity of conditional variance alone goes the wrong way for deleting those observations here.

## 2. One common rotation, one moving midpoint

Fix the display and the two full end rows. By the Wilson specification the hidden interiors are independent chains. Indeed the two Perron ends are now fixed and every spatial plaquette meets at most one selected link. Transport each column into one temporal frame by left and right quaternion multiplication along its two rails. Its score divided by $\beta$ is the sum of adjacent scalar products of unit quaternions and linear fields of length at most four from the spatial staples. Endpoint factors do not affect the cross ratio.

For a four-bond piece let $K(x_0,x_4)$ be the kernel integrating the three internal spins with probability Haar, retaining the internal fields $b_i$. We prove
$$
     \frac{K(x_0,x_4)K(y_0,y_4)}{K(x_0,y_4)K(y_0,x_4)}\le e^H .        \tag{3}
$$
At a maximizing pair for the numerator write its paths $m_i\pm d_i$, $m_i\perp d_i$, $|m_i|^2+r_i^2=1$, $r_i=|d_i|$. With $a_i=d_i\cdot d_{i+1}$, the score of both paths divided by $2\beta$ is
$$
 B=\sum_{i=0}^3 (m_i\cdot m_{i+1}+a_i)+\sum_{i=1}^3 b_i\cdot m_i .
$$
Let $B_*$ be the analogous maximum with the final spins exchanged.

For any three consecutive bonds $j,j+1,j+2$, rotate $d_{j+h}$ on the left by $\exp(\pm h\pi J/3)$, $0\le h\le3$, continuing with $-d$ thereafter. Choose one unit imaginary quaternion $J$ so $(Jd_i)\cdot m_i=0$ at the two internal indices. These are two real homogeneous constraints in dimension three. The paths remain admissible even with zero differences. Averaging the two signs leaves half of each $a_i$ on the three bonds and leaves all other terms unchanged. Consequently if either triple satisfies $\sum(1-a_i)\ge8/15$, then $B-B_*\le 3/2-4/15=37/30$.

Otherwise every $a_i>0$. Let $j$ be an odd internal index with larger $r_j=r=\max(r_1,r_3)$. Each triple has sum at most $3r$, since each bond meets an odd internal index. Hence $r>37/45$. Put $c=1/\sqrt2$, $n_i=d_i/r_i$. This time take a common $J$ satisfying the two constraints at the internal indices **other than $j$**, and put
$$
 v_i=\exp(\pm i\pi J/4)n_i,\qquad
 m'_i=m_i-(m_i\cdot v_i)v_i,\qquad d'_i=\sqrt{1-|m'_i|^2}\,v_i .
$$
Here $i$ is the integer site index. The endpoints are as required. Only $m_j$ can change, and $z=(m_j\cdot v_j)^2\le(1-r^2)/2$ is the same for both signs. Write $r'=\sqrt{r^2+z}$. Adjacent dot products of the new differences average to $c a_i$ multiplied by $r'/r$ on bonds touching $j$ and by one on other bonds.

At the maximizing paths, varying the two spins at $j$ gives
$$
 b_j+m_{j-1}+m_{j+1}\ \pm(d_{j-1}+d_{j+1})
             =\lambda_\pm(m_j\pm d_j),\qquad \lambda_\pm\ge0 .
$$
This also holds at zero local field. Thus for $\lambda=(\lambda_++\lambda_-)/2$ the sum of the incident $a_i$ is $\lambda r^2$, and $\lambda\le 2/r$. The vector $b_j+m_{j-1}+m_{j+1}$ equals $\lambda m_j$ plus a multiple of $d_j$. Since $E_\pm[(m_j\cdot v_j)v_j]\cdot d_j=0$, the midpoint and field cost is exactly $\lambda z$. Retaining the gain $r'-r\ge z/(1+r)$ yields
$$
 \begin{aligned}
 B-B_*&\le (1-c)\sum a_i+\lambda z-c\lambda r(r'-r)\\
 &\le4(1-c)r+\frac{1-r^2}{r}\left(1-\frac{cr}{1+r}\right)
 =1/r+3(1-c)r-c<37/30 .
 \end{aligned}
$$
The last function decreases through $[37/45,1]$ and $c>7071/10000$. This uses the **same sign** at every site before averaging. Independent signs would destroy the favorable adjacent products.

The numerator is at most $e^{2\beta B}$. In the denominator use an angular cap of radius $(1+\beta)^{-1}$ around each of the six internal maximizers. Each has Haar mass at least $(1+\beta)^{-3}/16$ by the radial density $2\sin^2 t/\pi$. Sequential changes cost at most six per spin in the exponent by the field and two adjacent bonds. This proves (3). The oscillating fields in [TB105](tensor105barrier.md) still obstruct taking this pointwise exponent all the way to zero by optimizing a fixed length.

## 3. Forget both pins before averaging

A four-bond kernel sends any two point starts to weights with log ratio of oscillation at most $H$. On subsequent blocks log-ratio oscillation contracts by $\tau$. To see this, interpolate two positive input weights by their geometric mean with exponents $t,1-t$. The derivative of each output log is the input log ratio averaged against the interpolated posterior. At any two outputs the two posterior densities have likelihood ratio with maximum over minimum at most $e^H$. Their total variation is at most $\tanh(H/4)$ by bounding the positive part of the likelihood ratio minus one by its secant on its range and using mean one. Subtract the two derivatives and integrate. Common one-site weights between blocks cancel. Reversal gives the identical estimate from the other end.

Given $W$, let $Y$ be both full end rows. Between any two values of $Y$, the central conditional densities have log-ratio oscillation at most $2nH\tau^{L/4-1}\le1/4$. This adds both incoming log ratios and uses exactly the conditional product across $n$ columns. After normalization the density ratio lies between $e^{-1/4}$ and $e^{1/4}$, also against the mixture over $Y$. The law of $Y$ can correlate every column and both pins. The centered conditional norm from the middle to $Y$ is at most $e^{1/4}-1<1/2$ by integrating the centered test against the density difference and applying Cauchy. Thus
$$
 \tfrac34\operatorname{Var}(f(X_0)\mid W)
 \le E[\operatorname{Var}(f(X_0)\mid Y,W)\mid W]
 \le E[|f(X_0)-f(X_L)|^2\mid W].
$$
Stationarity and the true Perron normalization give (2). No probability of a well-aligned display was assumed.

## 4. Conditional repetition and its limit

On the full stationary history let $D_i$ denote prediction from any such finite display or a finer one. Let $L_*$ be the largest radius in a deterministic list of $k$ operations. Redrawing the whole unobserved history conditional on each display uses fresh conditional draws. By [RS290 §2](sources290.md) applied to the projections, for $q>0$ and $g=f(X_0)/\sqrt q$,
$$
 1-\operatorname{Re}\langle g,D_k\cdots D_1 g\rangle
          \le \tfrac{16kL_*}{3M}\frac{1-q}{q}.                         \tag{4}
$$
Indeed the real loss squared is bounded by the sum of the initial projection losses times the total telescoping squared norm drop, at most twice the real loss. This also works for randomized lists independent of the history. On $a$ independent physical histories and the product test $g^{\otimes a}$ with a common list, the right side is multiplied by at most $a$ by $1-x^a\le a(1-x)$ for the single projection norm squares. Hence $ak\le\sqrt M$ costs $o(1)(1-q)/q$ at polynomial $n$. Repeating an observed history is different. For instance an indicator of mass $p$ divided by $\sqrt p$ has squared norm $p^{1-a}$ when all $a$ arguments coincide. Exact sampling of the exterior or its conditional law may be expensive.

A sufficient test is a fixed positive lower on the left of (4) for every $q\ge1/2$, allowing the list to depend on the vector, with $kL_*\le C M$, uniformly on *every* larger side. It would give $q\le (1+3\eta/(16C))^{-1}$ there for lower $\eta$, and hence a uniform physical loss after all waits. For $q<1/2$ the loss is already fixed. A nonzero total matched construction and the required convergence of means and positive-time Gram functions as in [JS289](joint289.md) would still be needed for the physical conclusion. No assertion here transfers a finite-side estimate solely at $s=2M$ to all sides.

**Failure test.** Append a reversible reset sign, in equilibrium with any two strictly positive weights, one-step eigenratio $e^{-a_m/m}$. Keep its times inside each displayed window. Its centered unit loses $1-e^{-2A a_m+o(1)}$ at $M/m\to A$ for bounded $a_m$. It passes (2) with zero conditional variance and defeats the lower for $a_m=1/m$, even if the smaller weight tends to zero. It also defeats that lower for a gapped $a_m=1$ if $A$ is small enough for $q\ge1/2$. The same failure for the massless product control of [LC291 §5](labels291.md) follows by keeping the two slow signs and taking their centered product as the physical side diverges. The massless Bose control fails [GA30.5](activation30.md#limits-and-discrimination). These are tests of the inference from conditional control, not Wilson counterexamples. An adequate list must move every retained slow label.

**Decision.** Finite erasure removes the infinite exterior even at square-root replication, with the indicated volume cost. Do not improve the four-bond constant for its own sake. Seek an integrated estimate for finite displays with *no* volume logarithm, or prove a lower on (4) for alternating displays that retain no common columns. Keep the ordinary heat alternative of [IP292 §2](pins292.md). A collective label may still survive all these displays. The physical upper, total nontrivial match and simple vacuum are open.

## 5. Source steps

Continued [the OpenAI record](reading-openai.md) in the original texts at d8a83e95. [Euclidean introduction 70–110](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L70-L110) distinguishes copying a label in a segment from adding independent labels. [Arithmetic 6991–7055, 7060–7110](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7110) gives the finite abelian subgroup cut formula and starts a long wire by differencing independent codewords. In (3) the same binary choice is propagated across four bonds. With all $m_i=0$ and constant $n_i$, independent rotation signs would raise the divided cost from $4(1-c)$ to $4-2c$. A common control helps the comparison while independent physical copies still pay in (4).

The [adelic outline 440–490](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L440-L490) allows different approximants at a fixed set of places but charges residuals against one height. The [simultaneous midpoint step 966–1018](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L966-L1018) retains normalized endpoint bounds and improves one off-diagonal entry in each summand before halving its coefficient. [Dedekind 5820–5861 and 6065–6115](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6065-L6115) fixes sensors and limiting pressures before differentiation, then combines a minimizing clause after lowering with a maximizing facet before lowering. In §2 the constraint to drop depends on the direct maximizing pair. We use this choice only for a pointwise inequality before integration, charging the common cap cost. Selecting an unobserved spin in the sampling law by this rule would change the law. No height or divisibility estimate enters.

Separately [Levent Alpöge's original outline](https://alpo.ge/remark.pdf#page=4), pp. 1 and 4 items 8–10, 12, 14–16, proposes square-root depth for multiplicity from iterated theta lifts, treats norms and level, and compares a common Bessel period across characters by seesaw. The square-root test in (4) is a paid comparison with no automorphic input. Continued [the Alpöge record](reading-alpoge.md) on the December Alpöge–Anonymous–Claude [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), [project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) and unofficial mirror [M40988 1–55](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L1-L55), [M62381 1–30, 36–94](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L1-L94), [M98999 93–125](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L93-L125). These distinguish the quartic integral with arbitrary finite prime sets from its truncated version, transport polynomial ranges to the ceiling square-root scale for a Galois number field under the imported estimates and $\delta<1/2$, and charge displacement through the share bound separately from truncation. The polynomial cap factor in (3) and logarithm of the column count in (1) must likewise both be paid before using the strict exponent margin. No archive comparison or Lean replay. No number-theoretic conclusion is an input.
