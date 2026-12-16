# A Wilson bound on the weight of one momentum and logarithmic physical periods (MP29)

16 December 2026 UTC. Ordinary isotropic SU(2), on n³ periodic spatial sites, infinite time at fixed n and β, lattice spacing a. This is a finite-cutoff estimate with a **conditional** implication for a reconstructed limit. It changes the volume dependence required of a collective tensor reading. Neither the matching nor the reading bound is proved. Same-lineage working mathematics.

## 1. One translated local vector cannot concentrate at a nonzero momentum

Let F be a complex gauge-invariant cylinder observable of the ordinary probability Wilson field, of finite time support in the future of the time-zero slice. Begin with bounded F. In spatial direction i suppose it is supported in a closed slab of w_i lattice steps, including tangential boundary links but no crossing beyond the slab. Use 1≤w_i<n/2, enlarging a flat support by one step if needed. No parity of F under reflection is required. Let U_i translate by one step, P_i(k) project on character k in Z/n, and let D_i=U_i^h−I with h positive integer. All norms in the next estimate are **Euclidean probability** L² norms, first on any ordinary temporal circle large enough to fit the cylinder. Then

    ||P_i(k) D_i F||² ≤ (8w_i+8h)/n ||F||².                     (MP29.1)

Proof. Write c(j)=E[conj(F) U_i^j F], v=c(0), w=w_i. Always |c(j)|≤v. Read i as transfer time with positive transfer T and partition Z=Tr T^n. Insert F into the w-step slab to obtain kernel A, including half tangential weights at the ends. In a real orthonormal eigenbasis of T with eigenvalues r_b≥0, disjoint interiors give

    c(j)=Z^−1 Σ_{b,d} conj(A_bd) A_db r_d^(j−w) r_b^(n−j−w),
                  w≤j≤n−w.

For zero powers take 0^0=1. The appearance of two different matrix entries matters. At either endpoint the sum of absolute coefficients, including the powers and division by Z, is ≤v. Indeed Cauchy reduces it to the two sums of squared entries with weight r_b^(n−2w) or r_d^(n−2w). These are Tr(A A* T^(n−2w))/Z and Tr(A* A T^(n−2w))/Z. They are the two reflected adjacent slab pairings, bounded by v by ordinary probabilistic Cauchy and reflection invariance. Haar inversion of reversed links is understood. The insertion formula uses actual transfer composition on the raw slice, including kernel zero modes.

Each scalar power sequence on the disjoint interval is monotone (or identically zero), so the total variation there is ≤2v by the endpoint sums. For nonzero character ζ=exp(2πik/n), summation by parts bounds the corresponding interval sum in absolute value by 4v/|1−ζ|. The remaining ≤2w terms cost ≤2wv. Multiply by |1−ζ^h|²/n. Use |1−ζ^h|≤min(2,h|1−ζ|) to get MP29.1. The zero character is killed exactly. Truncation extends this to L² cylinders.

Apply this successively to any subset I of axes: translation, difference and projection in a perpendicular axis do not enlarge the current direction's width. The same probability norm is used throughout. Take the original time period to infinity first by the positive compact transfer at fixed cutoff. Let V(F) be the vacuum Hilbert vector given by conditional expectation of the future observable given the slice at zero, in the true Perron law. This contraction intertwines translations. Write Π_k for the joint momentum projection on I. Thus

    ||Π_k V(∏_{i∈I} D_i F)||²
        ≤ E|F|² ∏_{i∈I} [8(w_i+h_i)/n].                        (MP29.2)

This is uniform in β. No cluster decay assumption, no rate of convergence of finite-volume correlation functions, and no comparison of independently normalized spatial replicas is used. It also bounds projections of the resulting vector onto the flat-neutral subspace of the ordinary vacuum Hilbert space since that projection commutes with translations. We have not applied a rotated-transfer proof directly to a neutral thermal ensemble.

## 2. What is enough on a growing box

Set L=na in fixed reference units, R the true ordinary transfer divided by its top (or its flat-neutral restriction for projected vectors), H=−log R/a on positive spectrum. Let F vary with cutoff and h_i a→fixed positive displacements. Write V_D for the vector in MP29.2. For any E≥0 and integer u≥2,

    ||1_[0,E](H) V_D||² ≤ E_prob|F|² ∏_{i∈I} [8(w_i+h_i)/n]
                            · exp(au E) Tr R^u .                 (MP29.3)

