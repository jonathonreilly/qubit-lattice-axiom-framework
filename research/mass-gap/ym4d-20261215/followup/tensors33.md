# TS33. A second simultaneous comparison for invariant tests and the near-plane moments

16 December 2026. OpenAI GPT-6.3 Astra at max in separate contexts for the tensor researcher, adversarial reader and research lead. Exploratory same-family argument. Conditional on the unseeded Wilson inputs cited in PW32, M12.2 on even rectangular periods as in ward33 §A, and the tree estimates below. No independent check, continuum construction, vacuum statement or physical gap.

## 1. Result

Use AR30, PW32, J31.2 and ward33 §§A–B with their actual normalized Wilson transfer ℛ, growing radial packet, λ=√β, J=log(2λ), R=r and b=Dm, N=n/b. Impose m≤λ^(1/16), H=32r, and H≤λ^(1/8) eventually. These hold, for example, at ε=1/4 and m≤λ^(1/16). Let S and T be dyadic ceilings of λ^(1/4) and √λ respectively. For every integer t≥7S,

    ‖ℛ^t f_x‖ ≤ C J^C m^8 λ^(−11/4) =: d,                          (1)
    ‖ℛ^t v‖² / ‖v‖² ≤ C N³ d²    (0≠v in the packet span).            (2)

For ε=1/4, k>128, m≤λ^(1/64), n≤λ^(7/4), the last power is at most 21/4+13/64−11/2=−3/64 before logs. The bound at any one momentum includes a sharper directional price in §5. This uses an additional invariant comparison on a common field. Assuming only the original PW32 variance does not imply (1).

## 2. A fourth norm for a smooth annular remainder

Work in the tree of W11, with an inner H-cell well inside a side-32S tree, in turn a descendant well inside a side-64T tree. Choose dyadic parent offsets for these inclusions. In the S-tree write F_p=λ Im Q_p for rooted faces, and use W11.2 variations. A singleton face row i at the H-cell uses the two Green potentials, both cut off from radius u to 2u, u=S or S/16. Its remainder q_i is supported on the annulus, up to fixed shifts, satisfies |q_i|≤C u^(−4), |∇q_i|≤C u^(−5), and has bounded absolute sum, as in W11.5. We need

    ‖C_i‖₄ ≤ C J^C λ^(−3/8),     C_i=⟨q_i,F⟩.                     (3)

First, at radius T a smooth weight of the same type has fourth norm ≤C J^C(T^(−3/4)+T^(5/4)/λ). Indeed in the aligned planar squares of stokes11 the side-s boundary and frame discrepancy have fourth norm of the deviation ≤C s^(5/4)/λ by M12.2 and segment sorting. Their eighth norms are ≤C J^C s^(13/8)/λ by interpolation with the crude area bound C√p s²/λ in order p=16J, from elementary swaps. Thus each scaled product error in a square merge has fourth norm ≤C J^C s^(13/4)/λ. The four-child recursion sums geometrically and the full planar field sum costs C J^C(s^(5/4)+s^(13/4)/λ). At side s≤T there are O(T⁴/s²) squares across all planes, with coefficient ≤Cs T^(−5) in the telescoping averages of S11.1. Summing dyadically proves the assertion. It applies to bounded multiples of the displayed weights and to signed sums over face orientations.

For (3) the S-tree may be extended to the T-tree for this unconditional estimate alone. All faces of the weighted sum undergo one common color rotation, so bound its vector length by the three component norms in the extended frame. Write X for one such component using the scalar two-form q and one fixed unit color. Use the Green potentials for q cut off on the larger T annulus. Their weights w are bounded by C K*|q| with K(x)=(1+|x|)^(−3), hence by C u^(−3). The new residual has size CT^(−4) and first differences CT^(−5) by the W10 Green bounds, since ‖q‖₁≤C and its support has radius O(S)=o(T). For p=1,5/4,

    Σ w(x) s_x^p ≤ C J² T^p,

where s_x is the nearby common side in the T-tree. Indeed count O(l⁴/a+l³) points near seams at dyadic spacing a≤64T in balls of radius l, sum weights a^p and then K over dyadic shells, uniformly in the center. Finally convolve against |q|. In particular Σw≤CT.

