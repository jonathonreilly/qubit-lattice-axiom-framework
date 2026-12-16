# Spatial closure release when the temporal fugacity is hard or exponentially small

R22 sector worker, 16 December 2026 UTC. Same-lineage working result conditional on PT20.1, H17.1, M19.1, S19.2, and MS21.1–5. We attack a different side of the four-fugacity square from MS21: the spatial cube fugacity can be **fully released**, with exact Perron-top equality at the temporally hard edge. This is not the full adjoint corner at unit fugacity in all orientations. No continuum matching or gap theorem.

## SR22.1: all-orientation simultaneous marks, including cube fugacity factors

Keep raw probability Haar and uniform reference face bits on the four-torus as PT20.1. Spatial side n, N=n³, temporal period P, V=NP, L=min(n,P); assume L≥6. All purely spatial cubes have fugacity z∈[0,1]; mixed temporal cubes have fugacities η_{ij}∈[0,η], η=max η_{ij}. Put α=6−3√3. For deterministic face set S and cube set A, initially positive fugacities, mark couplings β→0 on S, fugacities a_c→1 on A. Exactly, the partition ratio is the actual expectation of

    exp(β sum_{f∈S} h_f^b) prod_{c∈A} a_c^{-(db)_c}.

There is no full-volume penalty on the nonmarked complement. In every cut direction, arbitrary marked couplings/fugacities still give a PSD crossing. In the spatial bit Fourier basis v, the nonuniform crossing cube factors contribute product_p (1+(-1)^{v_p} a_p)/2≥0; shifting v by the crossing bit coboundary places the character d_s^*v on crossing bits. The bit averages on each raw quaternion link give exp(-t) cosh(t r) or exp(-t) sinh(t r), with even/odd nonnegative Gram coefficients, where r is the inner product of unit quaternions after gauge alignment. Products commute with the vertex gauge projection. The tangent cube factors are nonnegative multipliers. This is the full-bit PT20.1 crossing, not the partial-bit constrained RL21.1.

Apply S19.2 to all four axes. Copying a crossing slice and one endpoint of a tangent slice preserves the expected mark count of each orientation, separately for faces and cubes. The resulting terminal patterns mark all faces of orientation count |O| and all cubes of orientation count |Q|, with expectations |S|/V and |A|/V respectively. The unmarked terminal has partition ratio exactly 1. For any marked terminal, fix its entire b. M19.1's retained orientation forest gives k components with k−1≤|O|/2, and mutually independent probability Haar selected plaquette coordinates of number at least (4−k−3/L)V. Their signs are fixed and do not alter the one-plaquette integral ≤Cβ^(−3/2). Drop the other factors (all at most 1), average the reference b with mass 1, and use Z_{z,η}≥2^(−6V)Z_W and H17.1 for the true denominator. The per-volume log ratio is at most C+(3|O|/4+9/(2L))logβ. If only cubes are marked use k=1. The exact no-mark factor, and probability of any terminal mark ≤(|S|+|A|)/V, imply

    E exp(β sum_S h_f^b) prod_{c∈A} a_c^{-(db)_c}
      ≤ C^(|S|+|A|) β^[(3/4)|S|+9(|S|+|A|)/(2L)].             (SR22.1)

Each nonzero syndrome cube costs signed energy ≥α on its six faces. For A all bad, use S=union of their boundary faces of size ≤6|A|; no face occurs in more than 4 cube boundaries. Set

    v_L=C β^(9/2+63/(2L)) exp(−αβ/4),

with absolute C enlargeable below. We obtain, uniformly in all positions and all fugacities, for deterministic A with s spatial and q mixed cubes,

    Q_{z,η}(A all bad) ≤ (z v_L)^s (η v_L)^q.                 (SR22.2)

A zero fugacity is included by finite-cutoff continuity of the probability, since the closed b=0 contribution ensures a positive partition. This extends the all-fugacity-mark factor from RL21 (spatial code constrained) to the full joint model.

