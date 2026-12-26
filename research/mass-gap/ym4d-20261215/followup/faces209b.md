# FA209b. Whole-variance exclusion for arbitrary linear combinations of individual Wilson faces

26 December 2026 UTC. Same-lineage working proof. Use the ordinary four-dimensional isotropic pure SU(2) Wilson Gibbs law, Haar probability, cost $\beta h_p$, $h_p=1-\tfrac12\operatorname{Tr}U_p$. Count each geometric face once. No empirical or framework input. Independent verification open.

## 1. An unconditional finite coefficient bound

On the infinite lattice or a torus with all sides at least five, at every $\beta\ge1$, every finite family of complex coefficients satisfies
$$
           \operatorname{Var}\Big(\sum_p u_p\beta h_p\Big)
                     \ge c\sum_p |u_p|^2                               \tag{1}
$$
with an absolute $c>0$. Use squared modulus in the variance. This part uses just the finite Wilson specification.

Select for each face the two outgoing links at its lower corner in its two positive directions. Color the finite list of faces with a bounded number of colors so the selected pairs of any one color have no common link and no plaquette meets two pairs. Such a coloring exists greedily since each pair meets a bounded number of plaquettes and each link occurs in only boundedly many pairs. Retain a color with at least the average squared coefficient sum. Conditional on all links outside its pairs, those pairs are independent and the sum separates into a constant plus one function per pair.

Write $x,y\in S^3$ for one pair in quaternion coordinates. The only face containing both is the one selected, whose half trace is $x^\mathsf{T}O y$ with an orthogonal $4$-matrix $O$ by unit quaternion multiplication and inversion. All other terms depend on at most one variable of that pair. Let $f$ be its part of the sum and $T$ the conditional log density against Haar. For each of the three unit imaginary left generators on either link, conditional integration by parts gives
$$
              \mathbb E(DT)^2=-\mathbb E D^2T\le 6\beta ,
$$
since six faces touch a link and such a generator squares to minus the identity on a linear coordinate. With conditional probability at least $3/4$ all six scores have modulus at most $12\sqrt\beta$ by the union bound. Call this event $A$.

For each pair of generators $I_a,I_b$ on $x,y$, choose the two signs independently and shift simultaneously to $x_\pm=\exp(\pm t I_a)x$, $y_\pm=\exp(\pm t I_b)y$, $t=\beta^{-1/2}$. On $A$ each signed shift changes $T$ by at most $36$. Indeed its first directional derivative is at most $24\sqrt\beta$ in modulus and the second at every point at most $24\beta$ by the two pure bounds and the one shared face. Thus for each shift
$$
 \mathbb E[\mathbf1_A |f(x_\pm,y_\pm)-\mathbb E f|^2]
                  \le e^{36}\operatorname{Var}(f).
$$
The expectation is conditional on the exterior, and the change of variables uses the fixed signed shifts, never a configuration-dependent maximizer. The alternating sum of the four values is exactly
$$
         -4\beta u_p\sin^2 t\,(I_a x)^\mathsf{T}O(I_b y).
$$
Its squared modulus is at most four times the sum of the four centered squares. Sum in $a,b$. The sum of the nine squared contractions is $2+(x^\mathsf{T}Oy)^2$ by tracing the product of the two tangent projections. It is at least two everywhere. Since $\beta\sin^2 t\ge4/\pi^2$, integrating on $A$ bounds the conditional variance below by $c|u_p|^2$. Add the independent conditional variances and average. This proves (1), including cancellations across different orientations on the same cube.

## 2. A swap-odd difference at every running

Now take the volume-first laws and reflection, cone and fixed-list moment premises of [AS209b §8](arrays209b.md), [MT200 §§1–2](match200.md), [LS191 §§1–2](scores191.md) and [UT188i (2)](uniform188i.md). In the time transfer keep both spatial halves, integrated temporal links and its own Perron divisor. These are assumptions on the same laws. For each of the six plane directions $I$ let $b_I$ be the centered $\beta h_p$ at base zero in that plane. Let
$$
 a_I=\tfrac14\prod_{j\notin I}(1+\tau_{e_j}) b_I,\qquad
                   a=\sum_I a_I .
$$
These marks fit on the closed unit cube. Each $a_I$ is even under all its central axial reflections. For $J$ obtained from $I$ by interchanging two coordinates $i,j$ put $d=a_I-a_J$. This mark is odd under that swap. For every $\beta,m\to\infty$, with **no relation** imposed, and every fixed $E>0$,
$$
           m^4\|\mathbf1_{[0,E]}(-m\log R)[d]\|^2\longrightarrow0 .     \tag{2}
$$

