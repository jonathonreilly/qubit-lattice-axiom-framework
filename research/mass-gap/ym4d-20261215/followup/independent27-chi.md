# BL27Q: square-cost comparison of the entire conditionally product thin graph

R27 same-lineage strengthening of [BL27](independent27.md) and [BL27D](independent27-dense.md). Removes the need for the **joint** relative sup-density error to be small when proving actual L2 exterior/low-band erasure and reverse information bounds. In particular doubles the allowable volume exponent in the rectangular straight-block test. No additional Wilson hypothesis; no proof of nontrivial matching or gap.

## Exact normalized comparison in the actual common exterior

For the actual normalized Wilson exterior probability pi(de), let Y comprise the edge-disjoint path holonomies in BL27/BL27D. With respect to nu=Haar^r, the true conditional graph density is p_e(y)=product_j p_{j,e}(y_j), and by all-degree Fourier contraction each |p_{j,e}-1| <= d_j where d_j=B(q_beta^(M_j)), B(x)=(1+x)/(1-x)^3-1. All p_{j,e} integrate to one separately; d_j bounds are deterministic and assume 0<=d_j<1 for every j. No assumption that sum d_j is small. Denote pbar=integral p_e pi(de), the true graph marginal. The following estimates use the same pi throughout, not an artificial separate marginal on auxiliary fields.