## SR22.2: spatial defect geometry and an improved mixed-component rate

A dual edge of one spatial cube is in the time direction; call it vertical. Mixed temporal cubes correspond to horizontal dual edges. The full D=db is a mod-2 coboundary and its dual graph is Eulerian (every vertex even degree). A component containing a marked vertical edge lies in one of two cases:

* If it has no horizontal edges, it is precisely the whole vertical line of P distinct edges, since all its vertices are even. Its marked probability is at most (z v_L)^P.
* Otherwise an Eulerian circuit has at least two vertical edges and two horizontal edges: with just one of either group, the signed net displacement in that coordinate is ±1, impossible on periods ≥6. If size <6, the circuit lifts without winding and has even length, hence it is precisely a 4-edge elementary vertical-horizontal square (no repeated edges, no 2-cycle). Larger components have size k≥6. Rooted connected edge supports of size k number at most 14^{2(k−1)}, by length-2(k−1) rooted adjacency tree walks. Using (SR22.2) and z,η≤1, their total probability is bounded by C z²η² v_L⁶ for sufficiently large β, uniformly in L≥6 (enlarge C, then v_L<1/C eventually).

We also bound the 4-edge square at this *same* stronger exponential rate. The four primal cubes incident to its dual square share its primal central face, and their other five faces each are 20 distinct faces. This incidence is exact for periods ≥6. Write h(θ)=1−cosθ, θ∈[0,π] the signed angle on the central face. For each bad cube the other five angles sum to ≥π−θ. Their h-sum is at least 5h((π−θ)/5): if all ≤π/2 use Jensen, otherwise one costs ≥1>5h(π/5) (the latter is <1, since cosπ/5=(1+√5)/4>4/5). Thus the actual union of the 21 marked faces costs ≥h(θ)+20h((π−θ)/5). The elementary inequality h(x)≥4x²/π² for 0≤x≤π/2 follows from monotonicity of sin(x/2)/(x/2). By splitting θ into intervals [0,π/3], [π/3,π/2], [π/2,2π/3], [2π/3,π], the lower bounds on this sum are respectively 320/225, 1/2+4/5=13/10, 1+80/225, and 3/2. The minimum is 13/10. Since 6α/4=3α/2<13/10, (SR22.1) applied to the 21 faces and 4 cubes gives each elementary square event cost at most

    C z²η² β^(63/4+225/(2L)) exp(−13β/10) ≤ C z²η² v_L⁶.

There are only boundedly many such squares at the specified root. The first display uses the exact mixed-mark exponent (3/4)·21 + 9(21+4)/(2L). The weaker v_L⁶ polynomial more than covers it. Consequently every specified vertical dual edge, without conditioning on its component or on absence of other components, satisfies

    Q_{z,η}(edge bad) ≤ (z v_L)^P + C z²η² v_L⁶.              (SR22.3)

The improvement 6α/4>α uses the actual shared-face energy for the shortest mixed component, not four independent cube probabilities or merely a count of the marked defect slots. It is a lower bound on action in an event, not a claim that any relaxation minimizer is attained by actual fields. All constants depend only on the fixed dimension/group, not z,η,n,P.

At η=0, every syndrome component is exactly a pure vertical line; this is also an exact conservation law d_s b_s(t+1)=d_s b_s(t) from the temporal closure equation b_s(t+1)+b_s(t)+d_s c(t)=0. The spatial defect cost is then extensive in the period even for one spatial syndrome.

## SR22.3: spatial softening log pressure and actual Perron normalization

Let Z_z(P)=Z_{z,η}(P), fixing all temporal η_{ij}. The notation Z_0 means spatial hard only (not η=0). Differentiating the finite positive polynomial in z for z>0 gives ∂_{log z} log Z_z(P)=E |D∩vertical|. There are NP vertical dual edges. Integrate (SR22.3) in z from zero, keeping the original finite-volume normalizers; convergence at zero is legitimate since positive b=0 mass survives. For n,P≥6 we obtain

    0 ≤ log[Z_z(P)/Z_0(P)] ≤ N(z v_L)^P + C NP z²η² v_L⁶.    (SR22.4)

