# CH29. Neutral bands, charged multiplicities and a flat-orbit lower bound

16 December 2026 UTC. Same-lineage OpenAI working derivation on the supplied isotropic Wilson SU(2) model. The question is whether a whole neutral band forces multiple charged states in **one** copy, and whether the real separation in [AR28](arithmetic28.md) survives the neutral projection. Both have affirmative answers in the regimes specified below. [Finite checks](charge29.py) do not constitute an independent check.

Use n≥5, N=n³, β>0, product probability Haar on the 3N spatial links, the raw temporal-gauge transfer T=MKM, K(x,y)=exp(−β‖x−y‖²/2) on the product of unit quaternion spheres, M=exp(−βV/2), and V the sum of 1−Re U over spatial faces, Re the scalar quaternion part. Let λ be the full Perron eigenvalue, R=T/λ, L=I−R. As in AR28, R is PSD, the top vector is vertex invariant and flat neutral, and restricting to vertex invariants gives the ordinary transfer. The three flat flips give eight characters. Let N₀(t) and N_c(t) count eigenvalues of L at most t in the neutral sector and the sum of the seven charged sectors respectively, with multiplicities, including the vacuum in N₀. Defect thresholds below one give finite counts.

## 1. An isometry, with unit coefficient on the input defect

Set w=((1+4/β)^n−1)/4 and

    A = 7w + 9w² + 3w³.

Then for 0≤ε and ε+A<1,

    N_c(ε+A) ≥ N₀(ε).                                           (CH29.1)

The same bound holds from any one fixed character into its seven complements. It improves the threshold of [AR28B](arithmetic28-band.md) in both terms. This step allows any bounded strictly positive spatial weight with the two symmetries.

At a common vertex write the three straight winding holonomies as a_i+v_i with v_i imaginary. Put b_i=|v_i|², d_ij=v_i·v_j, c_ij=|v_i×v_j|². Use the seven polynomials F=(a_i, 2d_ij/√3, det[v₁,v₂,v₃]) with indices i, i<j and 123 respectively. They have distinct nontrivial flat characters and are vertex invariant. The squared norm S is at least one by the determinant estimate of AR28.1. Indeed, for u=Σ d_ij²<3/4 the squared determinant is at least 1−Σa_i²−u−2(u/3)^(3/2)≥1−Σa_i²−4u/3, and u≥3/4 suffices by itself.

Write U=F/√S and Jf=Σ_I U_I f. For f in one fixed character the summands have distinct characters, orthogonal both in norm and in the L form. Thus J is isometric there and

    ⟨Jf,L Jf⟩−⟨f,Lf⟩
     = (1/2) ∫ R(x,y) Re[f(x)* f(y)] ‖U(x)−U(y)‖² dx dy
     ≤ (1/2) ∫ R(x,y) |f(x)| |f(y)| ‖F(x)−F(y)‖² dx dy.

Here the raw kernel is pointwise positive. First take absolute values of the input, **then** use ‖F(x)−F(y)‖²=(√S(x)−√S(y))²+√(S(x)S(y))‖U(x)−U(y)‖². Thus only the polynomial F has to be differentiated. For the last integral, AR28.1's Gram identity applied with M|f| at both ends, followed by the full-space norm bound ‖R‖=1 on each derivative product, gives an upper bound of

    (1/2) ∫ |f(x)|² D_F(x) dx,
    D_F = Σ_{α≠0} β^(−|α|) ‖∂^α F‖²/α!.

Use the ambient polynomial extensions multilinear in the original links. For a winding chain differentiated on any r≥1 specified links, the outer products of its quaternion derivatives summed over coordinate directions give 4^(r−1) I₄. Fix all but one differentiated coordinate direction and the last produces an orthonormal quaternion basis by unit multiplication. Summing the nonempty subsets with β weights gives w I₄. The chains have disjoint links. Since the marks are separately linear in each chain used, each differentiated chain contracts one such matrix against its coefficient tensor. In particular

    D_F = 3w + (4/3)[2w Σ b_i + 9w²]
              + w Σ c_ij + 2w² Σ b_i + 6w³ ≤ 2A.                 (CH29.2)

For the determinant the one-chain contractions are the squared cross products, the two-chain contractions are twice the squared remaining vector lengths, and the full contraction counts the six nonzero entries of the alternating tensor. Thus J*LJ≤L+A on the given character. Min–max proves (CH29.1). The estimate 9/8 in AR28B concerns an unnormalized multiplier. Its sharp two-point control does not apply to this isometry.

