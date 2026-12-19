# HP82. A whole noise path under a subextensive change of law

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [ST82](tilt82.md), [BT82](bits82.md), [IN81](interval81.md) and [two-slab][two] (721)–(724), (737), (824), (895). Same ordinary Wilson law and limit convention as ST82. All rates here are per spatial base $V=s^3$, with $N=3V$. Independent verification open.

## 1. One noisy row and any exact partner

Start independent sphere heat paths at the four rows, writing $Y_i(t)$ for the displays. Keep the hypotheses on $W$ of ST82 on this joint experiment, so the mean cost of changing the conditional observation laws is also $o(V)$. Let $r_\eta(t)$ be the spatial information rate of a heated row against a whole clean plane at lag $j$, then $j\to\infty$, in the stationary infinite law $\eta$. This is (895) by the plane Markov property. In particular $r_\eta(0)=s_\eta$, $r_\eta(\infty)=0$. It decreases with a Lipschitz bound depending only on $\beta$ by the bounded-force formula there. Along each subsequence with the local limits of ST82, put $r_i=r_{\eta_i}(t)$. Then for every nonempty $C$ off row $i$,
$$
         \boxed{\quad V^{-1}I_W(Y_i(t);X_C)\longrightarrow r_i .\quad}  \tag{1}
$$
This identifies a rate on ordinary thermal circles at **any** fixed noise. It holds also when $W$ selects an event of probability $\exp[-o(V)]$, with spatial averaging as in ST82. The limit state can depend on the selection.

### An infinite box identity

Use the tile and exterior $X_b,E_b$ of ST82 §3. Write $Y_b$ for the heated tile, $h_X,h_Y$ for the spatial entropy rates and $h_K$ for the entropy of the three independent heat kernels per base at fixed $0<t<\infty$. In any stationary Wilson state,
$$
 \begin{split}
 b^{-3}I(Y_b;E_b)&\to r_\eta(t),\\
 b^{-3}H(X_b\mid Y_b,E_b)&\to h_X-s_\eta+h_K-h_Y+r_\eta(t).
 \end{split}                                                         \tag{2}
$$
Choose a sequence $j(b)\to\infty$ slowly enough that the normalized informations of the tile, both clean and heated, with the full plane $Z=X_{j(b)}$ tend to $s_\eta$ and $r_\eta(t)$. Such a choice follows by first using the two spatial limits at each fixed lag. The lower entropy bound of ST82 (4) still holds with $Z$ adjoined to $E_b$. Indeed it is outside every fixed comparison distance from the small tiles eventually. Thus each of $E_b,Z,(E_b,Z)$ has the **same** clean information rate $s_\eta$ with $X_b$. Consequently
$$
 |I(Y_b;E_b)-I(Y_b;Z)|
       \le I(X_b;Z\mid E_b)+I(X_b;E_b\mid Z)=o(b^3).
$$
Use the conditional Markov property of the fresh channel. This proves the first line and the second is the entropy chain rule. The argument compares joint records before passing to the noisy one. A pair of equal information rates alone would not suffice.

### Return to the chosen finite laws

Under $W$ the heat outputs on every fixed finite tile have the ordinary channel in the limit. This follows by projecting the conditional divergence given the raw field onto many disjoint translates and using spatial invariance as in ST82 §2. Write $X=X_i,Y=Y_i(t)$ temporarily. For the finite sequence one has
$$
 \begin{array}{ll}
 \limsup H_W(Y)/V\le h_Y, &
 \liminf H_W(Y\mid X_C)/V\ge h_Y-r_i,\\
 \limsup H_W(X\mid Y)/V\le h_X+h_K-h_Y, &
 \liminf H_W(X\mid Y,X_C)/V\ge h_X-s_*+h_K-h_Y+r_i .
 \end{array}                                                         \tag{3}
