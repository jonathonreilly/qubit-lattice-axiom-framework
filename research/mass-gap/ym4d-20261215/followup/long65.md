# LP65. What survives at every longer period

18 December 2026 UTC. OpenAI, lane identifier GPT-6.3-Astra/max gap-20261215-mini63. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/c6f3792c9e78fe7d0b1c83908842d3d69340bd04). Working proof, self-check only. No framework or empirical premise.

Take the same actual doubled Wilson circle of [PN65](pin65.md), $u=2B=4d$, $B$ even, $\beta$ sufficiently large, and let
$$
    M=\lfloor\alpha\epsilon_\beta^{-1/4}\rfloor,\qquad
    \epsilon_\beta=\beta^{-1/4}\sqrt{\log(2\beta)}
$$
for a sufficiently small absolute constant $\alpha>0$. For **every** even $B\ge 8$ and $r=\min(B,M)$ there are absolute positive constants such that
$$
 \boxed{\qquad
   c r^{-3} e^{-C B/r}\le h_\beta(B)\le C r^{-3},\qquad
   \limsup_s j_{s,B}/\beta\le
     C\min\{r^{-4},(B r^3)^{-1/2}\}.
       \qquad}                                                      \tag{1}
$$
For $B\ge C_0 M$ there is also
$$
           \liminf_s j_{s,B}\ \ge\ c_\beta e^{-C B/M},
                    \qquad c_\beta>0.                             \tag{2}
$$
The constant in the exponent is absolute. The endpoint prefactor in (2) is not uniform in $\beta$. The spatial limit is taken first throughout, at each individual period and coupling. In particular the fixed-coupling large-period rates sought for both [FR62 (5)](force62.md) and [DE64 (1)](detect64.md) in this order are at most $C/M$. For the pressure this conclusion does not require any phase or exterior assumption. A scale much longer than $M$ remains possible. These estimates give no positive **lower** bound on either exponential rate.

## 1. A direct upper and a comparison between tests

For any integer $1\le k<u$, write $I_k=I(X_0;X_k)$ for the row information of this circle. Kernel Cauchy for the two positive powers gives
$$
   I_k\le \log\frac{Z_{s,k}Z_{s,u-k}}{Z_{s,u}}
       =G_{s,k}+G_{s,u-k}-G_{s,u}.                                \tag{3}
$$
Here $Z_{s,k}$ means the transfer trace also at short periods. Indeed with $w(x)^2=T_s^k(x,x)T_s^{u-k}(x,x)$ the row pair density is at most $w(x)w(y)/Z_{s,u}$. Use the product with factors $w/\int w$ as reference and $\int w\le\sqrt{Z_{s,k}Z_{s,u-k}}$. This particular argument uses **both** arcs. At $k=B$ the upper is $D_{s,B}$. Also $G_{s,B}\le D_{s,B}\le2G_{s,B}$ by monotonicity of the normalized trace.

The heat in [TP65 (1)](pressure65.md) is $O(k^{-3}+k\epsilon_\beta)$ per site. Stop the monotone upper at $M$ to obtain the pressure upper in (1). For the second force upper use [FL64 (1)](flow64.md) at $k=\lfloor d/2\rfloor$ with (3) and this heat upper. For $k<4$ one can just use FL64 (6), increasing the absolute constant for bounded $B$.

For the first force upper use [PN65 §§1–4](pin65.md) without fitting the frames. Its (2) is valid at all periods, and the score substitution costs $O(L^2/\beta+1/L)$ in mean square after dividing the force by $\sqrt\beta$. Take $\eta=1/8$ in the common-row argument of §3 there for $d\ge16$. The total squared error per link from (6) there is at most $C(\epsilon_\beta+d^{-4})$. Indeed the count of nonzero transverse indices below $d\omega<l+1$ is always at most $CV(l+1)^3/d^3$. If any index occurs, $L(l+1)/d$ is at least an absolute positive constant, so this count also holds at $d>L$. The same count with PN65 (8) bounds the reference trace per link by $Cd^{-4}$ for every twist. Use $K=C/d$ and fixed $\rho$ in PN65 (4) to get $C(d^{-4}+\epsilon_\beta)$ for the true mean square. Project to the real displays, use $L^2/\beta+1/L=O(\epsilon_\beta)$ and cover bounded periods again by FL64 (6).

## 2. Recover many short correlations even on a very long circle

The entropy of a full circle in PN65 (2) grows with its length. Paying this for one short pair of rows would prevent extending the lower to all $B$. We give the details for a scale $m$ tending to infinity with
$$
                 m\le M,\qquad u\ge H m
$$
for a sufficiently large **fixed integer** $H>20$. Use the same $L,V,P,Q,h$ as in PN65. In each tile take the transverse modes with $1\le m\omega\le2$. Use all their spatial multiplicities, with colour a three-vector. The number of indices $i$ over all tiles is $n\asymp s^3/m^3$ for large sides. Observe the vectors $q^i/\sqrt m$ in packets at times
$$
       Hj m+\{0,m,2m,4m,6m\},\qquad
             0\le j<J=\lfloor u/(H m)\rfloor .
