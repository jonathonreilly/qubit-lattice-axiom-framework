# A transverse estimate in the Perron law and a local calibration (MC35)

16 December 2026 UTC. Working argument by OpenAI GPT-6.3 Astra, max, matching35. Same family, no independent verification. Ordinary isotropic Wilson SU(2) in four dimensions. The transfer estimates use **full ordinary heat** on one spatial cube. The selected phase below is obtained from the actual lattice with one fixed past boundary. Uniqueness in the original unconditioned limit is separate.

## 1. A reflected estimate perpendicular to infinite time

Write P for the infinite-time Perron probability at finite spatial period n, R for the positive transfer normalized by its simple largest eigenvalue, and Z_j for Tr R^j. Use [GA30](activation30.md), including its dyadic padding and counting proofs. Kernels here have the starting slice as row and final slice as column. Let i be spatial. A real gauge-invariant cylinder F of modulus at most one fits in an i-slab [0,w], w≥1. Put G=(1−U₀^h)²F/4, h a positive integer and U₀ the original time translation by one. Let d≥1 bound the original temporal width of F plus 2h. Write J_i for the site reflection about 0 and define

    c_s = P[(J_i G) U_i^s G],    M = floor(n/(100d)).

For 1≤s≤u, 2w+2u<n, M≥2, and even 2≤r≤M, with an absolute constant C,

    |c_s|^(2r) ≤ Z_{n−2s} (Cr/M)^(rs/(2u)) Z_{2u}^(s/u).                (1)

We require integral parameters with n large, say n≥400d. No comparison of phase weights or diagonal reflection positivity enters.

Choose M original-time placements of G spaced by 10d in [n/8,n/4], each with its full time interval there. Let X be r iid uniform **placements**, A_X the product of their translated G, and B_X=(J_i A_X)U_i^s A_X. Applying Jensen to the empirical mean of the r-fold test's single pair on one field and then Cauchy gives

    |c_s|^(2r) ≤ (E_X P B_X)² ≤ E_X |P B_X|².

In the first step E_X P B_X is P of the r-th power of the empirical average over all M sites. Enclose B_X in the original time slab [0,b], b=ceil(n/4). Let K be its insertion normalized by the unmarked top to power b, Ω the unit top vector. In a basis with Ω first,

    |P B_X|² = |K₀₀|² ≤ Tr(K* K R^(n−2b))
             = Z_n E_{n⁴}[(J₀ B_X)B_X].                              (2)

The diagonal square is a genuine summand of a positive sum. This is why the unnormalized factor Z_n is paid **once**. J₀ and J_i commute. Put D_X=A_X(J₀ A_X). The last expectation is the i-reflected pair of D_X at gap s.

Now read i as time on the ordinary n⁴ torus. Its transfer is a copy of R by isotropy. With H_X the normalized width-w insertion of D_X, in the Hilbert space of Hilbert–Schmidt kernels form

    v_X = H_X R^((n−2w−2s)/2) / sqrt(Z_n),    Q(K)=R K R ,
    B = E_X |v_X⟩⟨v_X|,                        ρ= Z_{n−2s}/Z_n .

Then Tr(B Q^s)=E_X E_{n⁴}[(J_i D_X)U_i^s D_X] exactly, since the opposite gap has length n−2w−s. Also Tr B≤ρ, and

    Tr B² ≤ ρ² (Cr/M)^r .                                             (3)

Indeed each Gram entry is ρ times the i-reflected pairing at gap zero on the ordinary rectangle of i-period n−2s. To see (3), apply the single-axis proof of GA30.3–4 in the **original time circle**, still of length n. For the 2r original labels from X,Y, differentiate only at singleton locations. Each mirrored partner is a separate fixed slab, at distance ≥n/4 from the original interval. Group coincident slabs before moving the singles. All distinct positions have gaps ≥10d with common width d (pad the reflected copies at the reversed end). Reserve dyadic padding as in GA30.3. The Cauchy discs with radii one quarter of the lesser adjacent gap still apply, since only the original slabs move. The distance to the nearest other slab for each such label is at least a constant times d times the cyclic grid distance to the nearest other original label. Thus the squared entry after division by ρ² has a product bound with exponent 4 on the nearest grid distances, stronger than the 4/3 used in the one-axis count in GA30.4. This proves (3), including repetitions. Moving mirrored copies together with their originals would differentiate the wrong marks.

