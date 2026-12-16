# Simultaneous erasure of bounded interacting, externally anchored spatial blocks via good temporal runs (CB26)

16 December 2026 UTC, R26 OpenAI GPT-6.2 assistant, same-lineage working argument. Relative to TL25/TG25, selected spatial links may now share plaquettes within bounded connected components. The conditional **whole block** contraction through a sufficiently long finite good and aligned temporal run has arbitrarily small prescribed positive activation, rather than a per-link fixed activation. Uses prior actual ordinary Wilson fractional mark bounds AB24.1/AC24.1/S19.3/H17.1 and temporal-gauge stationary transfer CF22/TL25. No new verification of those inputs; physical scale matching not assumed proved.

## CB26.1. Conditional actual block chains and exterior witnesses

Use precisely TL25.1’s ordinary stationary path density in temporal gauge, normalized by the actual Perron root and Perron vector. Work on the simultaneous gauge-invariant (optionally additionally flat-center-neutral) space, with its true reversible PSD Markov operator P and stationary pi. Fix n>=4, beta>=2. Let I be a deterministic erased spatial-link subset, partition into its connected components for adjacency by shared spatial plaquette. Assume k such nonempty blocks B, size at most fixed integer m>=1, and for every e in each B let b_e>=1 be the number of its incident spatial faces containing only e from I. (A block may have arbitrary internal faces.) No link in another block shares any incident face. Condition on all non-I link coordinates throughout a finite stationary segment and on selected endpoint blocks. Conditional interior path law factors over blocks exactly, because the original Wilson spatial action and temporal kinetic factors have no cross-block interactions and endpoint Perron weights are fixed. This is independence *conditional on one common actual exterior and endpoints*, not independence of complete field copies.

For block B and time t the b_e exterior staples give vector A_e(t) in R^4, |A_e(t)|<=b_e<=4. Write u_e(t)=A_e(t)/|A_e(t)| when nonzero; on zero resultant the good event below fails, so no arbitrary reference anchor needed there. Write h(g)=1-Re(g)=|g-1|²/2. For each internal face p (>=2 selected edges), h_p(x_B;z_t) is its actual action in block values and fixed exterior. Removing only constants depending on exterior, the interior block action on times t=1,...,M (endpoints 0,M+1 fixed) is exactly

    E(x)=sum_{t=1}^M sum_{e in B} |A_e(t)| h(x_e(t) u_e(t)^-1)
       +sum_{t=1}^M sum_{p internal} h_p(x_B(t);z_t)
       +sum_{t=0}^M sum_{e in B} h(x_e(t) x_e(t+1)^-1).

Here the first term is b_e exterior face action minus b_e-|A_e(t)|, and at A_e=0 the term is zero. All summands nonnegative. Conditional density proportional to exp(-beta E) relative to product probability Haar, with exact conditional normalization.

Fix 0<tau<1/2. Define good slice, from exterior alone, by every |A_e(t)|>=b_e-tau and sum of internal plaquette actions at anchors u(t) <=200 m tau. Let S_B be all distinct spatial faces meeting B, |S_B|<=4m. If H_B(x)=sum_{p in S_B}h_p(x)<=tau for any completion of that exterior, then for each e,
    
    b_e-|A_e| <= sum_{p external at e} h_p(x)<=tau,
    |x_e-u_e|²/2 <= tau/|A_e|<=2tau.

Quaternion product telescoping (inversion is chord isometric) gives for each internal p

    |U_p(u)-1| <= |U_p(x)-1| + sum_{e in p cap B}|u_e-x_e|
               <= sqrt(2tau)+8sqrt(tau) <10sqrt(tau).

Thus h_p(u)<=50tau, and <=4m internal faces suffice for total <=200m tau. Therefore failure of good-slice event implies H_B>tau on **every** completion, hence in actual path. Both the good slice and its witness are invariant under the simultaneous gauge and flat-sign actions.