For k independent copies with transfer R^⊗k and a neutral input band of dimension d=N₀(ε), the direct sum of that band and its J-image is orthogonal also in the transfer form. In each of exactly j slots choose the image, in the rest the original. The compressed tensor transfer on their orthogonal sum is bounded below by (1−ε)^(k−j)(1−ε−A)^j and the dimension is binom(k,j)d^k. This follows by tensoring the two positive compressions and using the vanishing cross blocks. Counts at smaller activation numbers may be added at this common threshold. These are k independent systems. The next bound instead gains multiplicity inside the original transfer.

## 2. A spatial-action estimate uniform over the neutral band

For β≥1 put

    B_β = [√(2/π) β^(−3/2)]^(3N),
    C = 15/2 + 3 log(8√(6π)).

The raw norm satisfies

    exp(−CN) B_β ≤ λ ≤ ‖K‖ ≤ B_β.                              (CH29.3)

Indeed a single Haar chord radius r about a fixed unit quaternion has density (2/π)r²√(1−r²/4) on [0,2] by polar coordinates. Integrate the Gaussian using the upper bound with the square root removed and radius extended to infinity. For the lower bound take the tube of radius ρ=1/(2√β) about any flat field's vertex-gauge orbit, in maximum link chord distance. All fields there have V≤3N·8ρ², since each plaquette is at chord distance ≤4ρ from identity. Hence every M there is ≥exp(−3N). For x in the tube, the entire radius-ρ product ball about a closest orbit point stays in the tube and has K(x,y)≥exp(−3N/2). Its probability is at least [√3 ρ³/(3π)]^(3N), by integrating the density up to ρ≤1. Testing on the normalized indicator gives the lower bound, in fact for each such tube separately. Using closed tubes avoids endpoint issues.

For every unit vector f in a spectral band R≥1−ε>0, write f=R h with ‖h‖≤1/(1−ε). Thus ‖exp(βV/2) f‖≤exp(CN)/(1−ε) by cancellation of the outer M, even for a signed or complex input. Jensen gives

    ∫ V |f|² ≤ B(ε) := 2[CN−log(1−ε)]/β.                       (CH29.4)

For each basepoint z and pair i<j, the winding commutator A_i A_j A_i^(-1) A_j^(-1) bounds a lifted n by n square. Its chord distance to identity equals 2√c_ij(z) by quaternion multiplication. This distance is at most the sum of the face chord distances over that plane. One can glue unit faces a row at a time, canceling common edges and using conjugation invariance and the triangle inequality for chord distance. This works on the lifted grid before periodic identifications. Cauchy–Schwarz gives c_ij(z)≤(n²/2) Σ_plane(1−Re U). Each face occurs for n² choices of basepoint in its plane. Consequently

    2 average_z Σ_{i<j} c_ij(z) ≤ n V.                          (CH29.5)

The factor n on V in this deterministic estimate is sharp. Take constant links exp(t i), exp(t j), 1 along the three axes, with i,j orthogonal imaginary unit quaternions. Then V=2n³ sin⁴(t) and the left side of (CH29.5) is 2 sin⁴(nt), whose ratio to nV tends to one as t→0 at fixed n. This sharpness concerns the configuration inequality alone.

## 3. Multiplicity inside a single copy

Put r=1+4w and D=[3(r−1)+3(r²−1)+(r³−1)]/8. For β≥1 and 0≤ε<δ<1,

    N_c(δ) ≥ N₀(ε) [(1−ε/δ)(3−n B(ε)) − D/δ].                 (CH29.6)

For example, if n⁴/β→0 then eventually N_c(2D)≥3 by taking ε=0 and using integrality, where D=6n/β+O((n/β)²). More generally if also (ε+n/β)/δ→0 the bound gives at least (3−o(1)) times the neutral count. It does not place three levels in each charge.

Take all seven oriented winding-word traces G_{I,σ,z} of AR28.1, real scalar parts in increasing direction order, with independent inversion signs σ. For each nonempty I use the **average** of squares over signs and basepoints. At any given basepoint let x_i=a_i². The sum over the seven I of the orientation-averaged squares is

    Σ x_i + Σ_{i<j}(x_i x_j + d_ij²)
       + x₁x₂x₃ + Σ_{i<j} x_k d_ij² + det[v₁,v₂,v₃]²
      = 3 + 4x₁x₂x₃ − Σ_{i<j}(1+x_k)c_ij + det[v₁,v₂,v₃]²
      ≥ 3 − 2 Σ_{i<j} c_ij,                                    (CH29.7)

where k is the missing index in each pair. Expand the quaternion scalar part in sign characters, use their orthogonality, and substitute d_ij²=(1−x_i)(1−x_j)−c_ij. In particular the coefficient three comes from a commuting-triple bound with a paid commutator error.

