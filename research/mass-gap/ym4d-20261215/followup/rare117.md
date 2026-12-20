# RG117. Rare light shells with all spatial reflection tests on the local readings

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, rare117. Working adverse control for [MR116](masks116.md), [CR116](critic116.md) and [CV116](convolve116.md). Same family, no independent or formal verification. Outside Wilson theory.

The local fields below have signed coordinate symmetry, axial and diagonal reflection positivity, a simple time vacuum on the full buffered completion, and relative matching on every fixed physical window. The bounded subsystem moves and has a positive edge. Every fixed polynomial amplitude sees the same edge. Arbitrary raw second norms see a tower of light shells. The two scalar costs vanish even on the complete **latent** Markov rows of a positive transfer giving these fields. The essential missing Wilson condition is that the local readings themselves contain the separating records. Treating the latent rows as local readings would lose spatial symmetry.

## 1. The Poisson field

Keep $m,s,S,d,T,C$ of MR116. Use independent species with physical masses
$$
 g>\max(1,20/C),\qquad h_j=2^{-j},\quad 1\le j\le J=\lfloor(\log_2 m)/4\rfloor .
$$
Write $h$ for the mass of a species, $\epsilon=1$ for $g$ and $\epsilon=e^{-m^{1/8}}$ for each light species. Set $\vartheta=\epsilon m^{-4}$, $a=h/m$, $q=e^{-a}$, $\mu^2=2(\cosh a-1)$. The nonnegative nearest-neighbor lattice Laplacian is denoted by $\Delta$. On the infinite lattice of four-cell centers or a periodic quotient put
$$
                 K=\mu^2(\mu^2+\Delta_4)^{-1}.                      \tag{1}
$$
Its kernel is positive, symmetric and has row sum one, by geometric expansion in the simple random walk. Put independent Poisson monomers of mean $\vartheta$ at every center, and independent Poisson pairs of mean $\vartheta K(x,y)/2$ at each **ordered** pair of centers, including coincidences. Only the bit indicating any endpoint or monomer in a cell is observed, separately by species. Its support is the closed unit four-cell. A field in a reflection half-space uses cells contained there. Even a cell touching the seam has center strictly inside. No pairing or latent path is given to a local observer.

Signed coordinate invariance follows from (1). The infinite field is mixing at each fixed cutoff. Shared Poisson objects for two distant finite windows have total intensity tending to zero, so deleting them gives independent fields with vanishing variation error. Cylinder approximation extends this to ergodicity.

For a reflection $J_0$ and cells on one side, $K(J_0 x,y)$ is positive semidefinite. For a diagonal exchange with integral offset the fixed center layers separate the two sides. The Green matrix between opposite sides factors as $K_{-B}K_{BB}^{-1}K_{B+}$ through the fixed layers $B$ by block inversion of the nearest-neighbor precision. This also works on the appropriate tilted torus with its two fixed seams, and for a site reflection. Reflection identifies the two outer matrices as adjoints. For an axial bond reflection Fourier transform the other three axes. At integer time difference $k$ the multiplier is
$$
 \widehat K_k(p)=\frac{\mu^2 e^{-|k|E(p)}}{2\sinh E(p)},\qquad
 \cosh E(p)=\cosh a+\tfrac12\widehat\Delta_3(p).                     \tag{2}
$$
Substitution in the one-dimensional difference equation verifies it. Across a seam the exponential splits into two factors, and on a circle summing the images gives two positive rank-one terms per momentum. A signed exchange follows by conjugation. All inversions at infinite volume are bounded at fixed $a>0$.

For any finite set $A$ on one side write $v_A$ for the probability of all its bits being zero. The Gram of these vacancy indicators is exactly
$$
      v_Av_B\exp\!\left(\vartheta\sum_{x\in A,y\in B} K(J_0x,y)\right).
                                                                         \tag{3}