Here are details of the upper at the common origin, where weak convergence alone does not suffice. The raw density $F_\beta$ of $d$ at unit stride is uniformly bounded by [MT200 (2)](match200.md) for one odd symmetry with fixed support, as applied about the half-integer cube center in [CR201 §2](critic201.md). The raw second moments are bounded by the moment input. For this swap the separating planes are the ordinary translated $x_i-x_j=l$. The sign argument in MT200 uses only sufficiently large lags. In every axial fiber [AS209b (4)](arrays209b.md) holds by the evenness of $d$ and site reflection at the shared cube boundary. Scalar permutation symmetry was only needed there to identify the different axial measures, which is unnecessary here. Thus $F_\beta$ decreases separately in absolute angles.

The fixed-list limit gives weak convergence to the Gaussian density $F_*$, continuous by square summability of each curl covariance and Wick pairing of the centered squares. In fact convergence is locally uniform off zero, up to null sets. On each strip $|q_l|>\delta$ the derivative of the fiber formula in coordinate $l$ is bounded by a constant depending on $\delta$ times its reflected marginal density, bounded by the raw marginal and hence uniformly bounded. For any other derivative the same bound holds throughout that fiber since the cone with $|q_l|>\delta$ keeps $\lambda$ away from one. These are bounds on weak first derivatives by fiber integration. Local convolution gives equicontinuous representatives on smaller strips. Weak convergence identifies every subsequential limit there. This is the strip argument of [LS191 §4](scores191.md).

Push the density to
$$
       t=q_i-q_j,\qquad p=(q_i+q_j,q_{\ne i,j}).
$$
The new density $G_\beta(t,p)$ averages the two preimages with equal weights. For almost every $p$ its Fourier coefficients in $t$ are real nonpositive at all sufficiently large positive and negative lags, with a common threshold. Indeed the swap reflection in $x_i-x_j=l$ sends the mark to its negative translated by $l(e_i-e_j)$ and fixes tangential translations. Apply positivity to the mark times a tangential translation polynomial acting on it, then test by the corresponding squared polynomial. More explicitly the half reading is the linear combination of tangential translates of $d$ with the polynomial coefficients. This is the diagonal sign in MT200 §2.

For any fixed integer $N$ above that threshold, at almost every $p$,
$$
 \limsup_{k\to\infty}(\mathcal F_k*_{t}G_\beta)(0,p)
       \ \le\ \sum_{|l|\le N}\widehat G_\beta(l,p),                    \tag{3}
$$
where $\mathcal F_k$ is the normalized Fejér kernel. Drop the nonpositive higher terms before taking the limit. For each fixed $l$, as $\beta\to\infty$ and $p\to0$ the right-hand coefficient tends to $\widehat G_*(l,0)$ outside null sets. In fact $|t|\ge\delta$ stays away from the common origin on both sheets and the omitted interval costs $O(\delta)$ by the uniform density bound. This justifies moving $p$ even if the distribution concentrates at the origin on a shrinking scale.

