# Reflected pairs of growing Wilson packets

16 December 2026. The reflected-pair researcher and integrating lead used OpenAI GPT-6.3 Astra at max in separate contexts. The lead examined the argument and reran the diagnostic. Same-family exploratory derivation for revision 1f7f2e7ae5d62947e96e51227c707ce234bc7c24, conditional on the finite Wilson moment and signed Ward estimates in L30 §3, W10, W11, S11 and AR30 §§2–3. The proposed SW30 extension survives with two details, the change of plaquette base and a cyclic distance convention.

## Statement

Take the stationary Wilson cylinder, spatial period n and growing dyadic m under AR30 §1, with H, r, ε, η, k as there and J=log(2λ). A pair consists of a past packet on [−m,−1] and a spatial translate of its reflection t↦s−t on [s+1,s+m], with integral s≥0. Use shortest cyclic spatial displacements d in the Gaussian, allowing either tie. Assume spatial starts of packets in *different* pairs have cyclic sup distance ≥4H, a sufficient separation. Write Z for the transported three-color packets on the one Wilson field and G for independent Gaussian pairs, each with the exact infinite-lattice AR30 covariance of its two tests after reflection and translation. For a product g of at most one radial C² mark per packet, bounded in modulus by one with uniformly bounded first and second derivatives,

    |E g(Z) − E g(G)| ≤ C h J^C λ^(−15η) ≤ C' h λ^(−ε)

for h pairs. This includes p and p minus its respective mean under each law. In the latter statement each factor is the same function before centering. Use an independent pair for each matched pair of locations, with the three colors independent in the Gaussian. It applies entry by entry to arbitrary placements meeting the separation, in particular for h=O(log λ). The constants do not depend on h, s, d or n. For each finite configuration work first on a sufficiently long even circle and pass to infinite time at fixed cutoff.

## Joined trees and the Ward step

For max(s,|d|∞)≤H/64 set c=floor(s/2). On [−H/2,H/2−1] take the W11 forward tree restricted to t≤c. On its reflection about s/2 take the reflected tree restricted to t≥c+1. Center each spatial H-cube at its own packet start, so its lower corner a or b differs from the start by (−H/2,−H/2,−H/2). Both packets have their required dyadic suffixes. Each radius 2r cutoff and its 3m singleton extensions, with fixed margins, fit inside both virtual full cubes eventually. In particular all local words across the interface are defined. The two restrictions preserve prefixes by time monotonicity.

Connect the roots from a at bottom time to b at top time. First move along −e₁ to X=min(a₁,b₁)−1 in the lifted coordinates. Ascend straight at X, adjust coordinates 2 and 3 there on the top slice, then enter b along +e₁. This line meets neither restricted tree except at the endpoints. The joined paths have length O(H), sum of square roots of segment lengths O(√H) and O(u) steps in any radius u≥1 ball. For links in either half cancel the common prefix and apply W10.6 sorting as before. A crossing link costs O(H/λ) in second norm by sorting both paths, since every pair of perpendicular segments is exchanged at most once. At most O(u³) sites of a radius u ball touch the enlarged interface. Thus adding CH to their seam sizes preserves all four AR30.3 sums. The bound involving K also holds at exterior connector sites by the same shell count.

For positive edge e:x→y retain the left variation D U_e=G_x⁻¹ b_e G_x U_e. A backward tree edge has G_x=G_y U_e⁻¹, so this is identically U_e G_y⁻¹ b_e G_y. The latter generator is independent of the varied link, proving zero Haar divergence there. For every other edge the tail path omits it. Consequently A_x=(D G_x)G_x⁻¹ is the **signed** path sum of b, and D V_e=(A_x+b_e)V_e−V_e A_y holds unchanged. Connector variations vanish by support. In the singleton step all A_x remain bounded multiples of the same basis color by the O(u) path count and K decay. Hence the leading differentiated coefficient is still perpendicular to that color in W11.7. For the frame term of W11.8 keep the absolute kernel on paths until after summing the outer weights, exactly as in AR30 §3.

## Time-like residual

Split q_x of W11.5 on the two sides using complete virtual trees for the norm bound only. The connector is one common rotation on the upper portion. In the lower tree every field with lower base t≤c is unchanged, including a plaquette crossing the seam. In reflected coordinates spatial plaquettes have the same sign. A positive 0i plaquette based at z=(t,x) with t≥c+1 corresponds to a reflected plaquette at (s−t−1,x). The loop in physical links based at z+e₀ is U₀(z)⁻¹ U_{0i}(z)⁻¹ U₀(z). Thus after the common rotation its scaled imaginary part is −Ad_{V₀(z)⁻¹} F_{0i}(z). Dropping this conjugation costs O(√J H/λ) in L² after summing |q_x|, since

    ‖1−V‖_{2/(1−1/J)} ≤ C(H/λ)^(1−1/J) ≤ C' H/λ,
    ‖F‖_{2J} ≤ C√J.

