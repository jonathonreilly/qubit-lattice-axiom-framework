# Local simultaneous defect moments and local kinetic law throughout soft crossing

R21 OpenAI same-lineage worker. This is for the actual isotropic Wilson continuous weights and the **spatial-code-constrained temporal** interpolation D20/SE20, not the unrestricted adjoint transfer. It uses the uniform Wilson lower pressure H17.1, the orientation forest M19.1 and the common-period fold S19.2, with a new positivity check for independent local cube fugacity marks in this constrained model. No independent verification or physical heat seed.

## RL21.1. Free local crossing-bit representation, including neutrality

Write the physical time orientation as 0, all periods at least four, spatial cubic side n>=5, N=n^3, V=NP, L=min(n,P). Use the probability-Haar SU(2) link measure and independent fair bits b only on faces of type 0i (i=1,2,3); every other face bit is deterministically zero. For couplings t_f>=0 and fugacities a_c in [0,1] on cubes of type 0ij, the raw local partition is

    Z_mix(t,a)=2^(-3V) sum_b integral product_f exp[-t_f (1-(-1)^b_f Re U_f)] product_{c type 0ij} a_c^((db)_c) dU.

Use 0^0=1. On a physical time layer the crossing bits form a free spatial edge cochain z, and the mixed cube defects are w=d_sp z. At uniform a_c=eta, t_f=beta, its exact time transfer on the full gauge-invariant slice is 2^(-E) sum_z eta^|dz| X_z, where E=3N and X_z=M^(1/2) C U_z M^(1/2). Since M and C commute with all flat signs L_sp=ker d_sp, summing z over preimages gives |L_sp| times the flat-sign projection times the sum over representatives z(w). This full transfer has range in the neutral subspace and equals (|L_sp|/2^E) H_eta on that subspace (zero off it), H_eta as in SE20.1. Hence Z_mix=(|L_sp|/2^E)^P Tr H_eta^P exactly. The same scalar appears for every history of the words w; the normalized w-law is the actual SE20 law. No temporal seam comparison factor is needed here: the projection enters because of the free flat preimages, with constant scalar paid in partition and trace. This representation is not a model with independent w bits; only their reference z bits are independent, before continuous weights and penalties.

## RL21.2. Positivity in all four cutting directions, even with local marks

Take first direction 0 as transfer axis. The crossing factor is the signed product convolution averaged over z with scalar weight product_f a_f^((d_sp z)_f). The finite-bit function F(w)=product_f a_f^w_f has nonnegative Fourier coefficients on all face bits: the factors are (1+a_f)/2 for the even choice and (1-a_f)/2 for the odd choice. Therefore F(d_sp z) has nonnegative Fourier coefficients on spatial edge bits (sum over fibers of d_sp^T). The signed product convolution is C times the corresponding nonnegative spectral sum of central sign operators, with arbitrary t_f>=0. It is PSD, as is its commuting vertex gauge projection. No tangential auxiliary bits in this case.

Now cut in a spatial direction i. Slice auxiliary bits b_s are only tangential faces 0j for j not i, not all tangential plaquette types. Crossing auxiliary bits c are only faces 0i, identified with direction-0 crossing link labels within the slice. A mixed cube of type 0ij crossing this cut has parity b_s(0j)+b_s'(0j)+c(x)+c(x+j), since the purely spatial ij bit is zero. This is exactly b_s+b_s'+D_i c, with D_i the elementary j differences. Cubes 0jk not containing i stay wholly in the positive spatial multiplier. Thus in the crossing kernel Fourier-transform the tangential bit difference b_s+b_s'. Its block at v contains the scalar product over crossing cubes of (1+(-1)^v_c a_c)/2, times a product over crossing links. Ordinary crossings (type ij with no 0) retain exp(t r); crossing links of type 0 use cosh(t r) if (D_i^T v)=0 and sinh(t r) otherwise. All also include e^-t. These functions of the real quaternion inner product r are PSD Gram series with nonnegative coefficients, including the odd sinh function (pointwise positivity of the odd kernel is not asserted). The product commutes with vertex gauge projection by centrality; Haar projection preserves its PSD. This establishes positivity in any cutting axis for arbitrary marked t_f and a_c, not merely orientation-homogeneous choices. Nonnegative local spatial multipliers and actual periodic trace product have the same factor normalization as PT20.1, with each auxiliary bit summed once uniformly. The η=0 endpoint is allowed for positivity but inverse-fugacity tilting below uses η>0.

## RL21.3. Simultaneous actual soft-defect bound, with its own common denominator

Fix deterministic sets S of faces and A of mixed cubes 0ij (possibly in different time layers), and uniform eta in (0,1]. Changing t_f=beta to 0 for f in S and a_c=eta to 1 for c in A gives exactly

    E_mix exp(beta sum_{f in S} h^b_f) eta^(-sum_{c in A} (db)_c) = Z_mix(marked)/Z_mix(beta,eta).

