# SH30. A tangential separator and quadratic transport for Wilson heat

16 December 2026 UTC. Working derivation, same lineage. Uses the earlier local Wilson estimates identified below. No assertion of independent verification, matching, vacuum uniqueness in the limit, or a mass gap.

## Bound

Use the true ordinary isotropic SU(2) transfer R=T/‖T‖, λ=√β, N=n³ and Z_u=Tr R^u. Take even n and even u both at least 1024 times the dyadic ceiling of √λ. For every fixed 0<ε<1/8 and sufficiently large β,

    log Z_u ≤ C_ε N β^(−1/8+ε),
    Z_{2u}/Z_u² ≥ exp(−2 C_ε N β^(−1/8+ε)).                    (SH30.1)

This strengthens [L30 §8](lift30.md) using its inputs. It also holds separately on the flat-neutral space by domination of traces and preservation of the Perron eigenvalue. The second estimate uses Z_{2u}≥1 in each space. Drop to a qualifying smaller even period by monotonicity of heat if needed, without any claim about monotonicity of individual replica workloads.

Key changes are a surface of tangential edges, two different choices of paths for linearization and differentiation, and an L² coupling that pays quadratic divergence directly. All information quantities use natural logarithms.

## Separation in the actual measure

On the ordinary u-circle let X,Y be opposite raw spatial slices. Their joint density relative to Haar is R^(u/2)(x,y)²/Z_u. With common marginal m, affinity to the product is ⟨√m,R^(u/2)√m⟩/√Z_u ≤ 1/√Z_u, so log Z_u ≤ I(X;Y) by Jensen. For 0<α<1/4 take b the dyadic floor of λ^α. Use the tiling from L30 §2 with floor(n/(b+20)) cubes per axis, leaving ≥20 sites between cubes. U_i contains the three positive spatial links at each vertex of cube i at time zero, including outgoing links. Since b²≤n, the omitted links number O(N/b). Each conditional link density is bounded by C(1+β)^(3/2) by the six staples and Haar ball estimate there, including after averaging over unobserved links. Ordering the omitted links last gives

    I(X;Y) ≤ Σ_i I(U_i ; Y, U_{<i}) + C(N/b) log(2λ).

Each summand drops the nonnegative I(U_i ; U_{<i}) from a chain-rule difference to get an upper bound. Locate this cube at [0,b−1]³ and write U=U_i. In the integer vertex box

    D=[−5,b+4]³ × [−b,b]

take S to be the edges entirely in any one boundary facet, counting each edge once. Every induced edge of D outside S has all transverse coordinates strictly interior. Every incident plaquette is therefore in D. The Wilson density factors between these interior edges and all non-induced edges given S. Thus I(U_i ; Y, U_{<i}) ≤ I(U;S). The incident vertices of U and S are disjoint. Both sets have O(b³) links. Crucially, fixing any orientation μ and the coordinate x_μ of the link base leaves O(b²) links of that orientation in their union. Keeping normal links on a facet could violate this last estimate.

## Two trees and the Ward defects

Work in a translated dyadic patch of side 8b containing D, with the outer cutoff and margins of [N17](norm17.md) at scale comparable to √λ. As in L30 §3 the inputs are the ordinary rectangular moments [H17.3](heat17.md), rectangle sorting and [W11.2](signed11.md), and the internal bounds in N17.5–6 before variation comparison. No projected shell law is assumed. We need 8b≤√λ/4 eventually. In particular we do not use a variation conclusion outside its range.

Retain the **dyadic** transport of the scaled imaginary plaquette components F_i, including the paths in their derivatives. For **observed links only**, use tree gauge with paths following the same prefix to the lower corner of the patch and then increasing coordinates in order 1,2,3,4. These paths define a tree inside the patch. For a positive edge e=(x,x+μ) of U or S, sort the appended step μ past all later axes. This transforms the path to x followed by e into the path to x+μ. The resulting signed list J of elementary faces has at most three straight segments per row, each transverse to μ and with lower coordinate z_μ=x_μ. Each face occurs at most once per row. Omit deterministic tree entries. Rows k count individual colors, hence at most Cb³ rows of length ≤Cb.

