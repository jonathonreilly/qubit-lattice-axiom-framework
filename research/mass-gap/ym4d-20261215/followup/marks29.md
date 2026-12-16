# All-axis attenuation, selected-sector slabs and slow states (MA29)

16 December 2026. Research derivation for supplied isotropic SU(2), conditional on [PT20.1](polymer20.md), [KT27.1–4](decoded27.md) and, where selection is used, [TR28](triangle28.md). No continuum, gap or independent verification claim.

## 1. Eliminate one orientation at a time

Use the full periodic PT20.1 probability Q with cube fugacities a_c constant by orientation in [0,1], all periods ≥4. For arbitrary distinct face positions S and cube positions D, let 0≤t_f≤β, and define k(t)=∫exp(−t(1−Re U))dU with probability Haar. Then

    E_Q [1_{D all bad} exp(Σ_S (β−t_f) h_f^b)] ≤
    A(S,D) := ∏_S k(t_f)/k(β) · ∏_D 2a_c/(1+a_c).                (MA29.1)

This pays a full k ratio per face, with no fractional Hölder loss in attenuation or cube exponent. SR22.1 can have better polynomial growth at t=0 under its stated pressure inputs. Ordinary Wilson without bits has the same face result. In particular for t_f=(1−θ)β, 0≤θ<1, each face costs ≤(1−θ)^(−3/2). The β endpoint costs 1/k(β)≤C(1+β)^(3/2) by integrating near the identity. The estimate tolerates complete deletion of any marked plaquette couplings.

Proof. If a marked fugacity is zero the event is impossible. Otherwise replace each marked cube fugacity by 1 and multiply outside by a_c. This dominates its required-bad weight even on good cubes. Replace marked face couplings by t_f. It remains to bound this inhomogeneous partition ratio by the product of k ratios and 2/(1+a_c) per such cube.

Read an axis of period p as time. Let C be the homogeneous unmarked crossing, C_j the altered crossing at j, M_j the possibly altered tangential slice multiplier. PT20 Fourier decomposition and KT27 give

    0 ≤ C_j ≤ c_j C

in operator order, with c_j the product of the target factors for the marked cells crossing there. Indeed in each spatial bit character, changing an incident fugacity to 1 multiplies an even coefficient by 2/(1+a_c) and annihilates odd coefficients. The central link convolutions obey the k ratio in either parity, including t=0 by continuity. Projection onto gauge invariants commutes with each product. The inequality does not involve M_j.

Factor C_j=c_j C^(1/2) V_j C^(1/2) with V_j a positive contraction (define its form on ran C^(1/2) using the inequality and extend by zero). Put X_j=C^(1/2) M_j C^(1/2). By cyclicity and Schatten Hölder,

    Z_alt ≤ (∏ c_j) ∏ (Tr X_j^p)^(1/p).

All products are legitimate since C is Hilbert-Schmidt, C^(1/2) belongs to Schatten 4 and multipliers are bounded at fixed cutoff. Every trace on the right is now a true periodic partition with homogeneous crossing and the j-th tangential pattern copied to every slice. The denominator is the same unmarked partition in every factor. Repeat in the remaining axes. No mark containing an eliminated axis remains. In the average of the logarithms each retained mark's cost occurs once since copying p times has weight 1/p, even for nonuniform t_f. After four axes the remaining ratio is 1. This proves (MA29.1) with no comparison of signed traces by coordinatewise Loewner monotonicity.

For the flat-neutral Wilson mixture of KT27R.4 the face bound has at most one extra 8. For each closed twist choose seam representatives in the current axis, with a closing flat unitary, and tangential twists repeated in all slices. Move seams by center relabeling, transporting the effective signed action at each mark. Insert the norm-one unitary in the cyclic Hölder product (it commutes with C), removing the crossing twists. Iterate on each remaining repeated tangential twist. All terminal numerators are ordinary unmarked partitions. Average and use the neutral denominator ≥1/8 of ordinary. This does not divide by an individual twisted partition.

## 2. Marked transfer windows

Let B=GTG and (r,s)=(||T||,||B||) as in TR28. For any nonnegative kernel obtained by additionally killing on a coordinate set, write B' for the double compression of B and s'>0 for its norm. For a window from 0 through L, allow any distinct face and cube marks as in (MA29.1), including spatial marks at both ends. Use the actual hidden variables of the L crossings. Write H for this marked L-step kernel of B' with all intermediate projections (for L=0 it is diagonal multiplication). Then

    || (B')^(1/2) H (B')^(1/2) || ≤ r^(L+1) A(S,D).             (MA29.2)

