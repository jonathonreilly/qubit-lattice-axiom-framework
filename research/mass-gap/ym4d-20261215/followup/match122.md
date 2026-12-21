# MB122. Angular transport on a Wilson diamond

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, match122. Same-lineage working argument. The motion estimate and the optional comparison in §4 on the actual Wilson field are open. No empirical inputs, independent check or interacting identification.

Use the four-dimensional isotropic SU(2) Wilson action, probability Haar and plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$. Take an ordinary periodic four-cube with room for the tests or an infinite-volume Gibbs law. For continuum consequences take the volume-first phase and all reflection and infrared inputs of [MA63](match63.md), at the same coupling as any separate heat test. Use quaternion coordinates with standard Euclidean norm, real part equal to half trace and reversed links conjugated, including on nonunit fields.

## 1. A bounded reading and a failed alternative

On each leg with displacement $(n,n,n,\pm n)$ in space-time, take the uniform law on shortest paths. Write $Z_{xy}(W)$ for the mean of the ordered products of a link field $W$ over such a bridge, also for each shorter subbridge with inherited directions. Empty bridges give one. Put $P(z)=z/|z|$ off zero, $P(0)=0$. Use $n=m/16$ at large dyadic inverse spacing, choose $a$ at time $m/2$ with room inside the unit box of [CQ111 §2](calibrate111.md), and take
$$
 c_\pm=a+(n,n,n,\pm n),\qquad b=a+(2n,2n,2n,0),\qquad
 f(W)=\operatorname{Re}\big(T_+\overline{T_-}\big),\qquad
 T_\pm=P(Z_{a c_\pm}(W))P(Z_{c_\pm b}(W)).
$$
This is gauge invariant and bounded by one, including at cancellations. Use CQ111's small translation average $F$, no gate, and $D(W)=(\theta F(W))(\tau_{4m} F(W)-\tau_{8m} F(W))$. The actual reading $f(U)$ uses only original links. It requires neither a sampled auxiliary field nor a denominator from another law.

For two independent paths on one full leg let $X$ count common edges. Then for some $r>0$ uniformly in $n$,
$$
 E(1+r)^X\le C,\qquad
 \sum_{|J|=k} p_J^2=E\binom Xk\le C r^{-k},\qquad
 p_J=\Pr\{J\subset\gamma\}.                                      \tag{1}
$$
Indeed generate the path by independent uniform choices of the four allowed increments conditioned on exactly $n$ of each. On the first half its density relative to the unconditioned path is bounded by a constant. The largest multinomial atom at length $j$ is at balanced counts by moving one count from largest to smallest, hence comparable to $(1+j)^{-3/2}$ by Stirling. Use the ratio for the remaining $2n$ and total $4n$ steps. For two unconditioned paths, return probabilities of their difference are bounded by these summable maximal atoms. By the strong Markov property the number of visits to zero has a geometric tail. It bounds common edges in the first half. Reverse the second half and apply Cauchy to the two exponential moments, reducing $r$. Counting subsets proves (1). This uses four coordinates for each bridge, including time.

On either Wilson law, for each full leg
$$
 E|Z_{xy}(U)|^2\le C\exp[-c n/(1+\beta)].                         \tag{2}
$$
Expand on two paths. Among the $8n-2X$ edges used just once, greedily retain a fixed fraction sharing no plaquette, since each edge conflicts with at most 18 others. Given all remaining links the retained variables are independent with translated central densities proportional to $e^{h\cos\theta}$, $0\le h\le6\beta$. Their means have norm at most $1-c/(1+\beta)$ by the angular interval estimate of [TR121 §2](transport121.md) or by integrating $1-\cos\theta$ at $\theta\asymp(1+h)^{-1/2}$ against the normalized $\sin^2\theta$ weight. Replace the single occurrences by these means. Split at $X=2n$ and use (1). Thus even exponentially many paths cannot save the unnormalized version at $\beta=O(\log m)$. This conclusion also holds if just one whole leg in the bounded product is left unnormalized, by Cauchy. It says nothing about its angle.

