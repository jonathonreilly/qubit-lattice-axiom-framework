# TP78. Large-coupling normalized heat at each fixed time period

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof on the Wilson action. Use [two-slab][two] (721) for notation. The pressure computation below does not use the plane entropy argument of [ME78](entropy78.md). Independent verification open.

## 1. Claim

Use ordinary SU(2) Wilson tori, probability Haar and plaquette half trace, $\lambda=\sqrt\beta$. Subtract the flat value from the log weight, so it is $-\lambda^2\sum_p |1-U_p|^2/2$ in the unit quaternion norm. This subtracts $6\beta$ per site and cancels in the quantity of interest. Write $f_n$ for log partition function per site after spatial volume goes to infinity at fixed period $n\ge2$, $f_\infty$ for the bulk value with all lengths going to infinity at fixed $\beta$. Then
$$
 \boxed{\quad
   \lim_{\beta\to\infty} a_\beta(n)
       =-6\int\log(1-e^{-nE(p)})\,dp,\qquad
   \lim_{n\to\infty} n^3\lim_{\beta\to\infty}a_\beta(n)
       =\frac{\pi^2}{15},
 \quad}                                                          \tag{1}
$$
where $a_\beta(n)=n(f_n-f_\infty)$, $E(p)=2\operatorname{arsinh}(\sqrt{\sum_{i=1}^3|e^{ip_i}-1|^2}/2)$ and $dp$ is probability Haar in three spatial Fourier coordinates. In particular at $n=2j$ the first limit is twice the information limit in ME78 (1).

Write $\int_n$ for averaging over all four momenta, continuous in the three spatial variables and uniform on $2\pi l/n$ in time, with continuous time momentum for $\int_\infty$. Set $\Lambda(k)=\sum_{i=0}^3|e^{ik_i}-1|^2$. We show for both cases
$$
       f_n=3\log\frac{1}{2\pi^2\lambda^3}+\frac92\log(2\pi)
                       -3\int_n\log\Lambda(k)+o(1).                \tag{2}
$$
For fixed $\beta$, opening growing directions changes log density per site by $o(1)$ by counting removed plaquettes, each of cost at most $2\beta$. Tiling with the same comparison gives the thermodynamic limit and allows arbitrary multiples of a tile side. At finite $n$ keep the time circle throughout, including its closing plaquettes. In the bulk case use four growing directions. Denote their number by $d=3$ or $4$ respectively.

## 2. Upper bound with arbitrary entering data

Use one growing spatial direction as the first. Open its ends and choose axial gauge on all its links. This change leaves Haar measure on the other links. Indeed fix the axial links, use their successive products as vertex gauges, then integrate the original axial links out. Write a layer for the three other directions. A plaquette crossing successive layers now costs $\lambda^2|U_e-U'_e|^2/2$ for matching layer links.

Tile the transverse growing coordinates into vertex boxes of side $L$, keeping a full time circle in the finite-period case. A tile has $N=L^{d-1}n$ vertices in that case and $N=L^3$ otherwise. Retain all three transverse links based at each vertex, including those exiting the tile on a high face. In the transverse energy keep only plaquettes internal to each tile. Retain **all** crossing costs in the first direction. This can be done with periodic transverse growing directions before the limit. Group successive layers into groups of length $L$ after the initial layer and drop the initial transverse energy. Bound each group integral by its supremum over entering transverse links, working backwards. With $B$ the entering list and $S_\perp$ the sum of the internal transverse plaquette chord squares,
$$
 f_n\le\frac1{LN}\log\sup_B
 \int\exp\left[-\tfrac12\lambda^2\sum_{i=1}^L
              \big(\|U_i-U_{i-1}\|^2+S_\perp(U_i)\big)\right]\,dU ,
                      \qquad U_0=B.                               \tag{3}
$$
All measures here are probability Haar products. Keeping the exiting link variables prevents a loss of a boundary fraction times $\log\lambda$.

At fixed tile size take any maximizing sequence and a convergent subsequence of $B$. Write $U_{i,e}=\exp(x_{i,e}/\lambda)B_e$ with the principal chart. After extracting $(1/(2\pi^2\lambda^3))^{3LN}$ the integrand is dominated by $e^{-c_L\|x\|^2}$, since the sum of the squared steps controls distances to the initial array and the log length is at most a constant times the chord. The remaining chart factors are at most one. If any scaled transverse plaquette chord of $B$ diverges the normalized integral tends to zero along that subsequence, by dominated convergence. Otherwise extract also the limits of those finitely many scaled plaquette deviations. The limiting internal field of $B$ is flat. The quadratic cost in the limiting integral is
$$
          \sum_{i=1}^L\left(\|x_i-x_{i-1}\|^2+
                                 \|d_B x_i+b\|^2\right),\qquad x_0=0,
