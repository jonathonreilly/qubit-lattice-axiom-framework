# MT200. Separated Wilson arrays reduce to the hypercubic scalar in the volume-first limit

26 December 2026 UTC. Working deduction on supplied isotropic four-dimensional pure SU(2) with probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$. No empirical input. The interacting identification and mass gap remain open.

## 1. Law, norms and claim

At each fixed $0<\beta<\infty$ take a local limit of ordinary stationary cylinders as the even spatial side tends to infinity. The time transfer on each cylinder includes both spatial half weights, the temporal link integral and division by its own Perron value. Equivalently for these limits choose sufficiently long ordinary time circles first at each side. Use the axial reflections and the simultaneous coordinate-swap reflections on this **same law** from [QR129i](rigidity129i.md), hence the cones of [MA53 (2)](match53.md) as in [SG189i §2](spatial189i.md). The axial properties pass directly from the rectangles. For swaps take each fixed box in QR129i, then send its comparison radius to infinity. All uses of these working inputs are conditional. No diagonal positivity is assumed on an arbitrary finite torus. One can also take a jointly translation-ergodic component with these properties, by the invariant multiplier argument of [OB52 §4](oblique52.md) for each reflection, with the resulting change of law.

Write $[h]$ for the reflected vector of a gauge-invariant future word, $R$ for its positive unit-step contraction, $H=-M\log R$ at inverse spacing $M$, and $P_I$ for its spectral projection (null transfer excluded at finite energies). Thus $R[1]=[1]$. Use integers $1\le b\le L$, $w=\lceil Cb\rceil$, a centered raw $L^2$ mark $h$ in $[-w,w]^4$, and $Vh=[\tau_{w e_0}h]$. Use the full group of signed coordinate permutations about the center including transformations moving time, with inverse on reversed links. Let $S$ denote averaging over this group. Call $Sh=h$ scalar and $Sh=0$ nonscalar. The latter includes marks even in **every axial reflection**, for instance the difference of two coordinate-swapped, axially symmetrized plaquette actions.

Use finite arrays $F=\sum_z\tau_z h_z$ over spatial centers at pairwise maximum distance at least $b$ in an $L$-cube, $\sum_z\|h_z\|_{\rm raw}^2\le1$. Let $B_{\rm raw},B_I$ denote the respective suprema of $\|F\|_{\rm raw}^2,\|P_I VF\|^2$ in the stated class. Constants may depend on $C$. For $u=bE/M\le c$ and $N=(L/b)^3$,
$$
\begin{array}{c|cc}
 & B_{\rm raw} & B_{(0,E]} \\ \hline
 Sh_z=0 & O(1) & O(\min\{u,N u^4\}) \\
 \text{all} & O(1+L/b+Na_*) & O(Nu^2)
\end{array}                                                        \tag{1}
$$
Here $a_*=\sup_{\|h\|\le1}\|\Pi h\|^2$ over centered local marks and $\Pi$ projects in raw space onto joint translation invariants. The squared zero-energy norm is **exactly** $\|\Pi F\|^2$, bounded by $O(Na_*)$ and zero in the first line or on a jointly ergodic law. No cutoff vacuum multiplicity is suppressed in (1).

Thus at $b=o(M)$, in particular at logarithmic running and the shrinking scales of [BI198](band198.md), the entire nonscalar class loses every fixed physical band even for arbitrarily large arrays. No chart hypothesis, Gaussian approximation or raw susceptibility assumption enters (1). This uses a specific order of limits. Section 5 explains a simultaneous sequence.

## 2. How one odd direction suffices

Let $\mu_h$ be the raw translation measure on four principal angles $q$, with total mass $\|h\|^2$ and Haar probability convention. For a unit nonscalar mark we claim for every coordinate subset $J$,
$$
                 d(\mu_h)_J\le C_1 b^{|J|}\,dq_J .                 \tag{2}
$$
First record two bounds valid for **any** mark. Conditional on the other angles, the axial angular law in coordinate $i$ has density bounded by $C_\delta b$ on $|q_i|\ge\delta/b$, and on the whole circle if some retained angle $|q_j|\ge\delta/b$.

