# Uniform two-component cap price and full-volume gauge-orbit heat cancellation

16 December 2026 UTC, R23 OpenAI Codex same-lineage worker. Inputs: actual isotropic finite Wilson transfer of CF22, VS22, not a matched continuum. Two finite-cutoff advances: (i) all stationary single-link conditionals admit a uniform variation comparison at activation cost at most 2 beta, including arbitrarily rare exterior staples and arbitrary L2 marks; (ii) exact independent-set gauge-orbit product comparison gives additive representation cost and a normalized heat ratio to the gauge-invariant sector at physical-sized periods. Neither controls the neutral invariant gap itself.

## BC23.1. Sharp worst-pair vMF overlap, avoiding rare-staple cost

Retain CF22/VS22 notation. Fix spatial side n>=4, beta>=1, link e and any exterior z=x_{-e}. Its actual stationary conditional is a mixture of vMF component densities
`d mu_R(u)/du = exp(beta R dot u)/Z(beta R)`, R=a(z)+b, |b|<=2; A=|a|<=4. This is VS22.1, with the actual mixture weights (proportional to the component normalizer), not two unconditionally independent fields. Each component has the Poincare constant pi^2 at most, by the radial unimodality/angular argument of VS22.2.

The prior shared cap gave d(A)=4-2A for A<=1, 2/A otherwise. Instead, choose a cap separately for **each pair** R,S of mixture parameters, |R-a|,|S-a|<=2. Put r=|R|, s=|S|, m_lambda=lambda R+(1-lambda) S. The smallest possible maximum component action deficit on a unit direction is

    d(R,S)=min_{|u|=1} max{r-R.dot(u), s-S.dot(u)}
           =max_{0<=lambda<=1} [lambda r+(1-lambda)s-|m_lambda|].

For the equality, the sphere can be replaced by the closed unit ball: project any minimizer onto span(R,S) and extend it perpendicularly to unit length in R^4 without changing the two dot products. The ball minimax identity follows from convex minimax of two affine functions over the ball (or by maximizing the right side: at a differentiable interior maximum the two deficits at u=m/|m| coincide; if m=0, opposite directions admit a balanced u; endpoints give zero maximum and codirected vectors). In particular the equality handles R=0 or S=0. Cauchy and the barycentric identity yield

    lambda r+(1-lambda)s <= sqrt(lambda r^2+(1-lambda)s^2)
      <= sqrt(|m|^2+4-|m-a|^2)
      <= sqrt(4-A^2+2 A |m|).

Maximizing the resulting sqrt(4-A^2+2At)-t over t>=0 with radicand nonnegative gives

    Delta(A) = sqrt(4-A^2)        for 0<=A<=sqrt(2),
               2/A              for sqrt(2)<=A<=4.      (BC23.1)

Indeed in the first range the derivative A/sqrt(...) - 1 is nonpositive at 0 and thereafter; at A=0 the maximum is 2. In the second range the maximum is at t=A-2/A, inside the domain. This bound is **sharp for the worst pair of resultant vectors in the stated Euclidean ball**: choose m=0 in the first range, m=(A-2/A)a/A in the second, and R=m+v,S=m-v with v perpendicular to a (and m), |v|^2=4-|m-a|^2. Their equal norms and the minimax lambda=1/2 give exactly Delta(A) (for A=0 choose any v, |v|=2). These pairs need not have positive mixture probability under the actual Wilson field; sharpness is geometry only.

Pick a unit center u_* for the pair as above and cap geodesic radius delta=(1+beta)^(-1). Since |R|,|S|<=6, displacing its center adds at most 6 delta to each deficit. Z(beta R)<=exp(beta |R|) and normalized Haar cap volume >=c delta^3 give common dominance

    mu_R >= epsilon_A kappa_{R,S}, mu_S >= epsilon_A kappa_{R,S},
    epsilon_A=c (1+beta)^(-3) exp(-beta Delta(A)),        (BC23.2)

where kappa_{R,S} is probability Haar restricted to that pair's cap. The uniform mass epsilon_A absorbs exp(-6). This is **not** one cap for every possible component. Pairwise variance decomposition avoids that stronger requirement. If m_R=E_mu_R f, m_S=E_mu_S f and m_* = E_kappa f,

    |m_R-m_S|^2 <= 2 epsilon_A^(-1)(Var_mu_R f+Var_mu_S f).

Use law of total variance with the true normalized mixing probability omega(dR), and Var_omega(m_R)=1/2 int omega(dR)omega(dS)|m_R-m_S|^2. For all smooth complex/real f,

    Var_{pi_z}(f) <= (1+2/epsilon_A) int omega(dR) Var_mu_R(f)
      <= C(1+beta)^3 exp(beta Delta(A)) E_pi_z |grad_e f|^2. (BC23.3)