$$
where $d_B$ is the linearized curvature at the limiting flat field and $b$ the time-independent offset in these layer coordinates. This follows by the product rule at identity after parallel transport of each letter. Completing the square bounds the integral by the one with $b=0$, since the minimum cost is nonnegative. Its precision matrix is
$$
                 H_L=D_L\otimes I+I\otimes d_B^*d_B ,             \tag{4}
$$
where $D_L$ is the path difference energy with zero initial and free last value. Thus the remaining log bound after the first two terms of (2) is $-(2LN)^{-1}\log\det H_L$, maximized over the possible flat fields.

On an open rectangular grid a flat field is pure gauge, by square moves of paths. With one time circle, cutting and applying the same argument gives one common holonomy around time up to conjugacy, since a square transports it between neighboring spatial points. Choose gauges putting all interior links to identity except the closing time links carrying this common element. Lie algebra coordinates transform orthogonally. The arbitrary exiting links do not enter internal transverse plaquettes. Close the transverse growing directions periodically at identity in this frame, including the former exiting variables. In (4) this adds a positive matrix of rank at most $C LN/L$ and bounded norm by face count. The original minimum eigenvalue is at least $c L^{-2}$ by summing the first-direction steps. Hence the increase in normalized log determinant is at most $C\log(2L)/L$ by the determinant of the relative update. This bounds the error in the needed direction for the upper.

The complexification of the adjoint rotation around time has phases $0,\theta,-\theta$. In each eigenspace the covariant time difference is the ordinary difference with that twisted boundary condition. In the three transverse momenta the exterior derivative on one-forms has squared singular values $0,s,s$ where $s$ is the sum of the three squared difference symbols. Indeed its Gram is $sI-w w^*$ for the vector of difference symbols $w$. For transverse momentum zero the same list includes all zeros. The time momenta in $s$ are $(2\pi l+\theta)/n$ for the chosen phase. Thus for each first-direction eigenvalue $\mu>0$ the log contributions are $\log\mu+2\log(\mu+s)$. The product of the $\mu$ is one by triangular differencing. At fixed other momenta, with $2(\cosh t-1)$ equal to $\mu$ plus the non-time part of $s$, we have
$$
   \prod_{l=0}^{n-1}
   \big(2\cosh t-2\cos((2\pi l+\theta)/n)\big)
                        =e^{nt}|1-e^{-nt+i\theta}|^2 .            \tag{5}
$$
Factor each entry using the roots of unity. This product is minimized at zero phase. Therefore the untwisted determinant bounds the upper uniformly even if the optimizing holonomy depends on $L$. The bulk case has no twisted coordinate.

The eigenvalues of $D_L$ are $2-2\cos((2r-1)\pi/(2L+1))$ for $1\le r\le L$, by a sine vector with the last value continued constantly one step. The normalized sum of $\log(\mu+s)$ tends to $\int_n\log\Lambda$. To control the singularity it suffices to bound the negative part by $(-\log\mu)_+$, whose contribution from first-direction angles below $\epsilon$ is $O(\epsilon(1+|\log\epsilon|))+o(1)$ by summing the log over evenly spaced half steps. The factor from (4) is $-1/2$ times three colors times two transverse polarizations. This proves the upper in (2).

## 3. Lower bound without a gauge entropy loss on the seams

Tile an ordinary large torus by disjoint vertex boxes of side $L$ in every growing direction, including the full time circle for finite $n$. In each tile the boundary consists of the outermost vertex layers in the growing directions, with the links of the boundary faces. It is connected. Take a spanning tree there, then extend to a tree of the tile, then connect the tile trees to a single spanning tree of the torus using crossing links. Fix that tree to identity. Integration on the other links is again product Haar, by the same conditioning and gauge change as above. There are exactly three times the vertex count plus one free links on the torus.