Indeed for lags $l\ge r=2w+2$ its coefficients are $\int x^{l-r}d\nu(x)$ for a possibly complex measure of variation at most one on $[0,1]$. As in [LS191 §4](scores191.md), these are the reflected spectral pairings of the shifted, reversed and forward marks in the normal direction. Both diagonal tangential measures are dominated by the same raw marginal, by applying reflection Cauchy to every tangential translation polynomial. Disintegrate this positive two-by-two matrix measure against that marginal and use Cauchy on partitions in $x$. This proves the variation bound without requiring a parity. For the first density estimate use Abel summation. The first $r$ coefficients cost $O(b)$ and the geometric tail at Abel radius $a<1$ costs at most $2\sup_{0\le x\le1}|1-ax e^{iq_i}|^{-1}\le C/|q_i|$. Pass weakly on arcs away from zero. For the second estimate MA53 gives $|\sin(q_j/2)|\le\sinh((-\log x)/2)$, so $1-x\ge c_\delta/b$ and absolute summation suffices.

On the strip $|q_i|\ge\delta/b$ one may therefore dominate the measure by
$$
       (C_\delta b)^3\,d(\mu_h)_i(q_i)\,dq_{\ne i}.               \tag{3}
$$
Successively integrate away the three other coordinates, always keeping the trigger $i$. Formally an inequality conditioning on all other angles still holds against a test ignoring the already integrated coordinates. The first density estimate on $i$ then bounds the joint density there by $C_\delta b^4\|h\|^2$.

Suppose now $h$ changes sign under one axial reflection or one swap. Set $v=e_i$ or $e_i-e_j$, respectively. Use normal frequency $t=q\cdot v$ and tangent variables $p=q_{\ne i}$ in the first case and $p=(q_i+q_j,q_{\ne i,j})$ in the second. For any polynomial of tangent translations applied to $h$, raw autocorrelations at $lv$ are real nonpositive whenever $l>C_2 b$. Indeed the reflection halfway reverses the sign, preserves every tangent translation, and separates the supports. In the diagonal case its plane is $x_i-x_j=l$, a translated swap. In the axial case use site or bond reflection. It follows by testing squared polynomials that the conditional coefficients of $t$ given $p$ have this same sign, simultaneously for the countable list of lags. The Fejér sums at zero are nonnegative, so the sum of absolute values of these tail coefficients is at most $1+2C_2 b$, by monotone convergence. Thus the conditional density of $t$ is bounded by $C_3 b$.

For sufficiently small fixed $\delta>0$, at least half of almost every such conditional mass lies at $|t|\ge 2\delta/b$, hence in the union of the involved axial strips. Push (3) on these strips to $p$. With the triggering coordinate fixed, the other three angles give Haar in $p$, including the translated sum $q_i+q_j$. This bounds the entire $p$ marginal by $C b^3 dp$ and gives joint density $O(b^4)$ in $(t,p)$. The swap map has degree two. Lifting costs at most two since the inverse image of the image of a set is the union of it and its kernel translate. Hence the bound holds in $q$ too.

For a marginal on $J$, where all omitted angles have size $<\delta/b$ integrate this joint bound. On the rest keep one large omitted coordinate and integrate out the coordinates in $J$ by the conditional bounds. This proves (2) for a single odd symmetry. For general $Sh=0$ write $h$ as the average of $h-gh$. Factor each group element into generators and telescope by successive **left** multiplications. Each difference is odd under a generator, still in the same box, of norm at most $2\|h\|$. Apply spectral Cauchy, with bounded group size. This finishes (2).

## 3. The scalar singularity and arrays

For scalar $h$, $\|h\|\le1$, apply (2) to $(\tau_{b e_i}-\tau_{-b e_i})h$, odd in axis $i$ in a slightly enlarged box. Its measure is $4\sin^2(bq_i)\mu_h$. Take the largest coordinate near zero and the strip bound elsewhere. Together with (2) for $(1-S)h$, this gives for **every** unit mark, $|q|=\max_i|q_i|$,
$$
 \mu_h=\|\Pi h\|^2\delta_0+D_h\,dq,\qquad
 D_h(q)\le C b^4[1+(b|q|)^{-2}].                                   \tag{4}
$$
The singular part is confined to the common origin. Joint invariants see only $Sh$, by (2). In particular time reflection acts identically on the projected marks. Averaging the disjoint raw lags between the reflected and forward words therefore gives $\|P_{\{0\}}Vh\|^2=\|\Pi h\|^2$, also for finite sums. Here the raw time-invariant projection on these words equals $\Pi$ by (4).

Use [CA199 (1)](coherent199.md) on the infinite law. Its proof uses only finite arrays, axial positivity and translations. Equivalently pass its fixed-array inequality with the individual homogeneous tests in the induction to the local limit, by bounded continuous approximation. On the infinite line the reflected correlations are moments of $x\in[0,1]$ and the displacement estimate uses $x^{l-1}(1-x)^2\le C/l^2$. The proof works for the two spatial-reflection-stable classes in (1). Each homogeneous operation on a set $J$ of spatial axes multiplies the measure by $\prod_{i\in J} K_L(q_i)/b$, where $K_L=|\sum_{j=0}^{L-1}e^{ijq}|^2/L$ has integral one and maximum $L$. Thus (2) gives the first raw bound.

