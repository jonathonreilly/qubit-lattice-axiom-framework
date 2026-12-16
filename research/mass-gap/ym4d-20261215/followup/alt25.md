# Finite curl spreading and spherical-cut squeeze of the actual compact virtual saddle

R25, 16 December 2026 UTC, same-lineage working derivation using SR22.1, VT23, RC23, TS24, SS24, PS24 and their original normalization/decoder hypotheses. New result: the exponential stationary rate of the single fixed spatial face-syndrome block is squeezed between 77/50=1.54 and 79/50=1.58, versus [1.48,1.89605] in R24; and the full-strength two-slice tube already has a compact strong-curvature contribution exponentially dominating the all-weak central-face chart (TS24 had this only for ell>=3). This is an actual nonperturbative activation estimate, not a solution of the connected subtraction. It does **not** prove that the minimizing field is Abelian, or that this rate governs the full soft-fugacity dynamics.

## AS25.1. A finite-support commuting trial with exact curl, not a plaquette relaxation

Use positive oriented d-dimensional lattice 1- and 2-cochains, with the real discrete exterior derivative `d` and its counting-measure adjoint `d*`. Write `Ddim` for dimension below. Start with the unit 2-cochain b on a single plaquette f (Ddim=3), or on two identical adjacent-time spatial plaquettes f_0,f_1 (Ddim=4). Write Delta for the componentwise positive nearest-neighbor Laplacian, S=2 Ddim I+Adjacency (where adjacency sums the 2 Ddim unit shifts of each component), L=S/(4 Ddim)=I-Delta/(4 Ddim). Form the integer 1-cochains

    a_0=d*b,
    a_(m+1)=S a_m+(4 Ddim)^(m+1) d*b,
    F_m=d a_m.                                                   (AS25.1)

These have finite support, independently of n, beta and period. All nonzero link angles of the trial are `s a_m(e)/c_m` for a prescribed central ordinary angle s and `c_m=F_m(f_0)`, realized as commuting SU(2) quaternions in a fixed imaginary axis, so the actual ordinary face holonomies are exactly exp(i s F_m(p)/c_m). There is no approximation by independent plaquette coordinates. On a finite torus use an injective copy of the fixed support, with an enclosing contractible rectangular patch including a one-cell empty collar. The target flips convert the ordinary face cost h(s)=1-cos(s) to 1+cos(s). Put `K_m=sum_(p outside targets) F_m(p)^2/(ell c_m^2)` where ell is number of targets and symmetry gives the same c_m on each. The exact trial signed energy obeys

    E_signed/ell <= 1+cos(s)+K_m s^2/2,                         (AS25.2)

using h(x)<=x²/2 on all other faces, valid at arbitrary real trial angles. No expansion of the actual random field is used.

For Ddim=4 and ell=2, the raw four-link circulation `m=0` gives K_0=1, thus no quadratic sign-flip gain. The single exact smoothing step m=1 gives c_1=96, 56 nonzero 1-coordinates, 208 nonzero 2-coordinates, K_1=43/48. Taking s=3/4 and cos(s)<=1-s²/2+s⁴/24 gives

    E_signed/2 <= 2-(1-43/48)*(3/4)^2/2+(3/4)^4/24
               = 2-33/2048.                                  (AS25.3)

The whole calculation is a short integer convolution, checked in alt25.py. This is a strictly unstable full-strength compact saddle, not the bare one-plaquette four-link trial extended in TS24.2 (that trial was only useful for ell>=3). The m=1 trial reads links also just outside the two central slices, including temporal links; we account for these below.

For Ddim=3 and ell=1, the static trial m=10 has c_10=481768131024, K_10=827659079378237268757/1611809250488597439504=0.513496916..., 3564 nonzero 1-coordinates, 6093 nonzero face coordinates. Taking s=19/10 and the eighth-degree upper Taylor bound on cos (the following alternating tail is decreasing), AS25.2 is strictly less than 161/100. One can rigorously improve the asymptotic rate further, choosing each m **fixed first**. On the infinite cubic lattice, Fourier transform of the finite support a_m gives

    F_m/(4 Ddim)^(m+1) = (1-L^(m+1)) Pi b,
    Pi(k)=d(k)d(k)*/Delta(k) for k!=0.                          (AS25.4)