Let $E$ be the internal edges of a tile except edges of boundary faces, $V^\circ$ the interior vertices. There are $|V^\circ|$ tree edges in $E$. For real cochains let $d_0$ be the gradient from interior vertices with zero boundary, and $d_1$ the curl of edges in $E$ extended by zero on the boundary faces, using all internal squares. Use the quadratic form $d_1^*d_1$ restricted to coordinates off the tree in $E$, denoting this matrix by $Q$. It is positive definite. In fact the following identity includes all the normalization from removing gradients,
$$
           \det Q=\frac{\det\Delta_1}{(\det\Delta_0)^2},\qquad
    \Delta_1=d_1^*d_1+d_0d_0^*,\quad \Delta_0=d_0^*d_0 .          \tag{6}
$$
Use columns $[d_0,C]$ with $C$ the coordinate inclusion of the non-tree entries. Their square determinant has modulus one, since on the tree rows the gradient from interior vertices is triangular up to order and signs, with the boundary contracted. The upper block in the transformed $\Delta_1$ is $\Delta_0^2$. Eliminating it removes precisely the $d_0d_0^*$ term on the remaining coordinates, giving (6).

For the spectrum take in a growing coordinate the one-dimensional difference $D$ from the $L-2$ nonboundary vertex entries, extended by zero at both ends, to the $L-1$ intervals. In the circle direction take periodic difference. Then $\Delta_0$ is the sum of $D^*D$ in all coordinates and $\Delta_1$ on direction $i$ replaces just the $i$th term by $DD^*$. Indeed the tensor products for entries on edges use interval coordinates in that direction and interior vertices in the others. In the curl and divergence squares the mixed terms cancel by commutation in distinct coordinates. Squares lying in a boundary face contribute zero. The growing-direction $D^*D$ has eigenvalues $2-2\cos(r\pi/(L-1))$, $1\le r\le L-2$, and $DD^*$ adds one zero. The circle has the usual periodic list in either case. Every edge orientation has at least two remaining growing directions with a strictly positive Dirichlet spectrum. This proves positivity and, with the same log integrability check as above using one such direction, gives
$$
        \lim_{L\to\infty} \frac{\log\det Q}{\text{vertices in one tile}}
                             =(4-2)\int_n\log\Lambda .             \tag{7}
$$

For a trial probability on the free links, use scaled principal chart coordinates as in §2. Inside each tile on non-tree edges in $E$ take independent colors of a Gaussian with precision $Q$. Truncate to a fixed large Euclidean ball and normalize. Independently on each remaining free link take a bounded symmetric three-vector with finite differential entropy, for example uniform in the unit ball. Take independent tiles. At fixed $L$ and truncation, the chart is valid for large $\lambda$. The entropy per free link gains the log of $1/(2\pi^2\lambda^3)$ plus the Lebesgue entropy contribution up to $o(1)$ by the chart Jacobian. The expected action converges to the expected quadratic action by the product expansion, uniformly per vertex at these fixed sizes. This trial can first be used on arbitrarily large multiples of the tile at **each** fixed coupling with a common error bound. The one extra link in the count costs zero per vertex in that thermodynamic limit.

For the quadratic expectation, no plaquette leaving a tile touches an edge of $E$. Indeed such a square uses only crossing links and tangential boundary edges. Internal squares give the quadratic form $Q$ when the boundary is zero. Restoring the independent centered bounded boundary variables adds at most $C$ per boundary or crossing link by bounded incidence, as the cross term has zero expectation. Their entropy apart from the common chart constant costs at most the same order. There are $O(1/L)$ such links per vertex. Jensen against the trial law bounds the log partition function below by its entropy minus expected action. Remove the truncation after the coupling limit at fixed $L$. The Gaussian entropy minus expected quadratic cost on the inner links equals $\tfrac32(\dim Q)\log(2\pi)-\tfrac32\log\det Q$. Now $\dim Q$ divided by tile volume tends to three. Equation (7) proves the lower in (2). In particular there is no term of order $(\log\lambda)/L$ to carry through the iterated limit.

## 4. Subtracting the bulk

Averaging (5) at zero phase gives the time average of $\log\Lambda$ equal to $E(p)+(2/n)\log(1-e^{-nE(p)})$. The continuous time average is $E(p)$ by the log series. The singular point is integrable in spatial momenta. This proves the first line of (1) by subtraction. For the second, rescale $p$ by $n$ as in ME78, obtaining $6(2\pi^2)^{-1}\int_0^\infty r^2[-\log(1-e^{-r})]\,dr=6\zeta(4)/\pi^2$.

The two comparisons take finite chart limits at fixed tile size and period. Neither controls arbitrarily late periods at fixed coupling. In particular the value $\pi^2/15$ in this order cannot be used as the large-time coefficient on a matched physical construction.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
