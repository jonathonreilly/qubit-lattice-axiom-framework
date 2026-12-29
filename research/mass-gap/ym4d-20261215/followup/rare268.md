# RB268. Rare Wilson directions lose a power on the whole low-energy band

29 December 2026 UTC. Working proof on [MV268 §§1–4](match268.md), [VG264 §§1–3](vacuum264.md), [MT200 §§1–3](match200.md), [IP266 §§1–2](pole266.md) and their geometric premises. [Finite controls](rare268.py). Same-family work. No empirical assumption.

## 1. Estimate and limits

Take four-dimensional pure isotropic Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, $0<\beta<\infty$. Use the stationary infinite-space reflected law of MV268, either jointly ergodic ($J=\infty$) or with the VG264 compact premise at a dyadic side $n$, $J=n/\ell$. The latter requires a fixed upper $K<2$ on $\operatorname{Tr}R_n^{9n/32}$ or $K<8/7^{7/8}$ on $\operatorname{Tr}R_n^{n/2}$, at the same coupling. Always include both spatial half weights, integrate time links and divide each finite transfer by its own Perron norm. No compact estimate is presumed in the ergodic alternative. For the unselected stationary limit the order is stationary time, space at fixed cutoff, then cutoff removal. The compact test uses a separate finite cube.

Use any even dyadic $\ell$-box with $J\ge1$. Let $V$ put its near face at time zero and take the reflected vector, $R$ the positive reflected time contraction fixing the constant $\Omega$, and $P_y=1_{[0,y]}(-\ell\log R)$, omitting the null transfer. In physical units $y=\ell E/m$ for energy $E$ and inverse spacing $m$. Put $u=\max(y,1/J)$. For $0<u\le1$, some $0<\eta<1$ and $\theta=\eta/(1+\eta)$, all centered gauge-invariant marks $f$ with raw second norm at most one satisfy
$$
       \boxed{\quad \|P_y Vf\|\le C u\left(u^\eta+\|f\|_1^\theta\right).\quad}   \tag{1}
$$
Here and in (1) the first norm is raw. Constants are uniform in cutoff, mark and box, subject to the stated inputs and fixed compact constants when used. Centering removes only the named constant. Every other invariant vector is included. For $u=0$ the assertion follows by ergodicity. Real marks suffice, with the complex case following by splitting.

For every finite number of independent copies, including a growing number, take the full tensor product transfer, the same cube per copy and **any** joint gauge-invariant reading on them of raw second norm at most one, supported on a joint event of probability $p$. After centering,
$$
      \boxed{\quad \|P_y^{\rm tot} V^{\otimes k}(f-E f)\|
                    \le C u (u^\eta+p^{\theta/2}).\quad}                 \tag{2}
$$
Here $P_y^{\rm tot}$ cuts the **sum** of the dimensionless energies. There is no dependence on $k$. Equivalently every unit vector in this spectral band, after its constant is removed, has a raw representing function on these local records with second norm on the event at most the right side. This holds for any normalized band survivor after arbitrary waits. It gives no relative estimate when one divides a small observed norm by an even smaller survivor norm.

## 2. From favorable scales to a strict power

First let $g$ be scalar, meaning invariant under signed coordinate permutations about the center, and centered. Write $A_L$ for the uniform average over the $L^4$ stride-$\ell$ translates with indices in $\{0,\ldots,L-1\}^4$. For dyadic $L\le J$,
$$
                 L\|A_L g\|_2\le C\|g\|_2.                            \tag{3}
$$
Indeed the scalar grid density off the invariant atom is bounded by $C\|g\|_2^2/|q|^2$ by IP266. Integrate against the squared average multiplier, bounded by one inside $|q|\le1/L$, with integral $L^{-4}$ everywhere. The atom costs at most $C J^{-2}\|g\|_2^2$. This is the second bound in [HG266 (4)](gain266.md).

We claim $L\|A_L g\|_2=o(1)$ uniformly as $L\to\infty$, $\|g\|_2\le1$, $\|g\|_1\to0$, $L\le J$. Suppose instead it stays above $\epsilon>0$ along a sequence. For **every** earlier dyadic $D\le L$, $A_Dg$ is a centered scalar on a box of side $D\ell$, as the symmetries permute the subboxes. Averaging it at the new stride by $L/D$ gives $A_L g$ exactly, with no gap or repeated subbox. Thus by (3),
$$
                   D \|A_D g\|_2\ge\epsilon/C.                        \tag{4}
