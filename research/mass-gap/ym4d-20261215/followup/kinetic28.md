# KT28. A quadratic energy bound on the actual stationary Wilson path

16 December 2026 UTC. R28 kinetic task, OpenAI GPT-6.3 Astra (persistent worker selection), same-lineage working argument. The model is supplied isotropic Wilson SU(2). No framework axiom, matched trajectory, heat trace bound, rarity cutoff, finite polynomial degree or band rank assumption enters. The aim is KB27's full-band coercivity. The result instead gives two **unconditional upper estimates** for the energy of the full band under local dynamics on the original spacetime law, and a conditional square-root conversion of lower edges. The spacetime test changes the domain from one auxiliary slice to a finite stationary time window.

## KT28.1. Exact time averaging and two-neighbor residual

Use probability Haar, the unit quaternion metric and the Perron normalization of CF22 and KB27. At each fixed finite n≥4, β>0 let X_j be the stationary temporal-gauge chain on spatial slices with law π and Markov operator R. Its segment law is
```
 ψ(x_b) ψ(x_c) r^(-(c-b)) ∏_{j=b}^{c-1} T(x_j,x_{j+1}) ∏_{j=b}^c dx_j.
```
Here b<c, T=M K M, r its simple top and ψ its positive Haar-unit vector. To restore temporal links on the open segment use independent Haar vertex transformations on the slices and transform identity temporal links along with the spatial links. Conditional on these transformations the spatial Haar Jacobian is one. The collection of temporal links is product Haar before weighting since the transformation variables equal the initial vertex frame and successive Haar increments. The transformed weight depends only on the restored links, by covariance of crossings and invariance of M and ψ. This gives the exact Wilson segment with the same end factors. In the interior every raw link conditional law is its normalized Wilson six-staple law, and any finite set separated by coface conflict factors conditionally. Use longer segments when needed, or the consistent stationary law on the whole time line. No period has been identified with a stationary segment. For gauge-invariant, optionally spatial-flat-neutral g, g_j=g(X_j) is unchanged by this construction. R acts as the projected physical transfer in this sector.

Write 0<λ<1 and let g be any centered unit vector of the entire invariant band [λ,1]. Define
```
 d=(1−λ²)/(1+λ²),       A_m g = (1/m) ∑_{j=1}^m g_j,
 q_m(λ) = [m+2∑_{k=1}^{m−1}(m−k)λ^k]/m².
```
Then
```
 1 ≥ ‖A_m g‖² ≥ q_m(λ) ≥ λ^(m−1),
 E Var(g_j | all except the spatial links of slice j) ≤ d.       (1)
```
Indeed spectral calculus applied to the exact correlations gives the first line. In the second line, predict g_j by a_{j−1}+a_{j+1}, with a=R(I+R²)^(-1)g, a gauge-invariant function. At each spectral value u the squared error is 1−4u²/(1+u²)+2u²/(1+u²)=(1−u²)/(1+u²). Conditional expectation minimizes mean-square error. This works equally on the restored law, as both trial neighbors are observed there. All bounds for unit g below are simultaneous quadratic form or operator bounds, hence also control arbitrary linear combinations, even inside degenerate bands.

## KT28.2. Actual smooth cylinders with aggregate gradient on all four link directions

Use a new common test map on triples. In temporal gauge, condition the entire central spatial slice x on its two neighbors z,y. Its density μ is proportional to
```
 exp[−β H_sp(x)+β∑_e x_e·(z_e+y_e)].
```
The true normalized conditional is used. Run S_t=exp(tL) in this x alone, L=Δ_x+∇_x log μ·∇_x. This is a test-function smoothing, with no substitution for the transfer R. At fixed exterior the generator is self-adjoint nonpositive on L²(μ), with energy ∫|∇_x f|² dμ, by integration by parts on the compact product of spheres. Let h=S_t g and V=Var_μ(g). By the spectral theorem,
```
 ∫ |h−g|² dμ ≤ V,
 ∫ |∇_x h|² dμ ≤ V/(2 exp(1) t),
 ∫_0^t ∫ |∇_x S_s g|² dμ ds ≤ V/2.                           (2)
```
Use the maximum of u exp(−2tu) over u≥0 in the middle estimate. Also ∫(h−g)dμ=0 for every exterior.