In fact take the trace of the m-th power of the product with its adjoint. Cyclically it is a circle of length 2m(L+1) with alternating forward and reversed marked windows, one clean crossing separating successive windows. Thus no mark is double counted even when L=0. Drop all indicators of the selected domain and extra killings by nonnegativity in the path integral, then apply (MA29.1) to the union of the 2m copies. The trace is bounded by Tr T^(2m(L+1)) A^(2m). Take 2m-th roots at fixed cutoff and let m tend to infinity. This proves (MA29.2) without asserting that an operator square root has nonnegative kernel. The same proof works with B'=T. It also works on the ordinary and flat-neutral transfers, with their own full tops, since the single neutral factor 8 disappears in the root. For the neutral claim use flat signs independently at each crossing in the kernel, combining them to a single seam by slice relabeling, including their signs in h.

Consequences for the selected block:

* Its own thermal moment is ≤A/(1/8−Pε) for any set anywhere on a P-circle with positive denominator, by TR28.2 and dropping the projections. This cost is paid **once**.
* In any Perron stationary law of B' the window moment is ≤(r/s')^(L+1) A. Test (MA29.2) on a unit nonnegative top vector and divide by (s')^(L+1). A mixture of such laws works too. For B itself use s/r≥1−ε. No all-zero event is conditioned on an infinite circle.
* For the spectral subspace of B above λs, 0<λ≤1, every unit vector v obeys ⟨v,H₀v⟩≤r A/(λs) for any spatial mark H₀ on one slice (use B'=B). Indeed write v=B^(1/2) w with ||w||²≤1/(λs). No inverse probability of a decoded or rare state occurs. For a real eigenvector at λs and the KT27T tilt f=|v|/ψ in a simple strictly positive domain, Rf≥λf by kernel positivity. Its normalized stationary L-window density has endpoint weight f(x₀)f(x_L)/⟨f,Rf⟩ times ∏_{0<j<L} f(x_j)/Rf(x_j) relative to the original stationary path, for L≥1. Consequently it costs ≤λ^(−L) times the marked form ⟨|v|,H|v|⟩/s^L. For this last form insert clean crossings on both sides, since B|v|≥λs|v|. Equivalently (MA29.2) gives ||B H B||≤s r^(L+1) A. Hence the tilted moment is ≤λ^(−L−2)(r/s)^(L+1) A. For L=0 use a neighboring clean step and stationarity. No claim for arbitrary amplitudes, or for an eigenvector endpoint path without the specified weighting.

## 3. Spatial remainder and direct all-fugacity switch

Use even n=exp(cβ+o(β)), P=exp(dβ+o(β)), c,d>0. For all sufficiently large β, thermal and stationary decoded marks on any fixed window cost at most 16A. The stationary bound applies also when Lε=o(1). For each deterministic j-face set in it, simultaneous |Re U|<t<1 costs at most 16[k(β)^−1 exp(−β(1−t))]^j by full deletion. For the KT27.6 weak-rich event under any coupling of records, put m=floor((r₀+1)/2)+1 for neighborhood radius r₀. The probability is at most

    16 |S₀| 24^(2r₀) 2^(r₀+1+m) [k(β)^−1 exp(−β(1−t))]^ceil(m/2).

Indeed choose a rooted animal, an m-subset and an assignment of marginal witnesses. One marginal carries at least half. This includes the entire spatial remainder. Similarly any set of j bad cubes costs at most 16 v^j ∏ a_c with v=2 k(β)^−6 exp(−αβ/4), α=6−3√3, by the incidence bound. A specified root belongs to a component of size ≥j with probability ≤16 a_root (14² v)^j for fixed j and sufficiently large boxes. A connected j-subset suffices, with no requirement on orientations of the remaining edges. The designated factor permits logarithmic integration to zero.

For the normalized heat derivative there is a shorter route. Take a single designated cube at the origin with fugacity x (vary a whole orientation or a common set of orientations), event C that it is bad, and S₀ its six faces. Use [CT25.1–2](eta25.md) for the true decoded P-circle and the decoded Perron law, both at the same cutoffs and fugacities. Couple arbitrarily their local continuous records on Ω=F_r₀(S₀) of fixed radius r₀≥1. These give magnitudes a(f)=|Re U_f| and preferred syndromes w of all internal cubes. Draw private completions independently given the records, keeping one buffered stationary segment. Denote the joint law by J, the second indicator by C', and p,p' their means. The error bit e is actual bit plus preferred bit. For any j distinct prescribed faces,

    J(all j disagree in e) ≤ 16 (2√κ)^j,       κ=exp(−β)/k(β).

Every disagreement includes an error h≥1. Sum the assignments and use Cauchy on marginal event indicators. The probability that a disagreement component from S₀ reaches the inner boundary is therefore at most

    b_r₀ = 16 |S₀| 24^(2r₀) (2√κ)^(r₀+1).

No weak-record split, conditional odds or lower bound on x is needed.

One can also **localize the continuous cost to the random disagreement components**. Let U be the union of disagreement components hitting S₀ in Ω. On no boundary hit put ℓ=1 for target w mismatch or w mismatch on any cube touching U, otherwise put

    ℓ = tanh(β Σ_{f∈U} |a(f)−a'(f)|).

Put ℓ=0 on a boundary hit (charged separately). Then

    |p−p'| ≤ E_J [|C−C'| ℓ] + √[2(p+p') b_r₀].                   (MA29.3)

Indeed on no hit and no listed mismatch exchange all differing error bits in U. This fixes U, fields, decoder and endpoint weights. Each affected cube has every differing face exchanged, hence the two syndrome weights exchange even at hard constraints. The target indicators exchange, including when identical. Along each two-point orbit the absolute log weight ratio is ≤2β times the displayed sum, so the absolute difference divided by the sum of weights is bounded by ℓ. Fixed points contribute zero. On a hit apply Cauchy to |C−C'|. Even a completely mismatched remote w is harmless unless reached. A specified face distance j from S₀ can enter U only with a rooted path of j+1 disagreements somewhere, of probability ≤16 |S₀| 24^j (2√κ)^(j+1) by a simple path prefix. The analogous statement for cubes uses their nearest face. These are marginal estimates under J, without an independence or locality assumption on its continuous coupling.

For x>0 with all other fugacities positive use the log derivative of M=Tr(B/s)^P from [DC26.4](decoded26.md). Each varying orientation contributes NP(p−p') per d log x by translation symmetry and simple Perron differentiation. Since p+p'≤32 x v, the integrated boundary contribution per orientation is ≤16 NP √(v b_r₀) on the **entire** interval (0,1]. Taking (r₀+1)/4+α/8>3c+d makes it vanish. The finite-cutoff log heat extends continuously to x=0 by kernel norm and trace continuity and TR28.2. This integration does not differentiate a multiple top at zero. The remaining obligation is to make NP times the integral of the first term in MA29.3 vanish or bound the signed response directly. Absolute mark density alone only pays exp(−αβ/4) up to powers of β. No such matching is asserted.

## 4. Transfer of method and limitations

Reused reading-openai, reading-alpoge and TR28. Reopened OpenAI/math at the TR28 pin, preprints build sources, Euclidean intro.tex 131–151 (joint evaluations), arithmetic main.tex 2065–2086 (finite probes for every nonexpansive placement with strict slack), adelic 450–470 (norm cost after bringing ends together), simultaneous 937–960 (opposite wire dimension changes), Dedekind 6132–6159 (one sector chosen before varying the parameter and places). The construction here keeps one original sector and positive norm at all copies, paying for each distinct mark even after replication. The auxiliary axis partitions only bound the original numerator. There are no number-field places or verified modular pressure hypotheses here.

Separately read Levent Alpöge's original remark.pdf p.4 items 8–10 and 12–16 on multiplicity and cost, common periods and averaging. For December project-zeros follow AL28, with a further read of unofficial Deicyde/alpoge-dec14 e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92 Arithmetic/project-zeros/src/P/M24888.lean 61–90 (scale powers, shrinking tolerance, application to a displaced bin), M77734.lean 69–93 (common multiple, two witnesses and paid terms). No tarball comparison, Lean replay or reliance on a number-theoretic theorem. Here every 2m copies in a trace share a single periodic normalization and charge A^(2m). Sampling independently would require independent full records and completions, with log costs adding, not 2m observations from that one trace interpreted as iid. A decoupled symmetric two-state chain with flip probability a² at spacing a leaves the mark estimates and normalized heat derivatives unchanged yet has vanishing physical edge. Related prior arguments SR22, CT25, DC26 and KT27 are on the branch. No priority claim. Diagnostics exercise the operator algebra, the hard-zero swap and explicit failure of a uniform arbitrary-projection extrapolation.

### Sharper integrated errors

In MA29.3 replace the square-root boundary term by 2√(2x) b_r₀. In each assignment of error faces, include C in its own marginal before Cauchy. MA29.1–2 with the same designated cube give the factor 2x/(1+x) there without losing any of the simultaneous face marks, including incident ones. Repeat with C'. Thus (r₀+1)/2>3c+d suffices. This version is integrable at zero even without v.

For exact common-record coupling one can also use the unnormalized Hellinger distance h between the two record laws. The common part cancels except for the boundary term. The unmatched contributions are ≤2(√p+√p')h by Cauchy applied to the difference of square roots, using conditional probabilities ≤1. For the root cube,
    
    p,p' ≤ C x k(β)^−145 exp(−399β/200).

Indeed a bad root either lies in an elementary four-cycle with the 145-face [DR25.1](repair25.md) cost, or in a connected six-edge bad subset with cost >2 on ≤36 faces by [AF22.2](replica22-fouraxis.md). This follows from the Eulerian identity and large periods. In a stationary path use a buffer longer than these finite witnesses. Sum the bounded number of possible shapes with just the root designated. The Hellinger sufficient exponential rate for the continuous record is therefore strictly greater than 3c+d−399/400, uniformly over x, allowing polynomial losses. Existence of such a rate remains unknown. The signed error can be smaller.

### Extension to faces of the fugacity cube and logarithmic heat ratios

The integration above works even with **arbitrary other orientations held at zero**, without simplicity at those hard constraints. Fix an orientation or a nonempty set of orientations sharing the varying x, with 0<x≤1. Restrict spatial words to those satisfying all hard spatial constraints. Let H be the set of hard mixed slots on one crossing. For allowed spatial words b,b' the crossing is nonzero exactly when

    (b+b')|_H ∈ im(c ↦ (d_s c)|_H).

This fixed equivalence relation is independent of x>0 by the PT20 crossing sum over all temporal words c. Within each nonempty class crossed with the allowed continuous domain g=0 the kernel is strictly positive, since the link density has a fixed-cutoff strictly positive minimum. The classes are finite in number. On every compact positive x-interval each top is simple and locally analytic (the operator polynomial admits a norm-convergent resolvent series on a small isolating contour). Their maximum is locally Lipschitz. At differentiability points each active branch has the common derivative by tangency from both sides. Taking a nonnegative unit Perron vector on any active branch, the derivative of its eigenvalue is the corresponding one-step marked form (differentiate the normalized eigenvalue equation). The two spatial half weights count once by stationarity. Average this stationary law over spatial translations for the single-root expression. MA29.2 applies to every constituent with the same s. Conditional switching takes place in a buffered segment of the original B, with the chosen vector at both ends. The support relation therefore cannot obstruct the swap. A mixture of these buffered laws is allowed.

Trace differentiation is direct. Integrate almost everywhere in d log x from any positive lower endpoint, then use continuity and MA29.3 to go to zero. The crude p+p' bound is integrable and a common-record coupling can be taken by the minimum of the two densities (or use independent record draws). Active choices can be made measurably by the first maximizing class. This gives the estimate along a coordinate path from the **all-hard** corner to the **all-soft** corner. By LS29 the estimates on the denominator used here extend to odd sides under the same scale margins. This still compares the decoded transfers, with a continuous transport error, not an identity of the two physical theories.

For a consequence in the [MP29](packing29.md) regime, use heat M_B at the same n,β,P throughout. Write L=na→∞. It suffices for **preservation of a polynomial heat exponent** that

    NP Σ_{path,orientation} ∫ E_J[|C−C'| ℓ] d log x = o(log L).

This follows by integrating the pointwise inequality for |∂ log M_B|, choosing the fixed radius so boundary errors are o(1) at the indicated exponential scales. Measurable choices along the path are implicit. By TR28.2 the full heat M_T and decoded heat obey

    (1/8−Pε) M_T ≤ M_B ≤ (1−ε)^(−P) M_T.

Thus bounded log differences also cost o(log L), without any continuity in volume of a sector probability. At the all-hard endpoint the neutral untwisted Wilson heat is at most M_T by the PT20.1 decomposition with its exact top. At all-soft M_T is adjoint heat. Consequently a subcubic polynomial bound for adjoint heat plus the stated connected cost would suffice for MP29 on **neutral** Wilson with the required matching. This leaves both estimates open. It gives no upper bound on the full charged Wilson heat.