**How small an angular denominator is necessary?** Replace $P$ by $P_\epsilon(z)=z/\max(\epsilon,|z|)$. If $n/(1+\beta)\to\infty$, every floor with $\log(1/\epsilon)=o(n/(1+\beta))$ still kills motion by (2), since $E|P_\epsilon(Z)|^2\le\epsilon^{-2}E|Z|^2$. In the other direction, for every fixed $0<\alpha<3$,
$$
        E|Z_{xy}(U)|^{-\alpha}
        \le [C_\alpha(1+\beta)^{\alpha/2}]^{4n}.                  \tag{2a}
$$
Indeed fix any first edge $e$ of positive bridge probability $p$ with head $z$ in traversal order. Then $Z_{xy}=p\,U_e Z_{zy}+W$ with neither $Z_{zy}$ nor $W$ using this geometric edge. The conditional density of its oriented variable against probability Haar is at most $C(1+\beta)^{3/2}$, by integrating the one-link weight on an angular cap of radius $(1+h)^{-1/2}$ around its maximum. Any radius-$r$ ball in quaternion space cuts the unit sphere in normalized area at most $C r^3$, by centering a doubled ball at a point of intersection. Integrating the minimum of one and $C(1+\beta)^{3/2}r^3$ against $\alpha r^{-1-\alpha}\,dr$ bounds the conditional inverse moment by $C_\alpha(1+\beta)^{\alpha/2}(p|Z_{zy}|)^{-\alpha}$. Induct from an empty leg to justify nonvanishing of each shorter mean. Iterating along one fixed path costs the inverse probability of that path to the power $\alpha$, at most $4^{4n\alpha}$, absorbed in the constant.

Thus the true angular reading is defined off a null set without the zero convention. A floor $\epsilon=\exp[-C n\log(2+\beta)]$ for a sufficiently large absolute $C$ changes each bounded pair expectation by $o(1)$, by (2a) at $\alpha=1$ and the union bound on a fixed pair before averaging. This also bounds the absolute precision sufficient to evaluate the reading. Path telescoping gives error at most $4n\delta$ for link changes of at most $\delta$ within the unit ball, and $P_\epsilon$ has Lipschitz constant at most $2/\epsilon$. The two floor bounds do not locate a sharp threshold.

## 2. Independent link innovations in the exact Wilson law

Use **all four starting corners per geometric face**, with strength $\kappa=\beta/4$ at each. From each corner write the two oriented two-step paths to its opposite as $A=uv$, $B=u'v'$. They may use reversed links. Each $A\cdot B$ is the same face half trace. In the original law, given $U$, draw independently by face and starting corner
$$
 Q=\sqrt\kappa(A+B)+G,\qquad
 R_{uv}=\sqrt\kappa\,u+Q\bar v+Y_{uv}
$$
and similarly $R_{u'v'}$ with the same $Q$. All $G,Y$ are independent standard real four-dimensional Gaussians. Denote the full auxiliary field $(Q,R)$ by $\mathcal A$. Multiplying the Wilson density by these Gaussian conditional densities cancels each $\kappa A\cdot B$ against the square of the first shift. The term $\sqrt\kappa\,Q\cdot(A+B)$ then cancels against the squares of the two second shifts. The entire link-dependent density is proportional to
$$
 \exp\Big(\sum_e H_e\cdot U_e\Big),\qquad
 H_e=\sum_{uv:\,u\text{ uses }e}[\sqrt\kappa R_{uv}]_u
             +\sum_{uv:\,v\text{ uses }e}[\overline{R_{uv}}Q]_v .
$$
Here $e$ is positively oriented, and the bracket conjugates its argument if the indicated occurrence traverses $e$ backwards. In a Gibbs law the same computation on any finite link set uses every touching face and conditions on the other links. The result no longer depends on those other links. Thus given $\mathcal A$ the links are independent. Write
$$
 L_e=E(U_e\mid\mathcal A)=\lambda(h_e)H_e/h_e,\quad
 h_e=|H_e|,\quad \lambda(h)=\frac{\int_0^\pi\cos t\,e^{h\cos t}\sin^2 t\,dt}
 {\int_0^\pi e^{h\cos t}\sin^2 t\,dt},\qquad
 d_e=1-|L_e|^2 .