For the **full** endpoint gradient, in orthonormal fixed endpoint tangent frames at z,y, differentiation of the backward parabolic equation gives
```
 ∇_{z,y} h = ∫_0^t S_{t−s} [ B(x)^* ∇_x S_s g ] ds,
 B(x)(v,w)_e = β Proj_{x_e^⊥}(v_e+w_e).
```
The normalization term of log μ is independent of x and drops from L. The tensor B has operator norm at most √2 β, with no sum over raw coordinates in this norm. The componentwise semigroup on vectors is an L² contraction for this fixed μ, so time Cauchy–Schwarz and (2) give
```
 ∫ |∇_{z,y} h|² dμ ≤ β² t V.                                 (3)
```
In particular there is no derivative of a Perron-density exterior distribution in this computation. Smooth dependence and the displayed variation formula follow by differentiating the smooth elliptic evolution on a compact manifold, equivalently by subtracting two backward equations and integrating their difference before taking the derivative. For fixed cutoff the positive band consists of smooth functions by compactness and the smooth transfer kernel. One can also obtain the bounds by smooth approximation.

Restore the actual temporal links. Keep the central slice in its own frame and transport each neighbor by the adjoining temporal links into that frame. Explicitly a transported neighbor link is H_i U_e H_j^(-1) with endpoints i,j and consistent time orientation (H can be the inverse temporal link). The map is isometric in the neighbor spatial link. With this link fixed, the sum of squared output speeds of transported links is bounded by ∑_{e=ij}2(|v_i|²+|v_j|²)=12∑_i |v_i|² for vertex frame speeds v. Thus the squared pullback gradient on the two neighboring slices **and both temporal layers** is at most 13 times the endpoint gradient in (3). Central gradient is unchanged. The construction commutes with local gauge action by the covariance of μ, its round generator and the input. Spatial flat signs applied simultaneously to each slice commute as well.

Let h_j denote this restored three-slice cylinder, using t=1/[β√(26 exp(1))]. Equations (1)–(3) give
```
 E ∑_{all links e}|∇_e h_j|² ≤ [1/(2 exp(1)t)+13β²t] d
                             = √(26/exp(1)) β d.
```
Set B_m g=m^(-1)∑_{j=1}^m h_j. Each spatial link occurs in at most three cylinders and each temporal link in at most two. Also h_j−g_j is conditionally centered given all but slice j's spatial links. It is orthogonal to h_i−g_i for |i−j|≥2, by measurability of the latter. Splitting into odd and even translates bounds the squared error. Consequently
```
 E B_m g = 0,      ‖B_m g−A_m g‖² ≤ 2d/m,
 ‖B_m g‖ ≥ √q_m(λ)−√(2d/m),
 D_grad(B_m g) := E ∑_e |∇_e B_m g|² ≤ 3√(26/exp(1)) β d/m.    (4)
```
The test depends on slices 0,…,m+1 and their intervening links. For m=1 use the sharper error d. This removes the clock cutoff and auxiliary weight of KB27 at the price of two real neighboring slices. Neither an estimate for the raw single-slice gradient of g nor a coercivity result on KB27's ν_t is being inferred.

## KT28.3. A volume-free sum of actual single-link heat-bath defects

Let P_e be conditional expectation given every link except e on the stationary spacetime law. Set
```
 D_hb(F) = ∑_e ‖(I−P_e)F‖².
```
The clock convention is one rate per link, with no division by the box size. For a cylinder only finitely many terms can contribute. Two projections commute if the links share no plaquette because the pair conditional law is product. Each link has at most 18 coface neighbors.