$$
Indeed the only objects counted twice by the two vacancy conditions are pairs crossing between these sets. The matrix in the exponent is positive semidefinite, so its entrywise exponential is positive by tensor powers. Vacancy indicators span all finite binary readings by inclusion-exclusion. Take tensor products across species. This proves the reflection tests for arbitrary local words, with the support convention above, including the offset axial test for the positive step. No claim of conditional independence at the seam is used. The cone argument [MA53 §1](match53.md) and the Fourier proof [MA63 §§1–4](match63.md) use just these symmetries, translations, positivity, raw norm contraction and ergodicity. Thus their bounds and simple vacuum apply on the whole buffered second-norm completion. In particular no concentrating choice $j=j(m)$ introduces a second zero vector. The smoothed tests in [MS116 §2](matched116.md) are also present.

## 2. A true transfer and both costs

Here are details ensuring that a periodic trace and the local field law belong to the same construction. Use a spatial torus of $V=s^3$ sites. Let $P$ have multiplier $e^{-E(p)}$. This is a nonnegative matrix of row sum $q$. It gives the hitting distribution of the next time level of the walk with killing in (1), by the homogeneous recurrence in (2) with value one at the target level. Put
$$
 \kappa=\frac{1-q}{1+q},\qquad
 \lambda=\frac{\vartheta q}{1-q^2},\qquad
 \widehat D(p)=\sqrt{e^{a-E(p)}\frac{\sinh a}{\sinh E(p)}} .
$$
$D$ is a probability displacement kernel. Indeed it equals $\sqrt{1-q^2}\,P(I-P^2)^{-1/2}/q$ with nonnegative series coefficients and row sum one.

On each step an incoming particle at $x$ moves to $y$ with probability $P_{xy}$ or dies with probability $1-q$. Independently add Poisson births of mean $\lambda(1-q)$ at each site. The row of counts has stationary product law $\pi$ of Poisson means $\lambda$ by thinning. Each birth and death produces an observed endpoint at the step center with an independent displacement $D$ from its site. A birth followed by death $k\ge1$ steps later gives the pair intensity matrix
$$
   \lambda(1-q)^2 D P^{k-1}D
       =\vartheta\kappa q D P^{k-1}D=\vartheta K_k .                 \tag{4}
$$
Add the $k=0$ ordered pairs from (1) with the half factor and the independent monomers at each step. Poisson splitting by the whole path gives exactly §1 in stationary time. The latent row at each cut is a Markov separator.

The transition $R$ on $L^2(\pi)$ has strictly positive entries by the option of all deaths and prescribed births. For $f_z(n)=\exp(-\lambda\sum z_i)\prod_i(1+z_i)^{n_i}$, direct conditioning gives $Rf_z=f_{Pz}$ and $\langle f_z,f_w\rangle=\exp(\lambda\bar z\cdot w)$. Their Taylor coefficients span by uniqueness of power series, since an orthogonal function times $\pi$ has all exponential moments by Cauchy. Expanding in an orthonormal eigenbasis of $P$ consequently gives one orthogonal basis vector per multi-index of occupation numbers, with eigenvalue the corresponding product of eigenvalues of $P$. The transfer is positive semidefinite with true top one. Over all species
$$
 Z_L=\operatorname{Tr}R^L=\prod_{h,p}(1-e^{-LE_h(p)})^{-1}.
$$
In particular $\log Z_T\le 2V(J+1)e^{-c m^{1/4}}$ eventually.

For clarity, the trace law gives **periodized** (1). In the transition from counts $n$ let $r_x,b_y,l_{xy}$ count deaths, births and surviving moves. Its summand is
$$
 e^{-V\lambda(1-q)}\prod_x n_x!
 \prod_x\frac{(1-q)^{r_x}}{r_x!}
 \prod_y\frac{[\lambda(1-q)]^{b_y}}{b_y!}
 \prod_{xy}\frac{P_{xy}^{l_{xy}}}{l_{xy}!},
