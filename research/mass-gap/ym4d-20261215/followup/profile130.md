# BP130. The price of exposing every boundary spin in a Wilson box

21 December 2026 UTC. Working argument on [DB130 §1](doubling130.md)'s ordinary pure four-dimensional isotropic Wilson SU(2) system. Keep probability Haar, the full gauge projection from the temporal links and both spatial half weights. No empirical inputs or independent check.

## Real powers at finite box width

Fix $\beta>0$. Divide each one-link convolution of kernel $e^{-\beta(1-\operatorname{ReTr}U/2)}$ by its constant eigenvalue. This harmless scalar cancels on Perron normalization. Call its eigenvalue in representation label $j=0,1,\ldots$ (dimension $j+1$) $c_j$. Then $c_0=1$, $0<c_j\le1$ and $c_j\le C_\beta e^{-j}$. Indeed the expansion in powers of the fundamental character has nonnegative coefficients, with label $j$ present at order $j$ and absent below it by SU(2) tensor products. The remaining exponential tail is bounded by $C_\beta\sum_{k\ge j}\beta^k/k!$ using normalized characters. The norm bound follows by averaging translations.

Take a cube of $b^3$ vertices, $b\ge4$. On internal edges use the open transfer before gauge projection. For each of the $6b^2$ missing edge ends specify a label in a list $\alpha$. Tensor the row space with one copy of the corresponding representation or dual at that vertex, and the operator with identity on those copies. Restrict to invariants at **every** vertex and multiply the operator by $\prod_{\ell\in\alpha}\sqrt{c_\ell}$, counting occurrences. Call the result $B_\alpha$. Put $\lambda_b$ equal to the top of the unprojected open transfer and
$$
 H_\alpha(t)=\operatorname{Tr}(B_\alpha/\lambda_b)^t,\qquad
 M_b(t)=\max_\alpha H_\alpha(t).
$$
The zero list attains norm $\lambda_b$ by the positive simple ground vector and gauge symmetry. Thus $M_b(t)\ge1$. Write $P_N$ for the original periodic transfer divided by its own top. For **every real** $t\ge4$,
$$
 \boxed{\quad a(t)=\lim_{N\to\infty}N^{-3}\log\operatorname{Tr}P_N^t,\qquad
 |a(t)-b^{-3}\log M_b(t)|
       \le C(1+\beta)t/b+C_\beta\log(2b)/b .\quad}                 \tag{1}
$$
Take even $N$. The same error up to absolute constants holds for replacing the maximum by the sum. At even integer $t$ use the original definition of $a$.

## Cutting without relaxing Gauss constraints

Delete only the spatial plaquettes between boxes as in DB130. Keep **every** cut-edge convolution and all vertex gauges. The Peter–Weyl summand of an edge from one box to another is $V_j\otimes V_j^*$, with independent endpoint indices and the same $j$. Its convolution is scalar $c_j$. The local gauge projections act separately at the two ends. Thus for any fixed labels on cut edges the projected operator is exactly the tensor product of the $B_\alpha$'s, with matching labels on touching faces. No additional dimension factors are needed. Use single-vertex boxes on leftovers with all six ends exposed. The deleted transfer has top $\lambda_b^k$ for $k$ full boxes, by the zero sector and contractivity on the other labels. The restored operator is a congruence by the positive deleted half weight. Min–max as in DB130, in both directions, bounds the change of every **normalized** log eigenvalue by
$$
 C\beta N^3(1/b+b/N)
$$
when the leftover layers have width at most $2b$. In particular the change of log trace is at most $t$ times this. No analytic continuation from integer traces was used.

For the upper, drop the matching of labels across edges in the positive trace sum. The contribution of a full cube is now $\sum_\alpha H_\alpha(t)$. Before gauge projection the open transfer has kernel bounded by $e^{C\beta b^3}$ and top at least $e^{-C\beta b^3}$ from the constant test. By the Hilbert–Schmidt bound at power two and contraction at higher powers,
$$
 H_\alpha(t)\le e^{C\beta b^3}\prod_{\ell\in\alpha}(\ell+1)c_\ell^{t/2}.
