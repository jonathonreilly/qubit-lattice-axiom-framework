# Reverse endpoint information as a weaker target under bounded heat

R25 same-lineage companion to [L25](lift25.md) and [TP25](tensor25.md), 16 December 2026 UTC. It isolates a one-sided normalized comparison whose mere boundedness (not smallness) at ONE fixed physical period forces a strictly positive cutoff physical edge under actual heat control. The direct Cheeger argument below does not need the TP25 isolated-band hypothesis; the longer-aspect TP25 result is a separate control. The forward information is already controlled by the earlier same-period heat. The reverse bound is unproved; ordinary finite-dimensional channels show that heat and forward information do not supply it.

## LP25.1. Exact forward--reverse separation and a heat estimate

For actual Wilson T (ordinary gauge-averaged, or flat-neutral projected throughout) as in L25, let A=T^s, M=Tr A^2, J(dx dy)=A(x,y)^2 dx dy/M and mu(dx)=A^2(x,x) dx/M. Write U=mu tensor mu, C=A^2/M, B_s=Tr(T/||T||)^(2s). All these are the original isotropic finite-volume laws. Kernel A is strictly positive and continuous on the compact raw spatial-link product and PSD. Define I_plus=D(J||U) and I_minus=D(U||J). They are finite at each cutoff. Here D denotes relative entropy using natural logs. At m>=2 the L25 swap ratio satisfies

    - E_0 log W = (m/2)(I_plus + I_minus).                  (LP25.1)

Indeed on each crossed pair (X_i,Y_(i+epsilon)) under the product of independent circles the joint law is U; on each native pair it is J. Log A(x,y)=(log j(x,y)+log M)/2, where j is J's Haar density. Differences of log mu(x) and log mu(y) cancel in expectation because J,U have the same one-slice marginals. This uses independence across replica circles, not within them.

The forward information has an exact elementary bound. Put S=Tr C^(1/2)=(Tr A)/sqrt(M) and probability nu(dx)=A(x,x) dx/Tr A. Cauchy--Schwarz for the PSD kernel A gives j(x,y)<=S^2 nu_density(x) nu_density(y) pointwise. Therefore

    D(J||nu tensor nu) <= 2 log S,
    I_plus = D(J||nu tensor nu) - 2 D(mu||nu)
           <= 2 log S <= 2 log B_(s/2),                     (LP25.2)

where B_(s/2)=Tr(T/||T||)^s is the actual heat of the earlier period s (s>=2), and B_s>=1. The identity is just the integral of log density ratios using J marginals. No eigenfunction bounds, dimension, gauge fixing, arithmetic hypothesis or quantum entropy theorem are required. Consequently bounded half-period heat supplies the forward information uniformly. It supplies neither I_minus nor the total expectation of log W.

For an actual fixed-cutoff end-to-end oracle reading, LP25.1 can be estimated directly by the unbiased conditional log read of L25.3, without numerically tiny partition normalization. With m fixed, one independent group containing m independent complete circles, plus one independently queried normalized hidden bridge with uniform arc and interpolation parameter conditional on that group, yields -2Y/m, E[-2Y/m]=I_plus+I_minus, |2Y/m|<=6 pi beta N. K independent groups/readings give absolute RMS error <=6 pi beta N/sqrt(K), although one cannot separate I_minus from I_plus with that reading alone. If the total is bounded the reverse is bounded. Per-group generation of actual complete circles and true normalized hidden bridges is still an unproved expensive oracle; this is not an implementable sampler claim. The direct deterministic upper bound I_plus+I_minus<=6 pi beta N does not give a uniform physical estimate.

## LP25.2. One-period quantitative reverse-information obstruction, without isolated slow band

