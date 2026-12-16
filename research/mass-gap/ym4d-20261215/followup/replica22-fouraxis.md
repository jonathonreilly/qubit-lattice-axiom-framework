# All-axis elementary-shell cost narrows the spatial-release rare-component exponent

16 December 2026, R22 follow-up to RP22 and [sector22](sector22.md). Same-lineage. Actual full augmented Wilson joint bit model of PT20.1/SR22.1, homogeneous spatial cube fugacity z, mixed orientation fugacities eta_ij with eta=max eta_ij. This improves the *quantitative* spatial-release corner SR22.3–8 but not the exactly hard-edge conclusion or the missing continuous-sector normalized estimate. All periods n,P>=10, spatial N=n^3, V=NP, L=min(n,P), beta sufficiently large absolute for upper bounds. The pure-line argument and endpoint equality of SR22 for shorter periods remain unchanged. Same signed-cube geometry and actual simultaneous mark estimate SR22.1 used as inherited inputs.

## AF22.1: genuine four-axis square cost

Use the central primal face p=[0,1]^2 in coordinate plane (0,1) at transverse coordinates zero; axes may of course be permuted. The elementary dual square of bad cubes consists of the four primal 3-cubes A around p, in directions +/−2,+/−3. They have twenty exclusive noncentral faces: four faces parallel to p and sixteen perpendicular faces (each boundary edge of p extends along one of the four transverse signs). As in RP22.1, for each noncentral face f continue its cube inward-to-outward across f in the same three-dimensional coordinate subspace. The twenty continuation cubes B are distinct, with original-face intersection exactly {f}; among their one hundred other face-slots, 84 distinct faces have incidence one and four have incidence four. The latter four are precisely the translates of p immediately beyond each of its four boundary edges (parallel continuation of p in its own plane). This can be seen by separating continuations parallel to p (four, five new exclusive faces each) and perpendicular to p (four groups of four, each group shares the single translated p and has sixteen other exclusive faces). Different groups meet only on subfaces of dimension <=1; none of the new faces belongs to A. Total number of faces S in the old+new union is 21+88=109. Every period >=10 so the small integer-patch incidence is unchanged on the torus. Exact coordinate enumeration is in the diagnostic.

By RP22.1's large-angle argument, if any original noncentral angle exceeds pi/2 then original energy >=2. Otherwise, on each continuation cube, the signed chordal triangle inequality (even OR odd cube) bounds sqrt(h(t)) of its original noncentral face by sum of the five other sqrt(h)'s. Split new faces by their actual incidences and apply Cauchy--Schwarz; the denominators are 5 for parallel and 8 for perpendicular original faces. Thus each bad cube of A contains its common central angle theta and five exclusive noncentral angles with effective action weights

    w=(6/5,9/8,9/8,9/8,9/8), K=sum 1/w=79/18, J=sum 1/w^3.

All geometrical statements are local even if a continuation cube is itself bad or belongs to another component. With s=pi-theta, use the same global tangents h(t)>=b t−Phi(b) and Phi(b)<=b²/2+b⁴/12 for b<=.7 as RP22.1 for the weights w. Choose a=s/K and b=a/w for each weight: pi/(K*min w)<.7 verifies the tangent domain for every s<=pi. Summing the four estimates and cos(s)>=1−s²/2+s⁴/24−s⁶/720 gives total action

    E_S >= 2−(1/2−2/K)s²+(1/24−J/(3K⁴)−s²/720)s⁴.

Now 1/2−2/K=7/158<45/1000 and J/(3K⁴)< 4/1000 (more sharply <32/10000). For s<=2 the quartic coefficient exceeds 32/1000; for s>=2 it exceeds 23/1000, so the latter domain gives energy >=2. Square completion in the first gives

    E_S >= 2−(45/1000)^2/(4*(32/1000)) > rho4=248/125=1.984.   (AF22.1)

