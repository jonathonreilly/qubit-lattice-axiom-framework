# Exact constant spatial magnetic-class dominance through the temporal soft interpolation

R21 residual worker, 16 December 2026 UTC, same-lineage, conditional on PT20.1–2 and the H17.1 pressure/folding inputs. This solves a specific sector normalization problem left after FF20: keep spatial cubes all closed (z_{123}=0), but allow independently homogeneous temporal cube fugacities eta_{ij}=z_{0ij} in [0,1]. On this positive transfer, at each finite period the *true constant* magnetic-zero sector dominates all constant magnetic sectors, and the decoded-zero block normalized heat compares to this true zero block at exponential sizes. This does NOT release spatial closure to the unrestricted cosh adjoint or prove the remaining physical spectral estimate.

## MS21.1: exact fixed-sector model after absorbing spatial exact signs

Let ordinary time be 0 of period P, spatial side n, N=n^3, all periods >=4. In the joint-space PT20.1 transfer with z_{123}=0, spatial bit cochains b_s(t) must be closed. Let Q_mu project to true class mu in H^2(T^3,F_2), and fix one closed representative sigma_mu, the same on all time slices. For paths entirely in that class, write b_s(t)=sigma_mu+d_s a(t) (a choice exists, no need canonical). Absorb these exact signs into raw spatial links and into temporal crossing bits c(t), by shifts a(t)+a(t+1). Haar and uniform crossing bits are unchanged. Mixed cube weights become eta_{ij}^{|(d_s c)_{ij}|}: sigma at the two endpoints cancels. Let L_mu(P) be the actual fixed-sector partition without the constant spatial bit mass:

L_mu(P)= integral dU 2^(-3NP) sum_{c(t) in C^1(T^3,F_2)}
  exp[-sum_{spatial f} t_f h_f^{sigma_mu} - sum_{temporal faces} t_f h_f^c]
  product_{i<j, spatial} eta_{ij}^{|(d_s c)_{ij}|},

where we allow nonuniform face couplings t_f>=0 and use 0^0=1. Spatial class reference mass is exactly 2^(-N-2) per slice (PT20.1: exact code dimension 2N-2, spatial 3N bits), so at uniform couplings

MS21.1: Z_mu(P):=Tr (Q_mu T Q_mu)^P = 2^(-(N+2)P) L_mu(P).

There is no other scalar in L_mu; c are ALL 3N spatial edge-bit variables per original temporal crossing, with reference probability Haar. The raw c=0 contribution to L_0 at uniform beta is 2^(-3NP) ordinary Wilson Z_W. This lower bound is used below only per-volume to pay partition ratios.

## MS21.2: transfer read along a spatial direction

