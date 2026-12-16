# Square-root physical transfer lifts: exact contraction and two exponential sampling costs

16 December 2026 UTC, OpenAI GPT-6.2 R23 Alpöge lane, same-lineage exploratory result. Adopt the owner's suggested transfer hypothesis provisionally: a square-root-depth stable filter of a true physical transfer should be cheaply realizable with common-period averaging. Work this out rather than taking an arithmetic theorem as a physics lemma. There is an exact deterministic Hilbert-space lift of the actual Wilson transfer with the desired square-root spectral resolution. But two precise sampled realizations fail: ordinary forward-lag polynomial readings, including all lags on the same actual complete period; and direct signed-history sampling of the conditional-reflection lift itself. The bounds quantify what extra cancellation a genuinely new lift needs. They do not obstruct arbitrary algorithms, deterministic integrations, or the actual mass gap.

## ALP23.1. A coefficient lower bound for stable square-root filters

For real m >= 2, 0 < delta <= 1, let p(x)=sum_{j=0}^D a_j x^j be a real polynomial of degree at most integer D >= 1 such that

    |p(x)| <= 1 on [0,1],  p(1)=1,  p(1-1/m) <=1-delta.

Write K=sum_{j=0}^D |a_j| and expand in the shifted Chebyshev basis

    p(x)=sum_{j=0}^D c_j T_j(2x-1),   L=floor(sqrt(delta*m/16)).

Then

    sum_{j>L}|c_j| > delta/8,                             (ALP23.1)
    K >= (delta/(16D)) exp(delta*m/(16D)).                 (ALP23.2)

Proof of the first claim: truncate the shifted Chebyshev expansion at L, with polynomial q and sup norm error <= the tail S=sum_{j>L}|c_j|. If S<=delta/8, q has sup norm <=1+delta/8 on [0,1], and its degree is <=L. For x in [1-1/m,1], the endpoint Markov bound on [0,x] gives |q'(x)|<=2L^2 (1+delta/8)/x <=4L^2(1+delta/8). The endpoint bound follows, e.g., by Lagrange interpolation at the Chebyshev extrema on [-1,1]: the endpoint cardinal derivative signs alternate and their absolute sum is T_L'(1)=L^2, then rescale to [0,x]. The constant case L=0 is immediate. The drop of p would be <= 2S+4L^2(1+delta/8)/m <= delta/4 + (delta/4)(1+delta/8) < delta. Contradiction. In particular D>L for every admissible filter.

For w=e^(t+i theta) and t>=0, substitute z=(2+w+w^(-1))/4. Then

    |z| <= (1+cosh(t))/2 = cosh(t/2)^2 <= exp(t^2/4).

The last inequality follows by integrating tanh(s)<=s for s>=0. On this circle |p(z)|<=K exp(Dt^2/4). The identity T_j((w+w^(-1))/2)=(w^j+w^(-j))/2 makes c_j/2, j>=1, the Laurent coefficient of w^j in p(z). Extract it by the circle integral:

    |c_j| <= 2K exp(Dt^2/4-jt).
    |c_j| <= 2K exp(-j^2/D) by t=2j/D.

Therefore S<=2KD exp(-(L+1)^2/D), and (ALP23.1) yields (ALP23.2). No positivity of coefficients is used. Uniform spectral stability on [0,1] is essential; a filter known only on some very special sparse spectrum is outside this statement.

For D<=A sqrt(m) with fixed A>0 and delta fixed, K is at least delta exp(delta sqrt(m)/(16A))/(16A sqrt(m)), eventually exponentially large in sqrt(m). This is consistent with existence of square-root Chebyshev filters themselves: T_D(2x-1) has first oscillation at 1-x of order D^(-2). It rules out the additional hypothesis that one can extract that resolution by a polynomial-sized absolutely weighted combination of forward powers. In particular an approximate calculation with independent bounded errors on the individual moments must budget the absolute coefficients, not just the Hilbert-space norm of the polynomial.

## ALP23.2. Actual normalized Wilson pair and exact deterministic square-root lift

