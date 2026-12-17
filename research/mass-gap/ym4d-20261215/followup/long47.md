# LW47. The improved window and the remaining slow sector

17 December 2026 UTC. Lead47 with scalecritic47, OpenAI GPT-6.3 Astra max. Working argument. Use the isotropic pure Wilson SU(2) hypotheses, variable bounded local readings, limit order and notation of [SW47](scale47.md). The new ingredient is the time-interval comparison of [CH47](chunk47.md) on the original tilted and reflected transfer. No separate mixed-volume upper enters. Independent verification remains open.

## Result

For $a=1/m\downarrow0$, $L=n/m\to\infty$, $T=j/m\sim C_*\log L$, $n,j$ even, let
$$
 H_i=\operatorname{Tr}\Pi_0 R^i,\quad Z_i=\operatorname{Tr}R^i,\quad
 g=\log Z_j,\quad D=1+\log Z_{n/2},\quad
 \mathcal V=\frac{L^{4/3}}{D^{5/3}\log L},\qquad \mathcal V_0=\frac{L^{4/3}}{\log L}.
$$
Here $R$ is the original stationary physical transfer divided by its true top, the constant is included, and the coupling stays fixed across all rectangles. With $J,A_*(q)$ of [SW47 §1](scale47.md), use
$$
 \boxed{\quad g=O(\log L),\quad J\le L^\gamma\quad(0\le\gamma<4/3
             \ \text{fixed}),\quad A_*(q)=o(\mathcal V).\quad}         \tag{1}
$$
Then SW47 (7) holds, including its uniform absolute comparison after an additional arbitrary wait. Its matching conclusions hold through $qT$. In particular:

* If $H_j=O(1)$, every diverging physical wait $B$ with $\log(1+B)=o(\mathcal V_0)$ retains the **full** limiting zero atom of every positive-time matched bounded local prediction.
* At this same bounded heat, $-\log(1-r^j)=o(\mathcal V_0)$ suffices for simplicity, with $r$ the largest flat-neutral eigenvalue of $R$ off the vacuum. More generally (1) at $q=\infty$ suffices. The matched vacuum complement then has physical edge at least $3/C_*$. For every vector there, a fixed physical increment $\tau>0$ reduces its surviving norm by a factor at most $e^{-3\tau/C_*}$ after **any** wait.
* Under bounded heat alone, apply [VS47 (1)–(4)](visible47.md) with $\mathcal V_0$ in place of $L$ in the exponential window and its charge error. If $k_0$ independent invariant vectors survive, the actual spectral projection $\Pi_0{\bf1}_{[1-\exp(-c\mathcal V_0),1]}(R^j)$ contains a $k_0$-dimensional subspace with $\|\psi\|_1\ge\eta\|\psi\|_2$ for every combination, for some fixed $c,\eta>0$ and all late cutoffs. The lower bound on the whole subspace is important when individual eigenvectors can be rotated. The period ratio in VS47 §2 can have logarithm $o(\mathcal V_0)$.

## Checking the scales

Keep $0<\delta<1/4$, $t\ge1$ fixed, and the ZC46 cube used by SW47, of even pitch $p_0$ sufficiently large and physical size $r_0p_0/m$, with $r_0\asymp_t L/D$. Take the leading constant in the choice of dyadic $r_0$ sufficiently small that $r_0p_0\le n/2$ and all marked spatial spans are strictly below $n/2$. Put
$$
 b_0=\mathcal V/L,\quad b=\lfloor\epsilon b_0\rfloor,\quad
 K_0=(r_0^2/L)^{1/3},\qquad k=\lfloor bn/(2j)\rfloor.
$$
We have $D\le1+g=O(\log L)$, $b_0\to\infty$ and
$$
 K_0\asymp_t b_0 D\log L,\qquad
 b(g+\log L)=O_t(\epsilon K_0),\qquad
 \frac{r_0 K_0}{\log L}\asymp_t\mathcal V,\qquad
             k\asymp_{\epsilon,C_*}\mathcal V/\log L.                 \tag{2}
$$
For each lag $h=d+vj$, $0\le v<k$, the full time span $h+d$ fits inside $bn$. Use [SC47 (1)–(4)](scalecritic47.md) in the order of SW47 §2. On the one-short-side torus, CH47 gives for each plane event $A_i$ of SW47 (4)
$$
 \log[Z_p(2bn,2n,2n)\,Q_{2bn,2n,p,2n}(A_i)]
         \le C b(g+\log L)-c_\delta K_0\le -c_\delta K_0/2              \tag{3}
$$
for sufficiently small **fixed** $\epsilon$, where $p=6j$. The cost of a block of up to $n/4$ steps is paid $O(b)$ times. The exponent of the plane deviation in (3) is independent of $b$ because its exponential moment is tested after splitting the lag, with a **linear** exponential in the absolute block change. A union bound that reduces the threshold in each block to order $1/b$ would lose this gain.

In one of the $O(\log L)$ classes, at least a fixed fraction of $M\asymp r_0/\log L$ plane events must occur. Absorb $2^M$, the extra trace gap, the enlargement factor and the class count, then use the fixed root $1/32$ as in SW47. Equation (5) there follows with $\mathcal V$ replacing $\mathcal U$. At an omitted spectral point,
$$
 \log((k-1)/J)\ge(4/3-\gamma-o(1))\log L
$$
if $J>0$. The zero case gives zero remainder. Since $J\le A_*(q)$, the entire estimate SW47 (6) tends to zero. SW47 §3 now applies with these parameters. For clarity, the cutoff limit at fixed $\delta,t$ comes before $\delta\downarrow0$, then $t\to\infty$. The average does not depend on $\delta$ despite the choice of interpolation degree. Positive-time Gram convergence and strong continuity enter only in identifying the limiting atom at the delay $L^2$ and passing to the matched completion. The edge away from zero is the separate [RR46 (2)](rows46.md) bound. The extension of VS47 follows by taking $q=\lceil L e^{c_m\mathcal V_0}\rceil$ for $c_m\downarrow0$ in its contradiction argument.

## What could defeat this method?

A spatially identical fair sign of physical energy $\exp(-L^{13/10})$ satisfies the scalar test (1) for infinite $q$ and violates the required stationary change probability of order $\exp(-c\mathcal V_0)$ at fixed positive physical lag. It lies beyond the preceding SW47 range and fails this Wilson input. A sign of energy $\exp(-L^2)$ remains a counterexample to inferring a simple limiting vacuum from these finite-lag probabilities and bounded heat alone. It fails the infinite budget. A uniform sign with fixed positive physical energy, read identically at every site, can also fail that spatial probability test. The geometry is essential even when testing a gapped comparison. The independent gapped bits in SW47 pass the heat criterion, and the free massless Bose comparison violates $g=O(\log L)$, even omitting zero momentum.

No finite-lag absolute estimate can by itself discard a small but nonzero overlap in a normalized cutoff signal. At the actual positive [MC35](matching35.md) calibration, prove the original thermal upper and bound the surviving local spectral overlap in the displayed window. The [VS47](visible47.md) tests allow rare directions. The [SL47 (12)](lag47.md) near-two and half-swap tests are stronger sufficient targets when their calibrated inputs hold. The compactness and construction obligations remain. This is a statement about a specified matched local completion, with no claim of coverage of additional sectors or groups.

[Finite checks](long47.py) · [output](LONG47.txt). Uses [the round prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md) and the listed sources. No measured input is used.