No square of epsilon_A appears. The two omega integrations represent the exact conditional mixture variance, not independently sampled full Wilson fields.

VS22.3's accepted proposal of geodesic radius delta and smoothing proof use only the lower acceptance e^-6, the actual derivative price 6 beta, and the conditional Poincare constant. Repeating those two lines with BC23.3 proves for every f in L2(pi)

    E_pi[ exp(-beta Delta(|a|)) Var_pi(f|x_{-e}) ]
       <= C (1+beta)^5 <f,(I-P)f>_pi.
    E_pi Var_pi(f|x_{-e})
       <= C (1+beta)^5 exp(2 beta) <f,(I-P)f>_pi.          (BC23.4)

For clarity the bridge proposal compares to the same actual q by the min(q(x,y),q(Ax,y)) measure, its integrated Dirichlet <=4 E_P (CF22.6); smoothing f gives squared error <=2e^6 E_acc and gradient energy <=C delta^-2 E_acc, hence BC23.4. Constants are absolute, independent of n, e, z, beta. No boundedness, uniform integrability or small-probability truncation of f. In particular for **any** unit eigenfunction of eigenvalue lambda, each single-link conditional variance tends to zero if 1-lambda <= exp(-(2+eps)beta) for fixed eps>0. If a matching physical trajectory supplies a beta-to-length exponent strictly above 2, this can be applied there, but no trajectory is proved. This improves the worst VS22 activation from 4 to 2, and on A>=sqrt(2) leaves its good-staple price 2/A unchanged.

The unweighted sum of these bounds over all links still charges E=3 n^3; collective mixing is neither derived nor presumed.

## BC23.2. Pointwise gauge-orbit comparison with natural radius

Let the spatial link graph have no loops and degree <=d (d=6 on cubic torus). Transfer may have any smooth strictly positive **gauge-invariant** spatial multiplier M; temporal kernel is the actual Wilson product at beta, and T,phi,r,pi,q,P as in CF22.1. Gauge invariance of phi follows from the finite-cutoff simple top. For one vertex v, generator X of unit imaginary quaternion and g_t=exp(t X), change x to g_t x. For every fixed x, the conditional row density ratio is

    P_{g_t x}(dy)/P_x(dy)
       = exp(beta sum_{e incident v}(Re((g_t x)_e y_e^-1)-Re(x_e y_e^-1))).

All other terms cancel because M,phi gauge invariant. Normalization at **every** t makes the row expectation of the first derivative of the exponent zero at t=0, now pointwise in x, unlike the general CF22.7 average statement for non-gauge shifts. Each varying edge weight's second derivative has absolute bound beta, by unit quaternion multiplication on the left or right. Thus D(P_x||P_{g_t x})<=d beta t^2/2. If |t|<=1/sqrt(d beta), Pinsker gives overlap int min(P_x,P_{g_t x})>=1/2 pointwise x. Let nu be probability Haar on this gauge ball and E_v its Dirichlet. The common-intermediate argument with this overlapping row measure gives E_v<=8 E_P: integrate |f(x)-f(gx)|^2<=2(|f(x)-f(y)|^2+|f(gx)-f(y)|^2), and change x by g in the second term preserving pi. The ball Fourier estimate GO22.1 then yields ||(I-G_v)f||^2<=C d beta E_P(f), with G_v gauge Haar projection.

All G_v commute (independent vertex actions, including left/right multiplication on shared edge) and reduce P. Decompose into orthogonal sectors Q_J=prod_{v in J}(I-G_v) prod_{v notin J}G_v. Apply just one nontrivial v per nonempty J to Q_J f, then sum the actual Dirichlet contributions, not the full E_P(f) once per vertex. Thus

    ||(I-G_*)f||^2 <= C d beta E_P(f), G_* = prod_v G_v.     (BC23.5)

This is already one power of beta sharper than GO22 on full-link blocks, without spatial-volume loss and with no gauge-invariant curvature estimate. The next argument additionally controls gauge multiplicity in traces.

## BC23.3. Actual simultaneous product gauge contraction

Take any independent vertex set I (no connecting edges, each vertex has at least one incident edge). For fixed x,y, average P_x over transformations of y by g=(g_v)_{v in I}. The conditional density of g relative to probability Haar on SU(2)^I is

    k_{x,y}(g) = prod_{v in I} exp(beta B_v(x,y) dot g_v)/Z(beta B_v),

with |B_v|<=d. Reason: all spatial M(y),phi(y) invariant; each crossing edge touches at most one vertex of I, and its quaternion real trace is linear in that one gauge variable (including inverse orientation). This is a normalized conditional group law on a fixed pair of slices, not unconditional independence of the actual gauge fields. Write bar P_x for the orbit-averaged row. Exactly, for any h in SU(2)^I,

    (P f)(h x)=int bar P_x(dy) int k_{x,y}(g) f(hg y) dg.  (BC23.6)