$$
This gives attainment of the maximum and a finite singleton sum. At $\theta=1/b$,
$$
 \sum_\alpha H_\alpha(t)\le M_b(t)^{1-\theta}\sum_\alpha H_\alpha(t)^\theta
 \le M_b(t)\exp[C_\beta b^2\log(2b)] .
$$
Indeed $\sum_{j\ge0}(j+1)^{1/b}c_j^{t/(2b)}\le C_\beta b^2$ using $t\ge4$, $c_j\le1$ and the exponential tail at power $2/b$. Leftovers contribute $o(N^3)$ at fixed $b$.

For the lower, fill a cube of side $2b\lfloor N/(2b)\rfloor$ by a maximizing profile with consecutive copies reflected alternately in **each** axis. The two facing lists agree pointwise. Reflection preserves the spectrum by link inversions, plaquette symmetry and self-duality of each SU(2) representation. There is no requirement that the dual identification on vectors square to identity. In each direction the two outer faces also match since the number of boxes is even. If there are leftovers, connect each matching pair by a straight string of its label through the wrapping remainder. The other coordinates on that string remain inside the filled intervals, so strings in distinct directions have disjoint interior vertices. All unused edges have zero label. The two nontrivial ends at a string vertex have an invariant contraction of dimension one. The loss in log trace from these extra edges is $O_{\beta,b,t,\alpha}(N^2)$, finite since the profile is fixed and every $c_j>0$. This one matched assignment contributes at least $M_b(t)^k$ times the stated correction. First send $N$ to infinity. The upper and lower limits are squeezed to within $O_\beta((t+\log(2b))/b)$ of each other for every $b$, proving existence and (1).

## Decision and limits

Only one boundary profile needs control per maximum, but the upper must be uniform over the profiles. In particular the entropy of the exposed spin labels costs at most surface order times a logarithm, even without truncation. The tilted maximum includes the energy of every exposed end. At fixed coupling and even $n\to\infty$, take $b\ge e^{\gamma n}$ for $\gamma>0$. A sufficient test for the lattice edge $\gamma$ on the inputs of DB130 (3) is $b^{-3}\log M_b(n)\le e^{-(\gamma-o(1))n}$ on one such sequence. The bound from this proof alone is only $C_\beta$. Dropping the matching at every cut in the original law would change it, as [SC129i](seam129i.md) warns. Here the cost is paid before taking the pressure limit. This does not control the physical rate, which must survive multiplication by the inverse spacing. A massless gas with $a(n)\asymp n^{-3}$ fails the exponential pressure target. An isolated unobserved collapsing level is still invisible in the density.

[Exact checks](profile130.py) test reflected face matching and a discrete gauge example with crossing edges. The basis facts used are the customary Peter–Weyl decomposition and the SU(2) rule $V_1\otimes V_j=V_{j+1}\oplus V_{j-1}$ with negative labels omitted. Compare the retained transfer and gauge projection in [TP65 §1](pressure65.md). No open-box cluster estimate is assumed.

## Open boundaries and exact counting entropy

There is a useful further consequence. The ordinary gauge-invariant open cube has the **same** limiting normalized log heat per vertex $a(t)$ at every real $t\ge4$. In the upper argument just omit exterior edges. In the lower argument reserve at least $b+1$ leftover layers at **both** ends of all axes, filling the center by the largest even number of boxes per axis that fits. Instead of connecting across a wrap, close each outer superface within its own collar.

In detail, choose one tangential direction of that face and pair successive reflected boxes along it. At each fixed value of the other tangential coordinate, pair the sites in positions $i,2b-1-i$ for $0\le i<b$, using coordinates local to the pair. They have exactly the same outgoing spin. Continue both ends normally to depth $b-i$ in the collar and join them by the straight tangential segment at that depth. Paths are disjoint because the inner pairs stop at smaller depths, and separate collars use sites exterior in just one coordinate. Use a unit invariant at each intervening vertex, possible also at turns by self-duality. The uncovered vertices have the trivial configuration. The total additional cost is again $O_{\beta,b,t,\alpha}(N^2)$ at each fixed $b$ before the spatial limit. Thus the upper and lower estimates coincide in the limit by (1).

