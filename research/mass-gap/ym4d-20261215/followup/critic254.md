# DS254. Wilson loop moments from conditional curvature on successive scales

28 December 2026 UTC. Exploratory argument on [AX253](axial253.md) and [LL247 §§1–4](local247.md), with their ordinary mean, projection and marked reflection hypotheses. Pure isotropic four-dimensional Wilson SU(2), probability Haar and $H_p=\beta(1-\operatorname{Tr}U_p/2)$ once per positive face. Take the stationary time limit on periodic spatial side $8\mid s$ first, then $m\to\infty$, $s/m\to\infty$, $\beta\asymp\log m$. Keep both Perron ends and the actual top eigenvalue divisor per bond. Use the restored time links of [LC253 §2](cylinder253.md) and tilt the true law on one row by $f^2$ for a real gauge-invariant unit of form cost $\langle f,(1-P)f\rangle\le a/m$. All times used are within $O(\beta^2)$ rows of the tilt. No framework or empirical premise enters.

## 1. Bounds and scope

For $1\le L\le\beta^{1/8}$ let $\gamma$ be a deterministic closed lattice walk composed of a bounded number of straight coordinate segments of lengths $O(L)$, locally lifted from the torus. Write $\|X\|_q=(E|X|^q)^{1/q}$ under the tilt, with Euclidean quaternion norm. Then
$$
 \|\sqrt\beta(1-U_\gamma)\|_2\le C_a L,\qquad
 \|\sqrt\beta(1-U_\gamma)\|_4\le C_a L(\log(2L))^{5/4}.                \tag{1}
$$
Constants may depend on the path class bounds. Simultaneously the conditional bound of AX253 extends through this range. For an axial tree there, an interior face $p$ at distance at least $cL$ from the boundary of a four-box of side $L$, and the tilt **outside** this box,
$$
 \big\|E(\sqrt\beta\,\operatorname{Im}U_p^{\rm framed}\mid
                      \text{exterior})\big\|_2\le C_{a,c} L^{-2}.       \tag{2}
$$
The exterior includes the tangential boundary. Changing the boundary tree rotates the transported quantity at its attachment by an exterior-measurable matrix, leaving this norm unchanged.

In particular (1) applies to every individual framed link in a cylinder with the boundary root column of LC253 if on each slice the spatial paths to both interior and boundary vertices use a bounded number of straight segments of lengths $O(L)$. A temporal link closes using just one bond on that column, even on a cap. The preceding column cancels under conjugation. The bounds are averaged under the true tilt. There is no uniform assertion at a specified boundary pin.

For clarity, bounded-segment boundary trees exist. From any boundary vertex with a zero coordinate, decrease the first positive coordinate until zero and repeat. Otherwise keep the first coordinate equal to $L$ fixed and decrease the first other positive coordinate until zero. These choices give a tree to the origin since coordinate sum decreases. They use a bounded number of runs. A change of root along this tree costs at most two such paths.

## 2. A sum over a plane

First assume (2) only for boxes of side at most $R$ with $R\le\beta^{1/8}$. Use a sheet of at most $C L^2$ different positive faces of one orientation in a coordinate plane of diameter $O(L)$, with deterministic scalar coefficients $|c_p|\le1$. For this argument move the tilt, if necessary, to before all enlarged boxes. The first norm of the change of density is $O_a(\beta/\sqrt m)$ by LL247 §2. This costs less than any negative power of $\beta$ for expectations of the polynomially bounded quantities in (1). All conditional expectations in this section use the displaced law throughout.

Choose a spatial coordinate normal to the sheet. Take a root on a parallel plane at displacement $-10L$ in this coordinate, opposite a corner of the bounding rectangle. To each face base go along the parallel plane to its projection and then straight along the normal. Write $F_p$ for $\sqrt\beta\,\operatorname{Im}U_p$ carried to that root. At dyadic radii $b$ starting at a fixed power of two $b_0\ge 8$ and ending at $B\asymp\min(L,R)$, $2B\le R$ and $B\le L$, center a four-box of radius $b$ at each base. Let $\mathcal C_{b,p}$ be its exterior and $M_{b,p}=E(F_p\mid\mathcal C_{b,p})$. Boundedly small scales can use the unconditioned moment estimates directly.

