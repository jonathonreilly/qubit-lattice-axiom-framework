# NP221. A multiplicative norm for the minimum Wilson row information

27 December 2026 UTC. Working arguments. Use the isotropic four-dimensional pure SU(2) cylinder of [QL221](likelihood221.md), action $\beta(1-\operatorname{Tr}U_p/2)$, probability Haar, periodic spatial cube of side $R$, $V=R^3$, time step one. No additional phase, calibration or empirical input. Write $K_R$ for the symmetric transfer with both half weights, temporal links integrated and division by the true top eigenvalue. Its stationary transition is $P_R$, with eigenfunction $\Omega_R$ used in the conjugation. All row norms below use Haar.

## 1. A single finite tensor at each size

Fix an integer $u\ge1$. For $0<\theta<1$ put $p=2/(1+\theta)$, $p'=2/(1-\theta)$, and define
$$
 T=K_R^u,\qquad
 N_R(u,\theta)=\|\,T(x,y)^{1-\theta}\,\|_{p\to p'},\qquad
 B_R(u,\theta)=-\frac{\log N_R(u,\theta)}{\theta V}.              \tag{1}
$$
The fractional power is pointwise on the integrated kernel. Use the full space of row functions. The kernel is gauge invariant separately at each end, so gauge averaging positive inputs can only help the norm ratio. The following limits and approximation hold at every fixed coupling:
$$
 \begin{split}
 B(u,\theta)&=\lim_{R\to\infty} B_R(u,\theta),\\
 |B_R(u,\theta)-B(u,\theta)|&\le C\beta u/(R\theta),\\
 B(u)&=\lim_{\theta\downarrow0} B(u,\theta)
       =\lim_{R\to\infty} B_R(u,R^{-1/2}).                         \tag{2}
 \end{split}
$$
The last limit admits **finite** tensors. Partition the unit quaternion sphere into measurable cells of positive Haar mass and chord diameter at most $1/R$ up to null sets. Choose cells and representatives in inversion pairs with equal weights, by partitioning a hemisphere $\operatorname{Im}_1 x>0$ first and using inversion on the other half. This keeps the discrete transfer symmetric by reversing the temporal links. Use one representative per cell and its Haar mass at every link, and divide by the top eigenvalue of this same discretized transfer. Then the additional error in $B_R(u,R^{-1/2})$ is at most $C\beta u/\sqrt R$. There are choices with $O(R^3)$ cells per link by a maximal separated net and volume of small balls. No continuum unknown occurs in this prescription. The table may still be very large.

**Consequences.** Without a heat upper, $B(u_j)\le\exp(-2gu_j+o(u_j))$ at unbounded lags implies the selected-phase conclusion of QL221 (1) at lattice rate $g>0$. With the vanishing heat-density input of [the shorter argument](likelihood221_heat.md), there is the exact identification
$$
                  B(u)=\min_{\nu} q_u(\nu),                        \tag{3}
$$
over **all** stationary translation-invariant Wilson Gibbs laws, where $q_u$ is their specific information between the two rows in QL221 (7)–(8). Neither statement assumes a Markov property on infinite rows.

## 2. Tensor product and the price of endpoints

By positivity and duality (1) maximizes
$$
 \int (h(x)T(x,y)k(y))^{1-\theta}
                  (h(x)^2 k(y)^2)^\theta\,dx\,dy
$$
over nonnegative unit second-norm endpoints $h,k$. Hölder gives $N_R\le1$. For positive kernels the norm **multiplies exactly** on arbitrary tensor products, even for endpoints depending jointly on all copies. Indeed in the bilinear form with unit $p$-norm test functions, integrate one pair of coordinates first. Apply the corresponding norm bound to their sections. Their $p$-norms as functions of the remaining variables still have $p$-norm one. Repeat and use product inputs for the reverse. This direct proof uses positivity. Compare Vijay Bhattiprolu, [Theorem 4.4.11 and proof, pp. 40–41](https://csd.cmu.edu/sites/default/files/phd-thesis/CMU-CS-19-115.pdf#page=48), which treats finite matrices for $1\le p\le q<\infty$ using convexity at $q/p$. Here equal labels repeated in every coordinate do not have product Haar law and cannot be substituted. With independent copies the log cost is exactly $n$ times that of one.

Write $S_R$ for the same supremum restricted to $h=k$. Symmetry and positivity give $S_R\le N_R\le 2 S_R$ by testing the normalized sum of the two nonnegative $p$-unit inputs in the bilinear form. No positivity as a quadratic form is used for the pointwise fractional power. For a symmetric pair density $\gamma$ with common marginal $a$ let
$$
 I= D_{\rm KL}(\gamma\Vert a\otimes a),\qquad
 D= D_{\rm KL}(\gamma\Vert a\,P_R^u).
$$
Then
$$
 -\frac{\log S_R}{\theta}
       =\inf_{\gamma=\gamma^\top}\big\{ I+(\theta^{-1}-1)D\big\}.    \tag{4}
$$
Indeed for fixed $h=k$ take relative entropy against the integrand divided by its mass. The infimum giving minus log mass is achieved by that normalized density, which is symmetric. Before division by $\theta$, the functional is
$$
       \theta I+(1-\theta)D+(1+\theta)D_{\rm KL}(a\Vert h^2).
$$
This follows by cancellation of the two Perron logarithms under equal marginals. Choosing $h=\sqrt a$ removes the last cost. One may first restrict the supremum to bounded $h$ bounded away from zero by density, so the optimizing pair there has finite entropies. Conversely for any finite-cost pair the formula with $h=\sqrt a$ follows directly by likelihood ratios on its support, even if $a$ vanishes elsewhere. Under true stationary endpoints $D=0$ and $I\le C\beta V$ by the one-step positive kernel bounds and composition. Thus the symmetric version of $B_R$ is bounded and nondecreasing as $\theta$ decreases. At fixed $\theta$ its difference from (1) vanishes in volume.

To prove (2) tile a large spatial cube of side $s$ by periodic $R$-cubes plus remainder, using constant kernel one on unused coordinates. Replacing the plaquettes along joins and dropping the remainder changes each raw path weight by factors between $\exp(\pm C\beta u s^3(1/R+R/s))$, since the number of altered plaquettes has this surface and remainder bound. This includes both boundary rows. For the one-step top norm use the same comparison at $u=1$ and order of positive kernels on nonnegative tests. Taking its $u$th power covers the normalization. Thus the pointwise fractional kernels compare with the same order of log error. Multiply norms on the disjoint tiles. Division by $\theta s^3$, then $s\to\infty$, puts both upper and lower limits within $C\beta u/(R\theta)$ of $B_R$. Let $R\to\infty$. Equation (4) now gives the one-sided limit in (2) and the error bound gives its diagonal form. The finite quadrature assertion follows by the same comparison using the product map to representatives. A unit quaternion product changes by at most the sum of the chord changes. A kernel constant on product cells has precisely the weighted finite norm by conditional Jensen, with equality on cell functions. No gauge projection on a nonclosed finite grid is needed, since temporal links are integrated explicitly.

## 3. Extending the near minimizers through actual bridges

At fixed $u$ take $\theta=R^{-1/2}$ and near minimizers of (4) within $o(V)$. Then
$$
         D/V\to0,\qquad \limsup_R I/V\le B(u).
$$
We can average the joint density over common spatial translations and endpoint gauge rotations. Use **independent** gauge rotations at the two ends, which preserve the reference transition. This contracts information by independent channels and does not increase $D$ by convexity in the pair and its induced marginal. A common uniform spatial translation also decreases $D$ and increases $I$ by at most $\log V$ by adjoining the shared index. Retain these symmetries.

Form the stationary Markov chain at times in $u\mathbb Z$ with joint pair $\gamma$ and marginal $a$. Fill each interval with an independent genuine Wilson bridge conditional on its full endpoints, including the time links. On $k$ consecutive intervals the divergence to the Wilson path with initial law $a$ and original transition is $kD$ by the chain rule. The same divergence holds relative to the subprobability of Perron-divided Wilson weights with both outer vectors $\sqrt a$. Indeed the log ratio of reference weights is a difference of identical functions of the outer endpoints and has zero mean. For finite entropy here one can use the bounded positive approximations in the proof of (4), then the symmetrizations above.

A local weak cluster $\nu$ is a stationary Wilson Gibbs law. To check DLR for any fixed cylinder and conditional update, put them in the interior of a fixed number of intervals. The centered conditional update residual has exponentially small spatial-average tails against the reference subprobability, by the disjoint-support argument of [QL221 §1](likelihood221.md). Boundary rows change no interior conditional distribution. For time stationarity put a fixed mark odd under a temporal site or bond reflection in the interior. The single-cut exponential estimate QL221 (2) still applies, since the two nonnegative outer vectors have unit norm and the transfers outside the cut are contractions. Both classes of exceptional events have reference mass $\le C e^{-cV}$ at every fixed positive tolerance. For any such event $A$ of reference mass $m_A$, the actual probability satisfies
$$
              \Pr(A)\log(1/m_A)\le kD+\log 2
$$
by binary entropy, adjoining a cemetery point to the reference if needed. Thus all the residual and odd expectations vanish in the limit by spatial invariance. This proves the stated properties by continuous cylinder density and the two reflections. Only the approximants were required to have Markov structure on the chosen times.

### A direct test without the heat input

For an exact time-normal skew mark $J$ from [SA219p §2](skew219p.md), take $k$ outer intervals on each side of the central pair, enough for the two marks. The joint law of the two outer arms has divergence
$$
                           I+2kD                                    \tag{5}
$$
to the product of the two Wilson arm subprobabilities with $\sqrt a$ at every arm end. Each arm individually costs $kD$. Their mutual information is exactly $I$ because the pins are included, and conditional on the central pair the arms are independent extensions from the respective pins. No assumption about independence of the individual spatial positions is used. Apply the tilted skew score bound of QL221 (6) to the product reference. With $N\asymp_J V$ disjoint positions the score exponential at parameter $t$ costs at most $\exp(C_J N t^2)$ by holding the second arm fixed and using the cut norm on the first. Entropy and optimization give, on passage to the local cluster,
$$
               0\le\langle[J],P_\nu^u[J]\rangle\le C_J\sqrt{B(u)} . \tag{6}
$$
Here $P_\nu$ is the reflected positive time contraction from [CU52](continuum52.md). The constants depend on the fixed mark and cutoff, independently of $u$. The same cluster works for every fixed mark since all these estimates apply to the same approximating law.

If $B(u_j)\le e^{-2g u_j+o(u_j)}$, take a cluster of these laws at the successive lags. A projection of $[J]$ to ratios at least $e^{-E}$ has squared norm at most $C_J e^{u_j E}\sqrt{B(u_j)}$ at the corresponding stage, vanishing for every $0<E<g$. Fixed moments pass to the limit. The exact $1\pm P$ factors, last-bond density, and ergodic disintegration of QL221 §1 now exclude the open interval $(e^{-g},1)$ on the full local completion and give simplicity in almost every component. In particular no late test or heat upper entered this implication. It does not single out the original periodic state.

### Identification with the phase minimum

Assume the qualitative heat input in QL221 §3. For any stationary Gibbs law take its restricted pair at the indicated lag in (4). Symmetry follows by CU52 on gauge-invariant observations and local gauge averaging. If the wrap coordinates of a restricted row are not invariant under independent torus rotations one can use this raw symmetric density directly. The path estimate there gives $D\le C_\beta uR^2$. Its information divided by $V$ tends to $q_u(\nu)$ and the extra price in (4) divided by $V$ tends to zero at $\theta=R^{-1/2}$. This proves $B(u)\le\min q_u$.

For the reverse use the near minimizers and their Gibbs cluster constructed above. Take $n=\ell u$ with $\ell\ge1$ fixed. The same calculation as QL221 (7) gives
$$
 I-V E F_{R,u,n}=D+H(a)+ E\log K_R^{2n}(X,X),
 \qquad H(a)=-\int a\log a .
$$
Here one needs a **lower** on the last two terms. Jensen against the diagonal supplies an upper and cannot do this. Instead repeat the chain for $2\ell$ intervals. Its endpoint divergence from $a\,P_R^{2n}$ is at most $2\ell D$. Nonnegative mutual information for these two ends and kernel Cauchy
$K_R^{2n}(x,y)\le\sqrt{K_R^{2n}(x,x)K_R^{2n}(y,y)}$
give
$$
         I/V\ge E F_{R,u,n}-(2\ell-1)D/V .                         \tag{7}
$$
By the fixed-$n$ tiling in QL221 §3, the expectation tends to $f_{u,n}(\nu)$ since the pair has common translation symmetry and local convergence. Take $R\to\infty$ **before** $\ell\to\infty$. Then (8) there yields $B(u)\ge q_u(\nu)$ as needed. In particular [PS221c (1)](matching221_gibbs.md) is a lower on this norm cost as well.

The repeated-interval correction in (7) is essential to this proof. An arbitrary low value of information in one coupling of the row marginals, with no charge for $D$, would allow completely independent ends at every lag.

## 4. Discrimination at physical lags

For a tensor product of fair two-state transitions with nonconstant ratio $e^{-M/m}$, (4) at the true pair gives $B(u)\le r^2/2+O(r^4)$ at $r=e^{-Mu/m}$ by expanding the two binary likelihoods $1\pm r$. Thus the upper is compatible with a positive gap.

For the free Gaussian control remove the zero oscillator and use independent real coordinates of one-step correlations $e^{-2\pi |j|/R}$ in the spatial frequency grid. The norm can be taken against stationary measure with the corresponding transition density. In fact under change of base from row Haar to $\Omega^2 dx$, replacing $T$ by $T/(\Omega(x)\Omega(y))$ and $h,k$ by $h/\Omega,k/\Omega$ leaves both the integral and unit constraints in §2 unchanged. This convention therefore agrees with the stationary Gaussian version.

For a single real coordinate with lag correlation $r$ in a fixed compact subinterval of $(0,1)$, the norm satisfies
$$
                         N\le1-c\theta,\qquad 0<\theta\le1/2.       \tag{8}
$$
Indeed let $L$ be its transition density, $a=hLk$, $d=h^2 k^2$ against independent standard normals. The centered transition norm is $r$ by the Gaussian Hermite expansion. For clarity, conditional expectation sends $\exp(tX-t^2/2)$ to $\exp(rtY-(rt)^2/2)$. Comparing coefficients gives the eigenvalues $r^j$. The generating-function inner product $e^{st}$ gives orthogonality, and vanishing of all coefficients against an $L^2$ function implies its Gaussian-weighted Fourier transform is zero by analytic continuation. Thus
$$
    \int a\le1-\frac{1-r}{2}\big(\operatorname{Var}h+\operatorname{Var}k\big)
$$
by the arithmetic-geometric mean applied to the constant and centered parts. If either unit positive endpoint is bounded away from one in second norm, the mass deficit and Hölder give (8). Otherwise both can be taken within any chosen fixed small tolerance. The first-norm distance of $a$ from $L$ is at most $\|h-1\|_2+\|k-1\|_2$ by Cauchy in the pair law. The first distance of $d$ from one is at most twice that sum. But $\|L-1\|_1\ge 2\arcsin(r)/\pi$ by the sign product, using the angle between Gaussian half-planes. Thus $\|a-d\|_1$ is uniformly bounded below for sufficiently small tolerance. Use
$$
       (1-\theta)a+\theta d-a^{1-\theta}d^\theta
            \ge\theta(\sqrt a-\sqrt d)^2
$$
by averaging $a$ and $\sqrt{ad}$ with weights $1-2\theta,2\theta$. The integral of the square is at least $\|a-d\|_1^2/4$, giving (8).

At every fixed integer $u\ge1$ a shell $R/(20u)\le|j|\le R/(10u)$ has at least $cV/u^3$ coordinates for all large $R$ and lag correlations in such an interval. By product multiplicativity this forces $\liminf_R B_R(u,R^{-1/2})\ge c/u^3$. Thus even optimizing **arbitrary correlated boundary inputs across the modes** fails the proposed exponential upper in the massless comparison.

A static global bit can cost at most $\log 2$ before division by $V$ in (4), and can change the unselected vacuum. Outside the Wilson hypotheses even an extensive hidden refresh can escape. For $V$ fair bits refreshed all at once with probability $1-e^{-M}$ per step, testing unit endpoints gives $N_R\ge(1-e^{-Mu})^{1-\theta}$ and the diagonal cost tends to zero at every fixed $u$. This model fails the Wilson time-odd concentration, as in QL221 §5. In particular the conclusion does not follow from tensor multiplication by itself.

**Decision.** On the supplied choice $\beta_m\asymp\log m$, take stationary time first and the spatial limit at each fixed lag and cutoff. Seek one $M>0$ and unbounded lags at each sufficiently large $m$ for which
$$
    \lim_{R\to\infty}\frac{-\log N_R(u,R^{-1/2})}{R^{5/2}}
        \le \exp(-2Mu/m+o(u)).                                     \tag{9}
$$
One may use the finite link prescription in §1. This is a **lower** on an induced norm, so positive trial inputs suffice, for example square roots of diagonal closed weights as in QL221 (9), raised to power $1+\theta$. First try to retain cancellation of the three logarithms, the two endpoint factors and the passage, in this one fractional integral. There is no upper on its small-tilt cost from one fixed tilt. A split into separate unsigned heat estimates still allows the polynomial massless rate. Equations (2), (5)–(7) remove the unknown infinite-row boundary law and the need for a heat upper in the sufficient test, while (3) identifies precisely the remaining difficulty given qualitative heat decay. The rate in (9) itself is open.

With (9) the component selected at each cutoff by §3 obeys the centered norm bound $e^{-Mt}$ at $\lceil mt\rceil$ steps for all $t>0$, including after arbitrarily long earlier waits. Passing this to a continuum theory still requires a nontrivial total matching of these components, convergence of centered norms, vacuum and fixed positive-time pairings and strong continuity. Neither unselected uniqueness nor a complete solution for SU(2) or for general groups is obtained.

[Finite checks](pressure221.py) test the change of normalization and the repeated-block correction. The branch comparisons in QL221, the partial main and open-PR searches recorded in [AT221 §4](anchored221.md), and the focused search on tensor products of induced norms informed the test. The derivative is in the spirit of the fixed-sensor, common-pressure order in AT221's Dedekind reading. The relevant product inequality here is ordinary integration on the **same** row measures. No arithmetic height bound, project-zeros theorem or independent verification is used.
