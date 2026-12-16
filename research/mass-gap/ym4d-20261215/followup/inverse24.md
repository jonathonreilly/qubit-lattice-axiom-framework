# Inverse heat control of arbitrary real slow vectors by signed amplitude shells (IH24)

R24 tensor-lane second attack on the zero-momentum caveat in [TP24](tensor24.md), 16 December 2026 UTC, OpenAI GPT-6.2, same-lineage working argument. It removes a uniform-integrability restriction from a **finite-level localization consequence** of a bounded fixed-box heat budget; it does not remove the budget requirement or prove those finite-level slow sectors impossible. In contrast to direct translation phase powers, it uses rank restrictions on the true transfer to show what a slow real state would have to look like in the actual Wilson stationary L2 norm.

## IH24.1. A quantitative inverse heat estimate without nonzero momentum

Use precisely TP24.1's true stationary probability pi, actual Perron-normalized Markov transfer R and neutral gauge-invariant Hilbert space H. Fix integer u>=2, finite n,beta, and any real f in H with pi norm one (not necessarily eigenvector or centered). Set

    d = 1-<f,R^u f> = E_u(f),   M(u)=Tr_H R^u,
    E_u(h)= (1/2) E_(J_u) |h(X)-h(Y)|^2.

For every 0<gamma<1, let r be rank of Pi_gamma=1_[gamma,1](R^u), finite and <=floor(M(u)/gamma), counting the vacuum. For every s>0 and 0<epsilon<1/2, there exist at most r disjoint signed multiplicative intervals I_i in R\{0}, each of the form [e^b,e^(b+s)] or [-e^(b+s),-e^b] (shared boundary points assigned to just one adjacent interval), with

    E_pi[ |f|^2 1_(f not in union I_i)]
       <= 2 epsilon +(1+(epsilon s)^(-1))^2 d/(1-gamma).  (IH24.1)

There is a real neutral gauge-invariant step function F of f, taking at most r nonzero values and zero, satisfying

    ||F-f||_2^2 <= 2 epsilon +(1+(epsilon s)^(-1))^2 d/(1-gamma)
                   +(1-e^(-s))^2.                       (IH24.2)

There is no assumption on the fourth moment, a density of f, or its character. If f was translation-trivial, all the functions in the proof remain translation-trivial.

**Construction and energy.** Choose offset omega uniform in [0,s). On the log modulus axis partition into intervals [omega+is,omega+(i+1)s), i in Z. For each interval take the nonnegative hat a_i with value one at distance >=epsilon s from the endpoints, zero outside that interval, linear in the two remaining strips. Distinguish the two signs and define a countable array of real functions on the original real axis:

    H_(±,i)(v) = v a_i(log|v|) 1_(sgn v=±),   H_(±,i)(0)=0.

At any real v at most one function is nonzero. The array has ell² norm <=|v|. On each smooth interior interval its ell² derivative is a single coordinate of magnitude <=1+(epsilon s)^(-1): derivative of v a_i(log|v|) is a_i+a_i'. Integrating the derivative along any real segment not meeting zero uses only a finite number of interval boundaries (their accumulation is only at zero). Across zero use the norm bound <=|v| and triangle. Hence the array is globally Lipschitz as a map into ell² with constant at most L=1+(epsilon s)^(-1). For fixed nonzero v, average omega leaves its log modulus uniformly positioned in an interval; the two boundary strips occupy fraction 2 epsilon. Averaging the actual stationary integral (nonnegative terms) thus gives an offset with

    sum_j ||H_j(f)||_2^2 >= 1-2 epsilon.

Here and below j ranges over the two signs and the integer grid. This is weighted by |f|², not just the probability of a typical f. The uniform-offset average is a deterministic existence argument, not independent sampling of the Wilson state.

On that same offset, the exact actual pair Dirichlet identity and array Lipschitz bound give

    sum_j E_u(H_j(f)) <= L^2 E_u(f) = L^2 d.             (IH24.3)

Sums over countably many hats are legitimate by nonnegativity; there is no inference from independence of exponent bins.

**Spectral budget and localization.** Write m_j=||H_j(f)||², sum m_j<=1. Positive spectral calculus on the complement of Pi_gamma gives

    sum_j ||(1-Pi_gamma)H_j(f)||² <= L² d/(1-gamma).

Disjoint supports give the nonzero normalized hats e_j=H_j(f)/sqrt(m_j) an orthonormal family. Therefore 0<=||Pi_gamma e_j||²<=1 and sum_j ||Pi_gamma e_j||²<=r. Sorting the summable nonnegative masses m_j then gives

    sum_(r largest m_j) m_j
       >= sum_j m_j ||Pi_gamma e_j||²
       = sum_j ||Pi_gamma H_j(f)||²
       >= 1-2 epsilon - L² d/(1-gamma).