For general marks the region $|q|\ge\delta/b$ costs $O(1)$ in every such test by the strip bounds. For a trigger among $J$ integrate the remaining tested coordinates first and use the away-from-zero density on the trigger last. Near zero integrate (4) in time first, obtaining at spatial angle $p$ the bound $C b^3(1+1/(b|p|))$. The weighted spatial volume on $|p|<r\le\delta/b$ is at most $C b^{-3}\min(1,(Lr)^3)$, by the integrals and maxima of the kernels, including omitted axes. Dyadic summation gives $O(1+L/b)$. The atom costs at most $Na_*$. This proves the second raw bound.

For $E>0$ set $e=E/M$ and take the dense average $A_n=n^{-1}\sum_{l=0}^{n-1}\tau_{l e_0}$ with $n=\lceil1/e\rceil$. Its reflected multiplier is at least $\exp(-1)$ on the band. On nonscalars the homogeneous raw tests with this extra multiplier cost $O(b/n)$ by (2) on $J\cup\{0\}$ since the squared multiplier has integral $1/n$. Apply CA199 again. This proves the $u$ bound.

For a single mark the cone also restricts the band to $|p|\le C e$. Thus
$$
 \|P_{(0,E]}Vh\|^2\le C\int_{|p|\le C e}
            \min(1,e^2/|q_0|^2) D_h(q_0,p)\,dq_0\,dp.              \tag{5}
$$
Indeed apply raw contraction to $A_n h$ with the spatial projection (approximate by translation polynomials in the two spectral measures), then subtract the identical zero-energy atom on both sides **before** using the band lower bound. Formula (2) gives $O(u^4)$, and (4) gives $O(u^2)$ by integrating $1/|q|^2$ over this spatial window and all times. Packing and Cauchy give (1). For $E=0$ the open-left band is empty.

## 4. One scalar band test with no raw hypothesis

Let $I\subset[0,E]$ be Borel and $LE/M\le A$ fixed. Define $s_I=\sup_{Sh=h,\ \|h\|\le1}\|P_I Vh\|^2$ with centering as before. For $u$ sufficiently small,
$$
              c_A N s_I\le B_I\le C_A N s_I+C u.                   \tag{6}
$$
The upper uses the nonscalar result and packing. For the lower put the same scalar mark on a $b$-grid in a corner subcube of side $cL/(1+A)$, using just the origin if necessary. There are at least $c_A N$ sites. On the band their phases lie within $\pi/3$ of one by the cone. Divide the sum by the square root of the count and use the joint spectral measure. Thus even at a **chosen** threshold, with zero included or removed, the only surviving test at $L\asymp M$ is on single centered scalars at squared scale $(b/L)^3$. No passage to a larger threshold is required. A scalar survivor need not be the action density.

### Vacuum on physical boxes and overlap with MA63

For one word or product of uniformly bounded raw second norm in a fixed physical future box, use $b=L=\lceil M\rceil$, with the box constant chosen to cover the support after a spatial translation. An additional forward buffer only contracts. For its centered version $h_M$, at $t\ge1$,
$$
 0\le\langle Vh_M,R^{\lfloor Mt\rfloor}Vh_M\rangle-\|\Pi h_M\|^2
 \le \begin{cases} C(1+t)^{-4} & Sh_M=0,\\ C(1+t)^{-2} & \text{in general}.\end{cases}                              \tag{6a}
$$
For the nonscalar assertion take the symmetry about the given box center, shifting the box to the future as in §1. Integrate (1) against $(\lfloor Mt\rfloor/M)\exp(-E\lfloor Mt\rfloor/M)\,dE$ on positive energies and use raw contraction above a fixed threshold. A null transfer contributes nothing at positive integer lags.

On a common strongly continuous match of the means and reflected returns, the limiting squared projection of the centered vector on the Hamiltonian kernel therefore equals $\lim_M\|\Pi h_M\|^2$. The latter limit exists since both its upper and lower limits are within $O((1+t)^{-2})$ of the same matched return at each fixed $t$, sent to infinity last. Thus on a total such family, including products as needed, simplicity is equivalent to vanishing of these local invariant terms, even for mixtures at each cutoff. On jointly ergodic laws this recovers [MA63 (2), (7)](match63.md), including its normalized buffered completion with its stated convergence convention. The scalar power two and that ergodic simplicity are already there. The refinements here are the fourth power for nonscalars including swap-odd marks, the explicit mixture term and the array bounds using the one-step angles. This tests absolute weight and gives no relative contraction after a late wait.