Indeed each momentum occupied by the low subspace costs at least one orthogonal eigenvector commuting with these projections, each contributing ≥exp(−au E) to the trace. Summing the maximum allowed point mass proves the bound. The trace may even be restricted to momenta nonzero in all the chosen coordinates. An arbitrary set of d low modes can be used if its span is translation invariant, replacing the last two factors by d.

Consequently take L→∞, a→0 on a matched sequence, with au≤C log L+o(log L), C>0. Suppose

    Tr R^u ≤ L^(κ+o(1)),      κ<3.                              (MP29.4)

For full three-direction differences with w_i a bounded and E_prob|F|²≤L^(ν+o(1)), the squared low weight tends to zero whenever CE<3−κ−ν. The same holds for any I replacing 3 by |I|. For example a subpower bound on log-period heat permits every E<3/C for bounded raw norms. At a fixed positive period the same subcubic bound would kill **every finite energy** in the fully differenced local family. Thus a family with a nonzero limiting threefold difference forces at least order L³ heat at fixed period if its raw norms stay bounded. This cautions against scaling a successful small-box entropy criterion unchanged into infinite volume.

Here are explicit sufficient **additional** premises to interpret the first conclusion as a continuum spectral bound. Require a nontrivial separable positive-energy relativistic reconstruction, strongly continuous spatial translations and rotations and unitary boosts acting covariantly on energy-momentum. Require a dense family of limits of such F vectors with common ν<3−κ, including convergence of translated positive-time Gram functions for each finite set of fixed spatial translates and times, along the very sequence with (MP29.4). Moment convergence at positive integer reference times suffices for passage on finite energies: map energy to y=exp(−energy) in [0,1], weight the spectral measures by y and approximate continuous functions by polynomials. Time rounding by o(1) at a fixed positive time is harmless with a bounded slightly earlier Laplace transform. This requires actual convergence or bounds for the indicated Gram functions, not just cutoff existence.

For every E below (3−κ−ν)/C the limiting projection below E annihilates all the threefold differences. Use countably many rational displacements and density. The joint spatial momentum support of the resulting low subspace is confined to the union of the three coordinate planes. By rotation invariance it is confined to their intersection over rotations, namely zero (a countable dense subgroup suffices). There is no positive energy on that axis: a nonzero vector there with strictly positive energy would, under boosts of distinct rapidity in one direction, yield uncountably many orthogonal vectors on distinct energy-momentum rays excluding the origin. Separability forbids this. This leaves the energy-zero subspace. **Uniqueness must still be supplied**, for example by spatial ergodicity giving a single spatial invariant vector in the reconstructed representation. The argument does not supply it. No extension from the projected to a larger physical sector is automatic.

## 3. Concrete independent-replica test and limitations

Take even u≥4 and the two complete circles of [L29](lift29.md) on this very box. The bounded observable p=E sech(log W) satisfies p=Tr R^(2u)/(Tr R^u)^2 ≤ 1/Tr R^u. A **polynomial** lower bound p≥L^(−κ−o(1)) suffices for MP29.4. This does not require a uniform lower-tail bound at zero on the whole large box. For independent pairs the variance of the bounded sample mean is ≤p/m for m pairs. Relative error ε at failure probability δ thus costs at most ceil(1/(p₀ ε²δ)) independent pairs given a prior p≥p₀, with two complete circles each. Computing fully marginalized W remains a separate cost. Reusing translates of one circle gives no such sampling guarantee. The packing bound uses a product of three compatible projections on one true probability space. The shared period and paid norm are the elements carried over from the two distinct reading records in [MA29](marks29.md). No adelic or automorphic hypothesis is assumed.

A control uses one-particle lattice momenta 2πj/L with energies √(m²+|2πj/L|²), j∈Z³ and a separate vacuum. At m=0 omit j=0. For t=C log L the cube |j_i|≤L/(12t) alone has order (L/t)³ terms, each ≥exp(−1) in the massless case. Thus no κ<3 works. For m>0 the same cube gives ≥const (L/t)³ exp(−tm). Conversely the range |p|≤2m contributes O_m(L³ exp(−tm)) and outside it √(m²+|p|²)≥m+|p|/2. Summing three geometric series bounds the total excited trace by O_m(L³ exp(−tm)) for t≥1. This tests the 3−Cm exponent when positive. Tensoring a separate two-level system with energy L^(−2) and trivial spatial action costs at most a factor two in heat, illustrating why uniqueness cannot be dropped. These controls are not Wilson realizations.