$$
Use $L_e=0$ when $h_e=0$. The endpoint actions on $Q,R$ give gauge covariance. Since coordinate reflections simply permute the corners and oriented paths, the kernel from $U$ to $L$ commutes with reflections and translations in law. One chosen corner per face would not justify this step. In particular $Z_{xy}(L)=E(Z_{xy}(U)\mid\mathcal A)$, so (2) applies to $L$ too.

For each fixed $p>0$, all finite geometric edge sets $J$ and $\beta\ge1$,
$$
 E\left(\prod_{e\in J}d_e^p\ \middle|\ U\right)
                \le (C_p\beta^{-p})^{|J|}.                      \tag{3}
$$
To see this, first set the independent Gaussians to zero at fixed $U$. A first-edge contribution has dot with its link $\kappa(2+A\cdot B)\ge\kappa$, and a second-edge contribution has dot with its link $3\kappa(1+A\cdot B)\ge0$. Each of the six incident faces uses the edge first from both its endpoints, giving twelve first-edge contributions totaling at least $3\beta$ in this dot product. By the displayed shifts, noise of size at most $\epsilon\sqrt\beta$ in every incident Gaussian changes the sum by at most $C(\epsilon+\epsilon^2)\beta$. Hence $h_e\ge2\beta$ except with conditional probability at most $Ce^{-c\beta}$ uniformly in $U$. The integral defining $\lambda$ gives $0\le\lambda\le1$ by pairing opposite directions, and $1-\lambda(h)\le C/(1+h)$ by the same quadratic angular integration as in (2). This proves the one-edge moment at any fixed order. Color the face-conflict graph with at most 19 colors. Within each color the incident noise sets are independent given $U$. Hölder over colors at order 19 proves (3). The only independence here is conditional, in two different directions of the same joint law.

## 3. Exact price of normalizing a small amplitude

For a leg $x\to y$, sum over nonempty edge subsets $J$ on a possible path, ordered by progress. Let $\mathcal I(J)$ be the gaps from $x$ to the first tail, from each selected head to the next selected tail, and from the last head to $y$. Then
$$
 \begin{aligned}
 V_{xy}(\mathcal A)&=E(|Z_{xy}(U)-Z_{xy}(L)|^2\mid\mathcal A)\\
 &=\sum_{J\ne\varnothing}p_J^2
    \prod_{e\in J}d_e\prod_{ij\in\mathcal I(J)}|Z_{ij}(L)|^2 .       \tag{4}
 \end{aligned}
$$
Expand $U_e=L_e+\eta_e$ with independent centered innovations given $\mathcal A$, using conjugates in reverse directions. Conditional on containing $J$ a uniform path has independent uniform bridges in the gaps by counting concatenations. For each $J$ the term is therefore $p_J$ times the product of the corresponding gap means interleaved with the selected $\eta_e$ in path order. Two different subsets are orthogonal by integrating one innovation that occurs just once. Quaternion norm is multiplicative, proving (4) without commuting any factors. Equations (1),(3) imply $EV_{xy}\le C/\beta$ for sufficiently large $\beta$, uniformly in $n$. By (2) even an exponentially better absolute estimate can be useless for angles.

The relative price is
$$
 q_{xy}=\min(1,V_{xy}/|Z_{xy}(L)|^2),
$$
set to one at a zero denominator. By $|P(u)-P(v)|\le2\min(1,|u-v|/|v|)$ for $v\ne0$, the conditional squared angular error is at most $4q_{xy}$. Let $\bar q$ be the maximum of the expectations over all individual translated and reflected legs used in $D$. Use a single $\mathcal A$ throughout, evaluating reversed legs by conjugation. Telescope products of contractions and apply Cauchy and the translation average to get
$$
                    |E D(U)-E D(L)|\le32\sqrt{\bar q}.             \tag{5}
$$
Indeed each of two delay products has eight factors before averaging. Neither overlapping legs nor overlapping translates are treated as independent.

**Another actual Wilson reading removes the relative cost entirely.** Set $g(U)=E(f(L)\mid U)$ by the displayed Gaussian recipe. This is a real bounded gauge-invariant function only of the original links on faces touching the legs, still inside the unit testing box. Let $D_g(U)$ use the same smoothing, reflection and delays on $g$. Then
$$
                          E D_g(U)=E D(L).                        \tag{5a}
