# AX253. A conditional Wilson curvature estimate without a Gaussian density comparison

28 December 2026 UTC. Use [LC253 §§1–2](cylinder253.md), in particular the same true stationary temporal gauge transfer and invariant squared tilt, and only [LL247 §§2,4](local247.md)'s tilted cell bound and linear projection estimate for the local argument. The ordinary mean and reflection hypotheses stay in force. No empirical or framework input. The tilt is outside the boxes and within $O(\beta^2)$ rows. At spatial side $8\mid s$ take stationary time first, then $m\to\infty$, $s/m\to\infty$, $\beta\asymp\log m$. Retain the probability Haar normalization, both Perron ends and the true top divisor per bond.

## 1. A local test with two parallel insertions

In the restored four-dimensional Wilson specification take a box of side $L\to\infty$, $L\le\beta^{1/12}$. Condition on its exterior including the tangential boundary. Use a boundary tree of depth $O(L)$. From each boundary point at $x=0$ with the other three coordinates strictly interior, fix the straight first-axis tree through $x=L-1$. The last edge to $x=L$ stays free. Each interior vertex attaches once and this tree gauge leaves product Haar as reference on all remaining variables.

For a plaquette $p$ at distance at least $cL$ from the boundary, let $Y_p=\sqrt\beta\,\operatorname{Im}U_p$ in this gauge. Then
$$
                     E|E(Y_p\mid{\rm exterior})|^2\le C_a L^{-4}. \tag{1}
$$
No small total Taylor error in the conditional log density is needed.

Let $d$ be the scalar linear curl and $P_D$ the orthogonal projection onto curls of variations with zero boundary. Choose a scalar lift $v$ with $dv=P_D e_p$, vanishing on the fixed edges, and
$$
                         \|v\|_2\le C L^{3/2}.                    \tag{2}
$$
Indeed first lift without tree conditions to $v^0$ with norm at most $CL$ by the finite Dirichlet estimate of [CC247 §2](critic247.md). Its cochain Laplacian on edges has the longitudinal $DD^*$ plus the three transverse $D^*D$ terms for the one-dimensional zero-endpoint difference $D$, hence is at least $c L^{-2}$ by summation from an endpoint. Use the lift perpendicular to gradients. Subtract the gradient of a potential zero on the boundary obtained by summing the first-axis values along the tree. The terminal first-axis edge on each line now holds the sum along the line. Their combined norm is at most $\sqrt L\|v^0\|_2$. Every transverse value at $x<L$ is the sum, up to sign, of the $x$-transverse curls in the strip from $x=0$ on that edge. This also holds when one end of the transverse edge lies on a transverse boundary, since the corresponding first-axis links there are fixed zero. At $x=L$ transverse values are fixed zero. Extending the strip identity across the free terminal first-axis edges would be false, as seen in the initial finite check. Summation on each required strip costs at most $L$ in second norm. This proves (2).

For one imaginary unit axis $b$ translate every free link on the left by $\exp(t v_e b/\sqrt\beta)$, differentiating at zero by $D_v$. Let $S$ denote the full conditional action and $Y=-\sqrt\beta\,\operatorname{Re}(b U_p)$ the corresponding component. Put $p_0=(P_D)_{pp}=\|dv\|^2$. On the event that every framed link is within $M/\sqrt\beta$ of identity, $M=C L^2\sqrt{\log\beta}$, one has
$$
 |D_vY-p_0|\le C(M^2/\beta)\sum_{e\subset p}|v_e|,\qquad
 |D_v^2 S-p_0|\le C(M^2/\beta)\|v\|^2.                             \tag{3}
$$
At identity the differentiated component is $(dv)_p$ and the differentiated action is $\|dv\|^2$, by commuting the exponentials about the one axis. On general links each differentiated real quaternion word has **two identical** $b$ insertions, counting the fixed $b$ in $Y$. Differentiating an inverse only changes a sign and the insertion side. The real part of any word containing just these two insertions and one extra imaginary first-order perturbation vanishes by cyclicity and $b^2=-1$. Real-part link errors and all terms with two or more errors cost $O(M^2/\beta)$ per coefficient. Sum using bounded face incidence. Off the event use the same inequalities with $M^2/\beta$ replaced by one.

Write $E_\partial$ for conditional expectation at fixed exterior. Haar integration by parts gives $E_\partial D_vS=0$, $E_\partial(D_vS)^2=E_\partial D_v^2S$ and $E_\partial(Y D_vS)=E_\partial D_vY$. Thus
$$
  \operatorname{Var}_\partial Y
  \ge 2E_\partial D_vY-E_\partial D_v^2 S .
$$
This follows by squaring the difference of the centered component and the score. There is no derivative of a chart restriction. The event in (3) fails with probability $O_a(\beta^{-24})$ by the $O(L^2)$ tree loop fillings and the LL247 §2 tails. Average the variance inequality using (2)–(3). The combined error is at most $C_a L^7(\log\beta)/\beta+C_a L^3\beta^{-24}=o(L^{-4})$. Thus $E\operatorname{Var}_\partial Y\ge1/2-C_a L^{-4}$ by the interior projection bound of LL247 (5).

On the full group $H_p\ge |Y_p|^2/2$ since $2(1-x)\ge1-x^2$. Apply the lower to each component on the 24 faces of a cell containing $p$. By LL247 §2 the cell upper is $9/2+O_a(\beta^{-1/2})$ also at this tilt distance, with exponentially small displacement error absorbed. The fluctuation lower just proved contributes at least $24\cdot3/(8\cdot2)-C_a L^{-4}=9/2-C_a L^{-4}$. Retaining the squared conditional mean on $p$ proves (1). In this argument the error from LL247 §2 must use the sharper $\beta^{-1/2}$ before its simplification to the original box scale.

