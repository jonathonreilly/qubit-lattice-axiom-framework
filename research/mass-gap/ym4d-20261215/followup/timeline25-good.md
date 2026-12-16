# Good-staple entire-color short-window erasure at activation arbitrarily above beta/2 (TG25)

R25, 16 Dec 2026, OpenAI GPT-6.2 same-lineage follow-up to TL25. Improves TL25's exp(2 beta) horizon to polynomial times exp((1/2+epsilon) beta). Conditional on prior ordinary Wilson AB24.1/S19.3/H17.1 and BC23.1–2, not independent verification. Charges bad-line union just once in the true slow-state law. Still exterior path projection, not joint multi-color control.

## TG25.1. Normalized conditional line mixture

Use TL25's actual isotropic stationary path and conditional independent temporal lines for any deterministic k shared-plaquette-free spatial links I, n>=4 beta>=2. Given complement and endpoints, a line has unary field A_t, |A_t|<=4, and exp(beta v_t dot v_{t+1}) temporal weights. Actual forward probability row at target site t has density proportional to

    exp(beta v dot w) exp(beta A_t dot w) m(w),
    m(w)=int exp(beta w dot q) nu(dq).

The future message has exactly this form by integrating next variable q and absorbing its field, all farther integrations and endpoint weights in a finite positive measure nu; if q is a fixed endpoint use an atom. No presumed independent unconditional fields. Thus normalized row is mixture of vMF laws with resultant R=A_t+v+q (distance <=2 from A_t), weights proportional to nu(dq) Z(beta R), divided by their integral. Reverse row has same structure using past message. BC23.1–2 guarantees common overlap of each pair of component probabilities >=c(1+beta)^(-3) exp[-beta Delta(|A_t|)], where Delta(A)=sqrt(4-A²) for A<=sqrt(2), 2/A otherwise. This extends to arbitrary pairs of mixtures even with different weights: min of two mixtures dominates averaged pairwise min over product of their normalized mixing measures. Hence TV coefficient at integration site t

    delta_t <= 1-c(1+beta)^(-3) exp[-beta Delta(|A_t|)].   (TG25.1)

Fix 0<s<4-sqrt(2), good if |A_t|>=4-s, Delta_s=2/(4-s), gamma=c(1+beta)^(-3)exp(-beta Delta_s) (decrease c if needed). Good rows have delta_t<=1-gamma, bad use 1. TL25.2's compact K*K oscillation argument with forward and reverse TV bounds gives adjacent centered L² norm <=sqrt(delta_t delta_{t+1}); line pair 0,L has norm <=(1-gamma)^g where g counts good strict interior sites 1,...,L-1, each counted twice with exponent 1/2. Conditional product of lines takes maximum of centered norm, not sum.

## TG25.2. Message comparison preserving mixture class

For boundary change the initial log message ratio oscillation is <=4 beta. At each integration site t use F_t[m](v)=int exp(beta v dot w) exp(beta A_t dot w) m(w) dw. Do NOT use TL25 geometric interpolation for this improved TV bound: it need not preserve exponential mixture structure. Instead m_theta=(1-theta)m_0+theta m_1, still positive mixture. Write r=m_1/m_0, h_theta=(r-1)/(1+theta(r-1)). Derivative of log F_t[m_theta](v) is expectation of h_theta under the normalized mixture row. Its oscillation <=delta_t osc(h_theta). Since h_theta increases in r, max/min are attained at same extrema of r for all theta, and int_0^1 osc(h_theta)dtheta=osc(log r). Thus osc log[F_t[m_1]/F_t[m_0]]<=delta_t osc log r. Iterate on each side (all messages positive mixtures; finite compact integrations). If every line has >=(L-1)/2 good sites in both strict interior half-windows {-L+1,...,-1} and {1,...,L-1}, then central conditional density ratios for any two endpoint choices on [-L,L] lie between exp(+-epsilon), with

    xi=(1-gamma)^((L-1)/2), epsilon=8 beta k xi.            (TG25.2)

Both messages contribute 4 beta times contraction; normalizing central densities converts oscillation into pointwise ratio. Product over conditionally independent lines. All mixtures over endpoints preserve the bounds, even correlated ones.

## TG25.3. Bad-line union in actual state-weighted trajectory

Bad B_e={|A_e|<4-s} on one spatial slice depends on complement (color has no shared spatial plaquette) and implies sum of four incident spatial face actions>s. AB24.4 fractional repeated-face trace roots give ||P^(1/2)1_Be P^(1/2)||<=p=min(1,K^4 exp(-beta s/2)), K absolute, on actual invariant space. For distinct times a<t1<...<tj<b the actual marked path kernel P^(t1-a)1_Be P^(t2-t1)...1_Be P^(b-tj) has norm <=p^j by taking P^(1/2) each side of each mark, remaining powers contractions (including identity). No time independence; trace roots at fixed cutoff first.