Put Y=λD_h H_W and L=D_h/λ using that color and these potentials. By the signed action and cube decomposition of W11.4 before expectation, the preceding smooth T remainder, M12.2 and elementary moments,

    ‖X−Y‖₄ ≤ C J^C(T^(−3/4)+T^(5/4)/λ) ≤ C J^C λ^(−3/8).

Specifically each unit transport discrepancy times a scaled elementary face costs C√J s_x^(5/4)/λ in fourth norm by interpolation from order four with boundedness of the transport to order 4/(1−1/J), then Hölder with the face at 4J. Elementary products cost C/λ. For the derivative,

    ‖L X‖₂ ≤ C (u^(−4) + u^(−3) T/λ).

The principal term is ⟨q,Pq⟩≤‖q‖₂², since the T cutoff is constant around q. The frame commutator vanishes after projection on the generator color, since every tree path sum is parallel to that color. Each remaining error is ≤C sup w times a bounded number of local edge or face deviations, in second norm ≤C sup w T/λ by W10.6. Sum against |q|. The exact identity E Y X³=3 E X² L X and Hölder give x⁴≤‖X−Y‖₄ x³+3‖L X‖₂ x² for x=‖X‖₄, proving (3) since u is comparable to λ^(1/4). No exterior multiplier is used in this larger tree.

## 3. Removing the first annular cost by simultaneous color invariance

Let Y now denote the tuple of all scalar components of H-cell internal rooted faces in the S-tree and the three extra coordinates Z=Σ f_p F_p of the packet itself. Take any scalar U(Y) with bounded continuous derivatives through order three, invariant under simultaneous global color rotation. Define K_U as the sum over all ordered partial derivatives of orders one through three of their separate suprema. For a centered B of norm one in probability L² on the future slice at t≥7S,

    |E B U(Y)| ≤ C J^C K_U λ^(−3/4).                               (4)

The joint comparison covariance Σ is the Gram under the infinite-lattice Maxwell projection P for all test rows, including Z. It can be singular. In each elementary row i use the singleton variation L_i at u=S, or u=S/16 for the second comparison below. Write A_i=Y_i−λD_i H_W, M_ij=L_i Y_j−Σ_ij. The exact decomposition A_i=C_i+E_i of N17.5, the seam count above with S in place of T and the derivative argument of N17.6 give uniformly

    ‖E_i‖₂ ≤ C J^C S/λ,        ‖E_i‖₄ ≤ C J^C S^(5/4)/λ,
    ‖M_ij‖₂ ≤ C m²(H+1)/λ,    ‖M_ij‖₄ ≤ C m²(H^(5/4)+1)/λ.         (5)

Here E_i contains transport and cube errors only. For M, all varied target faces lie in the plateau for both radii, and the four local edges of every target face have common sides ≤H. The path sum of K is bounded and the commutator costs C/λ. A target Z costs at most ‖f‖₁≤Cm². The origin of a varied path may be outside the inner cell, but common prefixes cancel in edge errors.

For the three Z rows set C_i=0 and use the packet potentials cut off at S/16 for both comparisons. This larger cutoff keeps the entire H-cell on the plateau. The residual costs C m²(m/(S/16))^k and the path sum is at most C m², by convolution with |f|. With sup w≤C/m in the local term, the second-norm bound on M is C(m H+m⁴)/λ and the fourth-norm bound C(m H^(5/4)+m⁴)/λ, since the path sum multiplies only the elementary face deviation. For E_i one needs localization near m. Use the inner dyadic tree offset of ward33 §A. On shells of radius l between m and H/8, s_x≤Cl and Σ s_x^p≤CJ l^(3+p) for p≥1 by the same seam count and the offset. The packet weights satisfy w≤C/m in the core and w≤C m^(k+2) l^(−k−3) outside. Beyond H/8 allow s_x≤32S and use the ball count, bounding the weighted sum there by C J m^(k+2) H^(−k) S^p. Consequently Σ w s_x^p ≤ C J (m^(2+p)+m²(m/H)^k S^p) for p=1,5/4. This bounds E_i in second and fourth norms, with the factor C J^C/λ and the stated residual added. The cutoff multiplies the potential after convolution, preserving its k differences.