Color **spatial** links in times 1,…,m in at most nine classes. Use their orientation and, modulo 3, the sum of time and the two transverse coordinate colors. Each transverse coordinate uses any proper three-coloring of the n-cycle, for instance alternating 0,1 and a last 2 if needed. Equal-orientation coface pairs are separated by one transverse or temporal edge. Thus each class C is independent. Write P_C=∏_{e∈C}P_e, the joint conditional projection. For F=A_m g, conditioning on the complement of C makes the residuals of g_j from distinct times orthogonal by product disintegration, since they use disjoint active coordinates. For each j its mean conditional variance is at most d by (1), since conditioning only on the fixed complement within that slice and the exterior of the slice would give the same variance for its active subset. More explicitly, the law of the active j-links given the class complement stays unchanged when the other active times are revealed. All other variables used by g_j are fixed. Then reveal those other active times and apply total variance compared with hiding the entire slice. Hence
```
 W := ∑_C ‖(I−P_C)F‖² ≤ 9 d/m.
```
Apply the class projections in any fixed order to F, obtaining G_m g. If Δ_i is the vector just before a class projection minus that just after, the loss l=‖F‖²−‖G_m g‖²=∑_i ‖Δ_i‖². By orthogonality to the class range,
```
 ‖F−G_m g‖² + l = 2 Re∑_i ⟨(I−P_{C_i})F, Δ_i⟩ ≤ 2√(W l).
```
It follows that l≤4W and ‖F−G_m g‖²≤W.