$$
Choose integers $N\to\infty$ so slowly that $2^{2N}\le L$ and $2^N\|g\|_1\to0$. Among $D=2^j$, $1\le j\le N$, take one of the good indices of [CR267 §1](critic267.md). Briefly, $t F(t,0,0,0)/(4-t)$ is nondecreasing and uniformly bounded on $(0,1]$. The total oscillation summed over the windows $D^{-2}[2^{-\sqrt N},2^{\sqrt N}]$ with $j>\sqrt N$ is $O(\sqrt N)$ by overlap. Outside $O(N^{3/4})$ indices each oscillation is at most $N^{-1/4}$. On such a choice, after extraction, IP266 gives harmonic covariance $A(-\Delta)^{-1}$ for
$$
                   X_D(h)=D^{-3}\sum_z h(z/D)\,\tau_{\ell z}g .
$$
The scaling $D/J\to0$ is essential here. For every smooth compact test, $E|X_D(h)|\le C_h D\|g\|_1\to0$. MV268 now gives convergence in second norm to zero.

This applies to the half-open unit cube indicator by smooth approximation. Indeed for a compactly supported difference $h$, split the frequency integral at $1/D$ as for (3). The squared norm is at most
$$
 C(1+D^2/J^2)\left(D^{-4}\sum_z|h(z/D)|\right)^2
       + C D^{-4}\sum_z |h(z/D)|^2 .
$$
The second term uses Parseval above $1/D$. Take the grid limit first for each smooth approximation minus the indicator, then shrink the approximation error in first and second norm. Since the indicator gives $D A_D g$, this contradicts (4). A prescribed final scale need not have harmonic covariance.

Choose one dyadic $D_0\ge4$ and $\delta>0$ so $D_0\|A_{D_0}g\|_2\le1/2$ whenever $\|g\|_2=1$, $\|g\|_1\le\delta$, $J\ge D_0$. For an original scalar with $\|g\|_2\le1$ and $t=\|g\|_1$ put $b_i=D_0^i\|A_{D_0^i}g\|_2$. If $D_0^{i+1}\le L$ then
$$
           b_{i+1}\le\max(b_i/2,\ D_0^{i+1}t/\delta).
$$
Indeed the normalized first norm at stage $i$ is at most $D_0^i t/b_i$ when $b_i>0$. Use the strict contraction when this ratio is small, and ordinary contraction otherwise. Induction gives $b_i\le\max(2^{-i}, D_0^i t/\delta)$. Set $\eta=\log 2/\log D_0$, and take the last $D_0^i\le\min(L,t^{-1/(1+\eta)})$, with the zero case immediate. Apply (3) once for the rest. This proves
$$
              L\|A_L g\|_2\le C(L^{-\eta}+t^\theta).                 \tag{5}
$$
Neither exponent is given an effective numerical value.

## 3. The spectral band and independent replication

For a centered raw unit, write $g=S f$ for its scalar average. Then $\|g\|_1\le\|f\|_1$. The nonscalar difference has no invariant part and positive-band **norm** $O(y^2)$ by MT200 (1), using the axial and swap properties of VG264 §1. For $u$ small choose $L$ dyadic with $c/(2u)\le L\le c/u$ for a sufficiently small fixed $c$. On $P_y$, the reflected temporal average has multiplier at least $e^{-Ly}$. For each spatial lattice angle $p_i$ the cone gives $|\sin(p_i/2)|\le\sinh(y/(2\ell))$. Thus $|\ell p_i|\le C y$ on the principal interval. The stride average has modulus at least $1/2$ in each spatial direction by taking $c$ small. These commuting multipliers turn $Vg$ into the reflected image of $A_Lg$, with the near face unchanged. Raw contraction and (5) give (1). For larger $u$ use raw contraction directly. At $y=0$ this also estimates the centered invariant projection, by VG264 §2.