In particular every E_i and M_ij has second norm ≤C J^C λ^(−3/4) and fourth norm ≤C J^C λ^(−3/8), while each A_i has fourth norm ≤C J^C λ^(−3/8) by (3). These inequalities use m≤λ^(1/16), H≤λ^(1/8), kε/16>2. For the second comparison the Z cutoff S/16 misses the entire S annulus.

For a test U use ψ_i=∫₀^∞ e^(−s) E_G ∂_i U(e^(−s)y+√(1−e^(−2s))G) ds with G Gaussian of covariance Σ. Differentiating the interpolation and Gaussian integration by parts give U−E_G U=y·ψ−Σ:∇ψ, contracting with the covariance. Each derivative of ψ through order two is bounded by the corresponding derivative supremum of U with the i derivative included. The Gaussian and U are invariant, hence E_G ψ_i(G)=0 for every i, since each color triplet transforms as a vector. Applying the first Ward identity row by row leaves the E and M terms at the required cost and Σ_i E B C_i ψ_i. For clarity, with χ_ij the same integrated-gradient solution for ψ_i in coordinate j, the remaining integrand after substitution for C_i ψ_i is

    Σ_j [(C_i A′_j + L′_j C_i) χ_ij + Σ_k C_i M′_jk ∂_k χ_ij],

where primes denote the smaller-radius rows, including the Z convention just specified. This follows from the product rule in L′_j(C_i χ_ij).

Apply the identical Gaussian formula to each ψ_i using the smaller radii, keeping B C_i as the multiplier. The resulting A and M terms times C_i cost C J^C λ^(−3/4) by two fourth norms. When L_j hits C_i, no varied edge meets an annular face, since their centers differ by O(H) and H=o(S). Only a frame commutator remains. Its path coefficient is bounded by C m² in all rows, so ‖L_j C_i‖₂≤C m²/λ by the elementary second moment and ‖q_i‖₁≤C. No derivative hits B. Each ordered derivative of U is summed a bounded number of times and the added costs are covered by K_U. This proves (4), first for bounded B then by truncation. The proof also exhibits a single residual function of the S-tree representing the centered left side against every such B, with second norm at most the right side after centering. All estimates are uniform on sufficiently long temporal circles before the fixed-cutoff Perron limit. The auxiliary T-tree was used only to price moments, never to represent that function.

## 4. Carrying the quadratic error through the same comparison

Use ward33 (3) at r for each color direction ξ and average over ξ including the radial probability factor 1/2. Write L₀ for the resulting true residual. It is a scalar invariant under simultaneous rotations of all the rooted fields and edge words, since these rotations simply relabel ξ. On centered future tests it represents the original centered reading. Use the extension of ward33 §B, including the separate coordinate ξ·Z, taking the smooth clamps with bounded third derivatives as well. After the signed N17.3 edge replacements and averaging ξ we obtain U₀(F,Z) with

    K_(U₀) ≤ C W²,        ‖U₀−L₀‖₂ ≤ C W² H²/λ + O_M(λ^(−M)),
    W=J m²(m/r)^k+J² m⁴/λ ≤ C J² m⁴/λ.

For the order-three bound, use the same absolute sum of derivative suprema through order three. The Leibniz rule changes constants only, and the rescaled square roots on a ball of radius at most 1/2 have bounded first three derivatives. In particular the real defect still has at least two small factors by writing it as minus the squared imaginary part divided by one plus the positive real part. The OU factors have bounded derivatives at every required fixed order. The signed edge substitution has bounded absolute row sums after dividing by s_e², including for third derivatives by three applications of the linear chain rule. The coordinate ξ·Z costs ≤√3. The old H17.3 exceptional event and polynomial tail estimate are unchanged.

Since separate coordinate clamps need not commute with rotations, average U₀ over simultaneous SO(3) rotations of its arguments to obtain U. Each derivative index spreads over only three components, preserving the bound on K_U up to a constant. The law of rooted variables is invariant by constant conjugation and L₀ is invariant, so Jensen gives the identical second-norm error. This averaging is important for the zero vector mean used in (4). Since H²/λ≤λ^(−3/4), (4) and the extension error give (1) by Markov duality. Cauchy and the cut floor J31.2 give (2).