The first estimate interpolates the second moment with the uniform bound two. The second uses elementary face moments. No independence of the connector is used.

Each transformed weight has size O(m⁻⁴) with first differences O(m⁻⁵) away from one time cut. Its support has radius O(m). In S11.4 the extra child means of size O(m⁻⁴) occur only in time-containing planes, on O(m/u) squares per plane of dyadic side u≤m, in O(m²) planes. Their cost at that level is at most C m²(m/u)m⁻⁴(u+u³√J/λ). Summing and adding the smooth estimate gives O(J^C(1/m+m/λ+H/λ)) in L². The additional drift after Cauchy with the singleton coefficient and AR30.3 is O(J^C m²H²/λ²).

## Separate boxes and interpolation

For max(s,|d|∞)>H/64 use disjoint single-packet cubes of side H/1024, integral dyadic eventually. Use the full forward and reflected trees, with the same reflected-face correction or apply the one-packet bound after reflecting the lattice. All guards fit since r/H→0. To restore the far within-pair Gaussian covariance move both k-fold differences to the two-difference Green kernel. Every separation on the supports is ≥c' H eventually. W10.5 gives C m^(2k−4) m⁸ H^(−4−2k)=C(m/H)^(4+2k). Even the bound C(m/H)^4 without cancellation gives a positive power.

Use the independent pair target Σ. In AR30.2 the derivative row vanishes outside the pair by disjointness of the supports and trees. Within the pair there are at most six scalar columns, so the counting factor in AR30.4 is constant. The preceding estimates and that formula give

    max_i E[|A_i|+Σ_j |B_ij|] ≤ C J^C [
      m²(m/r)^k + (m/r)^(k+2) + mH/λ + m²H²/λ² + (m/H)^(4+2k)]
      ≤ C' J^C λ^(−15η).

Indeed mH/λ ≤ λ^(−2ε+η) and kη/2>2. For independent G put Y=√u Z+√(1−u) G. Applying AR30.2 conditionally on G and Gaussian integration by parts conditionally on the field gives for 0<u<1

    d E g(Y)/du = E[A·∇g(Y)]/(2√u) + E[B:Hess g(Y)]/2.

All individual derivative entries are uniformly bounded by the product rule, and there are 6h rows. Integration proves the claim. Changing centering from a common mean to the respective means costs the one-packet error per factor by telescoping. For 2h centered factors p−μ this improves to O(h 4^(−h) J^C λ^(−15η)), because |p−μ|≤1/2 and at least 2h−2 factors remain undifferentiated. No lower eigenvalue or flow estimate is required.

## Matching and failure tests

If separation ≥4H holds on each side separately, first match every near cross-side neighbor, then match the remaining labels arbitrarily. Each near neighbor is unique, the joined boxes are disjoint from the other starts by same-side separation, and all unmatched singleton boxes are disjoint since H/1024<H/64. The estimate holds for this pairing. Prescribing an arbitrary pairing can fail. Take two starts far apart and swap their future partners at s=0. The product of four centered marks has a positive lower limit by the correctly paired approximation, but the two swapped Gaussian covariances both tend to zero.

The exact finite diagnostic in pairs33.py checks parent consistency and both intrinsic suffixes on twelve small examples spanning even and odd lags. A connector through the shared spatial corner repeats vertices, and omitting the one-link conjugation gives a different reduced free word. These tests do not verify a moment estimate.

An unreduced displacement n e₁ when m divides n and s=0 is coincident in space for Wilson. Its reflected centered p covariance is bounded below by the near estimate and AR30 §6 with time separations 2 through 2m. Using n e₁ in the Gaussian would give o(1). A smooth unit bound on the separate marks matters too. Factors with larger uniform norm can cost C^h and require a suitably small logarithmic prefactor. By itself the estimate supplies no normalized matrix norm bound or physical energy gap. No independent verification. Source search found the SW30 forward splice, AR30 row estimates, S11 planar argument and J31 §4 warning about identifying two different trees. A targeted open-PR query for Wilson, Ward and reflection and a literature search on pure SU(2) weak-coupling Gaussian plaquette transport found no external step used here.