The tighter bound J/(3K⁴)<32/10000 is used for the first quartic coefficient: 1/24−.0032−4/720>.032. Both constants are certified with rational arithmetic. No extra marked-cube fugacity was charged for these additional face actions. The signed action of the identity field with only one central face bit negative is exactly 2, a control against any universal shell action bound >2.

## AF22.2: all smaller components without case-by-case shapes

A full bad-cube word is Eulerian in the dual four-dimensional graph. Each dual edge lies in six dual unit plaquettes and a primal face is a dual unit plaquette. For any deterministic set A of k distinct bad dual edges let d_f be number in the boundary of dual plaquette f. Then d_f<=4, sum d_f=6k. Each pair of distinct dual edges belongs to at most one common unit plaquette (if meeting orthogonally, their unique quadrilateral; if parallel, they must be opposite at one perpendicular unit displacement; otherwise none). Therefore

    sum d_f² <= 6k + 2 binom(k,2)=k(k+5),  sum d_f⁴ <=16 k(k+5).

The angular cube inequalities give sum d_f theta_f>=k pi. Apply RP22's global tangent with b=d_f/6<=2/3<.7 to all faces of the boundary union. No assumption on angles, independent incidence or signed orientation cancellations is required. Then

    E_{F(A)} >= k pi/6 − k(k+5)(1/72+16/(12*6⁴))
              > 2 for every integer k=6,7,8,9,                  (AF22.2)

where pi>3 suffices for the final strict inequalities by rational arithmetic. This improves the crude alpha k/4 count for these small components. A nonempty Eulerian connected component of size <6 is exactly an elementary dual square (no winding when all periods>=10; cycle decomposition excludes length 1,2,3,5). For k>=10 use alpha k/4 from signed cube identity, alpha=6−3sqrt(3)>4/5, so alpha*10/4>2. Thus every component costs at least rho4 in a local union of marked faces (a shell only for k4), with linear cost for k>=10. No comparison across different actual Wilson distributions entered the geometry.

## AF22.3: improved SR22.3–8 under actual normalization

For a specified vertical dual edge, its full actual component is either the pure vertical line of P edges, cost at most (z v_L)^P from SR22.2 (unchanged), or mixed, with >=2 vertical and >=2 horizontal edges by SR22.2. Given the actual component is one particular A, use SR22.1's simultaneous marked estimate exp(beta sum_S h) times the inverse fugacities of A, not its shell cubes. For k4, |S|=109, |A|=4 gives C z² eta² beta^p_L e^(−rho4 beta), p_L=327/4+1017/(2L). For k6..9 use AF22.2 with |S|<=6k and the same z² eta² factor (all other factors <=1). For k>=10 use SR22.2 and sum rooted connected components, paying the fugacities exactly once each. The geometric sum is dominated by the k=10 term, and its worst polynomial exponent 45+315/L < p_L, exponential rate >2. Rooted counts for k<10 are fixed constants. Uniformly all n,P>=10, z,eta_ij in [0,1], sufficiently large absolute beta,

    Q_{z,eta}(vertical marked edge bad)
       <= (z v_L)^P + C z² eta² beta^p_L e^(−rho4 beta).          (AF22.3)

This is the same actual full law denominator as SR22.3, v_L there unchanged. Replace its v_L^6 mixed term in every proof of SR22.4–7 by b_L=beta^p_L exp(−rho4 beta); integrate z with the same z² factor, and take fixed-cutoff period-to-Perron with L=n, preserving the separate zero-decoder top comparison and p=(1−u epsilon)/8−u delta. In particular the normalized heat spatial-release estimate of SR22.7 remains with E=N(z v_L)^u+CNu z²eta² b_L and A=C N z²eta² b_n; the exact eta=0 case unchanged. For n=exp(c beta+o(beta)), u=exp(d beta+o(beta)), eta<=exp(−a beta+o(beta)), all z<=1, c,d>0, a>=0, the sufficient strict inequality becomes

    2a+rho4 >3c+d.                                              (AF22.4)