$$
On the left, use subadditivity over tiles and upper semicontinuity also for conditional entropy. The latter is minus the divergence from the product of the conditional argument's marginal and probability Haar on the predicted coordinates, both reference and law converging weakly. On the right, use the separated boxes of ST82 (5). In the first line condition on their raw complement and any rim displays. The product conditional kernels inside are the local Gibbs integrals followed by heat. In the second line keep also all displays, so the reference kernels for the raw tiles are the corresponding posteriors. For either product the mean conditional divergence is at most $D(W\Vert U)$ by projection and the chain rule. The negative log densities on a fixed tile are continuous and bounded since the heat kernels are strictly positive at fixed time and the Gibbs factors are local. For the initial rim cost use the same argument as ST82, now allowing bounds depending on $t,\beta$ from the channel on each link. Let the tile size increase and use (2) with $s_\eta=s_*$ from ST82.

The first line of (3) gives the upper bound in (1). The second bounds $I_W(X;X_C\mid Y)/V$ from above by $s_*-r_i+o(1)$. Subtract it from $I_W(X;X_C)/V$ and use ST82 (2) for the lower bound. At zero noise use ST82 directly. At infinite noise use fresh independent Haar, or the limiting zero rate. This argument keeps the change in observation law. It does not substitute independence given $X$ under $W$.

## 2. The four-row force at arbitrary fixed noise

For a short pairing $A|C$ in CI62 write $\ell_t=\log(U_t/P_t)$ at the ordinary displays, with the original unconditioned likelihoods. Write $Q_{t,\infty}$ for the single-pairing squared score integral of IN81. With the conventions above,
$$
 \boxed{\begin{split}
 (\max_{i\in A} r_i+\max_{k\in C} r_k-s_*)_+
 &\le \liminf V^{-1} E_W Q_{t,\infty}\\
 &\le \limsup V^{-1} E_W Q_{t,\infty}\\
 &\le \min\{s_*,\textstyle\sum_{i\in A}r_i,\sum_{k\in C}r_k\}.
 \end{split}}                                                         \tag{4}
$$
The same holds for $E_W\ell_t$. First, up to $o(V)$ this expectation is $I_W(Y_A;Y_C)$, since the full divergence to $U_t$ is $o(V)$ and each paired marginal divergence to the short law is $o(V)$ by ST82 §4. For the latter use the raw short law followed by the ordinary heat kernel. The extra conditional cost under $W$ is bounded by the divergence on the lifted experiment.

The total conditional divergence of the displays given the raw rows to the product of the four ordinary channels is $o(V)$. In particular adding $Y_i$ to $X_i$ costs $o(V)$ in information with any list of other raw rows and their displays. This follows by first conditioning on the full raw list and then bounding the dependence on the other raw rows given $X_i$ by the individual channel cost, or directly by divergence to the channel given $X_i$ with the other variables retained. The same holds for groups. Thus the upper bound $s_*$ follows by retaining both full raw pairs. For the sum over $A$ expand one display at a time, adding preceding displays to the target and then the other raw rows. Apply (1) and the conditional cost just proved. Reverse the roles for $C$. For the lower bound retain $i\in A,k\in C$. Use
$$
 I_W(Y_i;Y_k)\ge I_W(Y_i;X_k)+I_W(X_i;Y_k)-I_W(X_i;X_k)-o(V)
$$
by bounding $I_W(Y_i;X_k\mid Y_k)$ by $I_W(X_i;X_k\mid Y_k)+o(V)$ and expanding. This proves the likelihood bounds.

### Passage from logs to paths

For either the four-row test or any pair of strictly positive smooth densities $u,p$ undergoing the same product heat on the tested coordinates, let $L_t=\log(u_t/p_t)$ at a sample under $u$ followed by that heat. Let $Q_{a,b}$ integrate the full squared score difference on those coordinates. For $0\le a<b$,
$$
 E_u\exp\{\lambda(Q_{a,b}-L_a+L_b)-\lambda^2 Q_{a,b}\}=1 .            \tag{5}