At each finite positive beta and spatial torus n>=4 use the original isotropic full SU(2) transfer T with probability Haar, spatial half weights and gauge average, as in [heat19](heat19.md). On the full raw link space its kernel is continuous, strictly positive (Wilson integrand strictly positive before the gauge average), symmetric and PSD (central convolutions with positive character coefficients and commuting gauge projection). Thus T is compact Hilbert-Schmidt. Its unique normalized positive Perron eigenfunction psi satisfies T psi=r psi, r>0; positivity improving and simplicity and continuity follow from the kernel and the eigen-equation. On the compact slice psi has positive minimum. Define the actual normalized law

    pi(dx)=psi(x)^2 dx,
    P(x,dy)=T(x,y) psi(y) dy / (r psi(x)),
    J(dx,dy)=pi(dx) P(x,dy).

P is a stationary reversible Markov kernel. As an operator in L^2(pi), it is unitarily equivalent to R=T/r by multiplication by psi. Its spectrum lies in [0,1], and it preserves gauge and flat-sign neutral functions. Local elementary plaquette observables are gauge and neutral invariant; nothing here substitutes an independent-link measure or an unrelated resampling operator for the actual temporal dynamics.

In L^2(J), let A and B be conditional expectation projections given x and y, respectively. Identify L^2(pi) with the range of A. Then ABA on that range equals P^2 by reversibility, and U=(2A-I)(2B-I) is unitary. The average (U+U^*)/2 commutes with A and equals 2P^2-I on its range, by expansion. Because (2A-I) conjugates U to U^*, we have A U^j A = A (U^j+U^(-j))/2 A on range A. The cosine recurrence now gives the exact physical response

    <f,p(P^2) f>_pi = sum_{j=0}^D c_j <f,U^j f>_J       (ALP23.3)

for every f in L^2(pi), viewed as a function of x. The term j is real by compression. Each exact U^j has cost one in Hilbert norm, independent of j. For a true physical energy E at spacing a, x=e^(-2a E); at 1-x~1/m and m~1/a, a chain depth of order sqrt(m) is the desired spectral resolution. This says nothing about a gap by itself. The older [reading-alpoge](reading-alpoge.md) A1-A4 used a two-sided conditional slice-resampling K in a finite periodic law; (ALP23.3) is directly on the actual stationary temporal spectrum.

A separate, conditional destination can be stated precisely. Retain the December profile Phi from that reading, with 0<=1-Phi(y)<=3y/4. If for fixed c,alpha>0 (alpha<=1), *every* normalized vacuum-orthogonal f satisfies <f,Phi(c(1-P^2)/a) f> <=1-alpha at all cutoffs on a matched construction, then <f,(I-P^2)f> >=4alpha a/(3c). By spectral calculus the lower physical edge is at least 2alpha/(3c) for sufficiently small a; all centered spectral vectors are included by the universal quantifier. This identifies a concrete sufficient response estimate; neither the existence of U nor any arithmetic result proves the required drop. Construction and preservation of the vacuum/observable identifications remain separate.

## ALP23.3. Common-period forward powers: an actual local Wilson worst-case variance lower bound

Fix finite n,beta and D, and let M> D (or M>2D when reading P^(2j)), M integer >=4. Use one *actual* periodic law of M slices,

    Q_M(dx_0...dx_(M-1)) = (prod_i T(x_i,x_(i+1))) prod_i dx_i / Tr(T^M)

with cyclic indices. Its one-slice marginal pi_M has density T^M(x,x)/Tr(T^M), strictly positive and continuous on the compact slice. Each two-distinct-slice joint has density T^k(x,y)T^(M-k)(y,x)/Tr(T^M) at lag 1<=k<M, bounded continuous, hence bounded relative to pi_M tensor pi_M. The associated pair integral operator on L^2(pi_M) is Hilbert-Schmidt. All these measures retain the common true normalizer, even when multiple lags are read on one sample.

Let h(x)=Re U_f(x) at a fixed contractible elementary spatial face. This is a gauge and neutral invariant nonconstant local observable. Under probability Haar it is nonatomic (holonomy has Haar law by a single independent link), and therefore it is nonatomic under the positive bounded pi_M density. Its CDF g(h) pushes pi_M to the uniform law on [0,1]. For each integer b>=1 define the local sign f_b(x)=sign(sin(2 pi b g(h(x)))) (arbitrary +/-1 on the null exceptional set). These f_b have unit L^2 norm, zero pi_M mean and converge weakly to zero in L^2(pi_M). Indeed condition a test function on g(h), then approximate the resulting L^2([0,1]) function by step functions; the signed oscillatory integral of each interval is O(1/b). The compact pair operators consequently give

    C_b(k)=E_QM[f_b(X_0) f_b(X_k)] -> 0 for every k=1,...,M-1.

