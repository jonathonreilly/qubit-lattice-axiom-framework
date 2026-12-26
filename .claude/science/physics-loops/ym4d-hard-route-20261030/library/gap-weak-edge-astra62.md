# Repo search

Row 1841, checkout `c85fee000`. Research text. PROVED labels a hand argument in this file. It grants no project status.

**CITED.** Continuation at `4759849c0`. I searched the Markdown and TeX outside this lane on `origin/main` (`8b11ae2bb`) and `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141` (`f76f6c649`, `89faef229`, `1e70c7211`, `c73ad7b17`). The terms were `two[- ]period purity`, `thermal purity`, `neutral thermal mass`, `winding integral` and `weak[- ]coupling edge`. The two soft-route copies of `REVIEW_RECOVERY_ALIGNMENT_ASTRA.md`, line 19, say that affine reproduction on the universal cover cancels a constant one-form after periodization. This is a statement about interpolation. The `POLYNOMIAL_PATH_MEDIATOR` and `THETA_GAUGE_SUBSTRATE_NO_WINDING` notes concern energy moments and a discrete winding map. The search gave no Wilson purity threshold. On the pinned lane, searches for a signed mesh step on sides 1024 to 8192 found no such bound outside this note. Row 1839, §§3.4 and 5.2, reserves the ledger endpoint for a block step that returns to its input class. I report the fixed-box endpoint in its bare units and give the separate ledger reading. [Band ledger](gap-band-ledger-opus.md)

**CITED.** The method search on the same five refs used `BASE-Phi`, `two periodic partitions`, plaquette fourth moments, and chessboards with a Wilson rectangle or holonomy. The main hit was `research/mass-gap/library/gap-phys-seed.md:412`. It asks for $\Phi_\rho(L_0/a;\beta(a))\le P_0$ for all fine spacings on two cubes. Its E1–E3 leave the common bulk subtraction and terminal winding integral to be supplied. `HRP_LOG.md:124–133` on PRs 10114 and 10133 verifies the split-link word for two periodic partitions. It gives reflection positivity. `pr9801/INDEPENDENT_BOUND_POLE_RETURN_CHECK.md:24` counts fourth-moment sign flips in another model. Clipped quadratics with plaquettes, double seams with a Hodge or Green determinant, and eight lifts with thermal dispersion gave no hit on the five refs.

**CITED.** The row-specific prior file was absent. The lead's 8 November search covers main and PRs 10114, 10133, 10134 and 10141. It found a one-step loop witness and a soft-route covariance estimate. Neither gives the neutral thermal masses. The closest main passage, `research/mass-gap/library/gap-phys-seed.md` lines 409–420 at `8b11ae2bb`, asks for cancellation between two cubes and a bound on the winding integral. Registry rows TWO-PER and ANISO-TAIL concern transport in coupling and in anisotropy. Neither owns this fixed-box estimate. [Search record](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md)

**CITED.** Rows 1143 and 1145 give the comb gauge, the four winding variables, their logarithmic factor, and the scalar determinant. I use these results. Row 1827 obtains the generalized coefficient on the two rectangles. Row 1826 obtains its running-coupling reading. Check 1831 accepts the total coefficient and leaves parts of the ghost and lattice remainder calculations unverified. The limit takes the bare coupling to zero first. Row 1830 bounds a step on a reference rectangle. Its thermal comparison to the four fine masses is open. Direction row 1818 and its follow-up 1832 identify this distinction. No numerical threshold for those four masses occurs in these results. [Comb gauge](gap-solve-astra62.md) · [Determinant, (5) and (11)](gap-solve2-astra62.md) · [Coefficient](gap-step1-astra62.md) · [Twin](gap-step1-neon.md) · [Joint check](gap-step1-check-opus.md) · [Thermal comparison](gap-step1-uniform-astra62.md) · [Direction](gap-purity-direction-fable2.md) · [Band design](gap-band-tool-fable.md)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, define the finite Wilson integral at outline lines 238–262. Lines 1382–1387 distinguish the free calculation from the interacting comparison. Lines 19824–19845 and 19917–19922 give an interval hypothesis on the action increments and its alternating-sign example. In their complete account, part I, lines 56414–56437, 56442–56460 and 56513–56523, the conditional first-passage conclusion concerns the couplings on admitted cubes. The four neutral rectangular masses require a separate calculation. Both texts were fetched once at `31a47c543775`. [Outline index](sa-index/README.md) · [Obligations](sa-index/obligations.md) · [Complete-account index](sa-index/ca-4.12-4.19/chunk-11.md)

## Plan

The saved plan and bound (16) are kept below. The continuation starts at (17). Its strongest fixed-box endpoint is (28), between $2^{68}$ and $2^{69}$ in bare $\beta$, on spatial sides 1024 and 2048.

1. Fix the definition of the purity observable, its coupling, and the statement already proved for a doubled box.
2. Check the indexed source ranges for a quantitative remainder or a finite-volume bound. Identify the estimate the existing work leaves open.
3. Derive and check explicit constants for that estimate. Test the same argument on U(1), five-dimensional SU(2), and K7.
4. Record the proved range, its dependence on the box, and the change it permits in the ladder.

## Choice of test

Take spatial sides 4096 and 8192. Their short periods are 8 and 16. All four rectangles satisfy the purity card's divisibility and aspect conditions. Set the side lengths before choosing the bare coupling. I will try to enclose each log mass by the periodic photon determinant with the four winding integrals kept. The decisive test is whether the sum of the four errors is strictly smaller than the gain under doubling. The leading finite-mesh gain also occurs in Maxwell theory. A bound resolving it can answer the fixed-box question. To spend it on the trajectory would require control after the lattice artefact tends to zero. [Purity card](gap-purity-crux-card.md) · [Band coordinate](gap-band-ledger-opus.md)

## The finite-mesh margin

**PROVED.** Write $F(x)=\log\tanh(x/2)$ and
$$
 S_s=\sum_{m\ne0} F\!\left(2v\,\operatorname{arsinh}
       \sqrt{\sum_{i=1}^3\sin^2(\pi m_i/s)}\right),\qquad v=s/512 .
$$
Use representatives $-s/2\le m_i<s/2$. At $s=4096$,
$$
                        S_{2s}-S_s>39000.                         \tag{1}
$$
Thus six photon polarizations give a margin greater than 234000 in log purity. Formula (2) of row 1827 gives the limiting difference. The bound (1) fixes its size on this particular mesh.

For a frequency in both sums put $t^2=\sum_i\sin^2(\pi m_i/(2s))$. Write $a,b$ for the smaller-box and larger-box arguments of $F$. The double-angle formula gives $a\le2v\,\operatorname{arsinh}(2t)$ and $b=4v\,\operatorname{arsinh}t$. In particular $b\ge a$. Differentiation and integration give
$$
 2\operatorname{arsinh}t-\operatorname{arsinh}(2t)
 \ge \int_0^t\frac{3z^2\,dz}{(1+4t^2)^{3/2}}
 =\frac{t^3}{(1+4t^2)^{3/2}}.
$$
Since $F'(b)=1/\sinh b>2e^{-b}$ and $F'$ decreases, the gain of this mode is at least $4v\,t^3e^{-4vt}/(1+4t^2)^{3/2}$.

Use the integer cube $[-256,256)^3$ with $[-128,128)^3$ removed. Here $t\ge\sin(\pi/64)>3/64$ by $\sin x\ge x-x^3/6$ and $31/10<\pi<22/7$. Also $t\le\pi\sqrt3/32<11/64$. The minimum of $t^3e^{-32t}$ on this interval occurs at an endpoint, since its derivative changes sign once from positive to negative. Both endpoint values exceed $2^{-16}$. Indeed $e^{3/2}<5$ and $e^{11/2}<300$ follow from $e<11/4$. Compare $27>4\cdot5$ and $1331>4\cdot300$. The denominator is below $5/4$. Each of the $2^{27}-2^{24}$ modes therefore gains more than $1/2560$. The other common modes have nonnegative gain.

Every added frequency has some $|m_i|\ge s/2$. Its $t$ is at least $1/\sqrt2$, so $z=e^{-b}\le(2-\sqrt3)^{16}<2^{-28}$. Indeed $(2-\sqrt3)^2<1/13$ by squaring, and $13^2>2^7$. Its loss $-F(b)=2\operatorname{atanh}z<3z$. There are fewer than $2^{39}$ such frequencies. Their total loss is below 6144. The shell gain exceeds 45000, and in fact exceeds 45800 since $7\cdot2^{24}>45800\cdot2560$. Subtraction proves (1). This proof uses integer counts and elementary inequalities only.

**Twin reading of (1).** The half-turn projected Maxwell lattice has two photon polarizations in four dimensions, hence gain $2(S_{2s}-S_s)$, as in row 1827. In five dimensions the sum has four spatial momentum components and nine polarizations for SU(2). A four-dimensional mixed fundamental–adjoint action has the same free dispersion when its positive quadratic coefficient is used. This margin tests the lattice dispersion. It does not distinguish the Wilson commutator.

## A small-plaquette set with at least half the mass

Write $n$ for a spatial side and $T$ for a time period. Put $V=n^3T$, $p=6V$, $M=3(V-1)$, $D=3M$, and $Q=n^2$. Use Haar probability, unit quaternions and the shifted Wilson action $A=\frac12\sum_p|U_p-1|^2$. In estimates with $p$ as a count the summation index for a face will be $f$. Let $Z$ be the periodic mass. The eight-term neutral mass satisfies $Z/8\le Z_+\le Z$. The first inequality uses positivity of every twisted integral. The second follows from $0\le P_0\le I$ and positivity of the transfer. This permits a fixed error $\log8$ per log mass without an asymptotic estimate in the twisted sectors.