The product proof needs no further Gibbs or cone assertion on the enlarged system. Take independent laws with the same one-copy constants and $J$, in particular identical laws. The reflected image of product words is the tensor product, by the product inner product and density. Write $Q=P_y V$ on one copy, with $V1=\Omega$, $V^*\Omega=1$. It maps centered functions into $\Omega^\perp$ with norm at most $C u$. Resolving the raw spaces into constants and centered factors is orthogonal also in the corresponding output decomposition. The total band is a subprojection of the product of the individual bands, commuting with these decompositions. On terms with at least two centered factors the norm is at most $(C u)^2$ for $C u<1$. This pays the entire sum of those sectors without a dimension factor. At larger $u$ increase the constant. The one-factor sector needs the rare bound, since its norm can be of order $u$.

For a real unit vector in the total band, the adjoint of the centered local map on the one-factor sector is
$$
                          u\sum_i r_i Z_i,\qquad \sum_i r_i^2\le1 .
$$
Here $r_i$ is the norm of the component with just factor $i$ in $\Omega^\perp$, and $u Z_i$ is its normalized one-factor adjoint image. Ignore zero components. These centered variables are independent under the raw law. For any event $D$ on the corresponding gauge-invariant record,
$$
              \|1_D Z_i\|_2\le C(u^\eta+\Pr(D)^{\theta/2}).            \tag{6}
$$
Test against all second-norm units supported there. Their centered versions have second norm at most one and first norm at most $2\sqrt{\Pr(D)}$, so (1) applies.

We verify that (6) survives the sum at the **same** powers on arbitrary joint events. Put $q=2/(1-\theta)\in(2,4)$. For $T\ge1$ let $b=\|Z_i1_{|Z_i|>T}\|_2$. Since the tail probability is at most $b^2/T^2$, either $b\le2C u^\eta$ or $b^{1-\theta}\le 2C T^{-\theta}$. Consequently
$$
 b\le C'(u^\eta+T^{1-q/2}),\qquad
 E[|Z_i|^4 1_{|Z_i|\le T}]\le C'(T^{4-q}+u^{2\eta}T^2).
$$
For the second estimate integrate the probability bound $C'(s^{-q}+u^{2\eta}s^{-2})$ over $1<s<T$ against $4s^3\,ds$, bounding the small end directly. Center the two pieces separately. Independence bounds the second norm of the summed high pieces by the same upper on $b$. Expanding the fourth moment of the weighted sum of the centered low pieces costs at most $C'(T^{4-q}+u^{2\eta}T^2)$, since only pairs and fourth powers survive and the second moments are bounded. On an event of probability $p>0$ its second norm costs at most
$$
           C' p^{1/4}(T^{1-q/4}+u^{\eta/2}T^{1/2}).
$$
With $T=p^{-1/q}$ both estimates are $O(p^{\theta/2}+u^\eta)$ by the arithmetic-geometric mean inequality. This proves (2) by duality, including the higher sectors since $\eta<1$. The event of measure zero is trivial. The argument does not assume a product of events.

On an event of probability $p$ the charge in (2) applies to normalized raw tests. Conditional expectations using a density $1_D/p$ can cost an extra $p^{-1/2}$. Requiring $k$ independent successes of probability $a$ gives $p=a^k$, while reusing a common success gives $p=a$. Conditional independence at a shared exterior gives $E[a(Y)^k]$, and the product proof above need not apply to that law. For a Bernoulli test at probability $p>0$, $\lceil1/(p\epsilon^2\zeta)\rceil$ independent exact trials suffice for relative error $\epsilon$ with failure probability $\zeta$. These statements concern different experiments. They give no efficient Wilson sampler.

## 4. What critical weight would imply

Take one running, $\ell/m\to d>0$, $J\to\infty$, and $u_i=\max(y_i,1/J_i)\to0$, $u_i>0$. Suppose the norm from centered raw local units to the whole band $[0,y_i]$ is at least $\epsilon u_i$ along a subsequence for a fixed $\epsilon>0$. The hypothesis can even use arbitrarily many independent replicas of the same system. The preceding orthogonal decomposition bounds that norm by the one-copy norm. Choose one-copy units attaining at least half the lower. Real units suffice. Remove their nonscalar part at cost $O(u_i^2)$ and clip the remaining scalars at one fixed large height $r$, recentering. The discarded centered part has first norm at most $2/r$ and second norm at most one. By (1), choosing $r$ large then $i$ large leaves at least $\epsilon u_i/4$ on these bounded centered marks $g_i$.

