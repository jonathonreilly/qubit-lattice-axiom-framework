# Fixed-energy approximation of buffered Wilson readings

21 December 2026 UTC. A working **conditional** consequence of [G4 §4](four138.md) and [NF138 §§1–3](match138.md). The hypothesis is open. Same-family review, no independent verification. The new question relative to the finite covers in [PC46](compact46.md) and polynomial shells in [WD139](degrees139.md) is the rate of linear approximation for a fixed physical energy band.

## 1. A delayed trace on growing boxes

Use the original pure isotropic Wilson SU(2) transfer in four dimensions, probability Haar, both spatial half actions and vertex projection, divided by the actual top on each spatial rectangle. Let $P_0$ project onto flat-sign invariants. At fixed cutoff suppose $\theta(M)=\operatorname{Tr}P_0R^M-1\le1/4$ on the four sorted boxes from $\{n,4n\}^3$, $8\mid M$, $8\le M\le n/32$, $n$ even. Take the infinite-volume translation-invariant Gibbs law at this cutoff by NF138, denoted by $\mu_m$. Along refinement assume spacing $1/m$ and
$$
              0<a\le M/m\le A,\qquad n/m\le B<\infty .
$$
For $j\ge0$ put $N_j=16\cdot 2^j n$ and $t_j=(128+32j)M$. Then
$$
                  \theta(t_j)\le10^{-12}
              \quad\text{on }[N_j,4N_j]^3.                         \tag{1}
$$
Here and below the intervals are for the integer side lengths. At $j=0$ use G4 at scale index four, $17^{-3}e^{-40}<10^{-12}$. On the whole old band, taking roots in G4 at its original time $8M\,2^{j+4}$ already gives a norm bound $e^{-5/(16M)}$ on the neutral complement. At $x=t_{j+1}$ the excess therefore gains $e^{-10}$ by adding $32M$. Use the three extensions of G4 §4, each at price $17$. Indeed $x\le N_j/2$ since $160+32j\le256\cdot2^j$, $17^2\cdot10^{-12}<10^{-7}$ and $17^3e^{-10}<1$. This proves (1). The additive increase in time is important for rank.

## 2. Fixed-energy maps

Use one common free ultralimit of the infinite-volume reflected Grams, with constants and all fixed time translations included, and the strictly buffered Hilbert completion of NF138. Denote its generator by $H$. This choice does not assert uniqueness of the refinement. For $0<b<W$, let $X_\infty$ be the Banach space of complex gauge-invariant local sequences on
$[-Wm,Wm]^3\times[bm,Wm]$ with the uniform supremum norm. Write $A_KF=1_{[0,K]}(H)[F]$ for fixed $K\ge0$, and $a_l$ for the infimum of the operator-norm errors of maps of rank strictly less than $l$. Then
$$
 a_l(A_K)\le C_K\exp\{-c_K\, l^{\log 2/[32A(K+1)]}\}.               \tag{2}
$$
Constants may depend on support, buffer and size bounds.

Indeed at $N=N_j,L=N_j$ the **original** G4 trace and pressure bounds and NF138 (1) give TV at most $C e^{-c2^j}$ between the Gibbs and stationary spatial-cylinder laws on the open half-cell, uniformly in the cutoff. Choose $\tau_j=\alpha 2^j/(1+K)$ for fixed sufficiently small $\alpha<\min(a,c/4)$. For $j$ large enough the supports delayed by $k_m=\lfloor m\tau_j\rfloor$ and their reflections fit in the cell after translation. On the stationary cylinder let $v_{m,j}(F)$ be the vector of the original reading. It is neutral by sliding each flat cut off its support and has norm at most one on the input unit ball. At each fixed $j$ form the linear map into a Hilbert ultraproduct
$$
 B_jF=\lim_{\mathcal U}
  1_{[0,K+1]}(-m\log R_{N_j}) R_{N_j}^{k_m}v_{m,j}(F),
$$
using infinite energy at eigenvalue zero. By (1) its rank is at most $r_j=2\exp((K+1)A(128+32j))$: each retained eigenvalue contributes at least $\exp(-(K+1)t_j/m)$ to the neutral trace. Uniform rank passes by the vanishing Gram determinants of larger finite lists.

For $\|F\|_\infty\le1$, compare the squared delayed norms by TV, take square roots, then remove the part above energy $K+1$ on the cylinder. This gives
$$
 \|A_KF\|\le e^{K\tau_j}\|e^{-\tau_j H}[F]\|
 \le e^{K\tau_j}\|B_jF\|+e^{-\tau_j}+C e^{K\tau_j-c2^j/2}.
$$
The limits are taken for each fixed $j$ first. Thus $A_K$ has norm at most $C e^{-c_K2^j}$ on $\ker B_j$. On the finite-dimensional quotient by that kernel choose unit-ball basis vectors maximizing absolute determinant in any fixed coordinates. Their coordinate functionals have norm at most one by replacement. Lift each basis vector with norm at most two. The resulting linear lift has norm at most $2r_j$. Applying $A_K$ after lift and quotient gives a rank at most $r_j$ approximant of error $(1+2r_j)C e^{-c_K2^j}$. Absorb the rank factor, then bracket $l$ between consecutive rank bounds. This proves (2).

For every fixed $2<q<\infty$ the same estimate holds with changed constants on sequences having norm $\sup_m\|F_m\|_{L^q(\mu_m)}$. Project the output orthogonally onto the preceding approximant's range. The error on the sup-norm ball is at most $\varepsilon_j$ as above and on the raw second-norm ball at most one. Clip a unit $q$-input at $\varepsilon_j^{-2/q}$. The bounded part costs $\varepsilon_j^{1-2/q}$, and the tail costs at most that much by its second norm. This retains the rank. Expanding differences of successive approximants in orthonormal range bases gives a sum of rank-one maps with summable $p$th powers of their norms for every $p>0$ at **fixed** energy.

By the time buffer, the remaining energy tail in reflected norm is at most $e^{-bK/2}$ for unit raw second norm, allowing for rounding. Bounded local balls are therefore relatively compact in the reflected space. Their closed linear span is separable by countably many integer support and height bounds and rational buffers. Uniform square-integrability also suffices for compactness by clipping. This does not prove a summability rate for the whole unprojected map.

## 3. Boundary of the argument

At $q=2$ the TV comparison alone fails. Compare the joint law supported on equal binary symbols with marginal mass $\eta$ at one against the product law of those marginals. TV equals $2\eta(1-\eta)$. The reading $1_{\{1\}}/\sqrt\eta$ has raw second norm one and reflected squared norms $1$ and $\eta$. Mixing the first law equally with the second makes it strictly positive and leaves a nonvanishing discrepancy. This is a control of the inference only. A compactness conclusion on all rare normalized families would require additional control.

The **conditional centered contraction** from NF138 is stronger in domain than (2). It extends to the entire specified buffered raw-second-norm completion and any vector after any prior wait. At the finite crossing apply [AP138 §1](application138.md) before identifying the finite and infinite-volume Grams. The existence of this construction on the desired couplings, totality in any larger field theory, nontrivial interaction, full Euclidean covariance and general gauge groups are separate questions. [Finite controls](interval139.js) check the growth factors and the rare-event endpoint.