## 5. A Wilson improvement at fixed microscopic size

Fix the box in lattice units, $\beta\to\infty$ and $M\to\infty$ with **no relation** required. In addition use the rooted finite-list weak Gaussian limit of [LS191 §2](scores191.md) with its [UT188i](uniform188i.md) inputs, on the chosen laws. For $p>2$, including infinity, and $E$ fixed,
$$
   \sup_{\|h\|_{L^p}\le1}\|P_{(0,E]} Vh\|^2=o(M^{-2}).             \tag{7}
$$
The supremum is over arbitrary centered gauge-invariant marks, including varying measurable selections. At fixed $b$, this excludes nonzero positive-band matching through $O(M^2)$ terms with $\sum_z\|h_z\|_p^2\le1$. It also excludes $O(M^3)$ terms with that budget $O(M^{-1})$. The atom must still be accounted for. If changing to a component, the finite-list input must hold there too.

**Two disjoint boxes.** For each fixed displacement with disjoint vertex sets, pick translates of one fixed spanning tree in the boxes, joined by one path meeting them only at its ends. In this common frame read the scaled logs $Y$ of all their non-tree links. Each such loop is a fixed product of transported plaquettes by filling the tree path loop in its box. At first order it is a signed sum of the limiting curls. Thus $Y$ converges weakly to the corresponding centered Gaussian. The covariance is nonsingular. For any linear combination of the scalar face lists, zero variance means zero adjoint curl by the projection formula of LS191. That current is the same combination of tree loops, each with its own non-tree edge. The joining path cancels in each linearized loop, so the face lists can be fixed up to translation. The three colors are independent. A common frame is important for the joint limit.

In fact this convergence is in total variation. Cut off smoothly inside a fixed log chart, identically one near the identity in each unscaled variable. The discarded probability tends to zero by tightness. A derivative in one scaled log coordinate is realized by varying just that non-tree link, since the frame paths never use it. The vector field and its Haar divergence, after cutoff, are $O(\beta^{-1/2})$, uniformly in the frame. For any fixed unit Lie direction $D$ on one link and log density $T$ of its Wilson conditional,
$$
               E(DT)^2=-E D^2 T\le6\beta
$$
by Haar integration and the six faces. Hence integration by parts against test functions of $Y$ bounds every distributional first derivative of the cutoff density in total variation by a fixed constant, using a fixed basis of three directions. These densities exist by changing variables in the active links with the others frozen. Their translates differ in $L^1$ by at most a constant times the translation distance. Convolve with a smooth compact mollifier, use weak convergence and tightness at fixed mollifier to get $L^1$ convergence, then shrink its radius. This proves the assertion for each fixed pair without requiring a uniform rate in the displacement.

**Uniform covariance majorant after the limit.** On either box a gauge invariant is a function of the non-tree variables invariant under simultaneous color rotation. Truncate it at constant modulus $D$ and use the just-proved variation bound on the pair and marginals. Its Gaussian second norm is at most $1+o(1)$ and the error of truncation in the original second norm is at most $D^{1-p/2}$ for finite $p$. In Gaussian covariance the constants cancel and linear terms vanish by color invariance. Whiten both lists. If $K_z$ is their cross-covariance, diagonalize it by two orthogonal changes. The generating function of Gaussian Hermite polynomials gives on degree $j$ products of $j$ singular values of $K_z$ (expand $\exp(s^t K_z t)$). Thus covariance costs at most $\|K_z\|^2$ times the product of second norms. Each entry of $K_z$ is square summable in $z\in\mathbb Z^4$, by Parseval for the bounded curl projection multiplier times finite trigonometric polynomials. Sending $D$ up last yields a **summable** majorant for the limsup of the absolute covariance, uniformly over the marks. Use one for the finitely many overlapping offsets.

Average $h$ over $[-k,k]^4$ to obtain $h^{(k)}$. At fixed $k$ the preceding bound gives $\limsup\sup_h\|h^{(k)}\|^2\le C k^{-4}$. On the band the enlarged reflected vector, placed $k$ steps later, multiplies $Vh$ by the temporal average of $R^l$, $0\le l\le2k$, and the centered spatial averages. Their product is bounded below by $1/2$ for large $M$ at fixed $k$, by the cone. Apply (5) at resolution $k$ (with the enlarged support constant fixed) to get
$\limsup M^2\sup_h\|P_{(0,E]}Vh\|^2\le C E^2/k^2$.
Send $k$ to infinity last. This proves (7) without a uniform summation over varying lattice distances or a truncation of an unbounded selector at fixed relative cost.