Let P be the neutral input-band projection, d=Tr P, and H=Σ_I average_{σ,z} G P G, writing G also for multiplication. On each flat character this is an average of positive contractions because |G|≤1. The seven blocks are mutually orthogonal, so 0≤H≤I on charged space. Equations (CH29.4–7) yield q=Tr H≥(3−nB(ε))d. This contraction argument permits many words in a given character without counting them as independent levels.

For a unit input eigenvector f of defect t≤ε, the excess ⟨Gf,L Gf⟩−t‖Gf‖² equals the same half integral as in §1 with (G(x)−G(y))². Taking absolute values and applying the Gram estimate bounds it by (r^|I|−1)/8, since the word has n|I| distinct links. Sum over the input eigenbasis, and average and sum as in H, obtaining Tr(LH)≤ε q + Dd. At most Tr(LH)/δ of the trace of H lies above δ, and its remaining trace cannot exceed the rank there by H≤I. This proves (CH29.6).

## 4. Many bounded lattice energies in every charge

Here assume β≥4n²(1+10√N)². Set

    h=n(1+10√N)/√β,    J=(1+floor(1/(2h)))³,    b=exp(−CN)/2.

Every one of the eight characters has at least J levels of R≥b. This claim is for the full λ normalization, including in charged sectors.

Choose each of three scalar traces independently from the grid 1/4+jh in [1/4,3/4]. For a triple t take constant links exp(u arccos(t_i)/n) along axis i, with a common quaternion unit u for the imaginary direction. They commute, giving a flat representative with the prescribed winding scalar traces. Take all eight flat images and the radius-ρ gauge-orbit tubes of §2 for each. Two distinct signed triples differ by ≥h in some winding scalar trace, since h≤1/2. Such a trace is n-Lipschitz for maximum link distance by telescoping. Therefore distinct tubes are separated in that distance by ≥h/n−2ρ=10√(N/β).

On the span of the 8J normalized indicators every diagonal form is ≥exp(−CN) B_β by §2. To control the cross terms, restrict the raw kernel to pairs in distinct tubes, zero elsewhere. Its row integrals are bounded by

    exp(−25N) ∫ exp(−β‖x−y‖²/4) dy
      ≤ exp(−25N) 2^(9N/2) B_β ≤ exp(−CN) B_β / 2.

The same bound holds on columns, hence on the operator norm by Cauchy–Schwarz. It pays for **all** cross terms at once. The compressed R is thus ≥bI. Each group of eight tubes is permuted regularly by the flat flips, so its span contributes exactly one dimension in each character. Restrict the trial space to any character and use min–max.

For fixed n and P=2s≥4 the trace M_P of R^P in either the ordinary or neutral space is ≥J b^P. For eigenvalues p_i of R^P/M_P we have Σp_i=1 and max p_i≤1/(J b^P). The permutation identity of [AL27](alpoge27.md) or [W28.9](wedge28.md) gives

    g_m=e_m(p)/h_m(p) ≥ max(0,1−z) exp(−z),
    z=binom(m,2)/(J b^P).                                      (CH29.8)

Indeed m!e_m is the no-collision probability for m draws from p. Each length-l permutation cycle costs at most (J b^P)^(1−l), so insertion into successive permutations gives m!h_m≤∏_{j=0}^{m−1}(1+j/(J b^P))≤exp(z). Thus g_m→1 as β→∞ for fixed n,s and m=o(β^(3/4)), in particular every fixed m. This is a trace growth result. The constant b deteriorates exponentially in N and is far below one.

For the two rational couplings of AR28.4 this strengthens the real separation to 0 versus 1 in **both** projection conventions for every fixed m in its valuation range. At β₋→0 the projected kernel tends uniformly to the constant kernel, so the fixed cycle traces tend to one, e_m→0 for m≥2 and h_m→1. At β₊→∞ use (CH29.8). The common polynomial truncation transfers both limits by the pointwise comparison of AR28.4 for smη→0. No change to the finite-place proof or clearing budgets is needed. A finite list of these m,s can share the same truncation. The polynomial comparison uses the gauge-projected transfer on both sides and, in the neutral case, also the common flat projection.

## Scope and checks

Read the R27 handoff and gap part, [AR28](arithmetic28.md), [AR28B](arithmetic28-band.md), [AL28](alpoge28.md) on positive contractions for multiple outputs, and [W28](wedge28.md) on short-period trace lower bounds. Source context and earlier winding search as in AR28. The local arguments use only the stated elementary kernel and character facts and the cited derivations, with no arithmetic-tensor or theta-lift theorem assumed. The numerical control checks signs, the derivative contraction, a signed form, the cost of dropping the commutator, its sharp periodic-lattice bound, the tube constants and a finite sector decomposition. No novelty or independent verification claim. These are upper bounds on lattice energies at fixed cutoff. The volume and coupling conditions give no positive lower edge, matched continuum theory or conclusion for general groups.