Use the actual Perron-normalized transfer R on L2(pi), pi=psi^2 dx, where psi is the unit positive top vector of T. The positive density kernel R(x,y) is with respect to pi and is unitarily equivalent to T/||T||. It is a reversible PSD Markov operator. Let u=2s>=4, B=B_s=Tr R^u, and delta=1-lambda_1(R)^u>0 for the first nonvacuum mode (the zero eigenvalue case is harmless). For positive epsilon=2 sqrt(2 delta) with epsilon small, we show

    I_minus >= [(1-8 epsilon-sqrt(epsilon))_+/(16 B^2)]
                         log(1/epsilon) - log 2             (LP25.3)

for epsilon<1 (a vacuous right side is allowed when the positive part vanishes). This is quantitative, independent of volume/beta/rank, and **does not** assume finitely many isolated near-vacuum states or use TP25's partition lemma.

Here are the exact reversible Cheeger sweep steps, given to avoid invoking any unproved Wilson mixing premise. Take a real normalized mean-zero first excited eigenfunction f of R^u, so its lag-u energy E_u(f)=delta, where E_v(g)=<g,(I-R^v)g>=(1/2) E[(g(X)-g(Y))^2] for the stationary pi-pair of lag v. Subtract a median m and set h=(f-m)_+, h'=(m-f)_+. Both supports have pi mass <=1/2; the pointwise sum of their squared differences is <=(f(x)-f(y))^2, while their squared norms sum to ||f-m||^2>=1. Hence at least one nonzero h (relabeling) satisfies E_u(h)<=delta ||h||^2. For level sets C_t={h^2>t}, the layer-cake identity gives int_0^infty pi(C_t)dt=||h||^2 and, by reversibility,

    int_0^infty Q_u(C_t,C_t^c)dt
       = (1/2) E_{Q_u}|h(X)^2-h(Y)^2|
       <= sqrt(2 delta) ||h||^2,

where Q_u is the stationary normalized lag-u pair law. The last bound is Cauchy--Schwarz on (h(X)-h(Y))(h(X)+h(Y)), using E(h(X)+h(Y))^2<=4||h||^2. Consequently some level of positive pi mass <=1/2 has Q_u(C,C^c)/pi(C)<=epsilon; the factor two in epsilon allows an infimum not attained. Let C_1=C,C_2=C^c, p_j=pi(C_j)>0, e_j=1_(C_j)/sqrt(p_j). Both normalized indicators have E_u(e_j)<=epsilon because p_2>=p_1 and the cross flow is symmetric. All sets are invariant if working in the projected sector.

PSD and s<=u imply E_s(e_j)<=E_u(e_j)<=epsilon and ||R^s e_j-e_j||^2<=epsilon by (1-lambda^s)^2<=1-lambda^s on [0,1]. Within each cell let G_j={x in C_j: R^s e_j(x)>=1/(2 sqrt(p_j))}; then

    pi(G_j | C_j)>=1-4 epsilon.

This is Markov on the squared error, with threshold 1/(4p_j), retaining the actual relative bound even for tiny p_j. The true thermal opposite-pair and marginal have densities relative to pi and pi tensor pi

    J(x,y)=R^s(x,y)^2/B,   mu(x)=R^u(x,x)/B.

By Cauchy--Schwarz in the normalized half-arc row, R^u(x,x)=int R^s(x,z)^2 dpi(z)>=|R^s e_j(x)|^2. Thus on G_j the actual thermal density is >=1/(4Bp_j). Let P12=(pi|C_1) tensor (pi|C_2), the independent stationary-cell product (not the actual thermal J). The positive kernel K(x,y)=sqrt(p_1 p_2) R^s(x,y) has mean under P12 exactly <e_1,R^s e_2>. Orthogonality and the positive form I-R^s give by Cauchy--Schwarz

    0<= E_P12 K = -<e_1,(I-R^s)e_2>
                <= sqrt(E_s(e_1) E_s(e_2)) <=epsilon.