## 2. A connected region across spatial cuts

In LC253 take **any** $L\to\infty$, $L\le\beta^{1/12}$, in place of $B$, with $1\le r\le L/100$ and $1\le T\le\beta^2$. Use the tilt before the padding by $L$. There is one common law on the entire observed spacetime patch with
$$
 D(\sigma\Vert\mu_f)
 \le C_a\left[(T+r)r^3 L^{-4}
                 +(T+L)L^9(\log\beta)^{3/2}/\sqrt\beta\right].     \tag{4}
$$
As there, the cost adds over at most $\beta^2$ patches with disjoint outer boxes, for a common time window. The second term need not be small. In particular do not use the largest allowed $L$ to optimize (4).

To verify the change, choose the long tree of LC253 §2 with boundary root at $x=0$, transverse spatial coordinates equal to those of the low corner $o$ of the enlarged patch $J$. Walk straight along $x$ to $o$, then use the coordinate-ordered subtree on $J$. Every path from this boundary root to a vertex of $J$ stays on its own slice and has length $O(L)$. Use the long chart with $M=C_0 L^2\sqrt{\log\beta}$. The number of faces per cylinder is $O((T+L)L^3)$, so the original failure and good-exterior estimates still apply. LC253 (3)–(4) hold with $\Delta=C(T+L)L^9(\log\beta)^{3/2}/\sqrt\beta$, keeping this term through the proof.

Here is the replacement for LC253 (5). For any required face, take the same spatial section with $L$ time bonds centered up to rounding at that face. Its boundary root column coincides with the long one. Apply (1) in this box. The frame at the base of the face in §1 uses a path on the boundary to its first-axis line, then that line to the base. Compare this to the long frame from the same boundary root. The preceding boundary column contributes only a rotation measurable in the small exterior. The two paths in the box have length $O(L)$, so their loop costs $O(L^2)$ squares. On the small-face event of LC253 §2 the rotation discrepancy has norm $O(M/\sqrt\beta)$, while the vector being rotated has norm $O(\sqrt{\log\beta})$. Their squared vector error is $O(L^4(\log\beta)^2/\beta)=o(L^{-4})$. Off the event use $4\beta$ and the same tail. Conditional Jensen first transfers (1) to the long-framed vector at the small exterior, then to the long exterior. Restricting to the long chart changes the mean by at most $2\sqrt\beta\,\beta^{-12}$. **Endpoint correction.** The pointwise $O(M^2/\sqrt\beta)$ linearization error does not give $o(L^{-4})$ in square at the largest allowed $L$. Use the fourth moments instead. Each face chord has fourth moment $O_a(\beta^{-2})$ by integrating the LL247 §2 exponential cell tail before the logarithmic truncation, using the bounded action and the exponentially small tilt displacement. Each individual framed link closes a loop with $O(L^2)$ filling faces, so by Minkowski its chord from identity has fourth moment $O_a(L^8/\beta^2)$. The same bounds up to constants hold after restriction and averaging the good conditionals by their probability bounds. On the chart the error of the scaled linearization at a face is at most $C\sqrt\beta$ times the sum of the four squared link chords, by telescoping and the quadratic real-part error. Conditional Jensen now gives averaged squared error $O_a(L^8/\beta)=O_a(L^{-4})$ since $L^{12}\le\beta$. Thus the long mean satisfies exactly the estimate needed in LC253 §4 with $L$ replacing $B$.

The cutoff and time-dependent rotations of that section now give (4). Specifically the mean shift and its cross term cost $C_a (T+r)r^3 L^{-4}$, the action and Jacobian cost $O(\Delta)$ and all exterior and Gaussian tail costs are absorbed. Even when $\Delta$ grows, (4) of LC253 required only Jensen and nonnegative entropy. It never multiplied a tiny probability by $e^\Delta$.

With $T\asymp\beta$, $L=\lfloor\beta^{1/19}\rfloor$ and $r=\lfloor L/100\rfloor$, (4) costs
$$
           O_a\big(\beta^{1-1/38}(\log\beta)^{3/2}\big)=o(\log m).
$$
Consequently by LC253 (7)–(8) this entire connected region cannot predict both true nodal parts with error $m^{-c}$ for **any** fixed $c>0$. It includes a growing number of adjacent boxes at the old $B=\lfloor\beta^{1/29}\rfloor$ scale, including all crossing links. The same conclusion holds after the stated FP251 deletions and posterior enlargement if the final inputs fit. For fixed $r$ and $T\asymp\beta$ use instead $L=\lfloor\beta^{1/27}\rfloor$ to obtain $O_a(T\beta^{-4/27})$. These are upper bounds on comparison cost, not lower bounds on the spectrum.

**Decision.** Use the local variance estimate for larger boxes without demanding that the global Gaussian chart already approximate all the links in variation. The remaining cost in (4) counts the whole cylinder even though only the observed patch has to agree. Test cancellation of the cubic term in the *difference* of conditional log normalizers, or a comparison directly with a nonlinear common law. The weak sign and hidden gapless controls of LC253 §6 still pass at the relevant accuracies. No all-split physical loss, GA30.5, unselected vacuum or total interacting match is obtained. Same-model argument and critical reading. [Finite checks](axial253.py) test the gauge lift and the cancellation, including a failure with different axes. No independent or formal standing.