The final straight portion inside each box is exactly its first-axis path in (2), up to permutation of the spatial axes. The preceding path is exterior. Thus $\|M_{b,p}\|_2\le C_a b^{-2}$. We also have
$$
    \|F_p\|_q\le C_{a,q},\qquad
    \|M_{b,p}\|_4\le C_a b^{-1}(\log(2b))^{1/4}.                     \tag{3}
$$
Indeed $|F_p|^2\le2H_p$ and LL247 §2 gives the tail $C e^{-c u^2}+O_a(\beta/\sqrt m)$ for $|F_p|>u$, with $|F_p|\le\sqrt\beta$. In the fourth moment use $u^2 E|M_{b,p}|^2$ below $u=C_0\sqrt{\log(2b)}$. Above $u$, use $16 E(|F_p|-u/2)_+^4$ by conditional Jensen. The latter is $O_a(b^{-4})$ for sufficiently large $C_0$ by the same tail.

Telescope $F_p$ down to $M_{B,p}$. For each difference $D_p=M_{b,p}-M_{2b,p}$ group the faces by the two in-plane coordinates of their bases modulo $8b$. For a single group let $\mathcal C$ be the joint exterior of the **larger** boxes. The differences in this group are conditionally independent and centered given $\mathcal C$.

* The boxes are separated. The conditional law of their interiors is the product of the Wilson specifications because the tilt and both ends are exterior. The common paths on the offset plane avoid every box. Each inward line meets only its own box in this group. Thus $F_p$ depends only on the common exterior and its own interior. The same is true of $M_{b,p}$ and $M_{2b,p}$ by integrating only that smaller or larger interior with the specification on its own boundary.
* Since $\mathcal C\subseteq\mathcal C_{2b,p}\subseteq\mathcal C_{b,p}$, both terms in the difference have the same conditional expectation on $\mathcal C$. This uses one path at all scales.

The first differences $F_p-M_{b_0,p}$ use the same argument at the initial radius. For $N$ entries of a group the second and fourth norms of $\sum c_pD_p$ are bounded by $C\sqrt N$ times the largest corresponding norm of an entry. For the fourth power expand componentwise. A singleton index vanishes by conditional centering and independence. The remaining $O(N^2)$ expectations are bounded by unconditional Hölder. No independence of conditional variances is used.

There are $O(b^2)$ groups of size $O((L/b)^2)$. Adding across groups costs $O_a(L/b)$ in second norm and $O_a(L(\log(2b))^{1/4})$ in fourth norm at each scale. Add over dyadic scales, treating the final means by the triangle inequality alone. This gives
$$
\begin{split}
 \left\|\sum c_p F_p\right\|_2
    &\le C_a (L+L^2/B^2),\\
 \left\|\sum c_p F_p\right\|_4
    &\le C_a \big(L(\log(2L))^{5/4}
                     +L^2 B^{-1}(\log(2B))^{1/4}\big).
\end{split}                                                        \tag{4}
$$

## 3. From sheets to loops and back to the score

Sort the straight runs of $\gamma$ by coordinate, swapping whole adjacent runs on distinct axes. The sorted word backtracks to identity. Each run swap is a rectangle of unit swaps, with one occurrence of each face of that rectangle. A unit swap writes the old word as the new word multiplied on the left by the intervening plaquette in the frame of the preceding path. Move any negative directions to the standard positive base of that plaquette, changing the orientation sign if required. Thus $U_\gamma$ is a product of $O(L^2)$ conjugated plaquettes or inverses in a bounded number of sheets, with transport lengths $O(L)$.

Writing the factors as $Q_i$, the error in replacing $\sqrt\beta(\prod_i Q_i-1)$ by $\sum_i\sqrt\beta\,\operatorname{Im}Q_i$ has norm at most
$$
                    C\sqrt\beta\left(\sum_i |1-Q_i|\right)^2.