This uses the elementary contraction/wedge identity d*d+dd*=Delta on lattice cochains; positive Delta(k) except at one zero-momentum point. On 2-forms Pi(k) is the orthogonal projector onto the image of wedging by the nonzero difference vector, of rank Ddim-1. Its multiplier lies in [0,1] and 0<=L(k)<1 for k!=0. By dominated convergence of Fourier L², the scaled cochain converges in l² to Pi b. For a singleton b, symmetry of lattice directions and rank/trace give `<b,Pi b>=2/Ddim`, while `||Pi b||²=<b,Pi b>` by orthogonal projection. Consequently K_m->Ddim/2-1=1/2 when Ddim=3. It follows that the infimum of these fixed-support static trial upper energies is no greater than

    1+cos(19/10)+(19/10)^2/4
       <= 6368039429441/4032000000000 <79/50.                   (AS25.5)

This is not a continuum Maxwell approximation: the Fourier computation selects deterministic finite-support integer curls which are then exponentiated into exact compact link configurations, and the central trigonometric term is always kept at full strength. Convergence of actual random fields to a Gaussian or projection is neither used nor inferred.

## AS25.2. Legitimate common-exterior gauge/surgery and both true normalizers

For every fixed trial m, its finite support can be gauge-changed beforehand so its nonzero link angles avoid a chosen spanning tree of the enclosing patch. Indeed, first take a tree in the connected outer boundary graph of the rectangular patch (all those trial angles are zero by the empty collar), and extend to a spanning tree of the full patch. Let a vertex scalar q be the integral of the trial oriented link angle along this rooted tree, root value zero. Then `a'=a-dq` vanishes on tree edges, has the same curl as a, and q=0 on every boundary vertex. Extend q by zero outside the patch; neither the exterior nor crossing-boundary trial edges are changed. Thus the modified links E, possibly many but a fixed finite number, exclude the entire spanning tree. Ordinary patch plaquette holonomies near I imply all links in this exterior-only tree gauge are within C_m eps of I, by the fixed finite filling argument in TS24.1. This construction is essential: a large trial support not gauge-adjusted to an exterior tree would generally not satisfy the hypothesis of TS24.2.

For the fixed two-slice trial in Ddim=4, retain the actual path representation and both true Q=Q_(G,u) and Q_(G,infty) of TS24, in the hard temporal, neutral true-zero, decoded-zero sector A_G. The patch is finite also in time and the finite-period wrap can be chosen outside the patch. On this contractible patch absorb the hard-flat signs by their vertex primitive as in PS24.1, which is independent of SU(2) link variables; temporal gauge links are explicitly included in the Haar path representation. Modify E in the above common tree gauge by left multiplication by their deterministic trial quaternion, then undo the tree/sign gauges. This is invertible conditional Haar surgery at fixed c bits and unchanged tree/exterior. It is allowed to change temporal gauge links because their reference variables are probability Haar, and c bits and their flat constraints stay fixed. For each modified spatial slice j, the number of preferred spatial bits that can change is at most `k_j=4 |E_spatial,j|`, fixed and finite. Use TS24.1's exterior witness with `ceil(m_witness/2)-k_j` unaffected errors in a dual winding component of length m_witness>=n. For n sufficiently large (n>2 max k_j), its upper p_k is the same expression as TS24 with k replacing 16. The simultaneous true uncompressed marks hold as before, because affected selected mark sets on distinct slices are disjoint. On the complement of this exterior witness, every completion remains decoder zero. Compression and fixed-cutoff stationary transfer as RC23.2 show bad-witness probability tends to zero faster than exp(-C beta) on n=exp(c beta+o(beta)), u=exp(d beta+o(beta)), c,d>0, for any fixed k and C. For the fixed list of spatial and temporal patch faces, eps=beta^(-1/4) and MS21.3/TS24.1 give actual probabilities of eps-nonsmallness o(1) in both true normalized laws. All constants may depend on fixed m,ell. Thus the joint good event J on the original path has probability 1-o(1), and its Haar-surgery image stays in the decoded-zero domain. Triangle inequality for quaternion products gives trial signed-action error O_m(eps) on the image, with all unchanged faces cancelling exactly. Applying the actual positive lower transport of TS24.2 to W_2=prod_(j=0,1) exp(-2 beta Re U_f(j)) and AS25.3 proves

    E_Q W_2 >= exp[-2 beta (2-33/2048+o(1))]                  (AS25.6)

