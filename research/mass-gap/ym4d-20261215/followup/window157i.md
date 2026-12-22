# PW157i. An explicit power for the full-record estimate

22 December 2026 UTC. OpenAI Codex. Working strengthening of [SC](smooth157i.md), [TV](record157i.md), [ER](extreme157i.md) and [AR](aspect157i.md), using the **ordinary** near-minimizer estimate [HC155i (1)](harmonic155i.md). Retain the volume-first SU(2) Wilson hypotheses of ER. For each fixed width multiplier $A$, all of AR (1), (5), the upper-band and centered norm conclusions hold uniformly for
$$
                       m_0(A)\le m\le \beta^{1/64}                  \tag{1}
$$
at large $\beta$. No choice of an unknown contraction exponent enters this power. The two changes are to recover coefficient one in the action comparison and use the curl of a variation in the score estimate. All decimal exponents below are exact. Floor lengths. Use the following parameters in place of those of SC and TV:
$$
\begin{array}{c|rrrrrrrr}
 &T&T_0&N&L&b&M&h&\eta\\ \hline
 \log_\beta\text{ scale}&.267&.2665&.200&.152&.018&.033&.0159&-.468
\end{array}
\qquad q=.069 .
$$
Thus $\epsilon=.032$ in $\eta=\beta^{-1/2+\epsilon}$. Work first in an embedded $Q_{4T}$ under arbitrary exterior pins. Throughout, exceptions of probability $C\exp(-c\beta^{.064})$ may be combined polynomially many times, decreasing $c$. By EP155i (1) at radius one with $x=c_0\beta^{.064}$, small $c_0$, the SC chord cutoff on $Q_{2T}$ holds off such an exception.

## 1. Near-minimality, including the coefficient

Uniformly for integer $N\le s\le T/2$, with $B_s=H_s(V)$ and $m_s(V)$ the minimum with the same tangential surface as $V$, off the exceptions,
$$
              B_s\le (1+C\beta^{-q})m_s(V)
                                    +C s^4\beta^{-1-q}.             \tag{2}
$$
Take $r=s+2b$. In SC (4) take $\lambda=1-\beta^{-q}$. The determinant log costs at most $C\log\beta$ times the same squared Hilbert–Schmidt norm, by the chord bound for the convex function $-\log(1-\lambda x)$ on $[0,1]$. With the original strips the per-site estimate would contain
$$
 C[\beta\eta^2(b/L+L/r)+\beta L^2\eta^3+b^{-4}\log\beta].
$$
In order, the four exponents before logarithms are $-.070$, **at worst $+.016$ for the untrimmed outer strips at $r=N$**, $-.100$ and $-.072$. We therefore change the tiling in **both** integrals. Divide the $2r-1$ interior sites on each axis into $\lfloor(2r-1)/L\rfloor$ intervals of sizes between $L$ and $2L$ by distributing the remainder evenly. Take products, with their individual Gaussian integrals $I_j$. There is now no $L/r$ term. Stencils lost at the tile and external boundaries occupy fraction $O(b/L)$, and the product $\prod I_j$ cancels exactly. All coordinate-loop estimates hold on these rectangles.

In the lower bound SC (5), the distinct squares in a tree loop give the better bound $C\sqrt L\|d\xi\|_2$ per edge, and $\sum_{\rm tile}|1-W_e|^2\le C L^5 H_{\rm tile}(W)$ for the trial. Use the symmetric Gaussian restriction $|\xi|_\infty\le L^{.51}/\sqrt\beta$ instead. Its discarded probability per tile is at most $C L^4 e^{-cL^{.02}}$, hence below $1/2$ eventually. The Schur bound, including the cost of caps beside tile faces, uses $O(r^4 L^{-1}\log\beta)$ in log. With this restriction, SC's error array satisfies
$$
 \beta\sum |E_p|^2\le C[r^4 L^{2.04}/\beta+L^{6.02}H_r(W)] .
$$
Use $\beta^{-q}$ as the Cauchy parameter. The trial coefficient is $1+O(\beta^{-q})$ provided that $\beta^q L^{6.02}/\beta=O(\beta^{-q})$. The displayed crude product alone would give exponent $-.01596$, so a further cancellation is needed.

