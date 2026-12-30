# BP302. A linear pressure error for the ordered scalar levels

30 December 2026 UTC. Working proof on [PE55 §1](period55.md), [NS110a §§2–3](neutral110full.md), [VG264 §§1–2](vacuum264.md) and the support argument in [RM302 §2](critic302.md). [Finite checks](extension302.py). Same-family work, no independent verification. No heat assumption or empirical premise.

## 1. What has to be small

Use ordinary isotropic pure Wilson SU(2) in four dimensions with probability Haar and action $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, $0<\beta<\infty$ the same on each comparison. On an even periodic spatial side $s\ge8$ let $R$ be the stationary transfer with integrated temporal links, both spatial half actions and the true Perron divisor $\lambda_s$. Its stationary row law is $\pi$. Set
$$
 d=\log\lambda_s-s^3P_\infty,\qquad \eta=1-e^{-d},
$$
using the ordinary bulk log pressure per site. By PE55, $d\ge0$. Restrict to the real subspace invariant under vertex gauges, flat flips, all spatial translations and the full cubic group. Let $1=r_0>r_1\ge r_2\ge\cdots\ge0$ be the eigenvalues **in this subspace**, counted with multiplicities, and $g_j=1-r_j$. Positivity in operator order, compactness and simplicity at fixed cutoff are as in NS110a.

On any stationary infinite-volume Wilson Gibbs law let $\Pi$ condition on joint translation invariants. For $b\ge2$ real gauge-invariant readings $f_i$ of raw second norm at most one on a common even $w$-cube put $\gamma=\lambda_{\min}(\langle\Pi f_i,\Pi f_j\rangle)$. Then
$$
 \boxed{\qquad
 \sqrt\gamma\,[1-2\eta/g_{b-1}-18wd]_+\le C_b w/s .
 \qquad}                                                           \tag{1}
$$
For readings on one time row the $18wd$ term can be omitted. At $b=2$ with a constant and a centered unit, $\gamma$ is the invariant variance. The duration error in [NS110a (1)](neutral110full.md) was $2\sqrt{wd}$. Here it is linear and the coefficient two on the pressure ratio stays fixed for arbitrary $b$. Only the **vacuum** question is addressed by (1).

## 2. Disjoint readings and a common transition law

Assume $\gamma>0$ and $w/s$ small, otherwise the estimate is immediate after enlarging $C_b$. Apply RM302 (2) and the first conditioning of its §2 directly to $f=(f_j)$. It gives $b$ stationary Gibbs laws with
$$
 |\Pi f-a_i|<\delta t_i/8,\quad E|f|^2\le4t_i^2,\quad
 |a_i-a_j|>\delta(t_i+t_j),\quad \delta=\sqrt{\gamma/(18(b+1))}.
$$
The centers $a_i$ are real vectors and $t_i\ge1$. Each law has the symmetries of VG264 §1, also after conditioning on any invariant event. These laws need no lower bound on their prior probabilities.

Take the NS110a stationary extensions $Q_i$ on the same auxiliary cube and write $l_i\ge0$ for the square roots of their row densities against $\pi$. They are units in the stated scalar subspace. The extension proof works here without ergodicity. It uses stationarity and the Gibbs property for the tiling, and the spatial symmetries to retain all eight octant histories before mixing grid placements. For the ordinary stationary path law $P$ including transition data, any mixture $Q$ of these extensions with row root $h$ satisfies
$$
 D(Q_{[0,t]}\Vert h(X_0)h(X_t)P_{[0,t]})\le td\qquad(t\ge1).          \tag{2}
$$
Use convexity first with reference $h(X_0)^2P$ which mixes linearly, then stationarity and finite row entropy to replace one factor by the terminal root. This is PE55's subprobability convention. Consequently for $\mathcal E_t(h)=\langle h,(I-R^t)h\rangle$ we have $\mathcal E_t(h)\le1-e^{-td}$ by normalizing the reference.

