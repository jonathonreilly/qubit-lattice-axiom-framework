# Relative abstention and repeated tests on the same Wilson field (AT234)

28 December 2026 UTC. Working argument on the supplied ordinary isotropic four-dimensional pure SU(2) law. Assume [AP233 §§1–3](pins233.md), including the component inheritance in §1, [MT200](match200.md) and [SH229](shell229.md) on the **same unselected all-family buffered completion**. The heat input for AP233 (2) is unnecessary. No gap, independence of translates, prior lower mass, finite number of phases or boundedness of the original generators is presupposed.

## 1. An actual prior with an option to abstain

Keep AP233's probability Haar, face cost $\beta(1-\operatorname{Tr}U_p/2)$ and $\beta_m\asymp\log m$. On each spatial cylinder take stationary time with both half weights, temporal links integrated, transition normalized by $\lambda_0^{-h}\psi(y)/\psi(x)$ at length $h$, then the spatial limit at fixed cutoff. Use radius $r=\lceil Km\rceil$, integer $K\ge4$. Given the actual list $U$ of $l^3$ pins at pitch $8r$, $l=\lceil m\rceil$, set $q_U=l^{-3}\sum_z p_{u_z}$. Each filling at radius $2r$ uses its own partition function. Write $\rho$ for the list law, $\pi=E q_U$ for the inner record law. No product prior on the pins is used.

For fixed $0<\delta\le 1/2$ take disjoint measurable sets $S,T$ of lists, $0<s=\rho(S)\le t=\rho(T)$, $1-s-t\le\delta s$. Write $q_S,q_T$ for the respective conditional means. Test
$$
 \Psi_{m,K}=\inf_{S,T}\frac1s\int\min(s\,dq_S,t\,dq_T),\qquad
 \Psi_K=\lim_\omega \Psi_{m,K}.                                    \tag{1}
$$
Use one for an empty infimum. The numerator is the minimum of
$E[1_S q_U(B^c)+1_T q_U(B)]$ over inner events $B$. One can use the measured graph (5) of AP233 on the **retained** lists instead. Its normalized cut equals
$(s+t)\int q_S q_T/(s q_S+t q_T)$ in common densities, with integration against the reference measure. It lies between half and twice the displayed loss for this pair, because $xy/(x+y)$ is between $\min(x,y)/2$ and $\min(x,y)$. The denominator in this version changes on deletion. Using the original posterior would allow paths through the undecided lists.

On this order of limits,
$$
 \begin{array}{ll}
 \Psi_K=1\ \text{for all }K & \text{if the vacuum is simple},\\
 \Psi_K\le C_\delta K^{-2} & \text{if there is an extra invariant},\\
 \Psi_K\le C_\delta e^{-c_\delta K}
 & \text{if there is an extra invariant and }g_+>0 .
 \end{array}                                                       \tag{2}
$$
Here $g_+$ is the lower physical energy off the full kernel in AP233 (4), including $+\infty$ for empty complement. Constants may depend on the witness, the edge in the last line and $\delta$. Thus when pursuing both claims one can first bound $b_J$ of AP233 by $e^{-aJ^2}$ on an unbounded subsequence for some $a>0$. It then suffices that $\liminf_K K^{-1}\log(1/\Psi_K)=0$. Without any edge premise, unbounded $K^2\Psi_K$ suffices. Positivity of $b_J$ for at least one $J$ must still be tested.

For the first assertion write $x=\pi(B)$ and $s_{m,K}$ for the centered norm in AP233 (3). If the loss at $B$ is at most $s$ then $x\le(2+\delta)s$. The two covariances of $q_U(B)$ with $1_S,1_T$ are each at most $C_\delta s\sqrt{s_{m,K}}$ in absolute value, since $1-t\le(1+\delta)s$ and $\operatorname{Var}(q_U(B))\le s_{m,K}x(1-x)$. Thus the loss is at least $s(1-x)+tx-C_\delta s\sqrt{s_{m,K}}$. Take the infimum and AP233 (4). The opposite inequality uses $B=\varnothing$.

## 2. Converting component errors into a test of the observed list