**PROVED.** For the four rectangles above and $\beta\ge2^{128}$, the event
$$
              \max_f |U_f-1|\le\delta,\qquad \delta=18/\sqrt\beta       \tag{2}
$$
has periodic probability at least $1/2$.

Here are constants for the mass comparison used in (2). Write $a(h)=1-\operatorname{Re}h$, $I(b)=\int e^{-b a(h)}dh$, $W(h)=\sum_{i<j}a([h_i,h_j])$ and $J(b)=\int e^{-b W(h)}dh$ on four windings. For $b\ge16$,
$$
 2^{-5}b^{-3/2}\le I(b)\le8b^{-3/2},\qquad
 2^{-50}b^{-3}\log b\le J(b)\le16b^{-3}\log b .                  \tag{3}
$$
For $I$ use the angle density $2\sin^2\theta/\pi$. For the lower bound take $0\le\theta\le b^{-1/2}$, $\sin\theta\ge2\theta/\pi$ and $1-\cos\theta\le\theta^2/2$. For the upper bound use $\sin\theta\le\theta$, $1-\cos\theta\ge2\theta^2/\pi^2$ and the Gaussian second moment on $[0,\infty)$.

For $J$ we keep row 1143's winding calculation and give its constants. Write $v_i$ for the imaginary part of $h_i$. Then $W=2\sum_{i<j}|v_i\times v_j|^2$. Pick the largest $r=|v_i|$ at cost four. The radial density is $w(v)=4v^2/(\pi\sqrt{1-v^2})$. For any other radius $v\le r$, angular integration against the largest vector is at most $\min(1,1/(2br^2v^2))$, from $1-y^2\ge1-y$ on $[0,1]$. Its radial integral is at most $\min(r^3,1/(br))$. For the first bound substitute $v=rz$, and for the second use $\arcsin r\le\pi r/2$. Split the largest radius at $b^{-1/4}\le1/2$. The part below the split is at most $(16/\pi)b^{-3}/6$. The rest is at most $(16/\pi)b^{-3}\log(2b^{1/4})$. These bounds imply (3).

For the lower bound, take positive real parts. On each such chart the density in the vector part is at least $1/(2\pi^2)>1/32$. Take $v_1=re$ with $\sqrt\kappa\le r\le R\le1/4$. For the three other vectors take a component along $e$ in $[-r/2,r/2]$ and a perpendicular component in the disc of radius $\kappa/(2r)$. Each cross product has length at most $\kappa$. Indeed the two mixed products have total length at most $\kappa/2$, and the perpendicular product at most $\kappa/4$. The Haar mass of this region is at least
$$
                 2^{-22}\kappa^6\log(R/\sqrt\kappa).                \tag{4}
$$
The four Euclidean volumes give $4\pi(\pi/4)^3\kappa^6\,dr/r$ before the density factors. Take $\kappa=1/(16\sqrt b)$ and $R=1/4$. Then $bW\le12/256$, and the logarithm in (4) is $(\log b)/4$. This proves the lower bound in (3).

**CITED and applied.** The comb comparison of row 1143, (1), gives $Z(\beta/2)\le I(\beta/4)^M J(\beta/(4Q))$ and $Z(\beta)\ge I(30\beta)^M J(5Q\beta)$. The ratio of the two $I$ factors is below $2^{19}$ by (3). The ratio of the two $J$ factors is below $2^{54}(20Q^2)^3\le2^{225}$, since $Q\le2^{26}$. Thus $[Z(\beta/2)/Z(\beta)]^{1/V}\le2^{58}$.

Disseminate the positive factor $\exp(\beta |U_f-1|^2/4)$ on the one-plaquette board. Its copies halve the coupling on one orientation. Their product integral divided by $Z(\beta)$ is at most $Z(\beta/2)/Z(\beta)$. The chessboard bound raises this ratio to $1/V$. For the rectangular application, use site cuts in the two face directions and link cuts in the other two. Each direction copies across its own even period. The run-doubling proof of the one-direction inequality then applies successively in the four directions. This is the finite reflection estimate of Sussman and Alpoge, with Claude and Codex as authors of their text, outline 2773–2797, 2834–2863 and 2898–2942, and the one-face board in row 1801, §5.1, checked in row 1806. In particular the original face factor has expectation at most $2^{58}$. Markov's inequality and $p<2^{47}$ give failure probability below $2^{105}e^{-81}<1/2$, using $e^3>16$. [Comb and winding comparison](gap-solve-astra62.md) · [One-face board](gap-su2-sheets-fable.md) · [Board check](gap-su2-sheets-fable-check-astra62.md)

The neutral-trace comparison works for the eight half-turns in U(1), the sixteen in 5D SU(2), and the eight in K7 with nonnegative couplings. The mixed board works in each model with its own one-face weight. Equation (3) uses four SU(2) windings. The U(1) commutators vanish. Five SU(2) windings change the radial integral and its power. A mixed action changes the one-face exponent. The numerical use of (3) in (2) is for 4D Wilson.

**PROVED.** On a set of periodic probability at least $1/2$, (2) holds and all six fundamental commutators obey
$$
                  |[h_i,h_j]-1|\le 32 n/\sqrt\beta .                \tag{5}
$$
This extra condition saves a factor of order $n$ over bounding a winding by the maximum face error times its area. To prove it let $w$ be the mean half-trace of an $ij$ plaquette. Jensen applied to the exponential used in (2) gives $2(1-w)\le232\log(2)/\beta$. For the mean half-trace $w(R,k)$ around a periodic $R$ by $k$ rectangle, $w(R,k)\ge w^{Rk}$, even if both sides make a full turn. Here are the seam details. With either direction as transfer time, multiply an invariant scalar wave function by the parallel transport $U(\gamma)$ along the spatial side. This is an isometry $J$ to matrix-valued functions with the endpoint gauge action. Its image transforms by conjugation when the endpoints coincide. The positive transfers in the scalar and matrix spaces have eigenvalues $\lambda_a$ and $\mu_b$. Taking the trace of $T_0^{N-k}J^*T_{xy}^k J$ and dividing by $Z$ gives the rectangle by integration of the temporal links, also for $k=N$. The two endpoint indices then travel along the same time line when $x=y$, one in each orientation. They produce the commutator in the trace. The normalized expression is a $k$th moment of $\mu_b/\lambda_a$ with weights $\lambda_a^N|\langle b,Ja\rangle|^2/Z$. They sum to one. This is row 1143, (8), with the coincident endpoint action just described. The Wilson one-link eigenvalues are positive. Jensen in each of the two directions gives the asserted lower bound, since $w\ge0$ in (2)'s range. Hence $\mathbb E|[h_i,h_j]-1|^2\le232(\log2)n_i n_j/\beta$. The six areas sum to $3n^2+3nT\le3(1+1/256)n^2$. The union bound for (5) costs at most $232(7/10)3(1+1/256)/32^2<49/100$. The failure bound in (2) is below $1/100$, since $\log2<7/10$ gives $e^{81}>2^{115}$. In U(1) (5) is exact with zero on the left. The transfer moment works also in 5D and for a positive-type K7 weight. Its one-plaquette input must be taken from the corresponding law. [Rectangle moments](gap-solve-astra62.md)

## Removing the tree and bounding the Gaussian error

Use coordinate order time, space, space, space. Use the tree made by the ordered paths $1^{x_1}\cdots4^{x_4}$ from the root, $0\le x_i<n_i$. Tree gauge fixes their links to one with unit Haar factor. Retain the four base seam links $h_i$. Put $B_e=h_i$ on an $i$ seam and $B_e=1$ elsewhere. Write each of the other $M$ links as $\exp(x_e)B_e$, with $x_e$ an imaginary quaternion. Set $x_e=0$ on fixed links. In this paragraph only, write $z_j$ for a vertex coordinate, to distinguish it from $x_e$. Define
$$
 a_e=\sum_{j>i}z_j+{\bf1}_{z_i=n_i-1}\,n_i\sum_{j<i}z_j,\qquad
 K_1=\sum_e a_e<5nV,\qquad a_e<4n^2 .                              \tag{6}
$$
Move the last step of the path past each later coordinate. At a wrap, move the full $i$ cycle in front of the earlier coordinates. This gives at most $a_e$ elementary squares. Each later direction gives a strip of width one. Each earlier direction at a wrap gives a strip of width $n_i$ and length $z_j<n_j$. Each strip uses distinct physical faces. Different strips have different orientations. Every face used wraps in at most one of its two directions, so its $B$ curvature is one, for *any* $h$. This proves $|U_e-B_e|\le a_e\max_f|U_f-1|$. Summing (6) over the torus gives $K_1/V=3\sum_j(n_j-1)/2$, by averaging the coordinate $z_j$ and the wrap indicator in a different direction.

Let $b_f=B_f-1$ in $\mathbb R^4$ and let $L=L_h$ be the derivative at $x=0$ of the vector of plaquette quaternions. It maps $\mathbb R^D$ to $\mathbb R^{4p}$. Differentiating the same strip identities reconstructs each $x_e$ from $(Lx)_f$ on those faces. Each coefficient is an orthogonal quaternion multiplication, possibly with a sign or an inversion derivative. Read its three tangent components. This gives a real matrix $R$ with
$$
       RL=I,\qquad Rb=0,\qquad \|R\|_F^2\le3K_1.                   \tag{7}
$$
Indeed only the double-seam faces can have $b_f\ne0$. Each of the three scalar rows for edge $e$ has squared length at most $a_e$. At the base the strip plaquettes equal one, so derivatives of the paths that conjugate them cancel. This justifies (7) also for noncommuting $h$. If $P_L$ denotes orthogonal projection onto $\operatorname{im}L$, the least-squares inverse is $L^+=RP_L$. Its three rows for edge $e$ have total squared norm at most $3a_e$. These estimates concern the transverse fluctuations for any windings. For U(1) there is one row per edge, and in five dimensions (6) has five directions. They depend only on the group geometry of K7 and apply there to the curvature coordinates as well.

