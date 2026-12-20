# CF106. Frozen plaquettes and a balanced false signal on the Wilson row

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic106. Same-family working argument, independent verification open. Ordinary pure isotropic four-dimensional Wilson SU(2) with probability Haar, spatial torus of side $n\ge8$, $\beta\ge2$, infinite time first. No empirical or framework input. Use [RE105](row105.md)'s $h_p=1-\operatorname{ReTr}(U_p)/2$, stationary row $\pi=\psi^2dx$ and true Perron-normalized transition $P$. The scans below consist of the RE105 updates on prescribed or independently randomized schedules, including the translated placements of [RU105](wrap105.md). Use
$$
 D_m(f)=\tfrac12 E_\pi(f(X_m)-f(X_0))^2
$$
for the scan. Throughout, a neutral function is invariant under all eight flat spatial center flips, in addition to ordinary gauge invariance.

## 1. The uniform scan test fails

If all cap budgets are at most $T<2\beta$, the scan fixes, for **each** spatial plaquette $p$, the label
$$
                  h_p\,\mathbf1_{\{\beta h_p>T\}} .                 \tag{1}
$$
A plaquette with an interior edge lies in that closed cube, and all its interior edges lie in that same cube. Indeed one transverse step from a strict coordinate can reach a boundary but cannot cross it. If the cube is erased, the spatial cap bounds the old and new $\beta h_p$ by $T$. Otherwise the trace is unchanged, including under fresh interior gauges. A wall-only plaquette cannot change. Thus (1) holds also with the optional infimum version of the flag. Strict positivity of the vacuum at fixed cutoff gives a nonatomic positive-mass part of this label, since an unconstrained Haar plaquette has a continuous half-trace density positive on $(-1,1)$. Its centered functions supply an infinite-dimensional neutral fixed space. In particular the infimum in RE105 §3 is zero for any number of the RU105 moves once $\beta>500000$.

Even allowing arbitrary positive budgets $t$ and sides $b$ at successive steps, for the **specific** subdensity (2) of RE105, the probability that one step changes $h_p$ with $\beta h_p>s$ at either endpoint is at most
$$
                         2e^{-7997s},\qquad s>0 .                    \tag{2}
$$
In fact the proof of RE105 (1), using [WG56 (2)](wallgauge56.md), gives
$q_z(u)\ge e^{-(3+8000b^2)t}H_z$ on $K_W$. It pairs the orientations of any good source with orientations of $u$ by Haar translation while keeping both rails fixed. Thus the posterior erasure probability at a cap point is at most
$$
   e_z(u)/q_z(u)\le e^{-(2000b^2-3)t}\le e^{-7997t}.
$$
Off the cap it is zero. The old trace is determined by $z,u$ for the only possible erasing cube. Conditioning on these variables averages the forced trial and residual draw over the raw orientations, as required for this posterior ratio. No upper bound conditional on a particular successful coin or orientation is used. A change from a high trace cost requires $t>s$. Apply stationarity and the reversible pair law of this **one** step to count the opposite endpoint. This proves (2) without reversibility of the entire scan. The larger infimum eraser is outside (2).

## 2. Many chances to see one defect

Take $1\le s\le 2\beta-1$. For a spatial plaquette $p$ choose one of its edges and condition on all remaining raw links, including those in the adjacent time steps. The law of that edge is proportional to $\exp(v\cdot x)$ on the unit three-sphere with $|v|\le6\beta$, because it occurs once in each of six faces. Equivalently one can use a finite stationary three-row segment with the actual vacuum at the ends. The event $\beta h_p\le s$ is a spherical cap about some unit vector. Its probability is maximized at fixed $|v|$ by aligning $v$ with the cap center. Integrate the density by superlevel sets, whose intersections with the aligned cap have maximal possible measure by nesting. Increasing the aligned concentration to $6\beta$ increases the cap probability by monotone likelihood ratio, or by taking the nonnegative covariance of two increasing functions of the same scalar product. Hence
$$
 \Pr(\beta h_p>s\mid\text{other links})
 \ge \frac{\int_{s/\beta}^{(s+1/2)/\beta}
       e^{-6\beta h}\sqrt{h(2-h)}\,dh}
      {\int_0^2 e^{-6\beta h}\sqrt{h(2-h)}\,dh}
 \ge c e^{-6s},\qquad c=e^{-3}/(2\sqrt2).                         \tag{3}
