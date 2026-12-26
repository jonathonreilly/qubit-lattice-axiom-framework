# IP191. A conditional information test on bounded physical boxes

26 December 2026 UTC. Working proof. One-sided residuals between **offset** reflection planes remove the need to match currents. The price is smaller than the shared bridge cost, and no rate of exterior decorrelation is required. Neither the needed information upper nor a nontrivial continuum construction has been established.

## 1. The estimate

Use the ordinary four-dimensional isotropic SU(2) Wilson law of [GD191](geodesic191.md), with $2j$ time steps, even spatial side $s\ge8$, $j\ge16$, probability Haar, exponent $\beta$ times the plaquette half traces. The symmetric positive transfer $T$ includes both spatial half factors, temporal links integrated, and division by its Perron value. Write $K_l=T^l$ for its kernels, $X_l$ for the spatial rows, and
$$
 a=\lfloor j/4\rfloor,\quad g=\lfloor j/2\rfloor,\quad
 1\le r\le j-g,\quad Z=X_{r+g},\quad Z'=X_{r+g-j}.
$$
The two reflection rows $Z,Z'$ are at opposite points of the circle. The row $X_0$ for prediction is generally **neither** of them. For simplicity take $r<j-g$. Put
$$
 Q=I(X_r;Z\mid X_0),\qquad
 H_a=E\log\frac{\sqrt{K_{2a}(X_0,X_0)K_{2a}(X_j,X_j)}}{K_j(X_0,X_j)} .
$$
Use $n$ spatial translates $F_i$ of a real gauge invariant $|F|\le1$ on the time segment $[0,r]$ with the incident temporal links of those steps. They can occupy a short final portion only. Conditional on the configuration draw independent signs $S_i$ of means $F_i$ and set
$$
 p_i=E[S_i\mid X_0,S_{<i}],\quad
 P_i=E[p_i\mid\text{configuration}],\qquad D_i=F_i-P_i,\qquad
 e^2=n^{-1}\sum_i E P_i^2 .
$$
Average over private coins in $P_i$ with the field fixed. These are functions of the same slab. Gauge invariance of the predictors follows by invariance of the conditional integrals, taking versions by gauge averaging when needed. Denote by $B_A(l)$ the ordinary circle return of a slab mark $A$ against its time reversal across its final face $r$, with an extra empty gap of $l$ steps after that face. Thus at zero gap the two words share the row $X_r$. For $0<l\le 2g$,
$$
 \boxed{\quad
 0\le Q\le H_a\le \log\frac{\operatorname{Tr}T^{2a}}{\operatorname{Tr}T^{2j}},
 \qquad
 \sqrt{B_F(l)}\le e+\min(1,2Q/n)^{\,l/(4g)} .
 \quad}                                                            \tag{1}
$$
Only the averaged prediction cost $e$ is needed. If all earlier observations and $X_0$ lie outside a spacetime box about the support of each $F_i$, then
$$
 e^2\le n^{-1}\sum_i E|E(F_i\mid\text{exterior of its box})|^2.     \tag{2}
$$
The conditioning includes all exterior links. This follows by Jensen and conditional projection, adding the independent coins for the earlier signs. One can use several directions of ordering with the same inequality. No conditional independence of the spatial sites is used.

### Proof

For $1\le t\le2j$ put $b_t=E\log K_t(X_0,X_t)$, with the diagonal at $2j$. As in [PI147i §2](pin147i.md), $b_t$ is nonincreasing. Indeed if $\psi$ is the positive Perron eigenfunction, the transition kernel $K_h(x,y)\psi(y)/\psi(x)$ defines the forward chain. Relative to that chain started from the actual row marginal, the circle prefix of length $u<2j$ has log likelihood
$$
 \log K_{2j-u}(X_u,X_0)-\log K_{2j}(X_0,X_0)
                 +\log\psi(X_0)-\log\psi(X_u).