There are disjoint path events $A_i$ on $[0,w]$ with
$$
 \sqrt{Q_i(A_i^c)}\le e,\qquad e=C_b w/(s\sqrt\gamma).
$$
Use NS110a's seven spatial boxes of side $s/40$ along the diagonal. Average $f$ in each at stride $w$ in the three spatial axes. For a safe box the mean has squared distance to $\Pi f$ in its own infinite law at most $C(w/s)^2 E|f|^2$. Indeed the covariance after subtracting the invariant pairing is bounded by $C(1+k)^{-2}E|f|^2$ at grid distance $k$ by reflection in a maximally separated coordinate and the spectral Cauchy estimate of VG264 §2, as in RM302 §3. Sum $O((1+k)^2)$ neighbors per three-dimensional shell against the normalized weights. Require at least four means to be within $\delta t_i/2$ of $a_i$. At every displaced grid at least four boxes are safe, and each reproduces its own octant marginal. Chebyshev and a union bound give the claim. Two different labels cannot both pass, as their majorities share a box. No independence across these votes is used.


## 3. One odd map for all the labels

For $c\in S^{b-1}$ and $c_i^\pm=\max(\pm c_i,0)$ form the actual scalar row function
$$
 F(c)=\left(\sum_i(c_i^+)^2l_i^2\right)^{1/2}
       -\left(\sum_i(c_i^-)^2l_i^2\right)^{1/2}.