$$
Indeed $u^{1-\lambda}p^\lambda$ at each time satisfies the heat equation with added potential $\lambda(1-\lambda)|\nabla L|^2$, by the product rule. Start at $a$ with density $u_a e^{-\lambda L_a}$, use the heat path formula with this potential and multiply at $b$ by $e^{\lambda L_b}$ to recover mass one. Unheated coordinates are parameters. At infinity in the tests below the laws agree after complete heat and $L_\infty=0$. Finite-size smooth convergence and integrable squared gradients justify this limit. In fact $Q_{0,\infty}/V$ is deterministically bounded by $C_\beta$ here. Use the bounded original forces and convolution at bounded times, then the $O(e^{-3t})$ single-link heat score at late times. Apply entropy duality with $W$ for either sign of fixed $\lambda$, divide by $V$ and then decrease $|\lambda|$ to zero. This proves
$$
              E_W(Q_{a,b}-L_a+L_b)=o(V)
$$
and hence (4). The estimate is valid even though the selected paths themselves need not be Markov.

## 3. Consequences for exponentially small probabilities

For fixed $\beta\ge1$, $t\ge t_0$ of BT82 and $\epsilon>0$, there is $c_{\beta,t,\epsilon}>0$ such that for all sufficiently large even $B$ and then sufficiently large even $s$ depending on $B$,
$$
 \boxed{\ \Pr_U\{Q_{t,\infty}/V>
                 C\sqrt{1+t}\, e^{-28t}+\epsilon\}
            \le e^{-c_{\beta,t,\epsilon}V}.\ }                         \tag{6}
$$
This is also true with $\ell_t$ in place of $Q_{t,\infty}$. Indeed a failure gives a diagonal sequence satisfying ST82 (1) with bad-event probability $\exp[-o(V)]$. To select it take the candidate exponent $1/n$, periods above $n$ large enough for the two spatial pressures to be close to $s_*$, then arbitrarily large bad sides with the same pressure accuracy. Condition on that event and extract local limits. Use (4) and BT82 (2) at each limit with $j\to\infty$. The resulting upper contradicts the event after absorbing the factor two into $C$. This upgrades the mean conclusion of BT82 for the indicated order and fixed positive slack. It gives no uniform lower bound on $c_{\beta,t,\epsilon}$ as $t$ increases.

There is a more precise statement for a different measurement on the same trajectories. For any ordered pair $i\ne k$, heat **only** row $i$ in the actual pair marginal and its product of one-row marginals. Write $Q^{i|k}$ for (5)'s integral on this test. For every fixed $\epsilon>0$, except on an event of probability at most $e^{-c_{\beta,\epsilon}V}$ in the same order, one has simultaneously
$$
 \boxed{\quad
 \inf_{\eta_i:\,s_{\eta_i}=s_*}
       \ \sup_{0\le t<\infty}\ \max_{k\ne i}
       |Q^{i|k}_{t,\infty}/V-r_{\eta_i}(t)|\le\epsilon
             \qquad (i=0,1,2,3).\quad}                               \tag{7}
$$
Indeed for this pair log likelihood its $W$ expectation differs from $I_W(Y_i(t);X_k)$ by $o(V)$ by projecting to the pair and the two singles. Equations (1) and (5) give the limiting mean at **every fixed time** for each subextensive selection, with the same state at a given row. Take a finite grid including zero with a large final time. The profiles have uniformly bounded slopes and uniformly small tails by (895), or by the product heat scores and entropy integration. All path integrals are nonnegative decreasing and uniformly bounded after division by $V$. If the assertion fails at exponential scale, condition further on one small fixed bin for each of the finitely many grid values for the twelve pairs. One such box retains probability $\exp[-o(V)]$. The events preserve spatial translations. Pass to local limits under this selection. All values in the box on the selected event are within the bin width plus $o(1)$ of the corresponding profile values on the grid. Monotonicity and the uniform modulus extend this to the entire trajectory, choosing bin width, mesh error and final tail each below $\epsilon/5$. This contradicts failure. No uniqueness of an attaining state or of its curve has been presumed.

Equation (7) uses one heated row against a clean partner. For the all-heated pairing (4) still allows an extensive middle contribution when $s_*>0$. Neither (6) nor (7) gives a positive physical period exponent or constructs continuum fields.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