$$
On this interval the square root is at least $1/\sqrt{2\beta}$. The denominator is at most $\beta^{-3/2}$ by integrating $e^{-6\beta h}\sqrt{2h}$ to infinity.

Choose $N\le n\lfloor n/2\rfloor^2$ disjoint spatial $12$ squares, using even origins up to $n-2$ in both planar directions and any third coordinate. Let $U$ be the event that some selected square has $\beta h_p>s$, and $Y$ the index and exact trace of the first such square in a fixed order, with a separate null symbol off $U$. Iterating (3) gives
$$
 \pi(U^c)\le\exp(-cN e^{-6s}),\qquad
 \Pr(Y_m\ne Y_0)\le 2m e^{-7997s}.                                \tag{4}
$$
For the first estimate, failures on the other squares are measurable off the chosen edge. For the second, in each step count changes to the trace selected at the old endpoint, if any. The selected index is measurable given $z$ and **all** old quotient coordinates. The split for each cube still has posterior $e_z/q_z$ given these data by conditional factorization. Sum the old-endpoint bound of (2) weighted by the disjoint index probabilities to get $e^{-7997s}$. Count changes to the new selected trace by one-step reversibility. A change of label forces at least one of these changes, since the earlier of two distinct selected indices must have crossed the threshold. Sum over stationary steps. No independence between faces or successive steps is required. With budgets $t\le s$ the second bound improves to zero by (1), including for the infimum eraser.

## 3. Balanced signals with arbitrarily small physical return

Allow any measurable neutral row event $G$ with $d=\pi(G\cap U)>0$, including the entire row space. On $G\cap U$ the trace component of $Y$ has a nonatomic conditional distribution. Apply its conditional cumulative distribution function. The result is uniform on $[0,1]$ there. For each $k\ge1$ use $(-1)$ raised to its $k$th binary digit and extend by zero outside $G\cap U$. Divide by $\sqrt d$ to give $f_k$. These are orthonormal centered neutral row functions, with the two signs each of mass $d/2$. For every $k$,
$$
 D_m(f_k)\le\frac2d\big[\Pr(Y_m\ne Y_0)+2\pi(G^c)\big],
 \qquad \lim_{k\to\infty}\|P f_k\|_2=0.                            \tag{5}
$$
Indeed both endpoints inside $G$ with equal labels give equal values. The other cases cost at most $2/d$ in the half square. For the physical bound, multiplication by $\psi$ identifies $P$ with the compact normalized transfer, which has a bounded integral kernel at each finite cutoff. An orthonormal sequence converges weakly to zero and its image converges in norm to zero. For any fixed $u>0$ the norm of the spectral projection of $f_k$ onto $[u,1]$ is at most $\|Pf_k\|/u$. One may choose $k$ anew at each cutoff. No assertion is made about a normalized projection after an arbitrarily large physical wait.

For instance let $aj\to D_0>0$, $a\downarrow0$, $an\to\infty$, $m=O(j)$, $\limsup (\log j)/\beta<15994$, $s=(\log j+\log\log j)/7997$, $N=\lceil e^{7s}\rceil$. Then $s\le 2\beta-1$ eventually, there are enough disjoint squares and the right side of the second bound in (4) is $O(1/\log j)$. For any $\pi(G^c)=o(1)$, $d\to1$. Thus even after restricting the test functions to vanish on **any** deleted neutral set of vanishing stationary mass, the all-functions infimum tends to zero for the specified RE105 split. With fixed cap budget $T$, $\beta\to\infty$ and $n\to\infty$, take instead $s=\max(1,T)$ and $N\to\infty$. The labels are then exactly fixed with no rate restriction, including for the infimum eraser. With $G$ the entire space the signs in this last example give actual scan-invariant events of asymptotic mass $1/2$, each with physical one-step correlation tending to zero after centering and selecting sufficiently large $k$. Indeed its indicator equals $(\mathbf1_U+\sqrt d f_k)/2$, and $\operatorname{Var}(\mathbf1_U)\to0$.

