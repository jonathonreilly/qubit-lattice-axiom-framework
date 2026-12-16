# Signed-mask comparison via actual two-link conditional blocks (TM23)

R23, 16 December 2026 UTC, OpenAI GPT-6.2, same-lineage working argument. This materially extends [TC23](tensor23.md), whose first theorem required common signs. Here arbitrary signed inhomogeneous masks of small fixed relative amplitude have the same unavoidable full normalized likelihood cost, even when all one-link mask resultants cancel at a flat field. The new mechanism isolates a *mixed* two-link fluctuation of the masked action. The only inherited probabilistic input is the ordinary Wilson case of D19.1. The overlap is not a physical gap estimate.

## TM23.1. Arbitrary signed small masks

Use the same four-torus, probability Haar, \(h_f\), homogeneous \(P_0\) and actual inhomogeneous \(P_1\) definitions as TC23.1, all periods at least four. For every deterministic real array \(|\alpha_f|\le 1/10\), including unrelated signs, and \(\beta\ge\beta_0\) absolute sufficiently large, there is an absolute \(c>0\) such that
\[
 -2\log A(P_0,P_1)\ge c\sum_f\alpha_f^2,\qquad
 \min_{i=0,1}D_2(P_i\Vert P_{1-i})\ge c\sum_f\alpha_f^2.      \tag{TM23.1}
\]
No relative coupling mask can cancel this full-field cost merely by assigning positive and negative values to neighboring plaquettes. The restriction to the small relative-amplitude cube is part of the claim; TC23.1 applies to larger common-sign masks, including deletions.

### 1. Deterministic disjoint two-link blocks

For each face f select its two opposite parallel links in the smaller of its two coordinate directions. They share exactly that face on periods at least four, and neither appears twice in any plaquette. Declare two faces incompatible if their selected links overlap or if a plaquette meets selected links of both faces. Each selected link meets at most 18 other links in a plaquette, and each link occurs in at most six candidate faces. Thus a candidate face has incompatible degree at most \(2\cdot19\cdot6=228\). A greedy 229-coloring yields one compatible family \(E\) with
\[
                     \sum_{f\in E}\alpha_f^2\ge
                          \frac1{229}\sum_f\alpha_f^2.      \tag{TM23.2}
\]
Fix its complement \(z\), meaning every link except the selected pairs. Conditional under each actual law, and at every intermediate mask \(t\alpha\), \(0\le t\le1\), the two-link blocks are independent (but their complements and unconditional block laws need not be). In raw four-vector coordinates \(u,v\in S^3\) for a single pair, the conditional density is the exponential of \(\beta\) times
\[
 Q_t(u,v)= A_t(z)\cdot u+B_t(z)\cdot v+c_t u\cdot M(z)v,
 \quad c_t=1+t\alpha_f.                                     \tag{TM23.3}
\]
Here \(M\) is orthogonal: the shared face trace \(\operatorname{Re}(u W v^{-1}Z)\) is a bilinear scalar product with a fixed orthogonal map; the inverse orientation is real conjugation, also orthogonal. Each unary vector is a sum of the other five incident unit staple vectors weighted by \(1+t\alpha_p\). Hence \(|A_t-A_0|,|B_t-B_0|\le1/2\), \(|A_t|,|B_t|\le 11/2\), and \(9/10\le c_t\le11/10\). All discarded conditional action constants are independent of \(u,v\) and linear in t, so cancel in the local midpoint affinity.

### 2. Good complement, uniform local conditional ball

Call the complement good for this pair if \(|A_0|,|B_0|\ge4\). On a good complement fix *any* maximizer \((u_*,v_*)\) of \(Q_t\), which exists by compactness. Each one-variable conditional maximizer is unique because its resultant cannot vanish:
\[
 |A_t+c_t Mv_*|=:R_u\ge 7/2-11/10=12/5,\qquad
 |B_t+c_t M^Tu_*|=:R_v\ge12/5.
\]
Consequently \(A_t+c_t Mv_*=R_u u_*\), \(B_t+c_t M^Tu_*=R_v v_*\). With \(d_u=u-u_*,d_v=v-v_*\) the exact quadratic identity is
\[
 Q_t(u_*,v_*)-Q_t(u,v)=
 \tfrac12 R_u|d_u|^2+\tfrac12 R_v|d_v|^2-c_t d_u\cdot M d_v.
\]
Since \(R_u,R_v\le33/5\) and \(c_t\le11/10\), this gap is at least \((13/20)(|d_u|^2+|d_v|^2)\) and at most \(4(|d_u|^2+|d_v|^2)\). We used \(2|d_u\cdot M d_v|\le |d_u|^2+|d_v|^2\). This holds globally on the two spheres, not only inside a chart and not only for ferromagnetic masks.