Scope search on main, the followup notes and open PRs for momentum/logarithmic heat and the Wilson reflection positivity literature, including the title “Osterwalder-Schrader positivity for the Wilson action”. See [S18.2](coarse18.md) for earlier one-slab symmetric marked Fourier sums. Here the insertion may be nonsymmetric and the width grows in lattice units. The proof uses only ordinary Wilson transfer positivity, as constructed in PT20 without bits. No novelty claim. Next bound p from below at a logarithmic physical period with κ<3, preserving raw local norm control under matching, or exhibit a specific flow or extended mode violating one of these estimates.

## 4. Removing coincident-point variance by alternating reflection axes

A stronger form avoids the raw variance in MP29.2–3. This matters for renormalized local insertions. First work on a finite ordinary circle with even time period sufficiently long, and choose positive integer buffers b_i with w_i+2b_i<n/2. In addition to the time-zero reflection form Q₀(F)=E[(θ₀ conj F) F], take the two analogous site reflection forms Q_{i,±} with reflecting planes b_i steps beyond the left or right edge of F's original support interval along i. Here θ acts by reflecting fields with link inversion where appropriate. The widths ensure each support lies in a single reflection half. All these forms are positive by conditioning at the two cuts for even periods, or by the positive Wilson crossing at the opposite bond for odd periods (see below). Write B(F) for their maximum. Then

    ||Π_k V_D||² ≤ B(F) ∏_{i∈I} [8(w_i+2b_i+h_i)/n] .            (MP29.5)

In this formula use the infinite-original-time limits of the finitely many forms. No β-uniform Euclidean contact variance is needed.

Here are details of induction, since simply replacing the raw norm by the time norm in the original Cauchy step is not justified. For an axis i to be processed and any current form Q_j with j perpendicular to i, use c(j')=E[(θ_j conj F) U_i^j' F]. Positivity and invariance under the transverse translation give |c(j')|≤Q_j(F). For odd period along the reflecting axis, the two halves share a site cut and are joined by a single crossing at the other end. The common tangential boundary weight is nonnegative, and integrating each half with its observable gives a quadratic form in the remaining end fields against the PSD Wilson crossing C of PT20 without bits. This proves the same reflection Cauchy inequality.

On the reduced interval w_i+2b_i≤j'≤n−w_i−2b_i the two matrix entries in §1 now come from θ_j F and F. To check the left endpoint put m=2b_i, l=n−2w_i−m. For A the insertion of F, the two squared sums are

    Σ_{p,q} |A_pq|² r_q^m r_p^l / Z = Tr(A T^m A* T^l)/Z,
    Σ_{p,q} |A_pq|² r_p^m r_q^l / Z = Tr(A T^l A* T^m)/Z.

These are exactly the pairings with reflection in the right or left i-plane, with the translated reflected slab separated by m steps across the smaller gap. The corresponding pairings for θ_j F equal the same ones by reflection symmetry and commutation of the two distinct reflections. The other endpoint just interchanges m and l. Hence Cauchy bounds both absolute endpoint sums by max Q_{i,±}(F). The monotone variation proof therefore bounds Q_j(P_i D_i F) by 8(w_i+2b_i+h_i)/n times the maximum over Q_j and Q_{i,±} on F.

Now apply that inequality to the **last** projected axis, keeping the earlier projections and differences inside F. They preserve the support in every unused direction. Each resulting form is along an axis distinct from all earlier projections, so the inequality applies recursively to every term in the maximum. This proves the product at finite period for Q₀. Pass to infinite time at fixed cutoff. Conditional independence of past and future given the slice then identifies Q₀ with the squared norm of V. Finite-cutoff L² insertions follow by truncation (for the limit one can assume bounded cylinders at each cutoff, with bounds depending arbitrarily on cutoff).

Thus in §2 one may replace the raw growth assumption by B(F)≤L^(ν+o(1)) with bounded physical buffers. In particular finite matching of the reflected two-point functions at fixed **positive** physical separations in the four directions suffices with ν=0, provided the chosen smears have the prescribed local supports. The time placement must also admit the stated reflected limit. This does not establish such matching. The estimate only uses the auxiliary spatial norms on the ordinary positive measure, even if the final vector is projected.