Let Z=JF, and H be the same cycle sums from the independent-color, independent-orientation infinite Gaussian one-form A₀ of L30 §3 with covariance Δ^−1 in each scalar field. Signed Stokes gives H=JdA₀ and Σ=Cov H=JPJᵀ for P=dΔ^−1d*. The scalar covariance dominates I/16 by the Fourier symbol. Each cycle has its own non-tree pivot and uses only tree links otherwise, so Σ≥I/16 even though cycles share links.

Use A_i and B_ij of N17.5–6 with their original dyadic frames. For smooth vector tests φ, with (∇φ)_kl=∂_l φ_k, the Haar Ward identity gives

    E[Z·φ(Z)] = E[(JA)·φ(Z) + (Σ+D₁):∇φ(Z)],   D₁=JBJᵀ.
    ‖JA‖_{L²(ℓ²)} ≤ C b^(5/2) λ^(−1/2) log^C(2λ).             (SH30.2)

The latter follows by Minkowski on each list then summing squared norms. Retain the path weights before the last summation in the proof of N17.6. With K(z)=(1+|z|)^−3, z_i the face base and γ_j the dyadic path to z_j,

    λ ‖B_ij‖₂ ≤ C [b K(z_i−z_j) + Σ_{y∈γ_j} K(y−z_i)].

Indeed all local edges of j are in the 8b patch, hence have dyadic side ≤8b. The second term is the frame commutator. The common prefix may be much longer than b.

Put W_k(y)=Σ_{i in k} K(y−z_i). Summing on the straight segments gives W_k(y)≤C(1+|y_μ−x_μ|)^−2. Thus Σ_k W_k(y)≤Cb² by tangential counting. Bound λ‖(D₁)_kl‖₂ by C times

    E_kl = Σ_{j in l} [b W_k(z_j) + Σ_{y∈γ_j} W_k(y)].

Each E_kl≤Cb². For the path term sum first along the monotone path for each i, using O(r) points per ball of radius r≥1. For fixed l the column sum is ≤Cb⁴. Indeed for each j the local term summed in k costs O(b³). Within distance b of the patch the path has O(b) points each costing O(b²). At dyadic distances r≥b from the patch the O(r) points each cost ≤Cb⁴/r³ by counting all list entries, and summing these shells costs O(b²). This covers all j after a final factor O(b). Consequently

    ‖D₁‖_{L²(HS)}² ≤ C λ^−2 Σ_l (max_k E_kl) Σ_k E_kl
                    ≤ C b⁹/λ².                                 (SH30.3)

No independence of frame derivatives, colors under Wilson, or entries on intersecting cycles is used.

## Quadratic transport with a random drift defect

For independent standard Gaussian G write a=e^−t, q=√(1−a²), Z_t=aZ+qΣ^(1/2)G. The conditional velocity v_t=E[∂_t Z_t | Z_t] satisfies

    v_t(Z_t)=E[−a JA − (a²/q) D₁ Σ^(−1/2)G | Z_t].

To see this, pair ∂_t Z_t with φ(Z_t), apply (SH30.2) at fixed G to the Z term and integrate G by parts. The two Σ terms cancel. Integrate the remaining −a² D₁:∇φ term back in G, independent of the Wilson defects. Conditional contraction then bounds the speed in L² by a‖JA‖₂ + 4(a²/q)‖D₁‖_{L²(HS)}.

For clarity, the integrated speed bounds Wasserstein distance directly. On δ≤t≤T with δ>0, v_t(x)=(a²x−a E[Z|Z_t=x])/q² is smooth in x with bounded derivative at fixed cutoff. The conditional mean has derivative (a/q²)Cov(Z|Z_t=x)Σ^−1 by Gaussian differentiation and Z is bounded. Its flow transports the initial law by the continuity equation, obtained by differentiating smooth tests and testing along inverse characteristics. Minkowski on these trajectories bounds the endpoint coupling length. Take δ↓0 and T↑∞ using the explicit interpolation for L² endpoint convergence. Both scalar weights a and a²/q integrate to one on (0,∞). We get

    W₂(Z,H) ≤ C[b^(5/2) λ^−(1/2) log^C(2λ) + b^(9/2)/λ].       (SH30.4)

## Restoring raw links without a chart exception