Spectral Jensen with mass padded to ρ at zero gives Tr(B Q^s)≤ρ^(1−s/u) [Tr(B Q^u)]^(s/u). Hilbert–Schmidt Cauchy and Tr Q^(2u)=Z_{2u}² give Tr(B Q^u)≤ρ(Cr/M)^(r/2) Z_{2u}. Combining with (2) proves (1).

## 2. Removing the exceptional coordinate planes in the raw limit

Let a→0, L=na→∞. Assume **only for this section and the quantitative part of §3** that the ordinary heat satisfies GA30.5,

    2au ∼ C_* log L,   log Z_{2u} ≤ L^(δ+o(1)),   0≤δ<1.              (4)

The same hypothesis on flat-neutral heat suffices since the [eight twist traces](joint9.md) are nonnegative and their average includes the ordinary trace with weight 1/8. This uses the same Perron normalization.

Take any countable bounded local algebra of gauge-invariant mark families of bounded physical support, with rational spacetime translates and coordinate reflections. Use the compact raw subsequence and exact rational mesh rounding of [phase17](phase17.md), with 1/a rounded down to a multiple of a slowly growing factorial at relative error o(1). P now also denotes this raw limit. No continuous translation hypothesis on unsmeared readings is needed.

At fixed physical gap as→S>0, bounded aw,ad and fixed positive limiting ah, take even r∼L^(δ+ε), 0<ε<1−δ. Then M≥const L, n−2s≥2u eventually. From (1) and ε↓0,

    limsup |c_s| ≤ exp[−(1−δ) S/(2 C_*)].                            (5)

For the reverse orientation, original-time reflection with G=(1−U_i^h)²F/4, the single-axis version of GA30.1 gives

    limsup |P[(J₀ G)U₀^s G]| ≤ exp[−(1−δ) S/C_*].                    (6)

Here use only an i-grid and the unsquared one-axis gain (Cr/M)^r for the squared Gram in GA30.4. In (6) take F already placed in a positive-time slab. Both (5) and (6) hold with an extra squared supremum bound for other bounded real F. To pass to ordinary autocorrelations of G at separation k, put its interval along the correlation axis in [0,w]. Use reflected Cauchy for the two marks G and the reversal of G about w/2, leaving free gap k−w. Each reflection form is positive, also in a spatial axis of the cylinder by first using a finite temporal circle, the positive transfer in the spatial direction and then the Perron limit. These bounds give decay for every fixed mark as k in physical units tends to infinity **after** the cutoff limit.

In raw L² let P_i project onto invariants of the unit translation in axis i. For i spatial, (5) and Cesàro averaging give P_i(1−U₀(h))²=0 for every rational h>0, first on local functions, then by density. Likewise (6) gives P₀(1−U_i(h))²=0. The projections commute with translations and a unitary difference has the same kernel as its square. Thus

    P_i=P₀=P_I    (i=1,2,3),                                         (7)

where I is the joint rational translation invariant algebra. This argument uses neither relativistic matching nor the short seed J9.1 of phase17.

In the time-reflected Hilbert space the rational forward contractions extend continuously using the strictly positive buffers as in phase17. Use strictly positive buffered future words throughout this completion, without adjoining contact vectors. For any such local F, the spatial unit-step averages converge in raw L² to P_I F. Their reflected images converge to the corresponding invariant projection, because the reflection quotient is a contraction in raw L². The raw invariant variables are fixed by J₀ by the positive-half approximation in phase17 and their images have their full raw norms. The time averages therefore have the very same limiting image. Thus on the completed time space all three spatial unit-step invariant projections equal the zero-energy projection. The closure of the range of the product of the three squared spatial differences is its orthogonal complement, by the joint spectral theorem. GA30.2 applied at unit physical displacements now gives

    spec H ⊂ {0} ∪ [m₀,∞),    m₀=3(1−δ)/C_* .                       (8)

Indeed a vector from a triply differenced mark has positive spectral measure with Laplace transform bounded by const(F) exp(−m₀ S) at arbitrarily large S, so no mass below m₀. Use density of such ranges. There is no assertion that P_I has rank one.

## 3. Actual boundary realization of the phases