For the passage from the sweep to all individual defects, use the detectability lemma of Anurag Anshu, Itai Arad and Thomas Vidick, [Lemma 2 and proof, pp. 3–4](https://arxiv.org/pdf/1602.01210#page=3), with the following direct boundary argument. Expand the sweep into individual projections, writing δ_e for the before-minus-after vector of each. Again ∑‖δ_e‖²=l. For any link i, immediately after its own update the i-defect vanishes. If i was never updated (including temporal links), start instead with its zero defect on F. Each subsequent commuting projection can only decrease the defect norm. Each other projection increases it by at most ‖δ_e‖ by the triangle inequality. Squaring and summing costs at most 18², since a given e can contribute only for ≤18 neighbors and each i sees ≤18 terms. This proves
```
 E G_m g = 0,        ‖G_m g‖² ≥ q_m(λ)−36 d/m,
 D_hb(G_m g) ≤ 11664 d/m,      ‖G_m g−A_m g‖² ≤ 9 d/m.        (5)
```
Gauge and flat invariance survive each projection, by covariance of its actual single-link conditional. The spatial kernels in this sweep can introduce temporal-link dependence and spatial boundary slices 0,m+1. They use no other times, since only spatial links at times 1,…,m are updated. All induced temporal and boundary defects count in (5). No raw-link independence is assumed outside the specified conditional family.

The conversion from joint to individual defects really needs smoothing. For a product of N independent fair signs, the parity f of all signs has one full-block projection defect 1 but sum of individual defects N. Mixing f into an independent unresampled unit vector with weight √ε makes these costs ε and Nε respectively. This rules out replacing (5) by an argument summing single-link costs directly from the whole-block loss.

## KT28.4. Energy, angle and the remaining scale

For λ=exp(−aH), d=tanh(aH)≤aH. Set m=ceil(T/a) at one fixed physical duration T>0. Then q_m≥exp(−TH). For any fixed H the maps in (4),(5) are injective on the entire centered band for small a and their Rayleigh quotients are at most
```
 [3√(26/exp(1)) β d/m] / [√q_m−√(2d/m)]²,
 [11664 d/m] / [q_m−36d/m],
```
respectively, when the indicated norm lower bounds are positive. In particular **a lower bound c β a² for the gradient form, or c a² for the link heat-bath form, on one such stationary window** in the indicated invariant sector excludes centered transfer spectrum above exp(−aH) for a sufficiently small fixed H>0. Indeed after dividing by βa² or a² the limsup is bounded by the respective numerator constant times H exp(TH)/T, arbitrarily small. This applies along any supplied trajectory a→0 with the required uniform lower bound. The test energy uses every link in the window, including endpoints, evaluated in the true stationary law. A Poincaré bound conditional on frozen outside endpoints and only interior variations cannot replace this statement. At fixed cutoff the forms have positive window gaps by compact positive density comparison, but that argument can lose exponentially in the whole volume.

Equivalently, for a putative lower edge on all finite supported cylinders at fixed n,β, multiply both sides of the norm and form estimates by m in squared units and send m→∞. Then mq_m→s=(1+λ)/(1−λ). Thus a centered band forces the corresponding cylinder infima to be at most
```
 3√(26/exp(1)) β d/(√s−√(2d))²,       11664 d/(s−36d)
```
when the lower bounds are positive. These scale as β(1−λ)² and (1−λ)² near one. This yields the square-root conversion from stochastic to transfer lower edges. The fixed-window version avoids demanding an infinite-time stochastic gap.

A sharp obstruction to assuming a uniform projection angle can also be seen before smoothing. For a real unit centered eigenvector of eigenvalue u∈(0,1), take the sums over even and odd slots among 1,…,2m. Each squared norm divided by m tends to (1+u²)/(1−u²). Their inner product divided by m tends to 2u/(1−u²), by summing the stationary correlations. Thus the norm of conditional projection between the two centered spatial parity records is at least 2u/(1+u²) in the long-window limit, with deficit (1−u)²/(1+u²). This is a lower bound on correlation, not on mixing. A bounded lattice-unit angle premise would already preclude even massive states with finite physical energy and u→1.

## KT28.5. Finite-angle obstruction with many Wilson modes

Here is a finite-window and multiple-vector version. Define E_m g and O_m g by summing g_j over even and odd positions in 1,…,2m. Their norms are equal, at least m λ^(m−1) for unit band vectors. At each eigenvalue u≥λ, with N=2m, the squared norm of their difference per unit input is
```
 N + 2∑_{k=1}^{N−1}(N−k)(−u)^k
     = N(1−u)/(1+u)+2u(1−u^N)/(1+u)² ≤ 2N(1−λ).
```
The equality follows by summing the finite geometric series and its derivative, and 1−u^N≤N(1−u). Thus the orthogonal projection of E_m g onto the centered odd-slice record has relative norm at least
```
 1−2(1−λ)/(m λ^(2m−2)),                                     (6)
```
by testing against O_m g and using the squared difference, for every nonzero band vector. Both records consist solely of spatial links in disjoint slots. No shared temporal links are used. In particular (6) holds on a subspace of dimension the entire centered band rank, and cannot be evaded by deleting fewer directions from the input. For any fixed m and cutoff this is a lower bound on correlation of two actual normalized records.

For a concrete Wilson application **conditional on [IP21.1](ward21-products.md) and all its W20, MB21, moment, Ward and geometric premises**, set n=L, dyadic m→∞, m≤(√β)^α with fixed 0<α<1/3, fixed 0<b≤1, differentiation order J≥3 with bJ>2, and the stated W20 even-side margin n>C max(R,β^(1/4),log(2β)) with R the first dyadic radius ≥m^(1+b). The infinite-time Perron limit precedes all joint growth. For every fixed integer h≥1, taking λ=exp(−C_h/m) gives at least c_h(n/m)^(3h) centered neutral directions. By (4)–(6) there are subspaces of at least this dimension on which, respectively,
```
 D_grad/‖·‖² ≤ C'_h β/m²,       D_hb/‖·‖² ≤ C''_h/m²,
 relative odd projection norm on even inputs ≥ 1−C'''_h/m².
```
The first two use m+2 consecutive spatial slices and the last uses 2m. The subspaces need not coincide. This obstructs a uniform lower bound in lattice units for D_hb or D_grad/β, or a fixed angle away from one for this pair of records, even after deleting a fixed polynomial number of directions in n/m (choose h larger). It is an ultraviolet polynomial-scale result, compatible with a positive physical transfer edge. It makes no statement that HJ27's distinct orientation projections have precisely this angle.

## KT28.6. Sharpness controls and scope

Take a scalar stationary Gaussian autoregression of correlation u in (0,1) with crossing exp[−β(x−y)²/2] and symmetric spatial mass halves for stiffness βμ², μ²=(1−u)²/u. This is the zero mode of a nearest-neighbor Gaussian lattice. The stationary variance is σ²=u/[β(1−u²)], verified by expanding the joint Gaussian with conditional mean ux and conditional variance u/β. The one-site conditional variance given its two neighbors is 1/[β(2+μ²)], so for g=x/σ the residual (1) is exactly d=(1−u²)/(1+u²). For A_m g the sum of conditional variances is d/m and the gradient energy is 1/(mσ²). As m→∞ their Rayleigh quotients converge to (1−u)²/(1+u²) and β(1−u)²/u. These equal the infima on all finite Gaussian cylinders: for the gradient this follows by the Gaussian Poincaré inequality and row-sum bound σ²(1+u)/(1−u) for covariance. For the heat bath an elementary argument is given below. The time-parity deficit has this same first limit. Thus the quadratic scale is necessary, and choosing u=exp(−a²) gives physical energy a→0 despite all the upper comparisons.

For the heat-bath lower bound let H be the Gaussian linear span of the standardized coordinates and Q_i the orthogonal projection there onto all but coordinate i. For finite linear sums with coefficients c, ∑‖(I−Q_i)c·g‖²=d∑|c_i|², while ‖c·g‖²≤s∑|c_i|² with s=(1+u)/(1−u). The inequality with lower ratio d/s extends to H since this covariance also has positive lower bound 1/s by its Fourier symbol (1−u²)/|1−u exp(iθ)|². On the k-th centered Gaussian chaos conditional projection is Q_i to the k-fold tensor power: take the generating function exp(tX−t²‖X‖²/2) for X∈H, condition using its orthogonal independent residual, then compare coefficients and polarize. Hermite polynomials span by the ordinary Gaussian polynomial density on each finite set. On the full k-fold tensor, I−Q_i^{⊗k} dominates (I−Q_i)⊗I^{⊗(k−1)} for k≥1 by commuting projection order. Sum, compress to the symmetric subspace, and use orthogonality of chaoses to obtain d/s. This control does not transfer a Gaussian ontology to Wilson.

The hard remaining input is a lower bound on either actual window form at its diffusive scale, or a direct estimate on the true smoothed-slice images of KB27. The Wilson angle obstruction warns against a stronger constant-angle premise. A compact-kernel Haar comparison on a whole growing window loses extensive weight. A naive raw-gradient upgrade via ∇Rg=Cov(g(Y),∇_x log k(x,Y)|x) would require controlling score covariance in the state-dependent gradient direction. CF22.2 controls deterministic directions averaged over active coordinates, not this choice. The conditional evolution avoids that covariance by paying endpoint derivatives exactly. No matched construction, vacuum uniqueness, or positive continuum edge is established.

Prior search and credit. Target followup consulted KB27, HJ27, B24, R3–5 of response, CF22, BC23, W19, W20 and IP21. Searches for stochastic quantization, Langevin, single-link heat bath, detectability and projection angles located the earlier projection and conditional Fisher bounds, without locating this window comparison. Scoped open-PR search “Wilson transfer gradient” returned the October recovery map #10172. Targeted literature search covered Wilson transfer/Poincaré, Schrödinger interpolation and the detectability lemma. The projection argument uses the cited Anshu–Arad–Vidick proof with a cylinder boundary treatment, reproduced here. No published weak-coupling gap claim is used. The shared label here is an entire stationary path with one conditional operation per color, and its normalization is paid once. No arithmetic inequality or independent replicas are assumed. No novelty or independent review claimed. See [finite checks](kinetic28.py).