Let L>=3, m=L-1. B_good is exterior record event requiring each line >=m/2 good in each strict interior half-window. Failure union over 2k line/half-window choices and subsets of ceil(m/2) distinct bad times. Actual marked kernel W_bad on [-L,L] has norm

    ||W_bad||<=b_*=min(1,2 k 2^m p^(m/2)).                 (TG25.3)

Each subset has preceding norm bound; positive domination of kernels allows bound using |f|,|g| in invariant space. No exponential volume multiplicity except k; trivial 1 by dominance by P^(2L). The failure event invariant under time reversal (the two half-windows interchange). W_bad self-adjoint, not necessarily PSD. For any invariant norm-one f, E_1=<f,(I-P)f>, actual symmetric marked endpoint identity:

    E[|f(X_-L)|² 1_bad]
      =Re <f,W_bad f> + (1/2) E[1_bad |f(X_-L)-f(X_L)|²]
      <= b_*+2L E_1.

Move weight to center by triangle in L² of same path; ||f(X_0)-f(X_-L)||²<=2LE_1. Hence

    E[|f(X_0)|² 1_bad] <= (sqrt(b_*+2LE_1)+sqrt(2LE_1))²
                      <=2 b_*+8LE_1.                      (TG25.4)

Crucial: the single energy error comes AFTER the whole union, not per line/time. No boundedness or fourth moment of f.

## TG25.4. Actual physical-band projection with improved exponent

Take stationary segment [-L,2L]. E record is all non-I links and selected endpoints, B record is non-I links in [-L,L], exactly TL25 with u=L. On B_good (B-measurable), conditional independent line pair 0,L has centered norm <=xi by TG25.1 (uses same positive half-window). Then conditional covariance yields (1-xi)Var(f(X0)|E)<=E[|f(X0)-f(X_L)|²|E]. Good B also implies every two mixtures over short-window endpoints have pointwise central density comparison exp(+-epsilon) by TG25.2; as in TL25.4, conditioning short-window endpoints screens all farther paths. Both central laws have same fixed central non-I coordinates. Comparing variance via infimum over constants gives Var(f(X0)|B)<=exp(epsilon)Var(f(X0)|E). Integrate just good B. On bad B use Var(f(X0)|B)<=E(|f(X0)|²|B), then TG25.4. For J isometric central embedding and Q orthogonal conditional expectation on B,

    ||(1-Q) J f||² <= [2 exp(epsilon)/(1-xi)] <f,(I-P^L)f>
                      +2 b_*+8 L E_1.                      (TG25.5)

Every invariant unit f, complex allowed. General norm multiply b_* by ||f||². No rank, heat or sampling assumptions. Not a slice projection.

Choose fixed eps0,xi0 in (0,1), L=1+max(2,ceil(2 gamma^-1 max(log(8 beta k/eps0),log(1/xi0)))). Then xi<=xi0 and epsilon<=eps0. On n<=exp(C beta), k<=3n³, L=O((1+beta)^4 exp(Delta_s beta)). At large beta p<=K^4e^(-beta s/2), so m log2+(m/2)log p <= -s beta m/8 and b_* tends to zero faster than every exp(-c beta). If lattice spacing a<=exp(-(1/2+d)beta) for ANY fixed d>0, choose s small so Delta_s<1/2+d, giving aL->0. On unit neutral band [exp(-aH),1] at fixed H, E_1<=aH and lag-L energy<=LaH; thus ||(1-Q)J Pi_band||²->0 uniformly across whole band. Improves TL25 threshold strictly above 2 to ANY strictly above 1/2. Spacing matching is unproved.

The arithmetic message interpolation, distinct strict interior marks and invariant reverse-symmetric union are indispensable. Independent full Wilson periods would pay their own normalized costs separately; conditional product and marked-operator sum on this one actual path do not imply independent field sampling. TL25's two-bit correlated-label countercontrol still defeats composing color projections, and regulated massless Gaussian long-wave exhibits stronger erasure without gap. Next attack actual angle between intersecting color exterior records (perhaps good-staple plus a single bad-region price), not assume they commute. No matched nontrivial continuum, unique vacuum or physical spectral edge established; general compact simple groups separately. Source motif as TL25 and saved distinct OpenAI Euclidean/arithmetic/adelic/Dedekind and Alpöge original/December reading records, no imported number theory assertion, no new primary retrieval by this worker. Same-lineage working derivation and finite checks.