for **each true normalization**, finite thermal and stationary. On the event both central faces have h_f<=gamma/4, gamma=33/2048, W_2<=exp[-2 beta(2-gamma/2)]. Its fraction under the true normalized tilted law W_2 dQ/E_Q W_2 is <=exp[-2 beta(gamma/2-o(1))]->0. Together with TS24.4, full-strength tilted mass lies outside the ordinary all-weak-central chart for every fixed ell>=2. No claim for ell=1: the corresponding bare one-target d=4 trial has K_0=5/4 and singleton Fourier limit K_infty=1, where the quadratic gain vanishes. One must not infer a single-time compact instability from this computation.

For Ddim=3 and ell interpreted as the entire long period, use the same pre-gauge-changed static trial in each spatial slice, with the common exterior tree (unchanged tree links on every slice). Apply PS24.1 exactly: absorb flat temporal bits, align root holonomies over the entire period, and choose the trial's imaginary axis along the root wrap holonomy (or fixed axis at central wrap). This axis commutes with the wrap and depends only on unchanged temporal and tree links, even when the period tends to infinity. Each spatial slice is selected for transport iff its robust exterior decoder witness from the preceding paragraph fails. The map is a simultaneous conditional Haar bijection preserving support; no good event imposed at every time. On a good slice the transformed spatial signed action cost is at most the exact static trial energy E_m plus O_m(eps). The good crossing cost of temporal faces touched by the modified links is O_m(eps²), since both slices use the same trial angle for each such edge in the wrap-compatible chart and corresponding temporal endpoint links are within C_m eps of the common root link. Bad slices/crossings have bounded cost C_m regardless of volume and period. The RC23.1 generating-function/PS24.2 Jensen argument bounds their per-slice expected occupancy by O_m(tau_P+p_k+p_eps), tau_P=P^(-1)log(Tr A^P/Tr A_G^P). Hence the exact full-period trace ratio for W_P has logarithmic rate >=-beta[E_m+C_m(eps+tau_P+p_k+p_eps)]. Take the trace-root limit P->infinity at fixed n,beta **first** to obtain `||D_0,f||/r_G`, using VT23.1 including one insertion at every slice, with tau_P->log(r/r_G)<=4delta as PS24.2. On n=exp(c beta+o(beta)), take beta->infinity next **with fixed m**, and only then use AS25.5 (choose m large enough for the desired fixed energy tolerance, then beta large enough for that m). The conclusion is

    limsup_(beta->infinity) -(1/beta) log(||D_0,f||/r_G)
        <= 1+cos(19/10)+(19/10)^2/4 < 79/50.                 (AS25.7)

No uniform constants in m, no growing-patch DLR assumption, and no interchange of the two actual top normalizers. The construction is strictly within the precise spatial adjacent-pair syndrome and constant-neutral virtual block of VT23.1. If spatial fugacity enters the block the explicit scalar z² multiplies the ratio as there.

## AS25.3. Spherical-cut lower certificate, not a decoupled cube-angle count

For the exact adjacent-pair syndrome (and not arbitrary other syndromes merely containing the pair), take the dual cubic graph whose vertices are coordinate cubes. Let A=(0,0,0), B=(0,0,-1), with the edge between them dual to f. Use the following exact integer vertex potential a, constructed by the same smoothing recurrence as AS25.1 but in Ddim=3 on 0-cochains:

    a_0=1_A-1_B,
    a_(j+1)=(6 I+Adjacency) a_j+12^(j+1)(1_A-1_B), j=0,...,9,
    a=a_10, a(A)=120442032756.                                (AS25.8)