Let F_B be the distinct exterior links entering at least one one-link exterior staple of B, cardinal <=12m. At each strict interior temporal crossing define good crossing by H_F(x_t,x_(t+1))=sum_(e in F_B)h(x_e(t)x_e(t+1)^-1)<=tau. For adjacent good slices and a good crossing, each single exterior coordinate moves by chord <=sqrt(2tau). Each staple is product of 3 exterior quaternions, and at most 4 staples sum into A_e, so |A_e(t+1)-A_e(t)|<=12sqrt(2tau). Normalize two nonzero vectors of lengths >=1/2: |a/|a|-b/|b||<=2|a-b|/min(|a|,|b|). Thus

    |u_e(t+1)-u_e(t)| <=48sqrt(2tau),
    sum_(e in B) h(u_e(t+1)u_e(t)^-1)<=2304m tau.           (CB26.1)

All statements use the common temporal-gauge frame (the mixed plaquette trace is exactly the temporal crossing action there). They do not require fixing the gauge independently on the two slices. Failure of good crossing is an exterior mixed-face witness, again simultaneous gauge invariant and symmetric under reversing the crossing. If F_B empty, the crossing condition is vacuous.

## CB26.2. Arbitrarily small activation across one sufficiently long good run

Fix arbitrary target activation theta>0 and max block size m. Choose constants 0<r<1, tau>0 and integer M>=4, all independent of n,beta. Sufficient choices are

    r² = min(1/4, theta/(128m)),
    M >= max(4, ceil(8192m/r²)),
    tau <= min(1/4, r²/(4096*3000m), r²/4608, theta/(1600m)).

Call [0,M+1] good if times 1,...,M are good slices and strict interior crossings 1->2,...,M-1->M are good; impose no constraints at boundary steps 0->1,M->M+1. Fixed exterior good run, **arbitrary endpoints** x_0,x_(M+1). The all-anchor interior trial has energy

    E(u) <= 4m + (200+2304)m tau M
         <= 4m+3000m tau M <= r² M/1024.