This follows by simultaneous gauge covariance and averaging the normalized row: for a test F, change y->g y under invariant Haar in int barP_x(dy) k_{x,y}(g) F(g y) dg; denominator bar p_x(y) cancels its frequency. Orbit-averaging stationarity gives int pi(dx)barP_x(dy)=pi(dy).

For a translated central vMF probability with parameter length R<=d beta, its Fourier matrix at degree l is a translated scalar a_l(R) times a unitary matrix. The scalar is normalized character mean under density proportional exp[R cos theta] sin^2 theta on [0,pi]. It lies in [0,1] by PSD of exp[R Re(gh^-1)] (nonnegative quaternion tensor powers). Put delta=(1+R)^(-1/2). Both angle bands [delta/8,delta/4], [delta/2,delta] have probability bounded below absolutely: shifted denominator int exp[-R(1-cos theta)] sin^2 theta <= C delta^3 by 1-cos theta>=2 theta^2/pi^2, and each band has mass >=c delta^3 by the reverse upper quadratic bound. For R<=1 the same inequalities follow directly from compactness and delta>=1/sqrt(2). As in GO22, for 1<=l<=8/delta use the first band and the character mean cos((l-2j)theta), mean squared frequency l(l+2)/3. For l>8/delta, the second band has |chi_l|/(l+1)<=pi/8. Thus

    0 <= a_l(R) <= 1 - c min{ l(l+2)/(1+d beta), 1 }, l>=1.

Also E[1/sin theta]<=C/delta since the shifted numerator int exp[-R(1-cos theta)] sin theta <=C delta^2 and denominator >=c delta^3. Character absolute bound gives

    a_l(R) <= C sqrt(1+d beta)/(l+1).
    kappa_l=min{1-c min(l(l+2)/(1+d beta),1),
                 C sqrt(1+d beta)/(l+1)}; kappa_0=1.       (BC23.7)

For each fixed y, if f belongs to isotypic gauge degrees l=(l_v), the function h->f(h y) lies in exactly those left-regular isotypic spaces on I (apply the central character projection in h, equivalently apply it to f). Right-convolution by k_{x,y} contracts its L2(dh) norm by <=prod_{v in I} kappa_{l_v}, using Peter-Weyl and the product conditional law. Jensen in y in BC23.6, followed by the L2(h) convolution bound and stationarity in x, gives

    ||P f||_pi <= (prod_{v in I} kappa_{l_v}) ||f||_pi.

Color the graph with at most d+1 colors by the elementary greedy rule, and choose one color with sum of capped degrees at least a 1/(d+1) fraction of the total. Thus

    ||P on gauge isotypic l||
     <= exp[-c/(d+1) sum_v min(l_v(l_v+2)/(1+d beta),1)].  (BC23.8)

There is no independence of fields at different vertices assumed beyond the explicitly conditional product law on I. This charges additive nontrivial gauge degree with no V cost, and recovers BC23.5 by orthogonal sectors.

## BC23.4. True normalized heat comparison, including charge multiplicity

This section compares the full unprojected P (already normalized by its own r) to its actual all-vertex-gauge invariant restriction; both have the same vacuum and top 1. It handles the high-dimensional spectral multiplicity left open by a single sector norm estimate.

The action of SU(2)^I is free when I independent and each vertex has an edge: select one anchor edge incident to each v, all distinct because I independent, gauge-fix that link to 1 by the unique gauge at v. Coordinates x=(b,h) are the anchor gauge-fixed record b and an independent group coordinate h. Product link Haar is Haar on h times quotient link Haar on b (translations/inversions in nonanchor links conditional on anchors); gauge invariance of pi preserves this disintegration with true quotient stationary probability mu(db). The simultaneously invariant P kernel relative pi is of the form p((b,1),(b',h^-1 h')). Write p0(b,b')=int p((b,1),(b',g))dg, the true quotient Markov kernel, and k_bb'(g)=p/p0. These are everywhere positive; their kernels at fixed cutoff bounded. The I-isotypic l sector has matrix fiber dimension D_l^2, D_l=prod_{v in I}(l_v+1), by Peter-Weyl. Its matrix kernel is p0(b,b') times Fourier convolution of k_bb' (one index unchanged; other matrix norm <=prod kappa_l).

For integer u>=2, trace of the cycle of these kernels is the integral of the loop product in b against mu, with matrix trace in the fiber. Bound the absolute matrix trace by D_l^2 times the product of matrix operator norms. Since p0 positive and I invariant restriction PSD, this gives an upper estimate in terms of the true quotient heat:

    0 <= Tr(P_l^u) <= D_l^2 (prod_{v in I} kappa_{l_v})^u Tr(P_{I,0}^u).