Consequently on DB130's hypotheses $a(4)>0$, $a(n)\to0$, at every sufficiently small fixed $x>0$ one has
$$
 \lim_{N\to\infty}N^{-3}\log\#\{i:-\log\lambda_i(P_N)\le xN^3\}
                    =\inf_{t\ge4}\{a(t)+tx\}.                    \tag{2}
$$
Use DB130's independent open cubes at budget $y<x$ and the **real** minimizing power on each finite open cube. These powers stay in a common compact interval by its proof. Convergence of the open pressures is uniform there. Indeed the same proof above works down to $t=2$ with the power $1/b$ on $c_j$ in the sum. The limit is finite convex and thus continuous above two. A finite mesh and monotonicity in $t$ give uniformity. Pass through the infimum without rounding and let $y\uparrow x$ by continuity of the concave infimum on $x>0$. The reverse inequality uses the trace at every real $t$. This removes the $2x$ loss and the distinction between upper and lower spatial limits in DB130 (1). No differentiability of the limiting pressure or exchange of maximization over boundary profiles with minimization over powers is required.

## At integer periods the boundary price can be much smaller

For the same boxes and **integer** $n\ge4$,
$$
 \frac{H_\alpha(n)}{H_0(n)}
       \le\prod_{\ell\in\alpha}(\ell+1)c_\ell^{n/2},\qquad
 \log\frac{\sum_\alpha H_\alpha(n)}{H_0(n)}
       \le C b^2 (1+\beta)^{3/2}e^{-c n/(1+\beta)}.               \tag{3}
$$
Here $0$ denotes the all-trivial list and $c,C>0$ are absolute. In particular $M_b(n)=H_0(n)$ for $n\ge C'(1+\beta)\log(2+\beta)$ uniformly in $b$. This controls the exposed representations, leaving the separate cost of restoring the plaquette multipliers.

Indeed write the invariant projection as one average over the vertex gauges $h$, since it commutes with the open transfer $T$. In the trace the end spaces give characters, bounded by their dimensions. The remaining factor $\operatorname{Tr}(U(h)T^n)$ is **nonnegative for each** $h$ by the positive integral kernel, evaluated on the transformed diagonal. Integrating that same factor without characters gives exactly the trivial-list trace. A positive operator alone need not give this pointwise kernel argument at fractional powers.

Let $A=1+\beta$. In angle coordinates the unnormalized link mass is comparable to $A^{-3/2}$ by $\sin^2\theta\,d\theta$, $1-\cos\theta\asymp\theta^2$ on $[0,\pi]$ and restriction to $[1/(2\sqrt A),1/\sqrt A]$ for the lower. That interval has probability bounded below under the normalized kernel. Pair successive weights in the normalized character $(j+1)^{-1}\sum_{k=0}^j e^{i(j-2k)\theta}$. For $j\ge1$ at least two thirds are paired, and each pair average has modulus $|\cos\theta|$. Hence $\sup_{j>0}c_j\le1-c/A$. Also $\sum_j(j+1)^2c_j^2\le C A^{3/2}$ by the one-edge Hilbert–Schmidt square, bounded by the maximum normalized density. Thus $\sum_{j>0}(j+1)c_j^{n/2}\le C A^{3/2} e^{-c' n/A}$. The first inequality in (3), multiplied over the ends and summed independently, proves the second, and once this single-end sum is strictly below one every nontrivial list loses.

At fixed coupling, focus on the open **invariant** cube for late integer powers. In joint scaling (3) requires a comparison of $n$ with $\beta$ before using the maximum identity. MP112 (2)'s upper alone does not ensure it for all periods of interest. Changing the kernels to normalized scalars on cut links without charging their original spins would invalidate this estimate.