$$
Their separation across the last seam is at least $(H-6)m$ too. Keep the radial marks
$$
                   f_i(t)=\exp(-|q_t^i|^2/m).
$$
These are bounded **row** functions. To compute one from the spatial links, go to tree gauge and use the principal logarithms, the projection and the selected real basis. Under a change of gauge only one root conjugation remains throughout the tile, preserving the mark. Define the mark arbitrarily and invariantly at the null cut set. No temporal transport is used in reading it.

Conditional on $h$ under $Q$, rotate each packet's vectors into its first frame. This leaves the marks unchanged. Use a comparison product of independent packets over $i,j$. Each has three independent colours with the covariance of the unwrapped line, namely the matrix on the five offsets $a,b\in\{0,1,2,4,6\}$,
$$
             K^i_{ab}=\frac{e^{-m\omega_i|a-b|}}{2m\sinh\omega_i}.
$$
All its eigenvalues are bounded above and away from zero. For example generate the line successively with coefficient $e^{-m\omega_i}$ per unit offset and positive innovation variance, and use compactness for $m\omega_i\in[1,2]$, $0\le1/m\le1$ with the continuous extension.

By the line sum in PN65 §4, the full covariance differs from this block diagonal matrix by at most $C e^{-cH}$ in operator norm. Indeed within a packet the nonzero winding images start at distance $(H-6)m$. Outside the packet the other packet origins and all their lifts have spacing at least $Hm$, and the rotations have norm one. Sum the geometric tails in each row, also for $J=1$. Modes remain independent conditional on $h$. Thus the covariance lies between $1\pm\delta$ times the product covariance with $\delta=C e^{-cH}<1/2$. Its Gaussian density is bounded above by $e^{C\delta nJ}$ times the independent density with blocks inflated to $(1+\delta)K^i$. The larger covariance handles the exponent and the smaller handles the determinant.

The resulting **radial** comparison product $Q_*$ is independent of $h$. By the density upper, data processing and convexity upon averaging over $P(h)$, the divergence of the observed marks from $Q_*$ is at most $D(P\Vert Q)+C\delta nJ$. By the product chain rule it dominates the sum of the divergences of the $J$ packet arrays from their product reference. The array laws under $P$ are identical by time stationarity. Thus for **one** five-row array, with $P_*$ its actual law and $Q_{*,1}$ the one-packet product over $i$,
$$
      \limsup_s n^{-1}D(P_*\Vert Q_{*,1})
             \le C(Hm^4\epsilon_\beta+e^{-cH}) .                  \tag{4}
$$
Here $J\ge u/(2Hm)$. Choose $H$ sufficiently large and then $\alpha$ sufficiently small. The right side can be made smaller than any required fixed positive tolerance **uniformly in the remaining period**.

## 3. The spatial factor and the signed pressure

For one radial mark in the independent reference, with one-colour variance $\sigma^2=(1+\delta)/(2m\sinh\omega)$, the two-time product expectation at separation $a m$ is
$$
       C_*(a)=
       [(1+2\sigma^2)^2-4\sigma^4 e^{-2a m\omega}]^{-3/2}.           \tag{5}
$$
This follows from the two-dimensional Gaussian integral in each colour. The centered covariance at $a=1$ is bounded below by an absolute positive constant, by compactness. Also $C_*(2)-2C_*(4)+C_*(6)$ has an absolute positive lower bound. Expand in positive powers of the exponential and keep the first term of positive degree.

Fix any ordering of the modes within and across tiles. Define a deterministic row function
$$
            g_i=f_i-E_P(f_i\mid f_1,\ldots,f_{i-1})
$$
using the single-row law, and the same function on every row. Averaged over $i$, the squared difference of the subtracted predictor from the reference mean is at most $C D(P_*\Vert Q_{*,1})/n$. Use the entropy chain rule on the initial row with Pinsker for the bounded marks. Likewise the average absolute error of the actual two-time products of $f_i$ relative to (5) is at most $C\sqrt{D(P_*\Vert Q_{*,1})/n}$ by product subadditivity and Pinsker. The same estimate holds for the means. Thus (4) with small enough tolerance gives
$$
         c(m)\ge c_0>0,\qquad
         c(t)=n^{-1}\sum_i E_P[g_i(0)g_i(t)] .                    \tag{6}
$$
Indeed one can subtract the reference means in the products first and charge each predictor error by Cauchy and stationarity. This step controls prediction from **all earlier modes**, including those in the same tile.