Write $\gamma$ for the ergodic component of the field at each cutoff. Fix a small $\eta>0$ with $100\eta<\delta$. By [RA231 (5)–(6)](rare231.md) or its proof, an additional invariant gives, for a sufficiently large **fixed** initial physical radius $R_0$, an invariant event $H$ of probability $0<p\le1/2$ and a local event $B_0$ there with
$$
       P(B_0\triangle H)\le\eta^2 p.                              \tag{3}
$$
The sets and $p$ may depend on $m$ throughout an $\omega$-large set. The failure bit in RA231 costs $o(p)$ there. One can also apply the median and level argument in AP233 (6) directly to the positive Markov compression $Q$ on the initial cube. If $1_B$ has normalized loss $\epsilon$, $u=P(B\mid\gamma)$ has $E u(1-u)\le\epsilon P(B)(1-P(B))$. Taking $H=\{u\ge1/2\}$ costs at most $2E u(1-u)$, and one can complement both events. Local events may be taken gauge invariant by conditional averaging and thresholding with at most a factor two on the error.

For a later inner event $B$ let $e_\gamma=P_\gamma(B\triangle H)$. Suppose a good set of components has complement of mass at most $2\eta p$ and on it
$$
 e_\gamma\le a,\qquad E[1_{\rm good}e_\gamma]\le A p a,\qquad 0<a<1/8 .   \tag{4}
$$
Here and below bounds with a fixed strict slack are required only on $\omega$-large sets at each fixed stage. If $P(B)=O_K(p)$ then by the proof of AP233 (1)
$$
 E|q_U(B)-P_\gamma(B)|^2\le C l^{-2}P(B)=o_\omega(p).              \tag{5}
$$
The component on the left belongs to the very field providing the pins. Take $S=\{q_U(B)\ge 1-2a\}$ and $T=\{q_U(B)\le2a\}$. Outside mass $o_\omega(p)$ every good component reading goes to its intended set, by (5). Both sets therefore have mass at least $(1-2\eta-o_\omega(1))p$, and the deleted mass is at most $(2\eta+o_\omega(1))p$. On good components the expected error in the intended assignment is bounded by $A p a$, since $E(q_U(B)\mid\gamma)=P_\gamma(B)$ by DLR. On bad components entering either set the error is at most $2a$ per list. Interchange the sets and complement $B$ if needed. This proves $\Psi_K\le C(A+1)a$ with the original prior in (1).

For the second line of (2), discard components with $P_\gamma(B_0\triangle H)>\eta$ at cost at most $\eta p$. Take the majority of copies of $B_0$ translated on a three-dimensional grid of side comparable to $K/R_0$ at fixed separated pitch inside the new cube. In each component the variance of the average is at most
$C(R_0/K)^2\operatorname{Var}_\gamma(1_{B_0})$
by the summation in AP233 (1) on the ergodic law. On good components the mean is at least $1/2-\eta$ away from the threshold. Chebyshev gives $e_\gamma\le C(R_0/K)^2P_\gamma(B_0\triangle H)$ there. This gives (4), $P(B)=O(p)$ and the second line.

## 3. Exponential amplification from an edge above all invariant states

Fix $0<g<g_+$. For local events $C,D$ in fixed physical boxes separated by a physical gap at least $L>0$ in some coordinate, with $\operatorname{Var}(1_C),\operatorname{Var}(1_D)\le M p$, one has
$$
 \lim_\omega p^{-1} E_\gamma|\operatorname{Cov}_\gamma(1_C,1_D)|
                    \le M e^{-gL}.                               \tag{6}
$$
Reflect at the middle of the gap (round inward by at most two steps). On each ergodic component, reflected Cauchy after subtracting the component means bounds the absolute covariance by the geometric mean of the two nonnegative reflected returns with the corresponding constant removed. Use component reflection inheritance from AP233 §1. If gauge averaging is needed, perform it separately on the two separated supports, including their reflected copies, using component DLR. For varying gaps monotonicity permits the fixed comparison gap rounded down with at most two additional steps of loss. Averaging and Cauchy give the geometric mean of the **integrated** returns. Each is the ordinary reflected return minus the squared invariant norm on the unselected law. Center by the full mean and divide the mark by $\sqrt p$ before passage. These are bounded raw families, with no bound on $1/p$. Translate to the future in the chosen coordinate. By MT200 and the all-family reconstruction, after an arbitrarily small fixed positive buffer the off-invariant norm squared is at most $M$, and the remaining evolution is bounded by $e^{-g(L-2\,\mathrm{buffer})}$. Send the buffer to zero. The estimate uses the same-law coordinate swaps. It requires no individual gap on the components and would not follow just from a gap on selected observables.

