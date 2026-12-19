# CT95. The opposite-pair profile for the actual geometric force integral

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent verification open.

Use [GA95](affinity95.md) for notation and its lower bound. Thus we work on ordinary four-dimensional Wilson SU(2) with independent unit-sphere heat, $d,\beta\to\infty$, $d^4\beta^{-1/3}\log^{2/3}(2\beta)\to0$, even $s\ge C\beta^{4/3}\log^5(2\beta)$ or space first. Then uniformly for $0\le t<\infty$,
$$
 \boxed{\qquad
 \frac{3s^3}{S}\int_{td/\beta}^{\infty} d_{\rm FR}(v)\,dv
       =\frac{P_F(td/\beta)}S\ \longrightarrow\
       J(t)=\frac3{2\pi^2}\int_0^\infty u^2
           \log\frac{\coth u+4tu}{\tanh u+4tu}\,du .\qquad}         \tag{1}
$$
Here $S=s^3/d^3$ and $d_{\rm FR}$ is the tilted squared force in [FR62 (1)](force62.md), with its factor $1/2$. In particular the actual pressure above each duration has the same leading profile as the two information experiments $P_O,P_M$ in [FP94 (3)](profiles94.md). We claim convergence of the integrals in (1), without a density upper. This scale is too short to infer an exponential rate at the required large physical periods.

## 1. The intended change in the long law

