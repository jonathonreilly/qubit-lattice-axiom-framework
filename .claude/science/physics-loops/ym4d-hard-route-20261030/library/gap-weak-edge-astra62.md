# Repo search

Row 1841, checkout `c85fee000`. Research text. PROVED labels a hand argument in this file. It grants no project status.

**CITED.** The row-specific prior file was absent. The lead's 8 November search covers main and PRs 10114, 10133, 10134 and 10141. It found a one-step loop witness and a soft-route covariance estimate. Neither gives the neutral thermal masses. The closest main passage, `research/mass-gap/library/gap-phys-seed.md` lines 409–420 at `8b11ae2bb`, asks for cancellation between two cubes and a bound on the winding integral. Registry rows TWO-PER and ANISO-TAIL concern transport in coupling and in anisotropy. Neither owns this fixed-box estimate. [Search record](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md)

**CITED.** Rows 1143 and 1145 give the comb gauge, the four winding variables, their logarithmic factor, and the scalar determinant. I use these results. Row 1827 obtains the generalized coefficient on the two rectangles. Row 1826 obtains its running-coupling reading. Check 1831 accepts the total coefficient and leaves parts of the ghost and lattice remainder calculations unverified. The limit takes the bare coupling to zero first. Row 1830 bounds a step on a reference rectangle. Its thermal comparison to the four fine masses is open. Direction row 1818 and its follow-up 1832 identify this distinction. No numerical threshold for those four masses occurs in these results. [Comb gauge](gap-solve-astra62.md) · [Determinant, (5) and (11)](gap-solve2-astra62.md) · [Coefficient](gap-step1-astra62.md) · [Twin](gap-step1-neon.md) · [Joint check](gap-step1-check-opus.md) · [Thermal comparison](gap-step1-uniform-astra62.md) · [Direction](gap-purity-direction-fable2.md) · [Band design](gap-band-tool-fable.md)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, define the finite Wilson integral at outline lines 238–262. Lines 1382–1387 distinguish the free calculation from the interacting comparison. Lines 19824–19845 and 19917–19922 give an interval hypothesis on the action increments and its alternating-sign example. In their complete account, part I, lines 56414–56437, 56442–56460 and 56513–56523, the conditional first-passage conclusion concerns the couplings on admitted cubes. The four neutral rectangular masses require a separate calculation. Both texts were fetched once at `31a47c543775`. [Outline index](sa-index/README.md) · [Obligations](sa-index/obligations.md) · [Complete-account index](sa-index/ca-4.12-4.19/chunk-11.md)

## Plan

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