Write V_e for the actual coordinate-order rooted link. For each elementary swap its transport path differs from the original dyadic path inside the patch by ≤Cb² swaps. The fourth norm of the transport discrepancy is ≤Cb²/λ by elementary fourth moments and telescoping. Multiplying by the face deviation costs ≤Cb²/λ² in second norm. For unit quaternion factors Q_i, the error of their ordered product from 1+Σ Im Q_i is ≤C(Σ|1−Q_i|)² by telescoping and 1−Re Q_i=|1−Q_i|²/2. Over the O(b) swaps this costs O(b²/λ²) in second norm. Combining,

    ‖V_e−1−Z_e/λ‖₂ ≤ C b³/λ²

in the ambient quaternion norm, grouping three colors. No upper-chart restriction occurs. The synthetic coordinate-order cycle product of exp(A₀,e/λ) differs from 1+H_e/λ by ≤Cb²/λ² in second norm, by differentiating the ordered product twice along scalar dilation and using Gaussian fourth moments on its O(b) edges. Tree entries on both sides equal one.

Lift an optimal coupling in (SH30.4) to both fields by regular conditional sampling given the respective vectors. Apply the same independent Haar vertex rotations to both rooted tuples. These recover the true raw marginal by gauge invariance and the synthetic one by absorption of its tree transform, as in L30 §3. With d the Euclidean sum-of-squares product distance of geodesic link metrics, chord comparison gives

    λ² E d² ≤ C[b⁵ λ^−1 log^C(2λ) + b⁹/λ²] ≤ C_α b.            (SH30.5)

The last step uses b⁴ log^C(2λ)≪λ and b⁸≪λ². The endpoint α=1/4 is not asserted.

## Information after independent local noise

Rotate each observed link independently by density proportional to exp((Re q−1)/r₀²), r₀=1/(λ√b), on the unit quaternions. Let P₁,Q₁ denote the actual and synthetic smoothed joint laws. By the translation estimate of L30 §§4,8, the actual joint entropy gain is at most Cβ b³r₀²≤Cb² (mean squared angle O(r₀²), zero expected first variation, six plaquettes per shifted link). Marginal gains are nonnegative. Also the fixed-input divergence between kernels is at most C d²/r₀² by linearity of the log density in the sphere coordinate. Joint convexity and (SH30.5) give

    I(U;S) ≤ I_{P₁} + Cb²,            D(P₁‖Q₁) ≤ C_α b².

The synthetic observations use independent private channels on the two sets because their vertices are disjoint. For Q_* the product of Q₁ marginals, the Gaussian pair calculation in L30 §8 and conditional Jensen give log E_{Q₁}(dQ₁/dQ_*)^(1/2) ≤ (3/4) I(A₀|_U ; A₀|_S). Hence by the entropy variational inequality

    I_{P₁} ≤ D(P₁‖Q_*) ≤ 3D(P₁‖Q₁) + (3/2)I(A₀|_U ; A₀|_S).

Enlarge the Gaussian conditioning set to all orientations based on ∂D. For each scalar field the conditional mean at an interior site is the harmonic first-exit average from the strict interior by orthogonality against all boundary values. Thus the variance deficit at x is at most C/(1+dist(x,∂D))² by the Green bound of L30 §5. Every distance layer on U has O(b²) vertices, and conditional covariance dominates I/16 by the Schur complement. The trace estimate there gives Gaussian information O(b²). Therefore I(U;S)≤C_α b². Summing the slice chain gives log Z_u≤C_α N log(2λ)/b. Choose α=1/4−ε and absorb the log to prove (SH30.1).

## What this leaves open

The Gaussian area estimate already holds for the massless free field. It cannot by itself give decay on a physical time scale. At fixed β the new bound still grows as n³. Even in the joint limit, substituting n=L/a_lattice into (SH30.1) does not supply the sublinear-in-L log heat at logarithmic physical periods required by [GA30](activation30.md). A next target is to estimate information **conditioned on the earlier slice tiles** across the time interval, instead of paying for all local correlations with a nearby wall. A usable comparison must control that conditional loss on successive scales, including non-Gaussian effects. Matching and uniqueness remain separate obligations. The companion test checks separator incidence, cycle signs and geometry, the noncommuting Gaussian velocity formula and exponent arithmetic only.