Take $L_i$ as in §3. The same multiplier lower gives $L_i\|A_{L_i}g_i\|_2\ge c_\epsilon>0$. By (4) with modified constant every fixed earlier dyadic $D$ satisfies this lower at $D$ up to a fixed factor. Take a subsequence on which the IP266 density converges off zero, so every fixed grid covariance converges. The invariant mass vanishes. The limiting covariance $C(z)$ satisfies IP266 (5) with residue $A$. In particular
$$
 c_\epsilon'^2\le D^{-6}\sum_{x,z\in\{0,\ldots,D-1\}^4} C(x-z)
             \quad\text{for every dyadic }D.
$$
If $A=0$, the right side tends to zero by summing $o(|z|^{-2})$ in dimension four. More quantitatively its limsup is at most a universal constant times $A$. Thus $A>0$, **even when the original weight was all invariant**. The physical subsequence construction in MV268 §5 applied to the bounded marks themselves now yields one fixed vector with cumulative positive energy weight asymptotic to $d^2 A E^2/(8\pi^2)$ as $E\downarrow0$. The word may depend on the cutoff. This requires a completion retaining these pairings. It does not establish their identification with a prescribed continuum operator.

Conversely any nonzero residue on that bounded class gives critical weight along a choice of shrinking bands by first taking the fixed-grid limit and then shrinking the energy, using IP266 §3 or MV268 (7) and diagonal selection. This converse does not assert critical weight at every preassigned sequence of cutoff energies.

For a bounded mark with $A>0$, its return decays as a positive constant times $t^{-2}$. The ratio of returns at $t+T$ and $t$ tends to one for each fixed $T>0$. It therefore **fails** any fixed-interval fractional loss after arbitrary waits despite a fall on doubling. A fixed physical positive mass gives exponential decay and zero residue. A different comparison, spectral density $E^3e^{-E}/6$ on $E>0$, has no critical weight and return $(1+t)^{-4}$, still with ratio tending to one. It tests a single spectral inference and is no Wilson realization. A static factor outside the generated space would be missed altogether. An accessible static bit of constant local variance violates the large-$J$ bound of VG264.


## 5. Removing the compact hypothesis from a positive-energy test

Let the original laws now be **arbitrary stationary Wilson Gibbs laws**, with no heat assumption or ergodic selection. Keep VG264's geometry at the fixed cutoffs. For $\ell_i/m_i\to d\in(0,\infty)$ and $y_i>0$ decreasing to zero, suppose for some fixed $\epsilon>0$ and raw units
$$
          \|1_{(0,y_i]}(-\ell_i\log R)Vf_i\|\ge\epsilon y_i .           \tag{7}
$$
Then on the **same couplings**, after subsequence extraction, some choice of jointly ergodic stationary laws has a uniformly bounded scalar with positive residue as in §4. The selection can change the law. In particular a bound excluding all such bounded residues on all ergodic choices would imply $o(y_i)$ in (7) over the original full class of raw units and stationary laws. No analogous inference for the atom follows by this argument.

Indeed disintegrate at each cutoff over joint translation invariants. Almost every ergodic component is Gibbs. An invariant event is exterior measurable modulo null sets for every finite window by approximating it by translated local events arbitrarily far away. Multiply the DLR identity by such events and disintegrate on a countable determining family. Use VG264 §1 on these stationary components. For one fixed mark its reflected spectral measure is exactly the mixture of its component measures. This follows for every nonnegative integer power of $R$, including the zeroth, by disintegrating raw reflected products. Polynomials determine finite measures on $[0,1]$ and bounded pointwise approximation then gives all spectral intervals. Component centering does not change the open-at-zero energy band. The mean component variance of $f_i$ is at most one. Thus (7) gives a component of positive variance with band norm at least $(\epsilon/2)y_i$ times its component standard deviation. Normalize there and apply §4 with $J=\infty$. This selects a component before taking the continuum limit and uses no lower on its original probability.

More generally write $s_\alpha=\|f-E_\alpha f\|_{2,\alpha}$ and $t_\alpha=\|f-E_\alpha f\|_{1,\alpha}$ on components indexed by $\alpha$, with probability measure $\lambda$. For raw norm at most one, (1) and Hölder give
$$
   \|1_{(0,y]}(-\ell\log R)Vf\|
       \le C y\left(y^\eta+
                      \left(\int t_\alpha^2\,d\lambda\right)^{\theta/2}\right)
                  \qquad (0<y\le1).                                  \tag{8}
