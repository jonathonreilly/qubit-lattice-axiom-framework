# BL27: all-degree thin-graph holonomy erasure at actual isotropic Wilson coupling

R27, 16 December 2026 UTC, same-lineage OpenAI GPT-6.2 working calculation. A construction obstruction rather than a mass-gap proof. On the actual normalized isotropic SU(2) Wilson law, a finite thin graph built from sufficiently long edge-disjoint paths has conditional density uniformly close to product Haar even when *all other links are fixed*. This is stronger than decay of the expectation of a Wilson trace: it controls **all cutoff-dependent L2-normalized functions** of the graph, and bounds their stationary low-energy spectral projection. No bounded heat, marked-moment, weak-chart, susceptibility, matching or perturbative beta-function hypothesis.

Prior digest: R26-REPLAY points to engineering/noncontact construction; matching20 (NC20) excludes equicontinuous nonlinear dense central-limit action smears at saturated susceptibility, matching22/endpoint restrict coherent rooted Ward-score reconstructions, plane16/perimeter13/perimeter14 bound small-angle/moment costs under other premises. None of those inputs is used in BL27. Targeted repo grep for Haar holonomy/perimeter decay found no previous all-degree conditional-density or normalized L2 graph bound there. The basic one-representation perimeter contraction is **not new**: Simon--Yaffe, [Rigorous perimeter law upper bound on Wilson loops](https://doi.org/10.1016/0370-2693(82)90815-2) (1982; abstract read, full text not obtained), and S. Chatterjee, [A probabilistic mechanism for quark confinement](https://doi.org/10.1007/s00220-021-04086-y), [open PDF](https://par.nsf.gov/servlets/purl/10339807), pp.1037--1038, Lemmas 12.2--12.3, lines 1743--1780 (read the conditional independence and trace product proof). Chatterjee conditions on a straight side of a rectangle and obtains a representation-dependent contraction at fixed coupling from a uniform density bound. The estimate below uses the actual SU(2) single-link class kernel to pay the weak-coupling cost polynomially and simultaneously in **all** degrees, then derives relative density, exterior-information and stationary spectral consequences for common graphs. No priority claim; no confinement conclusion from perimeter alone.

## BL27.1. Single-link all-degree estimate with explicit weak-coupling cost

Let the four-dimensional torus have side lengths at least 4, finite inverse coupling beta>=0, probability Haar on each positively directed edge, action H=sum_p(1-Re U_p). An undirected link belongs to six elementary faces. If no face meets two members of I, then conditional on the full exterior E (the links not in I), the exact true Wilson probabilities on members of I factor into densities

    p_e(U) = exp(R_e Re(A_e^-1 U)) / Z(R_e),     A_e in SU(2), 0<=R_e<=6 beta.

Indeed use the quaternion dot-product expression for each of the six staples (including signs in a fixed twist seam if present). Their sum is a real four-vector of norm at most six; when the sum vanishes the density is Haar. Each factor is independently normalized by its own Haar integral; no approximation to the exterior configurations. This holds for each actual fixed exterior and all beta, even if all staples misaligned. For a finite neutral projection represented by averaging eight flat-twisted Wilson circles, condition on the actual twist label too. The same calculation (with signs of the marked face words) holds with the same constants. One does not replace the normalized twist mixture by independent sectors with different normalization.

Let D_l be the unitary irreducible representation of SU(2) of degree l>=0, dimension d_l=l+1; its character at cos(theta)+v sin(theta) is sin((l+1)theta)/sin(theta), by the symmetric-power weights. By Schur's lemma and the probability-Haar class density 2 sin(theta)^2/pi,

    integral D_l(Q) exp(R Re Q) dQ / Z(R) = c_l(R) Id,
    c_l(R)=I_(l+1)(R)/I_1(R)   (R>0),  c_0=1,
    c_l(0)=0 (l>=1).

Here I_j(R)=(1/pi) int_0^pi exp(R cos theta) cos(j theta) dtheta. To get the scalar, integrate the character times sin^2(theta); the result before normalization and dividing by d_l is I_l-I_(l+2)=2(l+1) I_(l+1)/R. This recurrence follows by integrating the derivative of sin((l+1)theta) exp(R cos theta); endpoint contributions vanish. The l=0 normalization is I_0-I_2=2 I_1/R.

We need the quantitative bound uniform in l, not a fixed-representation compactness bound. For each integer j>=1, put probability density on t in [-1,1] proportional to exp(R t)(1-t^2)^(j-1/2). The formula
    I_j(R)=(R/2)^j/(sqrt(pi) Gamma(j+1/2)) int_-1^1 exp(R t)(1-t^2)^(j-1/2) dt
follows by expanding exp and integrating even powers (the beta integral; the odd terms vanish). By this formula and integration by parts of exp(R t)(1-t^2)^(j+1/2),

    b_j := I_(j+1)(R)/I_j(R) = E_j t = R/(2j+1) E_j(1-t^2).

Thus 0<b_j<1 and (2j+1)b_j <=2R(1-b_j), since 1-t^2 <= 2(1-t). Multiplying ratios yields, for l>=1,

    c_l(R) <= product_(j=1)^l [2R/(2R+2j+1)]
             <= q_beta^l,          q_beta=4 beta/(4 beta+1).    (BL27.1)

The R=0 case follows separately by Haar averaging. In particular, it is the true *normalized* von Mises--Fisher kernel, rather than the raw Boltzmann factor or point density, that loses at least O(1/beta) per marked edge in its fundamental singular value. Inversion and left/right unitary representation shifts do not change the norm estimate. These identities involve the actual Wilson dynamics at equal bare couplings.

## BL27.2. Joint graph relative density with deterministic allocation of selected edges

Consider r>=1 oriented paths P_1,...,P_r, each visiting each of its own undirected links at most once, with pairwise disjoint undirected link sets. Their vertices may intersect. Open or closed paths, with possible winding, are permitted. Denote their ordered raw holonomies U(P_j); reversal uses inverses. Let L=min_j |P_j|. The conflict graph of all undirected links, adjacent if sharing some elementary plaquette, has degree at most 6*3=18. Set M=floor(L/(19 r)); assume M>=1. Process paths in order and select M links from each without repeating a previously selected link or selecting a conflict. At any selection step fewer than r M links have been selected. Each rules out itself plus at most eighteen others in the whole lattice. Therefore fewer than 19 r M<=L links of the current path could be unavailable. This deterministic greedy allocation works even if the paths have arbitrarily close parallel runs. For a single straight segment one can instead take every link along it, as in the prior perimeter mechanism. The conservative allocation applies to a general graph without a hidden separation premise.

Take E to include all links except these r M selected links (and the twist label in the neutral mixture). At fixed E, write each holonomy as the product of selected independent random links and fixed intervening matrices. The selected links of distinct paths are disjoint and jointly independent conditional on E. For every l>=1, by (BL27.1),

    || E[D_l(U(P_j)) | E] ||op <= q_beta^(M l).

This uses actual conditional independence of the selected links, not independence of full Wilson fields or an interchange of normalizing denominators. By Fourier inversion on SU(2) the conditional density rho_j with respect to Haar is uniformly bounded in relative error by

    ||rho_j-1||inf <= sum_(l>=1) (l+1)^2 q_beta^(M l)
                   = B(x):=(1+x)/(1-x)^3 -1,   x=q_beta^M.      (BL27.2)

For rigor, the bound implies absolute uniform convergence of the matrix Fourier series by |tr(D_l(g)^* E D_l(H))| <= d_l ||E D_l(H)||op and Haar orthogonality. The resulting continuous function has precisely the probability's Fourier coefficients, so agrees as a measure by density of matrix coefficients in the continuous functions. No truncation in the l-spectrum is assumed. The zero-degree term equals 1, fixing normalization. At beta=0 read x=0 and the conditional density is exactly 1. If delta_1=B(x), then for the **joint** graph vector Y=(U(P_1),...,U(P_r)) the conditional density is a product and

    ||rho(Y|E)-1||inf <= delta:=(1+delta_1)^r-1.                   (BL27.3)

For delta_1<=1 the product's lower bound is (1-delta_1)^r; its possible deficit is no larger than the upper deficit (1+delta_1)^r-1 by binomial expansion. For larger delta_1 the lower statement with negative RHS is vacuous; all useful statements below assume delta<1. All constants uniform in the full volume, periods, twists, and exterior fields. A graph with shared segments is treated by retaining the edge-disjoint constituent segments once and evaluating arbitrary words in their common holonomies (in particular backtracking cancels, not a new draw). No independent-product conclusion for a list of overlapping loops without such a decomposition; if some segment lengths stay short the corresponding long-path hypothesis fails.

Since q_beta=1-1/(4 beta+1), x<=exp(-M/(4 beta+1)). For fixed r and L/beta->infinity in a weak-coupling limit, delta tends exponentially to zero in L/(19 r (4 beta+1)); when x<=1/2, B(x)<=C x and when r x is sufficiently small, delta<=C r x. For varying r, the explicit sufficient condition r exp(-floor(L/(19r))/(4beta+1))->0 is needed. These estimates also condition on any coarser exterior record by convex averaging, preserving the same relative bounds on its true density.

## BL27.3. Arbitrary L2-normalized nonlinear readout, information, and spectral loss

Let nu be Haar^r, let mu be the actual graph marginal, so (1-delta) <= dmu/dnu <= (1+delta). Let f=f_cut(Y) be any complex square-integrable function of the bare graph, possibly cutoff-dependent, with neither smoothness nor boundedness required. At each cutoff, assuming delta<1, f also belongs to L2(nu). Write m=nu(f). Then

    | E[f | E] - m | <= delta ||f-m||_(L1(nu))
                       <= delta / sqrt(1-delta) sqrt(Var_mu f).

Here subtract the constant m using that the conditional density integrates to one. The last bound uses Haar L2 centering as the best constant and dmu/dnu>=1-delta with the actual mean as comparison. Taking variance on the *true* exterior law gives

    ||E[f-mu(f)|E]||2 <= kappa sqrt(Var_mu f),   kappa=delta/sqrt(1-delta).
    |Cov(f,g)| <= kappa sqrt(Var_mu f) sqrt(Var g), g any E-measurable L2.     (BL27.4)

No number-of-values or fine-precision cost: the **relative** Haar density estimate is what excludes even cutoff-dependent rare or oscillatory decoding with bounded L2. For a reflected graph pairing in the ordinary reflection-positive Wilson law, suppose the graph lies in positive time and its reflected graph has no selected link. For centered f the reflected covariance has absolute value <=kappa Var_mu(f), by reflection symmetry. It is nonnegative if the observable is in the positive-time reflection algebra. Therefore all such normalized graph vectors are asymptotically null after centering in the reflected construction when delta->0. A finite nonzero reflected centered norm using these graph readings requires a diverging ordinary equal-time variance at least constant/kappa. On an exponential length n=exp(c beta+o(beta)), c>0, with all graph segments >=const*n, this exceeds every power of n or beta. This is a scope condition on possible renormalizations, not a prohibition of UV-divergent observables.

At the same normalized cutoff, the joint graph/exterior reverse information can actually be bounded (unlike the full endpoint divergence). Let rho_y denote the conditional graph density given the exterior y, rhobar the marginal. Then under the true exterior law

    D(P_E x mu || P_(E,Y))
       = E_y D(rhobar nu || rho_y nu)
       <= E_y int (rhobar-rho_y)^2 / rho_y dnu
       <= 4 delta^2/(1-delta).                                  (BL27.5)

The forward information has the same upper bound replacing the denominator by rhobar. The inequality D(p||q)<=int(p-q)^2/q follows from log u<=u-1 and exact unit normalization. In particular rare graph events do not break this estimate. This does **not** prove LP25's actual full-slice reverse KL bound: the finite bare graph record asymptotically sees no slow sector, and applying conditional erasure to a coarser representation loses the unobserved endpoint information.

There is also a finite-volume stationary spectral consequence. Fix beta and spatial side n>=4, all P_j contained in a single spatial slice, and restrict f to a gauge-invariant (or gauge- and flat-neutral) mark. Let pi be the true ordinary Perron-square stationary slice probability, P the ground-state-transformed positive contraction of the actual isotropic gauge-averaged Wilson transfer, and a>0 a proposed lattice spacing. Passing the finite period to infinity first at these fixed cutoffs gives the stationary two-slice law; the uniform finite-period graph marginal and covariance bounds above pass on bounded continuous tests, hence to L2 by density and Cauchy--Schwarz. For clarity, at fixed cutoffs the transfer has compact strictly positive kernel, simple Perron top, trace-class positive powers; Perron convergence of the normalized trace gluing yields the limiting one- and two-slice probabilities. For f centered by its true stationary mean, the next slice reading is exterior-measurable, even though the action crosses this slice. Thus

    0 <= <f,P f>_pi <= kappa ||f||_pi^2,
    ||1_(P >= exp(-a H_*)) f||_pi^2
          <= exp(a H_*) kappa ||f||_pi^2      for any H_*>=0.     (BL27.6)

The first inequality on the left is transfer positivity, and the last follows by the spectral theorem and nonnegativity of the spectrum. This is a true physical-low-band projection bound for the *observable subspace*, not a bound on the dimension of the low band itself. There is no heat or assumed mixing here. Even the one-microscopic-step stationary covariance of a centered graph reading is small. If many such marks f_i are combined, the actual projection of sum_i c_i f_i costs at most sum_i |c_i| exp(a H_*/2) sqrt(kappa_i) ||f_i||_pi by the triangle inequality, not the square-root of a fictitious independent-placement count. Consequently polynomially many translated thin graph marks with polynomial total absolute normalized coefficient mass also fail to produce a nonzero low-band component on the exponential scale. Arbitrary thickened graphs or functions of graph fields at increasing precision and density are not covered.

## BL27.4. Massless and constraint controls; source interpretation and replication

Massless control on a finite equal-sided four-torus: take real noncompact Gaussian Maxwell link potential A with probability on transverse (co-closed and zero harmonic) 1-cochains, quadratic energy beta ||d A||^2/2. For a simple contractible oriented loop of perimeter L, its real current J has div J=0 and zero harmonic part and ||J||^2=L. The covariance in this gauge-fixed finite-dimensional Gaussian is beta^-1 (d*d)^(-1) on the transverse nonharmonic space. In discrete Fourier coordinates its nonzero eigenvalues of d*d equal sum_i |1-e^(ik_i)|^2 <=16. Hence

    Var(<J,A>) >= L/(16 beta),       |E exp(i m <J,A>)|<=exp(-m^2 L/(32 beta)).

The circle-valued holonomy becomes Haar as L/beta->infinity, although Maxwell curvature has massless continuum spectral weight (the explicit engineering-normalized Wick-square control in action14.md). For edge-disjoint contractible currents J_j the same argument on sum m_j J_j gives product-Haar characteristic convergence with ||sum m_j J_j||^2=sum m_j^2 L_j. This is a nonperturbative finite Gaussian comparison, not an assumed approximation to Wilson. Short loops, microscopic backtracking UU^-1=1, or reusing a path twice falsify an unrestricted independent-graph claim. Gapless Gaussian control rules out inferring mass gap from perimeter UV erasure. On a fixed small spatial volume at strong weak-field, retaining only one link gives no Haar comparison as beta->infinity; many distinct links at the correct scale are essential.

Distinct number-theory source discipline: reused [reading-openai.md](reading-openai.md), R26-REPLAY and [reading-alpoge.md](reading-alpoge.md). Fresh direct OpenAI/math pin d8a83e95f2784780115951f4e26343f0de305676, Simultaneous-adelic-comparison main.tex lines 820--905: joint midpoint induction via splitting tensor powers, binomial level ratios and the exterior multiplication/contraction identity; the proof pays the common index adjustment when all legs move, not arbitrary independent coordinate cost. The analogous operation here is simultaneous deterministic allocation of actual selected links on one common graph and full all-degree operator sum before making any independence claim. The saved Euclidean introduction (12--118), arithmetic main (432--520), adelic (368--459), Dedekind (5877--5960) readings cover shared index, minor/divisibility cost, compatible loss and activation; no arithmetic hypothesis or geometric price theorem is used. Separately direct original Alpöge [remark.pdf](https://alpo.ge/remark.pdf), p.4 lines 168--205, items 8--10,12,14--16, reread iterated theta lift multiplicity, norm/level, common Bessel period, further averaging/orthogonality. Distinct December collaborative module M62381.lean lines 120--181 fresh connector read at unofficial mirror Deicyde/alpoge-dec14 e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92: the square-root scale normalization absorbs both the log power error under its explicit bound and the displaced prime cutoff cost. Mirror identity to the official project-zeros release not established; no independent Lean replay. These readings motivate keeping the common measure and paying full multiplicity/representation dimensions before taking a limit; they supply no physical hypothesis. No automorphic or arithmetic theorem establishes (BL27.1)--(BL27.6).

All estimates integrate conditional densities analytically; no sample generation asserted. k genuinely independent complete Wilson experiments have product errors at most (1+delta)^k-1 if compared to their separate Haar graph laws, so k delta small is required for this uniform joint estimate. The same bound cannot be charged to copies of one reused path. Generating full true normalized fields remains spatial-exponential with the finite iid AL26P oracle; synthetic Haar graph sampling is cheap but has deliberately erased slow information. Each selected edge contributes an actual nontrivial Fourier contraction, not a multiplicity count of unweighted matrices. No independent check or formal verification; [finite diagnostic](independent27.py) checks Bessel/Ward ratios, the conflict allocation, full Fourier error and positivity bounds, and massless/short-path controls. This does not verify continuum claims.

Next concrete obligation for nontrivial matching: construct a local thickened or UV-subtracted gauge-invariant reading (e.g. a quantitatively controlled flowed curvature/renormalized energy observable) at positive physical smoothing scale, with a nonvanishing reflected norm and true normalization, outside the class erased by BL27.6. Or explicitly charge divergent bare-loop ordinary L2 norm and establish finite reflected limit along a matched scale, rather than assuming bare Wilson loop traces or their bounded nonlinear products separate the vacuum. One needs the connected dynamics after this UV erasure, and both existence/matching and strictly positive physical lower spectrum with unique vacuum remain open even for SU(2). Nothing here proves the full general compact simple-group problem.