Choose b large enough that |C_b(k)|<=1/(4D) at all k=1,...,D (or all k=2,4,...,2D for the squared operator). This is a legitimate *worst-case* local probe at each cutoff, not a low-energy witness, a uniform continuum observable or a claim about variance for each particular smooth test. The choice of b may depend on all cutoff parameters.

Read Y_j=f_b(X_0) f_b(X_j) simultaneously on one actual period, j=1,...,D. Its expectation is C_b(j) and Y_j^2=1. For j!=k the shared factor squares to one, so

    Cov(Y_j,Y_k)=C_b(|j-k|)-C_b(j)C_b(k).

The whole covariance matrix differs from I_D by a diagonal-plus-off-diagonal matrix of maximum absolute row sum <=D(epsilon+epsilon^2)<=5/16<1/2, epsilon=1/(4D). Hence every weighted reading has variance at least (1/2)sum_{j>=1}a_j^2. The estimate for even lags is word-for-word the same using their even differences. The a_0 term is exactly known, since f_b^2=1. From p(1)=1 one has |a_0|<=1+sum_{j>=1}|a_j|, and Cauchy-Schwarz in D coefficients gives sum_{j>=1}a_j^2 >= (K-1)^2/(4D).

For the estimator averaging this weighted reading over k independent complete periods from Q_M,

    Var >= (K-1)^2/(8 D k).                              (ALP23.4)

Independence of lag readings *within* each period was never asserted. If instead estimating each lag with N_j independently drawn complete periods (total k=sum N_j) then the exact variance formula and Cauchy-Schwarz give the stronger (3/4)(K-1)^2/(4 k) lower bound for these high-frequency probes. Zero coefficient terms can be omitted. These are lower bounds for the specified empirical linear estimators, no assertion about every estimator, correlated sampling across separate periods, or deterministic integration.

There is an entirely stationary version: work with the actual stationary chain with P and pi, build the oscillatory signs from the nonatomic pi plaquette CDF. For every fixed finite set of lags the operator P^j is compact, so C_b(j)->0 just as above and the same covariance proof holds. This is an exact estimator of <f_b,p(P) f_b> (even lags for p(P^2)). At fixed finite cutoff stationary correlations are also the M->infinity limit of the cyclic correlations, by compact spectral expansion and simple top. No uniform convergence in M at diverging n,beta is required. The cyclic proof above was directly for its own finite-M moments without calling them stationary correlations.

For fixed delta,A>0, D<=A sqrt(m), (ALP23.2-4) show that the worst-case number of independent complete periods for root-mean-square sampling error <=tau is exponentially large in sqrt(m) (with polynomial prefactors) even though one can reuse every lag on each period. With m exponentially large in beta at the suggested physical lattice spacing this cost is super-exponential in beta. This addresses the proposed ordinary forward-lag transfer mechanism at the level of the *actual* Wilson probability normalization.

## ALP23.4. Exact reflection-history cost (even with tagged Fourier averaging)

Could one avoid the monomial cost by sampling (ALP23.3) directly in the lifted space? The conditional projections have Markov transition kernels K_A and K_B on the pair space at fixed cutoff. K_A keeps x and resamples y from J(dy|x), and K_B keeps y and resamples x. The signed kernels implementing the reflections are 2K_A-I and 2K_B-I. The conditional laws are nonatomic because the true J has bounded continuous density with respect to the product Haar law and strictly positive conditional densities. Therefore under either K the probability of resampling to the unchanged pair is zero. The signed kernel has mutually singular positive part of mass 2 and negative (identity) part of mass 1 at every pair, total variation 3.

For j>=1, form the *full signed history measure* starting with normalized J and following the 2j reflections in U^j order, retaining the intermediate pair at every step. Its total variation is exactly 3^(2j)=9^j. Proof: split into the 2^(2j) deterministic resample/retain words, each supported on its distinct changed/unchanged history pattern almost surely. The positive probability simplex of each word has mass one, its signed scalar has absolute weight 2^(number of resamples), and summing these weights gives (2+1)^(2j). This proof concerns full signed histories, not their endpoint marginal; cancellation can occur after forgetting histories. There is no independence assumption about the actual conditional samples across steps.