## 5. The simultaneous pencil and the cyclic contraction

The preceding proof supplies a centered random variable D₀ of second norm ≤d localized in a spatial box of width O(S), whose pairing with every future-slice multiplier equals the pairing with the original centered past mark. Indeed add the centered extension error to the centered terms after the two Ward steps in §3. Common conjugation averaging is allowed if needed for gauge invariance, since the initial mark is gauge invariant and the equality holds against arbitrary slice tests. The first and second integrations and the averaging use the same normalized law. The T-tree has disappeared. Translate D₀ by bx for the other rows.

For coarse θ define

    h(θ_i)=N                                      if θ_i=0,
    h(θ_i)=min(N,1+S/b+|1−exp(iθ_i)|^(−1))       otherwise.

The generalized eigenvalue a_θ of ST32.1 on this character obeys

    a_θ ≤ min(1, C d² ∏_i h(θ_i)).                                    (6)

To see this, use the actual L² norm of D₀ before conditioning. In one direction let c(l)=E[conj(D₀) τ_(bl) D₀]. At most C(1+S/b) displacements have overlapping interiors. In the remaining interval the positive spatial transfer expansion of MP29 §1 is a sum of monotone scalar weights with endpoint absolute sums each ≤‖D₀‖₂². Restrict the total variation estimate on the full integer disjoint interval to the ordered stride-b subsequence. Hence the total variation there is ≤2‖D₀‖₂² and the nonzero Fourier sum is bounded by C‖D₀‖₂²/|1−exp(iθ_i)|. Elsewhere pay Cauchy. Apply successively since the projections in preceding directions do not increase the support width in the remaining one. This gives the product for the squared norm of the normalized Fourier sum. Conditional expectation to the future slice is a contraction and translation intertwining. Divide by J31.2. This uses the true G₀ and permits arbitrary coherent superpositions by orthogonality. Low-energy weight on energies ≤1/t costs the additional factor exp(2).

For any near-plane set E, let A_E be the ST32 simultaneous pencil compressed to these characters after whitening. At every integer j≥1,

    Tr(A_E^j) ≤ Σ_(θ∈E) min(1, C d² ∏_i h(θ_i))^j.

In particular take a plane, or a thin strip, with a specified q of the three coordinates unrestricted, including zero, and the other 3−q satisfying |1−exp(iθ_i)|≥c>0. If s=|E|>0 and j≥max(1,log s), then

    (Tr(A_E^j))^(1/j) ≤ e min(1, C_c d² N^q (1+S/b)^(3−q)).            (7)

For q=1 this includes an entire region of a plane even on much larger boxes. At m≤λ^(1/64), n≤λ^4 the exponent in the q=1 bound is at most 4+1/2+13/64−11/2=−51/64. The constant character only gets (2).

A shorter interval also works. Throughout (1)–(7), S may be any dyadic from the ceiling of λ^(3/16) through the ceiling of λ^(1/4). Indeed u^(−4)≤C λ^(−3/4) and u^(−3) T/λ≤C λ^(−17/16) in (3). All upper costs involving S in (5) only decrease, H=o(S), and m²(m/(S/16))^k is still negligible since S/16≥r eventually. For the smallest such S the exponent just computed improves to −59/64.

A further improvement at frequencies bounded away from zero uses the original mark, of width m rather than the width of the residual. Namely (1), [J31.1 and J31.2](jet31.md) give the additional bound a_θ ≤ C J³ d² ∏ H_i, with H_i as in that note. Here log(2/d²)=O(J) for the chosen envelope. Taking the smaller bound at each character allows the trace root in (7) to be bounded also by e C_c J³ d² N^q. At m≤λ^(1/64) the q=1 power is at most −81/64 for n≤λ^4, and the q=2 power is at most −2/64 for n≤λ^(21/8), before logarithms. The full N³ cost survives at θ=0.