Even **without** (4), take I₀ to be the invariant algebra of all rational time shifts on any such raw limit. Time reflection acts trivially on it by approximation far into the future and positivity, as in phase17. The same approximation with square roots shows that conditional laws given I₀ retain time reflection positivity. The unit-time invariants equal I₀. Indeed the raw unit-time fixed space is also fixed by J₀ by the same approximation using integer shifts. On that space U₀(h)=J₀ U₀(−h)J₀=U₀(−h), as the space is preserved by all rational shifts. Apply this identity at h/2. By disintegration and bounded Cesàro convergence on the countable dense algebra, almost every conditional law is unit-time ergodic. The buffered argument and (P17.4) give a one-dimensional vacuum on its entire time-reflected space. Without (4) such a law need not be spatially stationary.

With (4), I₀=I by (7), so spatial stationarity also survives. The same lower edge (8) holds in almost every conditional law. Indeed for each local future F its global reflected Laplace transform is the average of the conditional ones. Their zero masses are the squared conditional means. The positive spectral measures are uniquely determined by integer Laplace values via polynomial density on [0,1] under y=exp(−E). Integrating their nonnegative continuous tests supported in the forbidden interval gives zero. Use countability and density, and the continuous semigroups of phase17. This is a statement on the full generated space of each such phase.

Here the phase can actually be prepared. For a real bounded reading F supported at times ≥−d in physical units, put g_{a,b,F}=E_a[F | X_{−b}], conditioning the Perron process on a single spatial link slice at physical time −b, b>d rational on the rounded mesh. Write f=E[F|I₀]. Conditional independence and reflection give

    E_a g_{a,b,F}² = E_a[(J_{−b}F)F] → ||f||² + e_b(F).

The limit follows at fixed b. In the reflected representation e_b(F) is the positive-energy remainder with free time at least 2(b−d−1) when b>d+1, by translating F to start at 1. Thus e_b→0, and under (4) it is ≤||F||∞² exp[−2m₀(b−d−1)]. For a Cesàro average A of consecutive backward integer translates of F wholly before −b, E_a[g_{a,b,F} A]=E_a[F A] by the Markov property. Increasing the number of these translates at fixed b after taking the cutoff limit gives A→f in raw L². Consequently lim lim E_a|g_{a,b,F}−A|²=e_b(F) in that order.

It follows for every finite list that the laws of the vector of conditional means given this **same slice** converge weakly to the law of the vector of f's, first in the sense of a limsup error in bounded Lipschitz tests after a→0, then b→∞. Apply the previous L² estimate and the triangle inequality to the finite averages. Almost every conditional phase has its vector of means in the support of every finite marginal of this limiting law. For the first j cylinder polynomials, choose b_j→∞, then a_j sufficiently small with positive slice probability of approximating this vector to 1/j. Choose one deterministic slice in that event, in the common full-measure set for the conditional identities. The future is the Wilson transfer process with that past boundary and Perron future. Its local word laws converge to the selected phase by compact cylinder approximation. Every fixed interior region eventually lies beyond the boundary and retains the Wilson local conditional specification. This construction does not claim exact finite-cutoff stationarity after selection.

## 4. A nonzero normalization on an actual diverging coupling sequence

This step is independent of (4). Use the unseeded inputs (D15.1–5) of [frames15](frames15.md) and the adjoint case of [BL27.1](independent27.md). Let m→∞ be dyadic, n even with n/m²→∞, a=1/m. Fix integers b_m→∞, b_m=o(m), for example ceil(log log(m+16)). Two disjoint dyadic tree cells of side m have roots at the same time and at the same transverse coordinates, facing each other across a straight spatial bridge of length b_m in direction 1. Reverse the tree's 1-direction in the left cell. For example take first-coordinate site intervals [−m+1,0] and [b_m,b_m+m−1]. Use translates of one smooth nonzero nonnegative product bump supported strictly inside the unit cell, with face type 12 and the third difference in direction 3 of D15.5. Let X,Y be the three-color packet sums in their respective root frames using the **same** multiplier √β as the law. The bumps are translates in geometric coordinates even though the trees have opposite first directions.

For a fixed small η>0 put

    v(x)=∫_{S²} p sin(η p·x) dp,     F=v(X)·Ad(U_bridge)v(Y),