The trace integrals follow from the usual Hilbert-Schmidt kernel composition (u>=2; smoothing and compactness here). No assumed product distribution of quotient loops, and no estimate of the quotient heat itself. Summing the nonnegative traces and taking u>=4 yields

    1 <= Tr P^u / Tr[(P G_I)^u] <= (1+S_beta(u))^{|I|},
    S_beta(u)=sum_{l>=1}(l+1)^2 kappa_l^u.                   (BC23.9)

Here P G_I acts on original Hilbert space (zero on its orthogonal complement), so the nonzero spectra are the quotient spectra. Using BC23.7 and splitting l+1<=L=ceil(2 C sqrt(1+d beta)) from the large-degree tail, the first sum is bounded by C'(1+d beta)^{3/2} exp[-c' u/(1+d beta)]; the second by C'(1+d beta)^{3/2} 2^{-u} for u>=4 via integral of s^{2-u} (enlarge constants for integer cutoff). Thus S_beta(u)<=C' (1+d beta)^{3/2} exp[-c' u/(1+d beta)].

To apply this consecutively to the graph color classes, for A a previously projected vertex set replace P by P G_A. This is still PSD selfadjoint and Markov, positive bounded kernel (gauge-averaged row). It commutes with I gauges for I disjoint A. In the I-orbit density the previous average over A produces a positive mixture of the same normalized products, because the actions commute. Its weights are the corresponding strictly positive orbit integrals divided by their average; convexity of matrix norm preserves the Fourier bound. Therefore BC23.9 applies on the **full original coordinate Hilbert space** with P G_A replacing P; no assertion that the I action remains free on an already quotient-configured space. Its traces are precisely those of the current projected restriction. Telescope through the color partition and use sum |I|=V to obtain

    0 <= log[ Tr P^u / Tr[(P G_*)^u] ]
       <= C V (1+d beta)^{3/2} exp[-c u/(1+d beta)], u>=4.  (BC23.10)

The constants are uniform in the volume and in the gauge-invariant spatial weights M, with d absolute for the cubic lattice. For beta=O(log n), u>=eta n (eta>0), V=n^3, the right side vanishes. This gives a genuine multiplicity/normalization comparison on the fully homogeneous actual Wilson transfer: the unprojected gauge-orbit heat tail and the projected one agree asymptotically at these periods; neutral flat-sign restriction is an additional separate step. The argument also handles inhomogeneous or larger interacting spatial-block reference transfers. It does not yield small projected heat, which is exactly the unknown curvature sector; it cannot be read as an isotropic mass-gap proof.

## Controls, provenance and next action

Pair price sharpness is tested on opposite vMF resultant vectors; arbitrary mixture hidden labels cannot be removed for free by independent sampling. Even a massless Gaussian coherent mode satisfies small single-site conditional variance: for regulated periodic scalar GFF precision Laplacian+m^2, normalized Fourier mode of momentum 2pi/n has conditional one-coordinate variance O(1/(V n^2)) as m<=1/n, while its physical energy tends to zero in expanding physical boxes. A product of a gauge-neutral massless oscillator and an orbit fiber with BC23.7 obeys the same gauge-sector trace comparison (the massless heat cancels exactly from the ratio). Thus BC23.4 and BC23.10 do not prove collective coercivity; the neutral fiber can stay gapless. The next step must use curvature-dependent **gauge-invariant** simultaneous update or a joint neutral variance inequality at true stiffness, not further gauge projection or bare missing-face likelihood multiplication. In particular GO22's four-link disjoint-block passing proof can reduce the gauge orbit mixing length using BC23.5, but omitted isotropic spatial faces remain unbounded.

Source scope: reused distinct saved OpenAI arithmetic/Euclidean/adelic/simultaneous/Dedekind records in reading-openai.md and R22 FN22 (pin d8a83e95f2784780115951f4e26343f0de305676), and Alpöge original November remark pp.1,3,4 versus December Alpöge–Anonymous–Claude source/project-zeros indices & unofficial mirror e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92 modules as in reading-alpoge.md and FN22. Not a fresh primary retrieval, archive byte-match, Lean replay or independent review. Concrete tensor adaptation: product group Fourier restriction on one common normalized quotient law; costs are the actual vMF Fourier attenuation per degree and per temporal transition, with all degree multiplicities explicitly summed. Common-period cyclic averaging is one actual transfer loop; taking k independent whole loops would multiply traces and add the bound k times in log, not supply free rank or independence across repeated cuts. No arithmetic height/divisibility theorem or theta-lift result imported. [Diagnostic](blocks23.py) tests exact pair geometry at thresholds and extremes, finite character contraction and high-degree tail samples, finite matrix-cycle orbit comparison (including previous-projection mixtures), and massless Gaussian controls. Same-lineage finite diagnostics, not formal or independent verification. Matched continuum SU(2), unique physical vacuum and positive physical spectral edge remain open; general compact simple gauge group claim separate.
