# Round 67. Conditional Wilson forces and the heat of a spatial row

19 December 2026 UTC. Pushed input e910282884238c387c9ebce9c8fbb735daff8f69. Rules and science on main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9. Work through [0058f2b](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/0058f2b84f320e647c70e4b5f2e424d4b4bccd76). Provider OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. One integration writer. Working arguments and finite self-checks, independent verification and audit open. No framework axiom, empirical premise or priority claim. The [contract](../../../../.claude/science/physics-loops/ym4d-gap-20261215/GOAL.md) remains open.

## Handoff

Start with [BT67](bootstrap67.md). On ordinary four-dimensional SU(2) Wilson tori with the half-trace convention, use $p=2B=4d$, $N=3s^3$ spatial links and pins $X,Y,Z$ at $0,d,2d$. Put
$$
  J=\log(2\beta),\quad m_\beta=\beta^{1/6}J^{-1/3},\quad
  r=\min(s,p,m_\beta),\quad \delta=I(A;Y\mid X,Z)/N
$$
for the first step $A$ including temporal links. For large even sides and periods and large $\beta$, the full prediction change $v=E(u_A\mid X,Y,Z)-E(u_A\mid X,Z)$ and two-pin covariance $\Sigma=\operatorname{Cov}(u_A\mid X,Z)$ satisfy
$$
 \frac{j(0)}\beta+\frac{E[v^t\Sigma v]}{\beta^2 N}+\delta\le C r^{-4},
 \qquad j(0)/\beta\le C\{\delta^{7/10}+r^{-2}\sqrt\delta\}.
$$
Here $N j(0)=2 E|v|^2$. The variance bound includes the exceptional directions of [DR66](direction66.md). It still lacks a comparison to the actual $E|v|^2$ at arbitrarily late times. [LC66](local66.md)'s obstruction to a fast rate uses a comparable lattice length, with its own larger box requirements.

For $G_p=\log\operatorname{Tr}(T/\|T\|)^p$ the following also holds at large even $p$ without divisibility by four.
$$
       \frac{G_p+p(G_p-G_{p+2})}{s^3}\le
       C\left\{\frac{\log(2r)}{r^2}+\frac{J\log^3(2r)}{r^3}\right\}.
$$
In particular for $B,s\ge C m_\beta$, the four-pin experiment gives
$$
   0\le(G_{B-2}-G_{2B})/s^3\le C\beta^{-1/3}J^{5/3},\qquad
   \delta\le C\min\{\beta^{-2/3}J^{4/3},\beta^{-1/3}J^{5/3}/B\}.
$$
These improve the late-time upper estimates of [round 66](sources66.md) in their coupling dependence. Retain its sharper powers and coefficients where applicable. The improvement does not fix the time asymptotic at any one coupling. Take the minimum with [PA66 (3)](pair66.md) using the actual decrease whenever available.

## Derivation and checks to request

1. [VA67](variance67.md) centers a weighted divergence separately on the two conditionally independent arcs. It bounds the trace $\operatorname{tr}(\Sigma^2)$ and the weighted price on arbitrary subsets, including a tail estimate for rare pin events. The direction may read every starting link.
2. [SH67](shell67.md) uses time reflection and sums the different spatial weights by a bound on the negative correlations at even lags. [WA67](ward67.md) pairs Green functions across the pinned plane, removes interior variations and estimates the resulting local mark and its derivative. [LT67](long67.md) pays for its full Jacobian. A spatially ordered prediction alone would miss that cost.
3. [KL67](kernel67.md) keeps just the forward half of the same identity. The spatial curl on the bottom face gives a deterministic boundary term. This yields a common Gaussian comparison for the transported next step, including a positive precision for every starting field. The chart Jacobian has a singular derivative at the antipode.
4. [HT67](heat67.md) uses the conditional score on the starting row itself. The affine trial need not give a positive matrix. The large displacements on opposite edges of a face have to be paired before Taylor estimation. [FT67](finite67.md) removes the spatial limit by a finite martingale estimate for the fourth moment of a rectangle. Its shared Gaussian direction attains the square-root loss in the entropy argument. [BT67](bootstrap67.md) first uses the weaker fourth moment length to improve the starting estimates. Only then is the rectangle argument repeated.
5. [ST67](strict67.md) excludes the coincident spatial cell from the opposite row at a price controlled by its two neighbours in time. A positive residual in the spatial-limit heat would already have to appear in the strictly earlier lists with any common ordering of cells of bounded size. The coefficient degenerates for growing cells. An infinite earlier list cannot be shortened to a fixed local patch by this calculation.

## Remaining attack

First target the decline at **fixed** coupling beyond $m_\beta$. The full entropy cost at one period keeps contributions shared by the two periods. In particular, reusing HT67 (3) separately always pays the entire coarse-link term, even if it is independent of the period. Try estimating the difference of conditional entropies on the same coarse record before taking absolute values. A second test is to use the projected nonlinear errors in WA67 (5) on successive annuli, retaining the cancellation of the deterministic bottom term. Taking absolute norms before projection costs $R\log(2R)/\sqrt\beta$ in BT67, which grows with radius. Even eliminating that error would leave a massless fourth power. Require an actual positive exponential rate and then a calibrated lower on it. No nontrivial total continuum field identification or unique vacuum has been obtained. Detailed check requests are in [the active part](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md).

## Sources, failure record and reproduction

The branch and main searches covered Wilson thermal pressure, opposite rows, residual entropy, the starting force, conditional covariance and heat derivatives. The open-PR screen included YM4D and related pressure and information terms. I read [PR 10132 at 164ef273](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/164ef273bc564e7137b3da24c88102faf946f0fd/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md#interleaved), especially (708), (721)–(724), (733)–(739), (1068)–(1075) and (1206)–(1209). The last identity keeps arbitrarily distant transverse variables, including on the earlier side of the cut. Moving the perpendicular plane away leaves an infinite strip of those variables. I could not remove it. ST67 takes the two-row interleaving idea to finite circles and supplies the argument directly. No existence or uniqueness conclusion is imported. [Van Handel's filtering counterexample, abstract](https://arxiv.org/abs/1009.0507) is a warning against exchanging intersection and conditioning using unconditioned tail triviality. Its model is different. [Jaffe and Witten, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) sets the larger continuum problem for every compact simple gauge group.

Run [check67.py](check67.py) and [period67.py](period67.py) in this directory with assertions enabled, Python 3.12.8, NumPy 2.4.1, bytecode disabled and warnings as errors. Use the repository preflight and numeric lock, nice 10 or higher, and one thread for OpenBLAS, OpenMP, MKL and Accelerate. Both replays matched [CHECK67.txt](CHECK67.txt) and [PERIOD67.txt](PERIOD67.txt) byte for byte. Reported peak resident sets were below 44 MB. The numeric lock was released.

The initial determinant calculation warned of division by zero at dimensions 32 and 128. The smallest eigenvalue was one. Cholesky reproduced the analytic log determinant. Subtracting two close inverses then missed the scaled tolerance at 128. Factoring the difference through the covariance difference passed at the original tolerance. The first strict-prefix control dropped the opposite row from the one-neighbour information. The reverse arc prevents that simplification and the failure is retained as a negative control. These finite checks cover signs, incidence, conditional projections, entropy algebra, small trees and scale sums. They do not verify the estimates or the continuum limits. Earlier rounds were not rerun. No PR or merge.