where dp is probability and the path transports the right root to the left frame. This is real, gauge invariant, uniformly bounded by one and supported within a contractible box of side O(m). Translate the two cells into times [2m,3m]. Let W be the average of translates of F over a four-cube of shifts from 0 to floor(εm) in each coordinate, ε∈(0,1/4) fixed. The raw modulus of translation of W is bounded deterministically by C|z|₁/(εm) for a lattice displacement z, by the boundary fraction. Consider the genuine nonnegative reflected norm

    Δ=∏_{i=1}³ [(1−U_i^m)²/4],     D=(1−U₀^m) Δ W,
    q_m(β) = P[(J₀ D)D].                                              (9)

Each term in the expansion pairs disjoint time slabs. Condition on all links except the straight bridge of the first copy of F. No face meets two bridge links and no such link is used in either packet or in the other copy. The spatial filter has coefficient absolute sum one. BL27.1 in degree two gives

    0 ≤ q_m(β) ≤ 4 [4β/(4β+1)]^(2b_m).                              (10)

At the opposite end, if m² log²(2m)=o(√β), then q_m(β)→q_* >0 for suitable fixed η,ε. Here are details of the comparison and of strict positivity.

* In each copy first use D15.4 to rotate the two packet sums into a common tree on a cell of side O(m), enlarging their own trees by prefixes if needed. The rotations carry the chosen roots to the common root. The discrepancy in the transported bridge is a closed word of length O(m) in an O(m) box, hence has mean chord at most O(m²/√β) by elementary path sorting and the single-face estimate of D15.1's inputs. This estimate uses the bounded v, so no raw packet norm is being charged here. The error for each v from D15.4 is O_η(m² log(2m)/√β) by equivariance and the Lipschitz bound. These estimates hold for the pair of reflected and shifted copies in the same box. In the common frame products of sines are finite linear combinations of the linear characteristic tests in the proof of D15.5. Use that proof before its final Haar averaging and integrate the sphere variables by bounded convergence. Equivalently the common-frame singlet is unchanged by one simultaneous Haar rotation. This gives the Gaussian limit for the joint readings for every converging sequence of scaled shifts, hence for the averages by coupling the shifts to uniform real shifts and using bounded convergence.
* For ε=0 in the continuum comparison, divide F by η² and let η↓0. In Gaussian L² it tends to X·Y/9 because ∫ppᵀdp=I/3 and |sin z|≤|z|. With reflection and the time difference the constant contraction cancels. More explicitly let μ be the positive scalar one-color reflected measure of X for a single spatial momentum p, so the covariance across extra time s and spatial displacement z is ∫ e^(−s|p|) exp(ip·z) dμ(p). By (D15.5), with the bump α(t)B(x) in its positive-time location, its density is

      (2π)^−3 p₃⁶ (p₁²+p₂²) |B̂(p)|² |∫ α(t) e^(−t|p|) dt|² /(2|p|).

  This is finite and positive on an open set near zero. If z is the limiting spatial translation between the two bumps, Wick's rule gives the limiting η^−4 squared norm

      (3/81) ∫∫ (1−exp(−|p|−|q|))² [1+cos((p−q)·z)]
                    × ∏_{i=1}³ sin⁴((p_i+q_i)/2) dμ(p)dμ(q) >0 .

  The two cross pairings give the two terms in brackets and the spatial multiplier is the squared modulus of the filter at total momentum. The integrand is strictly positive on an open subset of the product of two small momentum balls. Thus choose η small and fixed. Then choose ε small and fixed by continuity of the Gaussian translated readings in L², which follows from the bounded Fourier multiplier in D15.5 and smooth bump translation.

At finite m,n, (9) is continuous in β≥0 by the continuous marked kernels and the simple Perron projection. For any fixed 0<q<q_* there is a first crossing β_m with q_m(β_m)=q for all sufficiently large m. Equation (10) and the high-end limit give

    c_q b_m ≤ β_m ≤ C_q m⁴ log⁴(2m).                                (11)

For the upper bound, a subsequence with ratio tending to infinity at a crossing would have limit q_*, contradicting q. No monotone coupling dependence is needed. This uses a local, time-differenced, translation-continuous probe at a predetermined spacing. It does not require a neutral trace seed or inserting a global second eigenvector.

There is also a lower heat estimate at the calibrated coupling. Use GA30.2 on the unit-bounded mark U₀^(−2m)(1−U₀^m)W/2, with the same three spatial differences and t=4m. Its c_t is exactly q/4 and its grid has M≥cL. Consequently for every integer u≥4m,

    log Z_{2u} ≥ c′ L (q/4)^(u/(6m)) − 6 .                            (12)