Fix $t>0$ and work first on the annulus of [AM95](modes95.md). Write the clean pins as $x,y,x',y'$ in order and the two odd displays as $z,z'$. Use the same letters for their normalized coordinates when in Gaussian formulas. Write $b_0,\alpha$ as in AM95 (1) and put
$$
   D=(\alpha+1/(2t))^{-1},\qquad
   a_t=\alpha-4b_0^2 D,\qquad c=(x-x')/\sqrt2.
$$
These are scalar multipliers in space, with $a_t\ge\alpha-4b_0^2/\alpha>0$. In the aligned long Gaussian, $c$ is independent of the other three orthogonal combinations (the other even sum and both odd rows), and has precision $\alpha$. Change this precision alone to $a_t$. Keep the two observation channels. In this new Gaussian experiment the conditional laws of the odd pins given the four records are independent with variance $D$ and means
$$
               D\{b_0(x+x')+z/(2t)\},\quad
               D\{b_0(x+x')+z'/(2t)\}.                             \tag{2}
$$
Under a paired Gaussian replace $b_0(x+x')$ by $2b_0$ times the even partner. Thus per mode and colour the change costs $c_t$ in clean divergence to the original long law, and the mean posterior divergence from (2) to either pairing is $h_t$, with
$$
 c_t=\tfrac12\{\alpha/a_t-1-\log(\alpha/a_t)\},\qquad
 h_t=2b_0^2D/a_t,\qquad c_t-h_t=-\tfrac12\log(\alpha/a_t).          \tag{3}
$$
The task is to realize this saving in the actual experiment. Taking the long law without changing its contrast would miss the logarithm.

Use $E,W$ of AM95 with the following further linear restrictions. Include in $W$ the images of $E$ under $D,b_0D$ in addition to the original multipliers. Require the AM95 conditions on this $W$. Require also that $u_h D e$ vanish in the boundary band for $e\in E$ and all $0\le h\le d$. This still costs at most $C_{a,A,t}m/K$ dimensions by the same tangential count. In particular $\alpha^{-1}u_h e$ vanishes there by the contrast eigenvector of $B_U$. Use the inclusion on each of the three colours. Define
$$
 C=E^*\alpha^{-1}E,\quad C'=E^*a_t^{-1}E,\quad
 T=(C')^{1/2} C^{-1/2},\qquad L=\alpha^{-1} E C^{-1}.
$$
All these maps are bounded, and $C,C',T$ have bounded inverses. The transformation on the contrast is
$$
                          c\ \mapsto\ c+L(T-I)E^* c.               \tag{4}
$$
It acts by $T$ on $E^* c$ while leaving the Gaussian regression residual fixed. In the Gaussian law its KL cost is $C_E=D_{\rm KL}(\mathcal N(0,C')\Vert\mathcal N(0,C))$.

## 2. Realization on Wilson paths

Take the full long law with independent roots and the Gaussian auxiliary tree observations of [FT95 §1](fiber95.md), before adding the heat displays. Use the same frozen frames. Align all four pins by the positive path from zero. On the closing arc interpolate from row zero backwards to pin three, placing the entire twist at the step **touching pin three**. Its adjoint winding is $I+o_{\mathbb P}(1)$ on a random cube by the winding estimate and small-root comparison in AM95 §2, summing the deviations for one more arc. The fourth averages, maxima and frame bounds of FT95 §3 before heat hold by the same proof on the ordinary long circle. In particular the normalized projections onto $W$ in these frames satisfy AM95 §2.

Only move the even pins by (4) on the contrast, using the frozen coordinates, with the odd pins untouched. Extend the shifts to all interiors by AM95 (2). At fixed exterior, temporal links, roots and auxiliaries this is a linear change with determinant $\det T>0$ on each cube where used, seen in the variable $E^* c$ and its lift complement. The full Gaussian log cost in the action is
$$
                 \tfrac12\{ (T w)^* C^{-1}(T w)-w^* C^{-1} w\},
                                   \qquad w=E^*c .                 \tag{5}
$$
Indeed the first variation pairs the pin shift with $G_U$ and the interior terms cancel by the harmonic equation as in FT95 §2. No assumption on the other coordinates is necessary.

Here are details justifying the actual density and chart used for (5).

* For bounded $\|w\|/\sqrt m$ the lift satisfies FT95 (6). Its untwisted linear face shifts also have maximum at most $C/\sqrt d$. In the transverse tensor basis a first spatial difference entering curl multiplies the pointwise bound $Cl^{-3/2}$ by $O_A(1/d)$ by the sine and cosine formulas. A time difference gives the same gain by AM95 (2), including the last step to a stationary endpoint. Use Cauchy over $O_A(m)$ modes. At the cut the shifted endpoint is zero, so the bound is unchanged.
* In the mixed quadratic action the twist affects the change only through the pairing of the adjacent interior shift with the rotated **unshifted** odd pin. Temporal gradients still pair to zero. The adjacent shift has norm at most $C\sqrt{m/d}$ since $u_{d-1}=O_A(1/d)$ on this band for a shift starting at the other end. The projection of that pin needed for the pairing has norm $O_{\mathbb P}(\sqrt{dm})$ in scaled logs. For this last assertion include the image of $E$ by the bounded multiplier $d u_{d-1}\alpha^{-1}$ in $W$ and impose the same AM95 conditions there, still with $O(d)$ restrictions. Apply AM95 to this projection. Thus the discrepancy is $o_{\mathbb P}(m)$. For the nonlinear estimates use the actual rotated arguments of the products, since the bounds in FT95 §4 on the remainder and its increment are invariant under these rotations.
* The Haar and auxiliary likelihood errors of FT95 §4 are $o_{\mathbb P}(m)$ uniformly for these shifts. In particular the comparison space for the auxiliary Gaussian pairing is fixed conditional on the original links and roots even though the vector (4) within it depends on the auxiliary. The logarithm of the original density minus that at the image in scaled coordinates therefore equals (5) up to $o_{\mathbb P}(m)$. No plaquette crossing a cube is changed.

For precision about truncation, perform the linear map on each cube only if the chart remains valid, $\|w\|\le C_0\sqrt m$, the original scaled maxima from FT95 (5) are at most $\lambda/d$, and the discrepancy just established is bounded by $\epsilon_d m$. Choose $C_0$ larger than the uniform Gaussian norm scale by AM95, and choose deterministic $\epsilon_d\downarrow0$ sufficiently slowly along the sequence for the probability of skipping a random cube to vanish. Use the identity elsewhere. The map is measurable and injective for each fixed pattern of choices, including when the choices depend on the fields. The entropy cost of forgetting the pattern is at most $b\log 2$. Change variables on each piece with the stated determinant and use that the conditional entropy of the pattern given the image is at most $b\log 2$. Equivalently apply the density formula for the sum over the at most $2^b$ preimages. The normalized expression (5) on used cubes is bounded and differs in probability from its Gaussian mean divided by $m$ by $o(1)$, by AM95. Subtracting $\log\det T$ gives $C_E$ in expectation in the Gaussian calculation. The resulting full long law $Q$, dropping the auxiliaries but retaining the roots, satisfies
$$
                        D(Q\Vert U_*)\le b C_E+o(S),               \tag{6}
$$
where $U_*$ includes the independent roots. Adjoin the true independent display noises to both laws after the change.

### Observations after the change

We detail why the root choices in (6) need not be independent of the changed paths. On used cubes, every actual scaled face chord after movement is at most the original one plus a constant. Indeed the linear change is $O(1/\sqrt d)$ entrywise, while the product remainder increment is at most $C(\lambda/d+\sqrt d)\sqrt d/\lambda$ by the maximum restriction. This also holds on skipped cubes. The clean rooted logs and temporal deviations after the change thus satisfy the fourth-average estimates by the **original** strip sums with an added $O(l)$ on each strip, using original root independence. In comparing the frozen coordinates of (4) to the new clean tree, the relative vertex products differ from their previous values by scaled angles at most $Cl\sqrt d$ by telescoping. Their fourth average on pins is therefore $O_{\mathbb P}(d^{10})$. The gradient cancellation of FT95 §3 gives squared normalized error $o_{\mathbb P}(m)$ on the projected pins. The odd pins were unchanged. Their independent display noises in their own frames have the AM95 comparison. All rotations at the small roots are unchanged.

It follows that for the changed pins and displays, measured intrinsically and aligned along the long roots, the quadratic observations on $W$ of AM95 §2 now have the expectations of the Gaussian law changed by (4), still up to $o_{\mathbb P}(m)$. Indeed projecting the increment onto $W$ requires only $E^*c$ before the change, and the induced linear map has bounded norm. The original odd-row display noises may be adjoined before this comparison since their pins did not move. Neither the exceptional cubes nor an assertion of convergence of unbounded moments is needed.

## 3. Two short completions

The following bookkeeping is important since $Q$ need not give ordinary bridges. For each $\sigma=+,-$, keep its common marginal of all clean pins, displays and roots. Given these, take the **joint** marginal of the two long arcs belonging to wiring $\sigma$, oriented from even to odd. Use it for the first arcs of two short circles. Duplicate this list of arcs conditionally on the joint coarse temporal labels at the small roots, as in CP95 §1. In other words, draw the label vector with its conditional law for this list, then two lists independently from the conditional distribution given the same label vector. Call the extensions $Q_\sigma$. The reference $P_{\sigma,*}$ is the original paired full law with roots.

Let $Q_{\rm rec}$ be the common record marginal on $x,z,x',z'$ without roots. Then
$$
     \tfrac12\sum_\sigma D(Q_\sigma\Vert P_{\sigma,*})
                           \le P_F(0)+D(Q\Vert U_*)+o(S).           \tag{7}
$$
Indeed on clean pins the geometric mean of the paired densities is the normalized long density times $e^{-P_F(0)}$ by FR62 §1. The independent reference roots and the display channels are identical. Conditional on these variables the reference long paths are four independent Wilson bridges. Write $k_\sigma$ for the mean divergence of the two-arc list in $Q$ to its product bridges. The sum $k_++k_-$ is at most the remaining conditional divergence in $D(Q\Vert U_*)$. On the paired side each duplicate costs $2k_\sigma$ for both lists combined, plus at most $Cb\log d$ for their conditional mutual information by the shared labels. Averaging proves (7). Each individual full divergence is consequently $O(S)$.

## 4. The posterior saving on the short completions

Use fresh FT95 auxiliaries in each extension and reference. Give the even clean pins and odd displays as fixed data along with temporal links, roots and the usual exterior and complement. Test $w$ consisting of the two $E$ projections of the normalized **odd clean pins**. The conditional Gaussian comparison for $P_{\sigma,*}$ has covariance $E^*D E$ on each and means
$$
                     E^*D(2b_0 x_{\rm partner}+z_j/(2t)),         \tag{8}
$$
in short frames, with $z_j$ the odd display. Indeed for an increment $\delta w$ on one such pin, move it by $D E(E^*D E)^{-1}\delta w$ and interpolate to zero at both neighboring endpoints. The shifts vanish in the boundary band by §1. The paired pin precision and display term give exactly (8) by the first-variation calculation in FT95 §2.

All probability estimates needed for the FT95 normalization hold here. Specifically each individual oriented arc with endpoints and roots has the marginal from §2 after the change. Thus the clean tree bounds follow from the strip comparison there, without appealing to independence of the roots after the map. Face fourth sums are preserved in order as shown there. Odd pin noises are the original independent ones. Fresh auxiliaries have the conditional Gaussian bounds of FT95, and the agreement of the two root products has the required precision. These facts are exactly the uses of the root and face hypotheses in FT95 §§3–4. The resulting frozen pin and display projections differ from the intrinsic ones by $o_{\mathbb P}(\sqrt m)$. The **first** two short arcs have the joint law inherited from $Q$, so in evaluating quadratic observations one can extend them back to the original changed long configuration of §2 by conditional sampling. Their relative root alignments agree with the long ones within each pair up to $o_{\mathbb P}(1)$, including the closing arc by the small winding. This does not condition the reference on the long path.

For the numerator in FT95 use the Gaussian with compressed means from (2) and the same compressed variance as (8), mixed over a polynomial net of rotations into common frames as in CP95 §3. The even pins and displays are fixed, so these are normalized densities. Evaluate the log ratio from below using the long alignment. All required variables use only $W$ by construction, with tight norm divided by $\sqrt m$. The quadratic observations in §2 give the Gaussian expectation after (4), up to $o_{\mathbb P}(m)$. That expectation is the mean divergence $H_E$ from the two compressed laws (2) to (8), with the same value for both wirings. In fact the other even combination is independent of the changed contrast and the conditional odd laws remain (2). Rotating both pairs as needed does not affect the comparison once each is in the long frames. FT95 §5 gives
$$
        D(Q_\sigma\Vert P_{\sigma,*})-
             D(Q_{\rm rec}\Vert P_\sigma)\ \ge\ b H_E-o(S).          \tag{9}
$$
The subtraction is allowed because the records are part of the fixed data.

## 5. Limit and check on the sign

Combining GA95 (2) for $Q_{\rm rec}$ with (6)–(9),
$$
             P_F(\tau)\le P_F(0)+b(C_E-H_E)+o(S).
$$
Over the full band, count each colour and polarization. Then
$$
         C_E-H_E=\sum_{\rm band}(c_t-h_t)+O_{a,A,t}(m/K).          \tag{10}
$$
For the cost use the chain rule comparing the two Gaussian contrast laws of covariances $\alpha^{-1},a_t^{-1}$ after compression, as in CP95 §4. For the saving, the odd conditional mean differences are $\pm\sqrt2 D b_0 c$, projected by $E^*$. The covariance of the changed contrast is
$$
               \alpha^{-1}-L C L^*+L C' L^* .
$$
It differs from $a_t^{-1}$ by a bounded operator of rank at most three times the lost dimension. Indeed the first difference has rank at most the lost dimension by Gaussian regression, and $L C' L^*-a_t^{-1}$ vanishes in the retained-retained block. This changes the expected compressed quadratic by $O_{a,A,t}(m/K)$. Replacing $E(E^*D E)^{-1}E^*$ by $D^{-1}$ costs the same, since the difference is $D^{-1/2}$ on both sides of a projection of the lost rank, up to sign. This proves (10).

The initial integrand per mode and colour is $\log\coth u$. In the limit the change (3) adds $\tfrac12\log(a_t/\alpha)$. Their sum is exactly $\tfrac12\log[(\coth u+4tu)/(\tanh u+4tu)]$, by $\alpha=2u\coth u,b_0=u/\sinh u$. It lies between zero and the initial integrand. Thus taking first the lattice limit, then $K\to\infty$, then exhausting the band gives the matching upper by the Riemann sum of CP95 §4. With GA95 this proves the pointwise limit at every $t>0$. The clean value converges by CB66 §4 and the limiting profile decreases continuously to zero. Monotonicity of the actual integral proves uniformity. This proves (1) without interchanging a square root with an observation channel.