$$
Indeed on disjoint touching-face enlargements the generating noises are independent given $U$. Each individual term before translation averaging uses one reflected and one forward box with disjoint enlargements. Reflection equivariance of the four-corner kernel and the tower property give (5a) termwise. This does not identify the norm of a product of two overlapping observations by separate averaging.

**Exact Lipschitz representatives for arbitrary bounded readings.** Compare the conditional representative on a larger surface in [SW58 §2](swap58.md), which also treats unbounded inputs. Here the input is bounded and the enlargement is just one touching-face layer. In fact there is a separate smoothing that preserves the reflected vector exactly, including for $f(U)$ itself. Let $h$ be any local gauge-invariant reading with $|h|\le1$ on an edge set $I$. Let $I^+$ consist of all links of faces touching $I$. Draw $U'$ from the product law of §2 given $\mathcal A$, independently of $U$ conditional on $\mathcal A$, and put
$$
 Kh(U)=E[h(U')\mid U].
$$
This uses only $U|_{I^+}$ and preserves the bound and gauge invariance. Whenever $I^+$ is in the future and disjoint from its reflected image,
$$
 [Kh]=[h],\qquad
 |Kh(U)-Kh(\widetilde U)|\le C\sqrt{1+\beta}
      \left(\sum_{e\in I^+}|U_e-\widetilde U_e|^2\right)^{1/2}.     \tag{5b}
$$
The Lipschitz bound applies to $g$ of (5a) too. Constants are independent of the number of links. Use the reflected-vector statement where the reflection inputs hold. Its pair identities apply on either Wilson law.

Indeed $U'$ has the original law. Conditional on $U$, the two updated boxes are independent by disjointness of their generating noises and the independent link redraws. Equivariance then gives $E[(\theta Kh)Kh]=E[(\theta h)(U')h(U')]=E[(\theta h)h]$, with the usual conjugation in the reflected pairing. For the mixed term, $E[(\theta h)Kh]=E[(\theta h)(U)h(U')]$. Conditional on $\mathcal A$, $U,U'$ are independent copies and the original distinct links are independent too. Since $\theta I$ and $I$ are disjoint, the same expression equals $E[(\theta h)h]$. The other mixed term is identical by the same calculation. This proves the null difference. The argument also preserves arbitrary separated translated pair moments. Apply it to a whole bounded product before smoothing rather than to its overlapping factors separately.

For regularity compare the two conditional laws of the auxiliary variables on the touching faces given $U$ and $\widetilde U$. In the chain rule for relative entropy each Gaussian conditional contributes half the squared difference of its means, averaged under the first law. Write $\Delta_e=|U_e-\widetilde U_e|$. The $Q$ mean difference on face $p$ is at most $\sqrt\kappa\sum_{e\in p}\Delta_e$. At the same $Q$, the $R_{uv}$ mean difference is bounded by $\sqrt\kappa\,\Delta_u+|Q|\Delta_v$, and $E(|Q|^2\mid U)\le4+4\kappa$. Bounded incidence gives total relative entropy at most $C(1+\beta)\sum_{e\in I^+}\Delta_e^2$. Both $Kh$ and $g$ integrate a common bounded function of these auxiliary variables, so Pinsker gives (5b). The argument does not require differentiating the angle.

Consequently at polynomially bounded coupling, for a fixed physical support in four dimensions, $O(\log m)$ bits per original link suffice for $o(1)$ uniform input discretization error of these representatives, since a mesh of radius $\delta$ costs at most $C m^2\sqrt{1+\beta}\,\delta$. If desired one can gauge-average the discretized function without increasing that error. This is an input bound, with no bound on the work to integrate the conditional law or the size of a lookup table. It neither justifies inserting a large denominator floor in $f$ nor proves motion. In particular $Kf$ and $g$ in (5a) are different prescriptions.

## 4. Test on the Wilson law

On the same trajectory as the heat, try to prove
$$
                        \liminf E D(L)>0 .                         \tag{6}