$$
Indeed the squared mixed term integrates $s_\alpha^{2-2\theta} t_\alpha^{2\theta}$ and $\int s_\alpha^2\,d\lambda\le1$. Uniform component rarity suffices, for instance support on an event with conditional probability at most $p$ almost surely yields the factor $(4p)^{\theta/2}$. A small **mixture** probability alone does not bound this expression if the mark can be large on entire exceptional components. For a probability-space control put a centered sign divided by $\sqrt p$ on components of total mass $p$ and zero elsewhere. Its first norm is $\sqrt p$ but $\int t_\alpha^2\,d\lambda=1$. No Wilson realization is asserted.

**Decision.** Retire rare concentration or independent replication as a way to hide a critical local coefficient from all bounded measurements under these hypotheses. Probe weaker spectral weights and directions requiring growing spatial support separately. In particular continue [HL268](hell268.md) on the full circle, where the local invariant estimate is not an input. This result neither establishes the compact premise for unselected Wilson laws nor rules out subcritical gapless weight. The complete matched construction, unconditional unique vacuum and physical lower edge remain open.

## 6. Source transfer and limits

Continued the [saved OpenAI readings](reading-openai.md) and [separate Alpöge record](reading-alpoge.md). The following primary passages use the [links and revisions in the previous record](sources266.md#2-what-transferred-from-the-two-source-lines).

* OpenAI math d8a83e95f2784780115951f4e26343f0de305676. Euclidean intro.tex 51–108 distinguishes one common label at half the perimeter from independent labels at full perimeter. Arithmetic main.tex 2030–2148 assumes a modular spectral flat in the two-error theorem and tests all fixed pairs by growing numbers of wires, including the selector in the enlargement and paying every extra flux. Adelic main.tex 383–459 uses weighted local losses of one nonzero number-field tensor, subtracting a nonnegative global term from a height, with the extra half parameter in the infinite-place direct sum. Simultaneous main.tex 943–1040 halves the off-diagonal coefficient using opposite improved corners after enlargements, taking a power limit each time. The first-order conclusion uses perspective convexity and the common scale-one law before monotone convergence. Dedekind main.tex 6120–6224 uses matched dummy cancellation, one characteristic-zero sector at all places before differentiation, then $k\log(eD/k)\le Rk+D e^{-R}$ to retain both the new-sensor price and the old contribution.
* In (4) one high terminal value forces a lower at **every earlier scale for the very same mark**. A fresh exceptional direction at each scale would invalidate the bound by total oscillation. In (2) one band vector distributes squared norm at most one across the one-factor inputs. A separate optimum on every factor would cost the number of copies. In (6) the sum of the independent fourth moments also retains all pair contributions. Neither an integral height bound for Wilson amplitudes nor a modular gain is assumed.
* Separately Levent Alpöge's [November outline](https://alpo.ge/remark.pdf#page=4), pp. 1,4, items 8–10, 12 and 14–16, seeks multiplicity via a square-root length sequence of theta lifts between definite unitary groups. It prices norms and level against divisibility, with a Bessel period independent of the character by a seesaw and further integral averaging across characters. A common spectral interval in (2) survives all replicas. Division by the conditional success is still charged. There is no Wilson divisibility input.
* The distinct December Alpöge–Anonymous–Claude source inventory and project-zeros report at MIT were consulted separately. Lean readings use the unofficial Deicyde mirror e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92, without original archive comparison or Lean replay. In Arithmetic/project-zeros/src/P, M40988 lines 1–32 defines the fourth-power taper. M29208 lines 15–75 uses nonnegative shares summing to at most one, with a finite prime-set formulation and a displaced version. M56340 lines 18–95 assumes a Galois field and five inputs to obtain the square-scale estimate with a logarithmic power divided by the root parameter. M62381 lines 107–183 pays that power with positive slack $1/2-\delta$ while controlling the rounding of the square scale. M98999 lines 78–146 uses positivity for an enlargement and separately charges the displacement. In (5) the iteration stops before the first-norm price erases the power. In (6) the strict slack $2<q<4$ is spent on the tail and the truncated moment respectively. These are Wilson derivations, with no implication from a number-theory claim.
