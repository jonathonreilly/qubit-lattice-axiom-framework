# Persistent wrong-label block suppression and the leading virtual spatial-syndrome insertion

16 December 2026 UTC, R22 same-lineage complement to [sector22](sector22.md) and MS21. Working result conditional on the inherited mark and normalization estimates. This upgrades a one-slice decoder rarity into an operator norm estimate by marking the errors on **every** slice of a compressed trace. At the hard-temporal endpoint it makes the relevant decoded-zero Perron top simple and identifies the exact second-order vacuum correction under mixed-cube softening. There is no uniform analytic remainder or continuum claim.

## SV22.1. Repeated wrong magnetic label is a heavy block

Use actual PT20 spatial closure z=0, arbitrary temporal fugacities in [0,1], n≥6, N=n³, and period P≥6. On a slice with actual closed b_s, let μ be its true cohomology class and g the F20 decoder of the preferred cochain. Let H indicate g≠μ (including a decoder tie). On this event any nearest closed minimizer of a wrong class differs from b_s by a closed connected component of size ≥n and at least half its edges must be preferred errors h_f^b≥1 (F20.6's deterministic half-error argument). The same condition holds in a tie because at least one minimizing class differs from μ.

Set κ=Cβ^(9/2)e^{−(β−1)}, using PT20.2 for any deterministic spatial face set of preference errors. For sufficiently large β, κ≤1. Rooted connected spatial-dual edge supports of size m number ≤3N·12^{2(m−1)}, and subsets of ≥m/2 errors number ≤2^m. For **one chosen event on each of the P distinct spatial slices**, the selected spatial face sets are disjoint across slices. The actual simultaneous mark bound PT20.2 on their union pays κ to the total marked power, with no factorization of the continuous law. Summing over supports and marks in each slice, the full periodic probability is at most

    Q(H on every slice) ≤ d^P,
    d=3N (2·12² sqrt(κ))^n / (1−2·12² sqrt(κ))             (SV22.1)

when the denominator positive. For all sufficiently large β, d≤C N exp(−c β n). This is a **period power** rather than the bound on existence of even one error slice, which grows with the period. Trace compression exactly represents the event at every slice. Thus at fixed n,β and fugacities, take P→∞ using positive compact trace powers; with true full top λ,

    ||H T H|| ≤ d λ.                                      (SV22.2)

This also holds if z>0 and H additionally requires spatial closure on that slice (then use SR22.1 or PT20.2 in the actual full model with all bits). No independence of field samples or tail degeneracy premise was used. In particular on spatial closure define G=G_0, Q=Q_{μ=0}, P0=GQ, E=G(1−Q), where E is a subprojection of H. Since T is PSD, ||P0 T E||² ≤ ||P0 T P0||·||E T E|| ≤ d λ². The block off-diagonal norm is that same cross norm. This gives the uniform operator estimate

    ||G T G − P0 T P0|| ≤ λ (sqrt(d)+d).                   (SV22.3)

The operators here act on the same joint slice Hilbert space. This upgrades relative normalized trace comparison to a spectral suppression of the wrong-label space, though the absolute norm difference alone cannot control the extensive heat tail without more information. A spectral upper edge λ for the full operator is a bound on top, not a physical gap.

## SV22.2. Exact simple top at spatial release, hard temporal endpoint

Take all three mixed cube fugacities η=0, z arbitrary in [0,1]. The spatial syndrome s=d_s b_s is exactly conserved; on s=0 the true magnetic class μ is also exactly conserved. Let B_z(0)=G T_{z,0} G. By SR22.6, all nonzero syndrome blocks have top ≤ z v_n λ, with λ the spatial-hard full top (unchanged with z). By SV22.2 the wrong-μ blocks inside s=0 and G are collectively bounded by d λ. The true μ=0 and G compression is independent of z, and MS21.4–5 give its top r≥(1−2δ)λ (true class fixed at hard temporal closure and its top equals full λ). For β sufficiently large that max(d,v_n)<1−2δ, it follows that the top of B_z(0) is exactly r, in the true-zero-syndrome-and-class block. After the exact bit absorption/isometry of MS21 and PT20.1, the true μ=0 transfer at η=0 is the ordinary neutral Wilson transfer times its constant code factor (flat sign averaging only). Its kernel is strictly positive on the continuous quotient slice: the ordinary product of strictly positive central link kernels integrated over all vertex gauges and the finite flat-sign average is strictly positive. Multiplication by G on both sides restricts this kernel to its nonzero-measure decoded domain (near the identity gives one open set). Hence the true-zero G compression has a simple positive top, by the positivity-improving compact kernel theorem. The bit/lift redundancies are null directions of the isometry and do not create multiplicity of its nonzero spectrum. Thus B_z(0) has an isolated simple top, with normalized eigenvector ψ independent of z and support s=0,μ=0,G. This is a finite-cutoff statement with a uniform separation from *wrong* blocks; no uniform gap within the true-zero block is asserted.

## SV22.3. Leading virtual syndrome insertion, exact at fixed cutoff

Now vary all three temporal fugacities together to η≥0, keeping spatial z fixed. On the common joint slice Hilbert space the decoded-zero compression has the operator polynomial

    B_z(η)=Σ_{k=0}^{3N} η^k B_k(z),

obtained by the exact crossing expansion in the mixed syndrome word w=b_s+b'_s+d_s c. Coefficients are compact HS symmetric kernels (individual ones not PSD in general). Its crossing changes spatial syndrome by d_s w. A word with one spatial face f changes s by the two cubes s_f=d_s f; different f give different pairs s_f on side n≥6. A word of two distinct faces cannot be closed (the spatial-dual graph has no 2-edge cycle), so B_2 has no syndrome-diagonal block. B_1 likewise has none. Therefore the Taylor coefficient of order one of the top at η=0 is zero. Since the top r is isolated and simple by SV22.2 at fixed n,β,z, a small circle around r gives the analytic single eigenbranch by a convergent resolvent Neumann series; by continuity it is the top for real small η. Solving the eigenvector equation to first order and substituting at second order gives

    [η²] r_z(η) = ⟨ψ,B_1(z) (r−B_z(0))^{-1}_{ψ^⊥} B_1(z)ψ⟩.

The usual direct ⟨ψ,B_2ψ⟩ term is zero by the syndrome support. All s≠0 blocks have norm below r, so the inverse on the range B_1ψ need not use a potentially tiny gap *within* s=0. More explicitly let D_f=Q_{s_f} B_{z=1}(η=0) Q_{s_f}, the s_f block at spatial z=1 and temporal η=0. Put V_f=Q_{s_f} B_1(z=1) Q_{s=0}. The spatial multiplier z^{|s|/2} on either side of each crossing yields

    Q_{s_f} B_z(0) Q_{s_f}=z² D_f,
    B_1(z)ψ=z Σ_f V_f ψ.

Orthogonality of distinct s_f gives the exact fixed-cutoff expansion

    r_z(η)=r+η² z² Σ_f ⟨V_f ψ,(r−z² D_f)^{-1} V_f ψ⟩
                  +O_{n,β,z}(η³).                         (SV22.4)

Here D_f≥0 and ||z² D_f||/r≤q:=v_n λ/r<1 by SR22.6. Consequently the coefficient is between (z²/r) Σ_f ||V_fψ||² and (z²/[r(1−q)]) Σ_f ||V_fψ||²; truncating the resolvent sum Σ_{l≥0}(z²D_f/r)^l/r after l<L costs at most (z²/r) q^L/(1−q) Σ_f ||V_fψ||². This is an exact short-virtual-temporal-path reduction of this coefficient, with no assumption of a gap for the remaining continuous s=0 sector. No uniform bound on the O(η³) coefficient/radius follows from isolation at fixed cutoff as the true-zero-sector gap may shrink. At z=0 the leading term vanishes, as mixed exact words in spatial closure start at length four.

At finite integer u≥6, cyclically expand the trace polynomial. There is no single B_2 trace term by the empty syndrome diagonal; the double B_1 term has coefficient exactly

    [η²] Tr B_z(η)^u = (u/2) Σ_{l=0}^{u−2}
       Tr[B_1(z) B_z(0)^l B_1(z) B_z(0)^(u−2−l)].           (SV22.5)

Every term is nonnegative by the PSD hard transfer and the two symmetric B_1's (also directly by path expansion). If one syndrome is zero, the other must be s_f and summing both cyclic orientations gives

    u Σ_{l=0}^{u−2} Σ_f z^{2(l+1)}
       Tr[V_f^* D_f^l V_f (Q_{s=0}B_z(0)Q_{s=0})^(u−2−l)]. (SV22.6)

This includes every true magnetic class of s=0 in the G compression. For the terms with both syndromes nonzero, the coefficient has a super-small extensive-period tail on exponential boxes, using actual marks instead of a bound on the raw number of syndrome states. These paths have exactly two horizontal dual edges (the two B_1 insertions) and at least one vertical defect edge in every time layer because neither syndrome is zero. If there is a pure vertical component, it is a whole vertical line of u edges; count N choices and at most (3Nu)^2 choices for the two horizontal edges. Mark all these using SR22.2, giving probability at most N(3Nu)^2 (z v_L)^u η² v_L², with L=min(n,u). Otherwise both horizontal edges must belong to a single mixed component (any such component has ≥2 horizontal edges); every vertical edge is in it. Root it in a specified time layer with ≤N choices, size k≥u+2, count ≤C_1^k and apply SR22.2 with k−2 vertical edges. Taking β large, its sum is at most C N η² (z \hat v_L)^u \hat v_L² with \hat v_L=C_2 v_L. These are unconditional actual mark bounds for the full positive spatial-soft law at η>0, restricted to exactly two horizontal edges. Divide by η² and take η→0 at fixed n,β,z,u; exactly two horizontal edges contribute exactly the coefficient in the positive trace polynomial with unchanged true full denominator. Hence the remainder R of (SV22.5) after subtracting (SV22.6) obeys

    0 ≤ R/Z_{z,η=0}(u) ≤ C N[(Nu)^2+1](z \hat v_L)^u \hat v_L². (SV22.7)

No uniform perturbation remainder is asserted; this bound is on the specified Taylor coefficient, not at any finite η. It is super-exponentially small for n,u exponential in β with positive fixed exponents. To use the coefficient relative to Tr B_z(0)^u, divide the right side by its actual trace fraction; SR22.4,7 give that fraction at least p exp[−N(zv_L)^u] with p=(1−uε)/8−uδ, bounded below at the stated exponential boxes. The surviving expression (SV22.6) contains actual continuous-background operator insertions. Its thermal coefficient minus u[η²]r_z/r is precisely the leading normalized heat response. Neither the short-defect temporal tail nor positivity bounds this residual at physical scaling. The earlier abstract/microscopic-spin controls AU21F, AL22 and the decoupled Gaussian massless factor all remain compatible with large continuous residual.

Verification and sources: same-lineage [diagnostic](sector22-virtual.py) checks exact small binary syndrome words with no 1- or 2-edge closed cycle, corresponding nonzero-block resolvents and eigenvalue/trace Taylor coefficients; no independent/formal verification. Separate OpenAI arithmetic/Euclidean/adelic/simultaneous/Dedekind and Alpöge original versus December source/mirror records remain as in sector22/magnetic21, no fresh primary retrieval by this worker. The concrete multiplication of mark costs is simultaneous on the disjoint spatial faces of one actual period, and Taylor word coefficients use one common actual transfer and denominator. Only separately sampled complete experiments have multiplicative probabilities; their log costs add. Nothing here imports an arithmetic divisibility, lift or zeta result. Next: derive a genuinely connected comparison of the surviving (SV22.6) thermal insertion and (SV22.4) actual Perron insertion, or develop a continuous-sector construction that avoids this perturbation. Finite-cutoff simple top, persistent defect-sector gaps and source coefficients do not solve the isotropic spacetime continuum SU(2) problem or its general-group form.
