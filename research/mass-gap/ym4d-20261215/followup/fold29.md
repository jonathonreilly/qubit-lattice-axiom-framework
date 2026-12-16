# Linear section costs and localized decoded-sector comparisons (LF29)

16 December 2026 UTC. Same-lineage working derivation, with [finite checks](fold29.py). On the supplied isotropic SU(2) interpolation of [PT20.1 and PT20.5](polymer20.md), use [KT27R.1](decoded27-rotate.md), the [F20](flux20.md) decoder and [TR28](triangle28.md) gluing. Write Q for its normalized torus law, N=n³ and g for the decoded label on a fixed spatial slice. All cube fugacities a_c∈[0,1] constant by orientation are allowed. Use n,P≥4 and sufficiently large β. Selection by reflection uses even n. No framework axiom, spectral edge or continuum identification enters.

## LF29.1. A linear slice footprint

Let K=min(n,P). For a fixed slab of two consecutive slices, take the F20.3 set of ≤5N cubes. On **all** configurations fill just the connected components of the dual defect chain meeting these cubes with size s<K. Make a canonical choice for each component separately using the component alone and the fixed slab. Let b' be b plus these corrections, with mod-two sums throughout. On E, the event that no longer component meets this slab, b' is closed on the slab and has the same class on its two boundary slices.

A connected s-edge component γ lifts to the infinite dual lattice. Indeed each extra edge relative to a spanning tree closes a cycle of length ≤s<K, with zero period displacement. The lift is Eulerian by d²=0. Choose a root vertex and project the chain to the constant dual-time plane through that vertex. For each spatial dual edge e of γ include its vertical rectangle down or up to its projection. Denote their mod-two sum by R. The boundary is γ plus the projected cycle πγ. To see this, add the vertical paths from each endpoint of every edge to its projection. For a spatial edge the paths are the two side boundaries of the rectangle. For a temporal edge they add to the edge itself and its projection is zero as a chain. All endpoint paths cancel at even-degree vertices. Now fill πγ in the root plane by commuting coordinate steps of its circuits as in F20.3. The resulting full two-chain has boundary γ.

Only rectangles contribute to **primal spatial faces**, whose dual squares contain the time axis. Each rectangle traverses fewer than P heights and thus contributes at most one square at any given primal slice, even after projection to the torus. The support C_i(γ) of this correction on slice i consequently obeys

    |C_i(γ)| ≤ number of spatial dual edges of γ ≤ s.              (LF29.1)

The full spacetime area can still be quadratic. Every f in C_i(γ) is within distance O(s) of a root cube of γ in the periodic coordinate metric. These facts hold before any choice of a minimizer or any conditioning.

## LF29.2. Joint marks on the repaired slice