$$
Indeed telescope the product, bound each preceding product's distance by the sum of its distances and use $1-\operatorname{Re}Q_i=|1-Q_i|^2/2$. Its fourth norm is $O_a(L^4/\sqrt\beta)$ by the face eighth moments. For each sheet replace all transports by the paths of §2 preceded by one common connector of length $O(L)$ to that sheet's root. Any discrepancy is a loop of length $O(L)$, fillable by $O(L^2)$ unit swaps with multiplicity. Thus the discrepancy chord has eighth norm $O_a(L^2/\sqrt\beta)$ by the triangle inequality. Acting on each scaled face vector this costs $O_a(L^2/\sqrt\beta)$ in fourth norm by Hölder. The connector rotates the entire sheet identically and costs nothing in its norm. The total additional error is $O_a(L^4/\sqrt\beta)$, bounded for $L\le\beta^{1/8}$. All paths are deterministic.

First use $R=\lfloor\beta^{1/12}\rfloor$ from AX253. Since $B^2\gtrsim L$ over the whole proposed range, the first line of (4) proves the second-norm estimate in (1) **before** extending (2).

We sharpen the point-source lift in [AX253 §1](axial253.md). On the relative cochain complex of that four-box use $d_j$ in degree $j$ and $\Delta_j=d_j^*d_j+d_{j-1}d_{j-1}^*$. A component in directions $I$ has edge indices on those axes and zero-endpoint vertex indices on the others. Its Laplacian is the sum of $DD^*$ on the edge axes and $D^*D$ on the others, by cancellation of mixed terms as in [CC247 §2](critic247.md). In particular $\Delta_1$ is invertible. Put $v^0=\Delta_1^{-1}d_1^*e_p$. It is perpendicular to gradients since $\Delta_1$ preserves that subspace and its complement. Thus $d_1v^0=P_D e_p$.

For any unit edge vector $h$ set $w=\Delta_1^{-1}h$. In a transverse direction $\alpha$ to the component $I$ of $p$, sum from a zero endpoint to obtain
$$
 |\langle v^0,h\rangle|^2=|(d_1w)_p|^2
 \le L\|D_\alpha(d_1w)_I\|_2^2
 \le L\langle d_1w,\Delta_2 d_1w\rangle
 = L\|d_1^*d_1w\|_2^2\le L .
$$
The last two facts use $d_2d_1=0$ and the orthogonality of the two Laplacian summands' ranges. So $\|v^0\|_2\le\sqrt L$. In the straight axial tree the terminal edges cost at most $\sqrt L\|v^0\|_2$ and the transverse strips at most $CL\|d_1v^0\|_2$ in counting second norm, by AX253. This gives $\|v\|_2\le CL$ for this single source.

In AX253 (3), each differentiated real word has two parallel insertions. Its coefficient error is bounded on the whole group by $C\sum_{e\subset q}|1-U_e^{\rm framed}|^2$ on the affected face $q$. Expand around identity, using exact quadratic cost for the real displacement, the vanishing first imaginary term and the uniform bound two on every chord in higher terms. Every framed link here closes a bounded-run loop with our boundary tree. Average the coefficient error by the first bound of (1). The two score errors together are at most
$$
      C_a (L^2/\beta)(\|v\|_2+\|v\|_2^2)
                 \le C_a L^4/\beta \le C_a L^{-4}.
$$
These averages are in the original law with its exterior tilt. The lift is deterministic. No restriction to a chart is differentiated. The interior projection estimate of LL247 (5) and the conditional score square give variance at least $1/2-C_a L^{-4}$ on average per component. Summing the 24 faces and three components in a cell containing $p$ costs at least $9/2-C_a L^{-4}$ in its mean action, before adding the squared conditional mean at $p$ divided by eight. The LL247 §2 upper is $9/2+O_a(\beta^{-1/2})$. This proves (2) through $L=\lfloor\beta^{1/8}\rfloor$.

Finally use that radius range in §2. Now $B\asymp L$ and the second line of (4) proves the fourth-norm assertion in (1). This order avoids using that assertion in its own proof.

## 4. Control on a fully observed state space

Combine the missing-bit control in [the round 161i record](sources161i.md) and the generated parity of [CC248 §8](crit248.md) with a positive eigenvalue on **every** finite mode. This changes the dynamics and has no Wilson filling rule.

For integer $m\ge2$, take $J$ disjoint cycles, each with $N\ge3$ edge signs. The row law is uniform and all signs are observable. The gauge action changes the two incident signs at any vertex. The invariant algebra is generated by the cycle products $B_j$. From a row multiply the signs in each cycle by fresh increments, independently across cycles and steps. Put $v=1/2$, $\alpha_j=1/(4m^2j^2)$ and choose either $g_j=1$ for all $j$ or $g_j=1/j$ for all $j$. Draw the increment on cycle $j$ by the following mixture.