Therefore on the event E={x in G_1,y in G_2,K<=sqrt(epsilon)}, P12(E)>=1-8epsilon-sqrt(epsilon). On that same event the density of U=mu tensor mu relative to P12 is >=1/(16B^2), and the density of J relative to P12 is K^2/B<=epsilon/B. (There is no assertion of independence between G_j and the K event; just a union bound.) Hence

    U(E)>=(1-8epsilon-sqrt(epsilon))_+/(16B^2),
    J(E)<=epsilon/B<=epsilon.

Relative entropy data processing for the binary event gives I_minus>=U(E) log(1/J(E))-log 2, proving LP25.3. In particular the probability under U cannot disappear merely because one stationary cell is extremely rare; the thermal square-root arc normalization is essential for this.

An explicit corollary: if at a sequence of matched cutoffs u=2s with ua bounded above by t_max>0 one has B_s<=B_star<infinity and I_minus<=H<infinity, then for epsilon<=1/64 the positive coefficient in LP25.3 is >=1/(32 B_star^2). Thus epsilon>=exp[-32 B_star^2 (H+log 2)] there; if epsilon>1/64 it already exceeds 1/64. Since delta=epsilon^2/8,

    delta >= delta_*=(1/8) min{(1/64)^2,
                          exp[-64 B_star^2 (H+log 2)]} >0,
    physical cutoff edge >= -log(1-delta_*)/t_max.           (LP25.4)

No sign of small entropy is necessary. This is stronger than the long-aspect TP25 consequence below, and avoids any circular uniform gap input to its proof. The missing actual estimate is a *uniform bound* on D(mu tensor mu||J) at ONE common physical period under actual bounded heat. LT24's crude O(beta N) log bound is insufficient. The result is abstract conditional on the true transfer, not a proof that the hypotheses hold for Wilson. It requires a physical time bounded above and corresponding heat at that time; growing physical box/time controls do not automatically meet these premises.

## LP25.3. Separate TP25 long-aspect obstruction


Assume the precise TP25.4 regime: a family of matched fixed physical box Wilson cutoffs, a->0, integer u=ceil(t/a) for fixed t>0, actual Tr R^u<=B uniformly, R=Perron-normalized true transfer in the relevant invariant sector (ordinary or neutral, consistently). Suppose a nonvacuum physical energy tends to zero. Use TP25's subsequence with r>=2 near-vacuum modes, gap of R^u after them bounded above by gamma<1, and TP25's common invariant partition into r cells with survival error eta->0. This uses TP25's same-lineage conditional argument, not its independent verification.

Choose any integer ell>=1 with ell*u even and >=4 (restrict ell to even integers if necessary). At actual complete temporal period 2s=ell*u, TP25.7 gives the probability that every slice lies in cell C_j at least

    d=(1-eta)^ell/[r+B gamma^(ell-1)]>0.

Let J,mu,U be the actual opposite-pair/marginal/product laws at that same period. In particular J(C_j x C_j)>=d, hence mu(C_j)>=d. The event E in the two-endpoint space that their labels are different has

    U(E)=sum_(j!=k)mu(C_j)mu(C_k)>= h=r(r-1)d^2,
    J(E)<= e=1-rd.

For finite cutoff E and its complement have positive measure, so 0<J(E)<1. Data processing for the binary event (alternatively Jensen on each of E,E^c) gives

    I_minus = D(U||J)
        >= U(E) log[1/J(E)] - log 2
        >= h log(1/e) - log 2.                              (LP25.5)

The first inequality drops the nonnegative second cross-entropy term and uses maximum binary entropy log 2. Since the numerator event bounds depend on the true Gibbs trace rather than stationary pi(C_j), the estimate survives cells whose stationary Perron weight tends to zero exponentially or faster. For each fixed ell and then eta->0, h approaches r(r-1)/(r+B gamma^(ell-1))^2 and e approaches B gamma^(ell-1)/(r+B gamma^(ell-1)). Sending ell through even integers to infinity makes the lower bound diverge linearly in ell, because r>=2 and gamma<1. More explicitly,

    lim_(ell->infty even) liminf_(a->0 along the subsequence)
               D(mu_ell^2 || J_ell)=+infinity.               (LP25.6)

