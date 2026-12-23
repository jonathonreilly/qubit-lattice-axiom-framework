# SP182i. Both strip losses at every wait in the stationary cylinder

23 December 2026 UTC. OpenAI Codex. Working proof. Use [ES182i §§1–3](strip182i.md) with time taken infinite at fixed even spatial side **on the complementary arm**. This is a different test from taking space first on the short periodic circle. We get quantitative lower bounds at arbitrarily late waits. This includes the Shannon part of the log heat and the part left after subtracting it.

## 1. Statements

Use the full pure isotropic Wilson SU(2) transfer of ES. Write $P$ for the stationary transition in $L^2(\pi)$, $p_a$ its $a$-step density, $I_a=\int p_a\log p_a\,d\pi\,d\pi$, and $G_{2a}=\log\int p_a^2\,d\pi\,d\pi$. Denote by $d_-(a,h),d_+(a,h)$ the limits of $d_a(h),d_b(h)$ of ES as $b\to\infty$ through $a+b$ even. Both limits exist by the four-row densities of ES §2 and compact uniform convergence at this cutoff. In particular
$$
 \begin{aligned}
 d_-(a,h)&\le \min\{G_{2a}-I_a,I_{a-h}-I_a\},\\
 d_+(a,h)&\le I_a-I_{a+h}\le I_a .
 \end{aligned}                                                       \tag{1}
$$
For any large dyadic $J$, $\beta\ge J^2$, even $s\ge64J$, **every** $a\ge J$ and $1\le h\le\min(J,a/2)$,
$$
 \boxed{\qquad
 \frac{\min\{d_-(a,h),d_+(a,h)\}}{s^3}
           \ \ge\ c\, \frac h{J^4} e^{-Ca/J}.
 \qquad}                                                             \tag{2}
$$
This uses LM152i and ED152i as in ES and the fourth moment [FM171i (5)](moment171i.md). On the separate [TR181i](thin181i.md) inputs to [PE173i §§1–2](edge173i.md) and [FH173i (1)](four173i.md), the same bound extends to $\sqrt\beta\le J\le C_*\beta^\xi$, $1/2<\xi<1/2+25/849$. Constants in the extension may depend on $\xi,C_*$. Use the original fields below the square root. The proof of the base range does not depend on the extension.

## 2. Propagate a derivative of the Perron function

Use $H$ and $f$ from ES (5), and put
$$
         w=H\psi/\psi,\qquad \int w\,d\pi=0 .
$$
This is smooth at fixed sizes by the Perron equation, positivity and smoothness of the compact kernel. The zero mean follows from skew adjunction. We need
$$
            \|w\|_{L^4(\pi)}\le C,\qquad
            \langle P^{l_0}w,f\rangle_\pi\ge c,\qquad l_0=\delta J .  \tag{3}
$$
Choose the same one of the two functions along an infinite subsequence of periods in ED (4). The stationary limit of that trace is $\langle\psi,H K_{l_0}(f\psi)\rangle=-\langle P^{l_0}w,f\rangle_\pi$. Change the sign of the **test multiplier only** to get (3). In the extended range use PE (4) in exactly this way. This bounded-lag limit takes no root of an additive approximation error.

For the norm, use the length-$J$ forward displacement of FM from the initial row in each of its three colors. Its first log derivative, including the interior Jacobian if present, conditional on the starting row alone on the stationary path, is $D_\alpha\psi/\psi$. Indeed integrate the intervening links with terminal factor $\psi(X_J)$ fixed, obtaining $K_J\psi=\psi$. The interior change cancels by substitution and the terminal links of the row stay unchanged. The derivative differentiates the starting kernel, not the initial Perron factor of the stationary path. By Jensen, FM (5) and the bounded initial coefficients and divergence in $H$, the claimed fourth moment follows. Here every finite collection of links on the stationary path is obtained from the ordinary circle by sending the complementary length to infinity, with bounded observables at each fixed cutoff. In the extension use FH (1) at full height, with the capped field and the same initial map as PE. This projection does not ask for moments at fixed remote pins.

For $a\ge J$ the positive contraction and scalar Jensen on the spectral measure give
$$
 \|P^a w\|_2\ge \|w\|_2
       \left(\|P^{l_0}w\|_2/\|w\|_2\right)^{a/l_0}
         \ge c e^{-Ca/J}.