* With probability $\alpha_j$ use independent signs of mean $v$.
* Otherwise use density $1+q_j B_j$ against uniform increments, where
$$
           q_j=\frac{e^{-g_j/m}-\alpha_j v^N}{1-\alpha_j}.
$$

Here $0<q_j<1$ since $1-e^{-g_j/m}\ge g_j/(2m)>\alpha_j$. This symmetric convolution kernel has strictly positive entries. Its eigenvalues on products of nonempty proper subsets in one cycle are $\alpha_j v^k$ for subset size $k$, and on the full product the eigenvalue is $e^{-g_j/m}$. This follows by averaging the corresponding increment products. Tensor products give the complete orthogonal eigenbasis and the only stationary vectors are constants. Every cycle sign is exactly known from one full row, so its own normalized nodal classifier has zero error there.

After **any** tilt on an earlier row, read any proper subset per cycle per row for $T$ consecutive rows. The subsets may vary, and distinct coordinates may be chosen sequentially from earlier answers, with a fresh choice of omitted edge allowed at every row. Conditional on never using the biased independent branch on these $T$ steps, each row gives uniform fresh answers on the queried coordinates even given its complete preceding row. Indeed summing over one missing increment kills the parity term. Each possible adaptive transcript fixes only a proper subset, so the conclusion also holds for these transcripts. Common extra randomness can be included. Hence the law $\mu$ of the transcript dominates $[\prod_{j\le J}(1-\alpha_j)]^T$ times the common fresh law $\sigma$. Uniformly in $N,J$,
$$
               D(\sigma\Vert\mu)\le -T\sum_{j\le J}\log(1-\alpha_j)
                               \le C T/m^2.                            \tag{5}
$$
Allowing a complete cycle in one row destroys this reasoning. The next value of its sign conditional on the entire preceding row remembers its sign with correlation $e^{-g_j/m}$.

On the normalized survivor of $B_j$ at any wait, one more stride of $m$ steps retains correlation $e^{-g_j}$. The first choice gives a fixed loss on every centered invariant unit. The second admits no such uniform loss as $J$ grows. On the countable product the finite product characters are complete by cylinder approximation, so the second choice still has a simple vacuum and physical energies accumulating at zero. This difference is compatible with the **same** comparison (5), even though the full row generates the state and every finite transfer is strictly positive both as a kernel and as an operator. Neither case tests Wilson locality or an interacting continuum match.

## 5. Sources, checks and decision

The scale argument uses the proof strategy in Khoa Lê, [A stochastic sewing lemma and applications](https://arxiv.org/pdf/1810.10500), §2.2, Lemma 2.13, (2.41)–(2.43). There a dyadic difference is split into conditional means and a centered part that admits square summation. Here conditional means telescope in **box radius**, and separated boxes in one residue class replace the ordered adapted increments. The common parallel plane makes the required measurability possible. The fourth-moment expansion above supplies the estimate directly. No stochastic integration theorem is assumed. Searches of the default branch and open PRs for “Wilson stochastic sewing”, “Wilson holonomy moment” and “Wilson conditional curvature” found no matching estimate in the returned material. The last PR search returned #10131 and #10114. A targeted literature search for weak-coupling four-dimensional Wilson loop moments under conditional boundaries yielded no matching input among the returned results.

[Finite checks](critic254.py) test the ordered plaquette products, relative cochain estimate, conditional fourth powers and strictly positive cycle control. Same-family working argument, no independent or formal verification.

**Decision.** Use (1) on the spatial paths of a long cylinder and (2) in its local boxes. At $H=L(\log(2L))^{5/4}$, changing from one bounded-run path to another in the local conditional estimate costs $O_a(H^2/\beta)$ in squared vector error by Hölder with the face fourth moment. Linearizing a face in the small chart costs $O_a(H^4/\beta)$ in averaged square, which is $O_a(L^{-4})$ when $L^8(\log(2L))^5\le\beta$. The full upper endpoint of (2) need not meet this last condition. Control (5) leaves open a physical loss on all invariant splits after arbitrary waits, the unselected vacuum and a nontrivial matched interacting construction.