This enlarges the positive-fugacity corner relative to SR22.8's 3alpha/2 in place of rho4. No matching assumption or borderline estimate and no physical one-loop all-soft comparison are claimed.

## AF22.4: an exact lower counterpart for spatial-release pressure

Fix a spatial face orientation ij attaining eta=max eta_{ij}. In the full augmented raw Wilson law, a single sign-bit flip on a face of this orientation toggles exactly two vertical (pure spatial cube) and two horizontal (0ij mixed) syndrome slots. It changes its signed action by at most 2; continuous links and all other bits stay fixed. When z,eta>0, density ratios across this involution, conditional on any other variables on their support, lie in [r,1/r],

    r=z² eta² exp(−2 beta).

Zero fugacities of other mixed cube orientations cause no problem: their constraints are not changed by this involution, which preserves support. For any specified vertical cube choose a boundary face of orientation ij, which toggles that cube. Hence the actual full normalized vertical-edge occurrence is >=r/(1+r), by exchanging the events as RP22.4. It passes to the fixed-cutoff stationary limit whenever that probability limit is used (alternatively retain the finite-period bound uniformly). At all positive fixed fugacities this and AF22.3 constrain absolute mixed rarity exponent to the narrow window [rho4,2] in exponential period/spatial-size scaling; no *difference* of probabilities has been bounded from below.

Among the V faces of the fixed orientation ij, two share a cube only if they are opposite faces displaced in one of the two normal directions (time or remaining spatial direction). The adjacency graph has degree 4, so a deterministic greedy packing has at least V/5 faces. Conditional on actual continuous link configuration and bits outside the packing, packed bits are independent: each action reads one bit and each syndrome penalty reads at most one packed bit, including the exact hard constraints on other orientations. Every packed bit has both values admissible whenever the conditional exterior has positive mass (the affected cube fugacities z,eta are positive). The conditional probability of either value is <=1/(1+r). The event no vertical syndrome at all fixes at most one value of each packed bit, since each toggles two vertical slots and the cube neighborhoods are disjoint. Consequently

    Q_{z,eta}(no vertical syndrome) <= (1+r)^(-V/5),
    log[Z_{z,eta}(P)/Z_{0,eta}(P)] >= (NP/5) log(1+r),
    log(lambda_z/lambda_0) >= (N/5) log(1+r).                  (AF22.5)

Here the ratio of raw partitions is exact because setting z=0 retains precisely no-vertical-syndrome paths with identical reference measure and mixed weights. The last inequality uses PT20.1 compact PSD trace-root limit at fixed cutoff, with same full joint transfer normalization as SR22.5. It does not assume simple Perron top. It includes z=0 or eta=0 by trivial r=0 lower bounds. Combined with SR22/AF22 upper bounds, it proves the genuinely extensive *raw* mixed-defect response when NP z²eta² exp(−2 beta) grows and identifies an absolute exponent barrier. It is compatible with exact normalized heat cancellation and cannot furnish the sign or lower size of that cancellation. The packed bits are independent only conditionally on the same actual common environment; replicated full experiments pay their own raw pressure and normalized traces. A trivial-sign gapless Gaussian continuous factor preserves all these comparisons and defeats physical edge inference.

Source location/lineage caveats remain those of RP22 and SR22 (distinct OpenAI Euclidean/arithmetic/adelic/common-index loss versus Alpöge November theta-lift/common-period and December release, incomplete mirror replay). No arithmetic inference or additional primary retrieval in this worker. [Exact finite diagnostic](replica22-fouraxis.py) checks all-axis incidence, rational inequalities and conditional sign-packing controls. Next: at positive temporal softening beyond the corner AF22.4, actual connected thermal-minus-stationary insertion in the continuous sector is indispensable; both upper and lower raw pressure now have nearly matching mixed exponent. No isotropic SU(2) continuum existence, unique vacuum or physical spectral gap, nor full compact-simple-group result.
