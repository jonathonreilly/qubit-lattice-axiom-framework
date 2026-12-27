# IL227. A local four-dimensional control for late label pressure

27 December 2026 UTC. Comparison only. A strictly positive isotropic nearest-neighbor model with a fixed finite coupling has **two** full transfer levels through a fixed positive threshold, heat tending to two already at logarithmic times, and a scalar row reading with nonzero weight surviving times exponential in spatial volume. Its uniform-source pressure retains a linear term at those lags. This tests the inference from locality, positivity and sparse levels to the late vanishing needed after [OC227 (4)](observed227.md). The comparison has an extra spin symmetry and is not a pure Wilson construction.

## 1. Keeping all periods and the actual divisor

Use the zero-field ferromagnetic Ising weight $\exp(J\sum_{xy}\sigma_x\sigma_y)$ on the four-torus with spatial side $s$, $V=s^3$, time period $n$, and $J$ fixed sufficiently large. Let $P$ be the symmetric transfer with both half weights divided by its Perron value. It is positive definite by the two positive eigenvalues of the one-site temporal matrix and positivity of the spatial diagonals. The top eigenvector $\Omega$ is unique and positive. We show that for $s,n\ge8$,
$$
 \operatorname{Tr}P^n=2(1-\delta_{s,n})\exp[O(Vn e^{-cn})],\qquad
 0\le\delta_{s,n}\le C Vn e^{-c\min(s^3,s^2 n)} .                   \tag{1}
$$

An edge with different spins costs $w=e^{-2J}$. The edge sets of such defects meet each plaquette evenly, and have zero parity on the four fundamental cycles. Conversely these conditions give exactly two spin assignments by summing along paths modulo two. Indeed adjacent coordinate runs commute up to a plaquette and windings reduce to the coordinate cycles. Let $\Xi_0$ sum $w^{|F|}$ over these sets, $\Xi$ the same sum without the four parity constraints. The spin partition is $2e^{4JVn}\Xi_0$. Always $\Xi_0\le\Xi\le16\Xi_0$. Each of the sixteen parity choices corresponds to reversing coupling signs on the corresponding wrap seams. Expanding the signed Ising factors as $\cosh J(1\pm\sigma_x\sigma_y\tanh J)$, only even subgraphs survive and removing the signs bounds the partition by the periodic one.

Make edges adjacent when sharing an elementary plaquette. Each connected component of $F$ separately meets plaquettes evenly, so $\Xi$ sums arbitrary pairwise disjoint nonadjacent such components. A given component of size $k$ has probability at most $w^k$ by deletion. At any prescribed edge there are at most $C_0^k$ possible connected sets by traversing a spanning tree twice in the bounded degree graph. Nonzero cycle parity in one direction occurs on **every** parallel straight cycle there, forcing at least $\min(s^3,s^2n)$ edges. Hence $\delta=1-\Xi_0/\Xi$ obeys (1).

For completeness the logarithm of the unconstrained sum has a uniform analytic disk. Restrict allowed edges to any set $A$, keeping the full plaquette test. Decompose by the component $F$ of a fixed edge $e\in A$ or its absence.
$$
 \frac{\Xi_A}{\Xi_{A\setminus\{e\}}}
 =1+\sum_{F\ni e}w^{|F|}
       \frac{\Xi_{A\setminus N[F]}}{\Xi_{A\setminus\{e\}}}.
$$
Here $F\subseteq A$ and $N[F]$ includes its neighbors. For $|w|\le r$ sufficiently small these ratios are within $1/2$ of one by induction on $|A|$. Each summand of size $k$ costs at most $r^k 2^{Ck}$ by deleting the remaining neighborhood one edge at a time and invoking the induction hypothesis. The connected set count gives the claim. Summing logarithms from zero gives $|\log\Xi|\le C Vn$ there.

The degree $k$ coefficient of $\log\Xi$ divided by $n$ is independent of $n$ for $n>4(k+1)$ at fixed $s$. Give each edge its own variable. A monomial in the logarithm has connected support, since restricting to disconnected supports factors the sum before taking logs. The coefficient depends only on allowed subsets of that support. Root it at each support edge with weight the reciprocal support size. With the root time fixed the connected patterns lift uniquely to the infinite cylinder in the stated range, with all plaquette incidences preserved. Spatial wraps need no lifting. Summing root times cancels $n$. Cauchy's coefficient bound now gives $\log\Xi=n p_s+O(Vn e^{-cn})$ at $w<r/2$, with $p_s$ the sum of those stabilized coefficients times their powers of $w$. At fixed $s$, the factor sixteen comparison makes the true log Perron value $4JV+p_s$ by taking $n\to\infty$. This proves (1).