It has 1782 nonzero coordinates, is odd under z->-z-1, positive precisely on its nonzero half-space z>=0, maximum a(A). For each positive distinct level l, the set S_l={c:a(c)>=l} includes A and excludes B; its union-cube boundary contains f. All 138 such level-set boundaries, and by reflection their negative counterparts, are cubical two-spheres. This last finite geometric property is certified by exhaustive exact integer incidence checks in alt25.py: each boundary edge has precisely two faces, the face adjacency graph is connected, every boundary vertex link is a single cycle, and V-E+F=2. A connected closed cubical 2-manifold of Euler characteristic 2 is a sphere (orientability also follows from being a union-cube boundary). The check is included as an explicit finite certificate, not as an independent/formal verification. All support lies in a fixed patch, e.g. n>=40 suffices for no periodic aliases.

On the boundary of any such spherical cube union the unsigned ordered, based, transported product of face holonomies is the identity. One way to see this is to remove one face, choose a tree/cotree in the resulting simply connected surface and cancel each oriented edge with its opposite in the based product; restoring the removed face closes the identity. Equivalently the product relation of facial words on a cellulated sphere is the identity in the edge path free group after conjugating each based face word. For the signed product, central sign factors commute with all transports, and multiply to -1 since by Z2 Stokes the sum of signed cube parities in S_l is odd (exactly one of A,B). Thus bi-invariant angular triangle inequality gives sum of boundary signed face angles >=pi. This argument specifically needs sphere topology, not a surface with unknown commutator holonomies around handles.

Let theta be the common central signed angle, s=pi-theta. Normalize potential by a(A). Assign weight `(l_i-l_(i-1))/a(A)` to each positive superlevel boundary, l_0=0, and the same to its reflected partner. Each noncentral face angle t_p then has total incidence weight `w_p=|a(v)-a(v')|/a(A)` on its dual edge, by exact finite coarea, because positive and negative level boundaries both count with their respective gaps. The central weight is 2 and the sum over all cuts yields

    sum_(p != f) w_p t_p >= 2 s.

There are 6050 distinct off-central faces with w_p>0; all are within the fixed spatial support. The check independently enumerates the weighted cuts and matches each weight to the corresponding potential difference. Set K=sum w_p², J=sum w_p⁴. Exact rational values are

    K=1633563704622535988509/201476156311074679938,
    J=13753703113099945693492262443053317404184293/
      2922670192455691025936009267126098057236768,
    max w_p=2788242778/3345612021.

Use RP22's globally valid tangent h(t)>=b t-b²/2-b⁴/12 on [0,pi] for b in [0,.7]. Choose b_p=2s w_p/K, with max bound 2(22/7)max w_p/K <7/10 verified rationally. The resulting total lower energy on the 6051 marked faces is

    h(theta)+sum_(off) h(t_p)
        >= 1+cos s+2s²/K-4J s⁴/(3K⁴)
        >= 2-A0 x+B0 x²-x³/720 =F(x),                       (AS25.9)
    x=s² in [0,10], A0=1/2-2/K, B0=1/24-4J/(3K⁴).

At x0=99/25, Taylor expansion of this exact cubic has square coefficient `B0-x0/240-(x-x0)/720>0` throughout [0,10], checked rationally. Thus `F(x)>=F(x0)-max(x0,10-x0)|F'(x0)|>77/50` (the rational lower bound is 1.5401839548...). These are global supporting tangents: no assumption of angular alignment, weak angles, independent cubes, or commuting actual fields. Exact parity is crucial: if another bad cube enters one spherical cut the product might be +I. The identity field with only central negative sign still costs 2, an immediate upper control against indiscriminate >2 lower actions.