$$
Its mean is $b_{2j-u}-b_{2j}$ by stationarity and increases with $u$ by projection. All densities needed here are positive continuous on compact spaces at each fixed lattice. The bridge density and the two segment marginals give exactly
$$
 Q=b_g-b_{r+g}+b_{2j}-b_{2j-r}\le b_g-b_j\le H_a .
$$
The last inequality uses Cauchy and contraction between two lengths $a$ since $g\ge2a$. The trace upper is [RC190 (1)](relative190.md).

At gap $2g$ the two copies in the return are on the two conditionally independent arms from $Z'$ to $Z$, reversed into the same orientation. This gives the first equality below. Put $U_i=S_i-p_i$. Then
$$
 \begin{aligned}
 \sum_i B_{D_i}(2g)
 &=\sum_i E|E(U_i\mid Z,Z')|^2\\
 &\le \sum_i E|E(S_i\mid X_0,S_{<i},Z)-p_i|^2\\
 &\le 2 I(S;Z\mid X_0)\le 2 Q.                                    \tag{3}
 \end{aligned}
$$
For the first inequality enlarge the conditioning by $X_0,S_{<i}$. The two rows $X_0,Z$ screen the segment between them from $Z'$, including the fresh coins. For the second, Pinsker for each binary conditional distribution and the chain rule use the **same ordered prefix**. For the last step $X_0,X_r$ screen the signs from $Z$. The reverse arm may contain the reflected copies of the signs but no coins are shared.

For a real mark $A$ let $M_A$ be its integrated $r$-step kernel with the normalization of $T^r$. In a real transfer eigenbasis,
$$
 B_A(l)=\frac{\sum_{b,c}|(M_A)_{bc}|^2\lambda_c^l\lambda_b^{2j-2r-l}}
                   {\operatorname{Tr}T^{2j}} .                     \tag{4}
$$
Both exponents are nonnegative on the interval used, with zeroth powers the identity. Thus the square root is a seminorm and the **average** of such returns is log convex by Hölder. Also $B_A(l)\le E A^2$ by raw Cauchy. In particular $E D_i^2\le E U_i^2\le1$. Interpolate the average for $D_i$ between zero and (3). Apply the triangle inequality for (4) in direct sum with normalized counting over $i$ and use translation invariance for the $F_i$. This proves (1). Centering is unnecessary in the finite inequality.

Compared with [PI147i (3)](pin147i.md), the prediction row is interior to each arm and the two observations need no odd subtraction. This saves a square root in the endpoint return. [AR60 (1)](array60.md) uses separate spatial heat bounds. Here the qualitative term (2) replaces them. Relative to [GA30.5](activation30.md#limits-and-discrimination), neither spatial differencing nor a stationary long-time limit at the cutoff is used. The estimate applies to a bounded physical word directly, without a derivative or smoothness hypothesis.

## 2. Physical scope and an actual fixed-coupling consequence

Take $m\to\infty$ inverse spacing, $L=s/m\to\infty$, $j/m\sim C_*\log L$ for $C_*>0$ on one trajectory, and $r=a$. Each centered bounded mark occupies fixed bounded physical widths and ends at $r$. Put centers at pitch $2j$ in each spatial direction, $n=\lfloor s/(2j)\rfloor^3=L^{3+o(1)}$. For large $L$ the growing boxes of radius $\lfloor r/2\rfloor$ about these final locations contain the marks and exclude both the previous marks and $X_0$. Suppose
$$
        Q\le L^{\delta+o(1)},\quad 0\le\delta<3,\qquad e=o(1).       \tag{5}
$$
The first can follow from the larger $H_a$. The second is per family, with no exponential or polynomial rate. A sufficient test is the vanishing of the right side of (2), or its vanishing in the successive orders of lattice limits and increasing fixed physical box radius by monotonicity of projection. For $l/m\to t>0$, (1) gives
$$
            \limsup B_F(l)\le \exp[-(3-\delta)t/C_*].             \tag{6}
$$
A different fixed bound on the mark multiplies (6) by its square. An iterated mesh then volume limit works if the inner limit bounds are uniform as required by (5). There is no exchange of an infinite wait with the lattice limit. On a matched nonnegative self-adjoint Hamiltonian, convergence of these returns at fixed times, followed by $t\to\infty$, excludes all weight in $[0,\gamma)$, $\gamma=(3-\delta)/C_*$. Any nonzero weight strictly below $\gamma$, however small, gives an eventual contradiction. If the centered vectors and the identified constant are total on that **same** construction, the vacuum is simple and for every vector perpendicular to it
$$
       \|e^{-(t+h)H}v\|\le e^{-\gamma h}\|e^{-tH}v\|,
                          \qquad t\ge0,\ h>0 .
$$
Nonzero matching, totality and (5) are open. If only differences in time satisfy the test then a zero sector remains possible.

At **fixed** $\beta$ set $m=1$ and take any periodic local limit along these logarithmic circles satisfying just the first bound in (5). Assuming [ET54 (1)](tail54.md) on its CU52 inputs, the full exterior tail equals joint translation invariants. For each bounded continuous local gauge-invariant future mark $A$, use $F=(\tau_1 A-A)/(2\|A\|_\infty)$ when nonzero. Its conditional expectation on that tail vanishes. On any fixed box the finite conditional expectation is the same continuous function of finitely many boundary links by the Wilson conditional equations. Its second moment passes to the local limit. Increase the fixed box and use reverse martingale convergence, then (2) by nesting. Thus (6) excludes the open band $(0,\gamma)$ for all $A$ in the reflected reconstruction, since time differencing multiplies by $e^{-E}-1$. Continuous future words are dense in that local completion. On a jointly ergodic limit use centered $A$ directly to include zero. The unproved information upper is still necessary for this argument. Fixed-coupling tail triviality does not give uniform control through refinement.

## 3. Failure tests

The **smaller** quantity $Q$ fails (5) for the massless lattice field of RC190 §3, with spatial zero mode omitted. For one real oscillator set $\rho(t)=\cosh((j-t)\omega)/\cosh(j\omega)$, its circle correlation by completing the Gaussian square. The partial correlation of $X_r,Z$ given $X_0$ has numerator
$$
 \rho(g)-\rho(r)\rho(r+g)
         =\frac{\sinh(r\omega)\sinh((2j-r-g)\omega)}{\cosh^2(j\omega)}
$$
and denominator $\sqrt{(1-\rho(r)^2)(1-\rho(r+g)^2)}\le1$. On $1\le j\omega\le2$ with $r=a$ it is bounded below by an absolute positive constant. A partial correlation $u$ contributes $-\tfrac12\log(1-u^2)$ by Gaussian conditional entropy. At least $c(s/j)^3$ independent real modes lie there, so $Q\ge c' L^3/\log^3 L$. The independent massive bits of RC190 §3 pass the first test by the trace upper, and local centered marks on those bits have decaying exterior prediction by the two-state transition formula. An independent static bit adds nothing to $Q$ but its own centered sign has $e=1$ because $X_0$ reveals it. This tests the second hypothesis and the danger of assuming coverage. A bit of energy $L^{-2}$ contributes at most $\log 2$ and its initial row predicts its sign after $O(\log L)$ physical time with error tending to zero. It too can defeat the second hypothesis.

[Finite checks](offset191.py) use the actual arm products of a positive finite chain, prefix predictions, the conditional information identity, an incorrect shared coin and the Gaussian partial correlation. They confer no independent standing. Next bound the conditional information in (5) directly, retaining the negative term $b_{2j}-b_{2j-r}$, and test exterior prediction on the same matched family. A lower of order $L^{3-o(1)}$ for $Q$ defeats this heat test even if the measured signs were selected badly.
