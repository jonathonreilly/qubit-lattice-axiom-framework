# CA159i. Whole invariant records from a linear curl and a likelihood estimate

22 December 2026 UTC. OpenAI Codex. Working proof. Take the scaling $m\to\infty$, $m\le\beta^{1/4-\eta}$, $0<\eta<1/4$, and the stationary infinite-volume SU(2) Wilson law of [RP159i](return159i.md), with site reflections in every direction. For §3 also assume the site and bond symmetries and positivity of [LR114i](likelihood114i.md). We use the infinite lattice Gaussian potentials $G$ of [CV159i §1](change159i.md), covariance the scalar Green operator on each color and direction, and $\lambda=\sqrt\beta$. All boxes below have fixed positive physical sides and bounded aspect. A cube of radius $m$ uses vertices up to and including its boundary.

## 1. Remove the longitudinal variables without paths

On any fixed number of disjoint boxes within a fixed multiple of $m$, take the free-box operators including boundary vertices, separately on each box. Put
$$
             \psi=(d^*d)^{-1}d^*G,\qquad W=G-d\psi                    \tag{1}
$$
with mean-zero vertex inverse. Use the **same** infinite Gaussian draw on the union. The following produces a comparison to the entire Wilson array on these boxes at total variation $o(1)$.

* Put $\exp(W_e/\lambda)$ on each box link, and apply independent Haar vertex gauges.
* Other disjoint observations inside the same fixed enclosing box, for example all links of a distant surface, may use $\exp(G_e/\lambda)$ with the observation gauges, without applying (1) to them.

In particular for invariant observations on the individual boxes only their respective ordinary additive curls $dG$ are needed. Indeed $W$ is the unique co-closed lift of that curl by exactness on a free box. The second step is useful for a record whose geometry is not a cube.

We prove the assertion for arbitrary measurable tests. First [RP (2)](return159i.md) gives vanishing total variation against the Haar-randomized exponentials of $G$. It suffices to prove the claimed replacement for this last law. In joint standard coordinates $g$ write $G=\Sigma^{1/2}g$ on the observed links. The inverse square root costs at most four in operator norm since the infinite Laplacian is bounded by 16 and finite restrictions preserve the covariance lower bound. Use $P_0$ for a fixed polynomial in $1+\log m$ allowed to increase with each estimate.

The linear maps from $g$ to the individual scalar slots of $G,W,\psi$ have row norms $\le P_0$. Here is one verification. For a unit input, extend the potential to the whole lattice using its Gaussian covariances with this input. Its gradient second norm is at most one by the Fourier multiplier identity for the Green operator. Explicitly, extend $a=\Sigma^{-1/2}g$ by zero, then use the infinite Green potential of $a$. Its squared gradient norm is $\langle a,\Sigma a\rangle=1$ on the original finite indices. The mean of each potential component over a box is $O(1/m)$ by the bound $C(1+|x|)^{-2}$ on the Green kernel and Cauchy against the unit input. Its mean-zero part has fourth norm $\le P_0$ by even reflection and the order minus one kernel estimate of [BG158i §2](gauge158i.md), applied as a scalar on that component's rectangle. Thus $\|G\|_{4,\mathrm{box}}\le P_0$. Use BG (2) on the free gradient projection and the oscillation of $\psi$ to conclude the row bounds, since $\psi$ has mean zero.

On the convex open set where the slots are at most a sufficiently large polynomial in $1+\log m$ in absolute value, replace each box component by
$$
 \widetilde G_e=\lambda\log\left(e^{-\psi_x/\lambda}
                       e^{W_e/\lambda}e^{\psi_{x+i}/\lambda}\right)
                      \quad(e=(x,i)).                              \tag{2}
$$
Use the unchanged potential elsewhere. The set has Gaussian probability $1-o(1)$ by the row estimates and a union bound. The principal log in (2) has linear term $G_e$. The error and its row differential in $g$ are bounded by $P_0/\lambda$ by Taylor on a fixed small ball and the linear row bounds. Hence for $h=\Sigma^{-1/2}(\widetilde G-G)$,
$$
                 |h|+\|Dh\|_{\rm HS}\le P_0 m^2/\lambda=o(1).         \tag{3}
$$
The vertex-potential bound is essential. A path of length $O(m)$ in (2) would not give these estimates by the same reasoning.

In the notation of CV §2, $L_1^{\pm 2}\le(1+o(1))L_{\pm 2}$ uniformly on this convex set, by the log expansion, including the linear trace in both terms. Each fixed map $g+s h(g)$ is injective there for large $m$, and the integral of $L_s$ on the set is at most one. Cauchy with the reciprocal shows that the integral of $L_1$ is $1+o(1)$, then its squared difference from one has integral $o(1)$. This proves total variation convergence of the pushforward to the standard law. Indeed the image has Gaussian mass $1-o(1)$ and the densities on the domain differ by the stated multiplier. Outside one may define (2) arbitrarily at cost $o(1)$. Finally the exponentials in (2) are exactly gauge equivalent to those of $W$, a change absorbed by the observation gauges even though its values depend on $g$. This proves the comparison.

## 2. Recover the Gaussian record