Use any +/-1 gauge-neutral f of unit L^2 norm (for instance the sign constructed in ALP23.3 from pi). Both endpoint f factors have absolute value one. Multiplying the full history measure by them leaves the total variation unchanged. To estimate the full response (ALP23.3), keep a tag j=0,...,D indicating which term is sampled. The tagged signed integrand has total variation exactly

    Z = sum_{j=0}^D |c_j| 9^j
      >= (delta/8) 9^(L+1).                              (ALP23.5)

The j=0 history is the law of the initial pair alone, with both endpoint f factors equal. Tags are disjoint, so no inter-tag signed cancellation was charged for free. For any probability proposal on the tagged marked histories dominating their variation measure, the standard single-history Radon-Nikodym importance weight has second moment >=Z^2 by Cauchy-Schwarz (and equality by sampling normalized variation). The exact expectation has absolute value <=1 by spectral stability and (ALP23.3). Thus averaging k independent such whole histories has variance >=(Z^2-1)/k. This is a second exponential obstruction for **uncompressed signed-history importance sampling** of a stable square-root filter, even though the underlying conditional reflections are exact unitaries and the Chebyshev coefficients themselves can have small absolute sum. It is not a lower bound for endpoint-summed kernels, deterministic signed conditional integrals, operator-level cancellations, control variates, known j=0 terms (which could simply be computed; omitting them retains the displayed lower tail with negligible adjustment to the known constant), or non-polynomial arithmetic constructions. The independent histories here are entire algorithmic experiments on the actual pair law; they are not independent slices or physical samples generated by re-reading one period.

## ALP23.5. A precise endpoint-summed escape, with its remaining cost

The two lower bounds above do not apply once histories are integrated deterministically. In fact there is an exact coefficient-free square-root cost in a *different* norm on the actual operator. In L^2(pi) let Pi project onto flat-neutral gauge-invariant states (commuting with P and fixing the constant), and V be the constant-vacuum projection. Define

    D_p=Pi (p(P^2)-p(0)I) (I-V).

For x<=1/2 apply the endpoint interpolation bound to p on [x,1] at its left endpoint, and for x>=1/2 apply on [0,x] at its right endpoint. This gives |p'(x)|<=4D^2 on the entire interval and |p(x)-p(0)|<=4D^2 x. By the actual spectrum,

    ||D_p||_HS^2 <= 16 D^4 (Tr(Pi P^4)-1).                 (ALP23.6)

In particular this operator has an L^2(pi tensor pi) signed kernel d_p(x,y). For any centered neutral |f|<=1, if this *already summed* kernel were available exactly, then f(X) d_p(X,Y) f(Y) with two independently sampled true stationary slices X,Y would have expectation <f,(p(P^2)-p(0))f> and second moment at most the RHS of (ALP23.6). A known diagonal term p(0)||f||^2 is added without sampling. No exponent in sqrt(m) solely from the filter remains in this bound; the actual four-step heat cost can of course be enormous.

Better, if a long common time cut is permitted, for any integer s>=1 the already summed operator E_{p,s}=Pi P^s p(P^2) P^s (I-V) satisfies

    ||E_{p,s}||_HS^2 <= Tr(Pi P^(4s))-1.                   (ALP23.7)

The identical independent-endpoint estimator for its kernel has this second moment bound. Its spectral multiplier on a mode with x=P^2 eigenvalue is x^s p(x), with x^s>=e^(-2b) whenever x>=1-1/m, s<=b*m, m>=2; this follows from log(1-1/m)>=-2/m. Thus a long cut of length s proportional to the physical time scale does not inevitably attenuate a near-edge signal. This is a mathematical escape from the two estimator-family obstructions, not a constructive method to compute that endpoint kernel, sample pi efficiently, bound the unknown heat at physical scales, or infer the physical edge. The H19 finite-cutoff arc-norm comparison is complementary; an upper bound at short physical aspect on the actual heat remains necessary. An arithmetic lift analogous to extra averaging would need to supply cancelled endpoint matrix entries or equivalent connected comparisons, not the unsummed histories from ALP23.4.

