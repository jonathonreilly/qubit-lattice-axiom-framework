# Odd seams and the six repaired fluxes (LS29)

16 December 2026 UTC. Same-lineage working argument, with [finite checks](fold29-seam.py). Use the normalized raw SU(2) link and face-bit measure of [PT20.1, PT20.5](polymer20.md), with orientation cube fugacities in [0,1], homogeneous β sufficiently large and four integer periods n₀,n₁,n₂,n₃≥4. Put K=min nᵢ and V=∏ nᵢ. Inputs are [KT27R.1](decoded27-rotate.md), [F20](flux20.md), [TR28](triangle28.md) and [LF29](fold29.md). All constants below are absolute. The conclusions concern finite-volume sector selection.

## LS29.1. A common cut through bonds

Cut in x. If nₓ=2h+1 use reflection about x=0 with the other seam on bonds from h to h+1. Each half contains sites 0 through h in its own direction. The two halves share the full tangential raw links and bits at 0. There is one missing crossing between their outer layers. For nₓ even one can use TR28's two site cuts. Alternatively choose two opposite bond seams, with disjoint reflected halves of nₓ/2 sites each.

For each bond seam take independent auxiliary variables on each half i, before weighting. They are probability-Haar gᵢ at every boundary site and uniform binary cᵢ on every tangential boundary link. Include all three tangential spacetime directions. With Uᵢ and bᵢ the actual tangential fields, form

    Xᵢ,e = (−1)^cᵢ,e gᵢ,tail Uᵢ,e gᵢ,head⁻¹ ∈ S³,
    Yᵢ,p = bᵢ,p + (dcᵢ)_p.

For a pair ij read each missing normal link from i to j as gᵢ⁻¹gⱼ, and its crossing face bit at e as cᵢ,e+cⱼ,e. Reverse that link if the coordinate orientation is reversed. Under the reference product the ratios and sums are independent Haar and uniform bits. The signed real part on that crossing face is precisely Xᵢ,e·Xⱼ,e by cyclicity of trace. Each crossing cube syndrome is Yᵢ,p+Yⱼ,p. Thus the desired crossing weight is a product of link and bit factors.

Use a common independent standard real four-Gaussian Z_e per tangential boundary link and a common independent fair bit R_p per boundary face. For one half the corresponding nonnegative factors are

    k(X,Z)=exp(√β Z·X−β),
    l_a(Y,R)=[√(1+a)+(−1)^(Y+R)√(1−a)]/√2.

Direct Gaussian integration and the two-term binary sum give

    E_Z k(X,Z) k(X',Z) = exp(−β(1−X·X')),
    E_R l_a(Y,R) l_a(Y',R) = a^(Y+Y' mod 2).                   (LS29.1)

The parameter a is that crossing cube's fugacity. In particular the hard endpoint imposes equality. The auxiliary construction must preserve these conditional half laws, not merely operator positivity of the crossing.

Let R denote all common Gaussian and binary variables at bond seams and all shared fields at site cuts. Weight the reference R by the site-cut-only interactions and **the square** of the integrated half weight. The half weight includes every original interaction internal to that half except site-cut-only factors, and all k,l factors for that half. Draw three independent copies of the full half, including gᵢ,cᵢ, conditional on this R. The cut law is normalizable by LS29.1 and the original positive partition. Null cut records need no conditional choice. Each pair after the indicated seam readout has exactly the original torus marginal. Integrating the two Gaussian and binary side factors first proves this with arbitrary physical test functions, since the reconstructed physical fields are independent of Z,R_p as functions of the remaining variables. No extra factor of the half partition is inserted by drawing the third copy.

## LS29.2. The triangle across a bond seam

First use a three-dimensional spatial slice containing x, with other axes y,z. Write A₃=nₓnᵧn_z. Use the LF29.1 prism repair in its complementary direction and a nearest closed spatial cochain m for each pair. The estimates are unchanged on a rectangular box with K in place of the shortest length and A₃ in place of N. In particular a wrong-class cycle has length at least K.

