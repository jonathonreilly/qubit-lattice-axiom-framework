# Actual compact saddle and second-moment obstruction for nonlinear Wilson sign-flip tubes

16 December 2026 UTC, R24 OpenAI Codex GPT-6.2 (same lineage), working derivation using MS21.1--5, RC23.1--5, VT23.1--7. Attack the remaining finite-tube thermal-minus-Perron difference in the true projected magnetic-zero transfer by deterministic local transport retaining both actual normalizers. Two concrete results: a lower saddle cost strictly below the naive weak-field exponent for fixed tubes of length at least three, and an exponential lower normalized second-moment cost **even after the exact alternating-link conditional integral** of RC23.4 for lengths at least two. This is an actual compact Wilson calculation, not the free Maxwell instability of VT23.4. Neither estimate supplies a nonzero lower or a sufficiently small upper thermal-minus-Perron difference.

## TS24.1: local Haar surgery in the two actual normalized laws

Use precisely RC23's notation: A uncompressed true constant magnetic-zero, hard temporal and neutral transfer after sign absorption, A_G=GAG its decoded-zero compression, G the independent-of-bit continuous decoder, N=n^3. All periods are integers. At finite physical period u with u delta<1, Q_G,u is the ordinary normalized path trace, not a restriction left unnormalized; take P to infinity at fixed n,beta to obtain Q_G,infty with the actual compressed simple top. Here delta=C N exp(-c beta n) and r_G/r>=1-2delta from MS21.4--5. We use the asymptotic window beta→infinity, n=exp(c beta+o(beta)), u=exp(d beta+o(beta)), c,d>0. Fix an integer ell>=1 and take n>=36, P>=ell+2 (as well as the standing MS21 period requirements). The estimates below are eventually uniform for each fixed ell; this is not a claim uniformly in unbounded ell.

Let f be the spatial 12 plaquette at transverse coordinate zero; choose its four spatial boundary links on each active slice j=0,...,ell-1. Call these 4ell links E. Altering all their values arbitrarily changes preferred spatial bits on at most 16 faces per slice (each link is on four spatial faces). Extend RC23.2's robust decoder event B_j: a connected dual winding witness of length m>=n containing at least ceil(m/2)-16 negative preferred faces **not touching** E on that slice. If B_j fails, every completion stays decoder zero, by F20.6 applied to true word zero. The same rooted count and simultaneous negative face mark bound of MS21.3 give for each deterministic set of distinct slices J

    Q_A,P(all B_j, j in J) <= min(1,p_16)^|J|,
    p_16 = 3N kappa^(-16) (2*12^2 sqrt(kappa))^n
                    /(1-2*12^2 sqrt(kappa)),
    kappa=C beta^(9/2) exp[-(beta-1)].                         (TS24.1)

Indeed mark sets selected in the union bound lie on disjoint slices; multiply the costs of their union, not independent configurations. p_16 is superexponentially small on the above window. RC23.1--2 then give Q_G,infty(B_j)<=4delta+(e-1)p_16 and Q_G,u(B_j)<=p_16/(1-u delta). The event B_j is measurable on the common exterior of E.

Choose a fixed contractible rectangular spacetime patch containing E and all incident plaquettes (for example spatial vertices [-1,2]^2 x [-1,1] and times [-1,ell]); for sufficiently large periods it embeds injectively, taking the periodic cut outside the patch when needed. Raw hard-temporal crossing bits c(t) are flat signs; by multiplying spatial links on consecutive slices by cumulative flat signs, absorb these on the internal crossings, leaving any overall twist outside the patch. The decoder and spatial plaquette weights are invariant, and every such absorption is a conditional Haar-preserving change at fixed signs. Temporal gauge links remain explicit. Conditional gauge-invariant local ratios of this patch are thus the ordinary raw Wilson expressions with six staples. The MS21.3 marks continue to apply to the actual signed (now ordinary in the patch) plaquettes.

Put eps=beta^(-1/4). Call a patch small if all its plaquettes have quaternion chord distance |1-U_p|<=eps. For every specific plaquette p of the patch, MS21.3 quantifies the true uncompressed inclusion bound of the marked event |1-U_p|>eps:

    p_eps <= C beta^(9/2) exp[-(beta-1) eps^2/2].