In particular the two powers of each fugacity are retained after integration; no long-probe volume error is added. At fixed n,β,η,z first let P→∞ in compact PSD trace powers, by PT20.1, with nonzero largest eigenvalues λ_z,λ_0. Then L=n eventually and (SR22.4) gives

    0 ≤ log(λ_z/λ_0) ≤ C N z²η² v_n⁶.                       (SR22.5)

No differentiability or simple top assumption for the limiting operator was used. For η=0 this proves λ_z=λ_0 exactly, throughout z∈[0,1]. For nonzero spatial syndrome s=d_s b, the compressed operator at η=0 is a true invariant block. Choose a marked cube in s; its vertical line appears in every path in that block. Then (SR22.3), with η=0, bounds its true trace by (z v_L)^P Z_z(P) for every P≥6. Taking P→∞ at fixed parameters proves the sector bound

    ||Q_s T_z Q_s|| ≤ z v_n λ_0         (s≠0, η=0).         (SR22.6)

Here Q_s is the multiplication by that syndrome indicator, not magnetic cohomology. For z=0 the nonzero-syndrome block is the zero operator. For z>0 and large β, these additional sectors have lattice transfer energy ≥log(1/(z v_n)), even at arbitrary spatial volume. This is a genuine energy cost for the released spatial-syndrome states at the temporally hard endpoint; it implies nothing about low modes within s=0.

## SR22.4: decoded magnetic-zero block with its own top, not the full ratio

Write B_z=G_0 T_z G_0 with the **same** nearest-closed preferred-bit decoder G_0 as F20/FF20/MS21, independent of z and the sampled b. The actual kernels are positive and monotone pointwise in spatial z, since T_z=M_z^{1/2}C_η M_z^{1/2} and only the spatial multiplier M_z changes. All B_z are compact PSD. On the common full joint slice space, their nonzero spectra agree with those of C_η^{1/2}G_0 M_z G_0 C_η^{1/2}, which are Loewner increasing in z. Thus their tops r_z are nondecreasing (the original B_z need not be Loewner increasing). In the trace path expansion the extra contributions from spatial defects in the decoded-zero trace are a subset of the extra full contributions. Hence for u≥6,

    0 ≤ Tr B_z^u − Tr B_0^u ≤ Z_z(u)−Z_0(u).

Use MS21.4–5 at spatial z=0 with all temporal fugacities, writing ε,δ ≤ C N exp(−cβn) for the adjacent true-class mismatch and decoder-disagreement bounds respectively, uniformly at fixed n large β and all periods≥6. The constant true magnetic-zero trace fraction is ≥(1−u ε)/8, and the symmetric-difference probability with the decoded-zero event is bounded by uδ in the actual full law. Thus p=(1−uε)/8−uδ is a lower bound for Tr B_0^u/Z_0(u). In addition, the stationary pair argument of MS21 proves r_0≥(1−ε)(1−2δ)λ_0, with its actual within-true-zero block bound. These are known **only at z=0**, precisely where MS21 holds; we do not condition spatial-soft marks on a small unknown block.

Assume p>0 and ε<1,2δ<1. Combining with SR22.4–5, put L=min(n,u), E=N(z v_L)^u+CNu z²η² v_L⁶, A=C N z²η² v_n⁶. Then the actual decoded-zero normalized heat M^B_z(u)=Tr B_z^u/r_z^u obeys

    [(1−ε)(1−2δ)]^u exp(−u A)
       ≤ M^B_z(u)/M^B_0(u) ≤ 1+(exp(E)−1)/p.               (SR22.7)