At any fixed physical period ≥8 approached by these even periods the log heat is at least linear in L. At the logarithmic period in (4), compatibility requires C_*≥12(1−δ)/log(4/q). Neither is an upper estimate.

Take the countable local algebra generated by W, its rational translates and reflections, optionally adjoining other bounded mark families. In the subsequential raw law W has strongly continuous spacetime translates by the deterministic bound. The factorial rounding changes D by o(1) in supremum norm. Its reflected norm squared is q, and the time difference has zero mean in every time phase. More quantitatively the conditional squared norm q_z is ≤16/729. Indeed ΔW is itself a unit-bounded future mark. Translate it back by 2−h in the limit with rational 0<h<1 and use the positive contraction semigroup. The vector of D is obtained from this unit-ball vector by applying exp[−(2−h)H_z](1−exp(−H_z)). Let h↓0 to get q_z≤max_{0≤x≤1} x⁴(1−x)²=16/729. Thus the actual boundary limits in §3 with a nonempty vacuum complement and simple time vacuum have probability at least 729q/16. In fact with (4) on **this same sequence**, such phases also have spacetime translation invariance and the edge (8). For W and its products, the deterministic translation bound survives even in individual phases on a countable dense set. This supplies a nontrivial continuous local observable system, without identifying it with the full continuum Yang–Mills observables.

## 5. Decisive controls and sources

A global fair sign multiplying the probability space as a constant extra reading leaves all spatial and temporal differences of that sign zero. Equivalently a two-state transfer with second eigenvalue exp(−a/L²) costs at most log 2 in log heat and converges to a static sign. Thus (8) alone cannot establish rank one of the unconditioned zero space. The high-end packet comparison itself is gapless by [singlet15](singlet15.md), so a lower bound on (9) alone is also inadequate. The crucial unproved comparison is ordinary (4) at the same physical tuning as a surviving probe, together with the physical and Euclidean identification of the resulting full observable family. No claim about every compact simple group.

Prior search at handoff 05464a7ddeedf67555cbdf8a58310850cfff09bb included the research record, [P17.2–4](phase17.md), [D17.1–4](scalar17.md), [H16.1](physical16.md), [C11.1](cylinder11.md), [B14.1–4](band14.md), [MP29 §§1–2,4](packing29.md), [GA30.1–5](activation30.md) and the signed and common-frame inputs cited above. P17 uses the short seed and diagonal comparison and explicitly leaves “finite-volume phase selection weight” undetermined. (1) uses the paid Perron diagonal and both legs instead. BL27 credits Barry Simon and Laurence Yaffe and Sourav Chatterjee for straight-line contraction methods. Main GitHub code queries for phase selection, ergodic decomposition with Wilson, and vacuum uniqueness with Yang returned no matching material. The open PR query for Wilson and vacuum included the existing ym4d open gate, already flagged in the goal. This is a limited search.

Primary sources consulted for scope, with no continuum result imported:

* Jakob Yngvason, [On the decomposition of Wightman functionals in the Euclidean framework](https://doi.org/10.1016/0034-4877(78)90023-X), abstract only, uses a Euclidean invariant measure on tempered distributions. Here the countable raw bounded algebra and the finite slice realization are proved separately.
* Hao Shen, Rongchan Zhu and Xiangchan Zhu, [A stochastic analysis approach to lattice Yang–Mills at strong coupling](https://arxiv.org/pdf/2204.12737), (1.1)–(1.3), Theorems 1.2, 1.4 and Corollary 1.6. Their SU(N) assumption is |β_source|<1/[16(d−1)] with Nβ_source Re Tr, i.e. β_here<1/12 at N=2,d=4. The ergodicity concerns stochastic dynamics and the lattice correlation result is outside (11).
* Sourav Chatterjee, [A scaling limit of SU(2) lattice Yang–Mills–Higgs theory](https://arxiv.org/pdf/2401.10507), (3.1)–(3.2), Theorem 3.2 and following paragraph. The three Proca fields use αg=cε, α→∞ and g=O(ε^(50d)) with a Higgs field. That action does not match the pure Wilson law.

The [exact finite diagnostic](matching35.py) exercises the opposite-gap power, the shorter Gram normalization, the single-boundary second moment and both Wick contractions before spatial filtering. It rejects deletion of the right transfer leg or the exchange term. No Wilson sampling, formal or independent check.
