# PA174i. Reversed blocks and fourth moments in every coordinate direction

22 December 2026 UTC. OpenAI Codex. Working proof, independent verification open. Use any local weak limit $\mu_\beta$ of ordinary isotropic Wilson SU(2) measures on even four-cubes with periodic boundary at **fixed** $0<\beta<\infty$. Probability Haar and cost $\beta(1-\operatorname{Re}U_p)$ per positive plaquette, with unit quaternions and real part equal to half trace. Such limits exist by compactness. They inherit translations, coordinate symmetries, gauge invariance and the finite conditional densities by continuity of the local specifications. All estimates below are uniform over the limits.

Write $\epsilon=\beta^{-1/2}$. For every fixed $\rho>0$, every coordinate rectangle of longer side $L$ with $1\le L\le\beta$ satisfies
$$
                   \|1-U_{\rm rect}\|_4\le C_\rho\epsilon L^{1/2+\rho}.       \tag{1}
$$
No bounded heat hypothesis. The proof uses the path idea of [SP43 §§3–5](spread43.md) on actual spatially infinite rows. The limit order is important. We do not use a Markov assumption on a finite periodic path.

## 1. The row law needed in this proof

Here are details to isolate the qualitative input from [PL172i](plane172i.md) and [SC172i](screen172i.md). In any axis as time, past and future are conditionally independent given the full raw transverse row $X$. Only the one-step assertion is needed since iteration then gives the result. We include an argument requiring no power bound on pressure or history inverse.

