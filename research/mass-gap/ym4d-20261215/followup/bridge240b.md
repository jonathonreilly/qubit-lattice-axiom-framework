# PB240b. A spatial seam obstructs a uniform gap on fully fixed gauge orbits

28 December 2026 UTC. In [PB240](bridge240.md)'s bridge, fix the full spatial gauge orbit of **every** interior row as well as the two pins. Use the conditional Wilson law obtained by weighting product Haar on the orbits by the original temporal factors. The spatial action is constant here. Take the induced round link metric on each orbit and keep the weights $i(N-i)$. For $\beta\asymp\log m$, $N=1+\lfloor m/\sqrt\beta\rfloor$, there are even sides $s/m\to\infty$, end rows and interior orbits on which this weighted gap tends to zero. The same example works with round site gauge derivatives. Thus the fast changes of either vertex parity separately need not control their joint conditional variance. This obstruction uses extra conditioning throughout the bridge.

## 1. A periodic row and its two wells

Use an even box side $L$ fixed below and $s$ any multiple of $4L$. In every spatial cell of $2^3$ vertices put a spanning tree of identity links, two distinct remaining internal links carrying quaternion units $\mathbf i,\mathbf j$, all other links identity. There are twelve internal links. Tile an $L^3$ box by these cells, with identity links between cells. Tile the torus by successive mirror images of this box in all three directions, inverting links on reversal. Put identity links between boxes. Call the resulting row $U$. Both pins are $U$. Use the orbit of $U$ on every interior row, except row one where the representative is $U'$ obtained by negating the links from first coordinate $s-1$ to $0$.

Write the row links as $g_{t,v} U_{t,e}\bar g_{t,w}$ for $e=(v,w)$, with $g_0=g_N=1$. There is just a global sign ambiguity per interior row. A stabilizer is constant along each tree and commutes with both quaternion units, so is central, and the connecting edges identify the signs. For body velocities $X_v$ at a given row the squared metric is
$$
       \sum_{e=(v,w)}|X_v-\operatorname{Ad}(U_e)X_w|^2
                  \ge c\sum_v|X_v|^2.                             \tag{1}
$$
Indeed on each cell the quadratic form on imaginary quaternions has zero kernel by the same tree argument, with only finitely many reflected types. Central signs make no change. Thus an upper on the site gradient energy gives one on the intrinsic gradient energy up to a constant.

Put $h_{t,v}=\bar g_{t,v}g_{t+1,v}$. In the untwisted law $\mu$ with $U$ also on row one, the exponent up to constants is $-\beta\sum_{t=0}^{N-1} A(h_t)$, where
$$
 A(h)=\tfrac12\sum_{e=(v,w)}|h_v-\operatorname{Ad}(U_e)h_w|^2 .
$$
This follows by cyclic invariance of the quaternion real part. The twisted law $\nu$ inserts a minus sign on the transported term of every seam edge at times $0,1$ only. Keep the product constraint on the increments at each site, or integrate in the original independent site Haar variables $g_1,\ldots,g_{N-1}$. Changing these $2s^2$ pairings and normalizing gives $\log(d\nu/d\mu)\le8\beta s^2$.

Call a box bad when the average $M$ of $\operatorname{Re} h_{0,v}$ on it has $|M|\le1/2$. For a bad box, the **internal** contribution to $A(h_0)$ is at least $c_0 L^2$ for some absolute $c_0>0$. In a cell, (1) bounds the sum of squared imaginary parts by a constant times internal energy. Replace each scalar part $x_v$ by its sign $\sigma_v$ (either at zero). Then $(x_v-\sigma_v)^2\le 1-x_v^2$. Hence the internal energy of the whole box bounds both $\sum_v(x_v-\sigma_v)^2$ and $\sum_{v\sim w}(\sigma_v-\sigma_w)^2$ inside it, up to constants, by the triangle inequality. Unless the first sum already exceeds $L^3/64$, both signs occupy a fixed positive fraction. Join every ordered pair of vertices by changing coordinates in fixed order. Each internal edge lies on at most $L^4$ such paths by counting the free endpoint coordinates. The order $L^6$ opposite pairs require at least $cL^2$ sign-changing edges. This proves the bound.

## 2. Count bad boxes despite the fixed ends

Let $b=(s/L)^3$. Under $\mu$ the probability of all $b$ boxes bad is at most
$$
    \exp\{-\beta c_0 L^2 b+C s^3\log(2\beta)+C\beta s^3/(N-1)\}.   \tag{2}