In each pair augment the TR28 set J by all bond-seam spatial faces on which the preferred bit differs from the actual crossing bit. Denote the extra set by M. Each connected component of this augmented J has at least half its edges in F∪M. Indeed components of the old J already have this property with F, and every added edge belongs to M. For any deterministic list of l faces, inclusion in F∪M costs at most exp(−cβl) after adjusting constants. Either at least half belong to F, bounded by LF29.2, or at least half to M, bounded by KT27R.1 because each has h_f^b≥1. Sum over the subsets. These are marginal estimates in the original torus, even for the new latent cut.

Fold the dual three-dimensional graph by the reflection. At a site cut a tangential face still gives a separate terminal stub as in TR28. At a bond seam a whole column of cubes is fixed setwise, each seam cube mapping to itself. Keep the column and its in-plane edges dual to the crossing xy,xz faces. A tangential yz face on either adjacent layer maps to the same edge from the final interior column to the seam column. Images of connected sets stay connected, degrees stay bounded and there are at most two preimages per edge per pair. Thus except with probability

    C A₃ exp(−cβK),                                                (LS29.2)

all three repairs succeed, labels are unambiguous and each folded union component has fewer than K/4 edges. Indeed the TR28 count needs j/6 errors in one pair over each candidate connected j-edge component, with at most 2j preimages. The entropy C A₃ C₀^j is absorbed exactly as in LF29.3.

For the two fluxes involving x, push the three closed dual edge chains of the m's onto this folded graph, adding mod two. Temporarily collapse each site-cut stub to zero for this push, since its two original vertices map to the same vertex. Each push is a cycle by boundary commutation. Preferred signs on the interior faces of every shared half cancel in the sum. At a bond seam the actual crossing bits sum to zero over the three pairs by the formula cᵢ+cⱼ. The additional M marks cover every discrepancy from their preferred signs. Hence this summed cycle is supported in the augmented folded union. Its y and z winding parities are exactly the sums of the corresponding original parities, since folding changes only x. Each nonzero parity needs a circuit of length ≥K.

For the remaining yz flux, subtract the two restrictions on any one shared half. The result is closed there with constant yz plane sum. Its support lies in the folded union by cancellation of the preferred signs. Treat its two ends as separate stubs for this relative argument. At a bond end they map to edges into the seam column. An odd plane sum forces a path across the half by even degrees at internal vertices and odd total boundary count on each end. Its image joins the two ends in the folded union and has at least K/4 distinct edges, since the half has at least floor(nₓ/2)−1 interior x intervals and the terminal edges. Thus outside LS29.2,

    t₁₂=t₁₃=t₂₃,       u₁₂=u₁₃+u₂₃,                              (LS29.3)

with t=yz and u=(xy,xz). This proves the TR28 comparison and LF29.4 **also for odd n**, with the same CN exp(−cβ min(n,P)) error and CN exp(−cβn) at the top. LF29.5 holds for physical half observables omitting the unshared crossing fields, with only the actual site-cut fields counted as common physical data.

## LS29.3. Six-bit selection

Globally fill every defect component with size <K by a canonical local lift and filling as in LF29.1. Call the corrected word b°. If any component has size ≥K return the label ⊥. Otherwise b° is closed and define σ∈H²(T⁴,F₂) by its six coordinate plane sums. Changing the filling of any component to a different finite filling of that same lifted cycle changes b° only by an exact cochain. Indeed after aligning the lifted roots, the sum of the two fillings is a finite 2-cycle in the infinite cubical lattice. Contract it coordinate by coordinate in a containing box to get a finite 3-chain with this boundary, then project back to the torus and use duality. Different lift roots differ only by a period translation after alignment. Thus the four choices of projection direction for LF29.1 can be used for the **same** σ.