This is just the finite-rank Bessel budget (if fewer than r masses are positive, take all of them). Each selected hat is bounded pointwise in absolute value by |f| times its support indicator. This proves IH24.1 on the actual stationary probability with the actual trace budget. Assign the signed lower-modulus endpoint of each retained interval as F's value, zero on the rest. Inside a retained interval the relative error <=1-e^(-s); elsewhere the entire L2 squared error is precisely the discarded squared amplitude. This proves IH24.2.

## IH24.2. Consequence at a hypothesized bounded fixed-box heat

Suppose along a family of matched fixed-box scales a->0, n diverging and u=ceil(t/a), t>0 fixed, the true M(u)<=B0<infty and a sequence of real mean-zero unit slow vectors has d->0. No such bounded M is known here. Choose fixed gamma<1 close enough to one that floor(B0/gamma)=floor(B0); this is possible for every finite B0>=1, including integer B0. Choose for instance s=epsilon=d^(1/8) when d>0 is small (an actual finite-cutoff zero d centered unit f cannot occur by simple top). Then L² d=O(d^(1/2)), so IH24.2 gives squared L2 error O(d^(1/8)) plus the gamma-dependent term. Thus the slow vector sequence is asymptotically approximable in the true L2 norm by at most floor(B0) nonzero amplitude levels plus zero, uniformly in all moments of f. The corresponding approximate step functions are themselves slow: sqrt(E_u(F))<=sqrt(d)+||F-f|| since 0<=I-R^u<=I. Their centers/normalizations can be adjusted, since the norm error vanishes.

This says more than tightness of the one-point distribution, which could converge to a constant even while variance stays one from rare states. At least one retained signed shell carries squared amplitude bounded below along a subsequence. For each such shell with m_j bounded below, its normalized indicator is itself asymptotically slow at lag u: let v_j be the signed lower-modulus endpoint. The total squared error from replacing H_j(f) by f 1_(f in I_j) over all grid intervals is <=2 epsilon (use (1-a_i)^2<=1-a_i² and sum m_j>=1-2 epsilon). Replacing that by v_j 1_Ij costs squared at most (1-e^(-s))² E|f|². Thus ||v_j 1_Ij - H_j(f)||_2->0, while ||H_j(f)||≥sqrt(m_j) and E_u(H_j(f))<=L²d->0. After normalization and ignoring the sign, this yields

    Pr_(J_u)(X in A_j, Y not in A_j)/pi(A_j)
       = E_u(1_Aj)/pi(A_j) ->0,     A_j={f in I_j}.

The equality is reversibility; this escape probability does not require pi(A_j) bounded below. A rare almost-invariant state is allowed, and if pi(A_j)->1 the indicator may not be centered/nontrivial. This is a concrete collective finite-level localization diagnostic, not a proof that all such sets are disallowed under Wilson dynamics. No independent factor or higher moments needed.

## IH24.3. Controls, and next duty

The zero-momentum two-state positive chain of TP24.4 passes exactly with two amplitude levels for every cutoff. The rare-amplitude control there can be made real and translation-invariant by taking f constant (large) on a rare sector and constant (small of opposite sign) on its complement, centered and normalized. For a two-sector slow Markov transfer the actual heat budget is at most two and both shells are slow. The rare sector can carry asymptotically all squared amplitude while its probability goes to zero. No conclusion from continuity of the microscopic measure or from discarding rare *unweighted* events may rule this out. These are abstract control chains, not actual Wilson counterexamples. A massless scalar mode on a fixed physical box has a continuous Gaussian amplitude, but if its regulator frequency tends to zero (e.g. regulated zero momentum), its true normalized heat diverges from the oscillator occupations. Thus no conflict with IH24.2. The ordinary nonzero-momentum massless fixed-box and expanding-box controls in TP24.4 remain.

Next hard step under this restricted transfer strategy: use actual Wilson gauge-invariant continuous-sector geometry to exclude normalized slow, finite-level collective phase/rare-shell bottlenecks including zero momentum, or show any such slow cluster predicts nontrivial massless matched OS spectrum contradicting a separate established heat/uniqueness mechanism. Demonstrate a uniform true heat budget first or attack it in parallel. Merely having absolutely continuous finite-cutoff Wilson measures does not preclude almost step-function eigenstates with rapidly narrowing transition bands; neither does small per-link variance from BC23. No nontrivial matched SU(2) continuum construction, unique physical vacuum, positive physical edge, or general compact simple group mass-gap proof.

The source analogy remains the exact common normalized transfer and simultaneous surviving rank in the OpenAI texts revisited in [TP24](tensor24.md), and common-period multiplicity design in the distinct Alpöge references in [reading-alpoge](reading-alpoge.md). No arithmetic premise enters. Prior alternative8 used limiting thermal signatures and exceptional level counts; IH24 is a quantitative finite-cutoff inverse bound for *any* actual stationary L2 slow state rather than a train-signature limit. Source pins and mirror limits as TP24. The [finite diagnostic](inverse24.py) checks weighted logarithmic hats, actual normalized lag energy sum and retained rank, rare-amplitude and zero-momentum controls. Same-lineage, no independent/formal verification.
