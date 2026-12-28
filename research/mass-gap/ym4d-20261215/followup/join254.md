# JC254. The leading cost of an unprojected thermal join

28 December 2026 UTC. Use [GH250 §§1,6](gauge250.md) and the simultaneous face moment [ST227 (2)](tilt227.md). This targets the actual joined pressure of [GA30.5](activation30.md#limits-and-discrimination). Isotropic pure four-dimensional Wilson SU(2), probability Haar, one $\beta(1-\operatorname{Re} U_p)$ per face. Spatial side $s$, period $n$, both divisible by eight. Take $\beta\ge2$, $n-1\ge\beta$, $V=s^3$, $N=3V$. Work first with the **unprojected** positive transfer $T/\lambda$ of GH250, both spatial half weights and true top divisor. Write $Z_n^u=\operatorname{Tr}(T/\lambda)^n$. On two labeled strings of $n$ rows let $P_0$ close each separately and $P_1$ swap their closing successors. Each is normalized by its own integral. Set
$$
 B=2\log Z_n^u-\log Z_{2n}^u,\qquad I_t=\int P_0^{1-t}P_1^t,\quad 0\le t\le1 .
$$
Then for absolute constants
$$
\begin{split}
 I_t &\le e^{CN}(1+\beta t(1-t))^{-3(V-1)/2},\\
 I_t &\ge e^{tB-CN}(1+\beta t)^{-3(V+2)/2},\qquad 0\le t\le1/2 .       \tag{1}
\end{split}
$$
In particular $0\le\log Z_n^u\le B\le C N+C\log(2\beta)$. At $\beta\asymp\log m$, $s/m=\mathcal L\to\infty$ with polynomial $s$, $n/m\sim C_*\log\mathcal L$,
$$
            -\log I_{1/2}=\tfrac32 V\log\beta+O(N).                   \tag{2}
$$
This is for the normalized laws on the actual temporal-gauge rows, even if all except the four closing rows are integrated out. The likelihood ratio only uses those four rows. Projection changes the log **heats** by $o(1)$ by GH250 (1) at this scale. No such assertion for affinities is valid from that argument.

## 1. Price the common seam before taking differences

Let $x_i,y_i$ be the first and last spatial rows of string $i=1,2$. Write $C_b$ for the total action of the two closing temporal bonds in gluing $b$ and $D=\sum_e |x_{1e}-x_{2e}|^2$. Thus $C_0=(\beta/2)\sum_{i,e}|y_{ie}-x_{ie}|^2$, and $C_1$ interchanges the two $x$ assignments. By the triangle inequality squared, $C_0+C_1\ge\beta D/2$. Also $P_1/P_0=\exp(B+C_0-C_1)$.

For either gluing and any $u\ge0$,
$$
             E_b e^{C_b/2-uD}\le e^{CN}(1+u)^{-3(V-1)/2}.            \tag{3}
$$
To verify this, average the row representatives independently over the vertex gauge groups in the integral. Hold the two first-row gauges fixed and integrate the other gauges along the two arcs of $n$ bonds. For the marked integral use the temporal weights with $\beta/2$ on the two closing bonds and the original spatial halves. On each arc divide each weight by its gauge average. The resulting integral is a convolution of probability densities on the gauge group evaluated at the relative endpoint frame. This is the change to independent Haar increments up to the last in GH250 §1. The $n-1$ ordinary factors give uniform density at most $[(1+z)/(1-z)^3]^V\le e^{CV}$, $z=e^{-c(n-1)/\beta}$, by GH250 (2) and Fourier inversion at any group element. The remaining probability factor cannot increase the supremum.

After this bound the two first-row gauges are independent Haar in the integral of $e^{-uD}$. Keep just the edges of one spatial spanning tree. Conditional on the first frame, the transformed second links there are independent Haar by successive changes of child frames. Each costs at most $C(1+u)^{-3/2}$ by the three-dimensional Haar cap volume or direct angle integration. The remaining integral with each bond gauge averaged is the projected partition function with the two marks. ST227 (2) bounds its ratio to the unmarked projected integral by $e^{CN}$, since all $2N$ temporal faces in the mark are distinct. The unmarked projected integral is at most the actual unmarked unprojected integral by commutation and positivity. This proves (3). The same proof permits one marked bond on one separate circle or a mark $e^{W(x)/2}$ with $W$ its spatial action on a row and $u=0$.

Take $u=\beta t(1-t)/4$. The weighted product of the factors $e^{C_b/2-uD}$ with powers $1-t,t$ is at least one. Hölder and (3) prove the upper in (1), absorbing a constant per vertex. This uses **two** gauges on the joined circle, where independence under the original law would be unjustified.

## 2. A matching collision with all spatial constraints retained

Take $\rho=(1+\beta t)^{-1/2}$. Quantize each spatial link by nearest point in a fixed maximal $\rho$-separated net of the unit three-sphere with deterministic tie breaking. The number of possible codes on $W(x)\le A N$ for fixed $A$ satisfies
$$
               M\le e^{C_A N}\rho^{-3(V+2)}.                         \tag{4}
$$
Use spatial directions $1,2,3$ in order. Keep the direction-1 links except those wrapping through the last plane, and one of those wrapping links. On the plane of first coordinate zero do the same in direction 2. On its first line retain all direction-3 links. This costs $(s-1)s^2+1+(s-1)s+1+s=V+2$ net choices.

On the initial plane propagate direction 3 using the $2,3$ squares with nonwrapping second coordinate. Recover the direction-2 wrapping links successively along direction 3 from the one seed. Then propagate both transverse directions through the remaining planes by the $1,2$ and $1,3$ squares with nonwrapping first coordinate. Recover the direction-1 wraps along a spanning tree on the transverse torus from their seed. Every recovery uses one new face with three already known links. Given the three **quantized** links the predicted fourth is their oriented product for flat holonomy. The actual fourth net point is within $4\rho+\sqrt{2H_p/\beta}$ of it by bi-invariance. For the integer ceiling $j_p$ of this actual distance divided by $\rho$, $\sum j_p^2\le C_A N$ since $\beta\rho^2$ is bounded below. Given $j_p$, packing gives at most $C(1+j_p)^3$ choices. Summing over all lists costs at most $e^{C_A N}(\sum_{j\ge0} C(1+j)^3 e^{-j^2})^N$. The same packing for the original net proves (4). There is no accumulation of rounding errors along a line.

On one separate circle the event $W(x)\le AN$ and closing action at most $AN$ has probability at least $1/2$ for sufficiently large $A$ by §1. Two independent copies satisfy both events and land in the same initial-row code with probability at least $1/(4M)$ by Cauchy on these subprobabilities. On this event $D\le4N\rho^2$ and $C_1\le2C_0+2\beta D$. Hence $t C_1\le C_A N$. Insert this event in $I_t=E_0 e^{t(B+C_0-C_1)}$ to prove the lower in (1). Positivity gives $\log Z_n^u\le B\le2\log Z_n^u$. Compare the two bounds at $1/2$ to get the claimed upper on $B$ and (2).

## 3. What this rules out

For any common law $Q$ on the seam, the average of its two reverse relative entropies is at least $-\log I_{1/2}$ by normalizing $\sqrt{P_0P_1}$, with equality for that normalization. The **best possible** common-law cost at these coordinates already exceeds the required $o(\mathcal L)$ budget by a volume times a logarithm. This does not lower bound the signed pressure difference. For $j$ independent pairs the optimum cost multiplies by $j$. Sampling the square root likelihood from $P_0$ has exact relative variance $I_{1/2}^{-2}-1$, so the ordinary sample mean needs $\lceil(I_{1/2}^{-2}-1)/\varepsilon^2\rceil$ independent draws for relative root mean square error at most $\varepsilon$, assuming the normalized likelihood is available. Reusing one path does not give this variance reduction.

As a control tensor with an independent fair sign transfer of eigenvalue $r=e^{-g/m}$. Its pressure term is $2\log(1+r^n)-\log(1+r^{2n})$. Its midpoint cost is bounded uniformly even at $r=1$. Indeed under the separate law, both circles have positive initial sign and both closing steps preserve it with probability bounded below by an absolute constant, by the two-state transition formula. On that event the raw seam products agree. This remains true for the static sign by direct restriction to its support. A grid of $O(\mathcal L^3)$ such signs costs $O(\mathcal L^3)$ at the midpoint and preserves (2). With the massless dispersion of [CT254 §5](ct254.md) the added log heat violates GA30.5, while adding one to all energies makes the added heat vanish for $C_*>3$. A single centered sign retains $e^{-g}$ in norm over $m$ further steps at every wait. Neither (2) nor an $O(N)$ pressure bound excludes a hidden arbitrarily slow level.

**Decision.** Retire a common-law estimate at the raw seam as a candidate for the small signed heat difference. On the heat side first integrate the independent endpoint gauges and test the signed discrepancy between the two tilted means of [GH250 (8)](gauge250.md) on the remaining variables, including the endpoint layers of [EP251](endpoint251.md). The projected six-row comparison [TC146](ten146.md) already has volume-order costs on a different gluing. Its bound does not give the raw coefficient here. The equal-period heat upper of order $\mathcal L^{\delta+o(1)}$ for $\delta<1$, loss on the full centered space, simple unselected vacuum and interacting match remain open.

[Finite checks](join254.py) test the reconstruction, marks and sign calculation. Compared TC146, GH250, EP251, and the common-law transfer of [CT254 §6](ct254.md). Default branch and open PR searches for Wilson seam Hellinger or seam affinity and a targeted literature search for weak-coupling replica swaps did not identify this estimate in the returned material. Same-family working argument. No independent or formal check.
