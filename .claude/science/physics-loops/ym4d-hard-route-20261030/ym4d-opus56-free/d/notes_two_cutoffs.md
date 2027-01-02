# Notes: two cutoffs with a rate ("Theorem 12" candidate). Started after round 24.

GOAL. Replace the hypothesis of the crux (Phi <= threshold at one fixed physical size for ALL large
cutoffs of a sequence) by: Phi <= threshold for ONE large N and one k with C N <= k <= c d_N^{kappa}.
This is Theorem T of the record with its premise (A1) proved from the release.

Needed:
 (a) rate in N for the data (rows, regular terms, activities) at level 0 (or level m << N):
     distance <= C theta^{N-m}. Release: siege, arrest, accord, culprit, guild, tickets (contraction
     factor 8*glint per level); rows: kin.path N m, kin.alpha N m depend on N (Artes/*).
     Lagoon.lean `affinity`: factor 1/4 per level for differences of limits of the Gaussian data!
 (b) same bare coupling for the periods p and 2p (finite-size dependence of the trajectories),
     or: one history (period s) and boxes ks with the same local functions (as in Theorem 9).
 (c) from local data with error delta to log Z with error C(B) k^4 delta^{kappa'}.

Fallbacks: tolerance k_N ~ (log d_N)^{1/3} (Lemma B.10 with a rate); exp((log d_N)^{1/5}) (resampling).

## Main idea found on 23 Dec, evening (after referee X): WORK AT AN INTERMEDIATE LEVEL M = eta N
At level M flags have probability <= exp(-H_M^{1/6}) per site and H_M = exp((loglog b_M)^2) beats every
power of b_M ~ N. So with k <= d_N^{kappa} there is NO flag at level M on the whole box, up to
probability exp(-N^10). Hence g_M = 1 on typical fields, and on them
   D_M = exp(v_M |T_M| - F_M),  F_M a sum of local terms.
So log Z_{N'} - log Z_N = (v_M' - v_M)|T_M| + O(|T_M| b_M^C delta_M) + O(e^{-N^10}),
with delta_M = distance of the data of N and N' at level M ( <= C theta^{N-M}, from the contraction).
|T_M| = (k s d_M)^4, so M = eta N and k <= d_N^{kappa} work. No cluster expansion of log g needed.
STEPS:
 1. rate for the data at level M (READ OFF; check rows alpha paths: Artes; activities: Coincide).
 2. D_M on the box Lam = (ks)^4 is given by the same local functions as on X (period s), up to
    exp(-N^9), on fields without flags. Needs own proof (decoupling at the levels m >= M).
 3. no flags on Lam at levels >= M: chessboard from X (as (5.2), (B.21)).
Conclusion: Theorem 12: |Phi_{N'}(k) - Phi_N(k)| <= C k^4 d_N^{-kappa} for all N' >= N >= N_0, k <= d_N^{kappa/8}.
Then the crux needs only ONE N and one k <= d_N^{kappa'}: a crude bound xi <= exp((1+kappa') c beta).

## CORRECTION (same evening)
H_M = exp((loglog b_M)^2) is SMALLER than every power of b_M (log H = (loglog b)^2 << log b). So flags do occur
at level M: density exp(-H^{1/6}) >> d_M^{-4}. "No flags on the whole box" is FALSE. What is true: all clusters
of bad points are small (<= K_1 points) up to probability |T_M| e^{-K_1} (Lemma B.6 at late levels), and
D_M = e^{-F'} prod_C a_C (1 + tiny) pointwise on that event.
With M = N^{sigma}, K_1 = N^{1-eps'}: |log a_C - log a_C'| <= delta_M / a_C <= e^{-cN/2}. Tolerance would be
k <= exp((log d_N)^{1-eps}), for every eps > 0 (not a power of d_N; a power needs multi-scale clusters at a fixed level).

TRANSFER X -> Lam (giant box): 
 - (V,zeta) representation with base level M: S = G - Psi(V) = sum of local terms on all boxes; S ~ 0 on X.
 - zeta is i.i.d., so S^Lam(V,zeta) ~ Sbar^Lam(V) by resampling cell by cell + chessboard for local events. OK.
 - V-dependence: reflection trick (deterministic): for halves p,q leaving the same slice x, the loops
   (q,q^r,p,p^r), (q,q^r,q,q^r), (p,p^r,p,p^r) give 2J(p,q) = J(p,p)+J(q,q). Needs the identity POINTWISE on a class
   of V closed under reflection gluing, hence a one-step decoupling that is pointwise in V (Peierls given V).
 - Fallback with losses: Lemma B.10 with a rate: k <= c (log d_N)^{1/3}.
RATE: siege etc. compare two histories with the SAME one-step maps. The maps depend on N through the kinetic data.
 Is that dependence quantified? (landhold, Pith.shall, Amplify: Tendsto only?)  <-- CHECK FIRST.