$$
Since $\|P^a w\|_4\le C$, interpolation gives $\|P^a w\|_1\ge\|P^a w\|_2^3/C^2$. Thus the bounded measurable multiplier $g(z)=\operatorname{sign}P^a w(z)$ has pairing of magnitude at least $c e^{-Ca/J}$ at this very wait. Its dependence on the whole remote row and the transfer is allowed. This step does not deduce a sign for the original fixed scalar at long times.

## 3. Price the remote test in both experiments

For each translated box put its own translated $g(z)$ in place of the terminal $f(z)$ in ES §3. Keep $H$ fixed. Translation invariance of $\psi$ follows from strict positivity and simplicity. In both experiments the remote row stays fixed in every substitution, so even overlapping dependencies on this row introduce no derivative or entropy cost. The coefficient per box converges to $\mp 2\|P^a w\|_1$ for the short and long duplicates, by the same adjunction as in §2. At fixed cutoff the convergence follows for bounded $g$ by the uniform kernel limit, since in the short expression only the factor $K_b$ varies. Transpose the long expression **first**.

For the base range ES uses height $a/2$ for its frames. Here use height $J$ on both arms with taper to zero at $h$. This fits since $a\ge J$. The same Hessian bound $C J/h$ applies. For the extension take FH (1) at $r=h$ in one root direction at a time, multiplied by the corresponding initial $b_\alpha(x)$ and by $g(z)$ as in [DM173i §4](mixture173i.md). The starting map has determinant $1+\tau g D_\alpha b_\alpha$ because its fixed-parameter rotation preserves Haar and leaves its own axis unchanged. The interior Jacobians are conditional on that starting data with this parameter frozen. Taylor at zero uses the second moment bound on the second derivative and the supremum bound on the third, giving expected error at most $C\tau^2 J/h$ on the two separate ordinary marginals. Coefficients can read fixed data past the taper. The erasure includes all moved links. Of the three linear coefficients one has absolute value at least a third of the absolute sum. Use this color throughout the packing. These arguments apply in a fixed fraction of $(s/J)^3$ separated boxes as in DM.

The conditional entropy inequality therefore gives (2) with $|\tau|=c'(h/J)\|P^a w\|_1$ and the appropriate sign. At each fixed cutoff one may alternatively use $P^a w$ itself as multiplier and a sufficiently small constant $\tau$ independent of $a$. The deterministic supremum of the second derivative divided by the squared multiplier is finite on the compact height-$J$ box, and $\|P^a w\|_\infty\le\|w\|_\infty$. This gives a lower proportional to $\|P^a w\|_2^2$ with cutoff-dependent constants. It is the sign test that gives (2) without requiring these constants to be uniform.

## 4. Consequences for actual fractional losses

Let $J$ be in either range and $1\le h\le J/2$. For integers $N\ge2J$ one has uniformly in the stated sides
$$
 \boxed{\quad
 \frac1N\sum_{a=N}^{2N-1}
 \frac{d_-(a,h)+d_+(a,h)}{G_{2a}}
 \le C\frac hJ\left(1+\frac{J\log(2+\beta)}N\right).
 \quad}                                                              \tag{4}
$$
The same bound holds with the summand replaced by $1-I_{a+h}/I_a$. Indeed both summands are at most two and by (1) are bounded by $(I_{a-h}-I_{a+h})/I_a$. If $I_{a-h}/I_{a+h}\le2$ use $x-1\le2\log x$ on that interval, otherwise use the bound two. Telescope the logarithms to get at most $C(h/N)\log(I_{N-h}/I_{2N+h})$. Use (2) at height $J/2$ for the denominator and $I_{N-h}\le G_{2(N-h)}\le C\beta s^3$ for the numerator. For the latter, the Wilson kernel with nonpositive action exponent is bounded by one and its norm is at least $e^{-C\beta s^3}$ by the constant test. The same telescoping works for any common spatial subsequential limits per site of all the quantities, by (2). It needs no convergence uniform in delay.

In particular for $h\log(2+\beta)=o(J)$ the mean fraction goes to zero on **every** such late interval. This covers complete strip erasures of both orientations, even with all other links available. At $h$ of order $J$ and $a$ of order $J$ in the range of the upper in ES §4, (1)–(2) instead give a positive fraction for each. There is no inference of a positive rate from (4). The limit with a long complementary arm is not an infinite-space Gibbs phase selection, and the bound is compatible with a much longer physical scale.