$$
with $r_x+\sum_y l_{xy}=n_x$ and $b_y+\sum_x l_{xy}=n'_y$. Multiply around the circle. Each factorial $n_x!$ counts bijections from the incoming ends to outgoing starts at that cut and site. Label the identical moves, births and deaths first. After joining, removal of these labels divides by exactly the displayed denominators. Thus the resulting paths and cycles have product weights divided by factorials of identical components and by rotational symmetries of each cycle. Indeed a path is rooted by its birth, and the only further automorphisms of a directed cycle are its label-preserving rotations. Summation gives independent Poisson components after normalization. Equivalently cycles with $l$ circuits have total intensity $\operatorname{Tr}P^{lL}/l$ by rooting at a specified cut and counting the $l$ visits with multiplicity. Open paths have the weights (4) for all positive lengths, reduced modulo $L$. Summing both orientations, including winding to the same time, and adding the instantaneous pairs is precisely the image sum for (1). For coincident endpoints this counts a positive winding once, equal to half the two opposite images. The nonnegative sums converge since $q<1$. The path exponential cancels the displayed immigration normalizers by summing over all lifetimes, leaving the cycle exponential $Z_L$.

For the two latent cuts at distance $u=d$ or $T/2$, retain only components visiting both and record their two vectors of counts as $Z$. The other components are independent across the cuts, so their pair information including all counts is bounded by $H(Z)$. Per species and site the expected shared count on either cut is at most
$$
         \lambda(q^u+q^{T-u})+\frac{q^T}{1-q^T}.                     \tag{5}
$$
Indeed a visit on an open path has to extend to the other cut in at least one direction. Summing weights of all ages and residual lifetimes gives $\lambda$ visits per site and the two geometric tails stated, also with repeated visits. Cycles contribute $\sum_{l\ge1}(P^{lT})_{xx}$ by rooting at a visit. For a nonnegative integer with mean $z$, entropy is at most $(1+z)\log(1+z)-z\log z$ by comparison with a geometric variable. For the visible species $q^d=S^{-Cg/2+o(1)}$, and all rare means in (5) are at most a polynomial times $e^{-m^{1/8}}$. Summing over $2V(J+1)$ coordinates gives $o(1)$. Both capped deficits therefore vanish by $n(1-e^{-x/n})\le x$ integrated against the joint law. The same costs vanish for two separate observed cell layers. Shared pairs are Poisson with cross intensity per site at most $\vartheta\kappa(q^u+q^{T-u})/(1-q^T)$ by (2), and the same entropy estimate applies. A separate code can only decrease information.

## 3. Matching and the gaps

For a fixed physical window of $N=O(m^4)$ cells, restricting Poisson components gives single-site and two-site intensities. Compare (1) on the infinite lattice, the spatial cylinder, the ordinary $s^4$ cube, the short circle and the tilted tori of CR116. The sum of absolute intensity changes for one species is at most $C N\vartheta e^{-c m^{1/4}}$. Indeed periodization adds only images separated by at least $cT$ in some coordinate. The sum of the corresponding infinite kernel tail is at most $8q^{\lfloor cT\rfloor}/(1+q)$ by the coordinate marginal $\kappa q^{|k|}$ from (2), up to enlarging the fixed constant. Missing external partners become singletons since the row sum is fixed. This proves the estimate also for coincident-site pairs.

The comparison is relative uniformly over **all** binary patterns. Interpolate the intensities linearly, keeping the independent monomers. Differentiating a pattern probability in one Poisson intensity gives its probability after forcing the associated sites occupied minus the original probability. The forced probability is at most $(1-e^{-\vartheta})^{-2}$ times the original. Indeed the monomers at those at most two sites force the same bits independently of every other bit. Thus the log likelihood error, summed over species, is at most
$$
       C N e^{-c m^{1/4}}\sum_h\vartheta_h^{-1}=o(1).
$$
This covers arbitrary unbounded normalized readings of the local bits. It does not assert uniform likelihood bounds for unbounded latent counts.

A compact window sees any rare bit with probability at most $2NJ e^{-m^{1/8}}m^{-4}$. Replacing them by zeros loses $o(1)$ in raw second norm even at any fixed polynomial amplitude. All centered visible readings have reflected energy at least $g$ in the limit by the transfer in §2, conditioning on a cut in their buffer. Reversal interchanges births and deaths with the same displacements by the symmetric stationary transition weights. Thus reflected pairings factor through that cut and the time evolution is $R$ there. This proves the lower edge on the polynomial subsystem.