Apply SR22.1 to all 6051 such marked spatial faces per slice, with no marked cube fugacities; all these face sets in distinct slices are disjoint. The event of the exact VT23.1 fixed syndrome on every slice obeys

    sum_mu Tr D_mu,f^P/Z_(1,0)(P) <= v_cut,L^P,
    v_cut,L=C beta^[(3/4)6051 + 9*6051/(2L)] exp[-(77/50) beta],
    L=min(n,P).                                                (AS25.10)

C depends on the fixed cut system, not on n,P,beta. Polynomial factor is much larger than SS24.2; this is an asymptotic result, not a claim of better numerical bounds at moderate beta. The actual Perron norm and finite-period common trace Hölder VT23.5–6 now use q_inf=z² v_cut,n/(1-2delta) and q_T=z² v_cut,L p_u^(-1/u), with p_u eventually >=1/16 as there. At fixed cutoff take P->infinity before n,beta. The upper Perron inequality gives liminf of negative log virtual ratio divided by beta >=77/50. Combining with AS25.7 therefore gives the strict new bracket

    77/50 <= liminf activation <= limsup activation <=
       1+cos(19/10)+(19/10)^2/4 < 79/50,                     (AS25.11)

for the stationary unscaled D_0,f/r_G of VT23, on any c>0 exponential spatial window n=exp(c beta+o(beta)). This does not establish existence of a limiting activation or the exact minimum. The ell-tail obligation of VT23 becomes `(M+1)*(77/50)>3c+d`, only with this precise virtual-face syndrome and fixed M. The improved normalized relative second moment on the alternating-link collar also follows by replacing SS24's first-moment upper rate with 77/50: for ell>=2 the TS24.6 lower second moment gives log relative second moment >=(22/25-o(1))*beta ell; for ell=1 the SS24.3 lower cost 289/100 gives >=(19/100-o(1))*beta. This argument retains both true separate normalizers and their distinct limits. It does not compare either local saddle's connected subtracted pressure.

## Scope, controls and source record

The exact spherical-cut and integer-curl diagnostics above are same-lineage checks. They do not independently verify the inherited actual Wilson mark/decoder bounds; nor does the Fourier trial on commuting fields show a general full-group compact saddle minimizer. Raw variance and activation rates alone do not control a connected thermal-minus-Perron difference, whose leading terms might cancel (or might not). Each actual law uses its own Q denominator; fixed-patch surgery is a deterministic pushforward, not another independently sampled Wilson field. For k independent complete periods, relative variances of sample means divide by k, and the stated tilted-law log second moments add for independent copies. Repeated windows from one correlated path are not independent copies. The independent compact gapless toron and Gaussian controls of AT23/VT23, and the coupled slow-color AB24.8, remain counterexamples to any inference from local compact costs to a positive physical edge. One cannot discard all but the weak-chart tilted mass at ell>=2; nor can one infer large normalized heat change from the two true diagonal estimates.

Reuse the exact saved source record TS24/PS24 (OpenAI Euclidean and arithmetic tensor geometry, adelic and simultaneous comparison, and Dedekind applications at openai/math pin d8a83e... locations in R24-REPLAY; separately Alpöge original alpo.ge/remark.pdf pp.1,3,4 and December collaborative project-zeros original/selected mirror module reads e4d4ff2... as recorded). This worker did not freshly retrieve those texts, did not compare mirror bytes to official archive or replay Lean. The analogue here is compatible common-coordinate finite support and common-period comparison **with all loss counted**, and distinct multiplicity/replication control, not a number-theoretic theorem transferred to Wilson. Fixed-length exact shearing and cut marking retain actual denominators, not a hypothetical independent-field product.

Next concrete obligation: save the weighted cut system as a sharper restriction on **tilted** core curvature, compare the two actual nonlinear saddle neighborhoods after true thermal-vacuum normalization, or derive an independent physical heat/collective estimate. The small bracket on activation pins where compact saddle mass must be accounted for; it cannot resolve the much larger hypothetical physical exponent 3c+d. Merely sharpening this exponential rate cannot suffice. No nontrivial matched isotropic SU(2) construction, unique physical vacuum, or strictly positive physical spectral lower edge follows; full general compact-simple-group Yang--Mills remains separate.