S19.2 applies, using RL21.2, in each of the four axes, with arbitrary rectangular even or odd period >=4. At every fold both cube and face factors are either tangential slice multipliers copied from one adjacent slice, or wholly contained in crossing kernels copied from the current layer. In particular the mean marked count of each individual orientation is preserved, separately for faces and cubes (crossing replication multiplicity P and tangential replication multiplicity P/(2P) twice). The terminal branches change all faces in a set O of orientations and all cubes in a set Q of mixed cube orientations. Thus E_fold |O|=|S|/V and E_fold |Q|=|A|/V. The no-mark branch ratio is **one** with the true denominator; no flat sign loss repeats in these folds.

For a marked terminal branch choose the retained plaquette orientation forest of M19.1, k components and parent directions p(i). For EACH fixed bit cochain, the selected retained plaquettes are independent probability Haar coordinates by the triangular changes there. Their fixed signs do not change the elementary integral z_1(beta)<=C beta^(-3/2). All cube penalties and unselected actions are at most one, and the uniform reference bit sum costs one. Therefore Z_terminal <=z_1(beta)^{sum_nonroot V(1-1/n_p(i))}. The denominator Z_mix(beta,eta) is at least 2^(-3V) Z_W (b=0), so H17.1 and k-1<=|O|/2 yield

    log[Z_terminal/Z_mix]/V <= C+(3/4)|O| log beta + (9/(2L)) log beta

for any nonempty pair (O,Q), including O empty but Q nonempty. With the exact no-mark ratio and the mean indicator <=(|S|+|A|)/V, this proves

    E_mix exp(beta sum_S h^b_f) eta^(-sum_A(db)_c)
       <= C^(|S|+|A|) beta^{(3/4)|S| + [9/(2L)](|S|+|A|)}.                   (RL21.1)

Given A, set S to its boundary-face union. If every cube in A is bad, the signed cube product costs alpha=6-3sqrt(3) of six-face action per cube, and each face occurs in at most four cube boundaries. Thus sum_S h>=alpha |A|/4 and |S|<=6|A|. The tilted cost in RL21.1 is now at least exp(alpha beta |A|/4) eta^(-|A|). In particular for all deterministic A (all mixed layers),

    P_mix(A all bad) <= (eta v)^|A|, v=C beta^(9/2+63/(2L)) exp[-alpha beta/4].   (RL21.2)

All constants absolute; this is uniform in eta in (0,1], period and spatial box, beta>=2. Unlike D19.2, this is a relative **actual softened** probability estimate (not a signed partition ratio to the all-flat history). The factor eta per marked cube remains even when the number of background defects is extensive. Compared with t_beta,L in HE20, v has only the additional finite-short-period power beta^(9/(2L)); in particular the same stationary min-four exponential scale. This result by itself does not compare finite and stationary defects to inverse-volume accuracy.

At a fixed layer let w be the spatial exact word. If a nonempty set B of its faces is contained in w, retain just the connected dual-edge components of w that meet B. Every nonempty Eulerian component has size>=4; each retained component contains a distinct root chosen in B. Total size m>=max(4,|B|). Choose a subset of roots at cost <=2^|B|, sizes in root order at cost <=2^m, and connected shapes at cost D^m from uniform rooted degree counts. Hence at most D_1^m candidates, independent of N. Apply RL21.2 to their whole marked edge unions and sum over m. Enlarge the absolute constant in v to absorb this sum (take beta sufficiently large uniformly L>=4); then

    P(B subset w) <= (eta v)^{max(4,|B|)} for every nonempty B in one layer.       (RL21.3)

No independent physical-face assumption, no conditioning on all other components being absent. The fixed n,beta,eta stationary law is the actual Perron insertion limit (SE20.2); bounds RL21.2 and RL21.3 on finitely many fixed-layer marks pass using that limit and v_{beta,n} in place of v_{beta,L}. RL21.3 may overcount global homology completion; ignoring it is an upper bound only.

## RL21.4. Local independent-replica identity and volume-free thermal-versus-Perron comparison

Lift each actual parity probability nu on q=d^T s to face bits s using the conditional law of the independent product reference s_f~Bernoulli((1-eta)/2) given q. This conditional lifting is common to thermal and Perron laws and preserves their global relative density to rho_eta by construction. The lifted density is, by SE20.4 and d z(w)=w,

    f(s)=E_w eta^(-|w|) (-1)^{<s,w>}.

For a deterministic face subset R of size k, integrate out reference bits outside R; each contributes its actual reference character mean eta. The marginal density on R is EXACTLY

    f_R(s_R)=E_w eta^(-|w intersect R|) (-1)^{<s_R,w intersect R>}.