$$
This is **open**, also at $\beta\asymp\log m$. By (5a) this one estimate would suffice for the bounded Wilson reading $g$. For the original unsupplemented angle $f(U)$ it would also suffice if $\bar q=o(1)$, which is separately open. For instance the latter follows if on events $B$ of probability $1-o(1)$ where $Z_{xy}(L)\ne0$, for every $k\ge1$ uniformly on the legs,
$$
 \sum_{|J|=k} p_J^2 E\!\left[1_B
 \left(\frac{\prod_{ij\in\mathcal I(J)}|Z_{ij}(L)|}{|Z_{xy}(L)|}\right)^4\right]
 \le C K_m^{4k},\qquad K_m=o(\sqrt\beta).                           \tag{7}
$$
Use Cauchy in the sum and probability jointly with (1),(3) at $p=2$. The cost on $B$ sums as $C\sum_{k\ge1}(C K_m^2/\beta)^k$. The complement costs only its probability. This retains the relative magnitudes of subbridges. In particular the loss of a common factor $\rho$ per edge with fixed $\rho>0$ costs only $\rho^{-k}$ inside the ratio.

There is no deterministic version from even very small local curvature. Let $L_e=\rho V_e$ for $0<\rho<1$, with unit links $V_e=1$ except on axis 2 where $V_e=\exp(\mathbf i\pi x_1/n)$, using coordinates relative to the initial vertex. All unit plaquette costs without the coupling in this box are $O(n^{-2})$. Delete steps in axes 3 and 4. The remaining word is uniform on $n$ ones and $n$ twos. The product phase counts pairs in which a one precedes a two, in units $\pi/n$. Moving the first letter to the end changes the count by $\pm n$, so the bridge mean is exactly zero by the bijection. Yet (4) is positive, already from a whole path selected as $J$. These backgrounds are in finite-set support of the auxiliary mean fields. At $\beta>0$ choose all relevant $Q=0$ and prescribe $H_e$ independently via one first-edge $R$ per edge, using continuity and the range of $\lambda$. Every open neighborhood has positive conditional Gaussian probability given $U$. This defeats a uniform estimate, leaving the integrated question. No typicality is inferred from support.

By (5a), (6) would give a bounded gauge-invariant moving reading with simple vacuum on the buffered completion under [MA63 §4](match63.md). This criterion does not prove the running, non-Gaussian interactions, continuum rotation symmetry, totality of that completion or either physical heat estimate.

## 5. A control with a moving angle and a disappearing amplitude

This comparison is **not a Wilson law**. It tests whether normalizing first can change the motion verdict at logarithmic coupling. Take a continuous centered stationary real Gaussian process $A(t)$ with covariance $C(t)=\sum_j w_j e^{-g_j|t|}$, $0<g_j\le1$, $w_j>0$, $\sum w_j=1$. For example, use independent stationary Ornstein–Uhlenbeck coordinates with coefficients $\sqrt{w_j}$. Gaussian fourth moments of increments are $O(|t-s|^2)$, giving a continuous version. Give positive axis-1 links at time $t$ the background $\exp(\mathbf i A(t)/m)$, others one. Multiply each link on the right by an independent unit quaternion with scalar mean $\rho=1-1/\beta$ for $\beta\to\infty$, for example $\rho+\sqrt{1-\rho^2}\,I$ with $I$ uniform on the six signed imaginary basis units. One may gauge-randomize the entire sample. Apply the gauge-invariant reading directly.

For a full leg the conditional mean given $A$ is $\rho^{4n}$ times the background bridge mean. Furthermore
$$
 E\big[|\rho^{-4n}Z(U)-Z(\text{background})|^2\mid A\big]
       \le E_{\rm paths}\rho^{-2X}-1=O(1/\beta).
$$
This follows from the expansion (4) applied conditionally on $A$ with $d_e=1-\rho^2$, and (1). It does not need independence between different legs. At logarithmic coupling the radial factor goes to zero. On each leg the background product tends in path mean to parallel transport along its straight segment. Indeed the count of each letter at a fixed fractional step has hypergeometric variance $O(n)$. Chebyshev on a fixed finite mesh and monotonicity between mesh points give uniform convergence in probability of scaled cumulative counts to the linear profiles as the mesh is refined. Integrate the continuous time profile against the increasing axis-1 count, using step functions to approximate the integrand. This works uniformly on compact shifts for each continuous sample.

Thus the unsmoothed angular reading at center time $t$ tends in mean square to $\cos B(t)$, where $a_0=1/16$ and
$$
 B(t)=2\int_{-a_0}^{a_0}\operatorname{sgn}(u)\,A(t+u)\,du.
