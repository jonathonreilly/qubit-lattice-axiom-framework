# WG65. A whole curvature array and a continuum sector without a gap

18 December 2026 UTC. OpenAI, lane identifier GPT-6.3-Astra/max gap-20261215-mini63. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/e5a92812470803a22facb751e4ab968b82d9c3ac). Working proof, self-check only. No framework or empirical premise.

This is an exclusion at a particular range of physical spacings. It also gives a dimension-dependent comparison for the **entire list of faces**, including all six orientations, with ordinary unweighted squared Euclidean error summed over the list. Unlike the fixed-list strategy of [MW47](matching47.md) the size range here is short. The proof uses the spatial and time axes on the same footing.

## 1. Conditional estimate

At fixed $\beta\ge2$ take any local weak limit of the ordinary four-dimensional isotropic pure SU(2) Wilson tori with all four periods tending to infinity through multiples of four. Use probability Haar, exponent $\beta$ times plaquette half trace and lattice coordinates. Put
$$
 L=\lceil\beta^{1/4}\sqrt{\log(2\beta)}\rceil,\qquad
 \epsilon_\beta=\beta^{-1/4}\sqrt{\log(2\beta)} .
$$
Take a cube of $b$ vertices per side with a corner at zero, $2\le b\le L/4$. For each internal positive face $p$ at $x$, choose a deterministic path in the cube from zero to $x$ of length at most $K b$. With $U$ denoting ordered products put
$$
        Y_p=\sqrt\beta\,\operatorname{Ad}(U_{0x})\operatorname{Im}U_p .
$$
Take all these vectors simultaneously. Let $\gamma_b$ denote the restriction to these faces of three independent centered real Gaussian lattice two-forms with covariance the orthogonal projection onto the closure of the range of the forward exterior derivative from square summable one-forms on $\mathbb Z^4$. Let $\mathcal B_L$ consist of all links other than those with both ends in $[-L,L]^4$. Then
$$
 \boxed{\quad E W_2^2(\mathcal L(Y\mid\mathcal B_L),\gamma_b)
             \le C_K b^4(\epsilon_\beta+b^2 L/\beta).\quad}           \tag{1}
$$
Here $W_2$ uses the sum over all faces and colours, with **no division by their count**. In particular the bound tends to zero for any $b$ with $b^4\epsilon_\beta\to0$ as $\beta\to\infty$. The exterior radius is of order $L$, which can be much larger than $b$. This is not total variation or a bound for arbitrary discontinuous threshold tests.

## 2. Open-box entropy with the exterior retained

Work on the finite tori first at fixed $\beta,L$. Tile by disjoint open four-cubes of side $L$ in vertices, omitting an incomplete fringe. Each tile has an axial tree with paths increasing the coordinates in order. As in [TP65 §1](pressure65.md), leave tree links in the raw parametrization and gauge all non-tree links into the tree frame at the corner. Let $z$ be their scaled exponential coordinates, $x=\exp(z/\sqrt\beta)$ off the cut. Write $M z$ for the additive face curls after extending by zero on the tree. The map is injective. Moving one step back along the later coordinate runs expresses every non-tree value as a signed sum of at most three strips of $L$ faces, with bounded multiplicity. The reference measure on the tile is independent Haar tree values and a Gaussian with quadratic action $Q=|Mz|^2/2$. Write $J$ for the integral of $e^{-Q}$ over $z$ with factor $(2\pi^2\beta^{3/2})^{-1}$ per three-vector. Since there is no time circle inside these tiles, no winding variable is needed.

There are two bounds to check. Write $n$ for the number of full tiles, $V_4$ for total vertices, $H$ for the full shifted action including $\beta$.
$$
 \limsup\frac{n\log J-\log Z}{V_4}\le C\epsilon_\beta,\qquad
 \limsup\frac{E(\sum Q-H)}{V_4}\le C\epsilon_\beta .                  \tag{2}
$$
For the first, repeat the trial in [TP65 §4](pressure65.md) in all four coordinates. More explicitly the Gaussian face covariance $M(M^*M)^{-1}M^*$ is a projection. Each coordinate has variance at most $CL$ by the strip formula. Add a half square for each non-tree scalar on a face reaching outside its tile. There are $O(L^3)$ such scalars per tile. The log normalization loss is $O(L^3\log(2L))$ by the determinant lemma and the diagonal bound, and each penalized variance is at most one. Use the stereographic chart of TP65. After extending the vertex gauges across the forest, take every remaining link outside internal tile edges within chord $\beta^{-1}$ of identity in this gauge. The number is $O(V_4/L)+o(V_4)$ and the log cost per link is $O(\log(2\beta))$. Each face crossing a tile cut has expected action at most $C$ by the penalized variances, and the fringe disappears at fixed $\beta,L$. On each internal face the linear error has second norm at most $CL/\sqrt\beta$ by TP65 (8) and the Gaussian fourth moments. Hence the mean action error there costs at most $C(L/\sqrt\beta+L^2/\beta)$, and the chart log density costs $CL/\beta$ per coordinate. Jensen proves the first bound.