Its time translates, distinct plaquettes even in a crossing orientation, have simultaneous product bound for the same reason. The RC23.1 moment generating function argument applies verbatim to these single-face spacetime translates, even when measured on a crossing (indicator product expansion and trace fraction use all underlying paths including c and gauge links, not independent slices). Thus the compressed stationary probability of failure per marked plaquette is <=4delta+(e-1)p_eps; the compressed finite-period bound is p_eps/(1-u delta). No use of a finite-period trace fraction at infinite period. At fixed n,beta the simple Perron trace limit for bounded cylinder functions including crossing bits follows by inserting their bounded kernels on finitely many steps and taking the remaining power of A_G/r_G to the simple top. A version avoiding any limit of discontinuous indicators is to retain the inequalities at each P, using RC23.1 with -log(Tr A_G^P/Tr A^P)/P, then take P→infinity. The probability of simultaneous good event J (all B_j fail and all patch plaquettes small) is therefore 1-o(1) in both actual normalized path laws in the stated window. Constants can depend on ell. For finite periods require the patch fits; stationary limits first at the fixed cutoff.

A gauge tree in the patch can be chosen to use none of E: after removing E the graph remains connected because every removed edge admits a three-edge bypass via transverse coordinate z=1, using no E. Gauge that exterior tree to identity, choosing a fixed root; the tree gauge depends only on the common exterior. Because the patch is contractible, every edge closed by tree paths is a loop that is a product of finitely many conjugated plaquette boundaries. The number needed is bounded by C_ell (the fixed finite patch, possible repeats allowed). Bi-invariant chord triangle inequality gives every link in this gauge within C_ell eps of identity on J. In particular this holds without assuming the actual random field globally lies in a single weak-field gauge chart.

For a specified deterministic trial array v_e on E (identity on all other patch links), multiply each E coordinate on the left by v_e in the tree gauge, then undo the fixed exterior gauge/sign chart. For the link orientation opposite a desired traversal, equivalently use its inverse as coordinate. This defines a bijective probability-Haar-preserving map T at fixed common exterior (including flat signs). Its images of J stay in the compressed domain because no decoder-witness B_j occurs; hence integral over the images is a legitimate lower contribution to the same actual normalized integral. Every affected transformed plaquette has chord distance at most C_ell eps from its trial value by telescoping products. The signed action or ordinary h=1-Re U is 1-Lipschitz in chord distance, so an error O_ell(eps) suffices for the sum of all affected actions. All unaffected terms cancel exactly between input and image. For an actual nonnegative observable F, the exact lower comparison is

    E_Q F >= E_Q [1_J exp(-beta[H(TU)-H(U)]) F(TU)]            (TS24.2)

in each finite compressed normalized path law Q, by restricting its numerator to T(J) and changing variables. In particular, upper-bound H(TU)-H(U) by the sum of ordinary trial h over affected faces plus O_ell(eps), since original affected h>=0. The same argument at period P followed by the fixed-cutoff trace-root limit proves bounds on Q_G,infty. There is no independent-field assumption or fixed-exterior volume penalty, and the common true denominator is not estimated by a bare Haar volume. This is an actual positive normalized integral lower bound with deterministic surgery, not a numerical saddle guess.

## TS24.2: weak-chart contribution to the full tube is exponentially negligible

Choose the Abelian subgroup exp(t i) in unit quaternions (any fixed imaginary unit in the tree chart). In the directed positive circulation around f, assign the same exp(t i) to all four selected links on all ell slices, and identity on all other links. Here t is fixed, cos(t)=63/64, sin(t)>0. Since the four boundary links on a slice share only f, there are twelve distinct other spatial plaquettes each of one changed link; each interior time plaquette between active slices has no change in holonomy, and the two ends have eight distinct time plaquettes each of one changed link. Thus for h(t)=1-cos(t), the ordinary affected trial action is ell[h(4t)+12h(t)]+8h(t), and central signed action with the tube flipped is

    E_ell = ell[1+cos(4t)+12h(t)] + 8h(t).
    1+cos(4t)+12h(t)=4083457/2097152,   8h(t)=1/8.
    2 - [1+cos(4t)+12h(t)] - (8/3)h(t)
       = 70397/6291456 =: gamma >0.