Write $M_\beta=\operatorname{ess\,sup} F_\beta$. Fix $\epsilon>0$. By separate monotonicity a central cube of some positive, possibly shrinking, radius has $F_\beta\ge M_\beta-\epsilon$ almost everywhere. Choose good $p$ sufficiently near zero, tending to zero along the sequence, that the near preimage stays in this cube for all sufficiently small $|t|$. Use Fubini for the inequality almost everywhere in $t$. The other preimage tends to $q'$ with the two swapped-coordinate angles $\pi$ and the others zero. By the strip convergence its contribution near $t=0$ has lower limit at least $F_*(q')$, taking the neighborhood small. Fejér concentration and (3) now give
$$
 \tfrac12\big(\limsup M_\beta-\epsilon+F_*(q')\big)
          \le \sum_{|l|\le N}\widehat G_*(l,0).
$$
The Gaussian density has absolutely summable Fourier coefficients by the same Wick argument. The pushed density does too, since its coefficients restrict to a sublattice. Send $N\to\infty$ and then $\epsilon\downarrow0$. The right side tends to $(F_*(0)+F_*(q'))/2$. Thus $\limsup M_\beta\le F_*(0)$. Including the second preimage is essential for this conclusion.

The average of $F_\beta$ on every shrinking central cube has liminf at least $F_*(0)$ by comparison with fixed cubes. Use [AS209b (6)](arrays209b.md) at radius $16E/m$, which uses only axial evenness and the cones. The upper $M_\beta$ and this lower force (2). A chain of finitely many coordinate swaps now proves (2) for $a_I-a/6$ in every plane.

## 3. Arbitrary face arrays in the logarithmic windows

By [AS209b (18)](arrays209b.md) on its **additional pressure and window premises**, (2) holds for $a$ outside the exceptional set there. Consequently it holds for each $a_I$. On the physical band the operator taking $[b_I]$ to $[a_I]$ has modulus bounded below by an absolute positive constant eventually. Each missing axis contributes $(1+e^{iq_j})/2$ or $(1+R)/2$, and the one-step cone gives $|q_j|\le C E/m$ on that band. This proves (2) for every $b_I$ on exactly those couplings.

Take **any** centered whole raw unit obtained as a linear combination of individual $\beta h_p$ in a future box of fixed physical dimensions. There are $O(m^4)$ terms after combining repeats. The squared coefficient sum is bounded by (1), and translating one face forward in time or spatially cannot increase its band norm. By Cauchy and (2) the whole squared band norm tends to zero, uniformly in the coefficients. A fixed positive physical buffer kills the higher energies by sending $E$ up last. This also applies on the common subsequence for almost every logarithmic offset in AS209b §8. At any running with $\beta,m\to\infty$ the same conclusion holds for translates of the differences $a_I-a_J$ when their displayed coefficients have bounded squared sum, by (2) alone. We have no all-coupling conclusion of this type for the scalar sum. A microscopic pressure upper is insufficient for nonlinear readings or the spectral edge.

## 4. Removing the separate coefficient bound on differences

In fact the exclusion for arrays of orientation differences at every $\beta,m\to\infty$ requires only a bound on their **whole** centered raw norm. Write such an array as
$$
 X=\sum_{z,I}u_{z,I}\tau_z a_I,\qquad
 \sum_I u_{z,I}=0,\qquad P_I(q)=\sum_z u_{z,I}e^{iz\cdot q}.
$$
Assume the cells are in a future box of fixed physical dimensions. A common nonnegative time shift can be removed for the upper and spatial positions translated, so frequencies lie in $[0,Cm]^4$. Applying (1) to the actual elementary coefficients, then Parseval, gives
$$
 \|X\|_{\rm raw}^2
 \ge c\sum_I\int |P_I(q)|^2\prod_{j\notin I}\cos^2(q_j/2)\,dq
 \ge c\sum_I\int |W(q)P_I(q)|^2\,dq
$$
with $W(q)=2^{-4}\prod_j(1+e^{iq_j})$ and probability Haar. In particular the polynomials $W P_I$ have squared coefficient sum bounded by $C\|X\|_{\rm raw}^2$. There are $O(m^4)$ coefficients per plane. At $q=(iH/m,q_{\rm sp})$ on the physical band $0\le H\le E$ all the monomial multipliers have modulus at most one and $|W|\ge c_E$ eventually by the one-step cone. Thus $|P_I|\le C_E m^2\|X\|_{\rm raw}$ there by Cauchy. As $\sum_I P_I=0$ identically, apply the multipliers to $[a_I-a/6]$ and use (2). This proves the whole-array band exclusion and hence the buffered one at all such couplings. The extension to the scalar part of a general array in §3 remains restricted to the indicated windows, including those in [AS209b §10](arrays209b.md) under its additional assumptions.

## 5. A scalar criterion for the entire linear face class

Add [MT200 §5 (7)](match200.md) on these same laws and the uniform moments of the scaled face readings of some order strictly above two. Then
$$
                  \|P_{[0,E]}[b_I-a/6]\|=o(m^{-2}) .                \tag{3}
$$
Indeed, on the positive band the multiplier taking $[b_I]$ to $[b_I-a_I]$ is $O_E(1/m)$ by §3 and $\|P_{(0,E]}[b_I]\|=o(m^{-1})$ by MT200 (7). Any fixed forward translation required to put the mark in the prescribed box can be undone on that band at bounded cost. At energy zero the difference multiplier is identically zero by the cone. Apply (2) to the other difference $a_I-a/6$.

Take any centered raw unit $X=\sum_{z,I}u_{z,I}\tau_z b_I$ with support positions in a fixed physical future box. Write $Y=\sum_z(\sum_Iu_{z,I})\tau_z a/6$. By (1) and Cauchy over $O(m^4)$ positions, (3) gives $\|P_{[0,E]}[X-Y]\|=o(1)$. Moreover $b_I-a/6$ has zero average under the signed permutations of the unit cube. By MT200 (2) with the same half-integer center as in §2 it has uniformly bounded raw spectral density. Parseval on each orientation followed by the triangle inequality over six orientations gives $\|X-Y\|_{\rm raw}\le C$ by (1). Hence $Y$ has bounded whole raw norm. The high-band tail of the difference after any fixed positive buffer is uniformly small as $E$ grows.

On laws for which the centered action has no joint translation atom and the unit-stride version of AS209b §§2–5 applies, the scalar quotient there for $a$ therefore decides vanishing of the **full linear face class**. Conversely the scalar arrays are built from individual faces. A bounded enlargement by one lattice step at the box ends is harmless, or use the smaller sums in AS209b (11) for this direction. The result holds independently of the pressure upper in §3. If the scalar atom is present one must keep it separately. There is no conclusion for products of readings joining several faces.

**Sources and controls.** The cited branch arguments were read at 9e44f896a63bc6558551a805688f4cd7e57c9383. See [AS209b](arrays209b.md) for the search and the outside scale comparison. The [finite rational controls](faces209b.py) exercise the four shifts, joint orientation rank, cone failure and the diagonal alias. They do not establish the phase, moment or pressure inputs.
