# 24 December 2026 · New mathematics for Yang–Mills

**Expert prompt · David Brydges** (my reconstruction, no attribution or endorsement).
Build a dated census, then test the strongest new estimates against the actual blocked measure.
Keyword searches miss transferable methods, citation rankings lag, and a list of gap papers inherits our blind spots.
Extract the inequality, track its constants through one change of scale, and give the cheapest example that could break the transfer.
Separate what the authors prove from what we still need.

**ARGUED · Change the intermediate question.** Keep the Clay goal. The premise to check is that one upper bound finishes the problem. Which uniform inequality on *physical observables* would survive reconstruction, and what separate lower bound would keep a nonzero state alive? An upper bound alone also admits a trivial limit. Use the lattice estimate as one candidate for the first job.

**CHECKED · What changed in the search.** The largest missing lab collaboration I found is the [Jordan–Longpre quantum topology project](https://github.com/formal-math-library/quantum-topology/tree/4934c65b02a1a91fbdcd7ddc4a69bfd1e335ccbf). Its 421 paper files belong at the front of the reading list. The other lab lead to read closely is the [24 December specification of the Wilson limits](https://github.com/ethanwsussman/QFT/blob/eed85ac40517688bc8a54c4de0d8900e5c9d417c/YM4_general_v1/Challenge.lean#L143-L169). It clarifies which state the infrared argument would have to reach. No paid source, account or owner action was needed for these checks.

**CHECKED / ARGUED · What to take away.** I found two conditional reductions. Neither establishes the cutoff-uniform Wilson estimate. On the continuum route the sharper comparison is (5). At a block duration of one proposed inverse mass the averaged redraw rate to beat is about $`0.07577`$. On the finite-torus route, (9) works for odd and even periods and (10) prices the remaining dependence by a change in a conditional probability law. The large-action tail in (8) is small enough. The hard part is what the far slice can still infer from a retained wall.

| Order to try | Method | First place to look for failure |
|---|---|---|
| 1 | [Finite differences in momentum](https://github.com/jonathonreilly/math-tools/blob/main/tools/momentum-differences.md), §1 | A strict negative value on a whole open box for one fixed cylinder. |
| 2 | [Two-endpoint block prediction](https://github.com/jonathonreilly/math-tools/blob/main/tools/block-prediction.md), §§3 and 6 | A smeared loop whose conditional variance vanishes relative to its variance across every shift. |
| 3 | [Swap affinity](https://github.com/jonathonreilly/math-tools/blob/main/tools/swap-affinity.md), §§2 and 8 | A face shared across two nominally separated interiors. |
| 4 | [Defect localization](https://github.com/jonathonreilly/math-tools/blob/main/tools/defect-localization.md), §7 | A locally optimal sheet with large curvature, which defeats a pointwise inference. |
| 5 | [Plaquette moments](https://github.com/jonathonreilly/math-tools/blob/main/tools/plaquette-moments-2026-12-24.md), §8 | Exchange creates a forbidden connected set at the modified wall. |
| 6 | [Within-label purity and redraws](https://github.com/jonathonreilly/math-tools/blob/main/tools/label-purity-2026-12-24.md), §10 | A common winding reading remains nearly fixed. |

## The test I used

**CITED.** [Jaffe and Witten, §§4–5, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) ask for a nontrivial four-dimensional theory for each compact simple group, with axiomatic strength and a gap in the Hamiltonian spectrum. They also require the bottom of the positive spectrum to be finite. **ARGUED.** This is a meaningful existence question. A useful refinement for an attempted proof is to specify the local observable algebra, vacuum component, normalization of physical time and identification with Yang–Mills. A statement about a sampler, a single neutral correlator or a mixture can leave all four choices unresolved.

**CHECKED · A diagnostic for the continuum route.** In a reconstructed vacuum representation with positive Hamiltonian $`H`$, take a set of centered positive-time field words whose **linear span** is dense in the vacuum complement. For one common $`m>0`$, it suffices that each such vector $`v`$ has

```math
\langle v,e^{-tH}v\rangle\le C_v e^{-mt}
```

on an unbounded sequence of physical times. Even the sequence can depend on $`v`$. A nonzero projection on $`[0,m-\epsilon]`$ would contribute at least its squared norm times $`e^{-(m-\epsilon)t}`$. The spectral projection is bounded, so its vanishing extends by linearity and density. Conversely the gap gives the estimate with $`C_v=\|v\|^2`$ when the vacuum is unique. A nonzero centered vector then has some mass in a bounded positive energy interval by countable exhaustion. This is a restatement after reconstruction. To apply it to a lattice one must pass the same matrix elements at fixed physical times to the same state before taking large times. A cutoff-dependent prefactor blowing up can destroy the argument.

**CITED · The actual finite target.** On the Sussman–Alpöge (SA) family, fix the construction parameters and admissible $`g_0`$ first. Seek one integer $`r\ge1`$ and infinitely many cutoffs $`k`$, $`D=rL^k`$, with the prescribed $`\beta_k`$, such that

```math
h_D=2\log Z_{\beta_k}(D\times(2D)^3)-\log Z_{\beta_k}((2D)^4)\le 1/100 .
```

Here $`Z`$ uses untwisted SU(2) links with probability Haar measure and the Wilson weight. The one-fold and the $`16\log Z(D^4)-\log Z((2D)^4)`$ seed imply one another with at most a fixed doubling in the cited lane reduction. Keep October's neutral phase test and November's cube covariance test on their own families. See `committee-Y/BRIEF-2483.txt` lines 16–37, `library/cmtey-crux-fable-check.md` §§8.2–8.3 and `library/cmtey-crux-neon-check.md` §10.

**CHECKED · What the precision costs.** At fixed $`D`$ the two log derivatives have the same total plaquette count after weighting, $`96D^4`$. With $`x=\mathrm{Re\,Tr}(U_p)/2`$ averaged over faces,

```math
h_D=96D^4\int_0^{\beta_k}(\bar x_{D,2D,2D,2D}-\bar x_{2D,2D,2D,2D})\,db .
```

Thus the **signed integral** has budget $`1/(9600D^4)`$. Bounding the terms separately loses the cancellation. Alternatively, for a positive transfer operator $`T`$ on the common spatial torus put $`\rho=T^D/\mathrm{Tr}\,T^D`$. Then $`h_D=-\log\mathrm{Tr}\rho^2`$, so the target needs nearly one occupied state, counting multiplicities. A large gap in one channel alone need not give this. The identity is already in `library/cmtey-crux-fable.md` §4 and `library/cmtey-crux-neon.md` §3. See also the 25 December scan §§3–5 for purity.

**CITED · Controls.** `FINISH.md` lines 73–75 gives the real bare endpoint $`0.816009490`$ on rectangular tori with all periods even and at least 26. Its perturbative neighborhood at that head asks for a per-cell exponent 24108. Entry of a true blocked density is open. The weak threshold is existential. Worst-case link updates, discarded Haar contractions and separate estimates on bulk terms have all cost too much. The Fable check finds area cost for constant twist spreads in four dimensions. The Neon check corrects the electric corner, where even $`D=C\beta`$ leaves a growing multiplicity. On SA, the leading scale in lattice spacings is exponential in $`\beta`$. The later `ROADMAP.md` §§1–2 treats a photon, a twisted square, curvature and thermal pressure as alternative diagnostic questions. I use these as controls. No pressure, twist or warming hypothesis below is assumed to be available.

## 1. Read these together first

**ARGUED · First bet.** Try two linked tools, differentiated momentum densities and two-sided prediction. As an alternative to the finite-torus seed, ask for a bound on the static structure factor of **every fixed local probe** in a small open window. The right side will be a finite sum of local conditional variances and cross terms. This is still a hard correlation inequality. It would bypass counting every winding state of a finite torus. It has no implication for $`h_D`$ established here. A third tool worth trying *on the seed itself* is the swap test in §2.

**CITED · Sources and dates.** The following Brandon Yates manuscripts were registered during the catch-up. The PDFs can predate registration. Start with [few slow momenta, Prop. 2, (7), Thms. 4, 6 and Prop. 7](https://doi.org/10.5281/zenodo.25556008), [half-space predictions, Thm. 1, Lemmas 4–5, Thm. 6 and Prop. 9](https://doi.org/10.5281/zenodo.25556016), [two-sided prediction at fixed spatial section](https://doi.org/10.5281/zenodo.25555955) and [low-lying states, Thm. 5](https://doi.org/10.5281/zenodo.25552237). The constants for a fixed spatial section and the use of temporal momentum already occur in this work. I make no priority claim. Below, PROVED attributes a result to its source. CHECKED means a hand derivation, source comparison or stated data check. None of the reasoning in this report carries a new Lean certificate.

### 1.1. Differentiate before taking Fourier densities

**PROVED.** Use the Wilson probability measure on even periodic boxes with periods at least four tending to infinity in all $`d\ge2`$ directions. Fix a compact metrizable group, a finite-dimensional unitary representation and a finite $`\beta\ge0`$ in the convention $`\exp(\beta\sum_p\operatorname{ReTr}\pi(U_p))`$. Absorb trace normalization into $`\beta`$. Take one weak limit $`\mu`$ at this coupling. Write $`U_x`$ for Euclidean translations. With $`r=\lfloor d/2\rfloor+1`$, $`g`$ a continuous cylinder and $`F=\prod_i(1-U_{e_i})^r g`$, Yates obtains

```math
|\langle F,U_xF\rangle_V|\le C_g(1+\|x\|_\infty)^{-2r}.
```

Use the shortest circular representatives. In a direction of maximal separation the two differences give a factor $`(1-z)^{2r}`$ with $`z`$ the smaller transfer eigenvalue divided by the larger. For a fixed allowance $`w`$ for the support and differences one retains at large $`n`$ a factor $`z^{\lfloor(n-w)/2\rfloor}`$. Maximizing over $`0\le z\le1`$ gives the power. Positivity bounds the remaining traces by the partition function times cylinder norms. At radius $`n`$ there are $`O(n^{d-1})`$ sites. This gives a summable bound before any mass estimate. Each momentum has weight at most $`C'_g/V`$, with $`V`$ the number of sites. Away from the coordinate hyperplanes the difference multiplier loses no dense subspace.

**PROVED.** Let $`E_e`$ condition on all links except $`e`$, $`H=\sum_e(1-E_e)`$ at rate one per link. This $`H`$ is a sampler. Write $`T`$ for the physical one-step positive transfer contraction. A vanishing fraction of finite momenta with $`H`$-spectrum below $`\lambda`$ in an open off-axis window excludes that spectrum in the limit there. The paper's sweep argument then excludes $`0<E<(2d)^{-1}\operatorname{arsinh}(\sqrt\lambda/[6(d-1)])`$, $`E=-\log T`$, on the corresponding spatial window. Its hypothesis covers doubled momenta, including spatial aliases, and essentially all time frequencies. This distinction matters.

### 1.2. A scalar inequality with a local numerator

**PROVED.** Color links by direction and parity of the sum of the coordinates at their start. Members of one class $`c`$ share no plaquette. Put

```math
P_c=\prod_{e\in c}E_e,\quad L=\sum_c(1-P_c),\quad \kappa=2(d-1).
```

The products are commuting within classes, with strong limits. Yates proves $`L\ge H/(H+\kappa)`$. In outline, put $`H_c=\sum_{e\in c}(1-E_e)`$. Bounding neighbor cross terms by squaring the sum on each plaquette gives $`\sum_c\|H_c u\|^2\le\|Hu\|^2+\kappa\langle u,Hu\rangle`$. In $`\langle v,Hu\rangle`$ insert $`1-P_c`$ on $`v`$ class by class, apply Cauchy–Schwarz and take $`u=(H+\kappa)^{-1}v`$. With a global centered heat-bath gap $`\lambda`$, one-sided predictions give $`E\ge-\log(1-\sqrt{\lambda/[\kappa(\lambda+\kappa)]})`$. Their differences at consecutive prediction times are orthogonal. In a weighted sum of predictions the norm uses squares of **cumulative** weights on those differences. The update cost uses squares of **individual** weights since the update losses at distinct times are orthogonal. Geometrically increasing cumulative weights extract the square root.

**CHECKED · A weaker sufficient test.** Take an open spatial $`U`$ on which every component is nonzero modulo $`2\pi`$. Let $`I`$ be any open subset of the punctured time circle accumulating at zero, $`W=I\times U`$. Use a single sequence converging to $`\mu`$. Let $`F_q`$ be the orthogonal momentum projection, with $`1/V`$ in its Fourier sum. For one $`0<b<\kappa`$ ask for every fixed $`g`$ and every nonempty open box $`O`$ compactly inside $`W`$ that

```math
\limsup_{V\to\infty}\ \max_{q\in O\ \mathrm{on\ the\ grid}}
 V\langle F_q,(L-b)F_q\rangle_V\ \ge 0.                         \tag{1}
```

A sufficient, stronger input is **one good grid point per box on arbitrarily late tori**, with all modes there having $`H\ge\lambda`$, $`b=\lambda/(\lambda+\kappa)`$. The choice in (1) may even depend on $`g`$. For the gauge-invariant version use invariant cylinders, take the OS quotient of invariant future functions, and keep that same restriction on the target. Gauge averaging preserves cylinders and commutes with the update sums and translations. The reflected conditional expectations of invariant functions are invariant, so the adjoint used below agrees with restriction.

Here is the proof. Translations permute the classes, so the **sum** $`L`$ commutes with every unit translation. On a cylinder $`g`$, $`Lg`$ is another fixed continuous cylinder since the commuting factors off its support act first. For disjoint link supports of $`F`$ and $`U_xF`$,
$`\langle F,L U_xF\rangle=0`$. Indeed, in each class the factors on the second support can be moved to the first argument where they fix it, and all others already fix the second argument. Thus

```math
D_g(q)=\sum_x e^{-iqx}\langle F,L U_xF\rangle,\qquad
 S_g(q)=\sum_x e^{-iqx}\langle F,U_xF\rangle
```

are respectively a finite polynomial and a continuous function. Use $`qx=q\cdot x`$. The finite-volume versions converge uniformly, by locality for the first and the summable estimate of §1.1 together with weak convergence for the second. On the grid their difference $`D_g-bS_g`$ at finite volume is exactly the expression in (1). A strictly negative limiting value would persist throughout a smaller open box. Thus $`D_g\ge bS_g`$ on $`W`$. Integrate on $`W`$ with normalized Haar measure. The projections onto $`W`$ of the differentiated cylinders are dense there, by the nonzero multiplier and density of cylinders. Boundedness of $`L`$ finishes the extension. Hence $`L\ge b`$ on this spectral subspace. Conversely that operator bound gives (1) by the same continuous densities. No uniformity of $`C_g`$ over probes or cutoffs entered this equivalence.

### 1.3. How an energy fills time frequencies

**CHECKED · Conditional synthesis.** Under (1), at spatial momenta in $`U`$ the reconstructed transfer operator has **no positive energy** below

```math
m_b=\operatorname{arcosh}\!\left(\frac1{1-b/\kappa}\right).        \tag{2}
```

This uses simultaneous large-volume limits. Neither a time-first limit nor a second spatial window translated by $`\pi`$ is needed. The following details address continuous spectrum and very small overlaps.

1. Let $`J`$ be the Osterwalder–Schrader quotient from future $`L^2`$ to the physical space, $`G=J^*`$, $`\tau=U_{e_0}`$. Reflection is in slice zero. $`J`$ has dense range, $`G`$ is injective and intertwines spatial translations. On the future, $`J\tau=TJ`$. Also $`GJX`$ is the future conditional expectation of the reflection of $`X`$. All link updates fix it except possibly those of spatial links on slice zero. Outside the future this is measurability. Inside, any link with its whole staple in the future has a conditional projection preserving future $`L^2`$, hence commuting with its orthogonal projection, and the reflected observable omits that link. This includes temporal links leaving zero. Pass to every $`Gv`$ by continuity.
2. Suppose $`(t,k)`$ is in the joint spectrum, $`0<t<1,\ k\in U`$. Restrict to a nonzero joint spectral space $`B_\delta`$ with $`|T-t|<\delta`$ and spatial momenta in $`U`$ around $`k`$. Choose unit $`v`$ there with $`\|Gv\|\ge\|G|_{B_\delta}\|/2`$, and put $`f=Gv/\|Gv\|`$. For $`j\ge0`$, $`(\tau^j|_{\rm future})^*G=GT^j`$, with the adjoint taken within the future. Thus $`|\langle f,\tau^j f\rangle-t^j|\le2j\delta`$. The restriction norm cancels, even if it tends to zero. The time spectral laws of these $`f`$'s converge weakly to $`P_t(\omega)d\omega/(2\pi)`$, $`P_t=(1-t^2)/|1-te^{i\omega}|^2`$, by the Fourier moments.
3. For each class, the loss on $`\tau^j f`$ comes only from the slice $`j`$ part of the class. It is fixed by that class's projections at other slices. These losses are therefore orthogonal as $`j`$ varies. Translation invariance of their summed squares gives $`L[\sum w_j\tau^j f]=L[f]\sum |w_j|^2`$, where $`L[f]=\langle f,Lf\rangle`$. For a spatial class use **only its slice-zero projection** to subtract $`c(\tau+\tau^{-1})f`$ before bounding its loss by contraction. That projection fixes both neighbors. At $`c=t/(1+t^2)`$, the residual squared tends to $`1-4ct+2c^2(1+t^2)=(1-t^2)/(1+t^2)`$. There are $`\kappa`$ spatial classes.
4. Apply the window bound to the part in $`I`$ of $`p(\tau)f`$ and use $`L\ge0`$ elsewhere. For each trigonometric polynomial $`p`$, the open-set lower bound under weak convergence gives

```math
b\int_I |p|^2P_t\,\frac{d\omega}{2\pi}
 \le \kappa\frac{1-t^2}{1+t^2}\int_{\mathbb T}|p|^2\,\frac{d\omega}{2\pi}.
```

Approximate continuous bumps supported in $`I`$. At every interior $`\omega`$, $`b\le\kappa(1-\cos\omega\,\operatorname{sech} E)`$. Let $`\omega\to0`$ in $`I`$. This gives (2).

**CHECKED · Independent model control.** A stationary unit-variance Gaussian chain with covariance $`t^{|j|}`$ has adjacent regression coefficients $`t/(1+t^2)`$, by inversion of the two-by-two neighbor covariance. Its residual variance is $`(1-t^2)/(1+t^2)`$. On linear functions the sum of even and odd refresh losses sends $`X_j`$ to $`X_j-t(X_{j-1}+X_{j+1})/(1+t^2)`$. The symbol is exactly $`1-\cos\omega\,\operatorname{sech} E`$, the one-active-class result. An interval bounded away from zero leaves an additive $`1-\cos\omega`$ even at zero mass. This check concerns the prediction step only.

### 1.4. Quantifiers, and a trap for the one-frequency shortcut

**PROVED / CHECKED.** Use Prop. 7 of the first paper. Suppose $`a_n\to0`$, and for a dense set of continuum vectors $`v`$ there are lattice vectors $`v_n`$ whose diagonal matrix elements of $`T_n^{j_n}U_{x_n}`$ converge to those of $`e^{-sH_{\rm phys}}e^{iyP}`$ whenever $`a_nj_n\to s\ge0,\ a_nx_n\to y`$. Assume a strongly continuous positive-energy Poincaré representation on a separable Hilbert space. Take $`U_n=\{0<|k|<a_np_*,\ \prod k_i\ne0\}`$ in the principal zone for a fixed $`p_*>0`$. For (1) with $`b_n=\lambda_n/(\lambda_n+\kappa)`$, $`\lambda_n\ge c a_n^2`$, $`c>0`$, get a continuum gap at least $`\sqrt{2c}/\kappa`$ by taking every strictly smaller threshold first. Indeed $`1-\operatorname{sech} x\sim x^2/2`$. In four dimensions $`\kappa=6`$. The spectral measures with an exponential energy weight converge by the matrix elements, so the open hole survives. A boost and rotation take any putative positive energy strictly below threshold to the hole, including null spectrum. This says nothing about multiplicity at zero. Nontriviality, identification, vacuum selection and convergence for a dense set remain separate debts.

**PROVED · A companion obstruction.** [Tool card](https://github.com/jonathonreilly/math-tools/blob/main/tools/slow-packet.md) · [Yates, one slow mode, Thm. 1, Lemmas 4–8, Prop. 9, Cors. 2 and 10](https://doi.org/10.5281/zenodo.25552333) shows that just **one** nonzero box momentum tending to zero with heat-bath gap $`\lambda`$ excludes $`(0,\lambda/2)`$ in the whole limiting sampler. A local score $`Hq(H)g`$ kills the kernel. Its covariance and energy Fourier series have finite support in displacement by conditional centering. Multiply a slow packet by a distant conjugate to cancel momentum, paying twice the energy. In a mixture select favorable invariant components by a still more distant local average. Conditional centering at both ends prevents long tails in the resulting Fourier polynomial. Strict positivity of the slack at zero survives uniformly on a neighborhood, including the first nonzero box frequency. In gauge theory the witnesses can even be center neutral.

**CHECKED.** The interval in that conclusion is open at zero. Tail functions are in the kernel, and the centered global inequality used above does not follow in a mixture. Under **tail triviality** one can use the single-frequency test, replace $`\lambda`$ by $`\lambda/2`$ and apply (2). Without that extra input, (1) includes zero modes in the tested window. The product argument also warns that seeking completely good sectors in each patch near zero can amount to proving a global sampler gap above the kernel. [The three-dimensional slow-frequency result](https://doi.org/10.5281/zenodo.25552338) is a warning against expecting a fixed bare rate. Its scale and dimension do not disprove an $`a^2`$ rate here.

**ARGUED · Decisive first calculation.** Use small linear combinations of translated plaquette traces and rectangles in distinct orientations. Polarize $`D_g,S_g`$ on this finite span. Compute the numerator from overlapping supports only. Look for a vector with $`D_g<bS_g`$ by a strict margin on a subbox at fixed cutoff, with errors controlled as the torus grows. One such witness kills that $`b`$ there. To kill every proposed $`c>0`$ one needs a sequence with the infimum ratio $`o(a^2)`$ in the required windows. To prove the route one needs a lower bound for the infimum over **all** cylinders, including larger and larger supports. Passing any finite dictionary cannot certify it. This is the outstanding Wilson-measure estimate in this approach.

## 2. Pass an exchange error straight to the partition-function ratio

**PROVED.** [Yates, sparse grid, Thms. 2–3 and Cor. 5, pp. 4–5, §§4–6](https://doi.org/10.5281/zenodo.25552433) works in **three dimensions**, with SU(2) density proportional to $`\exp[-\gamma\sum_p(1-\operatorname{Tr}U_p/2)]`$. Take even periods $`M_1,M_2,t\ge4`$, $`s=t/2>2L`$. Let $`K\mid M_i`$, $`M_i\ge2K`$, $`2\le K\le\gamma^{1/50}`$, $`\gamma`$ sufficiently large and $`L\ge K^6`$ integral. Put grids of lines at spacing $`K`$ in each spatial torus. Retain spatial links on lines and temporal links over them for times within $`L`$ of each of $`0,s`$, calling the records $`C,D'`$. Call the full spatial slices $`X,Y`$.

Condition on $`C`$. On average the joint law of the central slice and everything exterior, including the far record and slice, is within

```math
\epsilon=4(M_1M_2/K^2)e^{-c_1\lfloor L/K^6\rfloor}
```

in total variation of the product of its conditional marginals. The reverse holds about the other center. The mechanism is to take four interior histories with the same boundary. Compare their costs with the cost of exchanging endpoint labels in pairs. Two opposite rotations cancel the first variation. Control the remaining cost by an exponential moment of the actual plaquette action. Mark exchangeable blocks on either side of the center. Between the marks the swap is a measure-preserving involution. Missing a mark in one cell accounts for the exponential error and the cell count. There is no uniform assertion for adversarial boundary data.

For $`\epsilon\le1/2`$, the paper pays $`e=\epsilon(4\gamma n_P+2\log(1/\epsilon)+1)`$, $`n_P=3M_1M_2t`$, to bound $`I(X;Y)`$ by the information of the two grid orbits plus $`2e`$. This also bounds the total excited relative trace at length $`t`$ by the exponential of that last upper bound minus one.

**CHECKED · An alternative when purity is the target.** For a joint law $`J`$ put $`A(J)`$ equal to the affinity $`\int\sqrt{dP\,dQ}`$ of $`P=J\otimes J`$ and $`Q`$ obtained by swapping the two second coordinates. Equivalently, with $`V(x,y)=\sqrt{dJ/d(\nu\otimes\eta)}`$ for dominating product measures, $`A(J)=\operatorname{Tr}(VV^*)^2`$, meaning the trace of the square. For opposite slices on the periodic torus, $`dJ/dx\,dy=T^{t/2}(x,y)^2/Z_t`$ with a nonnegative symmetric kernel. Thus $`A(J)=Z_{2t}/Z_t^2=e^{-h_t}`$. The square-root matrix identity has antecedents in [the stopped-purity note](https://github.com/arivero/ym-gap/blob/76f14297cc0a089842701e1cfdf0850ea1cd31e2/notes/stopped-purity.md) and the neighboring scans.

Let $`R`$ be the law of the records and $`J_0`$ the result of applying $`X|C`$ and $`Y|D'`$ independently to $`R`$. Replacing the conditional joint law of $`X,(D',Y)`$ given $`C`$ by its product costs at most $`\epsilon`$. Replacing the remaining $`Y|C,D'`$ by $`Y|D'`$ costs at most another $`\epsilon`$, by the reverse estimate marginalized to $`C`$. Therefore $`\delta=\mathrm{TV}(J,J_0)\le2\epsilon`$. Affinity increases under independent channels because they commute with the swap and by Cauchy–Schwarz. The distance $`\sqrt{1-\mathrm{affinity}}`$ is the $`L^2`$ distance between square roots divided by $`\sqrt2`$. Apply its triangle inequality twice and use the product TV bound $`2\delta`$. This gives

```math
\sqrt{1-e^{-h_t}}\le\sqrt{1-A(R)}+2\sqrt{2\delta}
 \le\sqrt{1-A(R)}+4\sqrt{\epsilon}.                              \tag{3}
```

For disjoint gauge records the raw and orbit affinities agree. Project to the orbits in one direction. In the other direction independently randomize each representative by Haar gauge transformations, which recovers the original law by invariance. No entropy conversion or $`\gamma n_P`$ occurs. The square-root loss is real in this estimate. For example $`\epsilon\le10^{-4}`$ and $`1-A(R)\le0.003`$ suffice since $`(0.04+\sqrt{0.003})^2<1-e^{-0.01}`$.

**ARGUED · Try this third.** Set $`t=D`$, spatial sides $`2D`$ for the lane. The identity and channel bound survive in four dimensions. The three-dimensional exchange estimate does not come for free. In a three-dimensional spatial section it takes walls to bound cells. A grid of lines leaves neighboring interiors joined. First inspect every plaquette crossing the proposed cell boundary after conditioning. Then seek a two-sign exchange bound in one cube with cost independent of the number of cubes, averaged under the actual law. With $`q`$ cells, an error $`4q e^{-cL/K^p}`$ requires $`L`$ at least of order $`K^p\log q`$ for fixed small tolerance. Even perfect reconstruction leaves the orbit affinity unpaid. A shared fair bit gives $`A(R)=1/2`$ and zero reconstruction error. This kills any inference from reconstruction alone.

## 3. Revision after testing the clock · use physical blocks in (1)

**CITED.** [The 23 December note on link updates, §7, Thm. 6](https://github.com/arivero/ym-gap/blob/76f14297cc0a089842701e1cfdf0850ea1cd31e2/notes/clock-and-gap.md) gives an important objection to a bare-rate premise. The Gaussian test below makes the objection precise. Its proposed Yang–Mills scaling is conditional. The [alternating-redraw note, §§1–4](https://github.com/arivero/ym-gap/blob/76f14297cc0a089842701e1cfdf0850ea1cd31e2/notes/redraw-angle.md) also explains why redrawing time bands is worth considering.

**CHECKED · Counterexample to the converse.** Take two independent chains with equal frequency $`\Omega>0`$, stiffnesses $`Z_1,Z_2>0`$ and action $`\sum_{q,j}Z_q[(x_{q,j+1}-x_{q,j})^2+a^2\Omega^2x_{q,j}^2]/2`$. Rotate by $`45^\circ`$ within each slice and update single rotated coordinates. Each conditional precision is $`D_0=(Z_1+Z_2)(2+a^2\Omega^2)/2`$. On linear observables the single-site generator is the precision matrix divided by $`D_0`$. At frequency $`\theta`$ its soft eigenvalue is $`Z_1(2-2\cos\theta+a^2\Omega^2)/D_0`$ when $`Z_1\le Z_2`$. The physical energy solves $`\cosh(aE)=1+a^2\Omega^2/2`$ independently of both stiffnesses. For $`|\theta|\lesssim a`$ and $`Z_1/Z_2\to0`$ the update rate is $`o(a^2)`$ although $`E\to\Omega`$. On a linear observable the sum of losses for classes of conditionally independent singles agrees with the single-site generator. Independent such chains at each spatial point give the same example in any spatial window. Redrawing both rotated coordinates together removes the ratio by a change of variables.

**CHECKED · My preferred version of the first two tools.** Fix positive integers $`h,\ell`$ at one cutoff. In all directions use links labeled by their starting site. Tile time by intervals of $`h`$ consecutive sites, with even and odd interval labels. In each spatial direction use $`\ell`$ sites followed by one omitted site. Use boxes with periods divisible by $`2h`$ in time and $`\ell+1`$ in space. For each space-time offset $`z`$ of this pattern let $`P_{z,\pm}`$ redraw all blocks of the indicated time parity, each block containing **all directions** of links with starting site in that block. Use the actual joint conditional law inside each block. Define

```math
B=\operatorname{average}_z\big[(1-P_{z,+})+(1-P_{z,-})\big].
```

No plaquette touches two different blocks in a given class. The separation in at least one coordinate of their starting sites is at least two. Thus each projection factors over disjoint noninteracting finite blocks. Averaging all offsets restores unit translations and $`0\le B\le2`$. Fixed cylinders map to fixed continuous cylinders by finite integration with a positive normalizing denominator. Replace $`L`$ by $`B`$ in (1). The local numerator now extends out to possible overlap with the **same block**. When no block hits both supports, move the factors as in §1.2. Hence exactly the same argument gives $`B\ge b`$ on $`W`$.

For the prediction $`f`$ from §1.3 every finite block missing the active spatial links fixes $`f`$. Indeed all single-link projections in it fix $`f`$, hence it is conditionally constant inside the block by strict positivity relative to finite product Haar. For any offset, at most one time parity can act. Within it use just the interval containing zero to estimate the loss. It fixes $`\tau^{\pm h}f`$. Subtract the two neighbors with coefficient $`t^h/(1+t^{2h})`$. This gives $`\limsup B[f]\le\tanh(hE)`$. For $`\tau^{jh}f`$ the active intervals are different for distinct $`j`$, giving the same orthogonality within each class as before. After offset averaging the diagonal cost is constant. Split any polynomial $`p(\tau)`$ into the $`h`$ residue classes of its powers and use Cauchy–Schwarz for the sum in the form seminorm. Then

```math
B[p(\tau)f]\le h B[f]\sum_j |p_j|^2 .
```

The bump argument on the **original** time circle gives, on approaching zero,

```math
b\le h\tanh(E/2)\tanh(hE)\le (hE)^2/2.                       \tag{4}
```

This needs no division by a tiny cylinder overlap and no extra frequency copies. In particular if $`a_n h_n\to R\in(0,\infty)`$, $`a_n\ell_n\to R_s\in(0,\infty)`$, a **fixed** $`b>0`$ yields a continuum positive-energy threshold $`\sqrt{2b}/R`$ under the assumptions in §1.4. Take the thermodynamic limit at each cutoff first. The spatial buffer costs no extra comparison factor because the premise is stated for the averaged operator including those gaps. No lower bound on it follows from the coverage fraction.

**ARGUED · What to do first.** Try (1) with these physical blocks and the smallest physical loop dictionary that has a known nonzero normalization. A failure on a single normalized combination is informative. If boundary-pinned collective variables make the ratio tend to zero, discard this choice of blocks. Conditioning may leave slow boundary observables even when individual interiors mix rapidly. This is why the proposed test uses translation-averaged actual conditional variances. A proof would require a uniform inequality over the growing dictionaries. I keep the one-link inequality in §1 as a control.

## 4. The labs and the formal target

**CHECKED · OpenAI first.** At the end of 24 December UTC [openai/math](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2) was still at the supplied 20 December pin. All eleven public [yang-mills-group](https://github.com/yang-mills-group) repositories checked had November or earlier heads. [Anthropic formal-math](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b) was unchanged since 2 December. The crypto-notes head was dated 22 December. I checked publication metadata there only. The publication and organization sweep included [OpenAI research](https://openai.com/research/), [Anthropic research](https://www.anthropic.com/research), [Alpöge](https://alpo.ge/), [Sutherland](https://math.mit.edu/~drew/) and the named researchers and project repositories. A [Sutherland-associated FLT edit](https://github.com/AndrewVSutherland2/FLTspeedrun/commit/f0cf8f0bba74aa51770d18b63fb24534737b94e0) shortens a formalization. I found no separate new research manuscript there. The [three Glazer-hosted model manuscripts](https://github.com/elliotglazer/astra-6-3-math/tree/d87f42291d2e300ae24c81f3b6434f2847a1a427) concern weak choice and definability. Their PDFs follow the topology articles in the queue. I treated a declared model credit as evidence of assistance, never as lab authorship.

**CHECKED · What changed from the requested Sussman pin.** [The comparison](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/compare/3932084a9b82...0507d38d206d678d1fb02133271697bf437178c9) contains one README change. The substantive source is [QFT at eed85ac4](https://github.com/ethanwsussman/QFT/tree/eed85ac40517688bc8a54c4de0d8900e5c9d417c). In the general challenge, [lines 143–169](https://github.com/ethanwsussman/QFT/blob/eed85ac40517688bc8a54c4de0d8900e5c9d417c/YM4_general_v1/Challenge.lean#L143-L169) ask for one limiting family $`S`$ on separated tests, including agreement of diagonal and iterated limits. They demand positive two-point and connected four-point examples for $`S`$. The OS decomposition has a nonzero separated connected four-point witness almost everywhere, allowed to vary with the component. [Lines 195–211](https://github.com/ethanwsussman/QFT/blob/eed85ac40517688bc8a54c4de0d8900e5c9d417c/YM4_general_v1/Challenge.lean#L195-L211) give a distinct finite-torus cumulant limit for admissible joint roundings and couplings. The challenge ends in placeholders. The [solution entry point](https://github.com/ethanwsussman/QFT/blob/eed85ac40517688bc8a54c4de0d8900e5c9d417c/YM4_general_v1/Solution/GaugeGroups/WilsonLimits.lean) has proof terms calling imported results. This was a statement inspection. Neither an axiom audit nor a build was run. These are source files and have no extra paper row.

**ARGUED · The interface I would audit.** Show that the separated lattice words used for the convergence assertion of §1.4 approximate a dense space in the representation one actually reconstructs. Justifying time translations and common limits of their inner products, including norms, is essential. Centering in the average and centering component by component can differ by an invariant vector. A common positive-energy exclusion survives a genuine direct-integral decomposition with decomposable dynamics almost everywhere, by applying the spectral projection to a countable fundamental family. An equality of certain averaged moments alone supplies no such identification. Also verify the torus subsequences. If the construction fixes odd periods or a particular rounding, replacing them by the multiples used in §3 needs an argument. This separates the proposed diagnostic from a claim that a stated Lean target already implies it.

### The formalization method worth keeping

**CITED.** [David Jordan's release article](https://www.anthropic.com/research/tools-for-a-golden-library) and the [pinned README](https://github.com/formal-math-library/quantum-topology/blob/4934c65b02a1a91fbdcd7ddc4a69bfd1e335ccbf/README.md) distinguish 421 landmarks. The project reports 380 complete, 34 with unproved conjectures, five where the formal account contradicts a reading of the literature, one open and one awaiting a proof of a published result. Treat these as project classifications. A paper file here is a new AI-written mathematical exposition, often of earlier work. A paired background page is an aid to that exposition. I counted the pair once. [The results table](https://github.com/formal-math-library/quantum-topology/blob/4934c65b02a1a91fbdcd7ddc4a69bfd1e335ccbf/pinnacles/results.csv) and [the discrepancies](https://github.com/formal-math-library/quantum-topology/blob/4934c65b02a1a91fbdcd7ddc4a69bfd1e335ccbf/pinnacles/openly-stated-differences.csv) are the right starting points for a reader.

**CITED.** For each sourced definition, specify tests and deliberately defective alternatives before seeing the implementation. Require the alternatives to fail. Have a reader unaware of the source translate the formal statement back into words and compare it to the source. Separately check a clean build, the exact type and the axioms of the proof. Retain flagged dependencies and changes since the audit. This is a draft acceptance procedure.

**CHECKED.** The discrepancy ledger flags a closed-coefficient restriction for BV–BFV gluing and a surface-defect statement that leaves behavior on lower-dimensional strata unconstrained. Such differences can survive a valid proof of the encoded theorem. **ARGUED.** A finite test family can only rule out the errors it detects. A blind reading does not certify mathematical equivalence. The draft does not establish that all older results passed every test.

**CHECKED · Three negative controls for our statement.** The zero family passes every upper decay estimate. The toy predicate $`P(r,k)\iff r=k`$ passes a cutoff-by-cutoff choice of integer and fails the fixed-$`r`$ subsequence. Tensoring a massive theory with a gapless spectator preserves correlations of all operators in the first factor. Those vectors fail the density requirement in the larger space. I would freeze those tests before translating the gap interface. See [the card](https://github.com/jonathonreilly/math-tools/blob/main/tools/definition-controls.md).

## 5. Other methods worth learning

### Transport a purification along a path of Hamiltonians

[Chen, Ding and Lu, arXiv 2612.38475, Thm. 2.13 and Lemma 3.1](https://arxiv.org/pdf/2612.38475#page=15) · [Tool card](https://github.com/jonathonreilly/math-tools/blob/main/tools/purification-transport.md)

**PROVED.** On finite spin lattices in $`\mathbb Z^d`$, $`d\ge2`$, with fixed on-site dimension, let $`K_s=\sum_X k_X(s)`$ be a $`C^1`$ path on $`[0,1]`$ from an on-site Hamiltonian, with Hermitian terms of diameter at most $`a`$ and $`\sup_{s,x}\sum_{X\ni x}(\|k_X\|+\|k'_X\|)\le b`$ uniformly in volume. Write $`\sigma_K=e^{-K}/\mathrm{Tr}(e^{-K})`$. Assume its marginal on any set of diameter $`\le a`$ changes in trace norm by at most $`M e^{-r/\xi}`$ after adding any Hermitian perturbation at distance at least $`r\ge1`$, throughout the path. There is a doubled unitary evolution taking $`|\sqrt{\sigma_0}\rangle`$ to $`|\sqrt{\sigma_s}\rangle`$. Both conjugations of an operator on $`X`$ admit radius-$`r`$ approximants with error at most $`C |X|\|O\|e^{-cr^{1/[2d(2d+1)]}}`$ uniformly in $`s`$ and volume.

**PROVED.** Set $`\phi(u)=\tanh(u/4)/(u/4)`$, $`\phi(0)=1`$, $`\Theta_X=\phi(\mathrm{ad}K_s)k'_X-\mathrm{Tr}(\sigma_s k'_X)I`$. The derivative is a sum of $`S_X\Omega`$ for $`S_X(Y)=-\{\Theta_X,Y\}/4`$ and $`\Omega=\sqrt{\sigma_s}`$. Centering gives $`[S_X,|\Omega\rangle\langle\Omega|]\Omega=S_X\Omega`$. Replace this global projection in the action on the vector by regional equilibration and telescope in radius to localize the skew generator.

**ARGUED.** Ordinary two-point decay is much weaker than stability to arbitrarily strong joint exterior perturbations. Constants depend on local dimension and path strength. Unitary transport of a purification does not identify physical transfer energies. Probe a truncated gauge slab with an exterior that forces a flux sector. Failure of the marginal bound, or divergence with representation cutoff, stops transfer. Open and currently a poor fit.

**CHECKED · A useful algebra check.** In an energy eigenbasis with energies $`u,v`$ the divided difference of $`e^{-x/2}`$ is $`-(e^{-u/2}+e^{-v/2})\tanh((u-v)/4)/(u-v)`$. This explains the quarter in the filter. **PROVED.** Under the same hypotheses Thm. 2.13 also gives volume-independent relative entropy contraction for the paper's Gaussian CKG dynamics. The entire path and the arbitrary exterior in the hypothesis explain why applying that result directly here would beg much of the question.

### Test for an obstruction from phase coexistence

[Artymowicz, Ragone and Scalet, arXiv 2612.39095, Lemma 4.1](https://arxiv.org/pdf/2612.39095) · [Tool card](https://github.com/jonathonreilly/math-tools/blob/main/tools/local-sector-selection.md)

**PROVED.** On a finite tensor product let $`O_i`$ be self-adjoint, mutually disjoint in support with $`\|O_i\|\le M`$. For $`A=n^{-1}\sum_{i=1}^n O_i`$ and an operator $`X`$ touching at most $`k`$ of their supports, $`\mathbf1_I(A) X\mathbf1_J(A)=0`$ if $`\mathrm{dist}(I,J)>2kM/n`$.

**CHECKED.** Expand both projections into products of the individual spectral projections. Untouched labels must agree for a matrix element to survive. The total change of the remaining labels is at most $`2kM`$. If the operator has a norm-small remainder the same block has norm at most the remainder norm.

**ARGUED.** A dynamical bottleneck also needs appreciable mass on both sides and very little in between. The conclusion concerns matrix elements of a specified local operation. It alone gives no physical gap bound. Test a proposed block sampler with an average of disjoint bounded Wilson loops. If typical redraws touch a positive fraction of the loops, the selection interval can span both modes. Open as a diagnostic.

**CHECKED · Use the pair of papers in this order.** Try first to find a sector-separating measurement. A positive-weight pair of phases with a thin corridor makes uniform exterior stability implausible. A failed search for that measurement supplies no estimate of the exterior response.

### Separate propagation distance from the angle between redraws

[Alternating-redraw note, §§1–4](https://github.com/arivero/ym-gap/blob/76f14297cc0a089842701e1cfdf0850ea1cd31e2/notes/redraw-angle.md) · [Tool card](https://github.com/jonathonreilly/math-tools/blob/main/tools/redraw-angle.md)

**CITED / CHECKED.** Let $`P,Q`$ be orthogonal projections, $`S=(P+Q)/2`$ and $`Qv=v`$. If the spectral measure of $`QPQ`$ in $`v`$ is supported in $`[0,c^2]`$, $`0<c<1`$, then for $`n\ge1`$, $`p_n(x)=xT_{n-1}((2x-1)/c)/T_{n-1}(1/c)`$ satisfies $`p_n(1)=1`$, $`\sup_{[0,1]}|p_n|\le1`$ and $`\|p_n(S)v\|\le\|v\|/\cosh((n-1)\operatorname{arcosh}(1/c))`$. Here $`T_j`$ denotes a Chebyshev polynomial of the first kind.

**CHECKED.** On a plane with range cosine $`z`$, the eigenvalues of $`S`$ are $`(1\pm z)/2`$. Equivalently $`(2S-1)^2`$ restricts to $`QPQ`$ on the range of $`Q`$. Thus the polynomial sees only the interval with $`|2x-1|\le c`$. A correlation $`\langle w,v\rangle`$ inherits the bound times $`\|w\|`$ if inserting any word of length at most $`n`$ leaves it unchanged by separation.

**ARGUED.** An arbitrarily small component at cosine one ruins the hypothesis. Finitely many sweeps do not bound the top of the support. The word identity and spatial localization must be proved for the actual readings. Use two interlaced families of time bands. A common centered component of either reading survives the filter and kills the estimate. The stress angle and extension to a dense set are open.

**CITED.** For a stationary Gaussian Markov mode with covariance $`e^{-E|s|}`$, two sets of retained bands of half-width $`w<h/4`$ staggered by half the period $`h`$ give the cosine $`\cosh(Ew)/\cosh(E(h/2-w))`$. In the thin limit, $`\operatorname{arcosh}(1/c)=Eh/2`$. One word step after the initial support cost travels about $`h/2`$ in the specified geometry. This recovers the right free-field exponent and illustrates why a fixed number of sweeps is a poor test.

### Pin a circuit without opening every edge

[Pei, Hexagon 2612.06876v1, Thm. 1 and Props. 9–12](https://hexagonmath.org/pdf/2612.06876v1) · [Tool card](https://github.com/jonathonreilly/math-tools/blob/main/tools/ghost-circuit.md)

**PROVED.** For the nearest-neighbor square-lattice Potts model with $`q=2,3`$, critical coupling and $`0<H\le1`$ adding $`H`$ per site of color one to the log weight, put $`L=\min\{r\ge1:Hr^2\pi(r)\ge1\}`$. Here $`\pi(r)`$ is the zero-field critical FK probability of connection from zero to max-distance $`r`$. Free and color-one boundaries have the same infinite-volume limit. Events on the radius-$`m`$ square and outside the radius-$`(m+d)`$ square have absolute covariance at most $`C(1+m/L)e^{-cd/L}`$ for nonnegative integers $`m,d`$, with constants depending only on $`q`$.

**PROVED.** On a sufficiently large multiple of the field scale find a circuit of vertices carried by a bounded number of large clusters. Consecutive vertices need not be connected by an open edge. Wiring each participating cluster to the field ghost pins every circuit color. Pack separated failed neighborhoods along a crossing, sum the Peierls bound and use monotonicity to bound boundary influence.

**ARGUED.** The field, planar separation, positive order and a scale-dependent cluster-volume input all matter. The lattice covariance estimate can be used without accepting a proposed continuum scaling field. Look for an analogous pinned separating set in a positive auxiliary representation. A loop in four dimensions can be bypassed. The literal transfer fails, and a random separating hypersurface remains open.

**CITED.** The same paper discusses a disputed input for the continuum part on pp. 3–4. I use the lattice statement and keep the continuum claim out of the transfer.

### Make two complex branches agree in phase

[Sud, Hexagon 2612.07074v1, §2](https://hexagonmath.org/pdf/2612.07074v1#page=6) · [Tool card](https://github.com/jonathonreilly/math-tools/blob/main/tools/pair-phase.md)

**PROVED.** If $`G(x,y)=a+bx+cy+dxy`$ is complex and nonvanishing on $`|x|,|y|<R`$ for some $`R>1`$, then $`a+d\ne0`$. Some $`z=e^{i\theta}`$, $`0\le\theta\le\pi`$, makes $`q_\pm=G(\pm z,\pm\bar z)/(2(a+d))`$ both positive and summing to one.

**CHECKED.** Factor $`G(tz,t\bar z)=a(1+ut)(1+vt)`$. Both moduli are at most $`1/R`$, so $`|d|<|a|`$. The ratio of its values at $`1,-1`$ is a product of two right-half-plane Cayley transforms and avoids the negative real axis. Its principal argument changes sign on shifting $`\theta`$ by $`\pi`$. For approximate probabilities $`p_\pm>0`$ summing to one, $`\sum |q|^2/p=1+\sum|q-p|^2/p`$. Conditional errors bounded by $`C\eta^2`$ in that last sum over $`N`$ steps cost at most $`\exp(CN\eta^2)`$ in relative second moment.

**ARGUED.** A recursive estimator needs the zero-free property at every prefix and accurate estimates of the ratios. The proof gives no general escape from cancellations. At $`G=1-xy`$ the unit boundary already permits a zero and the contraction vanishes. Isolate one pair of a plaquette tensor and test the diagonal root radius under all allowed boundary assignments. A root of modulus at most one kills this sufficient condition. Open for a useful SU(2) truncation.

**CHECKED · Worked instance.** For $`G=(1+ix/3)(1+iy/2)`$, choose $`z=i`$. The two values are $`1`$ and $`2/3`$. Probabilities $`3/5,2/5`$ make the sampled value divided by twice its probability equal $`5/6`$ on either branch. Precision of order $`N^{-1/2}`$ per wire keeps a quadratic error budget bounded. Finding the phase without already knowing the contraction is the algorithmic difficulty.

### What exact deletion consistency buys

[Lin, arXiv 2612.39704, Thm. 1.2](https://arxiv.org/pdf/2612.39704#page=3) · [Tool card](https://github.com/jonathonreilly/math-tools/blob/main/tools/super-lumping.md)

**PROVED.** Let $`X`$ be countable and $`K_n`$ Markov kernels on $`X^n`$ for every $`n\ge1`$. From each deterministic input, projecting the output to any $`i_1<\cdots<i_m`$ has law $`K_m`$ at the corresponding input subsequence. Then one probability $`\nu`$ on row-stochastic matrices satisfies $`K_n(x,y)=\int\prod_i M(x_i,y_i)d\nu(M)`$ for every $`n,x,y`$.

**PROVED.** Feed independent inputs of a fixed full-support law. The paired input-output sequence is spreadable, hence a mixture of iid pairs. The input marginal in the mixture is fixed almost surely, as its event frequencies have zero limiting variance. Divide each pair law by this fixed marginal row by row. Full support recovers the identity at every input.

**CHECKED.** Consistency up to size two is insufficient. With binary values output 01 or 10 equiprobably regardless of input and use fair singletons. At equal inputs the covariance is negative, impossible for a mixture of identical independent updates. Conversely a shared random bit can survive perfect consistency. Delete one neighboring block and compare conditional kernels. Dependence on a deleted staple destroys the hypothesis. Direct use for Wilson link updates fails, and a coarse representation remains open.

### Pay a polynomial for holes in a cluster

[Pei, Hexagon 2612.06885v1, Lemma 2](https://hexagonmath.org/pdf/2612.06885v1#page=3) · [Tool card](https://github.com/jonathonreilly/math-tools/blob/main/tools/deletion-moments.md)

**PROVED.** On an infinite connected locally finite graph with a transitive symmetry preserving a symmetric nonnegative kernel $`J`$ with zero diagonal, connected positive support, unbounded range and finite row sum $`M`$, use independent Poisson bond counts with means $`\beta J(x,y)`$ on unordered pairs. Assume $`0<\beta<\infty`$ and the full finite-cluster tail $`\Pr(n\le|C|<\infty)\le B e^{-c\sqrt n}`$. Delete finite $`F`$, take the cluster $`D`$ of any remaining vertex. For integers $`p\ge0,\ 0\le j\le2`$, let $`N`$ count ordered distinct bond copies in $`D`$ with graph lengths respectively in $`I_1,\dots,I_j`$, with the empty list counted once. Then $`\mathbb E[|D|^pN\,;\,D\text{ finite}]\le C(1+|F|)^k\prod_i\sum_{y:d(o,y)\in I_i}J(o,y)`$, uniformly in the sets and vertex.

**PROVED.** Suppressing every bond incident to $`F`$ costs at most $`e^{\beta M|F|}`$ in a probability comparison. Cap at one up to $`n=(2\beta M|F|/c)^2`$. Beyond it the full cost fits inside half the tail exponent. For marks, remove one copy using $`\mathbb E[Z f(Z-1)]=\lambda\mathbb E f(Z)`$ for Poisson $`Z`$. Explore the first cluster, then apply the induction outside that enlarged deleted set.

**ARGUED.** Independence of exterior bonds after exploration is essential to the marked argument. The constants and degree depend on the model, moment and number of marks. A divergent $`\beta M/c`$ can exhaust the gain. Apply only if an actual positive comparison process controls bad cells. A residual exterior interaction after conditioning prevents the insertion proof. Open.

### Recover a zero-field response from shifted comparisons

[Pei, Hexagon 2612.06862v1, Lemma 3.2](https://hexagonmath.org/pdf/2612.06862v1#page=5) · [Tool card](https://github.com/jonathonreilly/math-tools/blob/main/tools/pressure-pinning.md)

**PROVED / CITED.** Let $`K_d\ge0`$ for $`d\ge1`$ be summable translation-invariant pair couplings in an Ising chain, counted once per unordered pair in the log weight. Let $`p_K(h)`$ be infinite-volume log partition function per site in field $`h`$, $`m_K`$ the plus-state magnetization at zero. For $`0\le D_j\le K`$ with masses $`\ell_j=\sum_d D_j(d)>0`$ tending to zero, $`p_K(0)-p_{K-D_j}(0)\ge m_K^2\ell_j-o(\ell_j)`$. No escape of the deleted mass to large distances is needed for this direction.

**PROVED.** Write $`H_j=K-D_j`$. The missing conditional field is at most $`2\ell_j`$. Comparison pins $`M_{H_j}(2\ell_j z)`$ between $`M_K(2\ell_j(z-1))`$ and $`M_K(2\ell_j z)`$ for real $`z\ge1`$. Lee–Yang yields analytic functions with nonnegative real part for $`\Re z>0`$, bounded at $`1`$. Normality and uniqueness extend the limiting constant $`m_K`$ to every fixed $`z>0`$. Interpolate the couplings at field $`2\ell_j`$, use the ferromagnetic correlation bound, then integrate the magnetization difference back to zero.

**ARGUED.** There is no uniform remainder rate from this compactness argument. It yields the lower direction and uses ferromagnetic order plus a common complex domain. A seam interpolation would require both the sign and a zero-free domain uniform in volume. Even their presence would leave the signed $`D^{-4}`$ error unpaid. Direct application fails the required precision.

## 6. A sharper check on the main proposal

**CHECKED · Keep both endpoints of each time interval.** There is a loss of six in the small-energy coefficient in (4). One can remove it without a spatial Markov assumption on the limiting state. The following is my calculation using the two-sided prediction method of §1. It supersedes (4) as a test. It also gives an example in which one cannot improve the time estimate alone.

Fix $`h`$ and $`0<t=e^{-E}<1`$ in the proof of §3. For the prediction vectors there, write $`f_i=\tau^i f`$. Take one offset and one parity. Its loss on a finite sum $`\sum_j p_j f_j`$ splits orthogonally by active interval. In fact a term is fixed by all projections of this class outside its own interval. Commutativity then puts different losses in orthogonal ranges. Translate an active interval to $`1,\ldots,h`$. The projection for just that interval fixes **both** $`f_0`$ and $`f_{h+1}`$. Subtract the best linear combination of those two from the whole partial sum before applying its loss projection. The loss is unchanged and its squared norm is bounded by the least squared residual. The endpoint Gram matrix tends to an invertible matrix since $`t<1`$.

As the spectral packet shrinks, the Gram matrix on all these times tends to $`K_{ij}=t^{|i-j|}`$. The residual Gram matrix $`C`$ is its Schur complement over the two endpoints. Its inverse has diagonal $`(1+t^2)/(1-t^2)`$ and neighboring entries $`-t/(1-t^2)`$, with zeros elsewhere. To check, expand

```math
|x_0|^2+\sum_{i=1}^{h+1}|x_i-tx_{i-1}|^2/(1-t^2).
```

The interior principal block of this precision is $`C^{-1}`$. This is a linear prediction calculation for the limiting Gram matrix. It assumes no Gaussian law for the gauge fields.

Sum the two parities and average the offset. Every possible starting site occurs with weight $`1/h`$. For $`p(z)=\sum_j p_j z^j`$ this bounds the limiting upper cost by

```math
\frac1h\sum_{s\in\mathbb Z}\sum_{i,j=1}^h \bar p_{s+i}C_{ij}p_{s+j}
 =\int_{\mathbb T}|p(e^{i\omega})|^2
 \frac1h\sum_{i,j=1}^h C_{ij}e^{i(i-j)\omega}\,\frac{d\omega}{2\pi}.
```

Use the same bumps as in §1.3 and take interior frequencies to zero. Since $`P_t(0)=(1+t)/(1-t)`$, the test reads

```math
b\le\frac{\mathbf1^* C\mathbf1}{hP_t(0)}
 =1-\frac{2\sum_{i=1}^h t^i}{h(1+t^{h+1})}.                  \tag{5}
```

Indeed $`(C\mathbf1)_i/P_t(0)=1-(t^i+t^{h+1-i})/(1+t^{h+1})`$ solves the tridiagonal equation with zero boundary values. For $`h=1`$ the right side is $`1-\operatorname{sech}E`$. For $`h=2`$, the constant vector is an eigenvector of the precision matrix with eigenvalue $`(1-t+t^2)/(1-t^2)`$. Dividing its inverse by $`P_t(0)`$ gives $`(1-t)^2/(1-t+t^2)`$, also obtained directly from (5). For the stationary Gaussian chain, independent of space at distinct spatial sites, conditional expectation of a linear reading on an omitted interval given the entire exterior is precisely its regression on the two neighbors. Thus equality holds in the cost calculation for full spatial coverage on that linear sector. The gaps between spatial blocks in §3 can only reduce the cost.

**CHECKED · Physical units.** If $`a h\to R>0`$, at $`E=a m`$ the right side tends to

```math
\Psi(mR)=1-\frac{2}{mR}\tanh(mR/2),\qquad \Psi(0)=0 .
```

At finite $`h`$ each subtracted row term is a ratio of hyperbolic cosines with smaller argument in the numerator, decreasing in $`E>0`$. In the limit $`\Psi`$ increases strictly from zero to one. Under the continuum assumptions in §1.4, a fixed $`0<b<1`$ therefore excludes positive energies below $`\Psi^{-1}(b)/R`$. Use strictly smaller test energies before taking limits. Since $`\Psi(x)=x^2/12+O(x^4)`$, the small-$`b`$ threshold improves from $`\sqrt{2b}/R`$ to $`\sqrt{12b}/R`$ to leading order. For a targeted $`mR=1`$, the limiting value to beat is about $`0.07577`$. This is a required comparison for the sufficient test. No value of $`b`$ was measured.

**CITED · Closest precursor to §§1–3.** [Yates, low energies at every time momentum, Lemma 3, Prop. 7, Thm. 9, Cor. 11 and p. 14](https://doi.org/10.5281/zenodo.25552311) already has the prediction map, time orthogonality, a finite polynomial numerator and a one-good-momentum-per-ball criterion. For three-dimensional SU(2) his parallel-class upper rate at time frequency $`\omega`$ is $`4|1-e^{i\omega-E}|^2`$. He discusses other colorings. The two-neighbor calculation in §1.3 divides that expression by $`1+e^{-2E}`$ for the same coloring. The main point here is the extension to physical blocks and the interval calculation (5). No priority claim for the momentum criterion.

## 7. Remove a rare set without assuming that a slow mode ignores it

[Tool card](https://github.com/jonathonreilly/math-tools/blob/main/tools/defect-localization.md) · [Yates, Thm. 1, Lemmas 4–5 and 7, Cor. 8](https://doi.org/10.5281/zenodo.25555998)

**PROVED · The single-coordinate method.** Take any probability on a finite product of standard Borel spaces, and $`H=\sum_e(1-E_e)`$ as in §1. For a subset of $`m`$ coordinates take $`0\le\phi_e\le1`$, $`E_e\phi_e\le q`$ almost surely, $`0<q<1`$. Put $`N=\sum\phi_e`$, and let $`K_e`$ bound the change of $`N`$ on changing coordinate $`e`$, including coordinates outside the subset. Choose $`q<\theta_0<\theta_1<\theta_2<1`$. Put

```math
I(x)=(\sqrt{x(1-q)}-\sqrt{q(1-x)})^2 .
```

For $`a,\lambda\ge0`$ with $`\lambda+2\sum_e\sinh^2(aK_e/2)\le m I(\theta_0)`$, every $`f`$ in the spectral subspace $`[0,\lambda]`$ satisfies

```math
\|\mathbf1_{\{N\ge\theta_2m\}} f\|^2
 \le\frac{\theta_1}{\theta_1-\theta_0}\,e^{-2a(\theta_2-\theta_1)m}\|f\|^2 .
```

This controls the mass of a normalized low mode, which a small probability by itself cannot do.

**PROVED · How to use the weight.** For $`\kappa>0`$ let $`g`$ be the positive root of $`g^2+(1-\kappa)g-\kappa q=0`$. The chord bound on $`1/(1+g-\kappa x)`$ gives conditional expectation at most one at $`x=\phi_e`$. Weighted Cauchy–Schwarz yields $`H\ge\kappa N-mg`$. Optimizing $`\kappa x-g`$ gives $`I(x)`$. Set $`G=e^{aN}`$, $`\Pi=\mathbf1_{[0,\lambda]}(H)`$. Expanding the squared resampling difference of $`Gf`$ costs the displayed sum of squared hyperbolic sines beyond $`\Re\langle G^2f,Hf\rangle`$. The key is to choose a unit approximate top eigenvector of **$`\Pi G^2\Pi`$**. Since $`Hf`$ stays in the band, this last inner product is then at most $`\lambda\|\Pi G^2\Pi\|+o(1)`$. The lower bound on $`H`$ forces the mean of $`N`$ under the squared weighted vector to be at most $`\theta_0m+o(1)`$. At least $`1-\theta_0/\theta_1`$ of that mass is below $`\theta_1m`$ in the limit. Bound the weight there and divide by its minimum on the bad set. Applying the inner-product step to an arbitrary band vector would be unjustified.

**PROVED · Wilson input.** Write the one-link log density as $`\beta a_e\cdot U_e+\mathrm{const}`$ on the unit three-sphere, with $`a_e`$ the sum of the six oriented staples in four dimensions. The conditional excess $`X_e=\beta(|a_e|-a_e\cdot U_e)`$ is stochastically dominated by $`\Gamma(3/2,1)`$, uniformly in the exterior and coupling. Indeed for $`s=\beta|a_e|>0`$ its density relative to that gamma law is proportional to $`\sqrt{(2-x/s)_+}`$. At $`s=0`$ the excess is zero. This measures excess above the best local action. Plaquette action can stay large even at zero excess.

### A direct transfer to the physical-block test

**CHECKED · Conditional reduction.** The cited localization theorem concerns $`H`$. Replacing $`H`$ there by the bounded $`B`$ of §3 would change the argument. Here is a direct alternative for $`B`$. On an even four-torus of volume $`V`$ as in §3 take $`\ell\ge23`$. Use eight link colors given by direction and parity of the sum of *transverse* starting coordinates. Each color has $`m=V/2`$ links, no two sharing a plaquette. Define the translation-invariant event

```math
\mathcal G=\{\text{in every color fewer than }m/3\text{ links have }X_e>8\}.
```

It has positive probability by a neighborhood of the identity. For each offset and parity, let $`P_s`$ denote the full-law redraw and $`P_s^{\mathcal G}`$ the redraw of the **same union** given its complement under $`\mu(\cdot\mid\mathcal G)`$. Under the constraint this last redraw need not factor by block. Average the conditioned losses as before to get $`B_{\mathcal G}`$. With $`D_{\rm bin}(x\|q)=x\log(x/q)+(1-x)\log((1-x)/(1-q))`$, put

```math
c=\tfrac38 D_{\rm bin}(1/9\|1/16)>0 .
```

For every $`f`$, using $`B[f]`$ for the quadratic form,

```math
B[f]\ \ge\ \mu(\mathcal G)B_{\mathcal G}[f|_{\mathcal G}]
     +\|\mathbf1_{\mathcal G^c} f\|^2-8e^{-cm/2}\|f\|^2.             \tag{6}
```

In particular, any bound $`0<b\le1`$ for the conditioned form at a nonzero grid momentum transfers at cost at most $`8e^{-cm/2}`$ in the rate. One may also assume the conditioned inequality only for the restrictions of the probes used in (1). The good grid point may depend on the probe and the box. After multiplication by $`V`$ the exponential error disappears at fixed cutoff, since $`V\|F_q\|^2`$ is bounded. This yields (5) with the original $`b`$.

**CHECKED · Proof of (6).**

1. Fix an offset. In a color, at most $`\rho m`$ links are missed spatially, where $`\rho=2[1-(\ell/(\ell+1))^3]<1/4`$. Each time parity originally contains $`m/2`$ links of that color, since every slice has equally many of either transverse parity. It misses at most $`\rho m/2`$. Thus each active set has at least $`3m/8`$ links. If a color fails the test, one parity has defect fraction at least $`(1/3-\rho)/(1-\rho)\ge1/9`$ among its active links.
2. Conditional on all links except those active ones of that color, their laws factor and their staples are fixed. Each defect probability is at most $`2^{3/2}e^{-4}<1/16`$ by the gamma moment at $`1/2`$. The exponential Markov bound optimized over the Bernoulli moment gives probability at most $`e^{-cm}`$ for the fraction just found. Condition down to the complement of the entire parity redraw. Union over eight colors. Partition $`\mathcal G^c`$ into disjoint $`A_+,A_-`$ according to a witnessing parity, breaking ties deterministically. Then $`P_s\mathbf1_{A_s}\le8e^{-cm}`$ even though the tie rule can depend on the entire field.
3. In $`\|f-P_s f\|^2`$ keep the integrals over $`\mathcal G`$ and $`A_s`$. On $`\mathcal G`$ the best exterior predictor is $`P_s^{\mathcal G}`$, which gives the first term after summing and averaging. On $`A_s`$, $`\|\mathbf1_{A_s}P_s f\|^2\le8e^{-cm}\|f\|^2`$ by exterior measurability. Expand the square, discard its last positive term and use Cauchy–Schwarz over the two parities. The cross term costs at most $`8e^{-cm/2}\|f\|^2`$. Average offsets. Restriction to $`\mathcal G`$ preserves momentum, and the conditioned form is translation invariant after averaging.

**CHECKED · Fast rejection of a tempting next step.** On even tori take center-valued links $`U_2(x)=(-1)^{x_1}I`$, identity in the other directions. Every $`12`$-plaquette is negative, all others positive. At each link at most two of the six incident faces are negative, so the current link maximizes its conditional action and **every $`X_e=0`$**. Thus $`\mathcal G`$ contains extensive curvature as well as sparse defects. No pointwise small-field expansion on $`\mathcal G`$ follows. The example says nothing about the probability or stability of that configuration under joint redraws.

**ARGUED · Fourth tool to try.** Test the conditioned form against a smoothed flux or a coherent twist localized near such a sheet, allowing its position to vary and projecting onto a small nonzero momentum. A quotient tending to zero would obstruct this conditioned estimate if the required infinite-volume and cylinder quantifiers are met. The gain in (6) is permission to discard one specified extensive bad set at a uniform cost. It supplies neither a positive $`b`$ nor a bound on an arbitrary rough region. The unknown estimate is still for the interacting Wilson law.

## 8. Control the actual action even between arbitrary end states

[Updated card](https://github.com/jonathonreilly/math-tools/blob/main/tools/plaquette-moments-2026-12-24.md) · [Yates, thermal plaquette tails, Lemmas 1–2 and Thm. 3](https://doi.org/10.5281/zenodo.25549767) · [sparse grids, Lemma 1](https://doi.org/10.5281/zenodo.25552433)

**PROVED · Ingredients.** The first paper controls the operator norm of exponential insertions in a three-dimensional Wilson transfer, including spatial marks in one row or a whole section. The second bounds marked periodic expectations in three dimensions using Schatten Hölder. **CITED.** The existing library entry *Joint plaquette tails from convolution order*, dated 26 December, already has the four-dimensional scalar estimate and the connected-set count. I retain those in the updated entry. The useful extra conclusion here is a **relative Schatten estimate for an arbitrary marked strip**. It permits removal in an operator comparison before knowing the density of low states.

**CHECKED · Set-up.** Take any rectangular periodic spatial section in four-dimensional SU(2), side lengths at least three, $`\beta>0`$, $`d_p=1-\Re\mathrm{Tr}(U_p)/2`$. Use the symmetric one-step Wilson transfer $`T`$ including the temporal gauge integral, with half the spatial action on each end. On a strip of $`n\ge1`$ steps write $`M(F)`$ for the kernel of $`T^n`$ with $`F`$ inserted before integration. Mark distinct temporal plaquettes or spatial plaquettes **strictly inside** the strip. For $`F=\exp(\beta\sum_{p\in S}\theta_p d_p)`$, $`0\le\theta_p<1/2`$, define $`C(S)=\prod_{p\in S}(1-2\theta_p)^{-3/4}`$. Then for each integer $`r\ge1`$ with $`2rn\ge3`$,

```math
\|M(F)\|_{2r}\le C(S)\|T^n\|_{2r},\qquad
 \|M(F)\|_{\rm op}\le C(S)\|T^n\|_{\rm op}.                 \tag{7}
```

Here $`\|K\|_p=(\mathrm{Tr}|K|^p)^{1/p}`$. More generally the same right sides times $`c_0`$ work for an insertion of modulus at most $`c_0 F`$. For marks containing a common direction use $`\prod(1-\theta_p)^{-3/2}`$ up to $`\theta_p<1`$.

**CHECKED · Derivation.** For the common axis, rotate a periodic box to make that axis time. A marked convolution of coupling $`x`$ becomes one at $`y=(1-\theta)x`$. Its eigenvalue on the dimension-$`j`$ representation is $`a(x)I_j(x)/I_1(x)`$ before the change, $`a(x)=2e^{-x}I_1(x)/x`$. The ratio $`I_j/I_1`$ increases since each successive quotient $`I_{l+1}/I_l`$ is the mean of $`u`$ in density proportional to $`e^{xu}(1-u^2)^{l-1/2}`$ on $`[-1,1]`$, with derivative a variance. Substituting $`v=x(1-u)`$ in the Haar integral shows $`x^{3/2}a(x)`$ increases. Hence the new convolution lies between zero and $`(1-\theta)^{-3/2}`$ times the old one in operator order. Tensor, compress to gauge invariants, and sandwich by the spatial half-weights. Min–max bounds each modified layer's Schatten norm of order the period by the corresponding factor times the original norm. Trace Hölder then bounds the partition-function ratio by the product. Multiplying the order inequalities for different layers would be invalid. For general faces take four copies of the insertion, each retaining one direction and doubling the retained tilts. Each face occurs twice. The geometric mean is the desired insertion, so ordinary Hölder gives $`C(S)`$ in the periodic box.

Now expand $`\mathrm{Tr}[(M(F)^*M(F))^r]`$. This glues $`2r`$ strips alternately reversed and forward. The action is reflection invariant, all marks stay distinct, and the denominator is exactly $`\mathrm{Tr}\,T^{2rn}`$. Use the periodic comparison and take the $`2r`$-th root. For a dominated insertion take absolute values in the path integral. The kernels are bounded on finite Haar space, so passage to operator norm follows by letting $`r`$ grow. This last step allows sign-changing end vectors in the resulting norm bound. It does **not** control a ratio to a small matrix element for fixed endpoints.

**CHECKED · What it buys on the actual SA cylinder.** Set $`n=D\ge3`$, spatial periods $`2D`$. Reject a strip if some link-connected set of $`j\ge J=\lceil10\log D/\log4\rceil`$ eligible faces has average $`\beta d_p\ge32`$. A face has at most 20 neighbors. A deterministic traversal of a spanning tree gives at most $`48D^4\,400^{j-1}`$ possibilities. At $`\theta=1/4`$ the factor per face including Markov's inequality is $`q=2^{3/4}e^{-8}`$, and $`400q<1/4`$. Thus

```math
\eta=\frac{48D^4}{400}\sum_{j\ge J}(400q)^j
      \le \frac4{25}D^{-6}.
```

By (7), positivity of kernels and the union bound, the discarded kernel costs at most $`\eta\|T^D\|_p`$ for every even Schatten index and operator norm. The same periodic calculation bounds the rejected fraction of the one-period trace by $`\eta`$.

Let $`K=M(\mathbf1_{\rm kept})`$, symmetric by reflection. Let $`z`$ be the integral of its diagonal by path gluing. Put $`\tilde h=2\log z-\log\|K\|_2^2`$. Then $`1-\eta\le z/Z_D\le1`$ and $`1-\eta\le\|K\|_2/\|T^D\|_2\le1`$, using kernel positivity for the upper bounds. Therefore

```math
|h_D-\tilde h|\le -2\log(1-\eta).                             \tag{8}
```

There is no even-$`D`$ requirement. For a **lower** estimate on $`z`$ only the small probability is needed. The new part of (7) is the simultaneous operator control, including matrix elements in excited states. An absolute target of $`\tilde h\le0.009`$ would suffice already for $`D\ge3`$, by (8). The restricted kernel need not be positive semidefinite. I use no reconstruction or eigenvalue ordering for it.

**ARGUED · Fifth tool to try.** Perform the exchange in §2 on the restricted strip and charge (8) only at the end. Inspect whether the exchange creates a newly forbidden connected set across a modified wall. If it does, a proof that swaps preserve the restricted ensemble fails at that step. The cut still allows isolated rough plaquettes, weak coherent curvature spread over a large area and global holonomies. Large connected *action* is controlled on the actual physical boxes. Smallness of the **partition-function defect** there is open.

### How to combine the swap and the cut without a seam error

**CHECKED · Correction to the naive combination.** The cut sees the whole strip. Its kept kernel need not split into two independent half-strips. There is a direct way around this, also for odd $`D`$. Use slices at times $`0,j`$, $`1\le j<D`$, for instance $`j=\lfloor D/2\rfloor`$. Write $`U=T^j,\ V'=T^{D-j}`$. The full joint density is $`J(x,y)=U(x,y)V'(x,y)/Z_D`$. For the four edges of the square in the swap integral, color them alternately $`U,V',U,V'`$ and reverse the colors for a second integral. Their integrands have geometric mean equal to the integrand of $`Z_D^2 A(J)`$. Each integral is $`\mathrm{Tr}(UV'UV')=Z_{2D}`$. Cauchy–Schwarz gives

```math
A(J)\le e^{-h_D}.
```

For the law $`J_g`$ of the same two slices conditioned on **any** event of probability $`p>0`$, the measure inequality $`J\ge p J_g`$ implies $`A(J)\ge p^2 A(J_g)`$, since there are four square roots. The good event in §8 has $`p\ge1-\eta`$. Thus with the hypotheses of (3) verified **under the kept law**, for records of law $`R_g`$ and directional error $`\epsilon_g`$, it suffices to show

```math
(1-\eta)^2\left[1-\left(\sqrt{1-A(R_g)}+4\sqrt{\epsilon_g}\right)^2\right]
 \ \ge\ e^{-1/100}.                                             \tag{9}
```

For $`D\ge3`$, the budgets $`1-A(R_g)\le0.003,\ \epsilon_g\le10^{-4}`$ still work. Indeed $`1-\eta\ge1-4/(25\cdot729)`$, the squared parenthesis is below $`0.009`$, and $`e^{-0.01}\le1-0.01+0.01^2/2`$. No estimate on the number of states or an assumption that the construction selects even periods entered (9). The missing parts are actual four-dimensional conditional independence to this accuracy and near independence of the two records in swap affinity. A proof by an involution must still check that the event is preserved or charge its failures.

## 9. A way to disprove a proposed closure before investing in it

**CITED.** [ALLVERSE Team, arXiv 2612.38610, §§2–7, especially Thm. 5 and Props. 6–7](https://arxiv.org/pdf/2612.38610#page=5). The PDF is dated the 23rd, in the 24th announcement. Page 16 describes the assistance. [Tool card](https://github.com/jonathonreilly/math-tools/blob/main/tools/stable-coefficients.md).

**PROVED · Keep the band just below the leading power.** Write $`G=\sum g_n(Q)V^n`$, $`g_n\in\mathbb C[Q]`$, $`\deg g_n\le n^2/4`$. For each fixed $`j\ge0`$ suppose $`[Q^{k^2-j}]g_{2k}=h_j`$ for all sufficiently large $`k`$, with a threshold allowed to depend on $`j`$. If any finite collection of distinct mixed derivatives of $`G`$, including order zero among the allowed orders, obeys a nonzero polynomial relation over $`\mathbb C(Q,V)`$, then

```math
\sum_{d=0}^D p_d(j) h_{j+d}=0 \quad(j\ge0)
```

for polynomials $`p_d`$ not all zero. The leading power alone is misleading. Every series supported on $`m=\lfloor n^2/4\rfloor`$ in bidegree $`(m,n)`$ is killed by $`(4\theta-\delta^2)(4\theta-\delta^2+1)`$, where $`\theta=Q\partial_Q,\ \delta=V\partial_V`$.

**PROVED · How to extract the recurrence.** Use the Euler derivatives $`U_{ab}=\theta^a\delta^bG`$. The triangular changes of coordinates on a finite rectangle are invertible. Clear denominators and choose a relation of least degree in the $`U`$'s. Its gradient evaluated on the series cannot vanish, by minimality in characteristic zero. Take the first nonzero layer $`V^s`$ of that gradient, with entries $`\sum_d c_{abd}Q^d`$. Truncate each series just before $`V^{2k}`$. At order $`2k+s`$ the Taylor expansion can include at most one discarded tail, appearing linearly with this gradient. Terms with only truncated factors have $`Q`$-degree at most

```math
C+\big((2k-1)^2+(s+1)^2\big)/4.
```

Indeed, under the cap $`2k-1`$, concentrating the total order into the fewest factors maximizes the sum of squares. For fixed $`j`$ this misses $`k^2-j`$ when $`k`$ is large. Reading this coefficient now gives

```math
\sum_{a,b,d} c_{abd}(k^2-j-d)^a(2k)^b h_{j+d}=0 .
```

It holds for every sufficiently large $`k`$, hence coefficientwise in $`k`$. For each fixed $`d`$ the change $`(k,j)\mapsto(k^2-j-d,2k)`$ is invertible polynomially. Some coefficient gives a nontrivial recurrence.

**PROVED · Why the three-dimensional Ising application works.** With plus exterior and zero field count runs of minus spins along $`x,z,y`$ by $`p,q,r`$. Each run costs two broken bonds. In the ratio to the all-plus weight each term is $`Q^pV^{q+r}`$ with $`Q=e^{-4K_x},\ V=e^{-4K_\perp}`$. Use $`F`$ for the coefficientwise limit of the log of that sum divided by volume. At transverse order $`2k`$ the extremal shape fills a $`k`$-by-$`k`$ square transverse to $`x`$. For $`j<k`$, splitting the budget among layers or log factors loses too much area. The bounding rectangle has sides $`k+d,k-d`$, costing $`d^2`$, and the remaining losses are four independent corner partitions. For both $`F`$ and $`\exp F`$ the generating series of the resulting $`h_j`$ is

```math
H(z)=\sum_{d\in\mathbb Z}z^{d^2}\prod_{l\ge1}(1-z^l)^{-4}.
```

It has integer coefficients, radius one, and growth faster than every pole at one, already from arbitrarily many factors of the product. By Pólya–Carlson it has the unit circle as a natural boundary. The recurrence would give a linear differential equation with polynomial coefficients, hence at most finitely many finite singularities. This proves algebraic independence, separately for each family. The diagonal specialization $`Q=V`$ is outside this conclusion.

**CHECKED.** The first counts are $`1,6,22`$. At deficit two the unshifted square gives four one-part partitions of size two plus ten pairs of unit parts distributed over four corners. The two shifted rectangles each allow four cuts of size one. This also shows concretely what the leading-power test throws away.

**ARGUED · Fast rejection test.** For a proposed finite algebraic closure of anisotropic Wilson responses, first identify two independent expansion variables, then ask whether fixing transverse order bounds longitudinal degree at all. Unbounded representation labels, repeated sheets and signed cancellations make a compact Ising-like band a substantive extra claim. Failure of that degree bound stops this test. Even success would obstruct a particular exact closure, leaving inequalities and the one-parameter trajectory untouched. I would keep this as a diagnostic.

## 10. Replace the remaining record affinity by a redraw estimate

**CITED · Precedent.** The 22 December library entry [within-label purity](https://github.com/jonathonreilly/math-tools/blob/main/tools/label-purity-2026-12-24.md), building on [the C241 bridge](https://github.com/nihilist-narwhal/yang-mills/blob/89789ccddce611f1d4f8fb92f65bbecbbb62f37c/codex/research/241-bridge.md), already uses the rank-one projection onto the square root of the conditional midpoint law. The additional step is to use a Dirichlet form on the first record, combining the angle from §5 with the exchange test. The result works even when the law of the two records has no transfer interpretation.

**CHECKED · Exact identity.** Take either the two records under the kept law in (9), or two slices under the original law. Write their joint law as $`R(dc,dy)=r(dc)p_c(y)\nu(dy)`$ with measurable densities on standard Borel spaces and common sigma-finite $`\nu`$. Use

```math
u_c=\sqrt{p_c},\quad F_c=u_c\otimes u_c,\quad
 k(c,c')=\langle u_c,u_{c'}\rangle^2 .
```

Here $`F_c`$ is a unit vector in the Hilbert space of Hilbert–Schmidt operators. Expanding the four square roots gives

```math
A(R)=\|\mathbb E_r F\|^2,\qquad 1-A(R)=\operatorname{Var}_r F .
```

Choose any stationary reversible update $`K`$ of $`r`$ and $`C'\sim K(C,\cdot)`$ with $`C\sim r`$. Assume a rate $`\lambda>0`$ in $`\langle g,(1-K)g\rangle\ge\lambda\operatorname{Var}g`$ just for the scalar coordinates of $`F`$ in one orthonormal basis. Sum and use Parseval. Then

```math
1-A(R)\le \frac{\mathbb E[1-k(C,C')]}{\lambda}.                  \tag{10}
```

All quantities in the numerator are bounded. A small overlap can be charged at its probability. For opposite full slices with even $`D`$, $`k(x,x')=T^D(x,x')^2/(T^D(x,x)T^D(x',x'))`$. Thus this numerator compares two **locally related** boundary conditions with their own diagonal normalizations. The independent redraw recovers the unknown exactly and gives no simplification.

**CHECKED · Two ways of keeping part of a record.** Let $`P_i`$ condition on $`B_i=B_i(C)`$ for $`i=1,2`$. Assume the maximal correlation of the two retained sigma fields is at most $`c<1`$, meaning $`|\langle g_1,g_2\rangle|\le c\|g_1\|\|g_2\|`$ for centered functions on the respective fields. Let

```math
d_i=\mathbb E_C\operatorname{TV}\big(p_C,\mathbb E[p_C\mid B_i]\big).
```

On centered functions, the squared norm of addition from the direct sum of the two ranges is at most $`1+c`$ by expanding the square. Composing addition with its adjoint gives $`P_1+P_2`$. Thus $`K=(P_1+P_2)/2`$ has rate at least $`(1-c)/2`$. For each redraw the mean of $`1-k`$ is the squared residual after optimal prediction of $`F_C`$ from $`B_i`$. Try the projector made from the density $`\mathbb E[p_C\mid B_i]`$. Since $`2(1-\langle\sqrt p,\sqrt q\rangle^2)\le4\operatorname{TV}(p,q)`$,

```math
1-A(R)\le \frac{4(d_1+d_2)}{1-c}.                             \tag{11}
```

For example $`c\le1/2`$ and each $`d_i\le 3/16000`$ meet the $`0.003`$ budget in (9). One can obtain $`d_i`$ by an averaged conditional exchange between the discarded part of the first record and the far record given $`B_i`$. The whole construction can also be used directly on two unequal slices by (9)'s preceding inequality, dispensing with the first reconstruction if (10) is affordable on full slices.

**CHECKED · Independent controls.** Take a fair sign $`C`$ and a sign $`Y`$ with $`\Pr(Y=C\mid C)=(1+s)/2`$. Opposite values of $`C`$ give $`k=1-s^2`$, so $`1-A=s^2/2`$. A kernel that flips with probability $`p>0`$ has rate $`2p`$ and numerator $`ps^2`$, giving equality in (10). At the other extreme a random change of gauge of $`C`$ alone preserves the far law for disjoint gauge-invariant records. It can move every link, yet both the cost and the rate on nonconstant invariant readings vanish. A retained common bit gives $`c=1`$, also fatal.

**ARGUED · Sixth tool to try.** First test (10) on the wall records in (9). Use two staggered deletions, or a mixture over spatial shifts when two deletions retain exactly the same edges. Look for a winding observable nearly readable after every deletion. A small rate on such an observable obstructs an unrestricted Poincaré bound. To reject the weaker coordinate test one must still exhibit overlap with the relevant conditional laws. Disjointness of retained links by itself gives no angle estimate. The new obligations are an upper bound on the average response of the far law to the redraw and a lower bound on its rate in the **same** record measure. Neither estimate follows from (8).

## 11. Which direct claims change the target?

### Removing a large prefactor from even-time correlations

**PROVED.** [Eriksson, §7, Lemma 9 and Thm. 10](https://doi.org/10.5281/zenodo.25550816) · [Tool card](https://github.com/jonathonreilly/math-tools/blob/main/tools/even-time-decay.md). For a bounded symmetric operator $`T`$ fixing a unit vector $`\Omega`$, suppose a family $`v`$ with dense linear span satisfies

```math
\left|\langle v,T^{2j}v\rangle-|\langle v,\Omega\rangle|^2\right|
 \le C_v r^{2j}
```

for all sufficiently large $`j`$ depending on $`v`$, with one common $`r>0`$. Then $`\|T-P_\Omega\|\le r`$. Write $`S=T-P_\Omega`$. For $`j\ge1`$ the left side is $`\|S^jv\|^2`$. Thus the set of vectors with $`M_v=\sup_{j\ge0}\|S^jv\|/r^j<\infty`$ contains the tested family and is linear. On it, Cauchy–Schwarz gives $`\|S^jv\|^2/r^{2j}\le\|v\|M_v`$ for every $`j\ge0`$, so $`M_v\le\|v\|`$. Use $`j=1`$ and continuity. The initial correlation identity itself need not hold at $`j=0`$.

**CHECKED.** The spectral argument before §1 even allows unbounded subsequences. This removes constants separately at each volume if the exponent is uniform. It cannot pay for many states in a trace. Take $`T=\operatorname{diag}(1,r,\ldots,r)`$ with $`N`$ copies of $`0<r<1`$. Then $`h_D=2\log(1+Nr^D)-\log(1+Nr^{2D})`$, unbounded as $`N\to\infty`$ at fixed $`D`$. A bound available only to time $`D`$ also misses the hypothesis. The method is worth retaining for a direct reconstructed gap, with the density condition checked.

### Coupling conventions and scale

**CITED / CHECKED.** In the table, the comparison coupling $`\beta_W`$ multiplies $`\mathrm{Re\,Tr}/N`$. These are the authors' claims. I checked the conversions and the kinds of conclusions. The reported formalizations, numerical certificates and full proofs were outside this scan.

| Source | Representative result in four dimensions | Consequence for this lane |
|---|---|---|
| [Eriksson, Thm. 1 and §2.1](https://doi.org/10.5281/zenodo.25550816) | SU($`N`$) periodic spatial tori of side at least two, contraction off vacuum by $`1/2`$ for $`0<\beta_W\le\log(393/392)/4`$. | Physical transfer in lattice units at strong coupling. |
| [Eriksson, (7), §1 and Prop. 4.2](https://doi.org/10.5281/zenodo.25550843) | With $`N\beta\,\mathrm{Re\,Tr}`$, $`\beta_W=N^2\beta`$. The unfixed SU(2) Langevin log-Sobolev threshold $`1/36`$ becomes $`1/9`$. | A different dynamics, with a fixed bounded coupling range. |
| [Eriksson, Table 1](https://doi.org/10.5281/zenodo.25605921) | The SU(2) gap thresholds $`\sqrt3/36,\sqrt3/28`$ become $`\sqrt3/9,\sqrt3/7`$ respectively for unfixed and axial formulations. | The axial claim uses boxes with free boundary. Neither number extends the lane's $`0.816009490`$ bare range. |

**CITED.** [MathePhysics, weak coupling, introduction](https://github.com/MathePhysics/Yang-Mills-Slop/blob/ccc2ef59bc5a1b9bc60b90b8b4d1524b7b632289/docs/SU-N-weak-coupling-note.pdf) gives an **upper** gap estimate $`C_{d,N}t^{2/(d+3)}`$ for pure SU($`N`$) at $`\beta=N/t^2`$ in its notation, $`d\ge3`$, as $`t\to0`$. A shrinking upper bound in lattice units is compatible with a positive mass after dividing by a shrinking spacing. It gives no physical lower bound. The [two-slab note, opening spectral statement](https://github.com/MathePhysics/Yang-Mills-Slop/blob/ccc2ef59bc5a1b9bc60b90b8b4d1524b7b632289/docs/unitary-gaplessness.pdf) cites gaplessness for U($`N`$) in four dimensions in even periodic limits at fixed spacing, finite $`N`$ and $`\beta\ge10^4`$ multiplying $`N\,\mathrm{Re\,Tr}`$. The testing fields include $`\mathrm{Im\,Tr}(P_{jk})`$.

**CHECKED.** For SU(2) each trace is real, and the continuous central phase rotation used for U($`N`$) leaves the determinant-one group except at a discrete set of phases. The proposed reading vanishes identically. This is a useful negative control for the photon question in the roadmap. It gives no general exclusion of an emergent massless sector.

### A finite-rank shortcut fails on a single Wilson plaquette

**CITED.** [Yaao Wang, Thms. 2.1, 2.2 and 3.1, pp. 4–8](https://doi.org/10.5281/zenodo.25601614) uses four spectral values in a reconstruction argument. Step P0 treats the algebra of invariant observables on finitely many links as finite dimensional. P2 appeals to moment determinacy for closure. Theorem 2.2 already assumes the restriction of the transfer spectrum to the specified shell.

**CHECKED · Counterexample to the bridge.** On any ordinary finite SU(2) box with one nondegenerate plaquette, $`x=\mathrm{Re\,Tr}(U_p)/2`$ has full support on $`[-1,1]`$ at finite $`\beta_W`$. Under independent Haar links the product is Haar and the density is $`2\sqrt{1-x^2}/\pi`$. The finite Wilson density is strictly positive relative to product Haar. Every nonzero polynomial in $`x`$ therefore has strictly positive squared norm. The moment matrices $`(\mathbb E x^{i+j})_{0\le i,j\le n}`$ have rank $`n+1`$ at every order. The law is determinate by polynomial density on a compact interval. Thus both finite dimensionality and the implication from determinacy to finite rank fail here. A separately defined four-atom sequence can have its own recurrence, but one would have to prove its identification with the Wilson observables and transfer spectrum. I found no such step. This paper stays in the screened inventory without an assistance attribution.

### A repair note worth separating from a lab theorem

**CITED.** [Pei, §§3–8](https://doi.org/10.5281/zenodo.25583534) responds to a challenge to estimate (9.7) in an earlier OpenAI square-lattice FK manuscript. The issue is where a mixed second difference supplies a power saving that would be false for the undifferenced quantity. The note lists inputs it assumes and explicitly limits the repair to part of the argument. See also the [backbone calculation](https://doi.org/10.5281/zenodo.25582845) and [height-function route](https://doi.org/10.5281/zenodo.25556989). I have not adjudicated the audit. **ARGUED.** Apply the same adverse test to §1.1. Drop both differences and a constant cylinder keeps its full mass at zero momentum. The very first uniform summability estimate fails, exactly where the powers of $`1-z`$ disappeared.

## 12. Reading order, coverage and limits

**ARGUED · First calculation.** I would start with (5) in §6, with (6) as an optional restriction, and look for a failing two- or three-loop linear combination as in §1.4. For the finite-torus route start with (10) on the grid records. The quickest way to learn whether a wall loses its information is to test deletions on a winding observable. Keep the same unconditioned or conditioned law in the numerator and denominator. If an unrestricted rate fails, examine the projection of that reading on the conditional far laws. A slow degree of freedom that the far law cannot see need not hurt (10).

**CHECKED · Where to read.** The three-column queue (`work/ai-papers.tsv`, kept on the Mac mini) has no header. The evidence ledger (`work/ai-evidence.tsv`, kept on the Mac mini) gives ID, source, day, credit type and locator in the same order. All screened records (`work/screened.tsv`, kept on the Mac mini) have ID, link, title, source, day and credit type, with a dash for no queue entry. Deduplication decisions (`work/dedup.tsv`, kept on the Mac mini), additional holds (`work/review-holds.tsv`, kept on the Mac mini) and credit changes (`work/decisions.tsv`, kept on the Mac mini) are separate. A screen used metadata, an abstract, a manuscript search or a release description. The close readings in the report concern the specified passages. The totals count surviving bibliographic records and include new expositions, notes and qualifying versions. They do not measure original discoveries, correctness or full-paper reviews.

| Collection | 23 Dec screened | 24 Dec screened | Total screened | 23 Dec queued | 24 Dec queued | Total queued |
|---|---:|---:|---:|---:|---:|---:|
| [Jordan–Longpre project](https://github.com/formal-math-library/quantum-topology/tree/4934c65b02a1a91fbdcd7ddc4a69bfd1e335ccbf/wiki/papers) | 421 | 0 | 421 | 421 | 0 | 421 |
| [arXiv](https://arxiv.org/list/math/2026-12), all categories in the two serial ranges | 1,536 | 2,009 | 3,545 | 65 | 640 | 705 |
| [Hexagon](https://hexagonmath.org/search) | 255 | 541 | 796 | 246 | 533 | 779 |
| GitHub releases and manuscripts (`work/github.tsv`, kept on the Mac mini), excluding the first row above | 251 | 509 | 760 | 124 | 380 | 504 |
| [DataCite](https://commons.datacite.org/), including Zenodo | 1,366 | 843 | 2,209 | 1,184 | 657 | 1,841 |
| [MathPreprints](https://mathpreprints.org/u/davegoel/) | 2 | 22 | 24 | 2 | 22 | 24 |
| [World Research State](https://worldresearchstate.com/research/) | 0 | 233 | 233 | 0 | 0 | 0 |
| **Total** | **3,831** | **4,157** | **7,988** | **2,042** | **2,232** | **4,274** |

**CHECKED · Lab ordering.** Rows 1–421 are the new expositions from the Anthropic collaboration, often about earlier mathematics. All 421 article files matched the Git blob identifiers in the saved project listing. There are 421 paired background files. Rows 422–424 are the [Glazer-hosted releases](https://github.com/elliotglazer/astra-6-3-math/tree/d87f42291d2e300ae24c81f3b6434f2847a1a427). Then come selected explicit model contributions and papers connected to previous lab results. For example [Conti and Marigliano](https://arxiv.org/abs/2612.39756) credit the discovery of the proof, the [Sato–Tate project](https://github.com/OmoriRay/Maximal-Sato-Tate-Wasserstein/blob/v3.1.0/README.md) lists model contributors, and [Lempers](https://arxiv.org/abs/2612.39306) describes assistance with the candidate proof. The [substitutional implication paper](https://arxiv.org/abs/2612.39472) credits its main proof in the abstract. The [Edwards–Anderson paper](https://arxiv.org/pdf/2612.39737#page=6) distinguishes the initial assisted results from rewriting and checking. Those credits do not establish publication by a lab. For the lab and formalization sources themselves see §4 and the dated heads (`work/heads.tsv`, kept on the Mac mini).

**CHECKED · What qualifies.** I included assistance with discovery, verification, formalization, code, figures, references, translation or writing. A paper about a learning system needed a separate mathematical, statistical or physical contribution. Automated theorem proving alone, a citation to someone else's AI result, a model name in a license or the author's publication rate did not establish assistance. In particular [the geometry paper](https://arxiv.org/abs/2612.38870) cites earlier work. I found no independent credit there. I kept the 233 WRS papers out of the queue for lack of evidence in the downloaded texts. The site's [invitation to use an assistant](https://worldresearchstate.com/solve/) does not establish authorship of those articles.

**CHECKED / ARGUED · Evidence strength.** The 773 platform tags are 519 primarily generated and 254 mixed. Six more Hexagon works had text evidence. Across sources there are 674 project credits, including the 421 topology entries, and 408 series credits. The latter include 404 Brandon Yates papers linked to the program-wide declaration in [the slow-momenta paper, p. 13](https://doi.org/10.5281/zenodo.25556008) and four Goel records. I found paper-level declarations in 32 more of the Yates papers. Project and series rows are inferences from explicit statements about the work as a whole. They are the main attribution uncertainty. The remaining labels range from direct disclosure to a model named in a context suggesting assistance. An automatic text hit can misclassify a citation. Absence of a hit cannot establish human-only work.

**CHECKED · Second pass.** I searched the saved text again with different normalization, checked disputed credits in individual manuscripts and inspected release companions as data. Eight records with inconclusive main PDFs had review or assistance evidence in the accompanying archive. Seven in the same group remained unconfirmed. Two [p-adic](https://github.com/zianyan233/cui-ma-padic-cantor-waring/blob/v1.0.0/README.md) [releases](https://github.com/zianyan233/hare-vavra-padic-decimation/blob/v1.0.0/README.md) have explicit README evidence in addition to irrelevant license matches. Examples at opposite ends of the inclusion rule are a [bibliographic lead](https://arxiv.org/abs/2612.39616) and [AI-written proofs of known Erdős bounds](https://github.com/Nursec22b/erdos-112-hunter-bounds/blob/18a033fe2b23e203af0d55b5c96f2c51d172cab2/README.md). The latter is a short research note. It leaves the underlying open problem open.

### Reconstructing the catch-up

**CHECKED · arXiv.** I used the announcement batch, which can differ from the date on the PDF. On the 23rd the range was 2612.35529–2612.37755, 2,227 serials. The 24th was [2612.37756](https://arxiv.org/abs/2612.37756)–[2612.39769](https://arxiv.org/abs/2612.39769), 2,014 serials. The [next announcement](https://arxiv.org/abs/2612.39770) is covered by the 25th scan. The 23rd figures here include rescreening of records that never reached the earlier queue. That avoids assuming that every earlier negative was right. The 23rd metadata came from the neighboring manifest. The nine Atom batches for the 24th contain every serial exactly once and one sentinel on each side.

**CHECKED.** A separate HTML parser on 20 recent lists and the continuation of computer science found 2,254 distinct IDs on the 23rd and 2,039 on the 24th. Three in-range serials absent from the corresponding listing sets were 2612.35832, already seen, and [2612.38582](https://arxiv.org/abs/2612.38582) and [2612.39710](https://arxiv.org/abs/2612.39710), both included via Atom. Of the 27 other IDs on the 24th, nine fall inside the previous day's range. The 46 distinct IDs outside both were earlier serials and were not counted as new submissions. A follow-up Atom request for eight of those earlier serials hit HTTP 429. See listing differences (`work/listing-review.tsv`, kept on the Mac mini) and independent source counts (`work/inventory.log`, kept on the Mac mini).

**CHECKED.** The supplied seen file (`work-seen.tsv`, kept on the Mac mini) contains every triple in the neighboring queues of 23, 25 and 26 December, 1,028, 1,241 and 1,804 respectively. Filtering used identifiers, normalized URLs and titles, known mirrors, version aliases and DOI parent records where available. The 23rd serial range had 687 exact prior IDs and the 24th had none. I excluded restricted cryptanalytic research from the substantive scan and queue. The crypto-notes check was confined to publication metadata. Exact and normalized duplicate checks cannot detect every retitled or independently hosted version.

**CHECKED · Text coverage.** Among the 3,545 retained arXiv records, 3,219 have an indexed search record and 395 have local text, with overlap. The union is 3,532. Indexed searches returned matching passages or a search record with no matches. They are weaker than full readings. Two of the 15 entries in the original missing-text log (`work/axmiss.tsv`, kept on the Mac mini) were recovered, 2612.39108 and 2612.39427. The 13 remaining metadata-only entries are in vision, robotics or AI. The second-pass log (`work/rescreen.log`, kept on the Mac mini), credit checks (`work/credit-hits.tsv`, kept on the Mac mini) and archive results (`work/companion.log`, kept on the Mac mini) preserve the distinction.

**CHECKED · Other dates and failures.** I used dated Hexagon records, repository changes through the end of 24 December UTC, and DataCite registration time. A registration can postdate a manuscript by days or longer. Of 1,067 dated Hexagon rows, 515 are from the 23rd and 552 from the 24th. The retained set has 700 first versions and 96 later versions. The GitHub search produced 1,197 candidate groups with 1,194 saved change lists. For three gaps I revisited the commit comparisons. One had no changed files. For two, comparison from the parent returned 404 and comparison from the first available commit succeeded. It can miss changes in that first commit. I checked the READMEs and the available article sources. Public GitHub searches, histories, file limits and researcher-name searches are incomplete.

**CHECKED.** The broad DOI pass was interrupted. Additional date slices and smaller retries recovered missing pages and two assisted geometry proofs, [symmetric Venn diagrams](https://doi.org/10.5281/zenodo.25608251) and [polyhedral genus](https://doi.org/10.5281/zenodo.25605825). Across all subjects the saved four broad publication types contain 23,879 distinct IDs on the 23rd and 23,273 on the 24th. The original broad queries reported 23,931 and 23,273 respectively. A separate credit search yielded 4,452 and 3,937 distinct IDs, with the later 24th query advertising 3,943. Live pagination moved. These overlapping raw hits are excluded from the headline counts until selected and deduplicated. The scan cannot certify all releases or undisclosed AI use. No paid service, new account or owner action was needed.

**CHECKED · Reproducibility.** Evidence locators are relative to the saved retrieval folder under work. A locator of “metadata” means the arXiv catalog (`work/arxiv.json`, kept on the Mac mini). For the retrieval history see HTTP attempts (`work/requests.log`, kept on the Mac mini), additional reads (`work/verification-http.log`, kept on the Mac mini), source totals (`work/source-counts.log`, kept on the Mac mini), registry follow-up (`work/reconcile.log`, kept on the Mac mini), smaller retries (`work/recover-pages.log`, kept on the Mac mini), last slices (`work/last-pages.log`, kept on the Mac mini), assembly (`work/refine-final.log`, kept on the Mac mini) and validation (`work/audit.log`, kept on the Mac mini). The first WRS output path collided with its listing file. The text reads were recovered in a separate folder. Earlier attempts to change process niceness failed. Neither the lane nor any repository was edited. I used the supplied lane labelled 6a6f039f3, which has no local revision metadata to authenticate that label. The launcher specifies the requested model and maximum effort. That is configuration evidence only. No proof run, Lean build, formal audit, publication, commit or push was performed.

RESULT: 7988 papers screened, 18 tools taught, 6 I would try on Yang–Mills.