The key new step is to fold the fixed-sector model in a direction transverse to original time. Choose spatial axis i, j,k the other two spatial axes. A slice normal to i carries raw SU(2) links in directions 0,j,k and *two* tangential bit families b=(c_{0j},c_{0k}), with independent uniform reference. Each crossing carries bits a=c_{0i} on old-time-link positions of the slice, also uniform reference. The mixed cube penalty across i has exactly exponent b+b'+d'a, with (d'a)_{0l}(x)=a(x)+a(x+e_l), l=j,k (there is no difference in direction 0). Purely tangential mixed cubes 0jk contribute the remaining eta_{jk} weight in the tangential multiplier. There are no spatial cube signs left to penalize (fixed sigma was closed initially, and we keep the formula L_mu when removing twists).

The crossing SU(2) face weight on link of type 0 has sign a, while on links of type j,k has the fixed spatial sign sigma_{ij}, sigma_{ik} in that layer. Strip these latter signs first. Fourier transform only in b with unit-norm characters for uniform bits. With v=(v_{0j},v_{0k}), the Fourier scalar from the cube penalty is

product_{l=j,k} product_x [1+(-1)^{v_{0l}(x)} eta_{il}]/2 >=0.

Indeed the convolution in b has this transform, and the d'a shift multiplies it by (-1)^{<d'^T v,a>}. Averaging a combines each corresponding raw time-link crossing into exp(-t) cosh(t r) or exp(-t) sinh(t r), according as (d'^T v)=0 or 1. For each remaining spatial slice link, the stripped crossing is exp(-t) exp(t r). All are positive semidefinite group convolution kernels for every nonnegative coupling: before gauge integration, r is the inner product on unit quaternions, and the even, odd and full power series have nonnegative Gram coefficients. The product commutes with the orthogonal vertex gauge projection (central convolution), preserving positivity. The crossing is therefore compact PSD, diagonal in bit Fourier sectors, including eta=0,1. Tangential weights are positive multipliers (nonnegative if eta=0), with the actual signed spatial jk faces, b-signed 0j and 0k faces, and eta_{jk} penalties. Multipliers do not have to commute with crossing.

A fixed sign on a crossing spatial ij or ik face is exactly restored by applying the central sign unitary on the corresponding j- or k-link at one endpoint. It acts trivially on the bit coordinate and commutes with the entire stripped crossing, including its gauge projection and Fourier scalar. Thus the signed mixed step has the genuine factorization M_l^(1/2) C_l^(1/2) U_l C_l^(1/2) M_{l+1}^(1/2). The signed unitary is not assumed to commute with tangential weights. Probability reference factors in all kernel traces simply count each c-bit and each Haar variable once, as in the original L_mu. These identities apply to every nonuniform nonnegative face coupling.

For completeness the transfer in the original time direction 0 is also PSD when no crossing fixed spatial signs need removal. Its crossing is product central convolution C, commuting with all sign U_c, multiplied by the normalized/un-normalized average of U_c with product eta^{|d_s c|} weights. That average is PSD by Fourier expansion of each factor eta^{b}=(1+eta)/2+(1-eta)(-1)^b/2 (D20.1), including arbitrary homogeneous orientation eta and arbitrary nonnegative crossing couplings. Tangential M contains the fixed spatial signs. This is on the full gauge-invariant slice space, with the flat-neutral projection implicit in the c-average since the weights are flat-translation invariant. No extra flat mass when taking the trace.

## MS21.3: all fixed-sector traces dominated by true magnetic zero

At uniform beta and eta use MS21.2 and the signed-crossing Schatten split D19.1 along i. Over the n steps use Hölder with exponent n, split through the two C_l^(1/2) factors and the norm-one U_l, to get the geometric mean of the replicated unsiged-crossing trace powers with M_l or M_{l+1} copied along i. All spatial crossing signs ij and ik are removed; only tangential spatial jk signs remain, copied from one layer. The c-weight and eta_{0ij}, eta_{0ik}, eta_{0jk} constraints have EXACTLY the original form in each replicated factor: Fourier-positivity was established with the retained c variables, not by discarding them. Replicate only **spatial** directions; fixed crossing signs are removed from every spatial orientation after the three spatial folds. The final partition in every branch is L_0(beta,eta). This requires no diamagnetic comparison against an arbitrary frustrated integral term-by-term, which would not follow from D19.1 with a different denominator. Every intermediate branch is allowed to have arbitrary fixed spatial signs, so no need assert closure of copied representatives. No temporal sign c was erased or replaced independently per plaquette.

MS21.2 (dominance): for all P,n>=4, beta>=0, and eta_{ij} in [0,1],
  L_mu(P) <= L_0(P),  Z_mu(P) <= Z_0(P).

At fixed n,beta,eta, P->infinity gives each compressed fixed-sector Perron top <= the zero-sector top. This follows from actual compact PSD trace powers and not a comparison of heat eigenvalue ratios. At eta=0 it recovers the constant all-closed class inequality; at eta=1 the spatial constraint remains, so this is not the unrestricted adjoint. Different classes may still share the top.

## MS21.4: actual within-zero-sector simultaneous mark bound

For mu=0 (after sign absorption) there are no fixed spatial signs. MS21.2's actual positivity in ALL FOUR directions with nonuniform couplings permits S19.2's simultaneous four-direction fold on a deterministic mark set S with coupling 1 instead of beta. Every replicated model keeps its c variables and fugacities unchanged, so an unmarked terminal orientation model is exactly L_0(beta,eta). Each terminal with marks is <=1 because the reference Haar and bit measures are probabilities and all weights <=1. The retained c=0 contribution gives L_0>=2^(-3V) Z_W; H17.1 bounds L_0^(-1/V)<=C beta^(9/2). The expected number of marked orientation families is |S|/V exactly as S19.2. Hence the true normalized fixed-zero-sector experiment satisfies

MS21.3: E_{bar Q_0} exp[(beta-1) sum_{f in S} h_f] <= (C beta^(9/2))^|S|,

uniformly P,n>=4 and eta in [0,1]. Here h_f are the actual signed actions with spatial sigma=0 and sampled temporal bits c. There is no block-conditioning loss or discarded-event division. This estimate also controls the preferred-sign errors on a spatial slice in this actual ensemble, by h>=1 on those events. In a Borel-lift representation the actual spatial word is exact (center link changes translate it by an exact word); for half-error counting relative to the nearest closed decoder g, work equally in raw-U lifts where the spatial sign word is zero. As in F20.6, a wrong class or tie forces a nontrivial winding difference component with at least n edges and half errors. The simultaneous bound and rooted count yield, with absolute c,C>0 and sufficiently large beta,

MS21.4: bar Q_0(g(A_t)!=0) <= delta := C N exp(-c beta n).

This is uniform all periods including the fixed-cutoff stationary zero-sector limit. It uses the new **within-block** fold, not the small global probability conditioned on a potentially tiny block.

## MS21.5: common decoded-zero heat at exponential scales, own tops included

Return to full z_{123}=0 transfer T, normalize it by its actual largest eigenvalue. Under the full circular path law, b_s(t) and b_s(t+1) are closed, and different true classes imply the mixed temporal word b_s(t)+b_s(t+1)+d_s c(t) is a spatial closed nontrivial homology class. Its dual has a connected component of at least n edges. PT20.2 plus the cube cost divided by four as F20.2 and rooted counting bound

Q(mu_t != mu_{t+1}) <= eps := C N exp(-c beta n)

uniform in all periods and temporal fugacities. Preference/decoder mismatch Q(g(A_t)!=mu_t) is also bounded by delta above (enlarge constants), directly from PT20.2 and the spatial half-error argument without any repair. Both events are evaluated in the full path law, not conditionally independent.

True-class pinch D=sum_mu Q_mu T Q_mu has Tr D^u>= (1-u eps)Tr T^u by the union bound. By MS21.2, Tr (Q_0 T Q_0)^u >= Tr D^u/8. Its norm r equals ||D||, and r>=1-eps by the degenerate-top projection argument of FF20.1 (at each fixed n,beta,eta, the stationary mismatch is still bounded by eps and the Rayleigh trace on the top eigenspace gives this lower bound). Thus at finite u with u eps<1 the full path weight of constant true zero class is at least (1-u eps)/8.

Let B=G_0 T G_0 where G_0 projects to decoded class zero, which is independent of b_s and commutes with Q_mu (both multiplication). The true-constant-zero path event and all-decoded-zero path event coincide outside the union of u decoder mismatches; no extra class-change event needed for this symmetric difference. Consequently

|Tr B^u/Tr (Q_0 T Q_0)^u - 1| <= 8u delta/(1-u eps).

For the *actual* top r_B, upper bound r_B<=1. Lower bound by restricting to Q_0 G_0 T G_0 Q_0: inside the true zero transfer the stationary pair has both decoded labels zero except on probability <=2delta by MS21.4. Fixed-cutoff compact positive trace limit on the true top eigenspace, possibly degenerate, gives r_B>=r(1-2delta). Hence with M_B=Tr(B/r_B)^u, M_zero=Tr(Q_0 T Q_0/r)^u,

MS21.5 (normalized sector comparison):
  [1-8u delta/(1-u eps)](1-eps)^u <= M_B/M_zero
  <= [1+8u delta/(1-u eps)](1-2delta)^(-u),

provided u eps<1, 2delta<1 and the displayed lower bound is only useful when positive. This is uniform for every fixed exponential growth of n,u with beta, n growing exponentially, so u(delta+eps)->0, including the hypothesized one-loop scale (not assumed matched). Same decoded-zero observable through all temporally softened spatial-closure endpoints, ***own*** normalization compared without inverse-volume raw pressure subtraction or a long-probe rarity condition. The zero block's heat itself remains to be estimated. In particular the true constant-class probability tends to zero as P->infty at fixed n if class changes occur; our top proof took the stationary **pair** limit first and uses the separate within-zero-sector stationary mark bound, not the finite-period trace fraction at P->infty.

## MS21.6: consequence for the integrated temporal sign log action

In MS21.1 with mu=0, fix the actual raw SU(2) links U and integrate only the temporal c bits. Their graph uses shared mixed cubes 0ij at fixed t and degree uniformly bounded, each bit touches four cubes. Thus the local conditional odds, boundary-coupling proof, pointwise lower log envelope, random ordering and annealed path bound LG21.1–3 apply verbatim for eta_{ij}>=exp(-a beta) (0<a<1/2), now with the actual within-sector mark estimate MS21.3. Keep spatial signed Wilson weight unchanged; use uniform 2^(-3V) reference for c. This yields a finite-range homogeneous **continuous raw SU(2) local log weight** for the true zero block, with relative partition error <=C V exp(4a beta) kappa_beta^(R+1), where kappa_beta=C beta^(9/2) exp[-(2-4a)beta/3]. Its positivity is a scalar weight property, not a PSD transfer assertion. No loss delta_P/p_{0,P}. The true normalized zero-sector heat has the analogous uniform bound B_beta=C N+O(log beta), since fixed-sector raw L_0 lies between exp(-C V) beta^(-9V/2+3/2)(1+log beta) and exp(C V) beta^(-9V/2+3/2)(1+log beta): lower by c=0, upper by relaxing spatial bits/temporal cube weights to the full adjoint partition with scalar factor at most 2^(3V) (or by taking the b_sp=0 subset of the full bit average). Thus the common-period long probe of LG21.4 works for this block itself, with fixed R as there. Compose with MS21.5 for actual decoded-zero heat. This integrates soft temporal signs at stable sector normalization and makes explicit the residual continuous field problem. The hard end eta=0 is not covered by the LG21 log approximation (but is covered by MS21.5 itself), and z_{123}>0 remains outside this dominance and within-block fold argument.

Sources and controls: reuse the pinned separate OpenAI and Alpoge records as described in residual21 and flux20. Concrete adaptation is a common period with exact constant-sector multiplicities before the PSD signed fold; crucial to keep the temporal c-bit Fourier factor rather than importing any tensor-rank/divisibility theorem. Branches in the Schatten geometric product preserve the same periods but are deterministic replication choices, not independent Yang-Mills configurations. Independent whole experiments add their log costs. The massless Gaussian already in LG21.7 can be tensored with a trivial sign/class sector; dominance and pinching are then exact while normalized heat has its slow mode. No fresh primary-source retrieval in this second attempt; all previous pin and mirror caveats remain. [Finite diagnostics](sector21.py) check the partial transverse bit Fourier factor including anisotropic fugacities/endpoints and the normalized comparison arithmetic for a positive finite transfer; not independent proof verification.

Next: extend the dominance/within-block estimates when spatial constraints are released (z_{123}>0), or compare the integrated local signed continuous action to a passing continuous heat estimate at the matched physical scale. Neither this exact sector normalization nor the bounded-range log action establishes a mass gap, physical continuum matching or general compact-simple-group theorem.