For arbitrary exteriors e,e' (or a.e. versions of the regular conditional laws),

    chi²(p_{j,e} nu_j || p_{j,e'} nu_j)
       = int (p_(j,e)-p_(j,e'))² / p_(j,e') dnu_j
       <= v_j := 4 d_j²/(1-d_j).                                (BL27Q.1)

All pair comparisons integrate positive normalized densities; product and Fubini then give exactly

    1+chi²(p_e nu || p_e' nu)
       = int p_e²/p_e' dnu
       = product_j (1+chi²(p_(j,e)nu_j || p_(j,e')nu_j))
       <= product_j (1+v_j) =: 1+V.                             (BL27Q.2)

At finite cutoff the density lower bound product_j(1-d_j)>0 suffices for every division, but **none** of the estimates below pays its reciprocal. Jensen applied pointwise to the convex function 1/t yields 1/pbar <= integral 1/p_e' pi(de'), hence

    int [int p_e²/pbar dnu] pi(de)
     <= int int [int p_e²/p_e' dnu] pi(de) pi(de') <= 1+V.        (BL27Q.3)

The left-minus-one is precisely chi²(P_(E,Y) || P_E x P_Y). In particular for arbitrary cutoff-dependent complex f of the entire graph, centered by its actual mean under pbar nu, with finite true L2, Cauchy-Schwarz pointwise in e gives

    |E[f|E=e]|²
       = |int f(p_e-pbar) dnu|²
       <= ||f||_(L2(pbar nu))² chi²(p_e nu || pbar nu).

Thus

    || E[f | E] ||_(L2(pi)) <= sqrt(V) ||f||_(L2(P_Y)).         (BL27Q.4)

In particular the operator maximal correlation from the centered true graph functions to the actual exterior is at most min(1,sqrt(V)). This argument is valid for arbitrarily rare/fine-precision f; a total-variation argument alone would not imply the normalized maximal-correlation estimate. It is also valid for exterior-dependent conditional shifts of the path labels so long as the common factor probability is exactly as above. If another exterior-measurable L2 mark is paired with f, bound its connected covariance by Cauchy-Schwarz with (BL27Q.4).

For a fixed pair, D(p_e nu || p_e' nu)=sum_j D(p_(j,e)nu_j || p_(j,e')nu_j) <=sum_j v_j by exact product normalization and log t<=t-1. Convexity of D(p||q) in p for fixed q and in q for fixed p gives

    D(P_E x P_Y || P_(E,Y)) = int D(pbar nu || p_e nu) pi(de)
       <= int int D(p_e' nu || p_e nu) pi(de)pi(de')
       <= sum_j v_j.
    D(P_(E,Y) || P_E x P_Y) <= sum_j v_j.                         (BL27Q.5)

In particular actual reverse information of the retained graph against exterior is at a square per-coordinate error cost, not a uniform joint L-infinity cost. No assumption about pi's correlations or heat. This is still *only the retained long thin graph*, not the full endpoint field of the LP25 criterion.

Even the normalized total variation comparison of the whole conditional graph law to Haar product has square cost:

    chi²(p_e nu || nu) <= product_j (1+d_j²)-1,
    ||p_e nu - nu||_TV <= (1/2) sqrt(product_j (1+d_j²)-1),       (BL27Q.6)

where TV denotes supremum over events. This factorization uses independent graph coordinates at fixed exterior. Integrating over pi gives the same TV bound on the blocked field's true marginal. Equation BL27Q.4 does not follow merely from BL27Q.6; it uses the pair comparison to the true marginal, avoiding a hidden reciprocal rare-label factor.

## Consequences at the whole dense blocked lattice

BL27D.5 permits M_j>=b-2 for straight products of coarse link intervals lengths>=b>=3, no conflict among all interior selected links. Set d=B(q_beta^(b-2)), v=4d²/(1-d). All r coarse graph coordinates have that bound, and V<=(1+v)^r-1<=exp(rv)-1. Hence r exp[-2(b-2)/(4 beta+1)]->0 suffices for V->0 and the TV and information bounds to vanish (with d<1 eventually). Take L_i<=exp(C_i beta), D=sum C_i with fixed C_i>0 (spatial axes only for one slice), and b=ceil(K beta²) with **K>2D**. Then

    2(b-2)/(4 beta+1) - log r >= (K/2-D) beta - O_K(1) -> infinity.

At these parameters entire straight-product blocked link field approaches iid Haar in TV, both full conditional graph/exterior information directions tend to zero, and centered covariance between graph and any exterior observable goes to zero **in normalized L2 operator norm**, all even if ab->0 and r diverges. At K between 2D and 4D the earlier joint relative sup bound from BL27D may be useless. We do not claim small sup relative error here. In the spatial slice, pass to the actual stationary law at each fixed cutoff first exactly as in BL27.6. For every true centered gauge-invariant f of the entire coarse spatial graph, next-slice f is measurable in the exterior, giving

    0 <= <f,P f> <= min(1,sqrt(V)) ||f||²,
    ||1_(P>=exp(-a H_*)) f||² <= exp(a H_*) min(1,sqrt(V)) ||f||².

For graph positive-time marks separated from their reflections, the same covariance bound forces the centered reflected norm to vanish under bounded ordinary L2. The full straight-product block field thus loses the low-energy observable space at a weaker b-scale than BL27D. The retained field cannot be assumed to describe the physical spectrum. The massless Maxwell control in BL27/BL27D passes UV loop erasure despite gapless engineering-normalized curvature excitations; therefore neither this stronger comparison nor its reverse KL bound proves a mass gap. No restriction on thick smeared or flowed observables beyond failure of the thin-graph premise.

## Why the square cost matters (and cannot generally be dropped)

A normalized abstract common-exterior control: fair S=+-1, and Y_j in +-1 conditionally iid with P(Y_j=y|S=s)=(1+s epsilon y)/2. Then each conditional coordinate density relative to the fair bit differs by epsilon, while the joint conditional sup error equals (1+epsilon)^r-1 on a fully aligned pattern. For r epsilon^2->0, BL27Q.4 gives uniform L2 erasure even if r epsilon->infinity, so the sup bound cannot justify the same result. Conversely if r epsilon^2->infinity, X=sum_j Y_j satisfies E[X|S]=r epsilon S, Var(X|S)=r(1-epsilon²). Chebyshev shows the sign test of X recovers S with error <=1/(r epsilon²). Equivalently normalized covariance of X and S has square r epsilon²/(1-epsilon²+r epsilon²)->1. Hence generic conditional product comparison cannot erase arbitrary many weakly biased common labels at zero cost; the square budget is sharp as a scaling threshold in this family, not claimed optimal in actual Wilson. This control shares exterior, not independent full experiments.

Replication of k genuinely independent true complete fields tensorizes the chi-square product measure comparisons: accumulated 1+chi² bounded by (1+V)^k, and forward/reverse information costs at most k sum_j v_j. Such draws cost k times an actual normalized full-field oracle (AL26P at finite cutoff remains spatial-exponential). No cost-free multiplication of Wilson data. The common index is the *actual exterior law* and the proof compares full normalized distributions before multiplication. The source discipline and exact read locations are those in BL27 (direct OpenAI simultaneous midpoint decomposition and distinct original Alpöge common period / December M62381 mirror scale-error budgeting); the useful operation here is square-norm multiplication and common-normalizer comparison with all multiplicities charged, not any transfer of an arithmetic premise. Relation to Chatterjee's older fixed-degree perimeter argument is as in BL27; this further estimate is a normalized information consequence of the all-degree SU(2) bound. Finite [diagnostics](independent27-chi.py) check actual marginal chi-square with dependent common labels, reverse/forward KL, rare-readout normalization, and both regimes of the bit control. Same-lineage only; no formal or independently audited proof.

Next: find a thick gauge-covariant coarse field with nonvanishing low-energy projection after this proven thin-graph erasure, and bound its actual matching and connected dynamics. Neither existence of a matched interacting continuum, vacuum uniqueness nor positive physical energy edge has been proved, even in SU(2); arbitrary compact simple groups are a separate problem.