Choose five distinct corners of a $2\times2\times2$ spatial array at equal time. At stage $j$ put one translated copy of the current cube of radius $R_j$ at each corner, leaving gaps at least $L_j=D3^j$ in each separating coordinate. Let $B_{j+1}$ be the majority of the five translated $B_j$. Rounding in lattice units fits in $R_{j+1}=2R_j+L_j+4$ in physical units for large $m$. Thus $R_j\le C3^j$, and $P(B_j)\le 5^j P(B_0)\le 2\cdot 5^j p$.

Write $e_j(\gamma)=P_\gamma(B_j\triangle H)$. There exist nonnegative $Y_j(\gamma)$ satisfying
$$
 e_{j+1}\le10 e_j^3+Y_j,\qquad
 \lim_\omega E Y_j/p\le C 5^j e^{-gD3^j}.                          \tag{7}
$$
Indeed take a union bound over the ten triples of mistakes. In a triple some coordinate separates a singleton from a pair. Split off that singleton at this gap, then split the pair in a separating coordinate. Conditional on the component, the three single error probabilities agree by stationarity. Each splitting costs at most the absolute conditional covariance. Bound both possibilities for $H$ by summing these costs for the positive events and for their complements. A product of at most two positive indicators has variance at most $P(B_j)$, and the product of their complements has variance at most $2P(B_j)$ by the union bound. Apply (6) to each split. The common component is essential. Cubing an unconditional error would cost the wrong amount on a rare label.

Set $a_j=\eta\exp(1-3^j)$, so $10 a_j^3\le a_{j+1}/2$. Choose $D$ large enough that $C5^j e^{-gD3^j}\le \eta 2^{-j-5}a_{j+1}$ for every $j$. Initially discard $e_0>a_0$. Before step $j+1$, also discard $Y_j>a_{j+1}/2$. Markov and (7) cost at most $2\eta p$ in total at each fixed final stage on an $\omega$-large set. On the surviving components $e_j\le a_j$ by induction. The integrated error over survivors is at most $p a_j$, since the cubic term costs at most $10 a_j^2$ times the preceding integrated error, and (7) costs at most $p a_{j+1}/2$. Use (4)–(5) at the last stage fitting inside radius $K$, with $3^j\ge cK$ for large $K$. All induction steps are finite before the cutoff limit. This proves the last line of (2).

Both sides of $H$ have surviving components. Their stationary DLR laws differ on $B$ in probability by at least $1-2a$. Hence [VP232 (4)](vacuum232.md) improves to $1-O(K^{-2})$ and to $1-O(e^{-cK})$ with positive edge, also for its finite pressure bound with the same boundary error. No exchange of the two limits in VP232 (2) is used.

## 4. No abstention in the finite-dimensional case

For this section choose $0<\eta<1/1000$ independently of $\delta$. If the full kernel has finite dimension $d\ge2$, the last two upper bounds of (2) hold even for $\delta=0$, and for the actual complementary cut $\Phi_K=\lim_\omega\Phi$ of AP233 (5), which differs by at most a factor two. Here is a way of retaining rare atoms that disappear in an ordinary weak limit.

In the Hilbert ultraproduct of the raw invariant $L^2$ spaces, take the closed span $V$ of all $\Pi f$ for raw-bounded families of fixed physical support. This is isometric to the Hamiltonian kernel. Indeed translating a generator to the future and buffering preserves its invariant Gram matrix by MT200, and the projected buffered generators span densely by totality. Gauge averaging preserves each invariant projection by the exterior property. The space $V$ is closed under $u\mapsto(u-t_m)_+$ for **arbitrary** nonnegative thresholds. For $u=\Pi f$, spatial averaging over a fixed grid of side $L$ approximates $u$ in raw norm within $O(1/L)$ by AP233's covariance bound. Apply the contraction to the average, then project. Let $L$ grow and use norm closure also for general $u$. This proves the assertion without adding invariant multipliers to the original test space.