Use the **expected** quadratic cost of the full first variation in the trial frame. This avoids the inverse Cauchy parameter on the trial-dependent linear error. For each tile face write
$$
 U_p^{\rm pert}-1=W_p-1+J_p\xi+R_p,\qquad
 |R_p|\le C(\beta^{-2}+ L^{1.02}/\beta)
$$
where $J_p$ is the true derivative of the word at $W$ in the right variations (cap variables excluded). On remaining faces only caps move. The cross with $W_p-1$ vanishes in expectation for $J_p\xi$. We have
$$
 \beta \sum E|J_p\xi|^2\le
 \beta E\|d\xi\|_2^2+C L^{1.02}\sum_{\rm tile\ edges}|1-W_e|^2 .
                                                                    \tag{3}
$$
Indeed for the four oriented edge inputs the coefficient maps are left and right multiplication by unit quaternions, with the oriented signs. Each three-by-three covariance between edges in the same tile is scalar times identity by simultaneous color rotation invariance, also after restriction. For a fixed unit basis color the four unsigned images are unit vectors in $\mathbb R^4$, each within $C\sum_{e\subset p}|1-W_e|$ of that color. Their pairwise real inner products differ from one by at most $C\sum_{e\subset p}|1-W_e|^2$ by the squared distance identity. The absolute scalar covariances are $\le L^{1.02}/\beta$, proving (3). This is where an absolute first-order difference estimate would lose.

The excess in (3) combined with the trial bound $L^5$ costs a relative $L^{6.02}/\beta=\beta^{-.08496}$, now sufficient. Apply Cauchy with parameter $\beta^{-q}$ only to $R_p$. The scalar remainder per site costs $C\beta^q L^{2.04}/\beta$, the truncated Gaussian energy excess $C\beta^{-q}$ and the Haar correction $C L^{1.02}/\beta$. Jensen as in SC gives
$$
 Z_r\ge\left(\prod I_j\right)
        \exp[-(1+C\beta^{-q})\beta H_r(W)-Cr^4\beta^{-q}] .
$$
Together with the upper, and a tail price $\beta^{.1}$ in log, this bounds $H_{r-b}(V)$ by $(1+C\beta^{-q})$ times the minimum for $U$ at $r$, plus $Cr^4\beta^{-1-q}$. Use the same shell interpolation as in SC, with a minimizing filling of $V$ at $s$. Its extra action $Cbs^3\eta^2$ fits since $(b/s)\beta\eta^2\le C\beta^{-.118}$. This proves (2).

## 2. Harmonic decay with a known power

Start the two SC (6) recursions with (2) in place of the rough comparison. At radii bounded by $T/2$ the deterministic additive error is $O(\beta^{-.001})$. At a dyadic top comparable to $T/2$ we have $B\le C\beta^{.132}$ by the chord cutoff. Choose the thin filling coefficient $2^{-1000}$ down to a dyadic multiple of $T_0$ comparable to $\beta^{.26675}$. The damping is $O(\beta^{-.25})$, leaving $O(1)$. Use the full recursion from there to $T_0$, obtaining $B_{T_0}=o(1)$ with no need for its rate. In these recursions average (2) over intermediate radii between $1.4n$ and $1.9n$ for each step $2n\to n$.

At every scale from $N$ up to $T_0$, (2) gives a defect at most $C\beta^{-q}(B_s+s^4/\beta)$. By HC (1) in the ordinary case, squared, for a sufficiently large fixed integer $J$ and $s=J l$ in range,
$$
 B_l\le \tfrac12 J^{-3.99} B_s + C\beta^{-q}s^4/\beta .
$$
Indeed choose $J$ first to absorb the absolute multiple of $J^{-4}$, then use $B_s=o(1)$ for the quadratic error and $\beta^{-q}=o(1)$ for the relative defect. Iterate on $N J^i$ up to $T_0$. The volume errors summed with weights $J^{-3.99i}$ are bounded by $C(N/T_0)^{3.99}\beta^{-q}T_0^4/\beta$ by geometric summation. Hence
$$
        B_N\le C(N/T_0)^{3.99}\le C\beta^{-.265335}.                \tag{4}
$$

## 3. Prices in the two gauges

Repeat TV §2 with the indicated powers. The scaled residual from (4) is at most $C\beta^{.1-.265335/2}$. The two smoothing errors have exponents at most $-.218$ and $-.150$, and $\sqrt\beta N^2\eta^2=\beta^{-.036}$ up to rounding.