The probability of a long component is ≤CV exp(−cβK) by the rooted count over 4V cubes. In any fixed coordinate three-torus use the global prism filling with time the omitted axis. LF29.2 works unchanged when filling all short components, since the footprint, distance and canonical-choice bounds are identical. On global success this slice of b° is closed and has the corresponding three bits of σ. Its nearest-closed decoder agrees on those three bits except with probability ≤C A₃ exp(−cβK) by the half-error count.

At an x cut use the three coordinate three-tori through the origin containing x, one for each choice of two other axes. Use them on the **same** three pairs. Their planes cover all six bits, and the cut construction included all tangential directions from the start. A union bound gives LS29.3 simultaneously for the three tangential bits t and the three incident bits u, up to error δ₄=CV exp(−cβK). No independence between these slices or pairs is used. Exactly the TR28 conditional autocorrelation therefore gives

    Q(σ=(t,u)) ≤ Q(σ=(t,0))+Cδ₄.

Apply this comparison successively along three distinct axes. Every pair of axes meets at least one of them. After adjusting constants,

    Q(σ=v) ≤ Q(σ=0)+δ₄    for each v,      Q(σ=0) ≥ 1/64−δ₄.     (LS29.4)

This selects the zero summand in the repaired PT20.4 decomposition in the sense of its weight in the full partition. For a stricter integer truncation k≤K discard all configurations with a component of size ≥k, at additional absolute cost CV exp(−cβk) by the same count. On the retained configurations the canonical PT20.4 local fills and the present fills give identical classes whenever they fill the lifted component before projection. The given finite-range polymer weights still interact through the continuous field. A fraction 1/64 does not yield small heat or a vacuum gap.

## Other admissible weights and scope

One spatial plaquette in the xy plane illustrates the bond readout. For H=exp(θβ h_f^b), 0≤θ<1/2, take an x bond seam containing it. The law weighted by H has exactly the same factorization with β replaced by (1−θ)β in that single crossing factor. At a z site cut through this plaquette, H instead only multiplies the common boundary law. Apply first the x comparison to clear xy,xz, then the z comparison to clear yz while preserving xy=0. In each experiment the pair marginals are H Q/E_Q H. LF29.2 controls the exceptional events with H inserted, including the additional M faces by the same extra attenuation. Thus E_Q[H 1_(g=0)]≥E_Q H/8−CN(1−2θ)^(−3/4) exp(−cβ(1−2θ)K) for β(1−2θ) sufficiently large on n³×P. This argument uses the special exponential weight.

One can also allow arbitrary strictly positive face couplings t_f≥β and cube fugacities in [0,1] depending on orientation and just one coordinate layer. Each face contains at least one of the three homogeneous axes. Assign it to one such axis. For marks on S, read each homogeneous axis as time and apply [KT27.3](decoded27.md) to its assigned crossings with q_f=1−3θβ/t_f. Its spatial multiplier is time independent and the crossing Fourier factors are nonnegative even for differing slots. Threefold Hölder gives E exp(θβ Σ_S h_f^b)≤(1−3θ)^(−|S|/2) for 0≤θ<1/3. The unmarked error estimates use only a fixed positive θ. Reflect in homogeneous axes only, using the corresponding t_f in LS29.1. Three such axes suffice for LS29.4 and two homogeneous spatial axes for magnetic selection. A fixed repeated transfer and its Perron consequence require time homogeneity.

The [LF29 source record](fold29.md) and [TR28](triangle28.md) explain the decoding and the separate OpenAI and Alpöge comparisons. A targeted search on Wilson link and site reflection positivity and the PT20 Fourier crossing motivated checking the stronger pointwise factorization directly. No external reflection theorem or arithmetic input enters. A third conditional half retains the true cut marginal, including the auxiliary densities. Independent whole experiments require new cuts and add absolute failure probabilities. [Finite diagnostics](fold29-seam.py) probe the factorization and folding, without independent or formal verification.