$$
To see this first use just the one-step density proportional to $\exp(-\beta A(h_0))$ against product Haar. The bad numerator is at most $\exp(-\beta c_0 L^2 b)$. Restrict all spins within distance $\beta^{-1/2}$ of $1$ for a denominator at least $\exp(-Cs^3\log(2\beta))$. The omitted integral over the remaining $N-1$ steps is a positive function of $g_1=h_0$. Its maximum to minimum ratio is at most $\exp(6\pi^2\beta s^3/(N-1))$. Start at a maximizer and left multiply each vertex spin along those steps by $\exp(t a_v (N-j)/(N-1))$ on row $j=1,\ldots,N$, reaching arbitrary prescribed $g_1$ at $t=1$ with $|a_v|\le\pi$. In the pairing at each spatial edge the two relative rotations have speeds at most $\pi/(N-1)$ each, so the second derivative is bounded in absolute value by $4\pi^2/(N-1)^2$. Summing over $3s^3(N-1)$ pairings and integrating the log integral's lower second derivative gives the claimed bound. This suffices for (2).

For each fixed $L$ and all sufficiently large $m$, (2) is at most $p^b$ with $p=\exp(-\beta c_0 L^2/2)$. For any mask of $r$ boxes, $\mu$ makes them simultaneously bad with probability at most $p^r$. Here are the chessboard details. Reflect across any plane between boxes and its opposite. Inside the halves the weights mirror each other. Across the planes all links are identity and each kernel $e^{\beta h\cdot h'}$ is positive definite by its power series. Their product gives a positive form on the half configurations including the time constraints, so Cauchy bounds the mask probability by the geometric mean for the two masks obtained by mirroring either half. Divide each probability by the all-bad probability to the power of the fraction marked. This preserves the inequality since the fractions average. For a maximizing mask both doubled masks maximize. In one direction choose such a maximizer with the longest run of identical consecutive layers. Reflect from one edge of the run, keeping the half beginning with it. This doubles its length up to the side length, forcing constant layers. Repeat for the other directions while preserving the earlier constancies. A constant mask has normalized ratio one. This proves the bound directly.

For the number $Z$ of bad boxes, expanding the exponential product now yields $E_\mu e^{\theta Z}\le(1+p(e^\theta-1))^b$. Use the likelihood upper for $\nu$ and Jensen with $\theta=\beta c_0 L^2/4$ to obtain
$$
             E_\nu Z/b\le C L/s+C e^{-\beta c_0 L^2/4}.           \tag{3}
$$
No reflection positivity of the twisted law was used.

## 3. A well-defined sign test

Translation by $s/2$ in the first direction preserves the untwisted pattern. It moves the seam to the opposite plane. Negating $g_1$ on one half of the torus toggles both seam planes on the two affected time steps and restores $\nu$. This transformation swaps antipodal boxes and negates the scalar average on exactly one of them. Choose a pair $B,B'$ with the sum of their bad probabilities at most twice the right side of (3), which exists by averaging. Take a smooth odd $\phi$ equal to the sign for $|x|\ge1/2$, bounded by one, and set
$$
                 F=\phi(M_B)\phi(M_{B'}).
$$
It descends through the global sign ambiguity, has mean zero by the transformation, and has variance at least one minus the two bad probabilities. Its squared site gradient is at most $C/L^3$ times the sum of the bad indicators, since $h_0=g_1$. Thus its weighted energy, also for the induced metric by (1), is at most
$$
             C N L^{-3}\big(L/s+e^{-\beta c_0 L^2/4}\big).
$$
Take $L$ even large enough that $(c_0 L^2/4)\liminf \beta/\log m>1$, then take multiples of $4L$ with $s/m\to\infty$. The quotient tends to zero. On these same fixed orbits PB240's parity argument still holds by fixing the other parity of the site variables, using the single-star chains with site derivatives. Hence the uniform comparison of joint variance by the two parity losses fails here as well.

The chessboard argument adapts Marek Biskup, [Theorem 4.8 and (4.31)–(4.39)](https://www.math.ucla.edu/~biskup/PDFs/papers/Prague-School.pdf), verifying the reflection form for the constrained site paths. Compared [PB239b](twist239.md) and [PB240](bridge240.md). Searches of main and open PRs for gauge orbit chessboard, Wilson antiperiodic bridge and vertical gauge pin returned no matching claim. [Finite checks](bridge240b.py) cover the holonomies, seam and reflection controls.

**Decision.** Avoid a uniform joint orbit gap. In PB240 (2) keep the dependence on the actual orbit variables and their derivatives. There is no estimate here on the cost of localizing near these orbits under the full bridge, and no refutation of PB239 (2) or conclusion on the physical edge.