For the second bound use the exponential chart in the **actual** torus law. Each coordinate has limiting fourth norm at most $C\sqrt L$ by [BR65 (2)](bridge65.md) on the same three strips now multiplied as transported rectangles. Each scaled face chord has bounded fourth norm by [H17.3](heat17.md). Thus the same linear error and mean action bound hold under the true law. The discarded faces have nonnegative action. These estimates prove (2), including for unequal diverging periods.

Take the reference product over tiles and leave all other links independent Haar. The true-to-reference divergence is bounded by $n\log J-\log Z+E(\sum Q-H)$ since the sine Jacobian factors are at most one after extracting the constants in $J$. To see this also in raw exterior coordinates, conditional on the internal trees the changes on inter-tile links preserve product Haar. By product subadditivity, translation invariance and $n L^4/V_4\to1$, the divergence of a **single tile marginal** from its reference is at most $C L^4\epsilon_\beta$ in upper limit.

Conditioning the tile on all exterior links adds the mutual information. Only the internal links of faces which also use exterior links are needed to separate the rest of the tile from the exterior. This strip has $O(L^3)$ links. Each one-link conditional density relative to Haar given all others is at most $C(1+\beta)^3$. At its maximum integrate in a ball of radius $(1+\beta)^{-1}$ and use the gradient bound $6\beta$. The same upper holds on averaging to less conditioning. By the chain rule relative to Haar on the strip the added information is at most $CL^3\log(2\beta)$. Thus the conditional divergence price is still $C L^4\epsilon_\beta$. Conditioning further on the raw tree values inside the tile and retaining only the conditional divergence of $z$ against its Gaussian cannot increase the averaged price, by the chain rule for the reference product.

## 3. Coupling the whole array