To see the exact edges, take a fixed positive-volume rectangular box $B$ strictly in the future. Put $F=(1_{\{B\ {\rm occupied}\}}-P(B\ {\rm occupied}))/\sqrt\epsilon$ in one species, with centers selected in physical units. Its raw second norm is bounded by the union estimate. For disjoint boxes $A,B$ the centered cross Gram is exactly
$$
          v_Av_B\frac{\exp(\vartheta\sum_{x\in A,y\in B}K(x,y))-1}
                           {\epsilon}.                            \tag{6}
$$
The displacement law (1) in physical units converges at each fixed $h$ to the probability kernel with Fourier transform $h^2/(h^2+|\xi|^2)$ by evaluating the lattice multiplier at $\xi/m$. Box overlap volumes are continuous, approximated uniformly by the corresponding lattice counts divided by $m^4$ by the boundary strip estimate. Thus $m^{-4}\sum_{A,B}K\to L_h(A,B)$, the corresponding double integral. Also $v_B=\exp[-2\vartheta |B_m|+\vartheta\sum_{B,B}K/2]$ with $|B_m|$ the number of cells. Its limit is positive, equal to one for a fixed light species.

For $A$ the reflected box and $B$ shifted by delay $t$ and spatial vector $z$, time Fourier inversion gives
$$
 L_h(A,B)=h^2\int \frac{e^{-t\omega+ip\cdot z}}{2\omega}
   \left|\int_{B_{\rm original}}e^{-\omega u+ip\cdot y}\,du\,d^3y\right|^2
     \frac{d^3p}{(2\pi)^3},\qquad \omega=\sqrt{h^2+|p|^2}.
$$
The smearing is nonzero at $p=0$. For every fixed $j$ the limit of (6) is this exact light shell. All occur in the same completion, so its edge is zero. For the visible species the exponential series in (6) contains its first shell with strictly positive coefficient and positive convolution powers thereafter. Its edge is exactly $g$, and the bounded reading has a strictly positive return difference at delays 4 and 8. With the light species deleted the full raw space also has edge exactly $g$. With them included every positive timelike window of CV116 detects some fixed $j$ by its two-copy formula. This checks a genuine gap and its failure under the same spatial tests.

## 4. Where Wilson enters

On the bits no finite separating shell suffices. Condition every bit of a finite shell in one species to be zero. The independent Poisson components avoiding that shell are unchanged, so two cells on opposite sides still have positive conditional covariance by (3). The latent rows do separate, but at equal time their distinct counts are independent whereas at different times counts at the same site have covariance $\lambda(P^k)_{xx}>0$. Declaring those counts local scalar fields would violate the axis exchange. This is why the example does not give a Wilson counterexample. For a physical box in a light species, joint occupancy of three disjoint fixed boxes costs $O(\epsilon^2)$ since at least two objects are needed, while two boxes cost order $\epsilon$. Repeated reflection alone cannot propagate the latter lower to three disjoint copies. For Wilson, test the additional common rare events on **observable** separating shells in the near-optimizer setting of [MA60 (10)](match60.md), with physical delay tending to infinity only after refinement. Neither that exclusion nor either Wilson scalar bound is established here.

Search of indexed main for rare reflection positive vacuum and open mass-gap PRs returned no matching construction in the inspected hits. For the Poisson cluster idea see Martin Kerscher, [§III B, (18)–(20)](https://arxiv.org/pdf/astro-ph/0102153#page=5). A parent has one point or an additional partner with normalized displacement density, and the log generating functional is quadratic in the shift of the test from one. Here the corresponding parent intensity is $3\vartheta/2$ with partner probability $1/3$. The reflection argument, binary projection, transfer, circle and matching comparisons were derived above. No external spectrum or Wilson estimate is assumed. The analytic arguments have only same-family review.

[Exact controls](rare117.py) substitute rational multipliers into (2), (4) and the periodized recurrence, drop the displacement factors for an adverse comparison and check two-point reflection minors. Python 3 output was “RG117 displacements, missing factors, winding and reflection minors pass”. These finite checks do not verify reconstruction or the limits.