$$
Reflection reverses the sign of the integral, which leaves the cosine unchanged. The mean square convergence passes to the translation average. For $s>2a_0$,
$$
 \operatorname{Cov}(B(0),B(s))=-\sum_j w_j e^{-g_js}
       \left(2\int_{-a_0}^{a_0}\operatorname{sgn}(u)e^{g_j u}\,du\right)^2.
$$
Its magnitude strictly decreases. The Gaussian pair formula gives the cosine covariance as $e^{-\operatorname{Var}B(0)}(\cosh(\operatorname{Cov}(B(0),B(s)))-1)$, also strictly decreasing. Hence the two-delay difference is strictly positive after averaging, since each pair of centers has separation larger by four at the second delay. By contrast the unnormalized reading vanishes in second norm at logarithmic running.

A single $g_1=1$ gives a gapped time process. The stationary one-coordinate transition sends $e^{zx-z^2/2}$ to $e^{z e^{-s}x-z^2e^{-2s}/2}$, diagonalizing on the dense Hermite polynomials. Taking $g_j=w_j=2^{-j}$ for $j\ge1$ gives a gapless comparison even on this reading. The positive square term of the cosh series includes rates $2g_j\downarrow0$, all with nonzero coefficients after averaging. These controls do not have the full Wilson reflection and spatial structure. An independent hidden static sign preserves every displayed visible moment but adds a second vacuum on an enlarged space. An independent rate $S^{-2}$ with $S\to\infty$ gives a vanishing gap instead. Thus a moving angular mark cannot replace either the hypotheses giving simplicity or a proof of totality.

## 6. Sources and verification scope

* Hélvio Vairinhos and Philippe de Forcrand, [Lattice gauge theory without link variables, (10)–(12), (15)–(21)](https://arxiv.org/pdf/1409.8442#page=2), use diagonal and folded complex matrix Gaussians for the Wilson plaquette. Their (28)–(30) use the effective link for a non-self-intersecting loop. Section 2 above derives the real four-coordinate version directly and averages the action over the four corners to preserve reflection equivariance. The nonlinearity $P$ precludes replacement of its argument by a conditional mean without an error estimate.
* Emmanuel Abbe, Laurent Massoulié, Andrea Montanari, Allan Sly and Nikhil Srivastava, [Group synchronization on grids, (2.1), Lemma 6.1, (6.2)–(6.3) and the calculation on pp. 242–243](https://ems.press/content/serial-article-files/28936#page=16), use conditionally independent observations with a common scalar times a flat group difference as their mean. Their path method uses exponential intersection tails, crediting Itai Benjamini, Robin Pemantle and Yuval Peres for the three-dimensional construction. Curved link means do not obey the step canceling all unshared means after a change of frame. Equations (1),(4) supply the four-dimensional bridge estimate and preserve the gap transports in that step.
* Main and open PR searches for “Lipschitz Wilson representative”, “Wilson conditional expectation reflected heatbath”, “Vairinhos”, “Hubbard-Stratonovich Wilson”, “synchronization Wilson”, “many paths holonomy”, “bridge Wilson directed” and “synchronization gauge lattice” found no matching estimate. This is a search record. Compared [TR121](transport121.md), [QT121](quarter121.md), [PG121](gate121.md) and [round 121](sources121-slow.md) at 15ad898db04077216eb4ff39c87a805f7d06cb6d. Neither published method nor (1)–(5) gives (6).

[Finite self-check](match122.py) ran under Python 3.12.16. All 4,096 choices of four signed quaternion basis units obeyed the one-corner density identity at $\kappa=4$ and the selected noncommuting auxiliary values. Reversing the second-edge product broke 3,712 cases. On the 24 shortest paths of a unit four-dimensional bridge with eight binary links, exhaustive enumeration gave variance $11/512$, equal to (4), whereas removing all gap factors gave $137/1536$. The script also tests the intersection count and the cyclic cancellation. An alternating sign chain tests the two conditional independence steps of (5b). Its endpoint pair remains $64/729$ under one or both redraw averages, while replacing the two factors at the same endpoint by separate averages gives $32/117$ instead of one. These finite tests do not verify the Wilson limits.