For clarity, a finite-dimensional such space has a disjoint positive unit basis. Take a family of mutually disjoint positive units of maximum cardinality (pointwise minima zero in the ultraproduct). A positive member $v$ dominated by any one $u$ is proportional to it. Otherwise for some scalar $c$ the two parts of $v-cu$ are both nonzero and disjoint, contradicting maximum cardinality by replacing $u$ with the two normalized parts. Indeed the two closed intervals of $c$ giving the two possible orders cannot cover the real line unless there is equality at some $c$. For any positive $w$, the increasing sequence $w\wedge n u$ consists of bounded multiples of $u$, with limit $a u\le w$. The residual has zero minimum with $u$, since $a u+(w-a u)\wedge u\le w\wedge (a+1)u$. Subtracting these components for the disjoint family leaves zero by maximality. Taking positive and negative parts proves spanning.

Represent each basis element by nonnegative invariant units $u_{i,m}$. At each cutoff choose $t_m>0$ with $\langle u_{i,m},(u_{i,m}-t_m)_+\rangle=1/2$ by continuity. The clipped element in $V$ is dominated by the atom, hence equals half that atom. Consequently
$$
       \|u_{i,m}-2t_m1_{\{u_{i,m}>t_m\}}\|_2=o_\omega(1).
$$
On overlaps of the resulting weighted indicators keep just the largest value, breaking ties arbitrarily. The discarded squared norm is bounded by the sum of pairwise squared minima, tending to zero. Renormalize. The leftover has probability $o_\omega(1)$ since $1\in V$, so assigning it to the largest mass changes its normalized vector by $o_\omega(1)$ since the largest mass stays bounded below. We now have invariant partitions $H_i$ with normalized indicators forming the basis. Let $H$ be the smallest atom, of mass $p$. Reorder along $\omega$ once, since $d$ is fixed. Local raw approximation of $1_H/\sqrt p$ by the same averaging argument and thresholding at $1/(2\sqrt p)$ gives (3).

For any later local event with $P(B_j)=O_j(p)$ its invariant prediction divided by $\sqrt p$ belongs to $V$. Thus, with $\bar e_j=E[e_j\mid (H_i)_i]$, one has $E(e_j-\bar e_j)^2=o_\omega(p)$, including for the complement on $H$. Put $z_j=\lim_\omega E e_j/p$. Since all atoms have mass at least $p$, $\bar e_j\le E e_j/p$ everywhere. Expanding the cube about its conditional mean with remainder bounded by three times the squared error gives
$$
 \lim_\omega E e_j^3/p\le z_j^3.
$$
Hence (7) yields $z_{j+1}\le10 z_j^3+C5^j e^{-gD3^j}$ without discards. This gives the exponential bound. For the polynomial bound use $j=0$. The set $e_0>\eta$ now has mass $o_\omega(p)$ by the squared error estimate and $\bar e_0\le\eta^2$; on its complement the grid argument of §2 applies. In either case $E e_\gamma\le p(O(a)+o_\omega(1))$. Predict $H$ from the list by $q_U(B)\ge1/2$ with no deletion. The list decision errs on at most $2E e_\gamma$ of the joint law of component and list. Drawing the inner record from $q_U$ gives inner decision error $E e_\gamma$ on that same coupling. The two decisions disagree with probability at most $3E e_\gamma$, and both list classes have probability at least $p-2E e_\gamma$. This proves the complementary claim.

## 5. What multiplicity can cost without abstention

For arbitrary multiplicity and an extra invariant, even without (1),
$$
 1-s_K\le C K^{-4}\left(1+\sum_{4\le J\le C\sqrt K}J^7 b_J\right).    \tag{8}
$$
Average one raw family of fixed physical size and nonzero limiting centered invariant weight over a **four-dimensional** grid of side comparable to $K$, separated at a fixed pitch larger than twice its diameter. At distance $h$ in grid units there are $O(h^3)$ neighbors. For large $h$ use reflected Cauchy in a maximizing coordinate after subtracting the invariant projection. Each diagonal return is bounded in the limit by $b_{J_h}$ times the squared raw norm by AP233 (3)–(4), choosing $J_h=\lfloor c\sqrt h\rfloor$ with $c$ small enough that the prescribed gap fits, and using positivity and monotonicity of the off-kernel transfer. The fixed mark fits inside the larger cube, shifted to its near face. The bounded small distances cost a constant. Grouping by $J_h$ gives (8) by the same variance and normalization as AP233 (4). Therefore $\Phi_K=O(K^{-2})$ if $\sum J^7 b_J<\infty$, which holds for a positive edge.