## Massless test, route choice, source locations and verification

For a Gaussian spatial mode at frequency omega=2 pi/L_box, the ground-state-normalized oscillator transfer at spacing a has eigenvalues exp(-a omega k), k>=0. On even observables k=2 gives eigenvalue exp(-2a omega) in P and exp(-4a omega) in P^2. The corresponding gap vanishes as L_box->infinity. Yet the exact pair conditional reflections, the polynomial coefficient proof, and the signed-history variation proof all apply (non-atomic conditional Gaussian law). The stationary version of the common-lag variance control also holds for an oscillatory sign of the Gaussian coordinate since the fixed-cutoff Mehler operator is compact; alternatively, compute the finite oscillator lag matrix from its spectral expansion. The mere existence of a square-root lift cannot imply a positive physical edge. The conjectural universal response drop at fixed m a would fail on the even low oscillator mode in the infinite-box limit. A Wilson-specific cancellation or coercivity estimate must remain in the transfer hypothesis.

Separate primary reading this run: [Alpöge's November outline](https://alpo.ge/remark.pdf), p.1 (web lines 22-31), p.3 (101-109, 138-151), p.4 (171-190): the multiplicity of theta chains, arithmetic divisibility versus norm cost, common Bessel period via seesaw and the additional character averaging are distinct ingredients. The outline is not an explicit lift of a Wilson transfer. The calculation above has *exact* physical projective lift and common normalization, but no automorphic integral structure that cancels the signed history cost.

For the separate December Alpöge-Anonymous-Claude arithmetic proof, reread [MIT source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) lines 0-18 and [verification index](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) lines 0-23, 85-108, including the published ERH statement. At the unofficial mirror Deicyde/alpoge-dec14 pin e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92 (links in reading-alpoge), directly inspected M40988:12-28 (profile), M29208:12-71 (nonnegative shares and finite weighted bound), M71675:12-75 (approximation/norm/ideal constraints, not automatic), M56340:12-75 (square-scale weighted bound and its hypotheses), M62381:12-75 (ceil sqrt x and logarithmic error absorption with delta<1/2), M98999:12-75 (cutoff/displacement split), M13249:12-37 and M58923:12-20 (conditional assembly), M87040:12-17 (nonvanishing assertion), M80051:12-22 (downstream results). Additionally read M08527:12-110 including w036682 and hS0,hS1, and M19006:12-75 for the explicit truncation penalty. The original official tarballs were not independently extracted/replayed or byte matched to the mirror, and the arithmetic hypotheses were not verified here. No zeta theorem or norm/divisibility claim was used to derive ALP23. Reused [reading-openai](reading-openai.md) and FN22's simultaneous comparison/degree accounting: the two exact costs above are on one actual common support, not inferred from adelic height or arithmetic integrality.

Repo search main "square root Chebyshev signed reflection" and open PR search "Chebyshev signed reflection" returned no hits; local prior reading-alpoge A2 derives bounded cosine coefficients and depth lower bound for the auxiliary slice-resampling operator, not either actual normalized sampling cost above. Literature search "Chebyshev polynomial monomial coefficient exponential lower bound Markov chain signed sampling spectral filtering square root" located Chebyshev coefficient *upper* bounds and spectral filtering approximations [ECCC 2025/176 revision 1 p.64](https://eccc.weizmann.ac.il/report/2025/176/revision/1/download/#page=64); no result from it invoked and no priority claimed. The arithmetic comparison suggests accounting for *each* lift rather than assuming amplification free.

Next concrete obligation: seek an actual deterministic conditional/sector representation of U^j or the physical filter whose weighted connected return compares across a common period while avoiding both exact sampled cost mechanisms; the discarded signed history and monomial coefficient costs must actually cancel in the representation, not be suppressed by nominal multiplicity. Alternatively attack the actual uniform physical spectral-response drop using non-Abelian interactions, distinguishing it from the massless control and not assuming the desired edge. The weaker reference label Fourier averaging of MG21/FN22 does not supply a bound on the continuous sector. No new continuum matching, uniqueness, lower edge, or general-group claim. [Finite diagnostics](alpoge23.py) check Laurent/Chebyshev bounds, correlation covariance, and tagged history costs in finite models; calculations are not independent proof certification.