Conversely in each box use the small co-closed frame of [LR159i §1](reading159i.md) and take $\lambda d\mathcal A$ in that frame, identifying a common color rotation. Use any fixed exceptional value when infeasible. For the comparison of §1 this gives precisely $dG$ modulo rotation on the slot event, since $d^*W=0$, the principal logs equal $W/\lambda$ and $\|W/\lambda\|_4\le P_0 m/\lambda$ there. This is below the prescribed cutoff. BG §3 gives uniqueness up to a constant, and the compact feasibility test gives the measurable orbit. Thus for any fixed list of disjoint boxes, with separate rotations in each, this reverse map also has total variation error $o(1)$. There is no assertion that unrelated gauges on overlapping sets produce consistent arrays of raw color components.

## 3. The likelihood of a cube and its entire exterior

Let $P$ be the joint Wilson law of links in the closed radius-$m$ cube and all links on or beyond the radius-$Dm$ surface, $Q$ the product of the two actual marginals. For every fixed $p>1$ there exists a fixed integer $D_p$ such that uniformly over $D\ge D_p$,
$$
                      \|dP/dQ\|_{L^p(Q)}\le C_p .                     \tag{4}
$$
For sufficiently large **fixed** $D$,
$$
                \limsup_{m\to\infty}\int(dP/dQ-1)^2\,dQ\le C D^{-8}.  \tag{5}
$$
These extend [RR114i (1)–(2)](rare114i.md) from the smaller window. Condition on the outer tangential surface. Filling its inside uses no exterior links and occurs by the same specification in the infinite state. Thus the rest of the exterior is a common kernel given the surface, and the likelihood is a function of the inner cube and surface only. Enlarging $D$ can only reduce its norms by conditional Jensen. We may prove (4) for one sufficiently large fixed $D$.

Apply RP (2) on an enclosing cube of fixed aspect. Write $P_*,Q_*$ for the joint and product of the **original** Gaussian observations, with exponentials of $G$ and Haar gauges. The whitened Gaussian cross covariance has Hilbert–Schmidt norm $\le C/D$ by RP §3. For every fixed $q>1$ the likelihood of $P_*$ against $Q_*$ has $q$-moment bounded by a constant for sufficiently large $D$, by the two eigenvalues per correlated pair in RR (4), then conditional Jensen. For any fixed $\alpha<1$ close to one, applying RP to the joint event and separately to the two sections as in RR §3 gives, for all pair events $A$,
$$
 P(A)\le C P_*(A)^\alpha+e^{-\beta^{1-2\eta}},\qquad
 Q_*(A)\le C Q(A)^{\alpha^2}+C e^{-c\beta^{1-2\eta}}.
$$
For the product bound apply the first reverse marginal to sections, use concavity, then apply the other reverse marginal by integrating level sets. Hence $P(A)\le C Q(A)^\theta+C e^{-c'\beta^{1-2\eta}}$ for any fixed $\theta$ between $1-1/p$ and $\alpha^3(1-1/q)$, choosing $\alpha,q$ appropriately. Below $Q(A)=e^{-c'\beta^{1-2\eta}}$ use LR114i (1) with a still higher power $\theta'>\theta$ and $D$ large enough for both estimates. Its factor $e^{C m^4}$ is absorbed since $m^4=o(\beta^{1-2\eta})$. Above that threshold the additive error is absorbed directly. Applying $P(A)\le C Q(A)^\theta$ to the likelihood upper sets and integrating their $Q$-tail proves (4). No rare event is removed in (4).

For (5) now use the §1 comparison, projecting **only** the inner box. Every linear test of its $W$ is a current annihilating gradients there, hence has zero directional sums by testing coordinate functions. In the cross Green kernel subtract $G_{\rm Green}(-y)$ from $G_{\rm Green}(x-y)$, with $x$ interior and $y$ on the distant surface. Exactly as in RR (3), multiplying by two local cutoffs of widths $m,Dm$ gives mixed first differences bounded by $C(Dm)^{-4}$. Their second norm is $O(D^{-2})$. Whitening on both sides is bounded by that mixed gradient norm by the infinite Green isometry on currents, including on the unconstrained outer list. No zero sum on the outer list was needed. Hence the whitened singular values have $\sum\rho_i^2\le C D^{-4}$. In the product Gaussian likelihood, the squared norm minus one is $\prod(1-\rho_i^2)^{-1}-1$. The linear-by-linear part has squared norm $\sum\rho_i^2$ and vanishes on conditioning on the two observations under product sampling, since a constant rotation in either list is absorbed by the independent vertex gauges. The remaining contribution is $O(D^{-8})$. Finally transport this bound by total variation for the cube and surface. In the variational formula $\sup_f\{2(P-Q)f-Q(f^2)\}$ truncate at $|f|\le H$. The loss is $O(1/H)$ uniformly by (4) at power three and the Gaussian third moment. Send $H$ to infinity after the sequence limit. This proves (5).

The projected representation has a small total cost only for the stated powers in (3). It does not overcome [OB158i](odd158i.md) at a last crossing. The application to all amplitudes and the local spectrum is [here](space159i.md).