Hence E_ell <= (2-gamma)ell for every ell>=3. Applying (TS24.2) with W_ell=prod_j exp(-2 beta Re U_f(j)) and the trial array gives

    E_Q W_ell >= Q(J) exp[-beta(E_ell+O_ell(eps))]
                 >= exp[-(2-gamma+o(1)) beta ell], ell>=3.     (TS24.3)

Here Q is either actual Q_G,u or Q_G,infty. This lower bound integrates configurations of an explicitly realizable compact noncommuting gauge theory (the trial is an Abelian subgroup configuration; the neighborhood is the full SU(2) Haar space). It is not merely an optimization over relaxed signed cube angles. In contrast, if all tube faces have h_f<=gamma/4 then W_ell<=exp[-(2-gamma/2)beta ell]. Dividing by (TS24.3), the fraction of the true tilted measure W_ell dQ/E_Q W_ell carried by this all-weak-face event is

    <= exp[-(gamma/2-o(1)) beta ell] -> 0.                    (TS24.4)

Consequently a small-curvature-only Taylor/Maxwell treatment of this fixed tube misses almost all its mass for both true normalizers. This remains true if one first limits on h_f=o(1). This strengthens VT23.4's Maxwell divergence, which concerned only a Gaussian proxy and sufficiently large ell. The bound does not imply equality or inequality between the two true expectations of W_ell at the required physical accuracy. In particular it cannot be subtracted to obtain a lower bound on their difference.

## TS24.3: second moment of the exact alternating-edge integrated collar

Use the actual collar C_ell=prod_{j=0}^{ell-1} R_f(j) of RC23.3--4, alternating opposite parallel boundary links e,e' as the selected single link per slice. Define R=Z(beta |S-2a|)/Z(beta |S|), Z(w)=int_SU2 exp(w Re v) dv, S sum of six unit staples, a central f staple. The formula is defined even on the globally bad decoder exterior, with |R|<=exp(2beta) by the ordinary conditional integral. The purpose is to test the concrete sampler averaging this *already conditionally integrated* observable on the two normalized path laws.

A new trial: initially put the circulating exp(t i) links as in TS24.2, now with c=cos(t)=3/4 and sin(t)=sqrt(7)/4. No two of the alternate selected single links (one per slice) belong to a common plaquette, including temporal plaquettes; opposite boundary links do not have the same spatial location. Thus they may each be optimized independently to x=S/|S|, where x is written along the positive circulation. In that coordinate the three noncentral spatial staples are identity, the central staple a=exp(-3t i), and each temporal neighbor contributes exp(t i) if its slice is active, identity otherwise. Its selection is the opposite edge on neighboring active slices, so those temporal neighbors retain the trial circulating value. Put r=1 at the two endpoints (ell>=2), r=2 in the interior. Then

    k_r = 5-r+r exp(t i),  S_r=k_r+a, S'_r=k_r-a.
    |S_1|^2=281/16, |S'_1|^2=487/16,
    |S_2|^2=63/4,   |S'_2|^2=121/4.                         (TS24.5)

The base ordinary affected energy is ell * E_base + B with E_base=h(4t)+12h(t)=159/32 and B=8h(t)=2. Optimizing x from exp(t i) to S_r/|S_r| changes it by p_r-|S_r|, p_r=(5-r)c+r+cos(4t). This is exact because every other term is unchanged and no plaquette touches two optimized links. The optimization leaves C_ell trial arguments unaffected. The Haar one-link volume bound (spherical cap radius (1+w)^(-1/2)) gives universal C>0 with

    C(1+w)^(-3/2) e^w <= Z(w) <= e^w  (w>=0).

Therefore on the images T(J) for this optimized trial, C_ell^2 >= [C'(1+beta)^(-3)]^ell exp[2beta sum_j(|S'_r|-|S_r|)-O_ell(beta eps)], since the exterior staples are each within O_ell(eps) of their trial values. All selected lengths are nonzero at the trial; the Lipschitz estimate and Z bounds require no lower length on arbitrary input. Combining ordinary action transport (TS24.2) with this observable lower bound, the exponent charged for each slice, apart from B, is exactly

    E_r = E_base+p_r+|S_r|-2|S'_r|.