With probability Haar the integral \(\int_{S^3}e^{-\kappa|u-u_*|^2}\,du\le C(1+\kappa)^{-3/2}\) follows from the radial \(\sin^2\theta\) density and the chord bound \(2\sin(\theta/2)\ge2\theta/\pi\). Thus \(\int e^{\beta Q_t}\le C\beta^{-3} e^{\beta Q_t(u_*,v_*)}\) for \(\beta\ge1\). Let \(\nu=\nu_u\otimes\nu_v\) be probability Haar on the two geodesic balls of radius \(r=\beta^{-1/2}\) centered at the maximizer, independently drawn. On this product the exponent gap is at most \(8\), while each ball has Haar mass at least \(c r^3\). Therefore the actual conditional probability law \(\mu_{t,z}\) dominates \(c_b\nu\), where \(c_b>0\) is absolute, independent of t, z, mask, sizes and β. This comparison uses the conditional normalizer; it is not a replacement of the actual complement distribution by an independent reference.

### 3. Mixed conditional variation ignores arbitrary unary cancellations

Let \(O=\sum_{p:\,p\text{ touches this pair}}\alpha_p h_p\); on the pair, \(O\) is a constant plus two unary linear functions minus \(\alpha_f u\cdot M v\). Writing \(\bar u=\mathbb E_{\nu_u}u\), \(\bar v=\mathbb E_{\nu_v}v\), its double-centered component in \(L^2(\nu)\), the projection \((I-\mathbb E_{\nu_u})(I-\mathbb E_{\nu_v})\), is exactly
\[
              -\alpha_f (u-\bar u)\cdot M(v-\bar v).
\]
Projection kills both unary terms irrespective of their sizes and signs. Its squared norm equals
\[
 \alpha_f^2\operatorname{Tr}(\Sigma_u M\Sigma_v M^T),
\]
where \(\Sigma_u,\Sigma_v\) are the covariance matrices of the two uniform balls. Each dominates \(cr^2\) times the tangent-hyperplane orthogonal projection at its center. Indeed radial \(\sin^2\theta\) puts an absolute fraction of mass in \(r/2\le\theta\le r\) for \(0<r\le1\), the angular distribution given θ is uniform in the two-sphere perpendicular to the center, and each transverse variance is \(\mathbb E\sin^2\theta/3\ge cr^2\), with transverse cross terms and radial-transverse covariance zero. Two rank-three orthogonal projections on \(\mathbb R^4\) have trace of their product at least two, since their ranges intersect in dimension at least two. Orthogonal conjugation by M preserves this property. Trace monotonicity for positive matrices (apply cyclicity to a positive square root) gives
\[
 \operatorname{Var}_{\nu}(O)\ge c\, \alpha_f^2 r^4 .
\]
Domination of \(\nu\) by the actual conditional density and the infimum-over-constants formula for variance now give
\[
 \beta^2\operatorname{Var}_{\mu_{t,z}}(O)
                        \ge c'\alpha_f^2.                  \tag{TM23.3a}
\]
Every transfer of the weighted array was within this single actual conditional law. The lower bound is valid even for a mask whose sum at every one-link star vanishes; the transverse mixed block contribution cannot be canceled by unary adjustments. There is no extrapolation of a projected Gaussian covariance to interacting long-wave fields.

The second derivative in t of the local log normalization \(G_z(t)\), including conditional constants if desired, is precisely \(\beta^2\operatorname{Var}_{\mu_{t,z}}(O)\) by direct differentiation of the finite compact integral. Thus
\[
 \log a_f(z)=G_z(1/2)-\tfrac12 G_z(0)-\tfrac12G_z(1)
                                      \le -c_1\alpha_f^2
\]
on good complement, uniformly, by the midpoint strong convexity inequality. This is the true conditional Hellinger affinity of the two endpoint laws. Set \(s_f=c_1\alpha_f^2\le1\) by decreasing \(c_1\); on bad complement use \(a_f(z)\le1\).

### 4. Simultaneous bad complement event: actual normalization

If \(|A_0|<4\), for every completed \(u\) the sum of the five nonshared face defects touching this link is \(5-A_0\cdot u>1\), so one has \(h_p>1/5\). Similarly for \(|B_0|<4\). A bad complement for any pair forces at least one of its ten *nonshared* plaquettes to have \(h_p>1/5\), regardless of the completion, including the other selected blocks. All these face sets for distinct blocks are disjoint by the family compatibility. Therefore for all deterministic \(J\subset E\),
\[
 P_{0,z}(f\text{ bad for all }f\in J)
 \le\bigl[10C\beta^{15/8} e^{-\beta/5}\bigr]^{|J|}=:p_\beta^{|J|},
\]
using ordinary D19.1 with each chosen marked face deleted after retaining the known cost. This is the same actual simultaneous mark mechanism as TC23.5 but for two-link blocks and the \(1/5\) threshold. No independence of bad complements is assumed.