The operator norm of this particular reconstruction also satisfies
$$
                            \|R\|^2\le4 n^4.                         \tag{8}
$$
For a strip in direction $j$ used by an edge in direction $i$, take norms of its quaternion coefficients first. If $j>i$, a row uses at most $n_j$ faces. A face occurs in at most $n_j\prod_{k>j}n_k$ rows. Indeed coordinates before $j$ are fixed by the face, and only the end of the strip and the later coordinates can vary. If $j<i$, the edge wraps. A row uses at most $n_i n_j$ faces, and the column count is at most $n_j\prod_{k>j,k\ne i}n_k$. Earlier coordinates have been kept, later coordinates have been moved out of the strip, and the wrapping edge has a fixed $i$ coordinate. Both products of row and column bounds are $r_j^2=n_j^2\prod_{k>j}n_k$. Cauchy–Schwarz on a row followed by the column count gives block norm at most $r_j$. Summing over $j$ in each output direction and applying Cauchy–Schwarz again gives $\|R\|^2\le2\sum_j r_j^2$ because each face orientation serves two output directions. In time-first order the sum is $T^2n^3+n^4+n^3+n^2$. Here $T^2/n\le1/8$, which proves (8).

For $h$ fixed put
$$
 G_h=(2\pi^2)^{-M}(2\pi/\beta)^{D/2}
                       \det(L_h^*L_h)^{-1/2},\qquad G_*=G_{(1,1,1,1)} .
$$
These are Gaussian integrals in the $M$ free links, with their local Haar density at zero. Use $y=b+Lx$. The error in a single plaquette is $|U_f-1-y_f|\le r_f=2\sum_{e\in\partial f}|x_e|^2$. To see this, differentiate along $\exp(sx_e) B_e$ twice. Every undifferentiated factor is a unit quaternion. The second derivative is at most $(\sum_{e\in\partial f}|x_e|)^2$. Taylor's integral remainder supplies the factor $1/2$. Thus $\sum_f r_f\le12\|x\|^2$.

**PROVED.** Assume $\beta\ge2^{128}$. On (2), $|x_e|\le(65/64)a_e\delta$, since the angle is $2\arcsin(|U_e-B_e|/2)$ and $4n^2\delta<1/64$. Also $\max r_f\le8(65/64)^2(4n^2)^2\delta^2<\delta$ using $n\le2^{13}$. It follows from (7) that
$$
 A\ \ge\ \tfrac12\langle y,(I-36\delta R^*R)y\rangle.              \tag{9}
$$
Indeed replacing $U_f-1$ by $y_f$ costs at most $(\delta+r_f/2)r_f$ in half its squared length. The loss is at most $18\delta\|x\|^2$. The matrix subtracted in (9) has norm below $3/4$ by (8), since $36\cdot18\cdot4/2^{12}<3/4$.

Allocate $\gamma=2^{-48}$ of the action to the windings. Row 1143's plane inequality $A\ge W/Q$ follows by filling each fundamental rectangle and applying Cauchy–Schwarz to its $n_i n_j$ faces. Distinct pairs use disjoint orientations. For the other fraction use (9), replace the Haar density by its upper bound $(2\pi^2)^{-1}$ per link, and extend the Gaussian to all of $\mathbb R^D$. Completing the square in the positive metric gives a factor at most one from the affine shift. On the subspace $\operatorname{im}L$ the log of the determinant correction is at most $36\delta\|R\|_F^2$, by $-\tfrac12\log(1-z)\le z$ for $0\le z\le3/4$. The temperature change costs at most $D\gamma<1$ in the log. Thus the conditional contribution of (2) is at most
$$
      G_h\,\exp(1+36\delta\,3K_1)\,\exp(-\beta\gamma W/Q).
                                                                        \tag{10}
$$
In the four boxes $36\delta\,3K_1< 36\cdot18\cdot15\cdot2^{57-64}<76$. Equations (8)–(10) hold with the stated action for SU(2). The compact Wilson cosine has the same chord identity and smaller tangent dimension. In five dimensions each edge belongs to eight plaquettes and the coordinate sums have a fifth term. K7 has an extra adjoint action term that (9) does not estimate with the Wilson Gaussian normalization.

We also need a lower bound. In (4) set $\kappa=2^{-28}\beta^{-1/2}$, $R_0=2^{-30}$ for its radius $R$. Then $\log(R_0/\sqrt\kappa)=(\log\beta)/4-16\log2\ge(\log\beta)/8$, and $\beta\|b\|^2\le4p\,2^{-56}<1$. On this winding set integrate over $x$ with $\max_f |(Lx)_f|\le16/\sqrt\beta$. Now $|x_e|\le16a_e/\sqrt\beta$ by (7), $|y_f|\le\delta$ and $\max r_f\le\delta$. Reversing the Taylor bound gives $A\le\|b+Lx\|^2/2+18\delta\|x\|^2$. The Haar factor $(\sin|x_e|/|x_e|)^2$ is at least $e^{-|x_e|^2}$ on this chart, by $\sin t/t\ge1-t^2/6$ for $0\le t\le1$. Pair $x$ and $-x$ on the integration set. The linear term in the exponent then gives a hyperbolic cosine at least one. The extra quadratic cost in the log integral is at most $(18\delta+1/\beta)\|L^+\|_F^2<40$, by $\log(1+z)\le z$ and (7). Under this new centered Gaussian every face covariance of $Lx$ is at most $I_4/\beta$ as a quadratic form. The probability of the cutoff just used is at least $1-4p e^{-64}>1/2$. Indeed the Gaussian exponential moment at $\beta/4$ is at most $(1-1/2)^{-2}=4$. The conditional periodic integral is therefore at least $G_h e^{-42}$ on the winding set (4).

## The determinant at commuting windings

**PROVED.** For any commuting tuple $H$, $G_H/G_*<2^{610}$. The estimate is uniform over the whole flat locus, including its central points.

Let $C=d_H$ be the covariant curl on **all** links at the flat seam field. Put $U=d_H$ for the vertex gradient, and let $U'$ omit the root vertex. These matrices use unweighted Euclidean norms. At a flat field, identifying each face tangent with the Lie algebra is orthogonal. Thus $L^*L$ at $H$ is the compression of $C^*C$ to the free edge columns $B$. Put $m=2^{-36}$, $D_0=U^*U+m^2 I$ and $M_1=C^*C+m^2 I$. The commuting single-step shifts are unitary on the complexification of the vertex space. They admit a common orthonormal eigenbasis. On each eigenvector the gradient is a vector $v$ of four shift differences, and curl acts by $v\wedge$. Hence
$$
             \det M_1=(m^2)^{3V}(\det D_0)^3 .
$$
This also holds when $v=0$. The massive vertex determinant is at least its value at identity windings. In fact $D_0=(8+m^2)I-H_{\rm adj}$, where $H_{\rm adj}$ is the sum of eight covariant shifts. In the convergent trace series for $\log\det D_0$, the term at length $k$ is $-\operatorname{Tr}(H_{\rm adj}^k)/(k(8+m^2)^k)$. A closed walk contributes the trace of an orthogonal color transport, at most three. The identity field gives three at every such walk. This proves the determinant inequality on the finite torus, including windings of any length.