There is a multiplicity diagnostic when the finite-dimensional conclusion fails to explain a cut. For any integer $k\ge2$, write $\lambda_k=1-s^{(k-1)}_{m,K}$, so $\lambda_2=1-s_{m,K}$. The measured graph satisfies
$$
                \Phi\sqrt{\lambda_k}\le C k\lambda_2 .             \tag{9}
$$
This is the level argument of Tsz Chiu Kwok, Lap Chi Lau, Yin Tat Lee, Shayan Oveis Gharan and Luca Trevisan, [§3.1, Lemma 3.1 and Proposition 3.2](https://arxiv.org/pdf/1301.5584#page=13), extended here to this probability kernel. For completeness assume $\lambda_k>0$. Use a nonnegative bounded unit $f$ supported on at most half the mass of the lists with Dirichlet energy $E$ arbitrarily close to or below $\lambda_2$, by truncating before the median split of AP233 (6). Starting at zero cut the range of $f$ into at most $2k$ intervals, stopping each when the integral of squared distance to its nearer endpoint within it reaches $4E/(k\lambda_k)$, or at the maximum. This varies continuously even at atoms. If $2k$ full intervals are reached, the disjoint tent functions given by these distances, zero outside their respective intervals, have summed energy at most $E$. Indeed for two different intervals the endpoint distances sum to at most the distance between the two values. At least $k$ tents have Rayleigh quotient at most $\lambda_k/4$. Their span has quotient at most $\lambda_k/2$ since at most two terms contribute on an edge, contradicting min–max. The case $E=0$ follows by positive-energy approximation or a zero-flow cut.

Write $d(t)$ for distance to the resulting thresholds. Then $\|d(f)\|^2\le8E/\lambda_k$. Integrate $d$ from zero to $f$ to get $h\ge f^2/(8k)$ by summing areas of full or partial tents and Cauchy. On a stationary edge $(U,W)$ the absolute increment of $h$ is at most
$|\Delta f|(d(f(U))+d(f(W))+|\Delta f|)/2$
by the Lipschitz property. Coarea on $h$ gives $\Phi E_\rho h\le E_{U,W}|\Delta h|$ since every level has mass at most half. Cauchy yields (9). No selected list or finite approximation is involved. Along the cutoff limit (9) and (8) force $1-s_K^{(k-1)}\le C k^2/(K^8\Phi_K^2)$ when $\sum J^7b_J<\infty$ and $\Phi_K>0$. The unconditional version has $K^4$ in place of $K^8$ by AP233. Thus an unexpectedly large complementary cut in the presence of an extra invariant requires many high eigenvalues, visible separately by AP233 (8).

## 6. Finite sampling without enumerating the population cuts

Here is a related test that requires only sampled pin lists and integration. It does not estimate every cut. For $0<\theta\le1/16$ and $0<c<1$, put
$$
 F(c)=\sup_{0<\pi(B)\le c}
   \frac{E [1-(1-q_U(B))/\theta]_+}{\pi(B)}.                        \tag{10}
$$
At $c=7/8$ this is at most $256s_{m,K}$ by the variance bound in §1. At $c=5/8$ it is at least $1/2$ in the cutoff limit for all large $K$ if the vacuum is not simple and $K^2\theta\to\infty$. The same holds for $\theta=e^{-\sqrt K}$ at large $K$ with positive edge. Indeed (4) gives $\pi(B)\le p(1+2\eta+A a)$ and §2 gives mass at least $(1-2\eta-o_\omega(1))p$ with $q_U(B)\ge1-2a$. Use $a/\theta\to0$. This is a comparison of the two hypotheses at their own limits.

Take $M$ from AP233 (7), so $q_u\le M\pi$ for every list. In (10) replace the expectation and $\pi$ by one independent empirical average over $N$ lists and the resulting mixture $\bar q$. Take the median of odd independent batches. With
$$
 N=\lceil C M^2/(\theta^2\epsilon^2)\rceil,\qquad
 O(\log(2/\zeta))\text{ batches},\qquad 0<\epsilon,\zeta<1/32,
$$
the median $\widehat F(3/4)$ lies between $F(5/8)-\epsilon$ and $F(7/8)+\epsilon$ with probability at least $1-\zeta$.

Here are details to handle moving rare sets. Write $v_i=dq_{U_i}/d\pi$, with $\|v_i\|_2^2\le M$. For either the identity function $h$ or the hinge in (10), and $0<b\le1$, the expected supremum of the absolute empirical error for $h(q_U(B))$, $\pi(B)\le b$, is at most $C\theta^{-1}\sqrt{bM/N}$. Indeed replace the population term by the expectation over independent fresh lists, insert independent signs by interchanging pairs and use the triangle inequality. On signed suprema replacing one coordinate $h(x)$ by $x/\theta$ only increases the sign average. Combine the two suprema for the two signs into a supremum over a pair and bound their difference by $|x-y|/\theta$, interchanging the pair if necessary. Apply the argument for either sign of $h$ separately to bound the absolute supremum, using the empty set for zero. The resulting linear bound follows from $\|1_B\|_2\le\sqrt b$ and $E\|\sum_i\pm v_i\|_2^2\le NM$. For measurability one may enlarge to the separable $L^2(\pi)$ ball of radius $\sqrt b$ for this argument, extending the hinge to the real line.

Any set yielding a positive numerator, empirical or population, has $\pi(B)\ge(1-\theta)/M$. On dyadic shells $b/2<\pi(B)\le b$ down to this scale the sum of the expected error bounds divided by $b/2$ is at most $C M/(\theta\sqrt N)$. Markov gives simultaneous errors at most $\epsilon\pi(B)/8$ for both expectations with probability at least $7/8$ by enlarging the absolute constant. Since $0\le h(x)\le x$ for the hinge on $[0,1]$, these relative bounds give both stated comparisons including the moving denominator and the two cap margins. Independent repetition gives the median assertion.

A finite implementation enumerates subsets $I$ of batch indices, because a sum of positive parts maximizes the corresponding partial sum. For fixed $I$ and empirical mass $v\le3/4$, take the top $v$ fraction under $\bar q$ of the likelihood ratio $\sum_{i\in I}q_i/(N\bar q)$, splitting a tie if needed. Replacing lower values by higher increases the integral. Optimize the resulting one-variable ratio after subtracting $(1-\theta)|I|/N$ from the integral and dividing by $\theta v$. The Wilson marginal is nonatomic. The bound concerns exact draws and exact integrations, with log draw count $o(m^3)$ for fixed $K,\theta$ and inverse polynomial tolerances. It supplies no efficient optimization, no finite-side convergence rate and no sampler for the actual infinite-volume prior.

## 7. Adverse controls, source comparisons and decision

* On an even cycle of $n$ labels with uniform prior let $q_i$ be uniform on $i,i+1$, mixed with uniform leakage $u=e^{-n}$. The posterior has nonconstant eigenvalues $(1-u)^2\cos^2(\pi j/n)$ and $\Phi=(1-u)^2 2/n+1-(1-u)^2$ by counting boundary edges. Remove two opposite boundary labels and keep the two equal arcs. Then (1) is at most $u$, exactly $u$ for that pair, with excluded fraction relative to the smaller class $2/(n/2-1)$. Thus exponentially small error after relative abstention need not imply exponentially small complementary flow for general channels. This is a posterior control only.
* Relative abstention matters. Give three lists weights $p,\sqrt p,1-p-\sqrt p$ and probabilities $1,p^{1/4},0$ of a binary record. Deleting the middle mass, vanishing in absolute terms, gives perfect classification. Yet the centered norm is $\operatorname{Var}(q_U(1))/(\pi(1)(1-\pi(1)))=O(p^{1/4})$. By §1 the relative test tends to one. In contrast a fully shared noiseless rare label makes the true loss zero.
* For conditionally independent errors of rate $x$ on a common component, five-fold majority has error $10x^3-15x^4+6x^5$. Mixing rates before cubing fails at small mixture weights. Perfectly correlated errors invalidate the product bound without (6). For an independent moving sign with persistence $e^{-\mu K^2}$, adjoining an observed static bit leaves $b_K$ unchanged and introduces a second invariant. The massless control $b_K=(1+K^2)^{-2}$ of SH229 §4 leaves (8) at order $K^{-2}$ and violates the edge hypothesis. No nonstatic conclusion follows from a static test.
* [Finite checks](tensor234.py) use one free Wilson link with all six incident squares, central staple sums $6,-2,0$ and prescribed prior $(.25,.70,.05)$ at $\beta=.7$. Abstain on the third. The two retained hypotheses give relative error $0.36604809$ and normalized harmonic overlap $0.36247545$. Retaining the old denominator gives $0.33923094$ in that comparison. Pooling unnormalized weights instead changes relative error to $0.24117707$. Integrate $2\sin^2\alpha/\pi$ in angle, splitting at each likelihood crossing. Gauss–Legendre orders 64 and 128 agree within $2\cdot10^{-11}$ after splitting the incorrect-pooling control at its own crossing. The initial unsplit control failed the tolerance. Numerical consistency only, no certified error or inference to the Wilson prior.

Compared GA30, MT200, SH229, RA231, VP232, BT232, AP233 and the live branch at 0d76e811. Main and open PR searches for Wilson maximal correlation and rare averages, gapped phase mixing, and posterior conductance yielded no matching argument in the displayed results. Literature search returned the higher-order comparison proved in the finite case by Kwok, Lau, Lee, Oveis Gharan and Trevisan. The primary proof in §3.1 uses equal-error intervals, disjoint tent functions and integrated distance to thresholds. Section 5 checked those steps directly in the required measure. Recent leads on cardinality and on higher-order cuts by Dror Drach, Tomer Berg, Or Ordentlich and Ofer Shayevitz [2608.16397](https://arxiv.org/abs/2608.16397), and Yunpeng Li [2609.35369](https://arxiv.org/abs/2609.35369), were visible as abstracts only here. No conclusion relies on them.

Reused the separate [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) records. In the original [OpenAI tree](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints), Euclidean intro.tex 58–121 distinguishes one common triangle index from three independent edge indices, and exhibits the square direct-sum defect. Arithmetic main.tex 430–510 deletes inconsistent assignments to expose identity blocks, bounds their lost dimension by squared error, then prices the divisible rows separately. Adelic main.tex 408–465 subtracts the product inequality to bound the sum of expected local losses. Simultaneous main.tex 949–1018 halves the off-diagonal coefficient using different bounds at the two opposite entries, taking the copy limit at each step. Here (6) controls an integrated absolute loss by two different diagonal returns, (7) keeps one common component and pays for discarded sets before selecting the survivors. Unlike independent-copy hypotheses, these five placements are on one field. [GA30](activation30.md) also shares one trajectory but charges a growing product to heat via displacement of singletons.

Separately read [Levent Alpöge's November outline](https://alpo.ge/remark.pdf), p. 3 note 4 and p. 4 items 8–10, 12, 14–16. Iterated theta lifts at square-root depth, normalization and divisibility, the common Bessel period and averaging across integral structures are distinct obligations. Here there are $5^j$ base readings at common scale $3^j$, and both the number of triples and the variance price enter (7). [Andrew Sutherland's December project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) concerns a different source set. In the [unofficial December mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) M62381 lines 36–115 checks the prime range and displacement through the ceiling of a square root. M98999 lines 40–120 splits a tail and charges the shifted argument separately under nonnegative weights. Here a conditional triple is split twice and each loss is charged before applying any threshold. No mirror comparison, Lean replay or arithmetic premise.

**Decision.** Test (1) with $\delta=1/4$ on actual lists or bound (10) strictly below $1/2$ uniformly at $\theta=e^{-\sqrt K}$ with the separate positive-edge bound. A deterministic pair or an absolute deletion budget misses the comparison. Without an edge use $\theta=K^{-3/2}$. The requisite Wilson upper in (10), the edge, nontriviality and a total matched interacting construction remain open. A gap only on a smaller matched subspace does not justify (6) for the events constructed here. Same-family exploratory derivation and hostile reading, no independent or formal verification.