It is **therefore sufficient** under the actual bounded-heat hypothesis to prove a bound independent of the long physical aspect,

    sup_(ell>=2 even) limsup_(matched cutoffs a->0)
            D(mu_ell^2 || J_ell) < infinity,                (LP25.7)

or the weaker sublinear growth o(ell) in these limiting reverse entropies, measured at period ell*u. This excludes fixed-physical-box vanishing edge by contradiction. The quantifier in ell matters: finiteness at each fixed ell with constants growing linearly does not suffice. This does not address gaps closing only as physical spatial boxes expand without further uniformity, and does not prove the heat premise. It is a sufficient route weaker than proving a prescribed small p2 deficit or small connected covariance at a fixed aspect; it requires only qualitative long-aspect control, uniformly along microscopic cutoff limits. No assertion that it follows from Wilson reflection positivity or that it is necessary for massive Yang--Mills.

LP25.5 also falsifies the hypothesis that the equal-arc twist ratio can be evaluated with uniformly bounded mean absolute log at all aspects merely because the marginalized forward D_2 in L25.1 is bounded. Both forward and reverse normalized comparisons matter. For m=2, L25.5 identifies the missing mean log as a signed integrated connected boundary covariance in the same true bridge, averaged over independent native endpoint pairs. Neither pointwise derivative nor vMF conditional moment bounds presently control that sum at the long-period physical scales.

## LP25.4. Concrete rare-state and massless controls

Take the true normalized, strictly positive, reversible PSD two-state transfer R=lambda I+(1-lambda)Pi with stationary weights pi=(rho,1-rho), 0<rho<1, lambda=exp(-a^2), u=ceil(t/a). Then Tr R^u<=2 and lambda^u->1. At period 2s=ell*u with fixed ell>0, J density relative pi tensor pi is R^s(x,y)^2/B_s (R^s denotes the density kernel), giving

    J(0,1)=J(1,0)=rho(1-rho)(1-lambda^s)^2/(1+lambda^(2s)),
    J(0,0)=[rho+(1-rho)lambda^s]^2/(1+lambda^(2s)),
    J(1,1)=[(1-rho)+rho lambda^s]^2/(1+lambda^(2s)).

As a->0, J converges to the equal two-phase mixture on its diagonal (even for rho=exp(-1/a^2)); mu tends to (1/2,1/2). Thus I_minus diverges already at fixed ell, by the binary offdiagonal event, while I_plus approaches log 2 and B_s approaches 2. D_2(P_1||P_0)=-2log p_2 approaches 2log 2; bounded forward cost does not control the reverse side. This exactly displays the rare-phase failure in a transfer model outside local Wilson dynamics. At fixed cutoff, taking ell->infinity first instead yields J=pi tensor pi and reverse entropy->0: orders cannot be exchanged.

Correction (16 December, [L29 §§1–3](lift29.md)). For the gapless oscillator of L25, B_s diverges at fixed physical time as the box expands. Reverse information then necessarily diverges since I_minus ≥ log B_s. The separate bounded-heat hypothesis suggested here is redundant for bounded reverse information at one fixed physical period. If the physical time grows proportionally with box side, both information directions may stay bounded while the physical gap tends to zero. Keep the period and box quantifiers distinct.

The exact source record is [L25](lift25.md) and [TP25](tensor25.md), including distinct arithmetic readings, which do not supply these dynamics. [Diagnostic](lift25-phase.py) checks finite transfer entropy identities, the heat bound and rare-label blowup. Same-lineage checks only. Missing: actual coarse or connected Wilson estimate for LP25.3/4 (uniform reverse endpoint information at one matched period), physical-box uniformity, nontrivial matched existence, unique continuum vacuum and positive lower edge. General groups separate.