For the score use additionally $\|du\|_2\le C M^{-2}$ by the Fourier multiplier $dd^*\Delta^{-1}$ of norm at most one applied to $(\delta_0-\psi_N)*w$, and $\|u\|_\infty\le C M^{-3}$ by summing the first-difference kernel within $O(M)$ and using its pointwise bound outside. On the good event translate as in TV by signed parameter $\beta^{-1/2+\epsilon}M^2$. At every intermediate point the changed links in the original tree frame cost $CN\eta$ and faces $C\eta$, since individual increments have norm at most $C\eta/M$. The action second derivative is bounded by
$$
 C[\|du\|_2^2+((N\eta)^2+\eta)\|u\|_2^2]\le C M^{-4}.
$$
Differentiate the squared face chord twice. The word derivative differs from $du$ by $CN\eta$ times incident variations, and the second derivative is bounded by the sum of incident squared variations times a constant. Applying the injective shift to the bad-score subset of the good event now bounds the scaled score by $C\beta^\epsilon M^{-2}\le C\beta^{-.034}$ except with probability $C e^{-c\beta^{.064}}$. Thus TV (2) holds with right side $C\beta^{-.032}$ at this same exceptional scale.

For TV §3 sharpen the real bound (4) there to
$$
 \|A\|_\infty\le C(M^{3/2}\|dA\|_2+M\|A_{\rm tan}\|_\infty).
$$
In the free tree use the $O(M)$ distinct squares and Cauchy. Multiply the resulting $\sqrt M$ bound by the path length in restoring the boundary and forest. Use as chart the intersection
$\|A\|_\infty\le C_* M^{7/2}\eta$, $\|dA\|_2\le C_* M^2\eta$.
The actual small-face fillings are in it by TV (3) and Taylor. The Gaussian inclusion follows from the same curl square moment and improved real bound. In comparing densities keep the linear curl in second norm. The error is at most
$$
 C[\beta M^{11}\eta^3+\beta M^{18}\eta^4+M^{11}\eta^2]
                                                  \le C\beta^{-.041}.
$$
Indeed the nonlinear remainder has second norm at most $CM^9\eta^2$. The scaled frame-change and Taylor errors of TV §4 are bounded by $C\sqrt\beta[M(N\eta+M^2\eta)\eta+M^4\eta^2]=o(\beta^{-.032})$. Gaussian scaled test deviations have standard deviation at most $CM^{-2}=O(\beta^{-.066})$. As in AR §1, the exceptional mass of nearer boundaries, including failure of the scaled mean bound $C\beta^{-.032}$ in $Q_h$, is at most $C e^{-c\beta^{.064}}$. Here it suffices to use the relative chart comparison to transfer a fixed failure probability.

## 4. Combining the rates

Both fixed-aspect cubes at any fixed sufficiently large gap multiplier fit within $Q_h$ for large $\beta$, since $1/64<.0159$. The mean translation on their union costs $\sigma\le C_A m^2\beta^{-.032}=o(1)$. This proves ordinary TV convergence as needed for the truncation argument of AR §3. For rare events do **not** use the exceptional likelihood threshold from AR. Instead the Gaussian likelihood and its reverse have twentieth moments bounded by $\exp(190\sigma^2)$ under their respective reference laws. Hölder, the relative chart bounds and averaging over the good nearer data therefore give in both directions
$$
 P(B)\le C G(B)^{19/20}+b_\beta,\qquad
 G(B)\le C P(B)^{19/20}+b_\beta,\qquad b_\beta\le C e^{-c\beta^{.064}}.
$$
For the reverse direction integrate over the good nearer boundaries only, divide by their total probability, and use concavity. The bounds also hold after the common observation kernel.

Use the Gaussian third moment of AR §2 at distance $Dm$ and $u=-\log p\le\beta^{.063}$. The marginal comparisons and then the joint comparison give
$$
                         p_{Dm}\le C p^{(4/3)(19/20)^2}=C p^{361/300}.
$$
Above that $u$, ER (1) applies since $4/64<.063$. Interpolation and AR §3 give (1) and the stated consequences. These estimates cover every event at these lengths. Even the earlier growing signals of [MA57 §1](match57.md) can extend beyond this window. A short-distance bound is insufficient for the interacting matching question.