For r=1, E_base+p_1=8, sqrt(281)/4<21/5, sqrt(487)/4>11/2, hence E_1<=6/5. For r=2, E_base+p_2=33/4, |S_2|<4, |S'_2|=11/2, hence E_2<=5/4. Summing with B=2, the total is bounded by (5/4)ell+19/10 <= (11/5)ell for ell>=2. (At ell=1, r=0 and this bound is **not** claimed.) We conclude on the fixed-ell exponential window, for both actual normalized Q,

    E_Q C_ell^2 >= exp[-(11/5+o(1)) beta ell].                 (TS24.6)

The genuine upper first moment follows from VT23.2--6 in the A_G true-zero block itself: Tr D_0^u/Tr A_G^u <= v_adj,L^u/p_u, so common-period Hölder directly bounds E_Q W_ell <= (v_adj,L p_u^(-1/u))^ell in Q_G,u (p_u eventually >=1/16). In Q_G,infty use norm D_0/r_G <= v_adj,n/(1-2delta) and the actual stationary formula, both as in VT23. Its rate is exp[-(8/7-o(1))beta ell] for each fixed ell. The RC23.5 errors between W_ell and C_ell are superexponentially small on this window, both finite-period and stationary. Thus the **true normalized** first moment of C_ell satisfies the same upper exponential rate. No Gaussian determinant or independent slab estimate used. Dividing gives

    E_Q C_ell^2/(E_Q C_ell)^2 >=
                exp[(16/7-11/5-o(1)) beta ell]
              = exp[(3/35-o(1)) beta ell],  ell>=2.            (TS24.7)

For k independent complete finite-period samples (or k independent actual stationary path windows) the relative mean-square error of the ordinary sample mean is exactly (E_Q C_ell^2/(E_Q C_ell)^2-1)/k; hence keeping this error below a fixed positive tolerance requires exponentially many independent samples in beta. Equivalently D_2(C_ell dQ/E_Q C_ell || Q) has the stated lower bound (logarithmic form). Independent whole copies add this divergence; one field read repeatedly does not. This is not a universal sampling lower bound for other proposals, correlated coupling/control-variate estimators of the *difference*, or exact deterministic conditional integration of a larger patch. The two independent diagonal estimates do not control an off-diagonal coupled covariance. In particular (TS24.7) does not constrain a signed estimator whose leading saddles cancel before sampling; deterministic saddle cancellation is precisely what would be needed for this route.

## Source record, limits and next obligation

The exact primary-reading pins and source limitations are those in R23-REPLAY, TC23, ALP23 and reading-openai/reading-alpoge. OpenAI's Euclidean weighted compatible restriction, arithmetic/adelic comparison and simultaneous labels with common-cost accounting are tested here via one shared exterior tree, a deterministic Haar-preserving comparison and a *true* normalized second moment; no claim of an arithmetic tensor-height or Dedekind theorem applied here. Distinct from that, Alpöge's original November remark.pdf pp.1,3,4 iterated theta lift, multiplicity, and common-period averages, and the December collaborative release's separate mirror modules recorded at the ALP23 pins: the putative normalized dependence/copy budget is tested here even after the exact one-link conditional integration. Same true period is retained, but a conditional identity is not independent replication. This worker uses saved primary reading record; fresh retrieval is coordinated by lead. No new archive byte identity or Lean replay. The cited source arguments are not premises establishing Wilson bounds.

Verification: tube24.py checks exact incidence in the finite chart, rational action cost and strict gain, alternating-link staple squared lengths and rigorous rational bounds on remaining square roots, and a sign-flip perturbation of the comparison constants. It is not proof verification. The scalar Gaussian benchmark VT23.4 passes connected cancellation with physical edge tending to zero, whereas TS24.4 rejects its weak-chart mechanism as a compact Wilson approximation; the compact toron control AT23 passes normalized comparison while gapless. Same-lineage reading only.

Next hard estimate: after subtracting the two true normalization backgrounds, compare the local defect *tilted saddle neighborhoods* (not just weak W fields), e.g. by a coupled local-sign-transport estimate with error o((Nu)^(-1)) on the actual RC23 finite list. TS24.3--4 prove that replacing both measures by their ordinary weak-field local expansions omits the leading tilted mass; TS24.7 proves conditional single-link integration alone has exponentially costly ordinary relative sampling. A satisfactory alternative must use cancellation across these two normalizers or explicit deterministic larger-patch integration. No uniform eta continuation yet, no nontrivial matched isotropic construction, vacuum uniqueness or strictly positive physical spectral edge for SU(2); general compact-simple-group Yang--Mills is separate.