Fix either slice i. Set F_i=supp(b'_i + hat b_i), where hat b is the preferred sign cochain. For arbitrary deterministic sets L of spatial faces on i, S of spacetime faces, D of cubes, use

    M = 1_(all D bad) exp(θβ Σ_(f∈S) h_f^b),
    A = (∏_(c∈D) a_c^(3/4)) (1−2θ)^(−3|S|/4).

For 0≤θ<1/2 and β(1−2θ) sufficiently large there are absolute c,C>0 with

    E_Q[M 1_(L⊂F_i)] ≤ A exp(−c β(1−2θ)|L|),
    E_Q[M 1_(Eᶜ)]    ≤ A CN exp(−c β(1−2θ)K).                    (LF29.2)

No separation of faces in L is needed. KT27R.1 permits a separate attenuation θ_f on each face by [KT27.2–3](decoded27.md) with crossing factors 1−2θ_f in each rotated reading and the same four-fold Hölder argument. Its cost is the product of (1−2θ_f)^(−3/4) times the cube cost above. Put τ=(1−2θ)/4. Adding τ to the exponent coefficients on any set U of faces costs at most another 2^(3|U|/4), even on S∩U.

For a fixed list of a distinct singleton mismatches b_f≠hat b_f and d distinct defective cubes, U their union of marked faces and cube boundaries, put T=a+d. The transported cube bound of F20 gives at least α=6−3√3 on the six faces of each defective cube. Each singleton costs at least 1. Every face occurs at most five times, once singly and four times on cubes. Therefore Σ_U h_f^b ≥ αT/5 on the list event, with |U|≤6T. Marking U as above bounds its M-weight by

    A [2^(9/2) exp(−ατβ/5)]^T.                                  (LF29.3)

The count 14^(2(s−1)) for rooted connected s-edge sets and the ≤5N candidate slab roots now give the second estimate in LF29.2 by taking a rooted subset of size exactly K. This does not require lifting the larger component.

For the first estimate, fix an ordering of L. At the first still uncovered face f choose a singleton mismatch there if present. Otherwise some filled component γ contributes at f. Record its full support, size s and remove **all** of L∩C_i(γ) from the uncovered list. A singleton removes its own face with size one. Existence follows from the definition of F_i even if corrections overlap. No component can be used twice, and the recorded components have disjoint cube sets. Singleton faces are distinct. By LF29.1, total recorded size T is at least |L|.

The next uncovered face is determined by the preceding records because each component's filling is canonical. For given size s there are at most C₀^s choices, counting a possible singleton and at most C(s+1)^4 candidate roots times 14^(2(s−1)) supports per root. Size lists summing to T number at most 2^T. Sum LF29.3 over these lists, retaining only disjoint component supports in that application. This proves LF29.2 by a geometric series for |L|≥1 after decreasing c. For L empty use KT27R.1. The argument requires no independence of defects or of a chosen correction.

## LF29.3. Improved sector error

Use

    δ(n,P)=CN exp(−cβ min(n,P)),       δ∞(n)=CN exp(−cβn).

The F20 adjacent-label mismatch and ambiguity, and the exceptional probability of the TR28.4 triangle including ambiguities, are each at most δ(n,P). The mismatch and ambiguity need no parity of n. Indeed, use LF29.2 with θ=0 and D empty in the half-error count of F20.6 and the folded count of TR28. In the latter each connected j-edge folded component carries at least j/6 errors of one pair in a deterministic preimage of at most 2j faces. The connected supports and subsets cost CN C₁^j, absorbed by exp(−cβj/6) for j≥n/2. The long-component error is already bounded by LF29.2. All probability bounds here use individual torus marginals before conditioning. With M included, the single-torus mismatch and ambiguity bounds hold with an additional A and β replaced in the exponent by β(1−2θ).

For even n, with T,B,r,s as in TR28, this gives

    Q(g=0) ≥ 1/8 − δ(n,P),
    Tr B^P / Tr T^P ≥ 1/8 − Pδ(n,P),       1 ≥ s/r ≥ 1−δ∞(n).     (LF29.4)

For the last estimate first send P to infinity at fixed n,β in the one- and two-slice bounds as in TR28. The limiting error is δ∞. Constants can change finitely often. The finite-period trace lower bound is useful only when Pδ is small.

## LF29.4. Local events in the selected sector

Fix two perpendicular spatial cuts as in TR28, named x,y. Let 0≤H≤1 be a measurable observable on the whole time period. For each axis require H to depend only on the cut record (both tangential boundary fields), or on the closed positive half, including that record. Count h=0,1,2 axes where a half is needed. Let H_* be the product of the reflected copies over those h axes, including H itself. Reflections commute and preserve tangential dependence for the other axis. With m=E_Q H,

    E_Q[H 1_(g=0)] ≥ E_Q[H_* 1_(g=0)]
        ≥ m/8−Cδ       for h=0,
        ≥ m²/8−Cδ      for h=1,
        ≥ m⁴/16−Cδ     for h=2.                                (LF29.5)

Here and below each displayed lower bound applies in its indicated case. The same bounds hold for the probability-weighted observable on the all-zero circle after subtracting (P−1)δ once more, by the adjacent mismatch union bound. Division by its true mass, at most one and positive, preserves these lower bounds in the normalized B circle. An upper bound in that circle is m/(1/8−Pδ) when the denominator is positive.

For the proof relabel axes so the first cut x is a half if one is needed. In the conditional triple of TR28.4 a half observable J evaluated on copies 1 and 2 gives J₁J₂ on their pair, the second copy reflected. Condition on the cuts and common half 3. Given these data the two records (J₁,g₁₃),(J₂,g₂₃) are iid. Assign any fixed ordinary bits on ⊥ and charge the exceptional set only after integrating. For xz=0 only, the x triangle requires equality of the xz bits in the two records. The two conditional bin weights E[J₁ 1_(xz₁₃=v) | cuts,3] thus contribute the sum of their squares, up to integrated error Cδ. This is at least half the square of their sum. Jensen gives

    E_Q[J Jˣ 1_(xz=0)] ≥ (E_Q J)²/2−Cδ.

When J is cut-measurable its single copy can instead weight the ordinary unweighted bin squares, giving E_Q J/2−Cδ. Set F=H Hˣ for the half case and F=H for the cut case. At the y cut, xz is precisely the unchanged tangential bit. For the event g=0 use four conditional bins for the other two bits with xz=0 imposed on each incident pair. Their squared sum of weights in the sense Σ_v q_v² is at least (Σ_v q_v)²/4. Thus for a half,

    E_Q[F Fʸ 1_(g=0)] ≥ (E_Q[F 1_(xz=0)])²/4−Cδ.

For a cut, the conditional probability p of xz=0 instead contributes F p²/4. Its replacement by F p/4 costs O(δ) because E[p(1−p)] is the probability of xz₁₃=0 and xz₂₃=1, excluded by the y triangle. Composing proves LF29.5, using boundedness to absorb the errors.

For example a mixed face belongs tangentially to two spatial cuts. A spatial face is tangential to one and can lie wholly in another half. A general local event within a quarter box uses the last line. In the first case testing all events of the common record σ-field R gives

    E_Q[(1/8−Q(g=0 | R))_+] ≤ Cδ.

The exceptional records are measured in the actual cut marginal. No uniform assertion for a fixed boundary follows. Repetitions on one circle share the data and do not multiply probabilities. Independent experiments add their absolute exceptional probabilities by union bound.

## Inputs and limits

The [F20 source record](flux20.md) and its references distinguish de Forcrand and Jahn's [plane observable, equations 16–17](https://arxiv.org/pdf/hep-lat/0211004#page=7) from Dennis, Kitaev, Landahl and Preskill's [minimum-weight path count, equations 54–55](https://arxiv.org/pdf/quant-ph/0110143#page=19). A targeted reread used both. The present joint estimate counts actual correlated cube and face witnesses. A scoped search of the followup records and open PRs for magnetic flux decoding located the prior F20 route. No priority claim. The [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) records have the distinct uses and source limitations given in TR28. No number-theoretic result is assumed. The closing two-state factor in TR28 preserves these estimates for observables of the original field. Continuous connected response and a matched construction remain open.