The last bound follows from choices: 4m <= r² M/2048 and 3000m tau M <= r² M/4096. The boundary crossings cost at most 4m; they need not be near anchors. At each interior link take product cap of chord radius delta=(1+beta)^(-1) around its anchor. Haar probability of a cap is >=c delta³ absolute for SU(2)=S³ and 0<delta<=1. Perturbing all interior coordinates by at most delta changes external resultant term by <=4mM delta, internal face action total by <=4mM delta (count its selected edge incidences), temporal action by <=2mM delta (each changed coordinate in two temporal faces). Thus the true conditional partition integral is at least

    [c(1+beta)^(-3)]^(m'M) exp[-beta(E(u)+10mM delta)]

where m'=|B|<=m, c<=1 chosen absolute, and reference probability Haar. No replacing the denominator by a trial Perron value. The denominator estimate is merely a one-sided bound on this finite conditional normalizer.

Let N_bad be the number of interior slices where any selected coordinate has chord >r from its anchor. Each bad slice costs at least r²/4 in the nonnegative sum for E, from |A_e|>=1/2. On N_bad>=M/64, E>=r² M/256. Comparing actual numerator and denominator with probability Haar gives, for all sufficiently large beta depending only on m,theta,M,tau,

    Pr(N_bad>=M/64 | exterior, both endpoints) <= exp[-beta r² M/1024],
    E[N_bad | exterior, both endpoints] <= M/32.          (CB26.2)

Indeed E(u)<=r² M/1024, residual cap and logarithmic-volume price per beta M tends to zero at fixed m,M; choose beta threshold so total exponent gap is >=r² M/1024 and tail <=1/64. This is uniform even if endpoint values are exponentially unlikely. Consequently (CB26.2) holds also for arbitrary mixtures over one or both endpoints. In particular for the forward run transition from input endpoint v to output endpoint w, with any fixed positive continuous terminal unary weight g(w) (including the actual normalized future message) it holds for every input v. No claim of unconditional independent lines.

For any pair of such input rows v,v' with the same terminal weight g, compare their actual normalized **full run path laws**. For each t=2,...,M-1 let failure be that either adjacent block (times t-1,t+1) is not r-close to its anchors in every selected link. By the union bound, sum of failure probabilities over these t is <=2 E N_bad <=M/16 in each row. Over both rows the average failure is <=M/[8(M-2)]<=1/4. Hence some interior t (allowed to depend on both rows) has neighbor-good probability >=3/4 in both laws. Given its two adjacent blocks, interior selected block at t has true normalized density exp(-beta E_cond)/Z_cond, where E_cond is the nonnegative external/internal spatial action and the two crossing actions from those blocks, dropping exterior constants as above. For both neighbors r-close to their own anchors, (CB26.1) and tau<=r²/4608 give

    E_cond(u(t)) <= 200m tau + m (r+48sqrt(2tau))²
               <= 200m tau +4m r² <= theta/4.

Z_cond<=1 because E_cond>=0 relative to probability Haar. In the common product cap of radius delta=(1+beta)^(-1) at u(t), energy increases by at most 10m delta, so each such normalized conditional dominates the same cap probability measure with mass >=[c(1+beta)^(-3)]^(m') exp[-beta theta/4-10m]. Marginalizing actual neighbor distributions proves both rows have a common mass at time t at least

    gamma = c_m (1+beta)^(-3m) exp(-theta beta),             (CB26.3)

where positive c_m<=1/2 depends only on m (decrease to absorb 3/4, exp(-10m)). The bound is intentionally weaker than theta/4. Conditional law of the future after t given its selected coordinate is the same in both rows, by the local path action and same terminal weight, so common mass propagates to final endpoint w (TV data processing). Thus the forward normalized run row has TV coefficient <=1-gamma for arbitrary positive continuous terminal weight and any input pair; same for reverse with arbitrary initial weight. The selected overlap time may vary between row pairs and between block chains: Dobrushin coefficient is a pairwise supremum, so a common preselected t is not needed. This does not use an assumption of a fixed good cap for every path coordinate.

The argument holds for interacting blocks because it bounded one **block** normalizer and action, not a product of its interacting link normalizations. It does not require any sharp single-link overlap theorem. The price M depends badly on m,theta, and good thresholds become small, but they are fixed before beta grows; no claim polynomial cost if m grows with cutoff.

## CB26.3. Whole-window correlation and discarded endpoints

As TL25.2, the compact true adjacent-pair (here run-endpoint) conditional probability operator K and its reverse K* are contractions preserving constants. K*K compact and positive; nonconstant eigenfunctions at nonzero eigenvalue have continuous versions. Oscillation contraction for K and K* bounds each by 1-gamma on a good run, giving centered singular norm <=1-gamma. (Bad runs use 1.) Composing actual conditional block Markov kernels across several consecutive runs and tensoring the conditionally independent blocks gives centered norm <=(1-gamma)^g if each block has >=g good runs. This is maximum over factors, not sum or product of costs.

Message comparison uses geometric interpolation safely here because CB26.2-3 allowed **arbitrary positive continuous** endpoint weights, not only vMF mixtures. For two positive continuous messages m0,m1 at a run boundary, define m_s=m0 exp(s log(m1/m0)). Differentiating log of their integrated output at each starting endpoint gives expectation of log(m1/m0) under its true normalized forward row with terminal weight m_s; difference between two starting endpoints <=(1-gamma) osc(log(m1/m0)) for good run, <=osc for bad. Integrating s proves log-ratio oscillation contraction by 1-gamma per good run. Reverse similarly. Initial fixed selected endpoint alternatives at far end need one run to turn into positive continuous messages. After that first run the osc of the log-ratio is <=4beta m: the only differing weight on last crossing is exp(beta sum x_e dot (w_e-w'_e)), whose values lie between exp(-2beta m) and exp(2beta m), so integrating against identical rest preserves this interval. Drop first run's good contraction if present.

Choose even R>=2 and L=R(M+1). Divide each half of [-L,L] into R consecutive equal runs of length M+1. Define exterior B_good to mean every block has >=R/2 good runs on each half; note symmetry under time reversal. On B_good the conditional block pair 0,L (given whole complement and original endpoints as in TL25.4) has centered norm <=xi, where

    xi=(1-gamma)^(R/2-1), epsilon=8beta m k xi.

The central conditional selected-coordinate density at time 0, when the selected endpoints +/-L vary arbitrarily, has pointwise density ratio exp(+-epsilon) for every pair of alternatives. This follows from both contracted left/right message factors for each block (plus identical central spatial action in them), osc <=8beta m xi per block; normalized log ratios lie within this osc around zero. Tensor product over blocks (fixed endpoints, fixed common complement). Any mixtures over selected endpoints, including correlated mixtures across blocks, preserve these normalized density bounds. These are exact conditional probability comparisons, not an independence assumption for discarded endpoints.

## CB26.4. Actual joint bad-run mark bound and one energy price

For n>=6 in the inherited AB24/AC24 mark-bound scope, a fixed block B and time, AB24.1/AB24.3 with fractional attenuation 1/2 gives

    ||P^(1/2) 1_(H_B>tau) P^(1/2)||_inv <= min(1,K^(4m)exp(-beta tau/2)).
    
AC24.1 with same attenuation for H_F at a crossing gives ||P_C||_inv<=min(1,K^(12m)exp(-beta tau/2)), P_C nonnegative kernel marked on H_F>tau. Use p=min(1,K^(12m)exp(-beta tau/2)) with absolute K>=1. Both normalize by the same actual uncompressed ordinary top. These inputs are trace-root consequences at fixed cutoff and not assumptions of time independence. Each bad run has a witness among M interior slice marks or M-1 strict interior crossing marks. For any specified distinct runs and selected witnesses, the marked path operator on [-L,L] is a product of contractions P, spatial multipliers and crossing kernels; extract half a free P on both sides of each spatial mark. Run endpoints are guard times: strict interior slice marks have both adjacent crossings in their run, while crossing marks occur only between interior sites; between witnesses in different runs there are enough unmarked transfers for these two half factors with no conflict. Thus norm on invariant subspace at most p^j for j marked runs (regardless of temporal dependence). Use positive domination and absolute values of invariant test functions for unions. For at least R/2 bad runs among R there are <=2^R choices of R/2 runs and <=(2M)^(R/2) choices of witnesses. Union over 2 halves and k blocks gives norm of the reversible kernel for failure of B_good at most

    b_*=min(1, 2 k 2^R (2M p)^(R/2)).                    (CB26.4)

Trivial 1 by positive domination by P^(2L). No all-good-volume probability required. Marked operator products may be non-PSD; only norm and positive kernel used. Failure event is exterior-measurable and invariant under simultaneous gauge/flat acts and full time reversal. For invariant unit f, E_1=<f,(I-P)f>, stationary symmetric endpoint identity bounds E[|f(X_-L)|² 1_bad]<=b_*+2L E_1. Moving weight to X0 by same-path L² triangle (no higher moments) yields

    E[|f(X0)|² 1_bad] <=2 b_* +8 L E_1.

Precisely the TG25 single state-energy cost, after the whole union and all witnesses.

Use stationary path segment [-L,2L]. Exterior record B is all coordinates outside I in [-L,L]; E includes all those exterior coordinates in [-L,2L] and selected endpoints -L,2L. Given E, conditional law factors over blocks throughout interior. On B_good, covariance bound of CB26.3 gives (1-xi)Var(f(X0)|E)<=E[|f(X0)-f(X_L)|²|E]. Moreover CB26.3 compares selected central marginal given B to given E (both are mixtures over short-interval selected endpoints with early/late dependence screened by conditioning on those endpoints and B). Both have same central exterior; variance as infimum over constants gives Var(f(X0)|B)<=exp(epsilon)Var(f(X0)|E). Integrate on B_good. On B_bad bound conditional variance by conditional second moment and use weighted mark bound. If J is isometric center embedding, Q_B actual orthogonal conditional projection onto B, for every invariant norm-one f,

    ||(1-Q_B)J f||² <= 2 exp(epsilon)/(1-xi) <f,(I-P^L)f>
                            +2 b_* +8 L E_1.              (CB26.5)

This is a simultaneous partial erasure of *every* selected block at once, no rank or all-volume energy price. It is not a slice-only projection or a global mixing theorem.

Fix 6<=n<=exp(C beta), any spacing hypothesis a<=exp(-d beta), d>0 fixed, m fixed. Choose theta<d, choose r,tau,M fixed as above. Select R even with R/2-1>= gamma^-1 max(log(8beta m k/eps0), log(1/xi0)), fixed eps0,xi0 in (0,1), e.g. 1/2; take least such positive even R. Then epsilon<=eps0, xi<=xi0, L=O_{m,theta,C}((1+beta)^(3m+1)exp(theta beta)). For sufficiently large beta, from p's explicit bound, log(2)+1/2 log(2M p)<=-beta tau/8, so b_* tends to zero faster than every exp(-c beta); k<=3n³ and R grows exponentially. On physical band [exp(-aH),1], fixed H, E_1<=aH and lag L energy<=LaH, hence CB26.5 tends to 0 uniformly in f over entire band. aL->0. No bounded physical heat assumption. For k=0 trivial. All quantifiers for arbitrary positive d hold only under the explicit upper spacing and volume hypotheses; no beta-to-a matching theorem enters.

## CB26.5. Genuine simultaneous cross-color examples and obstruction

Take the original conflict graph of spatial links (degree <=12). Its graph square has max degree <=12+12*11=144; use greedy coloring with <=145 colors. For any two distinct colors in this fixed coloring, the induced union has components of size at most 2: distinct vertices of one color cannot be distance 1 or 2, so a vertex of other color has at most one neighbor of that color. Adjacent distinct spatial links on n>=4 torus occur together in at most one spatial plaquette (check incidence; one perpendicular right-angle face or one opposite-edge face), hence in pair block b_e>=3. Erasing both colors **jointly** therefore satisfies CB26.1–5 on an arbitrary positive exponential spacing exponent. This does not infer commutation or stability of composing orthogonal projections. Other extensive examples include separated translated full plaquette boundaries with no shared faces between blocks (four-link blocks, b_e=3), or any fixed finite anchored blocks satisfying geometry.

Still cannot erase all spatial colors together: the full conflict graph is connected growing with n and most links then have no exterior one-link anchors; the proof cannot choose m growing with volume. Pairwise joint erasure by itself does not bound the angle of projections onto different complement records. Concrete positive finite countercontrol: pi of D odd bits is the mixture of iid error probability p flips of a common fair +/- label; full support for 0<p<1/2. Define f=majority sign of all D bits, unit centered. For any proper erased subset, pick any single retained bit. E_pi[(f-retained bit)^2]<=4(D+1)p (compare to common latent label, union bound), so conditional erasure error for *every* proper subset tends to zero as p->0; adding path data only improves it. With true reversible PSD transition P=(1-e)I+e Pi_pi, choose e=a². Kernel strictly positive, simple vacuum, centered eigenvalue 1-e but physical energy -log(1-e)/a->0. Intersection of all single-coordinate-complement sigma-fields is trivial because pi full support; pairwise or even every proper-set erasure does not imply stable intersection convergence. This is not Wilson dynamics. TL25's regulated massless Gaussian long-wave control also remains. Thus a fixed physical cutoff lower edge cannot yet be claimed.

Next obligation: remove the exterior-anchor/bounded-component obstruction, or derive quantitative angle/conditioning inequality **uniform on true stationary gauge-invariant slow states** that joins overlapping complement records. A condition on only pairwise erasable subsets is insufficient as shown. The proof's conditional product uses same actual exterior and true endpoints; no independent full-circle replication or hidden bridge sampling cost theorem. Normalized conditional probabilities and transfer trace roots are paid explicitly, and if using m independent full fields their normalizers and genuine sampling costs would each be paid. Numerical finite diagnostic color26.py checks graph-square two-color geometry, actual normalized block path energy/count estimate and common interior mixture transfer, algebra of marked products and bad-union probabilities; not a proof verification. Sources: same separate OpenAI Euclidean/arithmetic/adelic/simultaneous/Dedekind and Alpöge November/December paid common-period reading records as R25, TL25, TG25; no new primary retrieval by this worker, no imported arithmetic assertion. Same-lineage only. Matched nontrivial SU(2) continuum, unique vacuum, strictly positive physical lower edge and general compact simple groups remain unresolved.