**Simultaneous finite cylinders.** For each $M,\beta$ choose a volume-first limit of stationary cylinders, without passing to a different component. For any prescribed finite $L,b$ the raw upper bounds and closed-band uppers through $E$ transfer to sufficiently large sides in that subsequence with arbitrarily small additive error, using $2E$ on the limiting law and **including** its atom ($E>0$). Indeed majorize the finite band in the transfer variable by a continuous cutoff supported on $[\exp(-2E/M),1]$, bounded by one. Approximate uniformly by a polynomial and use raw contraction and packing for the error. Each moment is a finite reflected product. At fixed parameters every fixed link marginal converges with uniformly converging density relative to product Haar. The Wilson conditional on those links has uniform positive lower, upper and derivative bounds depending only on the fixed set and coupling, so compactness plus weak convergence gives this assertion. Thus product comparisons are uniform for arbitrary marks of bounded second norm, by density ratios and Cauchy even on overlapping supports. Recenter under the limiting law, with uniformly vanishing cost. For nonscalar inputs require $Sh=0$ as a function before any finite-volume recentering, since time swaps need not preserve that cylinder. For (7) compare the $L^p$ budgets by the same density ratios. Take a diagonal sequence with $s/M\to\infty$ and errors as small as needed on each finite list of windows and positive thresholds. This does not identify a prescribed sequence of sides or permit dropping the limiting atom from a finite-volume upper. A symmetry-breaking selection or conditioning the law itself requires its own reflection and cone inputs.

## 6. Falsification and decision

A four-dimensional lattice Gaussian with covariance multiplier
$$
      (m^2+4\textstyle\sum_i\sin^2(q_i/2))^{-1},\qquad m=\mu/M,
$$
has axis and swap positivity. For a site or swap plane the two nearest-neighbor halves are independent copies given the plane, and the bond factor $\exp(xy)$ has a positive power series. One may first use finite free symmetric boxes for $m>0$ (the massive inverse converges by the killed walk expansion with boundary effects tending to zero), then $m\downarrow0$. The massless singularity is integrable. Its time coefficients at spatial momentum $p$ are $e^{-l\omega}/(2\sinh\omega)$ for $l\ge0$, $2\cosh\omega=2+m^2+4\sum_i\sin^2(p_i/2)$, by the one-dimensional difference equation. These obey the cone. With $b=1$, a site field of bounded variance therefore has squared weight comparable to $M^{-2}$ through each fixed $E>\mu$, by $p=k/M$. A normalized $M^3$ grid sum has weight comparable to $M$, by the corner argument or by restricting $k$ to a small cube. This saturates the scalar powers in (1) and contradicts extending the nonscalar bound to the full class.

Now add independent unit white noise and scale just the Gaussian field by $M^{-1/2}$. All arrays of these site readings at $L=M$ have bounded raw norm by the scalar estimate applied to the Gaussian part and independence for the white noise. The estimate here can be seen directly by splitting the spatial multiplier $1/(2\sinh\omega)$ at $1/M$, using the Fourier polynomial bound $M^3$ in squared norm inside and Parseval outside, before the $M^{-1}$ rescaling. The site laws converge locally to white noise, yet the grid band weight remains of order one for every $E>\mu$. In this measured sector there is a positive limiting edge for $\mu>0$ and arbitrarily low positive weight for $\mu=0$. The latter gives no atom by (1) after rescaling. An independent common centered sign of amplitude $M^{-3/2}$ instead gives an additional unit atom in the normalized grid. These are controls on implications, not Wilson examples. For a local event divided by its probability $p_0$ the uncentered $L^p$ cost is $p_0^{1/p-1}$. An array-wide selection is outside the single-mark budget.

**Decision.** For $L\asymp M$ attack the scalar $s_I$ in (6) at squared cost $(b/M)^3$ on one interacting sequence, together with the invariant term. Reverse the all-band exclusion if one scalar reaches that order. Equation (7) still misses a power at fixed microscopic width. A surviving vector would require its products and their nontrivial total identification on the very same limit. Vacuum simplicity and a positive physical edge are separate open tests.

Main code and open PR searches for Wilson diagonal reflection and susceptibility momentum returned no matching derivation. Compare Leon Hostetler, [Rotation invariance of planar two-point functions, Lemma 3.1](https://hexagonmath.org/pdf/2612.06251v1#page=25), on positivity of a diagonal shift from translated mirrors in the plane. Here the sign of disjoint returns in just one odd direction suffices, with the tangential frequencies retained. No outside theorem imported. [Finite controls](match200.py) test geometry, orders, normalization and rejected extensions. Same-family working mathematics, no independent or formal verification.