Cauchy--Schwarz on the two *different* complement laws and conditional block-product formula give \(A(P_0,P_1)^2\le\mathbb E_{P_{0,z}}\prod_{f\in E}a_f(z)^2\). Expand the nonnegative product as in TC23.1:
\[
 \mathbb E_{P_{0,z}}\prod_f a_f^2
 \le e^{-2\sum_f s_f}\prod_f[1+p_\beta(e^{2s_f}-1)]
 \le \exp\{[-2+(e^2-1)p_\beta]\sum_f s_f\}.
\]
For absolute sufficiently large β the coefficient is at most −1. TM23.2 and the elementary D2-affinity comparison of TC23 then prove TM23.1 including both orientations of the likelihood. All masks, periods, and good-complement relative bounds are common to the entire comparison; the two laws need not have identical external marginals.

## Consequence for the actual Wilson face-action covariance

In particular, for every real deterministic face array \(b=(b_p)\) of unrestricted amplitudes and the isotropic normalized Wilson law on the same rectangles,
\[
          \beta^2\operatorname{Var}_{P_0}\left(\sum_p b_p h_p\right)
                              \ge c\,\sum_p b_p^2 .          \tag{TM23.4}
\]
This follows by applying the directional TC23/TM23 affinity bound to \(\alpha=\delta b\) for each finite array and sufficiently small \(\delta>0\). If \(g(\delta)=\log Z(\beta(1+\delta b))\), then
\(-2\log A(P_0,P_{\delta b})=g(\delta)+g(0)-2g(\delta/2)=\delta^2 g''(0)/4+o(\delta^2)\), by ordinary finite-volume smoothness. Divide by \(\delta^2\) before taking any size/cutoff limit. Equivalently, pack directly at t=0 and use law of total variance and the good complement probability; no uniform third derivative is needed. This is a uniform lower covariance edge in the full scalar plaquette-action array, unlike homogeneous susceptibility lower bounds which only test the zero mode. It does not supply a long-distance covariance lower bound (a pure Gaussian white-noise contact field would pass the same inequality) or actual physical curvature state. It provides the precise finite cost that a hypothetical arithmetic-mask transfer must subtract.

## Replication and controls

As in TC23, independent full-period copies have multiplicative affinities and additive logarithmic D2. The ordinary unbiased whole-law importance ratio estimate must pay exponential sample variance at any nonnegligible density of absolute mask values, even if the total signed sum vanishes. The sufficient statistic \(S_\alpha=\sum\alpha_f h_f\), including signed cancellations, retains all costs. This cannot bound a genuine coarse map that discards that statistic, an exact transport, or a connected insertion whose vacuum and thermal pieces cancel before norms are taken. One explicit alternating mask is \(\alpha_f=(-1)^{x_1+x_2}\epsilon\) on the oriented \(1,2\) faces based at x of the even torus, zero on the others, \(0<\epsilon\le1/10\). The two incident \(1,2\) faces cancel at each link in these directions and all other links see zero total; at a flat trivial Wilson configuration the one-link net mask resultant is zero at every star. TM23.1 nevertheless gives a lower bound \(c \epsilon^2 V\) on actual log D2. The two-link interaction and transverse ball variance are the new ingredient. A model with a pure contact action covariance (independent scalar Gaussian squared fields) also has a volume-order signed-mask coupling variance by the sum of squares, irrespective of a physically independent massless tensor factor. Thus TM23.4 alone cannot prove a gap.

The precise provisional fixed-box multiplicity transfer hypothesis and its missing uniform upper heat comparison were recorded in TC23. The present lower bound rules out repairing the whole-field overlap premise just by allowing cancellation of opposite-sign masks; it leaves open a genuinely projected infrared transfer suppressing all local action likelihood. Continue the nonlinear physical OS-overlap and connected thermal comparison rather than another full-field importance comparison. No arithmetic product theorem, zeta theorem, theta lift, new vacuum uniqueness, matched continuum proof or general compact-group result.

Source scope: same original OpenAI/math pin and separate Alpöge November outline and December mirror/verification readings logged in TC23; no new primary claim imported. In repo the actual one-link full conditional law [alternative22-staples](alternative22-staples.md) and interacting four-edge reference [continuous22-gauge](continuous22-gauge.md) motivate using noncommuting two-link interaction rather than summing unary score approximations; D19.1 supplies the only marked event bound. TC23 main and PR search terms reviewed. [TM23 diagnostic](tensor23-mixed.py) checks signed-mask cancellation, deterministic block packing, the exact two-link exponent-loss identity, tangent mixed variation and the affinity coefficient expansion. Same-lineage only.
