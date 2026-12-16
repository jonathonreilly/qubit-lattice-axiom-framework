# Charged compact toron countercontrol to normalized multiplicity transfer; virtual parity refinement

16 December 2026 UTC, R23, OpenAI Codex GPT-6.2 same-lineage worker. New exact obstruction to **deducing a physical lower edge from a common-period own-normalized heat comparison plus local defect rarity and charged replication**. Unlike the decoupled oscillator control in FN22/AF22/AL22, this example has a genuine compact gauge-invariant toron mode whose transfer kernel is modified by actual local auxiliary marks. It is spatial-hard-flat compact U(1), not isotropic SU(2), not a homogeneous weakly coupled spacetime continuum construction, and not a counterexample to the Yang–Mills conjecture. It can falsify overly broad speculative transfer lemmas before those are applied to the Wilson dynamics.

## AT23.1. Exact compact gauge transfer and local marks

Take the spatial cubic torus of side integer n>=3, N=n^3 vertices, 3N oriented positive-direction links. A spatial slice is a flat U(1) connection: its oriented plaquette curl is zero mod 2pi. The quotient by all vertex gauge transformations is the compact three-torus of winding holonomies theta=(theta_i), with probability Haar; choose the representative A_e=theta_i/n on direction-i edges (defined on the usual angular fundamental domain). Changes of the theta representative by 2pi are vertex gauge transformations. The slice reference is Haar on the compact subgroup of flat connections, or equivalently quotient Haar and vertex Haar; it is **not** an unconstrained Wilson slice with an exponentially rare restriction subsequently ignored.

For beta>=1 let the normalized Villain link kernel with respect to probability Haar on U(1) be

    K_beta(s)=sqrt(2pi beta) sum_{j in Z} exp[-beta(s+2pi j)^2/2]
             = sum_{q in Z} exp[-q^2/(2 beta)] exp(i q s).