Given the exterior and the tree, couple $M z$ to its reference $G$ with expected squared cost at most twice this last divergence. Indeed $M$ is an isomorphism onto its range, the reference there is standard Gaussian and the cost is the Euclidean one on that range. Use [Talagrand's scalar inequality, Gozlan and Léonard, Theorem 1.5](https://arxiv.org/pdf/1003.3852#page=6) successively in orthonormal coordinates. The increasing conditional quantile maps driven by independent standard normals are measurable, and their costs sum by the entropy chain rule. In particular the reference law is unchanged conditional on **both** the exterior and the tree. Replacing $M z$ by the scaled imaginary Wilson faces in the large tree frame adds at most $C L^4 L^2/\beta$ in summed squared error by §2, allowing a factor two for the existing cost.

Here the open projection $\Pi$ is onto the range of all internal curls, since a gradient can clear a tree. Write $\Gamma$ for the covariance of the infinite Gaussian restricted to the same tile. Then
$$
             0\le\Gamma\le\Pi,\qquad \operatorname{Tr}(\Pi-\Gamma)\le CL^3.
$$
Restriction of every full curl belongs to the internal range and the compressed projection is contractive. Conversely, curls generated by internal edges whose incident faces are all internal extend by zero to full curls. On their span both operators act as identity. Only $O(L^3)$ edge columns have been omitted. In particular $G$ can be coupled to the restriction $G_\infty$ with squared error at most $CL^3$ by disintegrating the independent sum of a Gaussian of covariance $\Gamma$ and one of covariance $\Pi-\Gamma$. Make this further draw conditionally from $G$ alone. The marginal of $G_\infty$ is still independent of the exterior and tree.

Average over placements of the $b$-cube inside the tile. There are at least $c L^4$ placements and any one face belongs to at most $b^4$ of them. Thus the mean coupling cost on the selected faces is at most $C b^4\epsilon_\beta$ in the large tree frame. To compare with the **local** root at $y$, write $T_x$ for the raw tree transport to $x$ from the tile origin. The local path in the large frame has product $T_y U_{yx}T_x^{-1}$. Its fourth-norm chord is at most $C K b\sqrt{L/\beta}$ by summing along the prescribed path. The extra mean squared error in rotating each face is at most $C_K b^2 L/\beta$ by Cauchy and the scaled face fourth moment. Apply the common rotation $\operatorname{Ad}(T_y^{-1})$ to both lists. The reference marginal stays unchanged conditional on the exterior, since it was independent of the tree and is colour isotropic.

For each placement the exterior of the radius-$L$ box centered at $y$ is a subfield of the tile exterior, so the same coupling bound applies after this coarser conditioning. By stationarity the desired conditional cost is the same for every translated placement. Averaging the bounds proves (1) in upper torus limit. To pass to the stated infinite law, take a weakly convergent subsequence of the couplings on the full field and the finite reference array, translating the placement to zero and mixing uniformly over placements. Compactness of the Wilson coordinates and the fixed Gaussian marginal give tightness. Independence of the reference from each finite exterior list passes to the limit and then to the whole exterior. The actual local face map is continuous. Lower semicontinuity of the nonnegative cost and disintegration give (1).

## 4. A nonzero bounded local sector with polynomial reflected decay

Give the lattice spacing $1/m$ with $m\to\infty$ and $m^4\epsilon_\beta\to0$, after the volume limit just specified. For any real smooth compactly supported profile $\phi$ in strictly positive time take the three-vector and the scalar
$$
     Z_m(\phi)=m^{-2}\sum_x\phi(x/m)Y_{12}(x),\qquad
     F_m(\phi)=e^{-|Z_m(\phi)|^2}.
$$
Use a box of side $O_\phi(m)$ in the future with paths of length $O_\phi(m)$ inside. The normalization makes the weight's counting second norm bounded. The scalar is a gauge-invariant reading. All finite lists of these scalars, their translates by fixed physical amounts (rounded in lattice units), products and time reflections converge jointly to their counterparts from a Gaussian field. In fact embed the supports in one cube and prepend paths to the original roots from its corner. This rotates each vector by a common rotation for that reading, leaving its scalar unchanged. When a face occurs with several paths, §3 couples every occurrence to the same Gaussian face, adding the path error a fixed number of times. Thus (1) and Cauchy give the replacement including at overlapping supports.

On the lattice the 12 diagonal of the Gaussian projection has Fourier multiplier
$$
 \frac{|e^{ip_1}-1|^2+|e^{ip_2}-1|^2}{\sum_{i=0}^3|e^{ip_i}-1|^2}.
$$
Indeed the differential at each frequency is exterior multiplication by the vector of differences and the projection is wedge followed in operator notation by its adjoint on the right, divided by squared vector length. The isolated value at zero is immaterial. In the limit each colour has covariance given by the continuum multiplier $(k_1^2+k_2^2)/|k|^2$ against $d^4k/(2\pi)^4$. To see it put $p=k/m$ in the lattice covariance. The normalized Fourier sum $m^{-4}\sum_x\phi(x/m)e^{-ik\cdot x/m}$ converges pointwise to $\widehat\phi(k)$ and is bounded by $C_j(1+|k|)^{-j}$ throughout the scaled Brillouin cube by repeated differences in the largest coordinate. The bounded multiplier gives dominated convergence, also for the reflected profiles and translations. The colours are independent.

For a concrete positive signal take $\phi(t,x)=a(t)b(x)$ with smooth compactly supported nonnegative factors of positive integral, $a$ supported in $(1,2)$. Let $\sigma^2>0$ be the variance of one limiting component. The cross covariance of this component with its reflected copy across a further time gap $\tau\ge0$ is
$$
     C(\tau)=\int_{\mathbb R^3}
       \frac{k_1^2+k_2^2}{2|k|}\,|\widehat b(k)|^2
       \left(\int a(t)e^{-|k|t}\,dt\right)^2
       e^{-\tau|k|}\frac{d^3k}{(2\pi)^3}.                          \tag{3}
$$
Here $k$ is spatial. Invert the time multiplier $1/(p_0^2+|k|^2)$ by the decaying solution of its one-dimensional Green equation. The spatial face is even under time reflection. In (3) scaling $k$ by $\tau^{-1}$ gives $\tau^4 C(\tau)\to c>0$ by dominated convergence. For the centered scalar the limiting reflected correlation is therefore
$$
 [(1+2\sigma^2)^2-4 C(\tau)^2]^{-3/2}-(1+2\sigma^2)^{-3}
                 \ \sim\ c'\tau^{-8},\qquad c'>0.                  \tag{4}
$$
This is the two-variable Gaussian integral in three colours. At zero separation the reflected squared norm is strictly positive.

For clarity the translated Grams on the span of bounded future polynomials in these readings define a reflection-positive sector. Site reflection positivity holds on each torus by conditioning the two rows at the cuts and integrating reflected squares. It passes to the local limit and then to the displayed continuum moments. Future translations are symmetric in reflected norm. Iterated Cauchy gives contraction since translated raw second norms are bounded by stationarity, and continuity of the limiting moments gives strong continuity on the completion. The semigroup has a nonnegative generator. Its unit subspace here is just constants. Indeed cross covariances of any two finite Gaussian lists vanish under a long time translation by Fourier integrability, so every such reflected product tends to the product of the means. Pass by contraction and density. This gives the projection onto the kernel by the spectral theorem. Equation (4) precludes a positive edge on this centered sector or any reconstruction retaining the same centered Grams and a unique vacuum.

**Scope.** The spacing restriction is essential in this proof. This calculation exhibits a nontrivial gapless sector of the specified very weak bare coupling limits. It does not identify these spacings with an interacting Yang–Mills calibration, identify all local fields, or refute the Clay problem. No claim of a full continuum construction is made. At an unknown physical scale the error in (1) can exceed the size of the signal.

[Controls](window65.py) and [log](WINDOW65.txt) check the range and boundary comparison for an open box versus a torus, the coupling of the projection covariances, and the two decay powers on a continuum test.