Use columns $[U',B,E]$ on the full link space, where $E$ consists of the four base seam edges in three colors. The change of coordinates has absolute determinant one. Its tree block is the root-deleted gradient on a tree and the remaining coordinate columns are unit vectors. Eliminate $U'$ first in the Gram matrix for $M_1$. Its first block has determinant $(m^2)^{3(V-1)}\det(U'^*U')$, since $CU'=0$. On $B$ the next block is $L^*L+m^2 B^*\Pi B$, where $\Pi$ projects perpendicular to the based gradients. Its determinant divided by $\det(L^*L)$ lies in $[1,e]$, since $m^2\|L^+\|_F^2\le m^2\,3K_1<1$. The last positive Schur complement acts on twelve columns. It is bounded above by $25I$ since $\|C\|\le\sqrt{24}$ by face and edge incidence. At identity windings it is bounded below by $(m^2/n)I$. Indeed, for any prescribed vector of base variations, minimizing over earlier columns leaves its sum around each fundamental coordinate loop fixed. A based gradient telescopes there and $B$ vanishes on these loops. The four loops have disjoint edges. Cauchy–Schwarz gives squared link norm at least $1/n$ times the squared norm of the twelve prescribed components.

For clarity, write $D_{0,*}$ for $D_0$ at the identity. The vertex minor at $H$ obeys $\det(U'^*U')\le\det D_0/(m^2)^3$. This follows by first adding $m^2 I$ to the minor and taking the last three coordinates by Schur complement. That complement is at least $m^2 I$ by minimization. At the identity the minor is $(\det'\Delta/V)^3$ for the scalar graph Laplacian $\Delta$. Its nonzero eigenvalues are at least $16/n^2$. Thus $\det D_{0,*}\le e(m^2)^3 V^3\det(U'^*U')_*$, since $3V m^2n^2/16<1$. Combining the three elimination factors, taking the square root and using $\det D_{0,*}/\det D_0\le1$ gives
$$
 \frac{G_H}{G_*}\le e V^{3/2}(5\sqrt n/m)^{12}<2^{610}.             \tag{11}
$$
The central normalization itself is row 1145's real cofactor identity. With $M=3(V-1)$ it reads
$$
 G_*=\left[(2\pi^2)^{-1}(2\pi/\beta)^{3/2}\right]^M
                       V^{3/2}(\det'\Delta)^{-3}.                    \tag{12}
$$
The root cofactor comes from the constant scalar eigenvector. The four harmonic seam norms have product $\prod_i(\sqrt V/n_i)=V$ on the rectangle. These are the factors in (12). For U(1) all adjoint transports are identity. In five dimensions the exponent on $\det D_0$ in the curl formula is four and there are fifteen base columns. A mixed weight with the same quadratic stiffness has the same flat kinetic determinant, while its nonlinear error requires its own estimate. [Central cofactor](gap-solve2-astra62.md)

## Moving off the flat locus

**PROVED.** On (5),
$$
                  \log G_h\le \log G_*+610\log2+
                                15640\,n^5/\sqrt\beta .              \tag{13}
$$
On the winding set (4) used in the lower bound, $\log G_h\ge\log G_*-15$.

Take a winding with largest imaginary length $r$ and use its direction as an axis. If $r=0$ all four elements are central. Otherwise project each quaternion onto the real plane spanned by $1$ and this axis, then normalize. The resulting $H_i$ commute. The discarded length $w_i$ satisfies $w_i\le r$ and $2r w_i\le\epsilon=32n/\sqrt\beta$ by (5). Thus $w_i^2\le\epsilon/2$. Join $H_i$ to $h_i$ by the short unit-sphere geodesic, parametrized by $s\in[0,1]$ with constant speed at most $a=\max_i\arcsin w_i$. Here $a^2\le17n/\sqrt\beta$, using $\arcsin w\le(65/64)w$ in this range. Conjugation by the pure unit quaternion along the axis maps the geodesics at $s$ to those at $-s$. The pinned determinant is invariant under simultaneous conjugation. Its first derivative at zero therefore vanishes.

Here are details of the second-derivative estimate. Express the face derivatives in orthogonal frames, and call the resulting matrix $C_s$ on the free columns. Put $f(s)=\frac12\log\det(C_s^*C_s)$. Equations (6)–(7) prove full column rank on the entire path. Let $P=C_s^+$ and $\Pi=C_sP$. Direct differentiation of $P=(C_s^*C_s)^{-1}C_s^*$ gives
$$
 f''=\operatorname{tr}(C_s''P)-\operatorname{tr}((C_s'P)^2)
       +\operatorname{tr}\big[(C_s^*C_s)^{-1}C_s'^*(I-\Pi)C_s'\big].
$$
The last two terms each have absolute value bounded by $\|C_s'P\|_F^2$. Each edge block of $P$ has squared Frobenius norm at most $3a_e$ by (7), in any of these orthogonal face frames.

Interior face rows are independent of $s$. On a face with just one seam use the left tangent frame, multiplying its variation on the right by the inverse face product. With the seam in direction $i$, the row is $x_i(z)+\operatorname{Ad}_{h_i}x_j(z+i)-x_i(z+j)-x_j(z)$. If the seam is in direction $j$, the varying coefficient multiplies $x_i(z+j)$. Thus just one nonwrapping edge changes coefficient. Its first and second derivative norms are at most $2a$ and $4a^2$.

For a double-seam face write its four base factors $B_i B_j B_i^{-1} B_j^{-1}=S T'$ with $S=B_iB_j$. Use the face frame that multiplies the variation by $S^{-1}$ on the left and $(T')^{-1}$ on the right. The four coefficients are adjoints by words of lengths $2,1,1,2$, with the signs of the last two reversed. For example the first is $\operatorname{Ad}_{S^{-1}}$ and the last is $-\operatorname{Ad}_{T'}$. Their first derivative norms are at most $4a$ and their second derivative norms at most $16a^2$, by the product rule on the unit factors and their inverses.

There are at most $3V(1/T+3/n)<4n^3$ single-seam faces. The sum of $a_e$ on their varying edges is at most $12n^4$ since $a_e\le3n$ on a nonwrapping edge. There are at most $3n^2+3nT<4n^2$ double-seam faces. The sum of $a_e$ on their *four* incident edges, counted with multiplicity, is below $4n^4$. To check this count, consider a time–space double seam in spatial direction $j=1,2,3$ in spatial order. Each of its $n^2$ faces has two spatial seam links. The average of their combined $a_e$ is
$$
        n(T-1)+n(j-1)(n-1)+(3-j)(n-1).
$$
The two time positions are $T-1$ and zero. Each other spatial coordinate has mean $(n-1)/2$. The two time links contribute at most $6n$ per face. Summing over $j$ bounds this part by $3n^4+3n^3T+21n^3$. The three spatial pairs have $nT$ faces each, with $a_e<3n^2$ on each incident edge by (6) and the time-first order. They add at most $36n^3T$. Since $T/n\le1/256$ and $n\ge4096$, the claimed bound follows.

On a double face, Cauchy–Schwarz on the sum of its four edge blocks costs a factor four in squared norm. The single faces and then the double faces give
$$
 \|C_s'P\|_F^2\le (144+768)n^4a^2,\qquad
 \|C_s''P\|_F^2\le(576+12288)n^4a^4 .
$$
Only the rows on seam faces contribute to $\operatorname{tr}(C_s''P)$. There are fewer than $15n^3$ scalar rows there in the three-component frames. Cauchy–Schwarz on their diagonal gives an absolute bound $456n^{7/2}a^2<8n^4a^2$. Consequently $|f(1)-f(0)|<920n^4a^2$ whenever $f'(0)=0$. This proves (13) by (11). For the lower winding patch take geodesics from the identity instead. Here $f'(0)=0$ because it is an invariant linear functional on four copies of the three-dimensional rotation representation. Each component vanishes by a rotation reversing its argument. All speeds are at most $2R_0$, and $920n^4(2R_0)^2<15$.

For the compact U(1) twin the derivative of the framed curl is zero at all windings. The five-dimensional SU(2) winding comparison also has the conjugation symmetry, with five winding variables and ten face orientations. Its counts and photon term differ. The determinant argument reads the quaternion geometry in K7. Controlling the mixed nonlinear weight near its specified point would require an estimate outside this small-plaquette range.

## The four Wilson masses and the signed step

**PROVED.** For these four tori and every $\beta\ge2^{128}$,
$$
 -200\ <\ \log\frac{Z_+(n,T)}{G_*(n,T)\,\beta^{-3}\log\beta}\
      <\ 700+X_n,\qquad X_n=15640\,n^5/\sqrt\beta .                 \tag{14}
$$
For the upper bound use the common good event (2), (5), whose contribution is at least half of $Z$. Insert (13) in (10). The remaining winding integral is at most $16(\beta\,2^{-48}/Q)^{-3}\log\beta$ by (3). The fixed log cost is below $77+(1+610+4+222)\log2<700$. For the lower bound use (4), the conditional lower bound $G_he^{-42}$ and $\log G_h\ge\log G_*-15$. The radius integral contributes at least $(\log\beta)/8$, the sixth power of $\kappa$ contributes $2^{-168}\beta^{-3}$, and the neutral projection costs at most eight. The fixed loss is below $57+196\log2<200$.

Put $\rho=512$, $v=n/\rho$, and
$$
 H_n=3\log\big[(2\pi^2)^{-1}(2\pi)^{3/2}\big]
       -\tfrac32\log\beta-\log\log\beta
       -\tfrac92\log(2\rho)+6S_n .
$$
The product of the scalar Laplacian eigenvalues over time at nonzero spatial momentum is $e^{T\omega}(1-e^{-T\omega})^2$. The nonzero time modes at spatial momentum zero have product $T^2$. These identities follow from the roots of $z^T-1$, as in row 1145, (11). Inserting them in (12) gives exact cancellation of the extensive factors in the log ratio. For $P(n)=Z_+(n,2v)/Z_+(n,v)^2$, (14) now gives
$$
             -1600-2X_n<\log P(n)-H_n<1100+X_n .                  \tag{15}
$$
The error in $\log P(2n)-\log P(n)-6(S_{2n}-S_n)$ lies between $-2700-2X_{2n}-X_n$ and $2700+X_{2n}+2X_n$. At $n=4096$ and the worst allowed $\beta=2^{128}$ we have $X_{8192}=31280$ and $X_{4096}=1955/2$. Thus the loss is below 66238. Inequality (1) gives the signed, full Wilson result
$$
     \boxed{\quad\log P(8192)-\log P(4096)>167000
                           \qquad(\beta\ge2^{128}).\quad}           \tag{16}
$$
Both times, both spatial volumes, the projection and the coupling in (16) are those of the actual Wilson integral. No limit is taken. The number $167000$ is a gain in log purity. The endpoint is in **bare** units, $g_{\rm bare}^2=4/\beta$. Equation (15) also controls the level of each readout. The four-dimensional winding factor $\beta^{-3}\log\beta$ is essential for an error uniform all the way to $\beta=\infty$.

## A comparison that uses mean link errors

**PROVED.** Let $L$ have full column rank and write its image coordinates in $p$ Euclidean face blocks of dimension at most four. For $d>0$ put $\phi_d(z)=|z|^2/2$ if $|z|\le d$ and $\phi_d(z)=d|z|-d^2/2$ otherwise. For $t>0$ and any fixed face vector $b$,
$$
 \int e^{-t\sum_f\phi_d(b_f+(Lx)_f)}\,dx
 \le { (2\pi/t)^{D/2}\over\sqrt{\det(L^*L)}}
 \left(1+\sum_{k\ge1} 2^{2k}e^{-t d^2 2^{k-3}}\right)^p.             \tag{17}
$$
To prove this, take $2^{k-1}d\le |z|\le2^k d$, $k\ge1$. The difference $\phi_d(z)-2^{-k}|z|^2/2$ increases with $|z|$ there. Its minimum is $(3\cdot2^{k-3}-1/2)d^2\ge2^{k-3}d^2$. Bound the exponential by a sum of Gaussians, including the original Gaussian for the inner ball. All terms are positive. In each term weaken the indicated face rows one block at a time. Replacing weight one by $2^{-k}$ decreases the current Gram matrix by a positive form of rank at most four. Relative to the current matrix, every new eigenvalue is at least $2^{-k}$, and at most four differ from one. The inverse square root of the determinant grows by at most $2^{2k}$. Completing the square leaves the exponential of minus a nonnegative residual. Summing the products proves (17).

Set $B=\sqrt\beta$, $d=18/B$ and $\gamma=2^{-48}$. Let $E$ be the common event (2), (5), and write $\nu$ for the periodic Wilson law conditional on $E$. Below we only use boxes with $1024\le n\le8192$, $T=n/512$ or $n/256$, and $B\ge2^{37}$. In (3) all four integral arguments used for (2) are at least 16 in this range. The ratio cost per site is at most $2^{58}$ since $V\ge2^{31}$. The two failure bounds giving $\Pr(E)>1/2$ therefore still hold. The paths have $4n^2d<1/16$ in this range, so their angles satisfy $|x_e|\le(65/64)|U_e-B_e|$ on $E$.

Each of the at most three strips in (6) is a rectangle. Its transport may be conjugated or inverted. Both operations preserve chord distance from one. For a strip with $A_s$ faces the rectangle moment proof of (5) gives $\mathbb E|U_{\partial s}-1|^2\le232(\log 2) A_s/\beta$. Cauchy–Schwarz on the three distances, followed by conditioning on $E$, gives
$$
 \beta\,\mathbb E_\nu |x_e|^2
 \le 2(65/64)^2\,3\cdot232(\log 2)\,a_e <1024\,a_e .               \tag{18}
$$
This allows the large seam links to enter through their mean square. The calculation uses the area of each strip only once.

The slope of $\phi_d$ has norm at most $d$, and $\phi_d(z)\le |z|^2/2$. Thus $\sum_f\phi_d(b_f+(Lx)_f)-A\le12d\|x\|^2$. Bound the integral of the reference density with exponent $-t\sum\phi_d-\beta\gamma W/Q$ by (17), taking $t=(1-\gamma)\beta$ and including the constant Haar density at zero. On $E$ the true Haar density is at most this constant. The reference integral divided by the mass of $E$ is at least the $\nu$-mean of the ratio of reference density to true density on $E$. Jensen for the logarithm and $A\ge W/Q$ give an upper log cost of at most $12\beta d\,\mathbb E_\nu\|x\|^2$. Here the reference integral can be restricted to windings obeying (5). Its Gaussian width costs $-(D/2)\log(1-\gamma)<1$. In (17), $td^2/4>80$. The sum there is at most $8e^{-80}$, by bounding the ratio of consecutive terms by $4e^{-80}$. Hence its log cost over $p<2^{47}$ faces is below one. Equations (17)–(18) replace the small operator norm required by (9).

The clipped quadratic estimate uses one real tangent coordinate in the U(1) twin. It also works in 5D SU(2) and in K7 with the same four real quaternion components per face. The incidence count $12$ becomes $16$ in five dimensions. The Wilson action and its rectangle moment supply (18). The K7 weight supplies a different action and needs its own moment comparison.

## The determinant cost is supported on the double seams

**PROVED.** Write $s_2=3n^2+3nT$ for the number of faces that wrap in two directions. Put $\epsilon=\max_{i<j}|[h_i,h_j]-1|$. On every winding tuple, for $0<\mu\le1$,
$$
 \log(G_h/G_*)\le 6\log(25/\mu)
 +192s_2\epsilon(1+1/(V\mu))\log(17/\mu)
 +24s_2\epsilon^2/\mu+\tfrac32\mu K_1 .                            \tag{19}
$$
Here $\mu$ is a squared mass introduced in the determinant. It can be chosen independently on each rectangle.

On vertex colors set $S_i f(z)=\operatorname{Ad}_{B_i(z)} f(z+i)$, $d_i=S_i-I$, $U=(d_i)_i$, $D_0=U^*U+\mu I$. On **all** link colors let $C$ be the true face derivative in left tangent frames and let $\widetilde Cx_{ij}=d_i x_j-d_j x_i$. If $F=B_f$ is the base plaquette, then
$$
 (C-\widetilde C)x_{ij}(z)=(I-\operatorname{Ad}_F)
       \big(\operatorname{Ad}_{B_j(z)} x_i(z+j)+x_j(z)\big).
$$
This follows by varying the four factors in the plaquette from the left. The coefficient has norm at most $2\epsilon$ at a double seam and vanishes elsewhere. Let $W_e$ count the double-seam faces incident to edge $e$, and let $W$ multiply each edge color by this count. Set $H=C^*C+UU^*+\mu I$ and $D_4=\bigoplus_{i=1}^4 D_0$. Then
$$
            -16\epsilon W\ \le H-D_4\le16\epsilon W .
$$
In fact each of $Cx_f$ and $\widetilde Cx_f$ has norm at most $2(\sum_{\partial f}|x_e|^2)^{1/2}$. The difference of their squared norms costs at most $8\sqrt2\,\epsilon\sum_{\partial f}|x_e|^2$. In $\widetilde C^*\widetilde C+UU^*$ the diagonals agree with $U^*U$ because each shift is unitary. An off-diagonal block is $[S_i,S_j^*]$. Its two paths differ by transport around the face based at $z-j$. The block and its transpose cost at most $2\epsilon$ times the sum of squares on its two affected edges. The sum of these two bounds is below the stated constant.

Here are Green function bounds including the constant mode. On the scalar torus the diagonal of the inverse Laplacian with its constant mode removed is below one. Indeed a spatial momentum with largest centered index $r>0$ has eigenvalue at least $16r^2/n^2$ and its shell contains at most $24r^2+2\le26r^2$ points. Sum over the time coordinate first and then the at most $n/2$ shells. Their contribution is at most $13/16$. The spatial zero and nonzero time indices add at most $T^2/(4V)$ by $\sum_{k\ge1}k^{-2}\le2$. The diagonal block of $D_0^{-1}$ thus has norm at most $1+1/(V\mu)$. To see the domination, expand the inverse in walks with denominator $8+\mu$. Each walk has color transport of norm one. The scalar kernel counts the same walks.

If $U'$ omits one root vertex, the diagonal blocks of $(U'^*U')^{-1}$ have norm at most four. Killing the scalar walk at the root makes its adjacency spectral radius strictly less than eight. The maximum principle gives this strict inequality on a finite connected graph, also for the absolute value of an eigenvector. The walk expansion with killing therefore bounds the color inverse by the scalar Dirichlet inverse. Its diagonal at $z$ is $\langle\delta_z-\delta_0,\Delta^+(\delta_z-\delta_0)\rangle$. To verify this formula solve the mean-zero Poisson equation with this source and subtract the solution's root value. The Fourier weight $|e^{ikz}-1|^2\le4$ gives the asserted bound.

Let $R=D_4^{-1/2}HD_4^{-1/2}$. Each eigenvalue is at least $\mu/17$ since $H\ge\mu I$ and $D_0\le17I$. On $[\mu/17,1]$ the chord bound for $-\log x$ is $2\log(17/\mu)(1-x)$. The sum of the eigenvalue deficits below one is at most $16\epsilon\,\operatorname{Tr}(D_4^{-1}W)$, by taking the trace on the corresponding spectral subspace. The four edge incidences per face and three colors per edge bound this trace by $12s_2(1+1/(V\mu))$. It follows that
$$
     \log\det H\ge4\log\det D_0
                   -384s_2\epsilon(1+1/(V\mu))\log(17/\mu).
$$
For $M_1=C^*C+\mu I$, the determinant lemma and $M_1^{-1}\le I/\mu$ give $\det M_1\ge\det H\,\mu^{3V}/\det D_0$. Compute an upper bound for $\det M_1$ in the determinant-one basis $[U',B,E]$ of (11), with $B$ the free columns and $E$ the twelve base columns. Each Schur complement is at most the corresponding diagonal block. Infinitesimal gauge covariance gives $(CU'\psi)_f=\pm(I-\operatorname{Ad}_{B_f})\psi(z)$, with zero value for the omitted root. Thus the first block has determinant at most $\mu^{3(V-1)}\det(U'^*U')\exp(48s_2\epsilon^2/\mu)$. This uses the Dirichlet diagonal bound, three colors, and $\log\det(I+K)\le\operatorname{Tr}K$ for $K\ge0$. The second block has determinant at most $\det(L^*L)\exp(3\mu K_1)$ by (7). The last block is at most $25I$ by face incidence. As in (11), $\det(U'^*U')\le\det D_0/\mu^3$.

Finally $\det D_0\ge\mu^3(\det'\Delta)^3$. The trace-log walk expansion in (11) works for any transports and bounds the determinant below by its value at the identity. Dropping the added mass in the nonconstant scalar modes gives the displayed inequality. Combining the bounds yields $\det L^*L\ge(\mu/25)^{12}(\det'\Delta)^6$ times the exponential of minus the three error costs before taking the square root. At the identity $\det L_*^*L_*=(\det'\Delta)^6/V^3$ by (12). Dropping the favorable factor $V^{-3/2}$ gives (19).

In U(1) every adjoint shift is the ordinary shift. Both seam errors vanish and $G_h=G_*$ exactly. In five dimensions the same square completion has five diagonal blocks, ten orientations and fifteen base columns. The pure-group estimate on double seams applies to the geometry of K7 too. Its Wilson-plus-adjoint action has different first and second variations in the mass integral.

## The shortest admissible doubling

**PROVED.** For $n=1024$ and short time $v=2$,
$$
             S_{2048}-S_{1024}>\frac{11}{15000}\,1024^3 .             \tag{20}
$$
This permits a second test with fewer links and a larger proved margin. Keep (1) for the original pair.

Group the fine spatial momenta into the eight lifts of each coarse momentum $m$. Set $x_i=\sin^2(\pi m_i/(2n))\in[0,1/2]$ and $r=\sum x_i$. A lift indexed by $J\subset\{1,2,3\}$ replaces $x_j$ by $1-x_j$ for $j\in J$. Call the resulting sum $r_J$. Write
$$
 C(r)=1+8r+8r^2,\qquad a(r)=1+8r-\tfrac83 r^2,\qquad
 l(v)=-\tfrac12\log(1-v^{-2}).
$$
The positive loss $-F(2\omega)$ of the coarse mode is $l(A)$ with $A=1+8r-8\sum x_i^2\le a(r)$. The positive loss of each fine lift at time four is $l(C(r_J))$. These formulas follow from $\tanh^2 t=1-\cosh^{-2}t$ and the double-angle identities. Exclude the common zero mode from both sums. Every other common mode gains at least
$$
 l(a(r))-l(C(r))\ge\frac{1-(a(r)/C(r))^2}{2a(r)^2}.
$$
Expand $-\log(1-z)$ and keep the first difference. All remaining differences are positive. The function $a$ increases up to $3/2$. The ratio $a/C=1-(32/3)r^2/C$ decreases. On an interval $[j,k]$ a lower bound is therefore $(1-(a(j)/C(j))^2)/(2a(k)^2)$.

Here is the rational check used for that bound. In the table $r=h/32$, $A_h=384+96h-h^2$ and $C_h=128+32h+h^2$, so $a(h/32)=A_h/384$ and $C(h/32)=C_h/128$. For consecutive endpoints $h,H$ the entry $q$ asserts $81920000(9C_h^2-A_h^2)\ge q\, A_H^2 C_h^2$. This is the preceding lower bound in units of $1/10000$, after clearing positive denominators.

| $h$ | $H$ | $q$ |
|---:|---:|---:|
| 2 | 3 | 90 |
| 3 | 4 | 116 |
| 4 | 6 | 116 |
| 6 | 8 | 116 |
| 8 | 12 | 116 |
| 12 | 16 | 116 |
| 16 | 20 | 116 |
| 20 | 24 | 116 |
| 24 | 32 | 90 |
| 32 | 40 | 90 |
| 40 | 48 | 90 |

The fraction of coarse modes with $r<1/16$ is less than $1/25$. Each coordinate there has $|m_i|<n/6$ because $\sin(\pi/12)>1/4$. The fraction with $r<3/32$ is less than $1/15$, since $\sin^2(\pi/10)=(3-\sqrt5)/8>3/32$ forces $|m_i|<n/5$. The integer counts are at most $343^3$ and $411^3$, respectively, out of $1024^3$. Translation of all three indices by $n/2$ pairs at least half the modes with $r\le3/4$. Indeed the two $x_i$ of a pair sum to $1-(\sin t+\cos t)/2\le1/2$ for $t=\pi|m_i|/n$. Thus the common gain per coarse grid point is at least $\big(90(24/25)+26(1/2-1/15)\big)/10000$ on average.

For the seven extra lifts, $l(C(s))\le[2(C(s)^2-1)]^{-1}$. The left side is convex for $s>0$. Its series consists of positive multiples of $[(1+(4+2\sqrt2)s)(1+(4-2\sqrt2)s)]^{-2k}$, each log-convex. Interpolate the sum of the seven losses to the vertices of $[0,1/2]^3$ with affine weights in each coordinate. At a vertex with $k$ coordinates equal to $1/2$, the bounds for $k=0,1,2,3$ are, in that order,
$$
 3/576+3/4800+1/18816,\quad 1/96+4/1920+2/10080,\quad
 3/576+4/4800,\quad 7/1920.
$$
Only $k=1$ needs $127/10000$. The other three are below $61/10000$. Under the uniform momentum sum the three affine weights factor. With $p$ the mean of $2x_i$, the total vertex weight for $k=1$ is $3p(1-p)^2\le4/9$. Thus the extra loss per coarse point is less than $(61+66\cdot4/9)/10000$, also counting the seven lifts above zero. Subtraction gives (20).

For half-turn U(1) the same free gain has coefficient two. For 5D SU(2) there are sixteen lifts per coarse mode in four spatial directions and nine polarizations. The count (20) is specific to three spatial directions. The K7 quadratic dispersion at positive stiffness gives the same three-direction sum. The sign certified here includes this mesh effect.

**PROVED.** A second bound on the extra lifts improves (20) to
$$
       6(S_{2048}-S_{1024})>
       \frac{94466093}{5000000000}\,1024^3 .                        \tag{21}
$$
Interpolate at $0,1/4,1/2$ in each coordinate. The sum of the seven upper bounds is at most $66/10000$ at every vertex except permutations of $(0,0,1/2)$, where it is below $127/10000$. Here is one way to check the fractions by hand. Write a vertex as $(i,j,k)/4$. With $b(m)=1/[2((1+2m+m^2/2)^2-1)]$, its bound is the sum of $b(m)$ over the seven choices of replacing a nonempty subset of $i,j,k$ by $4-i,4-j,4-k$ and adding the three indices to obtain $m$. For the six new sorted triples the sums are
$$
\begin{array}{c|l}
001&b(3)+2b(5)+2b(7)+b(9)+b(11)\\
011&2b(4)+2b(6)+2b(8)+b(10)\\
012&b(3)+2b(5)+2b(7)+2b(9)\\
111&3b(5)+3b(7)+b(9)\\
112&b(4)+4b(6)+2b(8)\\
122&3b(5)+4b(7)
\end{array}
$$
The old vertices were bounded above (20). For each new row substitution of $b(m)=2/[(m^2+4m+2)^2-4]$ gives the stated $66/10000$ bound.

Let $w_0,w_2$ be the mean interpolation weights on the outer two nodes. For $t=|m_i|/n$, the upper weight is $(1-2\cos\pi t)_+$. It is zero up to $1/3$ and lies below the chord from $(1/3,0)$ to $(1/2,1)$ by convexity. Its discrete mean is at most $1/6+2/n<17/100$, by the upper rectangular sum for this increasing function on the half grid. Also $w_0-w_2=2\cot(\pi/(2n))/n-1<4/\pi-1$ by the finite cosine sum. Thus $w_0<47/100$ by $\pi>31/10$.

In lexicographic order of the ten sorted triples $000,001,002,011,012,022,111,112,122,222$, the fractions above are bounded, in units of $1/10000$, by $65,65,127,51,66,66,39,43,43,43$. These bounds increase or stay equal when a middle index is replaced by either outer index. Since the coordinate weights factor, increasing the outer probabilities to $(47,17)/100$ bounds the mean from above. Put $a=47$, $b=36$, $c=17$. The numerator of the average bound, before division by $100^3$, is
$$
 65(a^3+3a^2b)+381a^2c+153ab^2+
 66(6abc+3ac^2)+39b^3+43[(b+c)^3-b^3]=66177969.
$$
The common gain is at least $(90\cdot24/25+26\cdot13/30)/10000=(293/3)/10000$. Subtract the mean loss and multiply by six. This gives (21) with the same twin readings.

## Absolute errors for the four masses

**PROVED.** For either doubling let $n$ now denote the spatial side of any one rectangle and $T$ its time period. Set
$$
 F_{n,T}(\beta)=\log\!\left(G_*(n,T)\beta^{-3}\log\beta\right),
 \qquad s_{ij}=\beta\,\mathbb E|U_{ij}(0)-1|^2,\qquad s=\sum_{i<j}s_{ij}.
$$
Expectations in this section have the periodic Wilson law. The four distinct spatial sides used here are $1024,2048,4096,8192$. Time two on the smallest rectangle uses the ordinary periodic link integral. The two forward time bonds between the same vertices are distinct link variables. Each face still has four distinct edges. In the comb comparison the chosen pivot still occurs once, its transverse predecessor has lower coordinate sum, and each full rectangle uses each of its faces once. The path proof of (6) uses strips of width one or a full cycle and length strictly below the transverse period, so it also uses distinct faces. The two time bonds across the opposite link cuts are disjoint. For a site cut the two spatial layers are boundary layers and the two half weights factor conditional on their links. Thus the comb bounds, (7), the positive transfer moment, and the finite reflection bound used above apply also at time two. The scalar time product gives $T^2=4$ at zero spatial momentum by direct evaluation.

First take $B=\sqrt\beta\ge256n^2$. Convexity of $\log Z$ and the comb ratio from (3) give
$$
 s={2\beta\over V}\mathbb E A\le {4\over V}\log[Z(\beta/2)/Z(\beta)]
 \le232\log2<163 .
$$
All arguments of $I,J$ used in this ratio exceed 16. The plaquette part alone of the good event, denoted here by $D_f=\{\max_f |U_f-1|\le18/B\}$, has probability above $99/100$ by (2)'s proof. Write $\nu_f$ for the law conditional on this event. Since $4n^2(18/B)\le9/32$, the chart angle is at most $65/64$ times its chord. The rectangle moment and conditioning give
$$
 B^2\mathbb E_{\nu_f}\epsilon^2\le (100/99)n^2 s,\qquad
 B^2\mathbb E_{\nu_f}\|x\|^2\le (9/4)nVs.                         \tag{22}
$$
For the first bound sum the six squared commutators. For the second, a strip in directions $i,j$ has expected squared chord at most its area times $s_{ij}/\beta$. At a time edge use Cauchy–Schwarz with three equal weights. At a spatial edge use weight $1/8$ for its time strip and weight one for each of its at most two spatial strips. The squared sum is then at most $(17/8)$ times the sum of the spatial squares plus $17$ times the time square. Over the torus each pair with $i<j$ has total later-strip area $V(n_j-1)/2$ and earlier-strip area $V(n_i-1)/2$, by (6). Thus a space–space pair costs at most $(17/8)nV$ and a time–space pair at most $[3(n-1)+17(T-1)]V/2\le(17/8)nV$. Finally $(100/99)(65/64)^2(17/8)<9/4$. This proves (22).

Here is a lower bound for both $Z$ and $Z_+$. Use $\kappa=2^{-28}/B$ and $R_0=1/(16n^2)$ in (4). Then $\log(R_0/\sqrt\kappa)\ge(\log\beta)/128$. At $B=256n^2$ this reduces to $(14-\log_2 n)\log2\ge(\log\beta)/128$ for the four sides. As $B$ grows, the log radius ratio grows faster than the required lower bound. On the patch $|b_f|\le2\kappa$ and $\beta\|b\|^2<1$. The identity-end determinant argument below (13) gives $\log G_h\ge\log G_*-15$ on this patch even at $n=1024$. In its count $3+39/256+21/n<4$ and $456/\sqrt n<15$. The half-second-derivative bound is then below $930n^4a^2$ and $a\le2R_0$.

Take the Gaussian proportional to $\exp(-\beta\|Lx\|^2/2)$. Its face covariance is at most $I_4/\beta$. Its edge covariance is at most $a_e I_3/\beta$ because the reconstruction at that edge adds $a_e$ maps of norm one on distinct faces. Its block times its transpose is at most $a_e I_3$, and $L^+=RP_L$. An edge has second and fourth moments at most $3a_e/\beta$ and $15a_e^2/\beta^2$. Restrict to $\max |x_e|\le1$, a symmetric event of Gaussian probability above $99/100$. Indeed the exponential moment of $\beta |x_e|^2/(4a_e)$ is at most $2^{3/2}$ for a nonfixed edge, $a_e<4n^2$ and there are fewer than $2^{47}$ edges. On this chart Haar costs at most $\|x\|^2$ in the negative log density.

Expand the action using the plaquette remainder $r_f$ above (9). The centered linear term $\langle b,Lx\rangle$ integrates to zero on the symmetric event when applying Jensen to the logarithm of the Gaussian expectation. Before conditioning, the mean cost $\beta\sum_f (|(Lx)_f|+|b_f|)r_f$ is at most $(24\sqrt{15}+72\cdot2^{-28})K_1/B$, by Cauchy–Schwarz and the six incidences of an edge. The mean cost $\beta\sum r_f^2/2$ is at most $720\sum_e a_e^2/\beta\le(2880/256)K_1/B$. Conditioning multiplies these positive bounds and the Haar cost by at most $100/99$. With the constant shift and the probability of the chart, the integral is at least $G_h\exp(-2-110K_1/B)$. The patch measure, (4), and the neutral factor $1/8$ cost at most $200\log2$ beyond $\beta^{-3}\log\beta$. In particular
$$
 \log Z,\ \log Z_+\ \ge F_{n,T}(\beta)-170-550\,nV/B .              \tag{23}
$$

For the upper bound take $\mu=\max(1/V,4/B)$ in (19), and $d=c/B$ in (17). Use $c=12$ on all boxes for now. In the reference integral of (17)–(18), divide the density at each winding by $G_h$, and use only $D_f$ when applying Jensen. The reference integral is then at most $J(\beta\gamma/Q)$ times the common width and tail factors in (17). Jensen now adds $\mathbb E_{\nu_f}\log G_h$ to the upper log mass. This follows directly by taking the $\nu_f$-mean of the log of the true density divided by this reference density. The Haar Jacobian is at most one relative to its value at zero. The remaining action error costs at most $12c(9/4)nVs/B$ by (22).

For clarity, the constants from this use of (19) are as follows. The first term costs at most $6\log(25V)<210$. The second costs at most $192\cdot4\cdot2\cdot35\sqrt{100s/99}\,n^3/B$, since $\log(17V)<35$. The third costs at most $24(100s/99)n^4/B$. The fourth costs at most $8n+30nV/B$. For every $b=\beta\gamma/Q$, $J(b)\le 2^{12} b^{-3}\log\beta$, by (3) for $b\ge16$ and $J(b)\le1$ otherwise. The normalized winding cost is below $234\log2$. The width and conditioning together cost less than two. For $c=12$ the log tail in (17) is below one, since $p<2^{47}$ and the sum is at most $8\exp[-36(1-\gamma)]$. For $c=8$ the log tail is at most $30V/2^{22}$, since $\exp[-16(1-\gamma)]<2^{-22}$ and the geometric sum is below $5/2^{22}$.

One secant of the same pressure sharpens $s$. If $B\ge2^{23}n$, let $\beta_-=(15/16)\beta$ and $B_-=\sqrt{\beta_-}$. Then $B_->(15/16)2^{23}n\ge256n^2$ even at $n=8192$. With $s<163$, $c=12$ and $T\ge2$, the preceding upper bound at $\beta_-$ and (23) at $\beta$ have combined error at most
$$
 570+8n+60000\,nV/B_- < V/100 .
$$
Indeed the terms in units of $nV/B_-$ cost at most $324\cdot163+30+550$, plus $24(16300/99)/T$ and $192\cdot8\cdot35\cdot13/(nT)$. These sum to less than $60000$. Also $V\ge2^{31}$ and $n/V\le1/(2n^2)$. The explicit leading mass has ratio bounded in the log by $(9V/2)\log(16/15)<3V/10$. The factor $\log\beta_-/\log\beta$ only reduces it. The backward secant for $\log Z$ gives
$$
                  s\le 32\, [\log Z(\beta_-)-\log Z(\beta)]/V<10.  \tag{24}
$$
All these estimates compare positive real Wilson integrals. The clipped comparison and secant extend to U(1) and five dimensions with their own saddle powers and incidence counts. At K7 the secant in $\beta_F$ measures the fundamental plaquette at fixed $\beta_A$. Equations (23)–(24) used the pure Wilson action to evaluate it.

## A wider margin on the original mesh

**PROVED.** On the original pair, $S_{8192}-S_{4096}>300000$. In (1) retain the spatial sine correction as well as the time correction. Write $s_0=4096$, $r=|m|_2$ and $u_i=\sin(\pi m_i/(2s_0))$, so that $t^2=\sum u_i^2$. The coarse sine norm is $2\sqrt{t^2-\sum u_i^4}$. Its deficit from $2t$ is at least $\sum u_i^4/t\ge t^3/3$. The derivative of $\operatorname{arsinh}$ on $[0,2t]$ is at least $(1+4t^2)^{-1/2}$. Thus the per-mode gain in (1) increases its lower bound by a factor of at least $4/3$ when both deficits are used.

For $0<r\le640$, $3r/(2s_0)\le t\le \pi r/(2s_0)<1/4$ by $\sin x\ge x(1-x^2/6)$, and $32t<r/80$. Since $(1+4t^2)^{3/2}<3/2$, the gain is at least $96r^3 e^{-r/80}/s_0^3$. Tile space by unit cubes centered at the integer points. Every point of radius $R\in[80,560]$ rounds to a center of radius in $[R-1,R+1]$. The summand $r^3e^{-r/80}$ there is at least $(79/80)^4 R^3 e^{-R/80}>(9/10)R^3e^{-R/80}$. The corresponding sum therefore exceeds $(9/10)4\pi\,80^6\int_1^7 x^5e^{-x}\,dx$. The integral is above 78. Its full value on the positive half-line is $120$, its part below one is at most $1/6$, and its tail from seven equals $120e^{-7}\sum_{j=0}^5 7^j/j!<120\cdot340/1000$. Here $e^7>1000$ follows from $e^3>20$ and $e>5/2$. The extra modes cost less than 6144 by (1). The resulting gain exceeds $96(9/10)12\cdot78\cdot15625/4096-6144>300000$, using $80^6/s_0^3=15625/4096$. The same dispersion and twin qualifications apply as in (1).

## What the three twins give

**PROVED, compact U(1).** Use Haar probability on the circle, the cosine Wilson action, and the same eight half-turn insertions. On these rectangles, for $B\ge256n^2$,
$$
 -3<\log(Z_{+,1}/G_1)<1,\qquad
 G_1=[(2\pi)^{-1}\sqrt{2\pi/\beta}]^M\,V^{1/2}/\det'\Delta .        \tag{25}
$$
The central cofactor is (12) in one color. All four windings commute and Haar integration over them has mass one. To verify the plaquette cutoff, the one-circle integral satisfies $b^{-1/2}/8<I_1(b)<2b^{-1/2}$ for $b\ge1$. Integrate over $|\theta|\le b^{-1/2}$ for the lower bound. For the upper bound use $1-\cos\theta\ge2\theta^2/\pi^2$ on $[-\pi,\pi]$. The triangular comb comparison then gives a ratio at most $2^{24V}$ between periodic masses at $\beta/2$ and $\beta$ since $16\sqrt{120}<256$. The one-face chessboard proof uses the positive circle kernel, obtained from the real two-coordinate Gram series exactly as for quaternions. The probability that any face chord exceeds $18/B$ is at most $p2^{24}e^{-81}<1/100$.

On the good set the comb angles have $|x_e|\le(65/64)(9/32)$. Each real curl is the sum of four such signed angles and has magnitude less than $\pi$. Consequently it is the principal face angle and has magnitude at most $19/B$. The cosine bound $1-\cos y\ge(1-(19/B)^2/12)y^2/2$ there gives the Gaussian upper bound times the width correction $(1-19^2/(12\beta))^{-M/2}$. Its log plus $\log(100/99)$ is below one, since $M<3V$ and $\beta\ge256^2n^4$. For the lower bound use $1-\cos y\le y^2/2$ and restrict the centered Gaussian to $|x_e|\le1$. The edge variance is at most $a_e/\beta$ by (7), so this event has probability above $1/2$ by the Gaussian bound in (23). The neutral mass costs at most a further factor eight. This proves (25).

Thus the U(1) level lies between $H_{1,n}-5$ and $H_{1,n}+7$, with $H_{1,n}=2S_n-\tfrac32\log(2\pi\beta)-\tfrac32\log(2\rho)$. Its actual compact log-purity step differs from $2(S_{2n}-S_n)$ by less than 12. It is positive at both endpoints below. The finite-mesh sign therefore survives this interacting abelian twin, while the generalized size-log coefficient tested by check 1831 vanishes in U(1).

**PROVED, five SU(2) windings.** For $b\ge16$ the five-winding integral with the ten Wilson commutator costs obeys
$$
               2^{-40}b^{-15/4}\le J_5(b)\le16b^{-15/4}.
$$
Select the largest imaginary radius as in (3). The four other radial integrals each cost at most $\min(r^3,1/(br))$. Below $b^{-1/4}$ the remaining integral is at most $(40/\pi)\int_0^{b^{-1/4}}r^{14}\,dr$. Above it the bound is $(20/\pi)b^{-4}\int_{b^{-1/4}}^1 dr/(r^2\sqrt{1-r^2})\le(20/\pi)b^{-15/4}$. For a lower bound put all five imaginary parts in the positive chart of radius $b^{-1/4}/2$. Each ball has Haar mass at least $b^{-3/4}/64$ by the density in (4), and $bW\le5/4$. This proves the displayed constants. In (14) the normalization $\beta^{-3}\log\beta$ would therefore use the wrong winding power in five dimensions. There are four spatial momentum sums and sixteen projected insertions. Row 1827's scale term after the continuum mesh limit is $-(9/4)\log 2$ at leading order. Equations (20)–(21) give a mesh margin in three spatial dimensions. The 5D interacting step at these finite coordinates requires its own comparison. [Five-dimensional scaling](gap-step1-astra62.md#five-dimensions)

**PROVED, K7 weight test.** With $q=1-\operatorname{tr}(U_f)/2$, the shifted mixed exponent per face is $(\beta_F+8\beta_A/3)q-(4\beta_A/3)q^2$. For $\beta_A\ge0$ this lies between $\beta_F q$ and $(\beta_F+8\beta_A/3)q$. At the ladder's guide point $(3/2,9/10)$ the linear stiffness is $39/10$, while a central negative plaquette costs exactly $3$. Both numbers are fixed by the weight. The large-$\beta$ Wilson comparison used in (23)–(24) supplies no mixed-weight enclosure at this point. The dispersion alone would give the same six-polarization term. [K7 test and status of its guide point](gap-purity-direction-fable2.md#32-test-k7-is-missing-from-ladder-su2-and-it-explains-the-pattern-of-rows-1779-1819)

## The two endpoints in bare units

**PROVED.** Fix the spatial pair $(s,2s)$ and $v=s/512$ before choosing $\beta$. Take $c=8$ for $s=1024$ and $c=12$ for $s=4096$. Set $\tau_8=30/2^{22}$, $\tau_{12}=0$. At either spatial side $n$ of that pair put
$$
 \begin{aligned}
 L(n,T)&=170+550n^4T/B,\\
 U(n,T)&=400+8n+\tau_c n^3T+
       [((270c+30)T+243)n^4+172032n^3]/B .
 \end{aligned}
$$
Equations (22)–(24) put each neutral log mass between $F_{n,T}-L(n,T)$ and $F_{n,T}+U(n,T)$ whenever $B\ge2^{23}(2s)$. In the upper bound use $\sqrt{1000/99}<16/5$, $24(1000/99)<243$, and $192\cdot8\cdot35\cdot16/5=172032$. For $w=n/512$ the **level** is enclosed by
$$
 -L(n,2w)-2U(n,w)<\log P(n)-H_n<U(n,2w)+2L(n,w).                 \tag{26}
$$
The extensive factors cancel exactly by (12). For the **change** $\Delta_s=\log P(2s)-\log P(s)$, subtract (26) on the two sides. In particular
$$
 \Delta_s>G_s-C_s-A_s/B,\qquad
 \begin{array}{c|c|c|c}
 s&G_s&C_s&A_s\\ \hline
 1024&94466093\cdot 2^{30}/5000000000&564910&372555\cdot2^{40}\\
 4096&1800000&165550&2025693\cdot2^{48}
 \end{array}                                                        \tag{27}
$$
Here $G_s$ is the lower bound on the six-polarization gain. The loss is $L(2s,4v)+2U(2s,2v)+U(s,2v)+2L(s,v)$. Its constant is $1710+40s+34v\tau_c s^3$. Its coefficient of $1/B$ is $[(36300+66(270c+30))v+8019]s^4+2924544s^3$. These identities also check which two masses enter with the larger multiplicity. The opposite error in (26) bounds $\Delta_s-6(S_{2s}-S_s)$ from above by $U(2s,4v)+2L(2s,2v)+L(s,2v)+2U(s,v)$.

The smallest bare $\beta$ for which the displayed lower bound in (27) is nonnegative is $\beta_s=[A_s/(G_s-C_s)]^2$. Both endpoints satisfy the hypothesis $B\ge2^{23}(2s)$. In full,
$$
 \boxed{\displaystyle
  \beta_{1024}=
  \left(\frac{39218420121600000000000}{1888167222043}\right)^2,
  \qquad
  \beta_{4096}=\left(\frac{2025693\,2^{48}}{1634450}\right)^2 .}    \tag{28}
$$
For instance the small-box numerator before division is $372555\cdot2^{40}$ and the divisor is $94466093\cdot2^{30}/5000000000-564910$. At equality in (28) the actual step is strictly positive. In (23) the fixed lower cost is at most $17+200\log2<157$. In $U$ the fixed cost $400$ covers less than $210+234\log2+2+1<377$ before the $8n$ and $\tau_c V$ terms. Each of the three lower and three upper mass costs in (27), counted with its multiplicity, thus saves more than $13$ and $23$, respectively. This proves $\Delta_s>100$ everywhere on the reported closed intervals.

In simpler units, $2^{68}<\beta_{1024}<2^{69}$ and $2^{96}<\beta_{4096}<2^{97}$. Substituting $B=2^{34}\sqrt2$ or $2^{48}\sqrt2$ into (27) and using $\sqrt2>7/5$ gives $\Delta_{1024}>2600000$ at $\beta=2^{69}$ and $\Delta_{4096}>180000$ at $\beta=2^{97}$. The original pair's bare threshold has fallen by a factor greater than $2^{31}$ from (16). The largest standard **bare** coupling squared in the new enclosures is $4/\beta_{1024}$. Optimality for the Wilson integral below these sufficient thresholds is open.

Both readouts are still far below the card's passing level. Indeed the common cube $|m_i|\le256$ has $w\omega_n(m)\le 2\pi |m|_1/512<|m|_1/80$ for nonzero $m$. Since $-F(x)>2e^{-x}$, $-6S_n>12(150^3-1)>40000000$. For the one-coordinate factor use $1+2\sum_{k=1}^{256}e^{-k/80}\ge1+160(e^{-1/80}-e^{-257/80})>150$, as $e^3>20$. The other terms in $H_n$ are negative. At the small endpoint $B>2^{34}$. The upper error in (26) is largest at $(n,w)=(2048,4)$ and is below $509000+22247\cdot2^{10}<24000000$. At the original endpoint $B>2^{48}$. The corresponding bound at $(8192,16)$ is below $67000+122504\cdot16<3000000$. Thus (26) also gives $\log P(n)<-16000000$ on both fixed pairs throughout their stated ranges.

## Ladder update

**PROVED by hand, author only.** Row 1841 has a finite-volume Wilson sign and two-sided level bounds down to (28), on the actual neutral tori with the same $\beta$ at both sizes. The U(1) sign is positive on these meshes by (25). The 5D winding power and number of lifts change. K7 at its guide point fails the numerical action hypothesis. All sides, thresholds and error formulas were fixed without choosing a cutoff subsequence. The proof uses elementary inequalities and finite-dimensional integration. No independent review or Lean check of this proof has been performed.

**CITED and ARGUED.** Row 1831's $11/(8\pi^2)$ is a coefficient in the ordered weak-coupling limit. The positive lower bounds here spend the mesh term shared with U(1). On the released subsequence $\beta_K/(K\log L)\to11/(3\pi^2)$, whereas $n=\ell L^K$. Thus $\sqrt{\beta_K}/n\to0$. Equation (24) needs this ratio to be at least $2^{23}$. Row 1839, §5.2, defines the ledger movement by a repeatable block step. The finite-box result supplies zero such steps. The ledger's cutoff-uniform weak floor $y_F>2^{2800}$ and the physical box-coupling endpoint remain open to improvement. **GUESSED** in the direction row is a positive step at order-one box coupling on that trajectory. [Joint coefficient check](gap-step1-check-opus.md) · [Band ledger](gap-band-ledger-opus.md) · [Direction](gap-purity-direction-fable2.md)

RESULT: $\beta_{\rm weak}=(39218420121600000000000/1888167222043)^2$ on the fixed $1024\to2048$ pair. The neutral log-purity gain exceeds 100 for every $\beta$ at or above this edge. On the original $4096\to8192$ pair the edge is $(2025693\,2^{48}/1634450)^2$. Equations (26)–(28) give the readouts and margins. The cutoff-uniform ledger edge has no proved shift.