This is an identity for a normalized marginal, not an independence assertion about physical link fields or defect cochains. Taking two independent whole thermal experiments (or two independent stationary insertions) and integrating the square under the product reference on R gives

    1+chi²(nu_lift,R || rho_prod,R) = E_{w,w'} eta^(-2|w intersect w' intersect R|)
     = sum_{B subset R} (eta^-2-1)^|B| P(B subset w)^2.                          (RL21.4)

The first identity is the exactly localized version of RE20.1; the second expands the overlap product with no volume factors. The corresponding joint insertion on the two real copies modifies only the marked cube weights: where both defect bits are 1 remove their two eta factors. Its weights on R are eta^{w_f+w'_f mod 2}, and off R eta^{w_f+w'_f} with ordinary integer sum. Finite Fourier coefficients on B x B are nonnegative, since both local factors have nonnegative Fourier coefficients on the ambient face-bit pairs (inside R supported on equal Fourier bit; outside a tensor product), and restriction to B x B sums Fourier coefficients. Thus the local insertion remains PSD; no partial signed trace surrogate is required. The exact marginal identity and joint occurrence bounds are stronger for this localization than raw whole-period Hölder, which risks charging the unmarked complement.

By RL21.3 and eta<=1, RL21.4 implies

    chi² <= sum_{l=1}^k binom(k,l) (1-eta²)^l eta^{2(max(4,l)-l)} v^{2 max(4,l)}. (RL21.5)

For each fixed k this is <=C_k v^8, uniformly all eta in (0,1], sufficiently large beta, every spatial cutoff and all periods >=4. For k=1 the exact expression is (eta^-2-1) P(f bad)^2 <=(1-eta²) eta^6 v^8. For k growing, the precise binomial bound rather than C_k must be paid. A useful simple envelope is C k^4 v^8 + (k v²)^5 exp(k v²), so k fixed is not essential but no large physical support independence is proved. TV <= (1/2)sqrt(chi²). Taking the triangle through the **same** reference rho on R yields

    TV(nu_{u,lambda;lift,R},nu_{0,lambda;lift,R}) <= C_k v_{beta,min(n,u)}^4.      (RL21.6)

If R is the union of faces incident to a fixed finite set E0 of spatial links (at most 4|E0| faces), push both lifted marginals through the restricted d^T map to the actual q|E0: total variation decreases. For any bounded local function F(q|E0), its actual thermal-minus-Perron mean is <=2 ||F||_infty C_{4|E0|} v_{beta,min(n,u)}^4. This is uniform for a fixed number of links even growing their separations, including eta near one and eta approaching zero. The endpoint eta=0 follows by finite-cutoff limit (reference becomes uniform, parity law continuous; RL21.3 used only eta>0), eta=1 is point mass q=0 and discrepancy zero. The simple single-link character comparison can also be read directly from SE20.3 with |d e|=4, using 0<=hat nu(e)-eta^4=eta^4 E[eta^(-2|w intersect d e|)-1]<=C(1-eta^8)v^4; this sign and suppression hold for either thermal or Perron law individually.

## Scope, controls and next obligation

This applies the exact weighted code Fourier cut (separate source record reading-openai.md, Euclidean intro 12-118, arithmetic code cut 6991-7084) and the price of independent common-period repetition (reading-alpoge.md November outline and distinct December mirror modules M40988, M29208, M71675, M56340, M62381); same source pins and mirror limitations remain, no new reading or inference of an arithmetic theorem. Two actual independent experiments pay two local defect probabilities before reference integration; the exact localized chi² is a common-period identity, no reuse of one field as two independent samples. The binomial count is an upper bound on marked sets, not a model of independent physical defects. All estimates inherit the earlier Wilson lower bound and orientation-fold derivation. Reproducible finite checks in replica21.py verify the Fourier positivity block, flat quotient normalization, orientation mark costing and the localized independent-replica identities, not the analytic result independently.

The key improved result here is actual simultaneous local defect statistics through the constrained soft interpolation (RL21.2-3) and all-eta local kinetic law comparison at the hard-end exponential rate without N (RL21.5-6). For sum of O(N) local operators the triangle still costs O(N); multiplying by u is much too expensive at a hypothetical one-loop matched exponential n. No improved scalar normalized heat bound follows from merely summing local tests, and a sign-trivial massless oscillator factor preserves these local tests while failing a positive edge. See also audit21's abstract signed-bound obstruction (not microscopic Wilson). Next: use actual continuous-field locality to get thermal-minus-Perron **connected** insertion decay and pay long/overlap polymer terms with inverse-volume accuracy; or independently prove the continuum matched noncontact witness and coupled continuous passing seed. Neither the SU(2) problem nor the general compact-simple-group problem is solved.