**Arbitrary finite prior waits.** Without a support restriction on the *initial* signal or a lower bound on its surviving norm, testing only normalized outputs of a wait cannot repair the all-functions scan criterion. At each finite cutoff $P$ on the centered neutral gauge-invariant row space has zero kernel. Indeed multiplication by $\psi$ sends a nonzero such row to a nonzero vector. In the symmetric transfer multiply this vector by the strictly positive spatial half weight. The result $v$ is still gauge invariant, so integration of the rails acts by the identity gauge projection against $v$. The resulting quadratic form, up to a strictly positive scalar, uses the kernel
$
                       \exp(\beta\sum_e x_e\cdot y_e).
$
The uniformly convergent power expansion is a sum of Gram kernels of coordinate monomials with strictly positive coefficients. A zero form would force every polynomial moment of $v$ against product Haar to vanish. Polynomials are dense by compactness and separation of points, a contradiction. The centered neutral space reduces $P$ by the symmetries, hence $P^w$ has dense range there for every integer $w\ge0$ by self-adjointness.

Consequently, given any such $w$ and $f_k$ in (5), one can choose a centered neutral unit $g$ with $P^w g/\|P^w g\|$ arbitrarily close to $f_k$. Both $\sqrt{D_m}$ and $\|P\,\cdot\|$ are continuous in that norm, with Lipschitz constants at most $\sqrt2$ and one by stationarity and contraction. This works even for waits growing arbitrarily with cutoff, choosing $g$ anew and taking $G$ the entire space. Thus arbitrarily small scan loss and arbitrarily small physical one-step return can coexist after normalization. The surviving norm may be arbitrarily small. This does not describe the late-time behavior of one fixed initial signal.

## 4. A possible repair and its cost

Retire the uniform scan infimum as a goal for these schedules. Neither RE105 (3)–(5) nor RU105 (1) asserts this infimum is positive. An alternative test is
$$
 \inf_{f}\big(1-\|Pf\|^2+D_m(Pf)\big)\ge\gamma>0,                    \tag{6}
$$
on all centered gauge-invariant real unit vectors. By [PS105 (1)](period105.md) and RE105 (3) the left side is at most $(2+4m)(1-r)$ by testing the top centered eigenvalue $r>0$. The case $r=0$ needs no test. For $m=O(j)$ a common $\gamma$ would give a fixed physical loss on the full vacuum complement, hence also after every wait. The examples in (5) have a large first term when $k$ is chosen as above. The challenge is to separate genuine slow predictors, including coherent functions of many defects. No lower bound in (6), physical gap, vacuum uniqueness in a limit, nontrivial matching or continuum construction follows here.

At 595b260be3 read the slow-sector handoff, RE105, RU105, [CW105](critic105.md), PS105 and WG56 at the steps used. Default-branch search for “frozen plaquette cap” found no files. Open PR search for “Wilson frozen cap” returned #10114 and #10124 without this estimate in their summaries. For comparison, Mengxi Gao, Gareth O. Roberts and Andi Q. Wang, [Weak Poincaré inequalities for two-component Deterministic-scan Metropolis-within-Gibbs samplers](https://arxiv.org/pdf/2602.14692), §2 around (7), Theorem 3.2 and its proof (9), decompose a squared norm loss after an exact conditional projection and a reversible component. Their comparison needs a conditional Dirichlet lower via a convex profile. Here a nonconstant frozen cap label precludes such a strictly positive comparison to an update changing that label. Formula (6) uses a physical step and the actual endpoint half square directly. No external convergence theorem is invoked. [Finite tests](critic106.py) exercise the geometry and the distinction between a scan and a physical return.