The lower bound uses r_z≤λ_z and r_0's lower bound separately from Tr B_z^u≥Tr B_0^u; the upper uses spectral monotonicity r_z≥r_0. In the hard temporal case η=0, there is a strict strengthening. Since G_0 commutes with all Q_s and the transfer preserves s, (SR22.6) bounds the extra syndrome blocks of B_z by z v_n λ_0. The s=0 compression of B_z is precisely B_0, independent of z. Once z v_n<(1−ε)(1−2δ), therefore r_z=r_0 **exactly**, and the lower bound in (SR22.7) can be replaced by 1, not a slack approximation. This argument does not infer top equality from a finite-period trace fraction.

For β→∞, n=exp(cβ+o(β)), u=exp(dβ+o(β)), c,d>0, all z∈[0,1] are allowed if η=0: E→0 and p→1/8. This includes the hypothesized physical exponential box aspect (not a matching assumption). More generally take η≤exp(−aβ+o(β)), a>0. Then a sufficient strict inequality for the same spatial-release comparison, uniformly z≤1, is

    2a+3α/2 > 3c+d.                                         (SR22.8)

Indeed N(z v_L)^u vanishes superexponentially; Nu z²η² v_L⁶ has the required negative bulk exponent and v_n≤v_L. No borderline estimate asserted. With additional spatial z suppression the inequality gains twice that exponent. For comparison at the fully isotropic adjoint unit fugacities z=η=1, this argument still requires 3c+d<3α/2 and does not pass the putative one-loop scale. In particular SR22.7 is genuinely stronger along the hard side and nearby, but it retains the extensive Nu penalty for small mixed virtual loops; it is not an all-soft comparison. REn21 may additionally compare the fixed true-zero spatial-hard block's temporally softened heat with its hard-temporal heat in its own regime; MS21 gives the decoded match. No such chain yields a passing continuous seed on the physical trajectory by itself.

## Controls and source/replication scope

Retaining a tensor factor of independent gapless continuous Gaussian oscillators leaves spatial-defect conservation and all sign-sector comparison ratios unchanged (its normalized heat multiplies both numerator and denominator). For example the genuine Gaussian transfer in LG21.7 at mass m=1/n has ω_min∼1/n and at u/n→constant normalized heat bounded below by 1/(1−exp(−constant))>1. Thus even exact equality of the spatial-soft and spatial-hard block tops at η=0 would not exclude gapless continuous dynamics.

The concrete use of the separate saved readings is a simultaneous mark cost over all four orientations and a common-period pressure difference, not conditional independence of spatial and temporal defects. OpenAI math pin d8a83e95f2784780115951f4e26343f0de305676, Euclidean intro.tex 12–118, arithmetic main.tex 432–520,2013–2064,6991–7084, adelic 368–459, simultaneous 683–864 and Dedekind 444–512,5813–5970, as recorded in magnetic21/reading-openai: exact weighted labels, shared loss, and no free copy multiplication. Separately Alpöge November remark.pdf pp.1,4 items 8–10,12,14–16, and distinct December project-zeros primary check/source pages and unofficial mirror e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92 modules M40988,M29208,M71675,M56340,M62381,M98999,M13249,M58923,M87040,M80051 (exact partial reads in magnetic21/reading-alpoge). No fresh source retrieval in this worker, no official mirror byte comparison or replay, and no arithmetic theorem used. For independent full experiments the marked probabilities multiply and pressure/normalization costs add; there is no independent time-slab assumption in the persistent-line cost, no independent face cost in shared-face angle bound, and Hölder branches are deterministic copies at the **same** original periods. Reproducible [finite diagnostics](sector22.py) check geometry, mark/count exponents, exact conservation in a reduced convolution transfer, actual Perron-top normalization, and massless control. Same-lineage finite diagnostics do not verify the proof.

Next: stay inside full spatial-soft transfer and attempt local connected control of mixed component pressure versus the true top to remove the Nu charge in SR22.4–7, or an independent continuous limit/witness. The exact endpoint conservation does not persist at positive mixed fugacity, and the spatial-hard and temporal-hard extensions cannot be combined by monotonicity: the interior has mixed components absent on both axes. SU(2) matched continuum and the full compact-simple-group theorem remain open.