$$
It is odd and continuous in second norm by the reverse triangle inequality on each list. Take its inner products with the first $b-1$ real eigenvectors starting with the vacuum. By Borsuk–Ulam some $c$ makes all these numbers zero. We use the odd zero statement on $S^{b-1}\to\mathbb R^{b-1}$. See Allen Hatcher, [Algebraic Topology, Proposition 2B.6 and Corollary 2B.7, pp. 174–176](https://pi.math.cornell.edu/~hatcher/AT/AT-doublepage.pdf#page=93). The mod-two transfer sequences give odd degree for an odd self-map. A nowhere-zero odd map after normalization restricts to such a map on the equator yet extends over a hemisphere. For $b=2$ the intermediate value theorem suffices.

Write $\sigma=\|c^+\|$, $\tau=\|c^-\|$. Both are positive by orthogonality to the constant. Thus $F=\sigma h_+-\tau h_-$ with $h_\pm$ row roots of mixtures with weights $(c_i^\pm)^2/\|c^\pm\|^2$. In particular (2) applies to both. The unions $A_\pm$ of events for indices of each sign are disjoint with respective failure probabilities at most $e^2$ under their mixtures.

Put $y=2\sigma\tau\langle h_+,h_-\rangle$, so $\|F\|^2=1-y$. For every positive integer $t$,
$$
 (1-r_{b-1}^t)(1-y)\le\mathcal E_t(F)
 \le 2[\sigma^2\mathcal E_t(h_+)+\tau^2\mathcal E_t(h_-)] .         \tag{3}
$$
The upper bound uses the squared triangle inequality for the energy seminorm. This remains true if $F=0$. At one step it gives $1-2\eta/g_{b-1}\le y$. Single-row marks give $y\le2e$ by decomposing overlap at $A_+$ and applying Cauchy on each part, finishing that case.

## 4. Observe failure twice, then subtract energy

Let $K_i$ be the kernel of $R^w$ marked by $A_i$ for $i=+,-$, and $B_i=R^w-K_i$. Both are nonnegative kernels, possibly nonsymmetric. Put $x=wd$ and $D_i=2x-\mathcal E_{2w}(h_i)\ge0$. We have
$$
 \max(\|B_i h_i\|_2,\|B_i^*h_i\|_2)\le e+\sqrt{D_i} .               \tag{4}
$$
Indeed on the full interval of length $2w$ the squared distance between the root of the mixture law and that of $h_i(X_0)h_i(X_{2w})P$ is at most
$$
 1+\langle h_i,R^{2w}h_i\rangle-2e^{-x}\le 2x-\mathcal E_{2w}(h_i).
$$
Here (2) and Jensen lower bound the root overlap by $\exp(-x)$ and we retain the exact mass of the second law. The square $\|B_i h_i\|^2$ integrates this second law on failure on the right half and reflected failure on the left half, by the Markov property and reflection of the ordinary Wilson path. The mixture assigns the intersection probability at most $e^2$ by using the right half alone. Reverse the two marks for the adjoint and use the left half. The triangle inequality after restriction gives (4). No independence or time reflection of the mixture is needed.

Disjoint marks imply $R^w\le B_++B_-$ pointwise on kernels. By Cauchy on the energy form at $w$, $\mathcal E_w(h_i)\le x$, and (4), with $S=\sigma^2D_++\tau^2D_-$,
$$
 y\le x+2e+2\sigma\tau(\sqrt{D_+}+\sqrt{D_-})\le x+2e+2\sqrt S .
$$
In the last term pair $(\tau,\sigma)$ with $(\sigma\sqrt{D_+},\tau\sqrt{D_-})$. Suppose $g_{b-1}\ge2\eta$, else (1) is immediate. Then $r_{b-1}\le 2e^{-d}-1\le e^{-2d}$. By (3) at $t=2w$,
$$
 S\le2x-(1-e^{-4x})(1-y)/2\le4x^2+2xy .
$$
Consequently $y\le5x+2e+\sqrt{8xy}\le9x+2e+y/2$, hence $y\le18x+4e$. This proves (1). For a symmetric two-state jump with probability $q\in(0,1/2)$ each permanent pin costs $d=-\log(1-q)$ and $g_1=2q$, with disjoint roots. Thus two is sharp for this entropy comparison already at $b=2$, as in NS110a. The error constant is not claimed optimal.

## 5. Which limit this can test

Take inverse spacing $m\to\infty$, stationary time then unselected spatial limits at each fixed coupling, and the matched all-family positive-buffer depth limit of [SH229](shell229.md) as in RM302 §5. Keep its assumptions on converging means and Grams, raw norm control, density and identification. If on auxiliary even sides
$$
 M_*=1-2\eta/g_{b-1}>0,\qquad md+m/s=o(M_*),
$$
then $\dim\ker H<b$ in that completion. Indeed $b$ independent real projected generators could be chosen with common fixed physical support $w=O(m)$ and bounded raw norms, rescaled to raw units. The invariant Gram then has smallest eigenvalue bounded below by a positive constant, by the off-atom return estimate $C(1+T)^{-2}$ at fixed physical separation $T$ followed by $T\to\infty$, as in RM302 §5. This contradicts (1). With $b=2$ and the vacuum present this gives simplicity. This argument is conditional on the cited continuum and reflection inputs. It does not manufacture a total interacting match.

The scalar scales $m/s=md=\epsilon$, $M_*=\epsilon^{3/4}$ and $g_{b-1}=2\eta/(1-M_*)$ illustrate improvement on a $\sqrt{md}$ error. These are hypothetical numbers. With $d=0$, the simple-vacuum controls $r_1=e^{-\mu/m}$ for $\mu>0$ and $r_1=e^{-2\pi/s}$ with $s/m\to\infty$ both pass the vacuum test, while the second has vanishing loss on every fixed physical interval. A frozen scalar sign has zero loss already at finite size and violates the required positive denominator.

**Decision.** Test the scalar ratio on auxiliary sides at logarithmic running, alongside the alternative bulk test [SM302](scalar302.md). The linear duration error weakens the required margin. A separate estimate on all sectors and after arbitrary waits remains necessary for a physical edge. Searches of the default branch and open pull requests for the Wilson vacuum Borsuk–Ulam and two-arm pressure arguments returned no matches.