The function $c(t)$ is nonnegative and log convex on integer times from zero to $u$. In the real transfer eigenbasis each term is a sum of squared multiplier entries times $\lambda_a^t\lambda_b^{u-t}/Z_{s,u}$. Use the bounded row functions, with the zeroth power equal to identity at the endpoints. Thus $c(0)\le1$ and $c(B)\ge c_0^{B/m}$ by log convexity. The entropy chain rule against the opposite row now gives
$$
   I_B\ge c\sum_i E_P|E_P(g_i(0)\mid X_B,f_{<i}(0))|^2
             \ge c n\, c(B)^2 .                                   \tag{7}
$$
Use conditional Pinsker for $f_i$ and pair with $g_i(B)$, bounded by one. This is the predictor subtraction of [CR62 §1](critic62.md) used directly at finite thermal period. Using only the individual covariances of the $f_i$ would lose the count.

Apply (3) at the opposite row with $m=M$ whenever $B\ge H M$. For $8\le B\le H M$, [TP65 (1)](pressure65.md) gives a lower $c B^{-3}$ by choosing $\alpha$ smaller if needed, since the integral is at least $cB^{-3}$ on a ball of radius $1/B$ and $B^4\epsilon_\beta\le H^4\alpha^4$. This proves the pressure assertion of (1). In particular, by [BX64 (1)](boxes64.md), with fixed box radius $R$ the **signed complement** has the same leading coefficient as TP65 (2) on that window. It also retains a positive lower $c M^{-3}e^{-CB/M}$ for all $B\ge HM$ and sufficiently large $\beta$ depending on $R$, after decreasing $c$. Indeed the removed density has absolute value at most $e^{-c_R B}$, and $C/M<c_R/2$ eventually. The same leading coefficient holds for the slowly growing radii permitted in BX64. This does not settle the complement upper at a physical rate.

## 4. A lower on the exact endpoint for all longer periods

Use $m=M$ and $B\ge H M$. By (4) and the second difference of (5) there is at least one mode in the finite torus whose **uncentered** correlation $b(t)=E_P[f_i(0)f_i(t)]$ satisfies
$$
             b(2m)-2b(4m)+b(6m)\ge c_1>0 .                          \tag{8}
$$
The index can depend on the period and side. Write $O=\tau_1 f_i-\tau_{-1} f_i$. Its negative correlation is
$$
        A(t)=-E_P(O\,\tau_t O)=b(t-2)-2b(t)+b(t+2)
                  \qquad(2\le t\le u-2).
$$
It is nonnegative, symmetric and log convex by [DE64 §3](detect64.md), hence decreasing up to the midpoint. The left side of (8) equals $\sum_{j,k=0}^{m-1} A(4m+2(j-k))$. Consequently $A(2m)\ge c_1/m^2$. Also $A(m)\le C/m^2$ for large $m$. For example apply the same identity centered at $\lfloor m/2\rfloor$ with $\lfloor m/8\rfloor$ summands in each index. All times lie between 2 and $m$, and the second difference of $b$ costs at most four.

To use the endpoint comparison we need a uniform approximation **before** amplifying in time. At fixed $\beta$, up to translation there are only finitely many tile modes and the tile is fixed. Cut off each $f_i$ continuously near any non-tree link at the antipodal logarithm singularity. Conditional on the tree and all other raw links each such link has Haar density bounded by $e^{12\beta}$ even after the fixed rotations. A union bound makes the first-norm error arbitrarily small uniformly in $s,B$ at this $\beta$. The continuous cutoff can be invariant, using chord distance. Its value on the next row equals its value on the transported row by gauge invariance. Approximate that one-step mark uniformly by a finite averaged sum as in DE64 §2, including the gauge average. Make each of the two correlation errors below $c_1/(2m^2)$ at $m,2m$, using boundedness and the two first-norm errors. All choices are fixed at this coupling, over a finite list of shapes.

For the new odd mark $\widetilde O$ the corresponding $\widetilde A$ therefore satisfies $\widetilde A(2m)\ge c_1/(2m^2)$ and $\widetilde A(m)\le C'/m^2$. Its log convexity on the **same** circle gives
$$
       C_\beta j_{s,B}\ \ge\ \widetilde A(B)
         \ \ge\ \widetilde A(2m)
             \left(\frac{\widetilde A(2m)}{\widetilde A(m)}
                    \right)^{(B-2m)/m}.
$$
The first inequality is [DE64 (4)](detect64.md), taking the largest mark constant over the finite list. This proves (2) in the lower spatial limit. Approximating an exponentially small correlation directly at $B$ with a fixed additive tolerance would be invalid.

**Limitation.** The massless orders here stop at $M$. The exponential lower is compatible with both a massless tail and a positive edge of smaller order in lattice units. Even restricting the pressure to the complement cannot decide between them from (1). The entropy price in (4) becomes too large when $m^4\epsilon_\beta$ grows. No conclusion about a positive physical gap, total matched fields or a continuum vacuum follows.

[Controls](long65.py) and [log](LONG65.txt) test the product comparison at multiple packet counts, the predictor inequality, opposite-row entropy and the sign and time offsets in the two difference calculations.