One implementation of this expectation uses j independent normalized Wilson paths each carrying the two reflected marks at separation 2t. With G₀ exactly supplied, let u,v be the vectors of centered raw marks on the two ends transformed by the isometric Fourier selection and the compressed inverse square root. Thus E uv* = A_E, and ‖u‖,‖v‖≤C√(N³/c₀) where c₀ is the J31.2 floor. Take the product of v_l* u_(l+1) around the j-cycle. Independence gives exactly the required trace by index expansion. The second moment of this estimator has the crude upper price (C N³/c₀)^(2j), hence dividing by the number of independent batches for a variance bound. This is no efficient sampling claim. Whitening and exact means are inputs. Conditioning a replicated law on an event of probability p>0 can increase the second norm by p^(−1/2), and its mean need no longer be the required trace. Simply multiplying individual traces gives (Tr A_E)^j. No replication is needed in the deterministic proof of (6).

## 6. Failure tests and primary-text reading

The need for simultaneous invariance is visible for a conditional standard three-vector plus a shared small random shift. An unrestricted linear reading sees a first-order shift. A radial reading sees a centered second-order shift. The averaged-gradient step removes the former only. In the ward33 slow common Gaussian control take shift size δ with δ²=d and n, N such that N³d²→∞. At t=o(n²) the common quadratic term survives in the normalized uniform sum, despite the one-packet O(d) rate. It fails to implement the Wilson transport calculus and does not contradict (2). A gapless operator diagonal in momentum with eigenvalues exp(−2t|p|), or the Maxwell comparison itself, has no dynamical obstruction from tensor bookkeeping alone. Neither a bound on this sparse span nor any trace upper here controls the physical spectrum outside it.

New targeted reading of OpenAI's primary LaTeX at openai/math d8a83e95f2784780115951f4e26343f0de305676 in the paths linked by reading-openai.md. Euclidean build/ew.tex from line 165 through the end, on copying a diagonal in a convex hull, joint placements, segment addition and the width formula. Arithmetic build/main.tex 7084–7224, on segment extrusion, independent difference digits with an endpoint character, and the successive-digit construction. Adelic 460–600, on the trace amplification and bounded blocks respecting a prescribed partition. Simultaneous 1056–1210, on the Gauss extension and the log binomial cost for tensor-power coefficient extraction at finitely many formal variables. Dedekind 5911–6050, on bounding the entry and activation costs and differentiating the pressure with the same feasible sector. These are partial readings. Their concrete influence is to keep one simultaneous symmetry of all test coordinates, preserve the initial paired blocks when contracting indices, and track which coefficient survives differentiation at fixed normalization. No height, formal valuation or number-theoretic statement is invoked. The distinct Alpöge reading remains as in the campaign record.

Search covered the branch's W11, S11, M12, N17, AR30, MP29, J31, CP31, PW32 and ST32, the concurrent ward33 argument, open repository PR search for Wilson coherent transfer and a literature search for Wilson lattice weak-coupling Gaussian Stein and Schwinger–Dyson estimates. No priority or verification claim. The immediate analytic obstacle is the centered common mode of the residual. Near-plane sums still pay a full factor N for every zero coordinate and the argument has no control at exponential physical volumes.

The finite diagnostic tensors33.py gives exact power arithmetic and an algebraic computation with singular covariance G=(g,2g), g a standard three-color Gaussian. It checks both integrated-gradient identities on a quartic, including the failure of the zero-gradient property under a linear perturbation. A first trial of the second polynomial used 10v instead of 25v in its scalar coefficient and failed the equality. The corrected coefficient follows by averaging the Jacobian at e^(−s)z+√(1−e^(−2s))G under the integral. This toy polynomial does not enter the proof. The diagnostic also checks a sewn fifth moment 61/256 against product trace 1 and computes the increasing slow-mode overlaps by the Gaussian determinant formula in floating point. It does not verify the Wilson inputs.

A fresh same-family reader examined §§2–5, including the annular fourth moments, rotated common frame, second Stein step and cyclic normalization, and suggested the sharper use of J31.1 above. The lead reviewed the argument and reran the finite tests. The inherited Wilson estimates remain open to independent checking. Reproduce here with `python3 -E tensors33.py`.