Use spatial bases in a cube of side $L_0$ divisible by $R$, all three positive spatial links and the outgoing time link assigned by base. Compare to a product of free $R$-tiles with plaquettes between tiles deleted. Keep unused boundary variables with their Haar integrals. Each tile has a strictly positive continuous symmetric transfer kernel with the two spatial half weights, integrating the rails. Use its Perron transition including the rails, with density the step weight times $\psi(X')/(\lambda\psi(X))$ for positive top vector $\psi$ of Haar norm one. This exists by compactness and strict positivity. The kernel lies between $e^{\pm C_\beta R^3}$, so the same type of bound holds for $\lambda$ and $\psi$ by the eigen-equation and normalization. Use $\psi$ also for the product vector, and $b=\nabla\log\psi$.

On $m$ consecutive steps the relative entropy of the actual path on the cube to the stationary product path is at most $C_\beta N(1+m/R)$ with $N=3L_0^3$. Indeed condition on the exterior, count missing faces and two ends, including the log Perron factors. The oscillation bounds the divergence and convexity removes the conditioning. In the chain rule each step after any fixed number $B$ of past steps costs at least the expected divergence given just these past steps and the present row of the cube, by stationarity and conditioning. Let $m$ increase. This last cost is at most $C_\beta N/R$, also in reverse.

Let $a,c$ be the half spatial plus outgoing and incoming temporal log-weight gradients on the starting links as in [ST172i §1](star172i.md). Restrict to links $I$ with no missing incident faces. Put $x$ equal to the starting row in the cube, $m_+,m_-$ the two respective predictions given $x$, and $g$ the prediction of $a$ given $x$ and the $B$ past steps. Then
$$
                     E|g-b|_I^2\le C_\beta N/\sqrt R.                        \tag{2}
$$
For the calculation take three laws with the actual $x$ marginal. In the first duplicate the forward step independently given the enlarged data. In the second take the forward step and an independent tile step given $x$. In the third use a backward step and an independent tile step given $x$. In each law compare to starting at the outer row of the actual step with its actual marginal, running the reversed tile transition to $x$, then a tile step out. Their divergences are bounded by $2C_\beta N/R$ by the preceding paragraph, retaining the enlarged data for the second step of the first law before applying convexity.

In this reference the conditional log density at $x$ has gradient $u+v$ for the two step scores. For either ordering the sum $H=\operatorname{div}_I u+|u|_I^2+u_I\cdot v_I$ has log exponential moment at most $C_\beta Nr^2$ at parameter $r$. Color each direction by parity of the sum of the other two coordinates. No face uses two links of one color. Given all other variables, the terms for that color are independent, bounded by $C_\beta$ and centered by one-link integration by parts. Use the bounded centered exponential inequality and Hölder. Entropy duality thus bounds the absolute mean under each law by $C_\beta N/\sqrt R$.

Take the first mean minus the second with actual step first. The result is $E(|g|_I^2-m_+\cdot b|_I)$ where the dot denotes the restricted inner product. Add the third with tile step first. Its mean is $E(\operatorname{div}_I b+|b|_I^2+b_I\cdot m_{-,I})$ by differentiating the tile integrals. The actual marginal score at $I$ is $m_++m_-$ by the conditional Gibbs rule. Integration by parts makes this third mean $E(|b|_I^2-b_I\cdot m_{+,I})$. This proves (2) since $E(g\mid x)=m_+$.

For an individual link average its location in a tile, keeping the interior locations. For each orientation their fraction tends to one. At fixed $R,B$, enlarge $L_0$ first. More explicitly restrict the prediction to any fixed neighborhood containing the whole tile. Away from the large cube rim this can only decrease the error to the tile function. Translation invariance gives (2) divided by the number of such links, averaged over tile offsets. Enlarge the neighborhood and $B$ by conditional expectation convergence. The squared distance of the resulting full-past prediction to its projection onto $X$ is bounded by the error to each such tile function. Send $R$ to infinity. Thus $E(a_e\mid{\rm past})=E(a_e\mid X)$ at every link, including $X$ in the past.

To pass to the step itself, fix a finite list $S$ of starting links, the strict past (all past links except the starting row) and $X_{S^c}$. Write $x_S=u$ and transport row one to row zero by the first rails, giving $v$. The conditional law of $v_S$ has the form
$$
           \frac{e^{\beta u\cdot v_S}\nu(dv_S)}{F_\nu(u)},\qquad
           F_\nu(u)=\int e^{\beta u\cdot v_S}\nu(dv_S).                      \tag{3}
$$
Indeed reweight the joint law by deleting those temporal factors. All remaining terms involving $u$ are fixed functions of the conditioning data and $u$, by the finite Gibbs identity. The deleted probability $\nu$ is independent of $u$. Its restored normalizer has log gradient equal to the full-past prediction on $S$ less the known spatial half score. For almost every fixed $X_{S^c}$ this gradient therefore agrees between almost every two pasts, at Haar almost every $u$, since each conditional $u$ density is bounded below by a positive constant at fixed $\beta,S$. Continuity gives agreement everywhere. The sphere product is connected and the Haar integral of $F_\nu$ does not depend on $\nu$, so the functions coincide. The transform is injective. Integrate the difference against the signed input difference and expand the exponential. The result is a sum of nonnegative multiples of squared tensor moments, with strictly positive coefficients at all orders. Polynomials are dense on the compact product. This proves equality for $v_S$ for all finite lists. The rails themselves are fresh independent Haar given $v$ and past by gauge rotations at finitely many row-one vertices. This proves the one-step assertion.

Consequently the sequence in temporal gauge is stationary and reversible Markov. For detail, start the gauge at one end of any finite interval. The accumulated change of frame is known from past rails. Gauge covariance of the raw transition then gives the same transported kernel at each step. One can take an equivariant version by averaging a conditional kernel over the compact product vertex group, which preserves the disintegration by invariance. Haar rails are independent of the transported second row. Thus that row has the original marginal by invariance, and reversal of the raw pair followed by a simultaneous gauge change gives symmetry of the transported pair. This also follows by taking finite interval marginals in the periodic temporal gauge, where the projected complementary kernel is symmetric. Reversal and stationarity hold for longer raw blocks including their rails as well.

## 2. Two uses of a reversed block

For a stationary reversible process of consecutive equal-length blocks independent across a cut given its state, let $D_i$ be a Euclidean mark changing sign under block reversal. For $p=2,4$,
$$
                          \left\|\sum_{i=1}^m D_i\right\|_p
                                 \le C_p\sqrt m\,\|D_1\|_p.                  \tag{4}
$$
The forward and backward predictions at a cut are $g(X)$ and $-g(X)$ by reversal. Subtract the respective predictions to get two martingale difference sums, whose sum is twice the desired sum plus endpoint terms of norm at most $2\|D_1\|_p$. Each difference has norm at most $2\|D_1\|_p$. For $p=4$ the second derivative of $(d+E|S+tD|^4)^{1/2}$ is at most $6\|D\|_4^2$ for $d>0$ by Cauchy. The derivative at zero vanishes for a new martingale difference. Iterate and let $d$ decrease to zero. For $p=2$ use orthogonality. This is the forward and reverse argument of [mart13](mart13.md) for odd block marks.

First use $D=f(X')-f(X)$ in temporal gauge. For a convex average of quaternion paths of length $O(L)$ and bounded edge multiplicity, let $S=\sum p_e^2$ with $p_e$ its average occurrence counts. By [FM171i §1](moment171i.md) on a single step,
$$
                   \|f(X_h)-f(X_0)\|_4\le C\epsilon\sqrt{h S}.               \tag{5}
$$
Indeed the one-step sixth moment there uses only $\epsilon^2 L\le1$ up to fixed factors, and passes to the local limit before (4). The same proof covers the open path by comparing in the transported frame. In particular the area bound for a rectangle is $C\epsilon\sqrt{bh}$ for sides $b,h$ in range.

Second, for two unit block transports $A_i,B_i$ between the same sites on successive cuts, assume reversal gives their inverses, allowing independent auxiliary path randomness with this symmetry. Attach a Haar unit quaternion $q$, advanced by $q'=A_i^{-1}qB_i$. The enlarged block law is stationary reversible since every update preserves Haar and reversal undoes it. Given the enlarged state, earlier and later blocks are conditionally independent because $q$ at a cut is independent of the entire base path. Apply (4) to $\operatorname{Re}(q'-q)$. Integrating the initial $q$ gives
$$
               \|A_1\cdots A_m-B_1\cdots B_m\|_4
                          \le C\sqrt m\,\|A_1-B_1\|_4.                     \tag{6}
$$
Indeed the summed increment is the real part of the initial $q$ times $B_1\cdots B_m(A_1\cdots A_m)^{-1}-1$, and all real unit projections of Haar have the same positive fourth moment.

## 3. Spread one side

Suppose (1) holds with exponent $a$ in place of $1/2+\rho$, starting with $a=1$ by (5). On the longer axis partition into $m=\lceil L/s\rceil$ lengths differing by at most one in two consecutive runs, $s=L^{1/(2a)}$. Each length $b$ is comparable to $s$. In an auxiliary direction different from both rectangle axes use the symmetric paths of SP43 §3. For clarity take the biggest dyadic $d_*\le b/2$, choose independent uniform integer heights $0\le h_d<d$ at dyadic $1\le d\le d_*$, and change from $h_d$ to $h_{2d}$ at a uniform column in $[d,2d)$ for $d<d_*$. Start at height zero, keep $h_{d_*}$ through the middle, complete by reflected reversal. Use straight for $b<4$. No transverse edge lies on either end cut. The squared loads cost $C\log(2s)$ per block since each stage of length $O(d)$ has edge probabilities at most $C/d$, including horizontal and vertical edges. The path differs from straight by $O(\log(2s))$ rectangle chords of scale at most $b$ by inserting returns to height zero at turns.

Take independent such paths per block. By (6) on each run, on either long side the mean path product differs from straight in fourth norm by at most $C\sqrt m\,\epsilon s^a\log(2L)$ by Jensen. This compares unit random transports before averaging and requires no normalization of the mean. With the shorter axis as time, (5) moves that averaged product across the rectangle for $C\epsilon\sqrt{Lm\log(2L)}$ since blocks have disjoint edges. Restore the two straight paths. This gives exponent $1-1/(4a)$ with a logarithm. For $a>1/2$ use the midpoint of this exponent and $a$ to absorb the logarithm. The decreasing iteration tends to $1/2$, so finitely many stages suffice for each fixed $\rho$. This proves (1).

The argument uses a thermodynamic limit at every fixed coupling, without selecting a pure phase. It gives no uniform conditional bound at arbitrary prescribed boundary links.