Fix t=t_beta in (0,1), eta in [0,1], h=(eta t)^4. On every temporal nearest link between adjacent slices introduce a local bit with defect word 0000 (kernel K_beta) or 1111 (kernel h K_{2 beta}/sqrt(2)). This is an actual marked kinetic term, not an independent spin/oscillator factor: after summing the bit the temporal kernel is K_eta=K_beta+h K_{2 beta}/sqrt(2). Arbitrary marked fugacities in [0,1] preserve positive Fourier coefficients. Spatial plaquettes remain exactly flat. With normalized vertex gauge g in U(1)^N the quotient transfer is

    T_eta(theta,theta') =
      integral dg product_e K_eta((theta'_i-theta_i)/n + (dg)_e).

It is convolution on the toron quotient by representative gauge invariance; positive kernel, positive Fourier eigenvalues as proved below; exact periodic trace at integer P equals the joint periodic product integral over all theta slices and one vertex Haar field per crossing, then sum bit histories. Gauge redundancy costs no factor because all gauges probability Haar. Each thermal mark subsequent estimate is in this actual model and with its own denominator.

The image-sum formula gives K_{2 beta}/sqrt(2)<=K_beta pointwise for every link angle. Hence for deterministic marked coordinates A across any P, with k>=|A|/4 touched bit cells,

    Pr_eta(A all bad | actual theta and g record) <= h^k <= (eta t)^|A|.

Bits are conditionally independent with respect to that record, not independent angles. Deleting any fixed collection of whole defective bit cells costs an unweighted product-integrand ratio <=t^D where D=4k; including fugacity gives (eta t)^D. This also holds after integrating the rest, with arbitrary other marked fugacities product factors. Unlike FN22 the observable continuous record here can really be different under softening; no synthetic label is needed.

## AT23.2. Integer-current representation and a volume-uniform Poisson estimate

At each one-step edge choose b_e=beta when unmarked or 2beta when marked, for a deterministic subset S of the edges. Temporarily omit its scalar (h/sqrt(2))^|S|. Fourier expanding all temporal kernels and integrating g enforces integer divergence-free bond currents j in Z^{3N}. For each direction i their oriented integer flux through every transverse cut is the same m_i, and sum_{e||i} j_e=n m_i. These identities follow from summing the divergence law over any slab. Thus the toron Fourier eigenvalue of the S term at m in Z^3 is

    a_m(S) = sum_{j integer, div j=0, flux(j)=m} exp[-(1/2) Σ_e j_e²/b_e].
    lambda_m(eta) = Σ_S (h/sqrt(2))^|S| a_m(S).                   (AT23.1)

Every flux fiber is nonempty, since a separate winding straight loop realizes each coordinate unit. At m=0 write V for the real divergence-free zero-flux subspace, L=V intersect Z^{3N}; for general m choose one integer representative j_m. The affine lattice of currents is j_m+L. Let A_b=diag(1/b_e), and let E_m(S) be half the minimum of j^t A_b j on the affine **real** subspace j_m+V. Its unique minimizer q_m is A_b-orthogonal to V, so completing the square gives a_m(S)=exp(-E_m(S)) G_S(j_m-q_m), where

    G_S(v) = Σ_{ell in L} exp[-(ell+v)^t A_b(ell+v)/2],   v in V.

The restricted positive matrix A_V=Pi_V A_b|V has eigenvalues between (2 beta)^-1 and beta^-1. Gaussian Poisson summation on L in V, with dual lattice L*, gives

    G_S(v) = C_S Σ_{xi in L*} exp[-2pi² xi^t A_V^-1 xi] exp(2pi i xi dot v),

with the same positive prefactor C_S for every v. This follows by the ordinary Fourier transform of a real positive definite Gaussian in coordinates orthonormal for V. To bound the entire nonzero dual sum, note L is primitive (if an integer multiple of an integer vector is in V, the vector is itself in V) and spans V because V is rational. Thus each integer functional on L extends to one on Z^{3N} (primitive sublattice extends to an integral basis, e.g. Smith normal form with invariant factors one). Consequently L*=Pi_V Z^{3N}. On the divergence-free zero-flux space, spatial coboundary d from links to plaquettes injects: a real curl-free spatial cochain is a gradient plus constants, e.g. integrate along the lattice after subtracting its three winding circulations; these are exactly V^perp. In particular Pi_V k has the same curl as k. Hence xi↦d xi embeds L* into Z^{3N} of integer face curls. In the discrete spatial Fourier basis d is exterior multiplication by the vector (exp(2pi i k_i/n)-1)_{i=1}^3, so ||d||²<=12. On every xi this gives ||xi||²>=||d xi||²/12. Since A_V^-1>=beta I,

    Σ_{xi !=0} exp[-2pi² xi^t A_V^-1 xi]
      <= (Σ_{l in Z} exp[-pi² beta l²/6])^(3N) -1
      <= eps_beta:= exp(12N exp[-pi² beta/6])-1.               (AT23.2)

The second inequality uses q=exp(-pi² beta/6)<1/2 and sum_{l>=1}q^{l²}<=q/(1-q). This avoids a determinant or independent-mode count growing unchecked in the ambient dimension: the dual lattice is charged by its integer plaquette curls. No arithmetic height theorem or unproved analogue is imported.

If eps_beta<1, the dual zero term and triangle inequality give a uniform lower ratio; positivity of all dual coefficients and cos<=1 give an upper one. Therefore, simultaneously for **all** marked subsets S and fluxes m,

    e^-E_m(S) (1-eps_beta)/(1+eps_beta)
      <= a_m(S)/a_0(S) <= e^-E_m(S).                          (AT23.3)

There is no assumption of independent currents, mark-specific empirical adjustment, or averaged smoothness.

## AT23.3. Massless gauge-invariant edge and asymptotically identical own-normalized heats

Set x_i=m_i²/(2 beta n), x=Σ_i x_i, s_i=|S intersect direction i|/N. The uniform current j_e=m_i/n² is an admissible real trial flux, and b_e>=beta; weighted Cauchy on each orientation with sum j_e=n m_i gives

    x/2 <= Σ_i x_i/(1+s_i) <= E_m(S) <= x,
    x-E_m(S) <= Σ_i x_i s_i.                                  (AT23.4)

The probability on S proportional to (h/sqrt(2))^|S| a_0(S) is not an arbitrary reference Bernoulli law: by (AT23.1) it is exactly the zero Fourier integral on a single crossing with both toron endpoints and g probability Haar, normalized by lambda_0(eta). By the pointwise bit estimate each of its mark probabilities is <=h, hence E_0 s_i<=h. For any m, from (AT23.3), (AT23.4) and |e^-E-e^-x|<=x-E for 0<=E<=x,

    e^-x (1-eps_beta)/(1+eps_beta)
      <= lambda_m(eta)/lambda_0(eta)
      <= min(exp(-x/2), e^-x+h x).                               (AT23.5)

The upper bound exp(-x/2) holds without eps_beta<1 because G_S(v)<=G_S(0). In particular m!=0 has strict ratio<1. Every eigenvalue is positive by (AT23.1), lambda_0 is the simple true top on the compact quotient, and the Gaussian bound proves trace class. Nonzero m states are actual gauge-invariant toron characters orthogonal to constants, not removed by vertex gauge projection.

Fix any c in (0,pi²/24), let n=exp(c beta+o(beta)), beta→∞, t_beta→0, and u integer with u/n→tau in (0,infinity). Then n eps_beta beta→0. For each fixed m, (AT23.5) shows n[-log(lambda_m/lambda_0)] = |m|²/(2 beta) (1+o(1)) uniformly in eta when m!=0, via log expansion and h→0. Indeed the lower estimator for the ratio loses O(eps_beta) and the upper loses O(h x); both are o(x). For |m|²>=2 the exp(-x/2) bound gives at least 1/(2 beta n) lattice excitation energy, so the actual physical first edge on units a=1/n is

    n * min_{m!=0}[-log(lambda_m/lambda_0)] ~ 1/(2 beta) ->0.  (AT23.6)

The unique finite-cutoff top does not supply a uniform positive edge. For heat, define M_eta(u)=Tr[(T_eta/lambda_0(eta))^u] on the full toron quotient. Uniformly for |m|<=R sqrt(beta), x=O_R(1/n), u eps_beta→0, h→0, and (AT23.5) gives

    [lambda_m/lambda_0]^u = exp(-u x) + o_R(1)

uniformly in eta,m. Over all m, the upper bound is exp[-u |m|²/(4 beta n)], controlling the rescaled Gaussian tail uniformly by integral comparison. A lattice Riemann sum after m/sqrt(beta) yields

    beta^(-3/2) M_eta(u) -> (2pi/tau)^(3/2), uniformly eta in [0,1],
    M_eta(u)/M_0(u) -> 1.                                    (AT23.7)

Thus genuine uniform soft/hard own-normalized comparison at common physical period coexists with a gapless compact dynamical mode. There is no separate decoupled Gaussian factor: the Fourier energy and underlying actual kernel change at the marked temporal edges in (AT23.1). The comparison even holds for the full trace, not only a synthetic label subspace. This does **not** disprove a Wilson estimate comparing to a genuinely gapped matched reference. It refutes merely upgrading actual normalized cross-parameter heat stability, local rarity, and simple finite-cutoff top to a physical gap without a non-Abelian continuous-sector estimate or a reference absolute heat bound.

## AT23.4. Actual pressure and replication cost are paid

At every fixed cutoff and h, a_0(S)>=a_0(empty) termwise in the current sum (increasing some b_e). The positive integrand domination K_{2 beta}/sqrt(2)<=K_beta gives the upper termwise estimate a_0(S)/2^(|S|/2)<=a_0(empty) after integration over toron and g, with the true unmarked denominator. Thus

    (1+h/sqrt(2))^(3N) <= lambda_0(eta)/lambda_0(0)
                        <= (1+h)^(3N).                        (AT23.8)

The one-period raw partition Z_eta(u)=Tr T_eta^u satisfies exactly Z_eta/Z_0=(lambda_0(eta)/lambda_0(0))^u (M_eta/M_0). For instance t=exp(-gamma beta) with fixed 0<gamma<c gives N u h ->infinity at fixed eta>0 along the above sequences: log raw partition ratio is of order N u h, despite the normalized ratio tending to one.

For specificity let Q_0 and Q_eta be the normalized complete-period laws of all theta and temporal g (bits integrated). The exact density change D on a common full record is

    D = product_{3Nu edges} (1+h K_{2 beta}/(sqrt(2) K_beta)),
    dQ_eta/dQ_0 = D / E_0 D,
    1+chi²(Q_eta||Q_0) = E_0 D²/(E_0 D)²
                     <= (1+h)^(3Nu)/(Z_eta/Z_0).

The inequality uses D² <= (1+h)^(3Nu) D and E_0 D=Z_eta/Z_0. The cost is not asserted bounded when volume increases. For k independently sampled complete actual periods, the density is the product and this chi-square-plus-one is raised to the kth power exactly. k cuts from one trajectory do not have that rule; joint marked occurrences instead used the conditional bit bound in AT23.1. Thus multiplicity at common period and correctly normalized replication cost have not ruled out the slow character; they cannot turn (AT23.7) into M_eta→1. Arithmetic amplifications that would imply this need an additional physics-separating hypothesis. Report raw pressure or likelihood resources, not only the amplified rank.

## AT23.5. SV22 fixed-cutoff parity refinement (same-lineage check)

The coefficient derivation SV22.4–6 was read in its stated fixed-cutoff scope; no blocker located. There is an extra exact symmetry not used there. When n is even, color spatial dual cube vertices black/white by coordinate parity. Each mixed face bit toggles the two ends of its spatial dual edge, and s'−s=d_s w. Define multiplication by J(s)=(-1)^(sum of s on black cubes) on the joint slice Hilbert space; it commutes with any diagonal decoder G. Then (-1)^|w|=J(s)J(s') for every crossing. This gives

    B_z(-eta)=J B_z(eta) J                                     (AT23.9)

as a polynomial identity (including complex eta). The isolated simple r branch in SV22.2 is even by uniqueness of its analytic continuation around eta=0. Its second-order formula SV22.4 has a remainder O_{n,beta,z}(eta^4), not only O(eta^3). All cyclic trace powers are even. On odd n>=7, a monomial of odd degree k in a cyclic trace has across all crossings an XOR word w_total with d_s w_total=0, |w_total| odd and <=k. The corresponding Eulerian dual support decomposes into cycles with at least one odd cycle; an odd cycle on the periodic n^3 graph has length >=n (lift to Z³, a closed odd walk must wind an odd number along some coordinate). Hence cyclic trace odd coefficients vanish for k<n also on odd n. This does not estimate the surviving even orders, does not bound a uniform analytic radius, and cannot fill the continuous-sector thermal-minus-vacuum obligation.

## Source status and next obligation

Prior reads: FN22, SV22, AF22, GO22 and AL22 from branch starting 05dce1e8c82f23ca2f017e3a1232206a4c62dddf (R22 handoff); prior branch searches supplement this run. Main repo search "toron Villain electric flux Poisson" and open PR search "toron Villain electric flux" returned no hits on 16 December. Literature searches for compact Villain torus electric flux/harmonic Poisson and shifted lattice Gaussian smoothing found the ordinary Poisson/smoothing discussion (Thomas Rothvoss, *Lattices*, CSE599S notes, https://sites.math.washington.edu/~rothvoss/599-winter-2023/lattices.pdf#page=135, search-extracted); the actual curl bound and affine-current quantifiers were proved above, not imported. No literature-priority claim. Separate OpenAI Euclidean/arithmetic/adelic/simultaneous/Dedekind reading records and November Alpöge original/December archive mirror limitations remain in FN22/R22-REPLAY; this worker did not re-read the primary arithmetic texts. The ordinary Poisson comparison is a concrete compact analogue of common-lattice height/control, not an application of either source's zeta conclusions. The common-period law pays actual normalization/independence costs as required. 

The decisive scope restriction is the hard-flat spatial action and Abelian group: this is not the matched isotropic SU(2) construction. To rescue a transfer implication, derive a non-Abelian curvature/holonomy estimate that excludes the toron-like low-energy mechanism or an **absolute** true normalized heat bound from a matched gapped reference. AT23.7 demonstrates that comparison alone plus rare charged marks and finite-cutoff uniqueness leave continuous excitations unrestricted. The SV22 parity does not resolve even connected coefficients. [Finite diagnostic](audit23.py) checks the lattice curl bound/weighted real projection on representative tori, finite Poisson and Gaussian-edge controls and parity geometry. Not independent or formal verification.