## 2. Two levels and a visible label

Choose $T=\lceil A\log s\rceil$ with sufficiently large fixed $A$. Then the heat at $T,2T$ is $2+O(e^{-dT})$ for some $d>0$. For fixed $0<E<d/2$, every ratio $\lambda\ge e^{-E}$ satisfies $1-\lambda^T=O(e^{-(d-E)T})$ by the nonnegative difference of the two heats, term by term. The rest contributes at most $e^{-ET}\operatorname{Tr}P^T$ at $2T$. Thus for large sides exactly two levels lie through $E$. Applying (1) at $n=V$ and bounding the high tail by $e^{-E(V-T)}\operatorname{Tr}P^T$ gives
$$
              1-\lambda_2\le C V^{-1} e^{-c'V}.                     \tag{2}
$$

Let $M$ multiply by the spatial mean of the spins. On the $2T$ torus any two spins disagree with probability at most $1/8$ for large enough $J,A,s$. To verify this, a component of size $k\ge \min(s,2T)/10$ anywhere costs in total at most $C VT(C_0w)^{\min(s,2T)/10}$, using the factor sixteen for conditioning on trivial cycle parity. Each smaller component fits inside a coordinate box of side $2k+3$ with connected exterior. It has trivial winding by the earlier size bound. If the two points are both outside its box, a path in the exterior shows that this component does not separate them modulo two. Thus disagreement without a large component needs a small component within $O(k)$ of one of the two points. This costs at most $C\sum_{k\ge1}(k+1)^4(C_0 w)^k$, as small as required.

It follows that
$$
 \frac{\operatorname{Tr}(P^T M P^T M)}{\operatorname{Tr}P^{2T}}\ge3/4.
$$
The sum of $\lambda_j^T$ for $j\ge3$ is $o(1)$ by (1)–(2). Such terms on either side cost $o(1)$ by $\|M\|\le1$. Both simple leading levels have definite spin parity, so the two diagonal entries of $M$ vanish. Hence for a unit second vector $u$, $|\langle u,M\Omega\rangle|^2\ge3/4-o(1)$. In particular $u$ has odd spin parity and is a spatial scalar by simplicity and nonzero overlap. At stationarity take the time-reflection-even local mark $(\sigma_{x,0}+\sigma_{x,1})/2$ and its spatial mean. Its first row prediction $f$ represents $(I+P)M\Omega/2$. Exact finite local insertion holds since the one-site temporal matrix is invertible. The weight survives any $1\le B\le e^{c'V/2}$ by (2). In any subsequential local limit of these stationary laws the unaveraged spin two-point return also stays bounded below at every fixed lag by the scalar contribution and positivity. Thus the limiting centered space has a fixed vector.

In fact $A_B=B^{-1}\sum_{j=0}^{B-1} f(Y_j)$ satisfies $\mathbb E A_B^2\ge1/2$ throughout this range at large sides. By symmetry and $|A_B|\le1$, each sign of $A_B$ beyond magnitude $1/2$ has probability at least $1/6$. For all real sources $h$ this gives
$$
 \frac1{VB}\log\mathbb E e^{h VB A_B}\ge |h|/2-\frac{\log6}{VB}.      \tag{3}
$$
If a simultaneous sign symmetry must be removed, take two independent copies and restrict to the subspace fixed by simultaneous spin flip. It has two leading levels $\Omega\otimes\Omega,u\otimes u$ and the same positive lower bound on all other energies. The spatial mean of the on-site product spin has off-diagonal entry $\langle u,M\Omega\rangle^2$ using real vectors and translation invariance. Its time-reflection-even mark therefore also gives the pressure lower with adjusted constants. These controls do not assert a corresponding symmetry or decomposition for Wilson. The missing step there is an upper excluding labels visible at late times.

**Reading.** Main code and open PR searches for periodic Ising contours, cutsets and transfer contours gave no matching estimate. Compare Christian Borgs and John Z. Imbrie, [Finite-Size Scaling and Surface Tension from Effective One Dimensional Systems](https://uva.theopenscholar.com/files/john-imbrie/files/borgsfss1.pdf), §3 (3.2)–(3.4), where labeled contours are reorganized by interior partition ratios. Here the even-plaquette constraint already factors over separated components once the four periods are set aside. Compare also Ádám Timár, [Cutsets in infinite graphs](https://arxiv.org/pdf/0711.1711), Theorem 5.1 and its bounded-length cycle-generation proof for a minimal separator. Plaquettes alone do not generate the torus cycles. The four separate parity tests are essential here. We used the direct finite parity arguments above. [Exact finite checks](ising227.py) exercise the parity classes and twist comparison on a tiny multigraph. No external theorem or independent verification is claimed.
